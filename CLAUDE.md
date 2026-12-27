# CLAUDE.md

## Project

Nogat is the hub of the ecosystem: the shared standard (`standards/`), the
project registry (`ecosystem.yaml`) and the tooling that reads it. Profile:
`hub` (DEV §1). Overview: [README.md](README.md).

## Critical rules

- Without the author's approval in this session: no merges, tags, releases,
  force-pushes or history rewrites (DEV-3.3). `std-X.Y` tags included.
- Change only this repository; a need in another project is a GitHub issue
  labelled `request` in that project's repository (DEV-17.5).
- Scripts report failures by the error registry: last stderr line is the
  `nogat-error/1` document, exit code from `error_registry.json` (HUB-4.8).
- Never edit generated files or blocks: `docs/ECOSYSTEM_MAP.md` and `AGENTS.md`
  come from `ecosystem.yaml` (`uv run scripts/ecosystem.py map` and `agents`),
  the tables in `standards/ERROR_REGISTRY.md` from `error_registry.json` and
  the tables of AGI-3.4 and DEV-8.3 from `standards/vocabulary.json`
  (`standard --write`).
- `standards/legacy/`, `standards/templates/` and `standards/configs/` hold
  files of the shared standards of 2026-01-29 that preceded Nogat, kept
  verbatim until replaced (DOC-11.1); do not edit or copy them.
- A requirement ID is never renumbered or reused; a deleted ID is listed in
  the changelog of `standards/README.md`.

## Environment and commands

```
uv sync --locked                         # environment in .venv
scripts/gate.sh                          # before every commit (DEV-7.6)
uv run pytest                            # tests only
uv run scripts/ecosystem.py validate     # registry
uv run scripts/ecosystem.py map          # regenerate docs/ECOSYSTEM_MAP.md
uv run scripts/ecosystem.py agents       # regenerate AGENTS.md, the routing table
uv run scripts/ecosystem.py deps|drift   # read sibling checkouts (HUB §3)
uv run scripts/ecosystem.py standard     # IDs, links, budgets; --write regenerates
uv run scripts/ecosystem.py set check [--ref BRANCH]   # consumers' pins against the release set (at BRANCH where they have it)
uv run scripts/ecosystem.py set apply --project P [--path DIR]   # pin P to the set
uv run scripts/ecosystem.py set bump P [--rev REF]   # move P's commit, rev and override; the README
uv run scripts/ecosystem.py set readme [--check]     # release-sets/candidate-<N>/README.md
uv run scripts/ecosystem.py set verify --workdir DIR [--member P]   # suites of REL-6.5
uv run scripts/ecosystem.py social [--project P]   # design/social/: og-image.png, github-social-preview.png
uv run scripts/ecosystem.py conformance [--project P --ref R] [--report] [--candidate N [--tables]]   # NC-* rules (ECO-123)
uv run scripts/ecosystem.py sync P [--std X.Y | --ref REF] [--no-computes] [--check]   # P's copies of Nogat
uv run scripts/interface.py [--check]     # regenerate interface/, the hub's own snapshot (AGI-4.5)
uv run scripts/doctor.py [--json]       # this host's directories against DEV-18.7 (`nogat doctor` later)
```

Checkouts of the other projects are siblings of Nogat or under
`NOGAT_WORKSPACE`; `deps`, `drift` and `set check` only read them (`set check`
and `set bump` fetch first); `set apply` writes one consumer's manifests. A new
candidate is a copy of the last one (`release-sets/candidate-<N+1>/`), then
`set bump` per member, `uv lock --project` it, `set readme`; a release set
(`release-sets/vX.Y.Z/`) is written by hand at the members' tags, as `v0.6.0`.

