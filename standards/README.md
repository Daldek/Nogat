# Ecosystem standard

Standard 1.14 · published with Nogat `v0.13.0`, tagged `std-1.14` (HUB-6.1); 1.15 is in preparation on `develop`

Shared rules for Kartograf, Obserwator, Hydrolog, Hydrograf, Hydraulik,
Retman, Archiwista, Goniec, Latarnik, Statystyk, Meteorolog, Oceanolog,
Szkarpawa, Tuga, Koga and Nogat. AI agents are their primary operators, so the tools
must be easy to discover, judge and call correctly, and safe to develop.

## Zen of Nogat

1. One obvious way: one name, one place, one tool for each job.
2. Facts live where they are made; everything else is generated or linked, never retyped.
3. Generated files are never edited, and a check proves they are fresh.
4. A rule without a check is a wish: gate it, shorten it, or delete it.
5. Test before you declare: no version, pin or claim without a green run.
6. Boring tools, default settings: uv, ruff, mypy, pytest, GitHub Actions.
7. Context is the scarce resource: short files, details on demand, nothing the agent would do anyway.
8. Safe by default: read before write, check before change; the author approves merges, tags and releases.
9. Agents, code and documents use English and stable codes; end users read Polish.
10. Each project works alone; the hub adds, it never requires.
11. Write the rule when the second project needs it, not before.
12. Break freely before 1.0, but leave no shim behind.

## How to read the rules

- Every requirement is mandatory. `MAY` marks an option; there is no SHOULD.
  Capitalised MUST and MUST NOT only stress: unmarked text in a requirement
  binds equally.
- When two requirements conflict, safety and the author's approvals
  (DEV-3.3, DEV §13) come first, then the requirement that names a profile
  or is narrower, then the general one. The agent follows the higher one and
  reports the conflict as an issue in Nogat labelled `standard` (ECO-045).
- A requirement is one or two sentences, optionally followed by `*Why:*` and
  one line (a reason or an ECO reference). Dated facts and the state of named
  projects stay out of rules.
- Requirement IDs are `PREFIX-n.m` (`ERR-n` in the error registry), with
  prefix `DEV`, `DOC`, `AGI`, `DAT`, `ERR`, `REL`, `HUB` or `CMP`; a section is cited as
  `PREFIX §n`, for example `DEV §18`; `ECO-nnn` is a decision in
  [DECISIONS.md](DECISIONS.md).
- IDs are stable: never renumbered, never reused. A deleted requirement
  disappears and the changelog lists it. Cite IDs in ADRs, plans and commit
  bodies.
- Profiles are `tool` (installable Python package; CLI, MCP and REST
  optional), `app` (deployed service), `hub` (Nogat) and `plugin` (QGIS
  plugin), defined in DEV §1. A requirement or section that names a profile
  applies only to projects that have it.
- Placeholders, defined here once:
  - `<project>`: the project name in lower case as in `nogat-<project>`:
    kartograf, obserwator, hydrolog, hydrograf, hydraulik, retman, archiwista,
    goniec, latarnik, statystyk, meteorolog, oceanolog, szkarpawa, tuga, koga;
  - `<Project>`: the project name as in the registry (Kartograf, Obserwator, …);
  - `<tool>`: the CLI name, `interfaces.cli` in `ecosystem.yaml`: kartograf,
    obserwator, hydrolog, retman, archiwista, hydraulik, latarnik,
    statystyk, meteorolog, oceanolog, koga; `<TOOL>` is its upper case;
  - `<package>`: the Python import name (`distribution.import_name`);
  - `<folder>`: a plugin's folder in QGIS (`distribution.qgis`).

## Documents

| Document | Covers |
|---|---|
| [DECISIONS.md](DECISIONS.md) | Decisions behind the standard, with reasons and rejected options (ECO-…) |
| [DEVELOPMENT_STANDARDS.md](DEVELOPMENT_STANDARDS.md) | Profiles, language, git, commits, layout, uv, quality gate, naming, docstrings, tests, errors, logging, security, files and encoding, GUIs (visual identity, copies of Nogat's files, the HTTP surface of a GUI's server), licence and contributions, agent workflow, user environment, data output, provider attribution (DEV-…) |
| [DOCUMENTATION_STANDARDS.md](DOCUMENTATION_STANDARDS.md) | File set, links, the vault of `docs/`, neutral text and size budgets, the short README, CLAUDE.md, AGENTS.md, llms.txt, the progress note, CHANGELOG, ADR, PRD, ARCHITECTURE, USAGE, templates, ecosystem user documentation (DOC-…) |
| [AGENT_INTERFACE.md](AGENT_INTERFACE.md) | Command catalog, CLI, result and error documents, MCP, REST, Python library, generated guides, languages, discoverability (AGI-…) |
| [DATA_MODEL.md](DATA_MODEL.md) | The data model: stations, datasets, providers, time, units, places, the form of files, provenance, stores and their copies, downloads (DAT-…) |
| [COMPUTATIONS.md](COMPUTATIONS.md) | Formulas: tiers, ranges, preconditions, specs, errors and notices at the limits, input types and units, reference cases, oracles, generated range, type and property tests, the coverage of intervals, mutation testing, gross defects (CMP-…) |
| [ERROR_REGISTRY.md](ERROR_REGISTRY.md) + [error_registry.json](error_registry.json) | Shared error codes, exit codes, HTTP statuses (ERR-…) |
| [RELEASE_AND_DISTRIBUTION.md](RELEASE_AND_DISTRIBUTION.md) | Versioning, release procedure, channels (PyPI, GitHub Releases, MCP Registry), MCP Registry entry, dependencies between projects, release sets, support (REL-…) |
| [ECOSYSTEM_HUB.md](ECOSYSTEM_HUB.md) | Nogat role, `ecosystem.yaml`, local workspace, generated outputs, cross-project plans and requests, standard versioning, the `nogat` package (HUB-…) |
| [ADOPTION_PLAN.md](ADOPTION_PLAN.md) | Per-project changes by phase, history rewrite procedure, order |
| [ci/](ci/README.md) | Templates for `scripts/gate.sh`, the commit-message check, GitHub Actions workflows and Dependabot (DEV-7.6, DEV-7.7, DEV-13.6) |
| [reference/](reference/nogat_logging.py) | The reference module of server logs, `nogat_logging.py`, that every Python server copies byte for byte (DEV-12.9) |
| [reference/nogat_formulas.py](reference/nogat_formulas.py) | The reference module of formula specs, checks and generated tests, copied byte for byte by every project that computes (CMP-8.1) |
| [reference/nogat_cli.py](reference/nogat_cli.py) | The reference module that runs a project's program against the convention of the command line, copied byte for byte by every project that has one (AGI-3.21) |
| [reference/nogat_http.py](reference/nogat_http.py) | The reference module of requests to providers: the program's name, its retries and the second try of a scheduled download, copied by a project that downloads (DAT-9.3) |
| [reference/hydrological_year.json](reference/hydrological_year.json) | Reference cases of the hydrological year, copied by a project that computes it itself (DAT-3.4) |

## Open decisions

None.

## Legacy

[legacy/shared-2026-01/](legacy/shared-2026-01/) holds the shared standards of
2026-01-29 that preceded Nogat; they were never a standard on Nogat's `main`
(ECO-056), which holds them only as this archive.
The root-owned `templates/` and `configs/` directories come from them and are
not valid for this standard; they reached `main` unchanged with `std-1.0`,
and the author replaces them (ADOPTION_PLAN 0.1, DOC-11.1).

## Changelog

- 1.15 (in preparation, unpublished):
  - `store prune`, the one command that deletes a version for good, is the operator's:
    it is in `cli.json` and not in the catalog (AGI-3.19 amended, ECO-137).
  - A file of GUGiK or ČÚZK as its provider publishes it carries GO or ZO, „bez
    zmian”, and no longer says that its data were processed; a program that makes a
    product of it writes G or Z (DEV §20, DEV-20.18 new; DEV-20.6, DEV-20.7,
    DEV-20.9 and DEV-20.11 amended, ECO-138).
  - A copy of `error_registry.json` that differs in the version of the standard alone
    is current; `drift` shows the version (DEV-15.6 amended).
