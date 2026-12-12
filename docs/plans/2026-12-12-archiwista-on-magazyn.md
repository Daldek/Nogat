# Plan: Archiwista on Magazyn, the server that holds the data

Approved: 2026-12-12, the author's request („Archiwista ma przejść na komputer «Magazyn», gdzie faktycznie są przechowywane wszystkie dane.”) and his answers to questions 1 to 3 the same day: 1. he prepares Magazyn himself from a written runbook („Sam, z instrukcją”); 2. Obserwator's data root reaches Magazyn as a copy pushed from the private host („Kopia wysyłana z tego komputera”); 3. Apache on Magazyn ends TLS for the home network („Apache na Magazynie”). His runbook, in Polish and private (addresses, accounts), is `runbooki/ARCHIWISTA-MAGAZYN.md` on Magazyn's share `agent-tmp` (`/mnt/magazyn/agent-tmp/runbooki/` on the private host).

Amends `2026-12-08-public-edge-host.md` decision E5 and step A5: Archiwista leaves the private host for Magazyn, and still answers on the home network only.

Requirements: DEV-13.1 and DEV-18.4 (secrets), DEV-18.5 (backups), the Nogat install contract (rule 3, trusted proxies; rule 10, confined units), Archiwista's ADR-013, ADR-046 and ADR-047 (team mode) and its `docs/USAGE.md`, „Team server”.

## Facts (2026-12-12)

- **Magazyn** (`magazyn.local`, 192.168.88.8; `magazyn.lan`, 192.168.40.8 in the data VLAN after step R2 of the author's VLAN plan): Debian 13 (OpenSSH 10.0p2 Debian-7+deb13u4), Apache 2.4.69 on :80, Samba on :445 with the shares `agent-tmp` (300 GB, 145 GB free, read-write for the private host) and `data` (read-only for it). The agent has no account there. Its CPU, memory and the local paths of the shares are read in step M0.
- **Archiwista today** (`archiwista-public.service` on the private host, 127.0.0.1:8090, `v0.7.3` in `~/data/archiwista-public/app-073`, Kartograf 0.12.0 and Obserwator 3.9.8): team mode, `origin` `https://archiwista-test.debever.pl` through the Cloudflare tunnel with an access rule, `trusted_proxies = ["127.0.0.1"]`; about 900 MB resident. Its store `agent-tmp` names `kartograf = /mnt/magazyn/agent-tmp/kartograf`, `obserwator = /mnt/magazyn/agent-tmp/obserwator` (both on Magazyn's share) and `obserwator_data = /data/nmt/obserwator/data` (on the private host's disk since 2026-12-07); `project_dirs = ["/mnt/magazyn/agent-tmp/projekty"]`. Its data directory is 3.4 GB: `index.sqlite` 1.7 GB, `previews/` 1.6 GB, `state.sqlite` 288 KB (accounts, sharing, the action log, feedback: not rebuildable).
- **Absolute paths are stored**: the project `kaczawa` records its Kartograf store as `root: /mnt/magazyn/agent-tmp/kartograf`, and the index holds every file under the same paths. Hydrograf's bootstrap reads the same project from the private host's mount.
- **The national NMT 5 m download** (`nmt5-part1`) writes the Kartograf store from the private host over CIFS with the old Archiwista app's Kartograf until it reaches 95 GB.

## Decisions

| ID | Decision |
|---|---|
| M1 | **Archiwista runs on Magazyn** as a user unit of the account that owns the share's files there, so that files its jobs write into the store and the projects stay writable by the private host's mount (Samba maps that mount to the same account). No new service account: a second owner on one share would split write rights. |
| M2 | **The same paths everywhere.** Magazyn bind-mounts the local directory of the share `agent-tmp` at `/mnt/magazyn/agent-tmp`, and the copy of Obserwator's data root lies at `/data/nmt/obserwator/data`. The project files, the index and `config.toml` keep their paths, so the index and previews move as they are and nothing is migrated. |
| M3 | **Obserwator's data root is pushed** from the private host (answer 2), as in the edge plan's E2 and E3: rsync over SSH after the jobs that change it, a key on Magazyn limited by `rrsync -wo -no-del` to that one directory, no `--delete`, `--delay-updates`. Magazyn opens no connection to the home network, which the data VLAN forbids anyway. The obserwator jobs, the raw root and every computation stay on the private host. |
| M4 | **Apache ends TLS** (answer 3): a virtual host `archiwista.lan` on :443 with a certificate of the author's own CA, `ProxyPass` to 127.0.0.1:8090 with `ProxyPreserveHost On`, `X-Forwarded-Proto https`, the client address in `X-Forwarded-For` (Archiwista takes the right-most untrusted one), no buffering for job events (Server-Sent Events), a 60 MB body limit; :80 redirects. `origin` becomes `https://archiwista.lan`; `trusted_proxies` stays `["127.0.0.1"]`. The name is a static DNS entry on the MikroTik, moved with Magazyn's address at R2. |
| M5 | **Off the internet.** `archiwista-test.debever.pl` is removed from the tunnel, as the edge plan already decided. The public GUIs' menu „Aplikacje” (`gui` of the private host's `nogat.toml`) drops Archiwista, so no public page links a home-network name; Archiwista's own `nogat.toml` on Magazyn lists the public GUIs and itself. |
| M6 | **The state moves as files**, with the server stopped: SQLite backups of `state.sqlite` and `index.sqlite`, the previews, the caches and the areas, `config.toml` and `nogat.toml`, through the share in a `0600` archive deleted after the import (it holds password hashes). The accounts, passwords, sharing, log and feedback stay as they are. |
| M7 | **One writer of the Kartograf store at a time.** A `flock` taken over CIFS on the private host does not exclude a local `flock` on Magazyn [INFERENCE: Samba does not map a client's whole-file lock onto the server's local `flock`; to be checked, not relied on]. Until `nmt5-part1` ends, Archiwista on Magazyn starts no download job into the store; afterwards the store's downloads go through Archiwista on Magazyn, and a download from the private host into the same store waits for none of Archiwista's to run. |
| M8 | **Rollback** until the tunnel's name is removed: start `archiwista-public` on the private host again (its files are kept unchanged for 14 days). After that, the same, with the state copied back from Magazyn the same way (M6). |

