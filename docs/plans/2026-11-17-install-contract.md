# Plan: one installation contract for every tool (path C)

Approved: 2026-12-13, the author („Wszystko wg rekomendacji”): questions 1 to 3 as recommended (decided at the end), the contract's rules 1 to 15 and steps S0 to S8. S0 is the author's: he creates the private repository `Daldek/wdrozenia`.

Status: refreshed on 2026-12-13 to the state after Nogat `v0.9.0` and the author's decisions of that day, submitted for approval and approved the same day (above). Drafted on 2026-11-17 after the author chose path C. On 2026-11-18, after nginx2root (five nginx RCEs fixed in 1.31.9, and a Linux SCTP use-after-free that escapes a container to host root), the author delegated the open points to Fable, weighing security, ease of deployment and ease of maintenance equally; Fable's decisions are rules 9 to 13 (review: `~/workspace/wt/logs/fable-install-contract.md`). „[proposed]” marks a proposal; „Superseded” marks earlier text that a later decision replaced, kept for the record.

Requirements: DEV-6.2, DEV-6.3 (uv, `uv sync --locked` in every environment, container builds included), DEV-6.5 (extras), DEV-12.4 (server logs), DEV §18 (`nogat.toml`, directories, variables, `config show`; DEV-18.7, one place for the data), DEV-16.2 (CLA), DOC-1.7 and DOC §2 (README), HUB-7.1 to HUB-7.3 (the `nogat` package), REL (releases), DEV-17.5 and DEV-3.4 (each project in its own session and branch).

Approved plans it builds on, named below by their subject: `2026-12-08-public-edge-host.md` (the edge plan: the Acer, the only host the internet reaches), `2026-12-12-one-place-for-paths.md` (the paths plan: DEV-18.7, `scripts/doctor.py`), `2026-12-12-archiwista-download-schedule.md` (the schedule plan: Archiwista the only downloader), `2026-12-12-archiwista-on-magazyn.md` (the Magazyn plan), `2026-12-12-hydrograf-environments.md` (the environments plan). Their IDs are written with their plan's name; an H or P without one is the environments plan's, an S without one this plan's.

## The author's decisions (2026-11-17)

- Path C: two channels, one contract.
  - **Tools:** Python packages, installed one by one or as the set `nogat`.
  - **Servers:** an image and service templates for every app with a GUI or an API, built from the same released package and lock.
- Linux is the priority. macOS and Windows are wanted for local tools, but not at any cost.
- The system stays open, but its author will commercialise it later: he wants to earn on processing (preparing areas and data) and on operating the whole. He does not want installation made too easy for inexperienced users. The model is Deltares: open code, with some conveniences (built binaries) behind registration.
- The server stack is every server, each GUI's public instance included (Hydrolog's GUI too, as the others): Hydrograf (API, PostGIS, nginx, the bootstrap), Archiwista, the public GUIs of Obserwator and Hydrolog, and their back end (stores, nightly jobs, backups, updates, monitoring). The local tools are the libraries, CLIs and MCP servers a person installs for themselves.
- Images: I2 now (no published images; the Dockerfiles and compose files are public, built images only for clients), I3 later (a private registry, access after registration).
- The licence stays MIT: a copy cannot be prevented or proven anyway.
- Open: where a deployment repository lives. Superseded: answered on 2026-11-18, `Daldek/wdrozenia` („Decided” at the end).

## The author's decisions (2026-12-13)

1. **Short READMEs.** Every README is short and readable, with a clear numbered installation procedure, at most about 80 lines; the details are in USAGE. Done that day on the `develop` of Nogat and of every project with a repository but Obserwator and Archiwista, whose rewrites were in progress (their READMEs on `develop`: 285 and 199 lines); theirs followed later that day (35 and 45 lines), and ECO-115 made it the standard's (standard 1.10). The contract's public part records it as rule 14.
2. **Install scripts only for the author** („Tylko dla mnie”). All automation lives in the private deployment repository `Daldek/wdrozenia`; none is public. This confirms the Deltares model of 2026-11-17: the public sources let a competent administrator install by hand (I2), and the automation stays with the author. „Skrypty (prywatne)” is the script set; rule 15 is its public side. `Daldek/wdrozenia` does not exist yet: on 2026-12-13 GitHub's API answers 404, and `git ls-remote` with the push credentials answers „Repository not found”. Creating it is the author's step S0.
3. **Refresh and submit.** This revision.
4. **Approval** („Wszystko wg rekomendacji”). The plan approved, its three questions answered as recommended: the public sequences that change a deployment become private (question 1); a weekly second copy from Magazyn to the private host's `/data` (question 2); a maintenance window per host (question 3). „Decided” at the end.

## What differs today (2026-12-13)