- 1.14 (published with Nogat `v0.13.0` on 2026-12-27, tag `std-1.14`):
  - New topic document DATA_MODEL.md with the prefix `DAT`: one table of rules
    with an example each for what a station, a dataset, a provider, a moment, a
    daily value, a year, a height, an area, a file, a result's origin, a store's
    copy and its current version are called, for deletion and for downloads
    (DAT-1.1 to DAT-10.2 new; DEV-13.2, DEV-18.7, DEV-19.15, DEV-19.16 and
    DEV-20.6 amended, ECO-135).
  - In this one wave a field is renamed inside the present version of its
    document, readers first, in every tool before its `1.0.0` and in Obserwator;
    `nogat-handoff/1` accepts both forms (AGI-4.1 amended, ECO-135).
  - What a project decides when it reads a provider's files is declared as Tier B
    with a control case (CMP-1.8 new, ECO-135).
  - The checker's rule `NC-DATA` holds the published schemas, the REST documents
    and the dataset keys of the catalog to DATA_MODEL.md; what values mean is for
    each tool's own tests (DAT-1.3).
  - The registry keeps providers, one id per organisation, apart from their data
    sources (HUB-2.7 amended, ECO-135).
  - CAMELS-CZ of ČHMÚ is a source under CC BY-NC 4.0, off on every server until its
    deployment turns it on: the lines LC, LCP and EL and the short form LCK (DEV §20,
    DEV-20.17 new; DEV-20.5 and DEV-20.7 amended). ECO-136 makes the split of a CAMELS
    data set between Kartograf and Obserwator a rule for all of them.
  - An option of the catalog MAY have a `label`, its name for a person, in English and
    in `i18n.pl`; a form shows it (AGI-2.3 amended).
- 1.13 (published with Nogat `v0.12.0` on 2026-12-26, tag `std-1.13`):
  - The units table gives each unit its text in documents, its suffix in names,
    its UCUM code and its CF name, and has 20 more units; a name ends in the
    suffix of its unit, the names without one are a closed list, and an option's
    `unit` is the table's text: `%`, not `percent` (CMP-4.3, DEV-8.2, DEV-9.2
    and AGI-2.3 amended, ECO-133).
  - AGI §3 is the convention of the command line, one table of rules with an
    example each, and binds every project that has one: flags alone and in full,
    a verb or a computation's method as the second word, six flags that work
    everywhere, one form of yes and no, lists, dates, years, areas, inputs,
    outputs and plans, progress on stderr, shared reasons of a wrong call, and
    one time an old name stays accepted (AGI-3.1 to AGI-3.8, AGI-2.2, AGI-2.4,
    AGI-9.2, DEV-12.2, DEV-19.1, DEV-19.10, DEV-19.17 and ERR-1 amended,
    AGI-3.9 to AGI-3.21 new, ECO-134).
  - `config show --json` has one form in every tool, `settings` and
    `credentials` as lists (DEV-18.6 amended, ECO-134).
  - An `app` whose own jobs are its product may have the group `jobs`;
    `commands-1` allows it and refuses the reserved group `docs`, and `NC-CLI`
    refuses all three reserved groups to a `tool` (AGI-6.1 amended, ECO-134).
  - The checker's rule `NC-CLI` holds the committed snapshots to AGI §3, and
    `cli.json` marks an old name in its time (AGI-4.6 amended).
- 1.12 (never published on its own: it reached `main` within 1.13, and no tag names it):
  - Latarnik is the required front of a public deployment, in a private
    repository, and a tool serves no GUI: DEV §1 gives `private` a meaning and
    the profiles their new texts, a private project has no routes, no row or
    link in AGENTS.md and no place in a release set, and no public project
    depends on it (HUB-1.1, HUB-2.1, HUB-2.9, HUB-4.3 and REL-6.1 amended,
    ECO-120). ECO-058, ECO-084, ECO-094, ECO-095 and ECO-113 are amended.
  - DEV §15 keeps the identity and the HTTP surface of a GUI's server:
    DEV-15.4, DEV-15.5 and DEV-15.7 to DEV-15.19 are retired and become
    Latarnik's own rules, the kit's GUI components and the regulamin with them;
    DEV-15.22 is new: a GUI's own routes under `/api/`, its admin API under
    `/api/admin/`, `/api/v1/` the tool's API alone (DEV-12.9, DEV-15.6,
    DEV-15.20, DEV-15.21 and DEV-18.1 amended, ECO-120).
  - The kit becomes `2.0.0`, the API page alone, with the author's consent: its
    GUI components, their guidelines and the regulamin leave Nogat, a copy of
    the components made before is its project's own, and the registry's
    `own_components` names the directory of a project that keeps one
    (DEV-15.6, DEV-20.5, HUB-2.1, HUB-4.1 and REL-1.4 amended, ECO-120).
  - A server without a key file answers only for the hosts it knows and takes no
    write from a page of another site (`invalid_host`, `cross_site`); every
    server takes only the body types it names (`content_type`) and no path with
    a control character; an IPv6 client is its /64 network, and
    `X-Forwarded-Prefix` counts only from a proxy that a setting says sets it
    (AGI-6.9 amended, ECO-127).
  - A tool declares how long its server keeps each source's answers: the
    provider's terms, or where they are silent 10 minutes, an hour while the
    provider does not answer, a day for lists (AGI-6.8 amended, ECO-128).
  - From `1.0.0` a release announces what the next major removes at least six
    months ahead, with one `Sunset` day per project (REL-1.5, ECO-129).
  - A product with PMAXTP data names the edition of the atlas and the day its
    values were fetched (DEV-20.2 amended, ECO-130).
  - A paused project has no routes, says so first in its README with the versions
    it works with, gets no `request` issue from a round, and has a day by which
    it returns or is archived: Retman, 2027-12-31 (HUB-2.1, HUB-2.9 and DOC-12.1
    amended, ECO-131).
  - Hydrolog keeps the ecosystem's handbook of applied hydrology, in Polish and
    under CC BY 4.0, with the formulas of Hydrolog, Statystyk and Meteorolog
    (DOC-1.2 amended, ECO-132).
  - CAMELS-PL's licence covers what its depositors may license: a paid service
    or work uses what it took from IMGW-PIB only with IMGW-PIB's written answer
    (DEV-20.12 amended, ECO-088).
  - `nogat-server/1` gives a base of its own host relative to the document,
    `../v1`, right behind any prefix (AGI-6.7 amended).
  - A program a project runs or a server it calls is a dependency without
    `library` in `via`: no manifest pins it, it sets no release order, and
    `NC-CALLS` checks its stored calls (HUB-2.6 and REL-6.6 amended, ECO-123).
  - DEV-19.12 names the markers of all four stores, Koga's and Obserwator's data
    root among them; the registry has Tuga, the servers' shared layer
    (ECO-120).
  - A server that serves a front, a calling tool or a network edge gives each a
    key of its own, in a key file that names its clients, sent as
    `Authorization: Bearer`; its reasons are `front_key_missing` and
    `front_key_invalid`, and a run that needs the tool's key answers
    `public_read_only` there (AGI-6.13, AGI-6.8 amended, ECO-120).
  - An OGC API's links are built from `Host` and the trusted proxy's
    `X-Forwarded-Prefix`; each collection's id is unique in the ecosystem and
    registered in `interfaces.ogcapi`, which `validate` checks; map tiles are
    OGC API – Tiles under `/ogcapi/` (AGI-6.1 and AGI-6.9 amended, ECO-120).
  - A front of several OGC APIs composes `tileMatrixSets` beside `collections`
    (AGI-6.9 amended, ECO-120), and `[nogat.operator]` has `logo`, the file of
    the operator's logo (DEV-18.1 amended).
  - `request_limit` and `request_window` limit each client or client key,
    `job_limit` its active jobs (AGI-6.9 and AGI-6.10 amended, ECO-120).
  - A front answers `nogat-server/1` on every host it serves and `/health` for
    each GUI's host, `503` with `unreachable` or `unsupported` while a
    computation its page needs is down (AGI-6.7 and AGI-6.11 amended, ECO-120).
  - An OpenAPI document's relative `servers` URL resolves to `/api/v1` and its
    paths never repeat it; each protected operation names its security scheme;
    a job's path parameter is `job_id` (AGI-6.2 and AGI-6.10 amended, ECO-120).
  - `nogat-log/1` admits `site` in an access record, the GUI a front served the
    request for; the reference module takes it as an argument (DEV-12.4 and
    DEV-12.9 amended, ECO-120).
  - A credential comes from its fixed key file, then from the file
    `<NAME>_FILE` names, and never from a variable that holds it, a one-off
    command included (`credential_in_environment`); `config show` names the
    file of each and one the fixed file hides (DEV-13.1, DEV-18.4, DEV-18.6 and
    AGI-3.5 amended, ECO-125). ECO-121 is amended.
  - A production host runs each service as a system unit on an account of its
    own with encrypted credentials, one `nogat.toml` for all and one rule for
    the modes of directories (DEV-18.8, DEV-18.9); its jobs log to the journal,
    kept 14 days (DEV-12.10; DEV-12.7 and DEV-17.6 amended, ECO-125). ECO-066
    and ECO-073 are amended.
  - `[nogat.services.<service>]` of `nogat.toml` holds the address of each
    computation a tool or a front calls (DEV-18.1 amended, ECO-125).
  - Every server has a registered default port, `interfaces.ports`, each port
    once in the registry, which `validate` checks (HUB-2.10, HUB-2.1 amended,
    ECO-125).
  - `config show` lists each credential with the files it is read from and
    whether the fixed one hides another; the checker's rules `NC-HTTP` and
    `NC-DEPLOY` hold the served routes, the OpenAPI document, ports,
    credentials and addresses to AGI §6, DEV §13 and DEV §18 (DEV-18.6 amended,
    AGI-4.7).
  - A project may name public modules beside its top level, each with its
    `__all__` and listed in `library.json`; every other submodule stays private
    (AGI-7.1 amended, ECO-126).
  - Every repository with a `uv.lock` fixes the exact version of each build
    backend, the one the current candidate names (DEV-6.3, REL-6.4 and HUB-4.9
    amended, ECO-012), and a package names no other project without its address
    in its dependencies or extras (REL-5.1 amended, ECO-016); `NC-PINS` checks
    both.
  - A published table that several projects use has one home, named by the
    registry's `provides` and read through its public API; a copy is compared
    with it by a test, and every stored product records the table's version
    (CMP-2.5 amended).
  - Corrections of fact, no rule changed: a git pin names a distribution as its
    `pyproject.toml` does (REL-5.1); the CRS of `--bbox` is `--bbox-crs` or
    `--crs` (AGI-3.4); not every tool has a `<tool>-mcp` script (AGI-5.1); the
    `nogat` package and `docs/user/` do not exist yet (HUB-7.1, DOC-1.2); a
    `<tool>-testing` module is in the registry's `provides` (DEV-10.6, REL-6.5);
    Kartograf and Hydrolog still have a GUI and Koga's interfaces are not
    released (DEV §1).
