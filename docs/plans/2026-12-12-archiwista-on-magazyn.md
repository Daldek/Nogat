# Plan: Archiwista on Magazyn, the server that holds the data

Approved: 2026-12-12, the author's request („Archiwista ma przejść na komputer «Magazyn», gdzie faktycznie są przechowywane wszystkie dane.”) and his answers to questions 1 to 3 the same day: 1. he prepares Magazyn himself from a written runbook („Sam, z instrukcją”); 2. Obserwator's data root reaches Magazyn as a copy pushed from the private host („Kopia wysyłana z tego komputera”); 3. Apache on Magazyn ends TLS for the home network („Apache na Magazynie”). His runbook, in Polish and private (addresses, accounts), is `runbooki/ARCHIWISTA-MAGAZYN.md` on Magazyn's share `agent-tmp` (`/mnt/magazyn/agent-tmp/runbooki/` on the private host).

Amends `2026-12-08-public-edge-host.md` decision E5 and step A5: Archiwista leaves the private host for Magazyn, and still answers on the home network only. Revised the same day after the author's account of Magazyn: the services' data move out of the share `agent-tmp` (`/magazyn/agent-tmp/` there, a name that says temporary) into `/magazyn/data/`, Archiwista runs under the author's own account on Magazyn, and the author and the agent go through the steps together in the chat.

Requirements: DEV-13.1 and DEV-18.4 (secrets), DEV-18.5 (backups), the Nogat install contract (rule 3, trusted proxies; rule 10, confined units), Archiwista's ADR-013, ADR-046 and ADR-047 (team mode) and its `docs/USAGE.md`, „Team server”.

## Facts (2026-12-12)

