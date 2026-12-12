# Plan: one place for the paths of a deployment

Approved: pending (the author's answers to questions 1 to 4).

Requirements: DEV-18.1, DEV-18.2, DEV-18.6, DEV-19.2, the install contract (`2026-11-17-install-contract.md`, rules 2, 4, 6 and 10), Archiwista's ADR-033 and A-ADR-049, Hydrograf's ADR-067.

## The author's request (2026-12-12)

„Najpierw zaplanuj ujednolicenie tego jako standardu. Chcę mieć to maksymalnie proste i przejrzyste.” It came while planning the move of the data from `/magazyn/agent-tmp/` to `/magazyn/data/nogat/` (`2026-12-12-archiwista-on-magazyn.md`), when the paths turned out to be set in many places.

## Facts (2026-12-12)

- **No tool hard-codes a path.** No `/mnt/magazyn` or `agent-tmp` in the sources of Obserwator, Kartograf, Archiwista or Hydrolog. Each tool resolves its directories as DEV-18.1 and DEV-19.2 say: option, `<TOOL>_<KEY>`, `[<tool>]` of `nogat.toml`, `[nogat]` of `nogat.toml`, default `<data_dir>/<tool>`.
- **The deployment does not use the shared file for paths.** The private host's `nogat.toml` has no `data_dir` and no tool's root. The paths are set instead in:
  - six systemd units of Obserwator, as `OBSERWATOR_RAW_ROOT` and `OBSERWATOR_ROOT`, two of them also in `ReadWritePaths`;
  - two scripts (CMEMS monthly, the national services' backfill), as `export`;
  - Archiwista's own `config.toml` (`[[stores]]`, `project_dirs`);
  - the project file `archiwista-project.json`, whose `stores[].root` is absolute;
  - Hydrograf's compose variables (`HYDROGRAF_DATA_PATH`, `HYDROGRAF_CACHE_PATH`, `DEM_DIR`, …) and Hydroni's env file;
  - one-off scripts (the NMT download's `--root`).
- **One store has two roots.** Obserwator keeps a raw root (`raw_root`, default `<data_dir>/obserwator-raw`) and a data root (`root`, default `<data_dir>/obserwator`), and the deployment wants the two in different places: raw on the NAS, data on a fast local disk (moved there 2026-12-07). Koga's store must never be on a NAS (its sidecar rule). So one base directory alone does not describe this host.
- **Archiwista never takes a producer's default root** (ADR-033: offered in the wizard, never used); it reads its stores only from its own `config.toml`.
- **A project file names its stores by absolute path**, so moving a store breaks every project until `archiwista project-store` rewrites it, and Hydrograf's bootstrap reads that path.

## The rule [proposed]

One new rule in DEV §18, replacing nothing, with four parts.

**DEV-18.7 One file per host.**
1. **Where.** A deployment sets every directory of every tool in one file, its `nogat.toml`, and nowhere else. Units, scripts, compose files and the apps' own settings name no data directory. A unit passes only `NOGAT_CONFIG` when the file is not in its default place. The `<TOOL>_<KEY>` variables and the options stay for a person's one-off command, for tests and for containers (rule 4 of the install contract), never in a deployment's files.
2. **Two bases.** `[nogat]` holds `data_dir`, the shared storage (a NAS, a second disk), and `local_dir`, a fast disk of this host (default: `data_dir`). Every store lies under one of them with a fixed name, so that a host's file usually holds two lines.

   | Store | Base | Path |
   |---|---|---|
   | Kartograf | `data_dir` | `kartograf` |
   | Obserwator, raw root | `data_dir` | `obserwator-raw` |
   | Obserwator, data root | `local_dir` | `obserwator` |
   | Archiwista's projects | `data_dir` | `projects` |
   | Koga | `local_dir` | `koga` |
   | Hydrograf's data, cache, tiles | `local_dir` | `hydrograf/…` |
   | backups | `data_dir` | `backup/<tool>` |

   A `[<tool>] root` (or `raw_root`) in the same file moves one store elsewhere; it is the exception and `nogat doctor` lists it.
3. **The same path on every host.** Every host that reaches the shared storage mounts it at the same absolute path, and every host's `data_dir` is that path. A project file, a sidecar or a log written on one host then names a file the other host finds.
4. **Visible.** `<tool> config show --json` reports each directory with its source (DEV-18.6, already). `nogat doctor` prints one table of the host's directories, and reports as a deviation any directory that comes from an environment variable in a running service, and any store outside its base.

Why: one file to read, one file to change when the storage moves, and a project that survives the move.

**A tool installed alone** (the author's question of 2026-12-12) needs no `nogat.toml`. As DEV-18.1 already says, each tool reads the file with `tomllib` if it exists and works without it and without the `nogat` package; with no file, `data_dir` is `platformdirs.user_data_path("nogat")` (`~/.local/share/nogat` on Linux) and `local_dir` equals it, so Obserwator alone keeps `~/.local/share/nogat/obserwator-raw` and `~/.local/share/nogat/obserwator`. A person who wants another place writes a file with the one table `[obserwator]` (or `[nogat] data_dir`), or uses the option or the variable for a command. DEV-18.7 binds a deployment, the servers and timers an operator runs, not a person's own command line. No tool depends on another for its paths: Archiwista reads its producers' roots (question 1) only because it imports those producers anyway.

## What changes in the tools

| Project | Change | Size |
|---|---|---|
| Nogat | DEV-18.7; `local_dir` in DEV-18.1 and DEV-18.2; the table of fixed names in DEV-18.2; `nogat doctor`'s table and deviations; the install contract's unit template passes only `NOGAT_CONFIG` | small |
| Obserwator | the data root's default becomes `<local_dir>/obserwator`; the raw root's stays `<data_dir>/obserwator-raw` | small, one default |
| Koga | default root `<local_dir>/koga` | small, one default |
| Archiwista | question 1; question 2 | medium |
| Hydrograf | compose reads its directories from `nogat.toml` through a generated env file (`nogat service render`, install contract rule 6), or keeps its variables, set by the renderer from `local_dir` | medium, with the install contract |
| Kartograf, Hydrolog | nothing: `<data_dir>/<tool>` already | none |
| The private host | one `nogat.toml` with `data_dir = "/magazyn/data/nogat"` and `local_dir = "/data/nmt"`; the variables removed from six units and two scripts; Archiwista's `config.toml` without paths; the move of `2026-12-12-archiwista-on-magazyn.md` done with this layout | one maintenance window |

## Questions for the author

1. **Archiwista's stores.** Today a store is a table in Archiwista's `config.toml` with three paths. Recommended: Archiwista takes its one default store from the producers' roots in `nogat.toml` (Kartograf's root, Obserwator's two roots) and its project directory from `<data_dir>/projects`; `config.toml` keeps only further stores a person adds by hand. This reverses ADR-033 („never use the default root”). Alternative: Archiwista keeps its table, written once by its wizard from `nogat.toml`; then a move means editing two files.
2. **A project's store path.** Recommended: `stores[].root` becomes optional in `archiwista-project/1` (within version 1: a reader that finds no `root` takes the host's root of that producer); Archiwista stops writing it, and Hydrograf reads the same way. A project then moves with its storage. Alternative: keep the absolute path and rely on part 3 (the same path everywhere); simpler in code, but every move of the storage rewrites every project.
3. **`local_dir`.** Recommended as above: a second shared key, because this host keeps two kinds of storage on purpose. Alternative: no new key; the local stores set their own `[<tool>] root` lines (three lines today: Obserwator's data root, Koga, Hydrograf), so the file is longer but the rule has one base.
4. **Environment variables in deployments.** Recommended: forbidden for paths (part 1), so the file is the only answer to „where is it”. Alternative: allowed, reported by `nogat doctor`; less work now, but the question „where is it” has two answers again.

## Steps [proposed]

| Step | Project | Content | Check |
|---|---|---|---|
| S1 | Nogat | DEV-18.7, `local_dir`, the table of names; standard 1.9 | the standard's gate |
| S2 | Obserwator, Koga | the defaults on `local_dir` | `config show --json` names each root and its source |
| S3 | Archiwista | questions 1 and 2 as answered | a project with no `root` opens on a host whose store moved |
| S4 | Hydrograf | its directories from the rendered env file | `docker compose config` shows paths from `nogat.toml` |
| S5 | Nogat | `nogat doctor`'s table and deviations | the private host reports no deviation after S6 |
| S6 | the private host, with the author | the move to `/magazyn/data/nogat/` in this layout: one `nogat.toml`, the units and scripts without paths | the next night of Obserwator without an alert; Archiwista on Magazyn reads the same file |

S6 needs S2 only if the data root's default moves before the move; otherwise S6 can come first with three explicit lines in `nogat.toml` (`data_dir`, `[obserwator] root`, `[koga] root`) and lose them after S2.

## Results

(none yet)