On this host: `systemctl --user` needs `XDG_RUNTIME_DIR=/run/user/$(id -u)`,
Docker `DOCKER_HOST=unix:///var/run/docker.sock`; there is no `gh`, so the
GitHub API (issues, `verify-candidate`'s `workflow_dispatch` on the
candidate's branch) is called with the token of `git credential fill`. A
member's full gate runs as a user unit (`systemd-run --user`) with `TMPDIR` on
the local disk, one at a time (Archiwista about 55 min, Hydrolog 25 plus 27
for `-m nightly`); delete its temporary data after it (`chmod -R u+w` first):
tests that check free space fail when `/` drops under 15 %. A commit of
Dependabot fails `check-commits.sh` (DEV-4.2): apply its change as our own.

## Code map

```
scripts/ecosystem.py   registry: validate, map, agents, deps, drift, standard, set, social
scripts/conformance.py the checker (ECO-123): rules over committed interface/ and trees, comparison tables, the copies of `sync`
conformance/baseline/  known findings per project, each naming what removes it; they only shrink (ECO-123)
scripts/doctor.py      the directories of this host and their deviations from DEV-18.7; never writes
scripts/guide.py       AGENTS.md: the routing table, from the registry's routes
scripts/standard.py    checks of the standard: IDs, links, budgets, copies
scripts/social.py      the social preview images of design/social/, rendered in Playwright's Chromium
scripts/gate.sh        quality gate (standards/ci/gate.sh plus hub steps)
schemas/               JSON Schema of ecosystem.yaml
schemas/agent/         result, error (generated) and catalog schemas (AGI-4.1)
schemas/exchange/      nogat-handoff/1, the envelope of data handed between GUIs; nogat-server/1, what a server serves; nogat-job/1, a server's job
schemas/formula/       nogat-formula-card/1, the card of a formula (CMP-2.6)
schemas/log/           nogat-log/1, one record of a server's logs (DEV-12.4)
schemas/interface/     nogat-interface/1, the validation view of a project's committed interface/ snapshot; read only by the checker, never copied (AGI-4.5)
schemas/vocabulary/    nogat-vocabulary/1, the schema of standards/vocabulary.json (shared option names, function prefixes)
standards/             the standard; ci/ holds the templates projects copy
standards/reference/   modules projects copy: nogat_logging.py (server logs); nogat_formulas.py (formula specs and checks); nogat_cli.py (how a program behaves, AGI §3); nogat_http.py (how a program asks a provider, DAT-9.3); hydrological_year.json (cases of the hydrological year, DAT-3.4); nogat_interface.py (interface snapshot readers: CLI, library, catalog, OpenAPI, routes, MCP, config, calls)
design/                visual identity of every GUI: tokens.css, marks/, social/, guidelines (DEV-15.3)
design/kit/            the kit, the API page every REST server copies (AGI-6.12), and its manifest
tests/cli_toy.py       a toy program, whole or breaking one rule, for the tests of nogat_cli
tests/formula_toys.py  toy formulas, a right one and wrong ones, for the tests of nogat_formulas (CMP-8.2)
tests/unit/            offline, single functions
tests/integration/     throwaway workspaces and git repositories
tests/contract/        the agent, hand-off, server, job, log and formula-card schemas, AGENTS.md, Nogat's own error documents, design/ and the kit
tests/browser/         the API page and the social images in Playwright
```

## Documentation map

| Task | Read |
|---|---|
| Change a rule | `standards/README.md` (how rules are written), the topic document, `standards/DECISIONS.md` for the reason |
| Change the registry or its tooling | `standards/ECOSYSTEM_HUB.md` §2 and §4 |
| Add or change a task of the routing table | `routes` of the project in `ecosystem.yaml` (HUB-2.9), then `uv run scripts/ecosystem.py agents`; the command must exist in the tool's `commands list` |
| Change a CI template | `standards/ci/README.md` |
| Plan cross-project work | `standards/ECOSYSTEM_HUB.md` §5, DEV-17.4 |
| Change the visual identity or the API page | `design/README.md`, ECO-055 |

## Session workflow

Start: this file, the progress note, `git status`, `git log --oneline -10`.
The progress note and the plans are kept outside the repository (ECO-116);
the host's local agent configuration says where. Work on a topic branch from
`develop` (DEV-3.1). End: update the progress note (DEV-17.3) and
`CHANGELOG.md` (DOC-7.2).

## Delegating to subagents

- A delegated task fits one subagent's limited context and finishes without
  waiting: one slice (a module, a doc set, one release), never a whole step
  of a plan. A subagent's cache stays warm for about 5 minutes, so nothing in
  its task waits on a long job.
- A subagent that resumes work gets only the minimum to continue: the
  branch and head, the files left and the decisions taken; never the
  previous report whole. Resuming is expensive: size slices so that it is
  rare.
- Long jobs that must be waited for (full gates, nightly tests, syncs,
  builds, CI) run in the main agent's context as user systemd units
  (`systemd-run --user`, DEV-17.6), so the limits on the agent's own
  processes do not kill them; a subagent stops before such a job and the
  main agent starts it and reads its result.

## Cross-project context

Nogat's own entry and every project: [ecosystem.yaml](ecosystem.yaml).

## Deviations

- DEV-5.1: no `src/nogat/` until the `nogat` package exists (HUB §7); code
  lives in `scripts/` and `standards/reference/`, which coverage measures.
- DEV-13.6: no `pip-audit` job until the `nogat` package exists.
- HUB-7.1, HUB-7.2, REL-6.1: until the `nogat` package exists a release set
  is `release-sets/vX.Y.Z/` (`v0.1.0`), not Nogat's root `pyproject.toml`
  and `uv.lock`, and is installed as an environment, `uv sync --locked
  --no-dev` there, with no generated dependency list and no
  `uv tool install`.
- DEV-3.6, REL-2.1: no ruleset for `main` and `develop` yet (ADOPTION_PLAN
  0.6) and no `gh` here, so merges into `main` are made locally without pull
  requests, with the author's approval; v0.1.0's release changes are the
  commits from `78e0149` (release set, version) to the merge into `main`,
  not one release commit.