| Project | Public install (its README on `develop`) | On the author's hosts |
|---|---|---|
| Kartograf | numbered: `uv tool install "kartograf @ git+…@v0.12.0"`; `[gui]` for its page | no server; inside the apps' environments |
| Obserwator | not rewritten yet: `uv tool install "obserwator[cli] @ git+…@v3.2.0"` among 285 lines | private host: `app-398`, a clone at `v3.9.8` with its locked environment; user units `obserwator-public` (GUI, :8060, `obserwator-test`) and `obserwator-api` (REST, :8001, no public name); downloads by `~/.local/lib/obserwator/obserwator-jobs.sh` (evening, night, weekly, current), with `obserwator-backup.sh` and `obserwator-cmems-monthly.sh` beside it; rollback `app-397` |
| Hydrolog | numbered: `uv tool install "hydrolog[gui] @ git+…@v0.14.2"`, then `hydrolog gui serve` | private host: `hydrolog-gui.service` from `app-0142` (a clone at `v0.14.2`, `uv sync --locked --no-editable --all-extras`), :8070, `hydrolog-test`; rollback `~/workspace/Hydrolog-gui` (0.11.1) |
| Archiwista | „Run” among 199 lines: a checkout, `uv sync --locked`, `uv run archiwista serve`; Linux only | private host: `archiwista-public.service` from `app-073` (a clone at `v0.7.3`), :8090, `archiwista-test` behind an access rule; Magazyn: `archiwista.service`, a user unit of `piotrek` from `~/archiwista/app-073`, 127.0.0.1:8090 behind Apache (`https://archiwista.lan`), no store yet |
| Hydrograf | numbered: `git clone --branch v0.8.4`, `.env`, `docker compose up -d --build` | private host, rootful Docker: `hydro_db` (PostGIS 16), `hydro_api` (`hydrograf-api:0.8.3`), `hydro_nginx` (nginx 1.31.9) from `~/workspace/Hydrograf` detached at `v0.8.3`, with the development override (backend bind-mounted, `--reload`); `hydrograf-test`. Hydroni stopped since 2026-11-28, its data kept |
| Statystyk, Meteorolog, Oceanolog | numbered: `uv tool install "git+…@<tag>"` | none; Statystyk's API inside Hydrolog's GUI |
| Szkarpawa | numbered: `uv pip install` into a project's environment (a library) | none |
| Hydraulik | numbered: `uv tool install 'hydraulik[model,sfincs,rainfall] @ git+…@v0.1.0'` | none; engines in `/data/nmt/engines` |
| Koga, Retman | from `develop`, no tag; Retman with pinned pre-release commits, outside the set | none |
| Goniec, Latarnik | no repository on GitHub yet | none |
| The set | `git clone --branch v0.9.0`, then `uv sync --locked --no-dev --python 3.12` in `release-sets/v0.9.0` | none |