- 1.11 (published with Nogat `v0.11.0` on 2026-12-24, tag `std-1.11`):
  - An unknown path answers `404`, never a page: under `/api/` with the error
    document of `not_found`, elsewhere a plain `404` or the GUI's own
    not-found page; a path under the admin API that no admin route serves
    checks the key first (`401`) and answers `404 not_found` with a valid key
    (DEV-15.13, DEV-15.20, ECO-117).
  - Every server, REST and GUI, answers `GET` and `HEAD` `/health` without
    authentication, with `no-store` and a JSON object with `status` and
    `version`: `200` and `ok`, or `503` and `failed` with a `reason` code,
    never an exception's text, `failed` only for a dependency the server
    owns (its database, its store); another tool being down is
    `source_unavailable` on the request that needs it, and a front such as
    Latarnik uses the same words; it reads no data and calls no provider; a
    public GUI neither limits nor counts it in the daily totals; uptime
    monitors check only this path, `/api/v1/server` stays for discovery
    (AGI-6.7, DEV-15.9 and DEV-15.11 amended, AGI-6.11, DEV-15.21, ECO-118).
  - Every REST server shows its OpenAPI document in the kit's API page,
    `nogat-api-docs.html` with its `.js` and `.css` (kit `1.6.0`), copied
    byte for byte and served at `/api/v1/docs/`, with `/api/v1/docs` and a
    documentation page a release served (`/docs`, `/redoc`, `/api/docs`)
    answering `308` to it, `no-cache` and a CSP of `'self'` alone; the page
    reads `../openapi.json`, so it works behind any prefix, loads nothing
    from another server and calls no operation; `docs` joins `server` and
    `jobs` as a reserved group, and Szkarpawa copies the page for every tool
    on it (AGI-6.1 and DEV-15.6 amended, AGI-6.12, ECO-119). ECO-106 is
    amended.
  - A credential comes from a key file at a fixed path, mode `0600` (or
    `0640` with a group a container's user belongs to):
    `<config>/nogat/keys/<project>-<name>.key` for what a project reads,
    `<config>/nogat/secrets/` for a deployment's own scripts; or from the
    file named by `<NAME>_FILE`. The variable `<NAME>` holds it only for a
    person's one-off command, and nothing secret is written on a command
    line, in a unit file, in a compose `environment` or in a log (DEV-13.1,
    DEV-18.4, AGI-3.5 and DEV-15.13 amended, ECO-121). ECO-028 and ECO-067
    are amended.
  - A cross-project plan works per stage on an integration branch
    `plan/stage-<n>` of each repository, created from `develop`, and per
    step on a branch `step/<id>-<slug>` from it, merged into it with
    `--no-ff`; a consumer's light check may install a producer's local plan
    branch, never committed. On a step branch a light check
    (`ruff format --check` and `ruff check` on the changed files, mypy on the
    changed packages, pytest of the tests the change touches, the commit
    rules) replaces the gate before a commit; the gate runs on the plan
    branch at the stage's milestone, before its one pull request into
    `develop`, where pins to unreleased commits move. A verified round may
    release members without `nogat`; the next `nogat` release publishes the
    set, at the latest at the end of the stage, or with the round's standard
    version while that version stays in preparation (DEV-3.1, DEV-3.4,
    DEV-7.6 and REL-6.6 amended, ECO-122). Until a project has a release
    workflow, the author creates its GitHub Release from the CHANGELOG
    section after the tag (ECO-122).
  - `set check` holds every consumer to the set's commits except those the
    registry lists in `outside_consumers`, which are not members and pin
    members at their own pace: their pins that differ from the set are listed
    as `outside` and do not fail. A pin by tag is a commit pin when the tag,
    peeled in the producer's fetched checkout, names the member's commit in
    the set; a tag missing from that checkout makes the consumer
    `unreadable`. `set check` writes nothing, and its table stays out of
    `release-sets/` (REL-5.3, REL-6.4, HUB-2.1 and HUB-4.9 amended, ECO-122).
  - Every project with an interface commits a freshness-checked
    `interface/` snapshot (`nogat-interface/1`); the nine members cover
    catalog, CLI, MCP, OpenAPI, every ASGI route, public library,
    configuration defaults and secret markers, errors and stored calls.
    Absent members are named with reasons in `interface/README.md`;
    the schema lives only in Nogat. The `NC-*` checker reads the candidate
    commits outside Nogat's gate, which tests the checker on fixtures.
    Baselines shrink through named Nogat work steps; only findings from a
    newer producer than an outside consumer's pin under `NC-LIB`,
    `NC-CALLS` or `NC-PINS` are listed with a `request` issue instead of
    failing (AGI-4.5 to AGI-4.7, DEV-11.4, ECO-123).
  - Nogat's checker generates deterministic cross-project API and CLI
    comparison tables from the candidate's committed snapshots
    into `docs/`, each with inconsistencies (ECO-124).
  - The shared option names of AGI-3.4 and the function prefixes of DEV-8.3
    live in `standards/vocabulary.json` (`nogat-vocabulary/1`, its schema in
    `schemas/vocabulary/`), each with its meaning, type, unit and the rule
    that defines it; both tables are generated from it. Provider ids stay in
    the registry's `data_sources`, and the unit suffix map is derived from
    `UNITS` of the formulas reference module, never kept apart (CMP-4.3).
  - The units table has `m3` (volume), `deg` (angle) and `percent` (fraction),
    and an option's `unit` is spelled as in the table (CMP-4.3 amended).
- 1.10 (published with Nogat `v0.10.0` on 2026-12-14, tag `std-1.10`):
  - README is short and written for its reader: the title line,
    `## What it is` in 2–4 sentences, `## Installation`, `## First use` and
    `## More`, then the licence and the author, within 80 lines; it
    describes the current state only and cites no ADR, plan, requirement ID
    or version of the standard. When to use and when not, capabilities,
    errors, data and licensing, deployment, the material for AI agents and
    development move to USAGE, now a required file; the rules that named
    README for them name USAGE, and Nogat's AGENTS.md links an app's USAGE
    (DOC-1.1, DOC-1.7, DOC-2.1 to DOC-2.5, DOC-9.4, DEV-12.9, DEV-13.5,
    DEV-15.9, DEV-15.11, DEV-15.13, DEV-18.3 to DEV-18.5, AGI-5.1, REL-4.2,
    HUB-4.3, ECO-115).
  - README links a file of its repository as
    `https://github.com/Daldek/<Project>/blob/main/<path>`, its anchor
    kept; `docs/` is an Obsidian vault whose documents link each other with
    relative Markdown links, never wikilinks, with `.obsidian/` in
    `.gitignore` (DOC-1.4, DOC-1.8, ECO-115).
  - Working documents leave the repositories: the progress note (formerly
    `docs/PROGRESS.md`), plans (formerly `docs/plans/`), specifications,
    research notes, reports, runbooks and history notes are kept outside
    git, in the maintainer's private notes, and no committed file names
    their location; an agent finds them through its host's local agent
    configuration. The progress note keeps its three sections and its
    budget of 300 lines, a plan stays a dated document with its
    `Approved:` line, and a cross-project plan is Nogat's (DOC-1.1,
    DOC-1.2, DOC-1.7, DOC-1.8, DOC-6.1, DEV-3.4, DEV-3.6, DEV-9.3, DEV-17.1,
    DEV-17.3, DEV-17.4, HUB-5.2, ECO-116). ECO-013 and ECO-039 are amended.
  - Committed text is neutral: documentation, ADRs, the CHANGELOG,
    comments, tests and commit messages state facts, decisions and reasons
    without quoting people or recounting who asked for or approved what,
    and name no private network address, host or account of a maintainer's
    machines, local path, or deployment, schedule or public name of a
    maintainer's instances; a public address a user is meant to open MAY be
    named, and examples use documentation values (DOC-1.9, ECO-116).
