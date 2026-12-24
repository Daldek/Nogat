# Using Nogat

Nogat holds:

- the shared standard for all projects, 1.11 (tag `std-1.11`):
  [`standards/`](../standards/README.md);
- the project registry: [`ecosystem.yaml`](../ecosystem.yaml), validated by
  [`schemas/ecosystem.schema.json`](../schemas/ecosystem.schema.json);
- the map of dependencies and exchanged data, generated from the registry:
  [`docs/ECOSYSTEM_MAP.md`](ECOSYSTEM_MAP.md);
- the routing table for agents, task to tool to entry command with a link to
  each tool's guide, generated from the registry: [`AGENTS.md`](../AGENTS.md);
- the visual identity of every GUI (tokens, marks, guidelines) and the API
  page every REST server copies: [`design/`](../design/README.md);
- the reference module of server logs every Python server copies:
  [`standards/reference/`](../standards/reference/nogat_logging.py);
- the reference module of formulas every project that computes copies, with
  the schema of its formula cards:
  [`standards/reference/nogat_formulas.py`](../standards/reference/nogat_formulas.py),
  [`schemas/formula/`](../schemas/formula/card-1.schema.json).

The ecosystem's current release, `v0.11.0`, is the release set
[`release-sets/v0.11.0/`](../release-sets/v0.11.0/README.md): Kartograf 0.14.0,
Obserwator 3.12.0, Hydrolog 0.16.0, Archiwista 0.10.0, Statystyk 0.3.0,
Meteorolog 0.2.0 and Szkarpawa 0.6.0 at their release tags and every
third-party package at one verified version; Hydrograf 0.10.0, an app, is
released by its own tag at the same producers. It publishes standard 1.11.
[Install the set as an environment](../README.md#installation)
(it needs Python 3.12 or newer, which `uv sync --python 3.12` fetches when the
host lacks it); the installed members' commands are in
`release-sets/v0.11.0/.venv/bin/`. Obserwator 3.12.0's analyses need Hydrolog
0.12.0 in an environment of its own, not the set's 0.16.0; [the set's
README](../release-sets/v0.11.0/README.md#a-pair-that-does-not-work-together)
gives the commands.

Nogat will also be the `nogat` package that installs every tool with one
command ([HUB §7](../standards/ECOSYSTEM_HUB.md)); it does not exist yet.

Templates for every project's quality gate and CI are in
[`standards/ci/`](../standards/ci/README.md).

## Registry tooling

From the Nogat repository root:

```
uv run scripts/ecosystem.py validate        # check ecosystem.yaml
uv run scripts/ecosystem.py map             # regenerate docs/ECOSYSTEM_MAP.md
uv run scripts/ecosystem.py map --check     # fail when the map is stale
uv run scripts/ecosystem.py agents          # regenerate AGENTS.md, the routing table
uv run scripts/ecosystem.py agents --check  # fail when AGENTS.md is stale
uv run scripts/ecosystem.py deps            # compare third-party dependencies across checkouts
uv run scripts/ecosystem.py drift           # compare consumers' pins with producers' latest tags, and copies of Nogat's files
uv run scripts/ecosystem.py standard        # check the standard's IDs, links, budgets, generated tables
uv run scripts/ecosystem.py set check       # compare consumers' pins with the release set candidate (--ref BRANCH: at that branch where a consumer has it)
uv run scripts/ecosystem.py sync PROJECT --check   # name PROJECT's copies of Nogat's files that are behind; without --check, refresh them
uv run scripts/ecosystem.py conformance     # check the members' committed interface/ snapshots against the NC-* rules
```

`deps` and `drift` read the projects' checkouts next to Nogat, or under
`NOGAT_WORKSPACE`. Once the `nogat` package exists they are
`nogat ecosystem deps` and `nogat ecosystem drift` (HUB-7.3). The registry
holds structure only; versions and pins are read from the repositories.

`scripts/gate.sh` sets up the environment from `uv.lock` and checks the
scripts (ruff, mypy, pytest with coverage), the registry, the map,
AGENTS.md and the release set's README, the standard, the CI templates
(shellcheck, actionlint) and commit messages; CI runs it on every push and
pull request. Working on Nogat itself: [CLAUDE.md](../CLAUDE.md).

## Host directories

From the Nogat repository root:

```
uv run scripts/doctor.py          # the host's directories and their deviations
uv run scripts/doctor.py --json   # the same as nogat-result/1
```

It prints one table of the host's `data_dir`, `cache_dir`, `state_dir` and
each store of DEV-18.2 with its path and source, adds the directories that
systemd's service units set, and reports what deviates from
[DEV-18.7](../standards/DEVELOPMENT_STANDARDS.md): a data directory named in a
unit, a store outside `data_dir` (except Obserwator's built data root), and,
as a note, a store on an SMB mount without the option `posix`, where SQLite
cannot write from Linux. It reads `nogat.toml`, each installed tool's
`config show --json` when the tool is on `PATH`, the units' environment and
environment files, and `/proc/self/mounts`, and writes nothing. An environment
file of credentials (under a `nogat/secrets` directory, or named `*.key` or
`*.token`; DEV-18.4) is never opened, only listed by its path. With the
`nogat` package it becomes part of `nogat doctor` (HUB-7.3).