- **Release set `v0.9.0`** (2026-12-13, standard 1.9): Kartograf `v0.12.0`, Obserwator `v3.10.0`, Hydrolog `v0.14.2`, Hydrograf `v0.8.4` (on its own lock), Archiwista `v0.8.0`, Statystyk `v0.2.1`, Meteorolog `v0.1.1`, Szkarpawa `v0.4.0`. None of it is deployed: production stays on `v0.8.0`'s set until the coordinator's deployments, Hydrograf's before Archiwista's (PROGRESS, Next 34).
- **No `nogat` package:** the set installs as an environment, not by `uv tool install nogat` (a deviation from HUB-7.1).
- **Archiwista still runs from a checkout** (a clone at its tag) and is moving to Magazyn. Pending: the Magazyn plan's data copy (M2, M3), `nogat.toml` on both hosts (M4), the schedule in place of the private host's download timers (M5, the schedule plan's W1), the private host's instance retired (M6), the daily state backup (M7).
- **Hydrograf runs in rootful Docker** with the development override, one instance that computes and serves. The environments plan replaces it: test and compute on the private host, production on the Acer, each started by a planned Hydrograf script that reads `nogat.toml` and runs `docker compose` (P4); runs reach production as bundles over Tailscale (H4, H5), and production keeps the current bundle and one before it.
- **Obserwator's and Hydrolog's GUIs run as systemd user units** from `app-NNN` directories, each a clone at its tag with its locked environment. A switch rewrites the unit's path (`sed` or a drop-in) and restarts it.
- **`nogat.toml` and `doctor` exist.** DEV-18.7 (standard 1.9) makes a host's one `nogat.toml` the only place of data paths. The private host's `~/.config/nogat/nogat.toml` has no `data_dir` yet, and its units carry the paths until the Magazyn plan's M4. `uv run scripts/doctor.py [--json]` (Nogat `v0.9.0`) prints the host's directories and DEV-18.7's deviations; it does not yet compare versions with the set, digests or modules (rules 7, 9, 11).
- **Every deployment is written by hand:** a dated directory `~/data/deploy-*` with its own `cutover*.sh`, `snapshot.sh` and `ROLLBACK.md`, backups in `/data/nmt/deploy-backup-*`, one rollback kept per service (the author, 2026-12-12), the record in PROGRESS. „What they replace” lists them.
- **Three hosts.** The private host computes and serves every public name through its `cloudflared`. Magazyn, the NAS (Debian 13, Samba, Apache), runs Archiwista and holds `data_dir`, `/magazyn/data/nogat`. The Acer, the edge (Debian 13 since 2026-12-08; the edge plan's A0 to A6 pending), is to serve Obserwator's GUI and REST, Hydrolog's GUI and Hydrograf's production.
- **Rule 11 on the private host:** `/etc/modprobe.d/disable-sctp.conf` blocks SCTP only; `unattended-upgrades` is not installed.
- **Private runbooks** live on Magazyn's share `agent-tmp`, in `runbooki/`, until `Daldek/wdrozenia` exists.

## The contract [proposed]

A new section of DEV, one rule per point, the same in every project. „Status of the rules” says what DEV and the released tools already cover.

1. **Install.**
   - A tool is a package. `uv tool install "<tool>[<extras>]"` from its tag, later from PyPI (ADOPTION_PLAN phase 6).
   - The server is an extra (`[gui]`, `[api]`), and `<tool> serve` (or the existing `gui serve`) starts it.
   - Archiwista becomes such a package; no app runs from a checkout.
   - [proposed, 2026-12-13] A server outside a container runs from its tag's lock: one directory per version, built by `uv sync --locked --no-dev --no-editable` with its server extra (DEV-6.3); its unit runs the tool from `current`, a link to that directory. Nothing runs from a development checkout.
2. **Configuration.**
   - `nogat.toml` is found through `NOGAT_CONFIG`, with `data_dir`, `cache_dir` and `state_dir` (DEV-18.1, DEV-18.2).
   - Variables are named `<TOOL>_*`. Credentials come from files named by `<TOOL>_*_FILE`, e.g. the admin key.
   - `<tool> config show --json` reports all of it.
3. **Server.**
   - Port `<TOOL>_PORT` with each tool's default (8060 Obserwator, 8070 Hydrolog, 8080 Hydrograf, 8090 Archiwista).
   - `GET /health` with `status`, `version` and its checks.
   - Logs as DEV-12.4: one JSON line per event on stdout.
   - Behind a reverse proxy: trusted proxies set by one variable.
4. **Directories in a container.** `/config/nogat.toml`, `/data`, `/state`, `/cache`, and the uid/gid set by the deployment, so that a share with fixed owners works (the lesson of Hydroni's CIFS share).
   - Superseded in part (2026-12-12; DEV-18.7 part 3, the environments plan's P4): `data_dir` is mounted at its host path, not at `/data`, read-only where the container only reads, so a project file or a sidecar names the same path inside and outside. `/config`, `/state` and `/cache` stay.
5. **Image.**
   - Built in CI from the release tag, with `uv sync --locked` (DEV-6.3) on one base image.
   - Contents: the package with its server extra, no development tools.
   - Labels: the version, the commit and the release set.
6. **Service templates.**
   - A compose file per server, and a systemd unit generated from the same parameters (port, directories, user), e.g. by `nogat service render <tool>`.
   - Hydrograf keeps PostGIS as a second service; its production overlay is the default and the development override a separate file. Superseded (2026-12-12) by the environments plan, H1 and P4: Hydrograf's environments are compose projects started by its own script from `nogat.toml`. Not repeated here.
   - [proposed, 2026-12-13; DEV-18.7 part 3] A unit template names no data directory; it passes only `NOGAT_CONFIG`, when the file is not in its default place.
7. **Backup and update.**
   - Backup: each tool states what to copy. Stores by `rsync -aH` (DEV-18.5), databases by their dump, `state_dir`.
   - Update: change the tag, pull or reinstall, restart, run the tool's smoke command.
   - `nogat doctor` checks the installed versions against the set.
8. **Platforms.**
   - Linux is supported and blocking in CI.
   - macOS and Windows are best effort and non-blocking, for the tools' CLI and the local GUIs (Hydrolog's CI is the model).
   - Servers run on Linux only.

9. **Companion images** (Fable, 2026-11-18). Every image that is not built from a tool (nginx, PostGIS, cloudflared, the Python base image) is written in the compose file or Dockerfile as `name:X.Y.Z@sha256:…`; no floating tag anywhere, `latest` included. Dependabot (`docker` ecosystem, weekly) opens the bump in each repository. `nogat doctor` compares the digest of every running container with the pinned one and reports drift. The pin lives in the project's public compose file (a client's source under I2); an overlay never sets `image:` for a companion.
10. **Containers** (Fable, 2026-11-18). Every service runs as a non-root `user:` (uid/gid from the deployment, rule 4) on a port ≥ 1024, with `read_only: true` and `tmpfs` for what must be written, `cap_drop: [ALL]` (no `cap_add` unless the runbook names the capability and why), `security_opt: [no-new-privileges:true, seccomp:nogat-seccomp.json]` and a `pids_limit`; no `privileged`, no Docker socket, no host network. `nogat-seccomp.json` is Docker's default profile plus a deny of `socket()` with protocol SCTP (132); it lives in Nogat and each project copies it next to its compose file. Hydrograf's nginx uses the unprivileged nginx image on port 8080.
    - **Units.** The systemd unit template sets `NoNewPrivileges=yes`, `RestrictAddressFamilies=AF_UNIX AF_INET AF_INET6`, `SystemCallArchitectures=native`, `PrivateTmp=yes`, `ProtectHome=read-only`, `ProtectSystem=strict` with `ReadWritePaths=` for `data_dir`, `state_dir` and `cache_dir`; options a user unit cannot apply are commented lines for a system unit.
11. **Host** (Fable, 2026-11-18). `/etc/modprobe.d/nogat.conf` disables modules no server needs: `install sctp /bin/false`, likewise `dccp`, `rds` and `tipc`. Unattended OS security updates are on; a kernel update is followed by a reboot in the next maintenance window. `nogat doctor` reports a loaded blocked module, a pending reboot and an unsupported Docker Engine.
12. **Edge** (Fable, 2026-11-18). Each host runs exactly one edge: `cloudflared` (the default where the author operates: no open port, TLS and Access at Cloudflare) or Caddy (where a client exposes port 443 himself). Every server, Hydrograf's nginx included, binds `127.0.0.1` or an internal compose network only and is reached through the edge; Hydrograf's nginx stays an internal server of static files and tiles. The edge is a companion image under rule 9; trusted proxies (rule 3) are the edge's address.
    - Amended (2026-12-08, 2026-12-12): the Acer is the only host the internet reaches (the edge plan, E1 and E5); the private host keeps its connector for Hydrograf until production moves to the Acer (the environments plan, H1 and P5). Magazyn answers the home network only, and its edge is the host's Apache with the author's CA (the Magazyn plan, M5).
13. **Updates** (Fable, 2026-11-18). Dependabot alerts (`pip`, `docker`) are on in every repository, the deployment repository included. CI runs Trivy on each image it builds (S4) and weekly against the latest release tag. A critical advisory (remote code execution or container escape) in a running component is applied within 24 h; everything else in the weekly window (default Tuesday 04:00 Europe/Warsaw, set per instance in the deployment repository). Each update is recorded in the deployment repository's register (date, component, from→to digest, instances).
    - Decided (the author, 2026-12-13; question 3): each host's window lies outside its jobs, as this rule allows. Magazyn: Tuesday 10:00 Europe/Warsaw, since its scheduled night allows no switch between 01:15 and 06:15 (the Magazyn plan). The Acer: Tuesday 04:00. The private host: Tuesday 10:00 until the schedule plan's W1 has moved the download nights to Magazyn, then Tuesday 04:00.
    - Until `Daldek/wdrozenia` exists, the register is PROGRESS's „Deployment and storage”.
14. **README** (the author, 2026-12-13; standard 1.10, ECO-115). Its sections are DOC-2.1's: the title with a one-line description; `## What it is`, what the project does now and for whom; `## Installation`, the prerequisites in one line, then the commands that install one release by its tag, check it and, for an app, start it; `## First use` in three to five steps; `## More`, links to USAGE, the GUI's guide where there is one, the CHANGELOG and the licence; the licence line. At most 80 lines (DOC-1.7). It describes the current state only and cites no ADR, plan, requirement ID or version of the standard; every detail (extras, options, MCP set-up, upgrading, deployment, errors) is in USAGE (DOC-9.4). Its links are absolute (DOC-1.4): a file of its repository as `https://github.com/Daldek/<Project>/blob/main/<path>`, an image from `https://raw.githubusercontent.com/Daldek/<Project>/main/<path>`.
15. **Private automation** (the author, 2026-12-13). A project ships its commands, Dockerfile, compose file and unit templates, and documents installing, updating and backing up in USAGE. It ships no script that installs, updates, rolls back, backs up, restores or moves a deployment: an operator keeps those in a private deployment repository, the author in `Daldek/wdrozenia`. Decided (question 1): private are the sequences that change a deployment (install, update, rollback, backup, restore, a data move, the check after an update); public stay a tool's commands, compose files and unit templates, and a script that only starts the tool, such as Hydrograf's P4 script (it turns `nogat.toml` into compose's variables and runs `docker compose`). Obserwator's `deploy/obserwator-jobs.sh` and `deploy/obserwator-backup.sh` move to `Daldek/wdrozenia` (into `kopia` and a build job), its unit templates call its commands directly, and its USAGE describes the backup in prose (DEV-18.5).

Rejected (Fable, 2026-11-18): exposing each server separately (four TLS endpoints to patch and misconfigure); replacing Hydrograf's nginx with Caddy now (rework of static and tile serving; internal, pinned and unprivileged nginx is enough; revisit in S7); `kernel.modules_disabled=1` (breaks Docker and later drivers); keeping a vulnerable image for rollback (a rollback goes to the previous patched version); a seccomp profile per project (one copied file).

### Status of the rules (2026-12-13)

| Rule | Covered already | Left, and where |
|---|---|---|
| 1 Install | the tools' READMEs install by `uv tool install` from a tag (Koga and Retman from `develop`, Szkarpawa as a library) | Archiwista as a tool: S2; the servers from their tag's lock: S5, S6 |
| 2 Configuration | partly: `nogat.toml` through `NOGAT_CONFIG` with the three directories (DEV-18.1, DEV-18.2); one file per host and no path elsewhere (DEV-18.7, standard 1.9); `config show --json` (DEV-18.6) | credentials from `<TOOL>_*_FILE` (Obserwator and Hydrograf read such files; DEV-18.4 still says variables only): S1 |
| 3 Server | logs as DEV-12.4 in every server (unified logging) | ports, `/health` and trusted proxies where they differ: S3 |
| 4 Directories in a container | amended above | Hydrograf by P4; the others: S4 |
| 5 Image | nothing; Hydrograf alone builds an image, locally from `git archive` of its tag | S4 |
| 6 Service templates | Obserwator ships its job units in `deploy/systemd/`; Hydrograf by its environments plan | the GUIs' and Archiwista's units: S4; until then those kept in `Daldek/wdrozenia` (S5) |
| 7 Backup and update | partly: `rsync -aH` (DEV-18.5); every backup under `<data_dir>/backup/<tool>` (DEV-18.7); Obserwator's backup script and timer; `scripts/doctor.py` for the directories | the versions against the set: S8; backup and update as scripts: S5 |
| 8 Platforms | Windows non-blocking in every repository (ECO-097) | nothing |
| 9 Companion images | Hydrograf's compose pins PostGIS and nginx by digest, with Dependabot (2026-11-18) | the drift check: S8 |
| 10 Containers and units | Hydrograf's containers with `no-new-privileges` and `cap_drop: ALL`; the user units with what a user unit can apply (2026-11-18), Magazyn's `archiwista.service` too | the rest, Hydrograf's nginx on the unprivileged image included: S4 |
| 11 Host | SCTP blocked on the private host | `dccp`, `rds`, `tipc` and unattended upgrades on each host: the author as root, S6; doctor's checks: S8 |
| 12 Edge | amended above | the Acer by the edge plan; Hydrograf's production by P5 |
| 13 Updates | the windows decided, per host (2026-11-18, 2026-12-13) | the windows in each host's inventory and the register: S0, S5 |
| 14 README | done on `develop` of every project with a repository; DOC-1.4, DOC-1.7 and DOC-2.1 of standard 1.10 (ECO-115) | nothing |
| 15 Private automation | nothing | S1, S5; Obserwator's two `deploy/` scripts into `Daldek/wdrozenia`: S5, its unit templates: S4 |

## Images and openness

With MIT code, a closed image is a speed bump, not a protection: anyone can build it from the Dockerfile. The value the author sells is elsewhere:
- prepared areas and data sets (the bootstrap of a region, curated stores);
- running and updating the whole;
- support and the domain knowledge.

The private scripts (decision 2 of 2026-12-13) belong to the second.

| Option | Who gets images | Fits |
|---|---|---|
| I1 | Public images for every server (GHCR) | the portfolio; easiest for anyone, competitors included |
| I2 | No published images: the Dockerfiles and compose files are public, a user builds them; built images only for clients | a competent administrator installs it, an inexperienced user does not; no infrastructure |
| I3 | Images in a private registry; access tokens issued after registration, by hand at first (the Deltares model) | lead collection and control; a little upkeep per token |
| I4 | Public images of the local tools for the portfolio; the server stack as I2 or I3 | a demo for everyone, the operational stack for clients |

Chosen (the author, 2026-11-17): I2 now for every server, Hydrolog's GUI included, then I3. CI builds every image (S4) to prove it builds, and publishes none; a client gets an image by the deployment, later from the private registry.

The licence stays MIT (the author, 2026-11-17). The CLA of DEV-16.2 is still needed before outside contributions, as DEV §16 requires.

## Skrypty (prywatne)

The script set of `Daldek/wdrozenia` (decision 2 of 2026-12-13; step S5). Seven commands replace the hand-written deployments; their names and messages are Polish, as the runbooks.

The repository:
- `bin/`: the scripts;
- `hosty/<host>/`: the host's `nogat.toml`, its inventory (the members and extras it installs, its apps, the directory of their `app-<version>` directories, its windows) and its units as installed;
- `instancje/<host>/<app>.toml`: an instance's settings (unit, account, port, extra, trusted proxies, retention); no secret: credentials stay in the service account's `~/.config/nogat/secrets/` (DEV-18.4);
- `runbooki/`: the Polish runbooks, moved from Magazyn's `agent-tmp/runbooki/`;
- `rejestr.md`: the register of updates (rule 13).

Common rules:
- A script runs on the host it changes. It reaches no other host, except in the approved direction from the private host to the Acer and to production (the edge plan's E2, the environments plan's H5).
- A second run with the same inputs changes nothing and says so.
- One JSON line per step to the journal; exit 0 or 1. `serwer`, `cofnij` and `odtworz` add a line to `rejestr.md`.
- Bash with `set -euo pipefail`, checked by `shellcheck` in the repository's CI.
- On Magazyn the author runs them, as today (the only account there is his); on the private host and the Acer, the agent.

### `narzedzia`: the local tools at a release set

- **Purpose:** the tools of one release set on a host:
  1. uv at the version the repository pins;
  2. `uv tool install` of each member with a command a person runs (Kartograf, Obserwator, Hydrolog, Statystyk, Meteorolog), at the set's tag with the set's extras, constrained to the set's third-party versions (`--constraints`, exported from the set's `uv.lock`);
  3. the host's `nogat.toml` from `hosty/<host>/`;
  4. doctor: `uv run --locked --no-dev scripts/doctor.py` in Nogat at the set's tag.
- **Inputs:** `--zestaw vX.Y.Z` (default: the set the repository pins); the host's inventory, which may add a released tool outside the set by its tag (Hydraulik `v0.1.0`, Oceanolog `v0.2.0`), never a branch.
- **Host:** the private host (the agent); the author's Mac, best effort (rule 8). Magazyn and the Acer run apps only, which carry their own environments (`serwer`).
- **Idempotence:** a member at its tag is skipped, another version reinstalled; `nogat.toml` is written when missing, otherwise compared and the difference printed, replaced only with `--zapisz`; doctor writes nothing.
- With the `nogat` package (HUB-7.1, S7) the loop becomes one `uv tool install` of `nogat`.

### `serwer`: install or update a server app, with its unit

- **Purpose:** one app at one tag on its host:
  1. checks: the tag is annotated and in the set the host follows, or approved outside it (recorded in the register); the time is outside the host's windows (today no switch between 01:15 and 06:15, on Saturday after 23:30 or while a job of the app runs; on the private host also not at minutes 12 to 21, while `current` polls); the disk has room;
  2. `kopia --przed <app>`;
  3. `app-<version>` built from the tag's lock (rule 1) beside the current one, niced and memory-limited, with its `uv pip freeze` recorded;
  4. the new version started on a spare port with throwaway state and checked by `sprawdz` (as Hydrolog's preflight of 2026-12-12);
  5. the unit rendered from the project's template (rule 6; until S4 the unit kept in `hosty/<host>/`), passing only `NOGAT_CONFIG`;
  6. `current` pointed at the new directory, the unit restarted, `sprawdz --po`; on a failure `cofnij`, then exit 1;
  7. the previous version kept (one rollback per service), older ones deleted, the register line written.
- **Apps:** `archiwista` on Magazyn (the user unit of `piotrek`, behind Apache); `obserwator` (GUI and REST) and `hydrolog` (GUI) on the private host, on the Acer after the edge plan's A3; `hydrograf` through the environments plan: its compose script (P4) for test and compute on the private host and for production on the Acer, which receives the image that passed in test (`docker save`, sent over the tailnet like a bundle; H5, H6) and its data only as bundles (`import_run`, H4).
- **Inputs:** `<app> <tag>`; `instancje/<host>/<app>.toml`; for Hydrograf `--srodowisko test|obliczenia|produkcja`.
- **Host:** the host that runs the app.
- **Idempotence:** the tag already current with the same unit: nothing to do; an unfinished build is built again; one run at a time (`flock`); production refuses a tag without a passed `sprawdz` in test (H6).

### `cofnij`: back to the kept previous version

- **Purpose:** `current` back to the previous `app-<version>` (Hydrograf: the previous image through P4's script, the previous bundle by `import_run`'s step back), the unit restarted, `sprawdz`.
- It refuses when the update moved a schema the previous version cannot read (Archiwista's index, Obserwator's data root layout, Hydrograf's Alembic revision) and names the `odtworz` of the backup taken before it. It refuses a version the register marks vulnerable (Fable, 2026-11-18).
- **Inputs:** `<app>`; for Hydrograf the environment.
- **Host:** as `serwer`.
- **Idempotence:** with the previous version already current, nothing.

### `kopia`: backup of stores and state

- **Purpose:** what each tool lists (DEV-18.5), into `<data_dir>/backup/<tool>/` (DEV-18.7):
  - stores: weekly hard-link snapshots (`rsync -aH --link-dest`), monthly a full copy with a restore test, as `obserwator-backup.sh` does today;
  - SQLite files (Archiwista's `state.sqlite`, Hydrolog's feedback database): the backup API on a local disk, then copied as a file, since SQLite cannot write over the share from Linux (the paths plan's S0);
  - PostGIS: `pg_dump -Fc`;
  - what in `state_dir` nothing rebuilds: Obserwator's spool, feedback and statistics, Hydrolog's statistics;
  - the host's `nogat.toml` and units, also kept in the repository.
- **Retention:** per tool in the instance file; defaults as today: 8 weekly and 6 monthly (Obserwator's script), Archiwista's state 30 days (the Magazyn plan's M7), a pre-update backup until the next update.
- **Inputs:** `<tool>|wszystko`, `--przed <app>`; timers rendered from the instance files.
- **Host:** where the data lie: Magazyn (Archiwista's state, the stores under `data_dir`), the private host (Obserwator's and Hydrolog's state, Hydrograf's database). The private host pulls what the Acer's users write (the edge plan's E2) and backs it up; Hydrograf's production is rebuilt from its bundles.
- **Second copy** (question 2, decided 2026-12-13): each week the private host pulls from Magazyn to its `/data` disk Archiwista's latest state backup, `projects`, and what the tools list as not downloadable again (DEV-18.5: Obserwator's captures, versions a source has withdrawn); the rest of the raw roots is downloaded again if lost. ZFS snapshots on Magazyn stay the author's option as root.
- **Idempotence:** each run writes one dated directory under a temporary name, renamed when complete; a second run that day replaces only an unfinished one; retention deletes whole dated directories only.

### `odtworz`: restore

- **Purpose:** one tool's state or store from a dated backup, its service stopped: integrity checks (`PRAGMA integrity_check`, `pg_restore --list`, the store's marker file), restart, `sprawdz`. `--cel DIR` restores beside, for the monthly restore test.
- **Inputs:** `<tool> <date> [--cel DIR]`.
- **Host:** as `kopia`.
- **Idempotence:** restoring the same backup again gives the same state; it refuses while the service runs.

### `przenies`: move a store

- **Purpose:** a store to another directory in two passes: `rsync -aH --numeric-ids` while the writers run, then with `--delete` after they stop; the owner set; doctor. The source stays until the author deletes it.
- **Inputs:** `<source> <target> przebieg1|przebieg2`, the owner.
- **Host:** the storage's host, as root; on Magazyn the author.
- **Idempotence:** each pass can run again; the second moves only what changed.

### `sprawdz`: the check after an update

- **Purpose:** whether one app serves the expected version and its main answers:
  - Obserwator: the GUI's session, REST's `/health`, providers and datasets;
  - Hydrolog: the server document, the terms, a hydrograph with PMAXTP;
  - Archiwista: the page with its proxy's headers, the sign-in methods, `archiwista doctor` without errors;
  - Hydrograf: `/health`, `/api/v1/server`, a delineation, a profile and a hydrograph job at the catalog's example point;
  - every app: its public name through the edge, and its journal without an error record since the start (DEV-12.4).

  `--przed` and `--po` save the served documents without their versions and compare them; `--przegladarka` adds a headless page check.
- **Inputs:** `<app> [--wersja X] [--port N] [--przed|--po] [--przegladarka]`.
- **Host:** where the app runs; the public names from the private host.
- **Idempotence:** read-only.

### What they replace (on disk, 2026-12-13; this plan changes none of them)

- `serwer` and `cofnij`:
  - 25 `cutover*.sh` in 11 of the 19 directories `~/data/deploy-*`. Obserwator: `deploy-2026-11-29b/`, `deploy-2026-11-30/`, `deploy-2026-12-02/`, `deploy-2026-12-03-obserwator/` (`cutover.sh`), `deploy-2026-12-07-obserwator/` (`cutover.sh`, `cutover-370.sh`, `cutover-380.sh`), `deploy-2026-12-08-obserwator/` (`cutover-381.sh` to `cutover-398.sh`, 11 files). Hydrograf: `deploy-2026-12-02-hydrograf/cutover.sh`, `deploy-2026-12-03-hydrograf/cutover.sh`, `deploy-2026-12-12-v080/cutover-hydrograf.sh`. Hydrolog: `deploy-2026-12-03-hydrolog/cutover.sh`, `deploy-2026-12-12-v080/cutover-hydrolog.sh`. Archiwista: `deploy-2026-12-03-archiwista/cutover.sh`, `deploy-2026-12-12-v080/cutover-archiwista.sh`;
  - Archiwista's `deploy.sh` in `deploy-2026-12-07-archiwista-070/` and `deploy-2026-12-08-archiwista-071/`, and `/data/nmt/agent-tmp/rel/arch060/deploy-a.sh`, `deploy-b.sh`;
  - the 18 `ROLLBACK.md` in `~/data/deploy-*` and the `ROLLBACK.txt` in `~/data/archiwista-public/backup-*`, `~/data/obserwator-public/backup-2026-11-21/` and `/data/nmt/hydrograf-backup-*`: the register and `cofnij`;
  - on Magazyn's share, `runbooki/pliki/instaluj.sh`, `env.sh`, `archiwista.service`, `config.toml` and `nogat-magazyn.toml`: the instance and host files;
  - the `app-NNN` directories stay, as the layout `serwer` keeps: `~/data/obserwator-public/`, `~/data/hydrolog-public/`, `~/data/archiwista-public/`, Magazyn's `~/archiwista/`.
- `sprawdz`: the 10 snapshot scripts in `~/data/deploy-*` (`snapshot.sh` in nine directories, `deploy-2026-12-12-v080/hydrograf_snapshot.sh`) and the 11 browser checks `*_check.py` there.
- `kopia` and `odtworz`: `~/.local/lib/obserwator/obserwator-backup.sh` (from Obserwator's `deploy/`, timer `obserwator-backup`); the hand-made backups before each deployment, in `/data/nmt/deploy-backup-*` (21 directories) and `~/data/archiwista-public/backup-*` (8); the Magazyn plan's planned state backup (M7).
- `przenies`: `runbooki/pliki/kopiuj-dane.sh` on Magazyn's share `agent-tmp` (`/mnt/magazyn/agent-tmp/runbooki/pliki/` on the private host), written for the Magazyn plan's M2 and M3.
- Archiwista's schedule, not a script: `obserwator-jobs.sh`'s `evening`, `night` and `weekly` (`~/.local/lib/obserwator/obserwator-jobs.sh`, 670 lines, installed from `app-398/deploy/`; copies in `app-395` and `app-397`) and `~/.local/lib/obserwator/obserwator-cmems-monthly.sh` (the schedule plan's D9). Obserwator 3.10.0 removed the three from its `deploy/obserwator-jobs.sh` (402 lines, `build` and `current` left); the schedule plan's W1 turns the schedule on. What remains (`build`, `current`) becomes a build job of `Daldek/wdrozenia` (question 1), with `obserwator-analyses.sh`, which was never public.
- Moved into the repository unchanged, not replaced: `~/.local/lib/nogat-notify/` (`daily-check.sh`, `telegram-notify.sh`, `traffic-summary.py`), `~/.local/lib/nogat-resume/` (`resume-jobs.sh`, `wait-for-jobs.sh`, `backfill-national.sh`), Magazyn's `runbooki/pliki/https.sh`, `archiwista-apache.conf` and `pomiar-pamieci.sh`, and the runbooks `RUNBOOK.md`, `ARCHIWISTA-MAGAZYN.md`, `VLAN-PLAN.md`, `network-2026-12-08.md`, and `KONTA.md` if it holds no secret.
- Not replaced by a script: the one-off jobs in `~/data/deploy-*` (`backfill*.sh`, `analyses*.sh`, `series-build.sh`, `cmems-*.sh`, `meteo-details.sh`, `pig-import.sh`, `o3-telemetry-backfill.sh`, `smhi-meteo-392.sh`, `env.sh`, `d4env.sh`) and `~/data/obserwator-310/build.sh`. A backfill or a one-off download becomes an Archiwista download job (the schedule plan's D8), a build an Obserwator command.

## Steps [proposed]

| Step | Who, where | Content | Needs | Check |
|---|---|---|---|---|
| S0 | the author, GitHub | `Daldek/wdrozenia`, private and empty, Dependabot alerts on; a read-only deploy key for each host that runs its scripts (the private host, Magazyn, the Acer) | approval | `git ls-remote` answers on each host |
| S1 | Nogat | an ECO decision and the DEV section of rules 1 to 15; DEV-18.4 for credential files; DEV-18.7 part 1's exception for the weekly second copy (question 2); the registry's `interfaces` name the server extra and the image; standard 1.10 | approval | the hub gate |
| S2 | Archiwista | `uv tool install "archiwista[obserwator] @ git+…@<tag>"` runs it, with `archiwista serve` as today; the checkout is for development only; its README's numbered installation says so | S1 | on a clean account the installed tool serves and `archiwista doctor` reports no error |
| S3 | Obserwator, Hydrolog, Archiwista, each in its own branch; Hydrograf by P4 | rules 2 to 4 where they differ: credential files, `/health`, trusted proxies, `config show` fields | S1 | each project's contract tests |
| S4 | each server | rules 5, 6 and 10: a Dockerfile from the release tag and a compose file (Hydrograf's are its P4 projects); a unit template that passes only `NOGAT_CONFIG`; CI builds each image and publishes none (I2) | S1, S3 | CI builds the image; a unit from the template starts the server on a test account |
| S5 | `Daldek/wdrozenia`, the agent | the scripts of „Skrypty (prywatne)” on today's layout (`app-NNN`, the units as installed); the hosts' `nogat.toml`, inventories and instance files; the runbooks moved from `agent-tmp/runbooki/`; `rejestr.md`, starting with the deployments PROGRESS records since 2026-11-16 | S0 only: the scripts take up S2 to S4 as each lands | a second run of each script changes nothing; `serwer` then `cofnij` on a test instance of each app; `kopia` then `odtworz --cel` on a sample; `narzedzia` installs `v0.9.0` with its constraints on a clean account |
| S6 | the hosts: the agent; on Magazyn and as root the author | every deployment after S5 by the scripts; the hand-made units replaced by those of `hosty/`; no new `~/data/deploy-*`; rule 11 on each host | S5; on each host its own plan: the Magazyn plan's M4 to M7 with the paths plan's S5 and the schedule plan's W1, the edge plan's A2 to A6, the environments plan's P4 and P5 | `sprawdz` passes after each deployment; doctor reports no deviation; `rejestr.md` holds each entry |
| S7 | later | PyPI names `nogat-<project>` (ADOPTION_PLAN 6.1); `nogat service render` replaces Hydrograf's P4 script and the units `serwer` fills in; `narzedzia` installs `nogat` | the `nogat` package (HUB §7) | none yet |
| S8 | Nogat | `scripts/doctor.py` gains rule 7 (the installed members against the set), rule 9 (a running container's digest against its pin) and rule 11 (a blocked module loaded, a pending reboot, Docker Engine's version); `nogat doctor` with the package | S1 | on the private host it lists the members against `v0.9.0` and the SCTP block |

Order: S0, then S5, then S6; S1, then S2, S3 and S8; S3, then S4; S2 to S4 reach S6 as each lands. The deployments of `v0.9.0` (Hydrograf's before Archiwista's), the move to Magazyn and the edge's steps do not wait for this plan; S6 takes over at the first deployment after S5.

Superseded (2026-12-13): the 2026-11-17 rows S5 („the combined compose of the server stack, the overlays of each instance (the author's, Hydroni, later a client's; no secrets), backup, update and restore runbooks in Polish”) and S6 („the author's machine: production moved to the contract: the stack of S5; Hydrograf without the development override”). There are three hosts instead of one machine, Hydroni is stopped since 2026-11-28, Hydrograf follows its environments plan, and the runbooks gain scripts. S1 to S4 and S7 keep their content, in today's names.

## Deployment repository and service templates (the author's decision, 2026-11-17)

- **One private repository**, e.g. `Daldek/wdrozenia`, for everything about running instances:
  - the combined compose of the server stack;
  - each instance's overlay and settings, with secrets kept outside Git;
  - the Polish runbooks: install, backup, update, restore;
  - the register of references.

  It answers C3 and C4 of the portfolio plan in one place. It is private because instances and clients are not public. Nogat's „computes nothing itself” stays true.

  2026-12-13: it also holds every script (decision 2, „Skrypty (prywatne)”), and it does not exist yet (S0). Superseded in part: only Hydrograf runs in containers and the other servers run as user units on three hosts, so the repository holds each host's units and inventory and Hydrograf's environments instead of one combined compose.
- **What a client needs from public sources stays in each project:** its Dockerfile, compose file, systemd unit template and English install section. A competent administrator can therefore build and run any server without the private repository (I2). The private repository adds the combination, the data and the operating knowledge, which is what the author sells. 2026-12-13: the install section is the README's numbered procedure (rule 14), its details in USAGE.
- **No `nogat service render` command now.** Each server's repository ships its own unit template next to its compose file; the deployment repository fills them in. A command in the `nogat` package (HUB-7.3) waits until the same filling-in repeats by hand for several instances. 2026-12-12: Hydrograf's compose script (the environments plan's P4) does this filling-in for Hydrograf until then (S7).

## Versions

The author's decision (2026-11-17): the contract is split by what an update can break, and none of it enters the patch releases now being prepared, whose scope is closed. The contract is the release after them. Superseded in part: those patches were released and deployed on 2026-11-18; the contract enters each project's next release after S1.

- **Additive, as a patch or with no release at all:**
  - files that do not change the installed package: Dockerfiles, compose files, unit templates, install documentation;
  - fixes of the author's deployment (Hydrograf's development override; done in the deployment repository); 2026-12-13: by the environments plan's P4 instead;
  - new variables and `/health` where they only add, the old names still working.
- **A minor release:** whatever renames or moves something, or changes how a tool is installed or started:
  - Archiwista as a package;
  - renamed variables or directories.

| Project | Release with the contract (2026-12-13) | Why |
|---|---|---|
| Nogat | standard 1.10 (HUB-6.1); `nogat` 0.10.0 with the next set if a member takes a minor | a new DEV section and DOC changes; HUB-7.4 counts a member's minor bump in `0.y` as major |
| Archiwista | 0.9.0 | S2 changes how it is installed and started (REL-1.1: in `0.y.z` a minor bump may break) |
| Hydrograf | its next minor, with the environments plan's P1 to P4 | P4 changes how it is started; S3 and S4 come with it |
| Hydrolog | the next patch if every change is additive, else 0.15.0 | S3 and S4 for its GUI |
| Obserwator | 3.10.x or 3.11.0 if additive; 4.0.0 only if something is renamed (from 1.0 only a major bump may break) | [proposed] additive: its names already follow `OBSERWATOR_*` and DEV §18; moving its `deploy/` scripts out (question 1) changes no installed file |
| Kartograf | none, unless `config show` needs a field | it has no server |
| `Daldek/wdrozenia` | its own tags | a companion image bump is a patch tag (below) |

Superseded: the targets of 2026-11-17 (standard 1.1, `nogat` 0.2.0, Archiwista 0.4.0, Hydrograf 0.6.0, Hydrolog 0.9.0, Obserwator 3.0.2 or 3.1.0), passed by the releases since.

A companion image bump (rule 9) changes only the compose file: a commit in the project, without a release, and a patch tag of the deployment repository (Fable, 2026-11-18).

Order: the current patches first (Kartograf 0.8.1, Obserwator 3.0.1, Hydrolog 0.8.1, Hydrograf 0.5.1, Archiwista 0.3.1), unchanged; then the contract on each `develop` as the next release; then a candidate and the next `nogat`. Superseded in part: the patches were done on 2026-11-18; the rest stands.

## Questions (answered 2026-12-13)

1. **Which public scripts become private (rule 15).** Public today: Obserwator's `deploy/obserwator-jobs.sh` (from 3.10.0 only `build` and `current`), `deploy/obserwator-backup.sh` and its unit templates in `deploy/systemd/`; Hydrograf's compose files and its planned compose script (P4). Recommended: private are the sequences that change a deployment (install, update, rollback, backup, restore, a data move, the check after an update); public stay a tool's commands, compose files and unit templates, and a script that only starts the tool (P4's script turns `nogat.toml` into compose's variables and runs `docker compose`). Obserwator's two scripts then move to `Daldek/wdrozenia` (into `kopia` and a build job), its templates call its commands directly, and its USAGE describes the backup in prose (DEV-18.5). Alternative: every script becomes private, P4's included; a client then starts Hydrograf from a hand-written `.env`, as its README does today.
2. **A second copy outside Magazyn.** Every backup lies under `<data_dir>/backup/` on Magazyn (DEV-18.7 part 1), so what lives only on Magazyn (Archiwista's state and its backups, the projects, the raw roots) has no copy on another machine; the private host's originals already have theirs on Magazyn. Recommended: each week the private host pulls to its `/data` disk Archiwista's latest state backup, `projects`, and what the tools list as not downloadable again (DEV-18.5: Obserwator's captures, versions a source has withdrawn); the rest of the raw roots is downloaded again if lost. S1 writes this exception into DEV-18.7 part 1. ZFS snapshots on Magazyn stay the author's option as root. Alternative: no second copy for now.
3. **Magazyn's maintenance window.** Rule 13's Tuesday 04:00 falls in Magazyn's scheduled night, when the Magazyn plan allows no switch (01:15 to 06:15). Recommended: Tuesday 10:00 on Magazyn, and on the private host until the schedule plan's W1 moves the nights off it; Tuesday 04:00 on the Acer and, after W1, on the private host. Alternative: one window on every host, Tuesday 10:00, which the public GUIs' users notice.

Decided (the author, 2026-12-13, „Wszystko wg rekomendacji”): questions 1 to 3 as recommended, and the alternatives fall. Rule 15 carries question 1, `kopia` and S1 question 2, rule 13 question 3.

Settled (2026-11-18, the former question 1): the first client's port 443. The author has no client yet, so S4 ships the `cloudflared` edge only; the Caddy variant of rule 12 is written when a client exposes his own port 443.

Decided (the author, 2026-11-18): the maintenance window of the author's instances is Tuesday 04:00 Europe/Warsaw (rule 13). The same day, on the author's approval, Hydroni's nginx moved to 1.31.9 (Hydrograf's the same day), the public user units of Obserwator, Hydrolog and Archiwista got the confinement of rule 10 that a user unit can apply (`NoNewPrivileges`, `RestrictAddressFamilies`, `SystemCallArchitectures`, `LockPersonality`, `RestrictRealtime`), and Hydrograf's `develop` pins its images by digest with Dependabot for them (rules 9, 13). The containers of Hydrograf and Hydroni already ran with `no-new-privileges` and `cap_drop: ALL`.

Decided (the author, 2026-11-17): I3 starts with the first client. The portfolio plan's demo (P4) runs on an instance the author hosts, or the author deploys it himself. The deployment repository and the service templates as recommended above.

Decided (Fable for the author, 2026-11-18): the deployment repository is `Daldek/wdrozenia`, private, with Dependabot on. Registration under I3 is by hand with the first client: the author issues a read-only, package-scoped GHCR token valid one year and records it in the register; no form until a third client asks.