- **Magazyn** (`magazyn.local`, 192.168.88.8; `magazyn.lan`, 192.168.40.8 in the data VLAN after step R2 of the author's VLAN plan): Debian 13 (OpenSSH 10.0p2 Debian-7+deb13u4), Apache 2.4.69 on :80, Samba on :445 with the shares `agent-tmp` (300 GB, 145 GB free, read-write for the private host) and `data` (read-only for it). The agent has no account there. Its CPU, memory and the local paths of the shares are read in step M0.
- **Archiwista today** (`archiwista-public.service` on the private host, 127.0.0.1:8090, `v0.7.3` in `~/data/archiwista-public/app-073`, Kartograf 0.12.0 and Obserwator 3.9.8): team mode, `origin` `https://archiwista-test.debever.pl` through the Cloudflare tunnel with an access rule, `trusted_proxies = ["127.0.0.1"]`; about 900 MB resident. Its store `agent-tmp` names `kartograf = /mnt/magazyn/agent-tmp/kartograf`, `obserwator = /mnt/magazyn/agent-tmp/obserwator` (both on Magazyn's share) and `obserwator_data = /data/nmt/obserwator/data` (on the private host's disk since 2026-12-07); `project_dirs = ["/mnt/magazyn/agent-tmp/projekty"]`. Its data directory is 3.4 GB: `index.sqlite` 1.7 GB, `previews/` 1.6 GB, `state.sqlite` 288 KB (accounts, sharing, the action log, feedback: not rebuildable).
- **Absolute paths are stored**: the project `kaczawa` records its Kartograf store as `root: /mnt/magazyn/agent-tmp/kartograf`, and the index holds every file under the same paths. Hydrograf's bootstrap reads the same project from the private host's mount.
- **The national NMT 5 m download** (`nmt5-part1`) writes the Kartograf store from the private host over CIFS with the old Archiwista app's Kartograf until it reaches 95 GB.

## Decisions

| ID | Decision |
|---|---|
| M1 | **Archiwista runs on Magazyn** as a user unit of the author's own account there, the account he made for Archiwista and the other services. The share `data` gets `force user` of that account and write access for the private host's account `agent`, so files either side writes stay writable by the other. |
| M2 | **The data move to `/magazyn/data/`, under the same paths everywhere.** `kartograf` (the Kartograf store), `obserwator` (Obserwator's raw root) and `projekty` (Archiwista's projects) move from `/magazyn/agent-tmp/` to `/magazyn/data/` with `mv` on Magazyn; the rest of `agent-tmp` stays. The private host mounts the share `data` read-write at `/magazyn/data` (today read-only at `/mnt/magazyn/data`), so both hosts name every file `/magazyn/data/…` and a project file's store `root` holds on both. The stores hold no absolute path (checked: only `archiwista-project.json` does). The agent repoints the private host's units and scripts (Obserwator's jobs, API and GUI, the backups, CMEMS, the NMT download, Hydrograf) and the project `kaczawa`, with the writers paused. |
| M3 | **Obserwator's data root is pushed** from the private host (answer 2), as in the edge plan's E2 and E3, to `/magazyn/data/obserwator-data`: rsync over SSH after the jobs that change it, a key limited by `rrsync -wo -no-del` to that one directory, no `--delete`, `--delay-updates`. Magazyn opens no connection to the home network, which the data VLAN forbids anyway. The obserwator jobs and every computation stay on the private host. |
| M4 | **Apache ends TLS** (answer 3): a virtual host `archiwista.lan` on :443 with a certificate of the author's own CA, `ProxyPass` to 127.0.0.1:8090 with `ProxyPreserveHost On`, `X-Forwarded-Proto https`, the client address in `X-Forwarded-For` (Archiwista takes the right-most untrusted one), no buffering for job events (Server-Sent Events), a 60 MB body limit; :80 redirects. `origin` becomes `https://archiwista.lan`; `trusted_proxies` stays `["127.0.0.1"]`. The name is a static DNS entry on the MikroTik, moved with Magazyn's address at R2. |
| M5 | **Off the internet.** `archiwista-test.debever.pl` is removed from the tunnel, as the edge plan already decided. The public GUIs' menu „Aplikacje” (`gui` of the private host's `nogat.toml`) drops Archiwista, so no public page links a home-network name; Archiwista's own `nogat.toml` on Magazyn lists the public GUIs and itself. |
| M6 | **The state moves, the index is rebuilt.** With the server stopped, `config.toml` (the new paths and `origin`), `nogat.toml` and `state.sqlite` (accounts, password hashes, sharing, the log, the feedback) go through the share, deleted after the copy; the index and the previews are built again on Magazyn by its first scan, local and faster than over the network. |
| M7 | **One writer of the Kartograf store at a time.** A `flock` taken over CIFS on the private host does not exclude a local `flock` on Magazyn [INFERENCE: Samba does not map a client's whole-file lock onto the server's local `flock`; to be checked, not relied on]. Until `nmt5-part1` ends, Archiwista on Magazyn starts no download job into the store; afterwards the store's downloads go through Archiwista on Magazyn, and a download from the private host into the same store waits for none of Archiwista's to run. |
| M8 | **Rollback** until the tunnel's name is removed: start `archiwista-public` on the private host again (its files are kept unchanged for 14 days). After that, the same, with the state copied back from Magazyn the same way (M6). |

## Steps

| Step | Who, where | Content | Check |
|---|---|---|---|
| M0 | the author, Magazyn | Archiwista `v0.7.3` installed under his account with `uv sync --locked --all-extras`, linger; his account, memory, the disks of `/magazyn/agent-tmp` and `/magazyn/data` and the shares' Samba sections read | the versions 0.7.3, 0.12.0 and 3.9.8 |
| M1 | the agent, the author, the agent | writers paused; the three directories moved and given to his account; the share `data` writable with `force user`; the private host's mount at `/magazyn/data`; the paths repointed, the services restarted, the NMT download resumed | a file written from the private host belongs to his account on Magazyn; the next night runs without an alert |
| M2 | the author, then the agent | the push key (M3); the first full push of the data root | `/magazyn/data/obserwator-data` about the size of the private host's data root |
| M3 | the author, Magazyn and the router | the CA, the certificate, Apache's virtual host (M4), the DNS name | `https://archiwista.lan` answers 503 from Apache with Archiwista stopped, without a certificate warning |
| M4 | the agent, then the author | `archiwista-public` stopped; the settings and the state through the share (M6); the unit started on Magazyn, the index built by its first scan | `archiwista doctor` clean; sign-in with the old account; the map shows the store, the stations and a preview; a `check` job of Kartograf plans |
| M5 | the author, Cloudflare; the agent, the private host | `archiwista-test` removed from the tunnel (M5); `gui` without Archiwista; `archiwista-public` disabled | from outside the name does not answer; at home `https://archiwista.lan` does |
| M6 | the author, Magazyn | a daily SQLite backup of `state.sqlite` (accounts, sharing, the log and the feedback, which `archiwista state export` leaves out) to `/magazyn/data/kopie/archiwista`, kept 30 days | the first backup file exists |

No cutover between 01:15 and 06:15 (Obserwator's night), on Saturday after 23:30 (backups), nor while a job of Archiwista runs.

## Risks

- Magazyn's memory: Archiwista with a preview job reaches 1.5–2 GB beside Samba and Apache; M0 decides, and the unit gets `MemoryMax=3G`.
- The VLAN change R2 moves Magazyn's address: the DNS entry and the push target (`magazyn.lan`) move with it, in R2's own window.
- The copy is as fresh as the last push: stations and series of a night appear in Archiwista after that night's push.

## Results

(none yet)
