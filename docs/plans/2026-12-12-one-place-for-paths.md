# Plan: one place for the data and one place for their paths

Approved: 2026-12-12, the author („ok, wg rekomendacji”): questions 1, 2 and 4 as recommended, question 3 answered the same day; the rule and steps S0 to S5 below.

Requirements: DEV-18.1, DEV-18.2, DEV-18.5, DEV-18.6, DEV-19.2, the install contract (`2026-11-17-install-contract.md`, rules 2, 4, 6 and 10), Archiwista's ADR-033 and A-ADR-049, Hydrograf's ADR-067, Obserwator's ADR-017.

## The author's requests (2026-12-12)

- „Najpierw zaplanuj ujednolicenie tego jako standardu. Chcę mieć to maksymalnie proste i przejrzyste.” It came while planning the move of the data from `/magazyn/agent-tmp/` to `/magazyn/data/nogat/` ([`2026-12-12-archiwista-on-magazyn.md`](2026-12-12-archiwista-on-magazyn.md)), when the paths turned out to be set in many places.
- „To rozwiązanie będzie mi dublować miejsca, a zależy mi na 1 centralnej lokalizacji na wszystkie dane.” It answered the first draft, which kept Obserwator's data root on the private host's disk (a second base, `local_dir`) and pushed a copy of it to Magazyn for Archiwista.

## Facts (2026-12-12)