## Steps

| Step | Who, where | Content | Check |
|---|---|---|---|
| M0 | the author, Magazyn | CPU, memory, free disk, the account owning the share `agent-tmp` and its local path, `rsync` with `rrsync` | at least 2 GB of memory free with Samba running; at least 40 GB free for the data root's copy (27 GB on 2026-12-12, growing) and Archiwista (about 5 GB) |
| M1 | the author, Magazyn | the bind mount (M2), `/data/nmt/obserwator/data` owned by the account, linger, `uv` | `ls /mnt/magazyn/agent-tmp/kartograf/kartograf-store.json` on Magazyn |
| M2 | the author, Magazyn | Archiwista `v0.7.3` with `uv sync --locked --all-extras` | the versions 0.7.3, 0.12.0 and 3.9.8 |
| M3 | the agent and the author | the push key (M3); the first full push of the data root | a second push carries a few files or none |
| M4 | the author, Magazyn and the router | the CA, the certificate, Apache's virtual host (M4), the DNS name | `https://archiwista.lan` answers 503 from Apache with Archiwista stopped, without a certificate warning |
| M5 | the agent, then the author | cutover: `archiwista-public` stopped on the private host, the state archived to the share (M6), imported on Magazyn, `origin` changed, the unit started; the push unit enabled on the private host | `archiwista doctor` clean; sign-in; the map shows the store, the stations and a preview; a `check` job of Kartograf plans |
| M6 | the author, Cloudflare; the agent, the private host | `archiwista-test` removed from the tunnel (M5); `gui` without Archiwista; `archiwista-public` disabled | from outside the name does not answer; at home `https://archiwista.lan` does |
| M7 | the author, Magazyn | a daily SQLite backup of `state.sqlite` (accounts, sharing, the log and the feedback, which `archiwista state export` leaves out) into Magazyn's backed-up space, kept 30 days | the first backup file exists |

No cutover between 01:15 and 06:15 (Obserwator's night), on Saturday after 23:30 (backups), nor while a job of Archiwista runs.

## Risks

- Magazyn's memory: Archiwista with a preview job reaches 1.5–2 GB beside Samba and Apache; M0 decides, and the unit gets `MemoryMax=3G`.
- The VLAN change R2 moves Magazyn's address: the DNS entry and the push target (`magazyn.lan`) move with it, in R2's own window.
- The copy is as fresh as the last push: stations and series of a night appear in Archiwista after that night's push.

## Results

(none yet)