- 1.9 (published with Nogat `v0.9.0` on 2026-12-13, tag `std-1.9`):
  - A deployment keeps every store, project and backup under one directory,
    `[nogat] data_dir`, each store under its fixed name of DEV-18.2's new
    table (`kartograf`, `obserwator-raw`, `obserwator`, `projects`, `koga`,
    `models`, `backup/<tool>`); a store built from others, Obserwator's data
    root, stays on the host that builds it with one copy under `data_dir`.
    A host's `nogat.toml` is the only place that names a data directory,
    every host mounts the storage at the same path, and `nogat doctor`
    reports what deviates; a tool installed alone needs no file. DEV-19.2
    takes a store's default root from the table (DEV-18.2, DEV-18.7,
    DEV-19.2, ECO-114).
  - Archiwista, on the host of the data, is the only writer of a
    deployment's raw roots, Kartograf's store and Obserwator's raw root:
    every download, scheduled or by hand, is its `download` job calling the
    producer's command, from a schedule in its `config.toml` that its GUI
    shows and edits; the logic of a download is the producer's command,
    the clock Archiwista's. The captures of current data stay on the
    computing host's spool pending a decision on them; ECO-059 and
    ECO-084 are amended (DEV-20.8, ECO-113).
- 1.8 (published with Nogat `v0.8.0` on 2026-12-12, tag `std-1.8`):
  - A GUI with a map keeps its controls in the map's corners: one legend
    bottom-left, the kit's `<nogat-map-legend>` with the GUI's parts as its
    sections; zoom and the base map's credit bottom-right; the base-map
    switcher top-right in the dialog of the kit's control, a button „Podkład
    mapy”, never in the legend or a layers panel. Kit `1.5.0` adds
    `maplibreBasemapControl` to `nogat-basemaps.js` and the new
    `nogat-map-legend.js` and `.css` with `maplibreLegendControl`;
    `<nogat-basemaps>` keeps its behaviour (DEV-15.19, ECO-103).
  - Copernicus Marine Service's in situ observations of the Baltic Sea are a
    source: every product with them or results derived from them carries
    CM, „Generated using E.U. Copernicus Marine Service Information;
    https://doi.org/10.48670/moi-00032”, the credit of the licence's 2.4(a),
    at order 9 of the table of provider lines (G, SG and Z at 10 to 12),
    shown in full on a GUI's strip, with no terms line; a deployment serving
    them keeps records of their use (its sync's version records and a daily
    count per dataset of what it served, without any address), and the
    regulamin's new block `cmems` names the licence's duty of records (2.6)
    in its own words (DEV §20, DEV-20.5, DEV-20.7, DEV-20.14, ECO-104).
  - Statystyk, Meteorolog and Oceanolog are computation tools beside
    Hydrolog, for the general statistics of a series, the climatology of a
    station and the sea, each a repository of its own and profile `tool`,
    their dependencies one way through Statystyk; the name Hydrogeolog is
    reserved for a groundwater tool built at its trigger (DEV §1, ECO-105).
  - Szkarpawa (`szkarpawa`), the framework of the computation tools, is a
    run-time dependency pinned by its tag, not a copy: it copies the
    schemas, `error_registry.json` and the reference modules it uses, and a
    tool on it takes them through it (DEV-15.6, ERR-3, AGI-4.1, CMP-8.1,
    DEV-12.9); a library, a tool with no CLI, MCP or REST interface of its
    own, has no command catalog or routes (DEV §1, HUB-2.9, ECO-106).
  - Koga, a regional 2D hydrodynamic model of the Baltic Sea in D-Flow FM,
    the source of boundary conditions for coastal models, is a project of
    profile `tool` at `status: research`, registered with no interface
    until its first phase of work (DEV §1, ECO-110).
  - Hydraulik holds the hydrodynamic engines (SFINCS, SWMM, D-Flow FM next,
    XBeach later), never bundled, installed or pulled, found by a setting,
    `PATH` or a Docker image the user has, SFINCS only built from its GPL
    sources, D-Flow FM by a build recipe the user runs; Koga is the model of a sea on them, MIT, on Szkarpawa, its
    dependency one way. Hydraulik owns `hydraulik-boundary/1`, boundaries by
    role in NetCDF CF (time series, profiles, Q(h), harmonic level), and
    later `hydraulik-waves/1`; the registry gains the sources `c3s`,
    `cmems-models`, `ehype` and `emodnet` (DEV §1, ECO-111).
  - Koga's model fields take the lines OM (Copernicus Marine's Baltic
    models, the credit of 2.4(a) with their DOIs), CS and CD (the Climate
    Data Store's attribution to the Copernicus programme and each data
    set's citation) and EH and EP (SMHI's E-HYPE from its two records on
    Zenodo under CC BY 4.0, one EH per record with its citation, never
    HypeWeb's CC BY-SA 4.0) at the orders 21 to 24, no earlier order
    moving, with no short form or terms line (DEV §20, DEV-20.5, DEV-20.7,
    DEV-20.14, DEV-20.15, DEV-20.16, ECO-112).
  - Each command of a project that computes has `computation_version`, an
    integer from 1 raised whenever its result or error for the same input
    can change, published in `commands list`, `commands schema` and every
    result envelope, where `command-list-1`, `commands-1` and `result-1`
    gain the optional field, and guarded by a reference corpus whose
    canonical results the gate compares exactly, a dependency update within
    a relative 1e-12 the one bounded case; consumers carry stored results by
    it (CMP-2.9, AGI-2.2, AGI-2.4, AGI-4.2, ECO-107).
  - Hydrolog's `0.14.x` keeps the commands it moves to Statystyk and
    Meteorolog as deprecated aliases, which `0.15.0` removes, a bounded
    exception to principle 12 (ECO-108).
  - SMHI, Syke and FMI, the national services of Sweden and Finland, are
    sources under CC BY 4.0 with the lines H and HP, Y and YP, F and FP at
    the orders 10 to 12, and the national registers of the state
    borders that Kartograf downloads for Finland, Estonia, Lithuania,
    Latvia and Slovakia with MM, MR, RC, VZ and GU at 16 to 20; G, SG and
    Z take 13 to 15, their order unchanged; no new line has a short form or
    a terms line (DEV §20, DEV-20.7, ECO-109).
- 1.7 (published with Nogat `v0.7.1` on 2026-12-03, tag `std-1.7`):
  - A GUI's address (the path of a page or file it serves, its hash route
    and the parts of it the GUI names, a query parameter's name and value),
    an anchor of its guide, and the name of a folder or file a tool writes
    or hands to a person are English, Polish proper names excepted; an
    address a release served stays valid, an old id as a permanent alias
    rewritten with `history.replaceState`, an old path by a `308`, and a
    folder renamed in a released layout is read under both names and moved
    only by a command that `--check` plans (DEV-2.6, ECO-101).
  - A public GUI serves its terms at `terms.html`, its former path
    `regulamin.html` answering `308` to it (DEV-15.7), and its guide at
    `guide/` (DEV-15.14); kit `1.4.2` names the dialog's class
    `nogat-sources-terms` (ECO-061 amended).
  - Archiwista's project folders take English names within
    `archiwista-project/1`, a bounded exception to
    ECO-085 (ECO-085 amended); public names renamed in this round's patches
    keep their old names as deprecated aliases until each member's next
    minor, a bounded exception to principle 12 (ECO-101).
  - A public GUI's start page carries a `description`, the Open Graph tags
    and `twitter:card` `summary_large_image`, in English, its image the
    project's `og-image.png` from Nogat `design/social/` copied beside its
    marks; the server fills `og:image` and `og:url` from the GUI's own
    address in `[nogat.gui]`, `og:url` with the request's path and query,
    and leaves both out without it. A repository's social preview is its
    `github-social-preview.png`, uploaded by hand; both images come from one
    template, `uv run scripts/ecosystem.py social` (DEV-15.18, ECO-102). No
    kit file changes.
- 1.6 (published with Nogat `v0.7.0` on 2026-12-02, tag `std-1.6`):
  - CAMELS-PL's line L is the citation that the data description of the
    release asks for, „Źródło danych: `<authors>` (`<year>`). `<title>`
    (Version `<version>`) [Dataset]. Zenodo. https://doi.org/`<doi>`,
    licencja CC BY 4.0 (…)”, its authors, year and title filled per release
    like its version and DOI, in full on every surface but the strip; the
    strip shows it as the new short form LK „Źródło: CAMELS-PL `<version>`,
    CC BY 4.0”, declared by the GUI in `screen-lines`; the L of 1.2 to 1.5
    („Brzezińska i in., `<year>`”) reads as L of its release (DEV §20,
    DEV-20.4, DEV-20.5, DEV-20.12, ECO-100). The kit and the regulamin do
    not change.
- 1.5 (published with Nogat `v0.6.0` on 2026-11-29, tag `std-1.5`):
  - A deployment protects `/admin`, `/admin/*` and `/api*/admin/*`, one
    pattern for the unprefixed admin API and every versioned one
    (`/api/v1/admin/`), instead of `/api/admin/*` (DEV-15.13, ECO-067,
    ECO-098).
  - The readout of the kit's chart module steps over the x values of all
    the series it reads together, unless `readout.series` names one: at an
    x each series shows its point there, else its value as drawn, and no
    row beyond its first and last point or in a gap; a zoom in stops at four
    of those x values; `onReadout` also gives x, and over several series its
    index is that of x among their distinct x values. The GUI kit becomes
    version 1.4.0, with this change, the readout's box placed by its
    measured width, never past a narrow chart's right edge, and a fix of
    `nogat-command-form.js` (DEV-15.16, ECO-090, ECO-099).
- 1.4 (published with Nogat `v0.5.0` on 2026-11-28, tag `std-1.4`):
  - The source classes of a provider are `state`, a state service set up
    by statute (IMGW-PIB, ČHMÚ, PIG-PIB), and `other`, every other operator;
    `nmhs`, defined by WMO membership, is gone, and PIG-PIB moves to `state`
    (ECO-092, ECO-096).
  - Windows is not blocking in any repository: its CI jobs, in the template
    `ci.yml` and in `verify-candidate`, run and are reported, but a failure
    fails neither the workflow nor a merge, a release or a release set, and
    the rulesets require the Linux and macOS `gate` jobs only; Linux is the
    priority platform, macOS stays blocking, and Windows support is best
    effort (DEV-3.6, DEV-7.7, REL-6.5, REL-7.1, ECO-035, ECO-097).
- 1.3 (published with Nogat `v0.4.0` on 2026-11-25, tag `std-1.3`):
  - A GUI with a map draws its base maps only from the kit's catalogue
    `nogat-basemaps.json`, through `nogat-basemaps.js`, and offers them in
    `<nogat-basemaps>`: the catalogue's entries in its order, the
    deployment's own base maps after them, „bez podkładu” last, the choice
    kept in the browser and never a GUGiK entry as the default; each base
    map carries its credit in the map's own attribution; the shared keys
    `basemaps`, `basemap_mirrors` and `basemap_extra` set which entries a
    deployment allows, its copies of them and its own base maps; the CSP
    names each origin and no scheme source, and an admin page's map adds
    only its one base map's origin (DEV-15.15, DEV-15.13, DEV-18.1,
    DEV-20.9, ECO-089).
  - A GUI draws its charts over axes with the kit's chart module
    `nogat-chart.js` and `nogat-chart.css`, never with a chart library or a
    drawing of its own, a circular chart or warming stripes excepted; a
    chart whose x is a time or a value, not one of a year's months or days,
    of named bars or of probabilities, zooms and pans alike in every GUI: a
    drag selects the range (of x and y on a chart of points), Ctrl with the
    wheel zooms around the cursor while the wheel alone scrolls the page,
    Shift with a drag or the middle button pans, a double click, the key 0
    and „Cały zakres” show the whole, two fingers pinch and pan; „+” under
    a chart not yet zoomed, „−”, „+”, „Cały zakres” and the range under a
    zoomed one, whose y axis fits the values shown; a PNG is the chart as
    shown with the providers' lines, a CSV the whole series (DEV-15.16,
    ECO-090).
  - A spec lists the side and confidence level of an interval and its
    method among its conventions; an interval estimator's coverage is
    simulated, seeded, from the distributions the formula fits at 30 and 60
    values with at least 1,000 samples, nightly and before each release,
    reported in `docs/FORMULAS.md` and asserted per level and element within
    three Monte Carlo standard errors for an exact method, as its source
    reports it or above a stated bound for an approximate one, with lower ≤
    upper and the intervals of the levels nested; the reference module
    gains `assert_coverage` and `assert_interval_properties`. Intervals
    beside point estimates are computed by Hydrolog and shown by
    Obserwator, which stores the levels 0.95 and 0.68 (CMP-2.3, CMP-6.11,
    ECO-091).
  - PIG-PIB's Monitoring Wód Podziemnych is a data source of the
    ecosystem: a product with its points, readings or automatic
    measurements carries W (PIG-PIB, the times of creation and acquisition,
    CC BY 4.0 by dane.gov.pl's dataset 170), WP once processed and the
    terms line RW, which links PIG-PIB's terms of reuse; a GUI view's strip
    shows W as WK; the automatic measurements without validation
    (`mwp_auto`) are operational data and the readings of the MWP database
    verified ones; G, SG and Z take the orders 9 to 11, their order
    unchanged; the regulamin's template gains the block `pig`, in place
    (DEV §20, DEV-20.5, DEV-20.7, DEV-20.8, DEV-20.13, ECO-092).
  - A GUI that lets a person build a call of a catalog command in a form
    builds it with the kit's command builder `<nogat-command-form>`
    (`nogat-command-form.js` and `.css`), generated from the command's
    commands-1 entry: a field per option by its type, section and Polish
    text, a choice per `one_of`, the fields its rules show, disable and
    require, no path option where the app owns the paths, the line of the
    tool's `format_command` with „Kopiuj”, a line read by its
    `parse_command` and a message of the tool under the field
    `details.option` names. commands-1 and AGI-2.3 gain the optional fields
    the form reads: an option's `items`, `exclusive_minimum`,
    `exclusive_maximum`, `format`, `section`, `requires`, `excludes`,
    `applies_to`, `required_when` and `i18n.pl`, and a command's `one_of`,
    alternatives of which exactly one is given; `nogat-server/1` names
    Kartograf's capabilities (DEV-15.17, AGI-2.3, ECO-093).
  - Goniec, a QGIS plugin over the tools' servers under GPL-2.0-or-later,
    is a project of the ecosystem, of the new profile `plugin`: no PyPI
    package, CLI, MCP, REST interface, command catalog or routes, its code
    in `<folder>/` at the root, released as a ZIP of it through
    plugins.qgis.org, the folder `distribution.qgis` in the registry; a
    server says what it serves in `nogat-server/1` at `GET /api/v1/server`,
    on a tool's own server and on Latarnik alike; a clipboard copy holds the
    values only, the lines beside its button, and a desktop GIS layer
    carries them in its metadata (DEV §1, DEV-5.1, DEV-20.5, HUB-1.1,
    HUB-2.1, HUB-2.9, ECO-094).
  - Latarnik, an optional `app`, is the access point of a deployment and its
    GUI hub: in front of the tools' servers on 127.0.0.1, it reaches them
    over HTTP, routes each tool's `/api/v1/…` at `/<tool>/v1/…`, limits,
    caches, logs and chains their calls and computes nothing; stage 2 of the
    GUI platform and the entry point group `nogat.gui` retire, and
    Obserwator calls Hydrolog's program or server. A server's REST API:
    `POST` also for a read-only command whose inputs a URL cannot carry,
    `server` and `jobs` reserved groups, OpenAPI at `/api/v1/openapi.json`
    with a relative `servers` URL, `nogat-server/1` at `GET /api/v1/server`
    and the command list at `/api/v1/commands/list`, access and caching by
    the catalog (the tool's key `X-API-Key` on a run whose `rest.key` is
    true), the client's address only from a trusted proxy's
    `X-Forwarded-For`, relative links but OGC API's, and a long run as a job,
    `nogat-job/1` (`schemas/exchange/job-1.schema.json`); commands-1 gains
    the optional `rest` (`{method, path, key}`) and `long`, a command list
    `effects`, `check` and `rest`; a catalog group is never `server` or
    `jobs`; the registry's `conflict` names the reasons `job_running`,
    `run_as_job` and `other_version`, and `not_found` `job_expired`
    (AGI-2.2, AGI-2.4, AGI-6.1, AGI-6.2, AGI-6.5, AGI-6.7 to AGI-6.10, ERR-1,
    HUB-1.1, DEV §1, ECO-095).
  - The GUI kit becomes version 1.3.0: the base maps `nogat-basemaps.json`,
    `.js` and `.css`, the chart module `nogat-chart.js` and `nogat-chart.css`,
    the command builder `nogat-command-form.js` and `.css`, the lines W, WP
    and WK of `<nogat-sources>`, and regulamin 1.1, whose § 8 ust. 7 names
    the base map among the settings the browser keeps, whose § 5 holds the
    block `pig` and whose § 4 ust. 2 and § 6 ust. 2 name a service's API and
    the programs using it, Goniec among them, the API within the limit of
    requests being the way for programs (ECO-089, ECO-090, ECO-092 to
    ECO-094).
- 1.2 (published with Nogat `v0.3.0` on 2026-11-25, tag `std-1.2`):
  - A released document, store layout or identifier grammar stays at its
    `/N` when a change adds a new value of an existing field or a new form
    of an identifier that a reader not knowing it can skip, and every
    consumer that distinguishes by the field is changed in the same plan
    and deployed on a shared store before the producer writes the addition
    there (AGI-4.1, ECO-085).
  - Operational data (hydro.imgw.pl and its backend, IMGW-PIB's
    current-data API and telemetry, ČHMÚ's `now` and `recent`) are kept as
    they came, as captures in the raw root, in a dataset of the tier
    `operational` or `telemetry`, stored, shown and exported only as that
    tier with „dane operacyjne, niezweryfikowane”, never as or within the
    verified archive; whether they are served to the public is the
    operator's setting per source. Obserwator's commands run by the
    deployment's timers write the raw root, and the backup of the raw and
    data roots is the deployment's `rsync` timer, not an Archiwista job
    (DEV-20.8, ECO-084, ECO-059).
  - A data provider's credential missing or rejected is `forbidden` with
    `details.reason` `missing_credentials` or `invalid_credentials` (ERR-1,
    `error_registry.json`).
  - DEV §20 gives the providers' lines in one table of provider lines
    (codes, text, processed text, order) that DEV-20.4 orders, a new
    provider a row of it, with the short forms and the terms lines in
    tables of their own; every line keeps its code and its wording. The
    line of a provider the table does not hold, declared by a deployment
    (an operator's own network), follows the table's lines, and a GUI
    view's strip shows, after the kit's own lines, the lines the GUI
    declares for it (`screen-lines` of `<nogat-sources>`) (DEV §20,
    DEV-20.4, DEV-20.5, ECO-087).
  - CAMELS-PL is a data source of the ecosystem: a product with its data
    carries L, naming the exact release with its DOI and CC BY 4.0, and LP
    once processed; what it took from IMGW-PIB carries S and P, what is
    derived from E-OBS the acknowledgement E and the terms line RE (the
    E-OBS data policy: non-commercial research and education), its E-OBS
    series served by a GUI or a REST API only where the deployment turns
    them on, and what is derived from G2DC-PL+ (CC0 1.0) its citation D;
    the regulamin's template gains the blocks `camels-pl` and `e-obs`, in
    place, and the reference cases of a published data set are pinned to
    its release (DEV §20, DEV-20.7, DEV-20.12, CMP-6.10, ECO-086).
  - What CAMELS-PL took from IMGW-PIB and what is derived from it carry the
    terms line RD as well as S and P; its other data take no terms line,
    except RE on what is derived from E-OBS. CAMELS-PL's licence is that of
    its release's Zenodo record; the data description's CC BY-NC 4.0 is
    disregarded (DEV-20.7, DEV-20.12, ECO-088).
  - The GUI kit becomes version 1.2.0: `screen-lines` of `<nogat-sources>`
    and the blocks `camels-pl` and `e-obs` of the regulamin (ECO-086,
    ECO-087).
- 1.1 (published with Nogat `v0.2.0`, tag `std-1.1`):
  - A file a tool names for a user (a GUI's download, a REST attachment, a
    file a command writes into `output_dir` under a name it picks) is
    `<tool>_<content>_<qualifiers>.<extension>`: the registry name, English
    content words, identifiers unchanged, ISO dates and a person's text in
    lower-case ASCII with `-`; the hand-off file is
    `<producer>_handoff_<subject>.json` (DEV-19.21, DEV-15.5, ECO-083).
  - An identifier naming a data provider uses its national acronym without
    diacritics and without its legal suffix (`IMGW`, `pl.imgw.*`, `imgw` for
    IMGW-PIB; `CHMU`, `cz.chmu.*`, `chmu` for ČHMÚ), a slug or a store
    directory of one provider's data starts with it (`imgw_hydro_daily`,
    `imgw_stations`), and a CSV carries the lines in `attribution` and
    `terms_notice` only (DEV-2.5, DEV-20.5, DEV-20.6, ECO-082).
  - On a screen up to 860 px wide the GUI sources strip folds to one line,
    the lines cut with an ellipsis and unfolded in place by „więcej”
    (DEV-20.5, ECO-080).
  - The GUI kit becomes version 1.1.0: the draft regulamin for operators and
    the strip folded on a phone (ECO-081).
  - An instance that an operator other than the author runs may show the
    operator's logo and name beside the project's mark, which stays as the
    favicon and in the top bar, with the logo served from the GUI's own
    origin; it serves the operator's own regulamin, drafted from the kit's
    `nogat-terms-operator.md`, in place of regulamin 1.0, whose statement of
    § 3 belongs to the author's instances (DEV-15.3, DEV-15.7, DEV-15.8,
    ECO-079).
  - New topic document COMPUTATIONS.md with the prefix `CMP`: every formula
    of a project that computes (`computes: true` in the registry) is
    declared once by a spec, refuses physically impossible input and failed
    preconditions, warns outside its applicability range, never returns a
    non-finite or impossible value, and is verified by reference cases,
    oracles and generated range, type and property tests; gross defects are
    released at once (CMP §1 to CMP §9, ECO-078).
- 1.0 (published 2026-11-17, tag `std-1.0`):
  - The first `nogat` release is `0.1.0`; `nogat` stays `0.y` until the
    author makes a release `1.0.0` (HUB-7.4, ECO-076).
  - `verify-candidate` runs `set verify`: members with a package in the
    candidate's environment, an app on its own lock, a member without the
    profile `tool` on Linux only; the run URL is `runs` in `members.toml`
    (REL-6.4, REL-6.5, HUB-4.9, ECO-077).
  - `commands list --json` returns the summary `<tool>-command-list/1`,
    with its schema `command-list-1`; `commands schema --json` returns the
    catalog `<tool>-commands/1` (AGI-2.4, AGI-4.1, ECO-075).
  - The author names the members of a release set; an app among them is
    released by its own tag at the set's commits and is not installed by
    `nogat` (REL-6.1, ECO-074).
  - Everything is version 1 until the first release with its tag on `main`,
    Nogat's first, then each project's: schemas, document types, file and
    database formats, protocols, the GUI kit (`1.0.0`, from 0.7.1 with its
    files unchanged) and the regulamin (1.0). Only the author's consent
    changes a version; an agent never raises a package version, a schema
    id, a format or protocol number, the kit version or the regulamin
    version on its own; kit copies are compared by hashes, not by version
    (REL-1.4, AGI-4.1, DEV-15.7, ECO-072).
  - A processing line never names the processing: CP is exactly „Dane ČHMÚ
    zostały przetworzone”; a reader treats old CP lines with parenthetical
    detail as CP, once. P, PP, G, SG and Z keep their existing detail-free
    wording. Kit 0.7.1 carries CP in `LINES` and the regulamin 1.0 with the
    ČHMÚ example corrected in place (DEV-20.3, DEV-20.4, ECO-071).
  - A public GUI links „Regulamin” in exactly the app menu, the foot of its
    left rail and its welcome window, through `fillSources()`; no footer or
    status bar carries the link or the statement, which opens § 3 of the
    regulamin only (DEV-15.7, DEV-15.8, DEV-15.13, DEV-20.5, ECO-070).
  - One shape for a GUI's info texts, behind „(i)”, in a help popover or in
    „Objaśnienie metod”: a definition, then the formula, how to read the
    value and the sources where they apply; Polish and impersonal; no
    personal experience, internal identifier, development status or
    implementation detail the user cannot act on; at most about 400
    characters without the formula and the sources, the rest in the GUI's
    guide (DEV-15.14, ECO-069).
  - One admin panel for every GUI that stores reports or statistics: the
    page at `/admin/` and the API under `/api/admin/`, nothing else to
    protect; every admin route checks `X-Admin-Key` against
    `<PREFIX>ADMIN_API_KEY` or `<PREFIX>ADMIN_API_KEY_FILE`, read per
    request, and refuses with `401 unauthorized` and the reason
    `admin_key_not_configured`, `admin_key_missing` or `admin_key_invalid`;
    no key is generated or logged; one core API for the reports, the
    statistics and the status; the page is the kit's `<nogat-admin>`, with
    no footer statement, regulamin link, app menu or stats count (DEV-15.13,
    DEV-15.4, DEV-15.7, DEV-15.8, DEV-15.11, DEV-15.12, ERR-1, ECO-067, kit
    0.7.0).
  - Products with GUGiK, ISRIC SoilGrids or ČÚZK data carry the new lines
    G, SG or Z, after CP, and a GUI view's strip their short forms GK, SK
    and ZK; a GUI loads no script, style or font from another server;
    regulamin 1.0, published on 2026-11-13, is corrected in place: the
    block `gugik` links GUGiK's conditions of reuse, the block `esri` is
    gone, § 8 ust. 5 names the map layers of other providers, and the
    history links `develop` (DEV §20, DEV-20.4, DEV-20.5, DEV-20.7,
    DEV-20.9 to DEV-20.11, DEV-15.7, ECO-068, kit 0.6.2).
  - One logging convention for every server: access, application and
    lifecycle records in `nogat-log/1` JSON Lines under
    `<state_dir>/<project>/logs/`, deleted by the server after 14 days;
    standard output and error get only lifecycle records and errors reduced
    to their type; the User-Agent as a class of four values; query parameters
    that may carry personal data without their values; uvicorn's and nginx's
    own logs off; Docker's `local` driver; `state_dir` in `[nogat]`; the
    reference module `reference/nogat_logging.py` and the schema
    `schemas/log/record-1.schema.json`, reported by `drift`; regulamin 1.0
    § 8 ust. 3 revised in place in kit 0.6.1 (DEV-12.4 to DEV-12.9,
    DEV-15.6, DEV-15.10, DEV-18.1, DEV-18.2, HUB-4.1, ECO-066).
  - Products carry only what the providers require and link their terms:
    the terms-of-use notice N and the line H are gone, the terms lines RD,
    RH and RK name the terms they link („Regulamin danych IMGW-PIB: …”),
    and no product restates a provider's terms; the regulamin's source
    blocks hold only the provider, its lines and the link (DEV §20,
    DEV-20.4, DEV-20.7, ECO-065, kit 0.6.0).
  - Every link to a GUI's regulamin, in its footer, the app menu and
    `<nogat-sources>`, opens a new tab, so the GUI's session stays
    (DEV-15.7, kit 0.5.1).
  - A GUI view shows the providers' lines in one compact strip, the kit's
    `<nogat-sources>`: S, P, PS, PP and CK, the new short form of C, each
    once, then „Źródła i warunki”, a dialog with every line and the terms,
    also in a welcome window; products keep the full lines (DEV-20.5,
    DEV-20.7, ECO-064).
  - No log of a public GUI or its proxy, access, error or application,
    holds the client's IP address; `[nogat] operator` gains
    `mail_provider`, `mail_transfer` and `processor_cookie` (DEV-15.10,
    DEV-18.1, ECO-063).
  - Public GUIs (Hydrograf, Hydrolog, Obserwator) are used without signing
    in; each shows the statement of what the services are in every footer,
    limits requests per IP address held in memory only, logs without IP
    addresses for 14 days, counts visitors in anonymous daily totals and
    takes „Zgłoś uwagę” reports without contact fields in one format; the
    regulamin is version 1.0, its processor two keys of `[nogat] operator`
    (DEV-15.7 to DEV-15.12, DEV-18.1, ECO-062).
  - A GUI open to other people serves one regulamin filled from the kit's
    template at `regulamin.html` and links „Regulamin” from every view and
    the app menu; `[nogat] operator` holds who runs the deployment
    (DEV-15.7, DEV-18.1, ECO-061).
  - Every product with IMGW-PIB or ČHMÚ data carries the lines their terms
    prescribe, verbatim, on every surface: S and P (danepubliczne.imgw.pl,
    hydro.imgw.pl with H), PS, PP and the monograph for PMAXTP, C and CP for
    ČHMÚ under CC BY 4.0, and the notice of the IMGW-PIB terms of use with
    their addresses; data of hydro.imgw.pl are never shown as archive;
    `nogat-handoff/1` gains the optional `attribution` and `terms_notice`
    and stays `/1` (DEV §20, DEV-15.5, AGI-4.1, ECO-060).
  - Numbers count from `main`: a version of the standard exists from its tag
    on `main`, and `develop` carries the next one; a document's `<n>`
    increments only past a number released on the producer's `main`. The
    drafts called 2.0 and 2.1 on `develop` are published as 1.0, and the
    shared standards of 2026-01-29 are archived as `legacy/shared-2026-01/`
    (HUB-6.1, AGI-4.1, ECO-056).
  - Agent-facing text by channel: `--json`, MCP and REST without
    `Accept-Language` are English, human-readable output follows `lang`
    (AGI-9.2, AGI-6.4, DEV-2.2, ERR-6, Zen 9, ECO-042).
  - Needs between projects are GitHub issues labelled `request` in the
    target repository; `docs/requests/` is gone (DEV-17.1, DEV-17.5,
    ECO-043).
  - Nogat's tooling reports errors by the shared registry (HUB §4, ECO-044).
  - Precedence of conflicting requirements (How to read the rules, ECO-045).
  - The standard is tagged when published to `main`, not at every change
    (HUB-6.1, ECO-046).
  - An approved plan carries an `Approved:` line (DEV-17.4, ECO-047).
  - Nogat's AGENTS.md is a routing table with links, generated from the
    `routes` of the registry and checked by the gate (HUB-2.9, HUB-4.3,
    ECO-048, ECO-052).
  - Hotfix commits are checked on entry to `main`; messages are checked on
    every pull request into `develop` (DEV-4.5, ECO-049).
  - Canonical schemas of the result envelope, error document and catalog in
    Nogat `schemas/agent/`, copied by projects with the error registry; the
    contract they encode: stdout on errors and outcomes, failed units with a
    code, `validate_command`, MCP catalog tool names, MCP families
    (AGI-2.1, AGI-2.2, AGI-3.2, AGI-3.3, AGI-4.1, AGI-4.2, AGI-5.9, ERR-3,
    ECO-050).
  - One data-output convention for tools with a versioned store: plain files
    or the store, the same options, defaults, errors and result in every tool;
    `standard` checks the marker list against the registry (DEV §19, AGI-3.4,
    AGI-4.3, DEV-18.2, ERR-1, HUB-4.7, ECO-051).
  - A consumer that pins a producer by commit supports the producer's
    development versions of the pending release (`>=0.8.0.dev0,<0.9`) and
    checks versions with that range; tests find repository files from their
    own location, not through the installed package, because members are
    installed as wheels; producers ship `<package>.testing` in the wheel
    (REL-5.6, REL-2.5, REL-6.5, DEV-10.6, ECO-053).
  - A tool whose CLI lines other projects store or pass on exposes
    `parse_command` and `format_command`; catalog example calls are canonical
    lines (AGI-2.1).
  - Projects belong to Archiwista; a `project` command is no longer an
    example of a store-only command (DEV-19.18, ECO-054).
  - Every GUI follows the visual identity in Nogat `design/`: tokens, both
    themes, the project's mark, Archiwista's shell (DEV-15.3, ECO-055).
  - Every GUI links to the others through the kit's app menu and hands data
    off as `nogat-handoff/1` through the kit's `nogat-handoff.js`; copies of
    Nogat's kit, tokens, marks and schemas are byte-identical and reported by
    `drift`; Nogat runs no GUI (DEV-15.4 to DEV-15.6, DEV-18.1, HUB-1.1,
    HUB-4.1, ECO-050, ECO-058).
  - Station data of IMGW-PIB and ČHMÚ: Archiwista orders the downloads
    through Obserwator's library and keeps the raw data, Obserwator keeps
    the harmonized series, catalogs and analysis results, Hydrolog computes
    every analysis; amends ECO-054 (ECO-059).
  - The registry's optional `gui` interface: the command that serves a
    project's browser GUI (HUB-2.1).
  - A candidate's `members.toml` holds the commit every consumer pins; the
    `set` commands check, write and move the pins, and the registry's
    optional `branch` names where a project's code lives (REL-6.4, HUB-2.1,
    HUB-4.8, HUB-4.9).
  - Consistency fixes: approvals in ADOPTION_PLAN follow DEV-3.3; DEV-3.6
    covers the `main` → `develop` pull request and claims only what the
    ruleset enforces; DEV-6.3 covers environments, not wheel checks; a
    security fix is a patch release set (HUB-7.4, DEV-13.6); AGENTS.md is
    required for tools with a CLI (DOC-1.1); the hub's CI (DEV-7.7);
    `nogat doctor` reads tool members (HUB-7.3); description limits only in
    DOC-1.7; DOC §2 names `pyproject` as the master description; the error
    tables are generated from `error_registry.json` with an anchor per code
    (ERR-4); ADR statuses include `amended by …` with a date (DOC-8.1).
  - Zen of Nogat; every requirement mandatory, `MAY` for options, no SHOULD
    (ECO-033).
  - The registry holds structure only; the drift command reads versions and
    pins from the repositories (HUB §2, HUB-4.1, ECO-034).
  - Minimal support (the latest release, on the CI platforms) and three
    channels, PyPI, GitHub Releases and the MCP Registry; the rest waits for a
    user (REL §3, REL-7.1, ECO-035, supersedes ECO-032).
  - Three profiles, `tool`, `app` and `hub` (DEV §1, ECO-036).
  - One release path: release pull request, merge commit into `main`,
    annotated tag, hotfix branch; the `verify-candidate` workflow for release
    sets; `nogat` installed from its git tag until its members are on PyPI
    (REL §2, REL §6, HUB §7, DEV-3.6, ECO-037).
  - Commit messages and authors are checked once, on entry to `develop`
    (DEV-4.5, ECO-038).
  - One plan kind, one request list, a short PROGRESS (DEV-17.4, DEV-17.5,
    DOC §6, ECO-039).
  - Dependabot for GitHub Actions only; the audit informs (DEV-13.6,
    ECO-040).
  - Open decisions settled: Hydraulik stays MIT (ECO-041), the `nogat`
    package ships the registry (HUB-7.3), the MCP start form is settled at the
    rename (ADOPTION_PLAN 6.1).
  - Added to the 2.0 draft earlier the same day: exchanged data in
    the registry (ECO-024, HUB-2.5 to HUB-2.7); release sets and the `deps`
    comparison (ECO-025, REL §6, HUB-4.6); the user package `nogat` and the
    `nogat-` prefix (ECO-026, ECO-022, HUB §7); removal of Nogat's legacy
    scripts and data (ECO-027); one user environment for all tools (ECO-028,
    DEV §18); producers' testing modules (DEV-10.6); protected branches
    (ECO-030, DEV-3.6); external contributors keep their identity (ECO-031,
    DEV-16.5); ecosystem user documentation (DOC §12); gate and CI templates
    in `ci/`, with Nogat's own gate in CI; generated `docs/ECOSYSTEM_MAP.md`
    (HUB-4.5).
  - Merged IDs: DEV-6.6 into DEV-6.4, REL-1.2 into REL-1.1, REL-6.3 into
    REL-6.2, REL-7.2 and REL-7.3 into REL-7.1.
  - Deleted IDs: DEV-3.2, DEV-8.4, DEV-11.2, DEV-16.3, DOC-1.3, DOC-5.5,
    DOC-6.2, DOC-9.2, AGI-10.2, AGI-10.3, AGI §11, REL-5.5, HUB-2.2, HUB-4.4,
    HUB-5.1, HUB-5.3, HUB-6.2, and the third-party tools item of HUB-1.1.
  - The draft called 2.0 (2026-10-19): rewritten from project practice;
    English-only documentation; agent-first interface standard; shared error
    registry; `src` layout; uv; release and distribution channels; hub
    requirements (ECO-004).