- **No tool hard-codes a path.** No `/mnt/magazyn` or `agent-tmp` in the sources of Obserwator, Kartograf, Archiwista or Hydrolog. Each tool resolves its directories as DEV-18.1 and DEV-19.2 say: option, `<TOOL>_<KEY>`, `[<tool>]` of `nogat.toml`, `[nogat]` of `nogat.toml`, default `<data_dir>/<tool>`.
- **The deployment does not use the shared file for paths.** The private host's `nogat.toml` has no `data_dir` and no tool's root. The paths are set instead in:
  - six systemd units of Obserwator, as `OBSERWATOR_RAW_ROOT` and `OBSERWATOR_ROOT`, two of them also in `ReadWritePaths`;
  - two scripts (CMEMS monthly, the national services' backfill), as `export`;
  - Archiwista's own `config.toml` (`[[stores]]`, `project_dirs`);
  - the project file `archiwista-project.json`, whose `stores[].root` is absolute;
  - Hydrograf's compose variables (`HYDROGRAF_DATA_PATH`, `HYDROGRAF_CACHE_PATH`, `DEM_DIR`, …) and Hydroni's env file;
  - one-off scripts (the NMT download's `--root`).
- **The data lie in two places today.** On Magazyn's share `agent-tmp`: Kartograf's store, Obserwator's raw root, Archiwista's projects, the backups. On the private host's disk: Obserwator's data root (27 GB, moved there on 2026-12-07 „żeby zwolnić miejsce” when the share had 100 GB; `/magazyn/data` now has 2.4 TB free), Koga's store, the models, Hydrograf's data.
- **Magazyn's Samba refuses byte-range locks** (tested 2026-12-12 from the private host on `agent-tmp`): `flock` works, `lockf` answers `EACCES`, and SQLite cannot write a row (`database is locked`). First found on 2026-10-07; the author took the diagnosis of the server on himself then. Every SQLite and GeoPackage written on a share fails until it is fixed: Obserwator's catchments GeoPackage, Hydrolog's and QGIS's GeoPackages, Archiwista's index if it ever lay there.
- **Archiwista never takes a producer's default root** (ADR-033: offered in the wizard, never used); it reads its stores only from its own `config.toml`.
- **A project file names its stores by absolute path**, so moving a store breaks every project until `archiwista project-store` rewrites it, and Hydrograf's bootstrap reads that path.

## The rule [proposed]

One new rule in DEV §18, with four parts.

**DEV-18.7 One place for the data, one file for its paths.**

1. **One place for the data.** A deployment keeps every store, every project and every backup under one directory, `[nogat] data_dir`, on the storage that holds the data (a NAS or a server's disk), and nowhere else. One exception, by the author's decision of 2026-12-12 ([`2026-12-12-archiwista-download-schedule.md`](2026-12-12-archiwista-download-schedule.md), R2 and R3): a store built from others (Obserwator's data root) lives on the disk of the host that builds and serves it, under `[obserwator] root`, and its one copy under `data_dir` is both its backup and Archiwista's view of it. On a host only what can be rebuilt lies outside `data_dir`, under `cache_dir` and `state_dir` on a local disk: caches, indexes, databases (PostGIS, Archiwista's index), scratch (`TMPDIR`), container images.
2. **Fixed names.** Every store has one name under `data_dir`:

   | Store | Path under `data_dir` |
   |---|---|
   | Kartograf | `kartograf` |
   | Obserwator, raw root | `obserwator-raw` |
   | Obserwator, data root (its copy; the building host keeps the working one) | `obserwator` |
   | Archiwista's projects | `projects` |
   | Koga | `koga` |
   | Hydraulik's models | `models` |
   | backups | `backup/<tool>` |

   A `[<tool>] root` in the same file moves one store elsewhere; it is the exception, and `nogat doctor` lists it.
3. **One file per host, the same path on every host.** A host's `nogat.toml` sets `data_dir`, and nothing else names a data directory: units, scripts, compose files and the apps' own settings name none. A unit passes only `NOGAT_CONFIG` when the file is not in its default place. Every host that reaches the storage mounts it at the same absolute path, so a project file, a sidecar or a log written on one host names a file the other host finds. The `<TOOL>_<KEY>` variables and the options stay for a person's one-off command, for tests and for containers (install contract rule 4).
4. **Visible.** `<tool> config show --json` reports each directory with its source (DEV-18.6, already). `nogat doctor` prints one table of the host's directories, and reports as a deviation a directory set outside `nogat.toml` in a running service, a store outside `data_dir`, and a store on a share that refuses byte-range locks.

Why: one place to back up and to look for data, one line to change when the storage moves, and a project that survives the move.

**A tool installed alone** (the author's question of 2026-12-12) needs no `nogat.toml`. As DEV-18.1 already says, each tool reads the file with `tomllib` if it exists and works without it and without the `nogat` package; with no file, `data_dir` is `platformdirs.user_data_path("nogat")` (`~/.local/share/nogat` on Linux), so Obserwator alone keeps `~/.local/share/nogat/obserwator-raw` and `~/.local/share/nogat/obserwator`. A person who wants another place writes a file with the one table `[obserwator]` (or `[nogat] data_dir`), or uses the option or the variable for a command. DEV-18.7 binds a deployment, the servers and timers an operator runs, not a person's own command line. No tool depends on another for its paths: Archiwista reads its producers' roots (question 1) only because it imports those producers anyway.

## What it costs

- **Speed.** Nothing heavy reads over the network: the computing host builds and serves from its own disk, and reads the raw root over the share only for new versions.
- **Locks.** None across hosts: Archiwista on Magazyn is the only writer of the raw roots ([`2026-12-12-archiwista-download-schedule.md`](2026-12-12-archiwista-download-schedule.md), R1), and the computing host the only writer of its data root, of the copy's push and of its captures' spool, which stays in its `state_dir` until the author decides on it (its D5).

## What changes in the tools

| Project | Change | Size |
|---|---|---|
| Nogat | DEV-18.7; the table of names in DEV-18.2; `nogat doctor`'s table and deviations; the install contract's unit template passes only `NOGAT_CONFIG` | small |
| Archiwista | questions 1 and 2 | medium |
| Hydrograf | its stores (DEM, project) from `data_dir`, its database and tiles under `cache_dir`/`state_dir` | medium, with the install contract |
| Obserwator | by [`2026-12-12-archiwista-download-schedule.md`](2026-12-12-archiwista-download-schedule.md) | small here |
| Kartograf, Hydrolog, Koga | nothing: `<data_dir>/<name>` already | none |
| Magazyn (the author) | Samba with byte-range locks (S0), for the GeoPackages and SQLite files a person opens on the share | small |
| The private host | one `nogat.toml` with `data_dir = "/magazyn/data/nogat"` and `[obserwator] root` on its disk; the variables removed from six units and two scripts; Archiwista's `config.toml` without paths | one maintenance window |

## Questions for the author

1. **Archiwista's stores.** Today a store is a table in Archiwista's `config.toml` with three paths. Recommended: Archiwista takes its one default store from the producers' roots in `nogat.toml` and its project directory from `<data_dir>/projects`; `config.toml` keeps only further stores a person adds by hand. This reverses ADR-033 („never use the default root”). Alternative: Archiwista keeps its table, written once by its wizard from `nogat.toml`; then a move means editing two files.
2. **A project's store path.** Recommended: `stores[].root` becomes optional in `archiwista-project/1` (within version 1: a reader that finds no `root` takes the host's root of that producer); Archiwista stops writing it, and Hydrograf reads the same way. A project then moves with its storage. Alternative: keep the absolute path and rely on part 3 (the same path everywhere); simpler in code, but every move of the storage rewrites every project.
3. **One base or two.** Answered by the author on 2026-12-12: one central place for all data (part 1); the draft's `local_dir` is dropped; Obserwator's data root stays on the computing host with its copy under `data_dir` ([`2026-12-12-archiwista-download-schedule.md`](2026-12-12-archiwista-download-schedule.md), R2, R3).
4. **Environment variables in deployments.** Recommended: forbidden for paths (part 3), so the file is the only answer to „where is it”. Alternative: allowed, reported by `nogat doctor`; less work now, but the question has two answers again.

## Steps [proposed]

| Step | Project | Content | Check |
|---|---|---|---|
| S0 | Magazyn (the author), the private host (the agent) | Samba gives byte-range locks (`testparm -s`: `locking`, `posix locking`, `strict locking`, `kernel oplocks`); then from the private host SQLite writes a row on the share | the test passes |
| S1 | Nogat | DEV-18.7 and the table of names; standard 1.9 | the standard's gate |
| S2 | Archiwista | questions 1 and 2 as answered | a project with no `root` opens on a host whose store moved |
| S3 | Hydrograf | its directories as part 1 says | `docker compose config` shows the store under `data_dir`, the database under `state_dir` |
| S4 | Nogat | `nogat doctor`'s table and deviations | the private host reports no deviation after S5 |
| S5 | the private host and Magazyn, with the author | the move: every raw store to `/magazyn/data/nogat/`, one `nogat.toml` per host, the units and scripts without paths; with step W1 of [`2026-12-12-archiwista-download-schedule.md`](2026-12-12-archiwista-download-schedule.md) | the next night without an alert; Archiwista on Magazyn and the servers on the private host read the same directories |

S5 can come before S2 and S3 with the stores' paths written once more in Archiwista's `config.toml`, the project file and Hydrograf's variables; they go after S2 and S3.

## Results

- S1 (2026-12-12, Nogat `standards/one-place-for-data`, commit `32a36b4`, not merged): DEV-18.7 with its four parts and the paragraph on a tool installed alone; the table of names in DEV-18.2, with `<tool>` for any other tool's store, from which DEV-19.2 and AGI-3.4 take a store's default root; DEV-18.7's dated reasons in ECO-114, as a rule carries no dated facts; standard 1.9 in preparation. Not in S1: `nogat doctor` (S4) and the install contract's unit template, the other Nogat items of the table above. Hub gate: 1,432 passed.
- S1 merged into `develop` (`54b4edc`).
- S0 (2026-12-12, closed without a change): Magazyn's Samba (4.22.11) and ZFS (`nbmand off`, `acltype posix`) grant byte-range locks; what fails from the Linux CIFS client is upgrading a shared lock to an exclusive one on the same range (`EACCES`), an SMB semantics that SQLite needs, so SQLite cannot write over the share from Linux (the „refused byte-range locks” of 2026-10-07 was this, misread by a test that held `flock` and `lockf` on one handle). SMB3 POSIX extensions would lift it, but the mount with `posix` answered `EOPNOTSUPP` after `smb3 unix extensions = yes`, and nothing needs it any more: in this layout no host writes a SQLite file or GeoPackage over the share from Linux (Archiwista writes on Magazyn's disk, the builds on the computing host's, the copy goes by `rsync`). The setting was removed again. From the author's Mac, QGIS created a GeoPackage on the share `data`.
- S4 (2026-12-12, Nogat `feature/nogat-doctor-paths`, not merged): `uv run scripts/doctor.py [--json]`, the part of `nogat doctor` of DEV-18.7 part 4, `nogat doctor` once the package exists (HUB §7; until then DEV-5.1's deviation keeps code in `scripts/`). One table of `data_dir`, `cache_dir`, `state_dir` and each store of DEV-18.2 with path, source and existence (a tool on `PATH` answers with its `config show --json`, DEV-18.6; otherwise `<TOOL>_ROOT`, `[<tool>] root`, `<data_dir>/<name>`), plus the directories the loaded service units set (user and system, `systemctl show -p Environment -p EnvironmentFiles` and the environment files read; a file of credentials, under `nogat/secrets` or named `*.key` or `*.token`, is never opened and is listed by path, DEV-18.4; `ReadWritePaths=` is not read, as it names no store and install contract rule 10 puts the bases there); deviations: a `<TOOL>_…_ROOT` or `…_DIR` variable in a unit, a store outside `data_dir` (Obserwator's data root excepted, part 1); a note, after S0: a store on a `cifs` or `smb3` mount without the option `posix`. DEV-18.7 part 4, ECO-113 and ECO-114 now say „a share where SQLite cannot write” instead of „a share that refuses byte-range locks”. On the private host it reports `OBSERWATOR_RAW_ROOT` in 5 user units, `OBSERWATOR_ROOT` in 4, `OBSERWATOR_STATE_DIR` in 5, the raw root outside `data_dir`, and the note for `/mnt/magazyn/agent-tmp`. The install contract's unit template is not in this step: the contract is still the unapproved plan `2026-11-17-install-contract.md` on `plan/install-contract`, whose rule 10 and decision of 2026-11-17 make each server's repository ship its own unit template; when that plan is taken up, its template passes only `NOGAT_CONFIG`, as DEV-18.7 part 3 already requires.
- S4 merged into `develop` (`05d230e`); S1 and S4 released with standard 1.9 in Nogat `v0.9.0` (2026-12-13).
- S2 (2026-12-13): Archiwista `v0.8.0` (its A-ADR-066): without `[[stores]]` in `config.toml`, one default store `nogat` from the producers' roots as they resolve them through `nogat.toml`, each only when it exists with its marker, and the project directory `<data_dir>/projects`, both derived at each start and never written; a project's store without `root` (absent or null) is this computer's store of the producer, and Archiwista writes no `root` for its default store; `GET /settings` and `archiwista doctor` name where each directory was found.
- S3, its part for projects (2026-12-13): Hydrograf `v0.8.4` (its ADR-095), released before Archiwista's `v0.8.0`: `bootstrap --project PATH --set NAME` reads a store without `root` as this host's Kartograf store, `HYDROGRAF_KARTOGRAF_ROOT` when set, else `kartograf.store_root()` (`KARTOGRAF_ROOT`, `[kartograf] root`, `<data_dir>/kartograf`), and refuses it with `store_unavailable` when it is not a marked store. Not in it: Hydrograf's own directories under `state_dir` and `cache_dir` and a compose deployment from `nogat.toml` alone, which `docker compose config` was to show (its ADR-095 leaves them open; its PROGRESS, Next 25). Nothing deployed.
