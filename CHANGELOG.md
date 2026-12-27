# Changelog

All notable changes to Nogat are documented here. The format follows
[Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/); versions of
the standard are listed in [standards/README.md](standards/README.md).

## [Unreleased]

## [0.14.0] - 2026-12-27

- Release set `v0.14.0` (`release-sets/v0.14.0/`, REL-6.6, HUB-7.2): candidate-36, with its run of the
  workflow `verify-candidate` (52155561157; its result in the set's README), and every
  member at a release tag:
  Kartograf `v0.18.0`, Obserwator `v3.16.0`, Hydrolog `v0.20.0`, Archiwista `v0.15.0`, Statystyk
  `v0.6.0`, Meteorolog `v0.5.0`, Szkarpawa `v0.9.0`,
  Tuga `v0.1.1` and Hydrograf `v0.16.0` (an app on its own lock, not installed by the set).
  The set's README says what to do before an upgrade. As before, the set is installed as
  an environment, not with `uv tool install` (a deviation from HUB-7.1, HUB-7.2 and REL-6.1).
- Standard 1.15 is published: it reaches `main` with this release, and the merge
  commit is tagged `std-1.15` (HUB-6.1). Its changes are listed in `standards/README.md`.

### Added

- Standard 1.15: its two larger changes are ECO-137 and ECO-138, below.
- DEV §20 has the lines GO and ZO of a file of GUGiK or ČÚZK as published („… bez zmian”)
  in the rows of G and Z, which stay for processed data, and the rule DEV-20.18: a program
  that makes a product of such a file writes G or Z (ECO-138). The short forms GK and ZK
  stand for both.

### Changed

- 30 more entries leave the conformance baselines, of Kartograf (18), Hydrograf (6), Statystyk (4)
  and Obserwator (2), whose documents are written under the present names. `store prune`, the
  operator's command that deletes versions, stays out of a catalog without an entry
  (AGI-3.19 amended, ECO-137).
- `hydraulik-waves/1`, a document that nothing writes, leaves the registry.
- `drift` and `conformance` take a copy of `error_registry.json` that differs in
  `standard_version` alone as current; `drift` shows the version it names (DEV-15.6
  amended). A new version of the standard made every copy stale.
- Oceanolog is a program Obserwator runs for the analyses of the Copernicus Marine
  platforms, no longer a planned one.

## [0.13.0] - 2026-12-27

- Release set `v0.13.0` (`release-sets/v0.13.0/`, REL-6.6, HUB-7.2): candidate-35, with its run of the
  workflow `verify-candidate` (52031790458; its result and two known faults in the set's README), and every
  member at a release tag:
  Kartograf `v0.17.0`, Obserwator `v3.15.0`, Hydrolog `v0.19.0`, Archiwista `v0.14.0`, Statystyk
  `v0.5.2`, Meteorolog `v0.4.2`, Szkarpawa `v0.8.1`,
  Tuga `v0.1.0` and Hydrograf `v0.15.0` (an app on its own lock, not installed by the set).
  The set's README says what to do before an upgrade. As before, the set is installed as
  an environment, not with `uv tool install` (a deviation from HUB-7.1, HUB-7.2 and REL-6.1).
- Standard 1.14 is published, the data model: it reaches `main` with this release, and the merge
  commit is tagged `std-1.14` (HUB-6.1). Its changes are listed in `standards/README.md`.

### Added

- The routing table tells how to get the outline of a catchment without Hydrograf's
  server, and its CN: both stood in no route.
- Standard 1.14: the data model (`standards/DATA_MODEL.md`, rules
  `DAT-…`, ECO-135), one table of rules with an example each: stations as
  provider and code, dataset keys by the area of the data, moments in UTC, the
  interval of a daily value, the hydrological year, units, places and heights,
  forms of CSV and JSON, provenance, copies of stores, the current version,
  deletion by the operator alone, downloads. A project that reads a provider's
  files declares its conventions with control cases (CMP-1.8).
- `interval` has `periods` where the meaning of a daily value changed, each with `from`
  and `to`, beside `known: false` for a reader that does not know them; a reading of one
  moment has the length `PT0H` (DAT-3.3).
- `series_vertical_crs`, the system of the levels a program was given (DAT-10.1), and the
  units `W/m2`, `degC/d` and `1/h`, with the four fields of Meteorolog and Oceanolog that
  take their suffixes. `bottom_salinity_threshold` of Oceanolog keeps its name: a
  practical salinity has no unit.
- The height systems of the vocabulary know the names the providers' files have:
  `Kronsztad86` of IMGW-PIB's station pages (`EPSG:9650`) and the four further forms of
  `BSCD2000(…)` in Copernicus Marine's sea levels (DAT-5.2).
- `vertical_epoch` is a number where it is a decimal year (`2000.0`) and a text only for a
  span of years (`"1986-2005"`, DAT-5.2). A new field name that holds `null` counts as
  absent beside the old one (DAT-1.1).
- The registry names Obserwator's documents by the ids they carry: `obserwator-series-csv/1`,
  `obserwator-hec/1`, `obserwator-pmaxtp-result/1`, and new `obserwator-series-export/1` and
  `obserwator-profile/1`. Oceanolog's reading of its series and profiles has an edge.
- CAMELS-CZ of ČHMÚ is a data source (`camels-cz-chmu`, the provider `camelschmu`), under CC
  BY-NC 4.0, with the lines LC, LCP and EL in DEV §20 and the rule DEV-20.17. One rule holds for
  every data set of the CAMELS family: geometry by Kartograf, the rest by Obserwator (ECO-136).
- `commands-1` knows the optional `label` of an option, its name for a person, and its
  Polish one in `i18n.pl` (AGI-2.3). A project with a copy of the schema copies it again.
- The units table has `degC d`, the excess of a temperature summed over days, with the
  suffix `_degc_days`; Oceanolog's `intensity_cumulative_c_days` is
  `intensity_cumulative_degc_days` (CMP-4.3, DAT-10.2).
- The units table has `km/h` and `kn` (the knot, 1852 m in an hour), in which many wind
  files are written (CMP-4.3).
- The units table has `dam3` and `hm3`, the volumes of a storage table (CMP-4.3).
- The units table has `hPa`, `J/cm2` and `mm/cm`, and three texts that convert into
  nothing: `okta`, `PSU` (practical salinity) and `0/1` (a flag). Obserwator's variables
  declare them (CMP-4.3).
- `schemas/exchange/provenance-1.schema.json`, `nogat-provenance/1`: the file
  `PROVENANCE.json` beside a CSV or in a plain directory, a block for each file: its
  producer, its computation, its inputs and the providers' lines (DAT-7.1).
- `nogat_http.py`, a reference module without a connection of its own: the
  `User-Agent` of a program, which failures are tried again and after how long, and
  the one second try of a scheduled download (DAT-9.3, DEV-13.2). `drift` and `sync`
  know it.
- `conformance` has the rule `NC-DATA`, the names of the data model in a project's
  published schemas, its `openapi.json` and its catalog: an old field name without
  the present one beside it, a closed schema of an exchanged document, a document
  without a schema, a dataset key outside DAT-2.2, a height without its system. The
  baselines hold what each project changes in its own step.
- `drift` and `sync` know copies of `standards/vocabulary.json`.
- `ecosystem.yaml` lists `providers`, one id per organisation, and each data
  source names its own (HUB-2.7); `validate` refuses a source without a provider
  and a provider without a source. New sources: `pgw`, `dlr` and `gdanskiewody`.
- `vocabulary.json` has the names of the data model with the names they replace
  (`data_fields`), the systems of heights with their spellings (`height_systems`)
  and the fields of each project's documents that take a new unit suffix
  (`renamed_fields`). `standards/reference/hydrological_year.json` holds the
  reference cases of the hydrological year.
- `nogat-handoff/1` accepts `peak_discharge_m3_per_s` beside
  `peak_discharge_m3s`, `station_code` beside `station` in an origin, a dataset
  key as `source`, and the optional `provider`, `dataset`, `series_version`,
  `sha256`, `computation_version` and `formula_versions`;
  a field may be renamed so in this one wave (AGI-4.1). Projects copy the schema
  before they write a new name.
### Changed

- Obserwator is described by what it covers, hydrological, meteorological, hydrogeological
  and oceanographic stations of several countries, in the registry, the map, `AGENTS.md` and
  its social image; they named IMGW-PIB and ČHMÚ alone.
- 44 known findings leave the baselines of Hydrograf, Obserwator, Kartograf and
  Tuga, whose round of readers met them.

## [0.12.0] - 2026-12-26

- Release set `v0.12.0` (`release-sets/v0.12.0/`, REL-6.6, HUB-7.2): candidate-34, verified by the
  workflow `verify-candidate` (run 51896901357; its result in the set's README), with every member at a
  release tag: Kartograf `v0.16.0`, Obserwator `v3.14.0`, Hydrolog `v0.18.0`, Archiwista `v0.12.0`, Statystyk `v0.5.0`, Meteorolog `v0.4.0`, Szkarpawa `v0.8.0`,
  Hydrograf `v0.13.0` (an app on its own lock, not installed by the set) and, new in the set, Tuga
  `v0.1.0`. The set's README says what to do before an upgrade and names the six
  patch releases of 2026-12-26 that the set does not hold. As before, the set is installed as
  an environment, not with `uv tool install` (a deviation from HUB-7.1, HUB-7.2 and REL-6.1).
- The set also publishes the round of 2026-12-25, which released its members without `nogat`
  (REL-6.6): candidate-30, verified by run 51704970524, then Kartograf `v0.15.0`, Obserwator `v3.13.0`,
  Hydrograf `v0.12.0` and Archiwista `v0.11.0` with their patches of that day.
- Standard 1.13 is published: it reaches `main` with this release, and the merge commit is tagged
  `std-1.13` (HUB-6.1). It holds 1.12, which was never published on its own. Their changes are listed
  in `standards/README.md`.

### Added
- Standard 1.13: one table of units (CMP-4.3, ECO-133). `UNITS`
  of `nogat_formulas.py` gives each unit its text (`m3/s`), its suffix in names
  (`_m3_per_s`), its UCUM code and its CF name, and has 41 units; `convert()`
  takes a key or a text. `vocabulary.json` lists the names without a suffix
  under `unsuffixed`. `NC-UNITS` reports `missing_suffix`, a declared unit whose
  suffix the name lacks, and no longer `unit_conflict`, which a suffix rules
  out. A project with a copy of `nogat_formulas.py` copies it again.
- Standard 1.13: the convention of the command line (AGI §3,
  ECO-134), for every project that has one; `vocabulary.json` has the options it
  shares, `--input-file`, `--sheet`, `--dataset`, `--product`, `--release`,
  `--provider`, `--year-type`, a point's and the short flags among them, and
  `--crs` alone for the CRS of `--bbox`.
- `conformance` has the rule `NC-CLI`, the convention of the command line in the
  committed snapshots: a value without a flag, a short flag, an on-or-off option
  without its pair, a command without a group or named `check`, a command that is
  in the catalog or the CLI alone, a box without its CRS, a date without `format`,
  a file's option without `-file`, a write without `--check`. `NC-NAMES` reports
  the names `vocabulary.json` lists under `deprecated` (`first_year`, `bbox_crs`,
  `dry_run` …). The baselines hold what the tools rename in their own steps.
- The group `jobs` is allowed to an `app` whose own jobs are its product
  (AGI-6.1, ECO-134). `commands-1`, and with it the command an error, a result
  and a command list name, takes `jobs …` and refuses the reserved group `docs`;
  `NC-CLI` reports `reserved_group`: `server` or `docs` in any project, `jobs` in
  a `tool`. A project with a copy of `commands-1.schema.json` copies it again.
- A refusal is not a result: a changed error raises no `computation_version`
  (CMP-2.9, ECO-134).
- `nogat_cli.py`, a reference module: 17 checks that run a project's program
  against AGI §3, its documents and exit codes, its flags in both places, help,
  language and colour, a plan that changes nothing, a box without its CRS, and old
  names, which warn and give the result of the new ones (AGI-3.21). `drift` and
  `sync` know it, and `NC-COPIES` asks for it where the registry names a CLI.
- `nogat_interface.py` writes an option's `short` and `negative`, marks old names
  (`old_names` on the declaration, `old_commands` and `removed_in` of the reader;
  `NC-CLI` reports an old name past its release, and one without it) and reads
  `config show` with `settings` as a list. Projects copy it again.
- Standard 1.12: Hydrolog's `docs/podrecznik/` is the ecosystem's
  handbook of applied hydrology, the one documentation in Polish and under
  CC BY 4.0 (DOC-1.2, ECO-132). The registry has Hydrolog's development
  dependency on Meteorolog, whose formulas it shows.
- Standard 1.12: a published table that several projects use has
  one home, and a stored product records the table's version (CMP-2.5). The
  registry names Hydrolog as the home of two: the curve numbers of BDOT10k's
  land cover (`hydrolog-cover-cn`) and the soil groups of the texture classes
  (`hydrolog-texture-hsg`).
- Standard 1.12: a locked install fixes its build backends
  (DEV-6.3) and no package names another project without its address (REL-5.1).
  `NC-PINS` reports `unconstrained_backend`, `other_backend` and
  `bare_sibling`; `set check` fails while the candidate names no version of a
  backend the consumers declare (REL-6.4, HUB-4.9), and `set readme --check`
  when it names another one than Nogat's own `pyproject.toml`, which fixes
  hatchling 1.33.0 and setuptools 84.2.1. The baselines hold the projects'
  missing versions and the bare Kartograf of Obserwator 3.12.0.
- Retman is `paused` in the registry until 2027-12-31 at the latest: the routing
  table of AGENTS.md no longer sends a task to it, and `validate` refuses the
  routes of a paused project (HUB-2.1, ECO-131).
- The registry has Tuga, the servers' shared HTTP layer, a library with the
  exchanges `tuga` and `tuga-testing`, and Szkarpawa's dependency on it
  (ECO-120), with its mark and accent in `design/`; Koga provides
  `koga-store/1`, and `own_components` names Latarnik's.
- Standard 1.12: what a page of another site can send a server
  (AGI-6.9, ECO-127), how long a server keeps a provider's answer (AGI-6.8,
  ECO-128), one `Sunset` day per project (REL-1.5, ECO-129), the edition of the
  PMAXTP atlas (DEV-20.2, ECO-130).
- `interface/`, the snapshot of the hub's own command line `scripts/ecosystem.py` and
  its error codes, written by `scripts/interface.py`; the gate fails while it is
  stale (AGI-4.5).
- `sync <project>` refreshes every copy of Nogat's files the project holds, not
  only the required ones, from a tag or `--ref`, leaves a file that is no
  version of its source, and lists each copy with its SHA-256 beside the
  project's error registry (HUB-4.1).
- Standard 1.12, ECO-126: `library.json` takes the `modules` a
  project names public, `nogat_interface.read_library` writes them and `NC-LIB`
  accepts an import from them (AGI-7.1).
- `conformance` rules `NC-HTTP` (served routes, their methods and OpenAPI
  against AGI §6) and `NC-DEPLOY` (registered ports, each credential from the
  two files of its own name, addresses in the shared table); `config.json` of a
  snapshot takes a credential's `files`.
- Standard 1.12, ECO-125, the deployment rules: an account per
  service with encrypted credentials (DEV-18.8), the modes of directories
  (DEV-18.9), job logs in the journal (DEV-12.10), the table of addresses
  `[nogat.services]` (DEV-18.1), no credential from a variable's value
  (DEV-13.1).
- The registry's `interfaces.ports`: a default port for every server;
  `validate` refuses a port two servers hold and a server without one
  (HUB-2.10).
- Standard 1.12, ECO-120: Latarnik is the required front of a
  public deployment, in a private repository, and the tools serve computation
  only; AGI-6.13 (a client's key), DEV-15.22 (a GUI's own routes) and the
  changes listed in [standards/README.md](standards/README.md#changelog);
  DEV-15.4, DEV-15.5 and DEV-15.7 to DEV-15.19 are retired.
- The registry's `interfaces.ogcapi` lists the OGC API collections a project
  serves; `validate` refuses an id two projects list and a public project's
  dependency on a private one, and `set` refuses a private member.
- `nogat_logging.py`: `ServerLog.access` and `AccessLog` take `site`, the GUI a
  front served the request for.

### Changed

- Koga 0.1.0 is in the registry with its interfaces: `koga`, `koga mcp`, `koga server` and the package,
  and two tasks of the routing table. What it plans to build on Hydraulik, Obserwator and Kartograf
  stays `planned`.
- A tool's release without its GUI no longer waits for seven days of its page on Latarnik; only the
  deletion of the old GUI's data does (ECO-120 amended).
- The routing table names Archiwista's present commands, `slot find` and `project export`.
- The registry follows the tools' next releases: Kartograf, Hydrolog and Hydrograf have no page,
  theirs are Latarnik's, which is `active`; Obserwator's `gui serve` is deprecated until 4.0.0.
- The licence of the registry's `camels-pl` names IMGW-PIB's terms beside CC BY
  4.0 for its discharge, water levels and catchment boundaries (DEV-20.12).
- `nogat-server/1`: the base of an API major on the document's own host is
  relative to the document, `{"1": "../v1"}`, in the schema's description and
  examples, and so are `ogcapi`, `gui` and `terms` in the examples (AGI-6.7).
- `drift`, `set check` and `NC-PINS` ask for no pin of a dependency without
  `library` in `via`, a program or a server; `NC-CALLS` checks its stored calls,
  an outside consumer's against the producer's newest release; `validate`
  refuses a circle of package dependencies (HUB-2.6, REL-6.6).
- `NC-LIB` accepts `__all__` of a public module, which a re-export passes on.
- The registry's `pypi` of Obserwator is `null`: no release of it is on PyPI
  (HUB-2.1).
- The registry: Tuga is `active`, and Szkarpawa and Latarnik depend on it;
  Hydraulik reads Oceanolog's files, a dependency of kind `data`.
- `standard` compares the markers of DEV-19.12 with the ids of the registry's
  stores, Obserwator's data root and Koga's store included.
- The registry follows Hydrolog's ADR-0083: Hydrolog no longer depends on
  Obserwator, neither as a package nor for PMAXTP, and only reads the series
  files a user exports from it (kind `data`); a design rainfall takes a depth
  you give. Latarnik's entry names its `python_manifests` (HUB-2.8).
- The registry names Obserwator as the only project that fetches PMAXTP, after
  Hydrograf's ADR-099 and Hydraulik's ADR-0024: both take a rain depth you give,
  their routes say so, and Hydrograf's route of a catchment's design depth is
  gone. What they still read of Obserwator is a file the user exports (kind
  `data`). Seven known findings leave their baselines.
- The registry names Statystyk and Meteorolog as programs that Obserwator runs
  (its ADR-064): `status: active` in place of `planned`, so `NC-CALLS` checks the
  stored calls of both against their catalogs.
- 48 known findings leave the baselines of Kartograf, Obserwator, Archiwista and
  Hydrograf: keys and ports in their fixed places, canonical OpenAPI paths, units
  spelled as in `UNITS`, analyses by the tools that compute them. Four enter
  Archiwista's: the map tiles of its previews under `/api/`, a recorded deviation
  from AGI-6.1 (A-ADR-070).
- Standard 1.12: the units table of `nogat_formulas.py` has `m3`,
  `deg` and `percent`, and an option's `unit` is spelled as in the table
  (CMP-4.3), so `NC-UNITS` knows them. 13 known findings leave the baselines of
  Hydraulik, Hydrograf, Hydrolog and Oceanolog. A project with a copy of
  `nogat_formulas.py` copies it again.
- 24 known findings leave Hydrograf's baseline: its front key, credentials from
  files, its port, the security of its operator routes, a stale copy.
- Four known findings leave the baselines at candidate-30: the build backends of
  Kartograf, Obserwator and Archiwista, and Hydrograf's import of
  `kartograf.testing`, which is public now.
- The registry has the ids of Hydrograf's six collections under `/ogcapi/`
  (AGI-6.9): the streams from 1 ha, 10 ha, 1 km² and 10 km², the land cover and
  the terrain.
- Standard 1.12: a front composes `/ogcapi/tileMatrixSets` too
  (AGI-6.9), and `[nogat.operator]` has `logo` (DEV-18.1).
- 51 known findings leave the baselines of Szkarpawa, Statystyk, Kartograf,
  Obserwator, Archiwista and Hydrolog: copies refreshed, private imports gone,
  options removed with `precip pmaxtp`.
- 102 known findings leave the baselines of eleven projects at the pins of
  candidate-29: private imports, build backends without a version, credentials
  and ports without their fixed place, stale copies.
- Kit `2.0.0`, breaking (ECO-120): `design/kit/` holds the API page of a REST
  server alone, its three files unchanged since `1.6.0`. A project's copy of
  the former GUI components is its own code: `drift` no longer compares it, nor
  a copy of the manifest `nogat-kit.json`, and `sync` leaves both as they are.
- The registry's `own_components` names the directory of the GUI components a
  project keeps as its own code, Archiwista's `src/archiwista/web/nogat`, and
  `drift` lists it (HUB-2.1, HUB-4.1); the known findings on copies of the
  removed kit files leave the baselines.
- The code between two releases carries the development version `0.12.0.dev0` (Nogat REL-1.1); it
  called itself 0.11.0, a release it is not.

### Removed

- The kit's app menu, sources strip, hand-off module, base maps, map legend,
  charts, command builder and admin panel, with their guidelines, specimens and
  tests, and the mockups of Hydrograf and Hydrolog: Latarnik's own code from
  now on (ECO-120).
- The regulamin and its template for other operators, with `scripts/terms.py`:
  their text is written in Latarnik alone (ECO-120).

### Fixed

- AGENTS.md says that a command whose catalog entry has `check: null` has no
  plan, and its routes name Meteorolog's wind and Oceanolog's waves.
- The registry has the dependencies of Kartograf, Obserwator and Archiwista on
  Tuga and Koga's on Szkarpawa; USAGE names `sync` and `conformance`.
- Standard 1.12: corrections of fact, listed in
  [standards/README.md](standards/README.md).
- `conformance`: a program run as a Python module and a positional argument
  keep their Python names, and a re-export of `szkarpawa.nogat_formulas` is no
  stale copy; 24 false entries leave the baselines.
- `nogat_interface.py`: an option a child parser defines again is listed once,
  a paged `commands schema` is read command by command, and Python 3.13 writes
  `pathlib.Path` as the other versions do.
- `nogat_logging.py` passes mypy 2.5 in strict mode, and a record logged with
  `exc_info=False` is written; before, it was lost to the reduced error of the
  log's own failure (DEV-12.4).
- The registry names Latarnik's command line, `latarnik`.
- `NC-COPIES` and `sync` ask a library, a tool with no CLI, MCP server or REST,
  for no agent schemas (DEV §1).
- `sync` writes `tokens.css` whole under the comment of DEV-15.3; it dropped
  the file's own first comment, so `drift` read each synced copy as `modified`.
- `NC-SCHEMA` asks a project without an interface in the registry, such as the
  QGIS plugin Goniec, for no `interface/` snapshot (AGI-4.5).
- `NC-DEPLOY` takes `<project>-admin.key` for the fixed file of
  `<PREFIX>ADMIN_API_KEY_FILE`, the name ECO-067 gives it.
- `NC-HTTP` and `NC-PARITY` ask a front, which passes on its computations'
  `/api/v1/openapi.json`, for no OpenAPI document of its own (ECO-120).
- `conformance` reads copies and pins for `NC-PINS` at the ref it checks, as
  its other rules do, not in the checkout's working tree.
- The `audit` job of `standards/ci/ci.yml` leaves out the ecosystem's own
  distributions by their source in the lock, not by a list of names: a project
  the copied list did not know, Tuga, stopped the audit of six projects.
  `standard` compares no list of it with the registry any more.

## [0.11.0] - 2026-12-24

### Added

- Release set `v0.11.0` (`release-sets/v0.11.0/`, REL-6.6, HUB-7.2), the
  round of standard 1.11: candidate-28, verified by the workflow
  `verify-candidate` (run 51474385040; its result and the Windows failures in
  the set's README), with every member at a new annotated release tag:
  Szkarpawa `v0.6.0`, Statystyk `v0.3.0`, Kartograf `v0.14.0`, Obserwator
  `v3.12.0`, Meteorolog `v0.2.0`, Archiwista `v0.10.0`, Hydrolog `v0.16.0`
  and Hydrograf `v0.10.0` (an app on its own lock, not installed by the
  set). Each commits the snapshot of its interfaces (ECO-123). The
  third-party packages stay at v0.10.0's versions (143 packages in the
  lock). As before, the set is installed as an environment, not with
  `uv tool install` (a deviation from HUB-7.1, HUB-7.2 and REL-6.1).
- **A pair of this set that does not work together:** Obserwator 3.12.0's
  analyses do not run on Hydrolog 0.16.0. `obserwator analyses build` and the
  analyses its GUI computes on request call `stats` and `meteo` commands that
  Hydrolog 0.15.0 removed; they need Hydrolog 0.12.0 in an environment of its
  own, named by `OBSERWATOR_HYDROLOG_COMMAND` (the commands are in the set's
  README). Stored analyses and the rest of Obserwator are not affected.
- **Kartograf 0.14.0's page may stay empty on Windows** (`gui serve`; the set's
  README says when). Its command line, server and library are not affected.
- The set also publishes the round of 2026-12-18 and 2026-12-19, which
  released its members without `nogat` (REL-6.6): candidate-26, verified by
  run 50248662599, then Szkarpawa `v0.5.0`, Statystyk `v0.2.2`, Kartograf
  `v0.13.0`, Obserwator `v3.11.0` and its patch `v3.11.1`, Meteorolog
  `v0.1.2`, Archiwista `v0.9.0`, Hydrolog `v0.15.0` and Hydrograf `v0.9.0`.
- Standard 1.11 is published: it reaches `main` with this release, and the
  merge commit is tagged `std-1.11` (HUB-6.1); its changes (ECO-117 to
  ECO-119 and ECO-121 to ECO-124) are listed in `standards/README.md`. The
  kit is 1.6.0.
- `set check --ref <branch>` reads each consumer at its branch of that name,
  local or on origin, where it has one (a milestone's plan branches), else at
  its integration ref, and names the ref read in the manifest column
  (HUB-4.9).
- `set apply` moves a `tag` source of `[tool.uv.sources]` whose tag, peeled in
  the producer's fetched checkout, names another commit than the set's to a
  `rev` at the set's commit; a tag that names it stays (HUB-4.9).
- A candidate's README says that every consumer but the registry's outside
  consumers pins each member, by the commit or by a tag that names it;
  candidate-26's README regenerated.
- DEV-15.20 and ECO-117, standard 1.11: a GUI's server answers a path no
  route serves with `404`, never a page (under `/api/` the error document of
  `not_found`), and a path under the admin API that no admin route serves
  checks the key first (DEV-15.13 amended).
- AGI-6.11, DEV-15.21 and ECO-118, standard 1.11: every server, REST and
  GUI, answers `/health` without authentication with `no-store` and a JSON
  object with `status` and `version`: `200` and `ok`, or `503` and `failed`
  with a `reason` code, never an exception's text, `failed` only for a
  dependency the server owns (its database, its store); another tool being
  down is `source_unavailable` on the request that needs it, and a front such
  as Latarnik uses the same words; a public GUI neither limits nor counts it
  in the daily totals; uptime monitors check only this path, and
  `/api/v1/server` stays for discovery (AGI-6.7, DEV-15.9 and DEV-15.11
  amended).
- AGI-6.12 and ECO-119, standard 1.11: every REST server shows its OpenAPI
  document in the kit's API page at `/api/v1/docs/`, its three files copied
  byte for byte and answered with `no-cache` and a CSP of `'self'` alone;
  `/api/v1/docs` and a documentation page a release served (`/docs`,
  `/redoc`, `/api/docs`) answer `308` to it, and no other documentation
  page is served; `docs` is a reserved group (AGI-6.1 amended), and
  Szkarpawa copies the page for every tool on it (DEV-15.6 and ECO-106
  amended).
- GUI kit 1.6.0, the API page of a REST server (AGI-6.12, ECO-119):
  `nogat-api-docs.html`, the whole page, with `nogat-api-docs.js`, the
  element `<nogat-api-docs openapi="../openapi.json">`, and
  `nogat-api-docs.css`, both themes without `tokens.css`. It draws the
  document's `info` and servers, then the operations by tag, each opening to
  its `operationId`, address, description, access, parameters, request body
  and responses with their error codes, schemas (nested objects, arrays and
  variants, the document's `$ref`s followed, a recursive one named once) and
  examples as JSON; `#<operationId>` opens one, a filter („/”, Esc) narrows
  the list, and the keyboard reaches all of it. Every string of the document
  is a text node, a link only an http or https address; it asks its own
  server for the document alone and calls no operation. Its words are
  Polish, `API_DOCS_TEXTS`, with `element.texts` over them.
  `nogat-kit.json` carries `1.6.0` and the three hashes; `design/README.md`
  gives the serving contract; `design/specimen-api-docs.html` shows it on a
  sample document, `specimen-api-docs.json`; `tests/browser/test_api_docs.py`
  runs it under a CSP of `'self'` alone at the root and under a prefix, on a
  hostile copy of the sample and on documents it cannot draw.
- Standard 1.11; the version lines of `standards/`, `ecosystem.yaml` and
  `error_registry.json` agree (HUB-6.1).
- AGI-4.5 to AGI-4.7 and DEV-11.4, standard 1.11 (ECO-123):
  the committed `nogat-interface/1` snapshot format and its schema in
  `schemas/interface/`, with checks for missing members and secret
  defaults; an interface's gate checks freshness and Nogat checks
  candidate commits outside its gate. ECO-124 assigns deterministic
  API and CLI comparison tables to the checker.
- A copied `nogat_interface.py` reference module reads argparse and Typer CLI
  trees, public Python signatures and full command catalogs, and writes
  deterministic interface snapshots with documented absences (AGI-4.6,
  DEV-15.6); `drift` lists reference modules before their first consumer copy.
- `nogat_interface.py` also reads OpenAPI and every ASGI route (GUI pages,
  mounts, WebSockets and FastAPI's lazily included routers), the offline MCP
  tool list, `config show --json` (defaults with portable placeholders,
  credentials only as `secret: true`) and a project's stored calls of other
  tools.
- `nogat_interface.py` writes the same snapshot on every Python version and
  system: it renders signatures itself (`X | None` for `Optional`, no
  `typing.`), keeps a placeholder for each directory where two are one path
  (`read_config`'s `placeholders` map a placeholder to its directory), and
  writes `/` in paths and LF at line ends.
- `standards/vocabulary.json` (`nogat-vocabulary/1`) holds AGI-3.4's shared
  option names and DEV-8.3's function prefixes with meaning, type, unit and
  rule; `standard --write` generates both tables from it, and `standard`
  fails on a duplicate name, an entry without a rule or a unit outside
  `UNITS`.
- `uv run scripts/ecosystem.py conformance` (`scripts/conformance.py`, ECO-123)
  reads each project's committed `interface/` and tree at a git ref, never
  running it, and prints `nogat-result/1` with one `nogat-conformance/1`
  document: `--project`, `--ref`, `--rule`, `--report` and `--candidate N`
  (members at their commits from the tree or `origin/chore/candidate-N`, the
  others at their branch `--ref` where they have it, else at `develop`; a
  project with neither an interface nor a checkout is left out);
  `NC-SCHEMA` reports `no_snapshot` and `NC-COPIES` each copy a project's
  registry entry requires but its tree lacks (`missing_copy`). `--tables`
  writes the API and CLI comparison tables to `docs/` (ECO-124).
- `uv run scripts/ecosystem.py sync <project>` copies those files from a
  `std-X.Y` tag byte for byte (`tokens.css` with its DEV-15.3 comment),
  generates the project's `schemas/nogat/README.md`, and never commits;
  `--check` writes nothing, `--no-computes` leaves out the formulas copies.
- Conformance baselines `conformance/baseline/<project>.json`
  (`nogat-conformance-baseline/1`): each known finding by rule, project and
  stable id names what removes it; a known finding never fails, a stale
  entry is `to_remove` and fails only the run on every project
  (`--candidate N`), an outside consumer's `outside` finding never fails nor
  enters a baseline, and `--write-baseline --entry RULE:ID --remove-with
  TEXT` adds only the findings it names.
- The first baselines hold the known findings of thirteen projects (Nogat,
  Szkarpawa, Statystyk, Meteorolog, Oceanolog, Koga, Kartograf, Obserwator,
  Hydrolog, Archiwista, Hydrograf, Hydraulik, Retman), each naming what
  removes it; no `old_pin` or `behind_pin` and no outside consumer's
  `outside` finding. Findings that a pin without a snapshot hid enter once
  when the pin moves (ECO-123).
- `NC-PARITY` reads an interface the registry gives as `null` as absent, and
  `NC-LIB` reports a bare import of a producer the project does not declare.
- Rules `NC-SCHEMA` (snapshot members valid against `nogat-interface/1`,
  absences explained in `interface/README.md`), `NC-ERR` (codes, exit codes
  and HTTP statuses of `errors.json` as the shared registry has them),
  `NC-PARITY` (each interface the registry names has its member; MCP tools
  match CLI commands in a project without a catalog) and `NC-PINS`
  (`validate`, `deps` and `drift` as findings).
- Rules `NC-NAMES` (English names, the casing of each interface, another
  spelling of a shared option name, names the vocabulary lists as
  `deprecated`) and `NC-UNITS` (declared units in `UNITS`, unit suffixes that
  agree, one unit per name across projects); `vocabulary.json` may list
  `deprecated` names.
- Rules `NC-LIB` (a consumer's imports, read by AST outside its tests, within
  the producer's `library.json` at the pinned version; `old_pin` for a pin
  before the snapshot, `undeclared_import`) and `NC-CALLS` (stored command
  lines and REST calls against the producer's catalog and OpenAPI at the
  pin); an outside consumer's `old_pin` is marked `outside`.

### Changed

- The registry marks Latarnik `private`: `conformance` leaves it out of a run
  on every project.
- The registry drops Hydrolog's dependency on Meteorolog, which Hydrolog
  0.15.0 removed (ECO-108 carried out; the map regenerated), and the
  adoption plan's tools row takes credentials from a key file or the file
  `<NAME>_FILE` names (DEV-13.1), no longer from the environment.
- DEV-13.1, DEV-18.4, AGI-3.5 and DEV-15.13, standard 1.11 (ECO-121): a
  credential comes from a key file at a fixed path, mode `0600`,
  `<config>/nogat/keys/<project>-<name>.key` for what a project reads and
  `<config>/nogat/secrets/` for a deployment's own scripts, or from the file
  named by `<NAME>_FILE`; the variable `<NAME>` holds it only for a person's
  one-off command, and nothing secret is written on a command line, in a unit
  file, in a compose `environment` or in a log. ECO-028 and ECO-067 are
  amended.
- DEV-3.1, DEV-3.4, DEV-7.6 and REL-6.6, standard 1.11 (ECO-122): a
  cross-project plan works per stage on an integration branch
  `plan/stage-<n>` of each repository, created from `develop`, and per step
  on a branch `step/<id>-<slug>` from it, merged into it with `--no-ff`; on a
  step branch a light check (`ruff format --check` and `ruff check` on the
  changed files, mypy on the changed packages, pytest of the tests the change
  touches, the commit rules) replaces the gate before a commit, and the gate
  runs on the plan branch at the stage's milestone, before its one pull
  request into `develop`, where pins to unreleased commits move. A verified
  round may release members without `nogat`; the next `nogat` release
  publishes the set, at the latest at the end of the stage, or with the
  round's standard version while that version stays in preparation. Until a
  project has a release workflow, the author creates its GitHub Release from
  the CHANGELOG section after the tag.
- REL-5.3, REL-6.4, HUB-2.1 and HUB-4.9, standard 1.11 (ECO-122): the
  registry's new `outside_consumers` lists Hydraulik and Retman, consumers
  that are not members and pin members at their own pace; `set check` lists
  their pins that differ from the set as `outside` without failing and holds
  every other consumer to the set's commits. A pin by tag counts as the commit
  the tag names in the producer's fetched checkout, an annotated tag peeled,
  and a tag missing from that checkout makes the consumer `unreadable`.
  `set check` writes nothing, and `validate` checks that each outside
  consumer is a project with `python_manifests`. Statystyk, Meteorolog,
  Oceanolog and Koga list their `pyproject.toml` in `python_manifests`, so
  `set apply` rewrites their pins and `set check` reads them.
- The routing table sends „flood quantiles from annual maxima” to
  Statystyk's `statystyk series frequency`, not to Hydrolog's
  `hydrolog stats flood-frequency`, an alias that Hydrolog 0.15.0 removes
  (`AGENTS.md` regenerated).
- Hydraulik's registry entry follows ADR-0019 Erratum 1: a SFINCS image
  built from GPL sources is permitted at the first rented computation, with
  corresponding GPL sources offered when an image is given to others. Current
  execution still uses the source-built executable; downloaded ready-made
  binaries and images remain excluded.

## [0.10.0] - 2026-12-14

### Added

- Release set `v0.10.0` (`release-sets/v0.10.0/`, REL-6.6, HUB-7.2), the
  round of standard 1.10: candidate-25, verified by the workflow
  `verify-candidate` (run 49306529934; its result and the Windows failures in
  the set's README), with the members of `v0.9.0` at the same annotated
  release tags, Kartograf `v0.12.0`, Obserwator `v3.10.0`, Hydrolog
  `v0.14.2`, Hydrograf `v0.8.4` (an app on its own lock, not installed by the
  set), Archiwista `v0.8.0`, Statystyk `v0.2.1`, Meteorolog `v0.1.1` and
  Szkarpawa `v0.4.0`. No member moves; the members' changes of 1.10 are
  documentation on their `develop`. The lock is v0.9.0's (`uv lock` without
  upgrades, 143 packages). As before, the set is installed as an
  environment, not with `uv tool install` (a deviation from HUB-7.1, HUB-7.2
  and REL-6.1).
- Standard 1.10 is published: it reaches `main` with this release, and the
  merge commit is tagged `std-1.10` (HUB-6.1); its changes (ECO-115, ECO-116)
  are listed in `standards/README.md`. The kit stays 1.5.0.
- ECO-115 and DOC-1.8, decided on 2026-12-13: README is the short page the
  projects took that day, its links absolute on `main`, and each
  repository's `docs/` is an Obsidian vault whose documents link each other
  with relative Markdown links, never wikilinks, with `.obsidian/` in
  `.gitignore`.

### Changed

- The working documents (progress note, plans, specs, research, reports,
  runbooks, history notes) are kept outside the repository and the
  documentation is neutral (Nogat ECO-116, DOC-1.9): the progress note and
  the plans leave git, and the documentation, the CHANGELOG and the release
  sets' READMEs no longer link them, quote people or name private
  infrastructure.
- The registry follows the members' releases (HUB-2.3): the edges of
  Hydrolog to Szkarpawa, Statystyk and Meteorolog, of Statystyk, Meteorolog
  and Oceanolog to Szkarpawa and Statystyk, of Hydraulik to Oceanolog and of
  Obserwator to Archiwista's raw root are `active`; the provides of
  Obserwator `v3.6.0` (`/ogcapi/`, `series hec`), Hydraulik `v0.1.0`
  (`hydraulik-boundary/1`, D-Flow FM) and the computation tools' `0.1.0` say
  since which version; the notes give Obserwator `v3.10.0`'s scheduled
  downloads, Archiwista `v0.8.0`'s schedule and default store and Hydrograf
  `v0.8.4`'s project store without `root`; routes for `hydraulik boundary
  build` and `archiwista schedule list`. `docs/ECOSYSTEM_MAP.md` and
  `AGENTS.md` regenerated.
- `standard` no longer looks for a list of the projects in `README.md`,
  which names none since its rewrite; the generated `AGENTS.md` lists them
  from the registry.
- DOC-2.1 describes the short README: the title line, `## What it is` in
  2–4 sentences, `## Installation`, `## First use`, `## More` and the line
  of licence and author, the current state only, within 80 lines (DOC-1.7,
  DOC-2.2); its `## What it is` is the longest rung of the description
  ladder (DOC-2.3). What the long sections held moves to USAGE, now a
  required file (DOC-1.1, DOC-9.4); DEV-12.9, DEV-13.5, DEV-15.9,
  DEV-15.11, DEV-15.13, DEV-18.3 to DEV-18.5 and AGI-5.1 name USAGE, and
  REL-4.2's comment follows the last line. DOC-1.4 has README link the
  repository's files as `https://github.com/Daldek/<Project>/blob/main/<path>`.
- `AGENTS.md` links an app's USAGE instead of its README (HUB-4.3, ECO-052
  amended); regenerated with `docs/ECOSYSTEM_MAP.md`.
- `standard` checks the absolute links to Nogat's own files on GitHub as it
  checks relative links (HUB-4.7).
- `README.md` links Nogat's files by their address on `main` (DOC-1.4), and
  `standard` reports a relative link in it or one to another branch
  (HUB-4.7); `CLAUDE.md` drops its deviation from DOC-2.1 and DOC-1.4.
- Standard 1.10; the version lines of `standards/`, `ecosystem.yaml` and
  `error_registry.json` agree (HUB-6.1).

## [0.9.0] - 2026-12-13

### Added

- Release set `v0.9.0` (`release-sets/v0.9.0/`, REL-6.6, HUB-7.2), the round
  of standard 1.9, its merges into `main` and its annotated tags of
  2026-12-13: candidate-24, verified by the workflow `verify-candidate` (run
  49056540145; its result and the Windows failures in the set's README),
  with every member at its annotated release tag, Kartograf `v0.12.0`,
  Obserwator `v3.10.0`, Hydrolog `v0.14.2`, Hydrograf `v0.8.4` (an app on
  its own lock, not installed by the set) and Archiwista `v0.8.0`, and the
  projects Hydrolog pins, Statystyk `v0.2.1`, Meteorolog `v0.1.1` and
  Szkarpawa `v0.4.0`, installed as members are (REL-6.4, ECO-106).
  Obserwator 3.10.0 runs every scheduled download as one `store sync` call
  (ECO-113), Archiwista 0.8.0 starts them from its schedule and takes its
  default store and project directory from `nogat.toml`, writing a
  project's store without `root` (ECO-114), and Hydrograf 0.8.4
  reads such a project as its host's store. Archiwista and Hydrograf
  pinned Obserwator's commit `efda7db` while its release was pending
  (REL-5.3); their releases pin its tag `v3.10.0`. Hydrolog `v0.14.2` still
  pins Obserwator `v3.9.8`, whose range `obserwator>=3.1.0,<4` admits the
  3.10.0 the set installs. The lock keeps candidate-24's third-party
  versions (`uv lock` without upgrades). The release is a minor (HUB-7.4):
  Archiwista's minor moved since `v0.8.0`. As before, the set is installed
  as an environment, `uv sync --locked --no-dev --python 3.12` in
  `release-sets/v0.9.0/`, not with `uv tool install` (a deviation from
  HUB-7.1, HUB-7.2 and REL-6.1).
- Standard 1.9 is published: it reaches `main` with this release, and the
  merge commit is tagged `std-1.9` (HUB-6.1); its changes (ECO-113 and
  ECO-114) are listed in `standards/README.md`. No kit file changed: the
  GUI kit stays 1.5.0.
- DEV-18.7 and ECO-114, one place for the data and one file for its paths,
  decided on 2026-12-12 for a simple, transparent layout with one central
  location for every data set: a deployment keeps every store, project and
  backup under `[nogat]
  data_dir`, a store built from others (Obserwator's data root) on its
  building host with one copy there; a host's `nogat.toml` is the only
  place that names a data directory, the storage is mounted at the same
  path on every host, and `nogat doctor` reports a directory set in a
  service's unit and a store outside `data_dir`, and notes a store on a
  share where SQLite cannot write (from Linux, an SMB mount without POSIX
  extensions); a tool installed alone needs no file.
- `uv run scripts/doctor.py [--json]`, the part of `nogat doctor` that
  DEV-18.7 part 4 asks for (`nogat doctor` once the package exists): one
  table of the host's `data_dir`, `cache_dir`,
  `state_dir` and each store of DEV-18.2 with its path and source (`env`,
  `file`, `default`, or the tool's own `config show --json`), the
  directories systemd's service units set (user and system, `systemctl
  show -p Environment -p EnvironmentFiles`, the files read), and the
  deviations: a `<TOOL>_…_ROOT` or `…_DIR` variable in a unit, a store
  outside `data_dir` (Obserwator's data root excepted), and as a note a
  store on a `cifs` or `smb3` mount without the option `posix`. `--json`
  is `nogat-result/1` around `nogat-doctor/1`. It writes nothing, and never
  opens an environment file of credentials (under `nogat/secrets`, or
  `*.key`, `*.token`), which it lists by path.
- ECO-113, Archiwista's host is the only writer of the raw roots, decided
  on 2026-12-12: Kartograf's store and Obserwator's raw root are written
  only by Archiwista's `download` jobs on the host of the data, every
  scheduled provider download from a schedule in Archiwista's `config.toml`
  that its GUI shows and edits, each one call of the producer's command
  checked against its `commands schema`; Obserwator and Hydrolog build on
  the computing host and push the data root's one copy to
  `<data_dir>/obserwator`. The captures of current data stay in the
  computing host's spool until a decision on them.

### Changed

- DEV-18.2 names every store's directory under `data_dir` in a table
  (`kartograf`, `obserwator-raw`, `obserwator`, `projects`, `koga`,
  `models`, `backup/<tool>`, `<tool>` for any other), and DEV-19.2 and
  AGI-3.4 take a store's default root from it. DEV-20.8 keeps a capture in
  the capturing host's spool where ECO-113 leaves it there; ECO-059 and
  ECO-084 are amended.
- The registry: Archiwista's raw root is written only by its download jobs,
  by hand or from its schedule, and the data root's copy under
  `<data_dir>/obserwator` is its `obserwator_data`; Archiwista's edges to
  Kartograf and Obserwator carry `kartograf-commands/1` and
  `obserwator-commands/1`, against which a schedule entry is checked, and
  their notes, as Obserwator's reading of the raw root, say who writes
  what. `docs/ECOSYSTEM_MAP.md` regenerated.
- Standard 1.9; the version lines of `standards/`,
  `ecosystem.yaml` and `error_registry.json` agree (HUB-6.1).

## [0.8.0] - 2026-12-12

### Added

- Release set `v0.8.0` (`release-sets/v0.8.0/`, REL-6.6, HUB-7.2), the round
  of standard 1.8, started on 2026-12-11 with the patches after
  candidate-21 and candidate-22 the same day: candidate-23,
  verified by the workflow `verify-candidate` (run 48862989013; its result in
  the set's README), with every member at its annotated release tag,
  Kartograf `v0.12.0`, Obserwator `v3.9.8`, Hydrolog `v0.14.2`, Hydrograf
  `v0.8.3` (an app on its own lock, not installed by the set) and Archiwista
  `v0.7.3`, and the projects Hydrolog pins, Statystyk `v0.2.1`, Meteorolog
  `v0.1.1` and Szkarpawa `v0.4.0`, installed as members are (REL-6.4,
  ECO-106). candidate-21 (the members at their tags of the morning) failed
  its run 48759448156 in Obserwator (a fixture under pytest 9.2), Hydrolog
  (two scaling properties at subnormal areas) and Kartograf (a macOS race of
  a parallel download), and the members pinned each other at older tags; the
  patches Kartograf `0.12.0`, Obserwator `3.9.7`, Hydrolog `0.14.1`,
  Archiwista `0.7.2` and Hydrograf `0.8.2` fixed both. candidate-22 failed
  its run 48816477089 on macOS in Obserwator's browser test of „Morskie”,
  which read the map's source before the map had set it (a race of the
  test); Obserwator `3.9.8` waits for the source, and the pin-only patches
  Hydrolog `0.14.2`, Archiwista `0.7.3` and Hydrograf `0.8.3` follow it. The
  lock keeps `v0.7.1`'s third-party versions (`uv lock` without upgrades) and
  adds `cftime`, `hecdss` and `netcdf4` (Obserwator's extras `hec` and
  `cmems`) and the three projects, 143 packages. The release is a minor
  (HUB-7.4): its members' minors moved since `v0.7.1`. As before, the set is
  installed as an environment, `uv sync --locked --no-dev --python 3.12` in
  `release-sets/v0.8.0/`, not with `uv tool install` (a deviation from
  HUB-7.1, HUB-7.2 and REL-6.1).
- Standard 1.8 is published: it reaches `main` with this release, and the
  merge commit is tagged `std-1.8` (HUB-6.1); its changes (ECO-103 to
  ECO-112) are listed in `standards/README.md`. The GUI kit 1.5.0 is
  released with it.
- Koga, a model of a sea on Hydraulik's engines, the Baltic first, decided
  on 2026-12-10 in fifteen decisions, the fifteenth dropping the
  drainage-basin outline; its steps are N, K1, O1 to O5, X, H0, F0, P1, F2,
  F3 and H1, producers first. Koga is in
  `ecosystem.yaml` as a `research` tool with no interfaces yet (ECO-110,
  ECO-003 amended); DEV §1, README.md, standards/README.md (1.8) and the CI
  template's audit list (`standards/ci/ci.yml`, its README) name Koga.
  `design/marks/koga.svg` (a Hanseatic cog with its square sail) and
  `--tool-koga` (`#a82455` light, `#f0799a` dark) are in `design/`. Step N
  (ECO-111, ECO-110 amended): Hydraulik holds the engines (SFINCS, SWMM,
  D-Flow FM next, XBeach later), never bundled, installed or pulled, and
  provides the planned `hydraulik-python-api`, `hydraulik-boundary/1`
  (boundaries by role in NetCDF CF: time series, profiles, Q(h), harmonic
  level) and, later, `hydraulik-waves/1`, with a planned edge to Oceanolog;
  Koga provides the planned `koga-meta/1` instead of `koga-boundary/1`,
  depends on Hydraulik, Szkarpawa, Obserwator and Kartograf (all planned)
  and takes the new sources `c3s` (ERA5, CERRA, GTSM-ERA5), `cmems-models`
  (Copernicus Marine's Baltic models) and `ehype` (SMHI's E-HYPE, only its
  two CC BY 4.0 records on Zenodo, never HypeWeb's CC BY-SA 4.0, decided
  on 2026-12-10); `emodnet` is Kartograf's, ahead of its
  step K1. DEV §20 gains OM, CS, CD, EH and EP at the orders 21 to 24, their
  texts decided on 2026-12-11, EH citing each E-HYPE record
  under CC BY 4.0, one per record, with DEV-20.15 and DEV-20.16 (no
  share-alike), and DEV-20.5, DEV-20.7 and DEV-20.14 amended (ECO-112,
  ECO-104 amended); `AGENTS.md` and the map are regenerated.
- GUI kit 1.5.0, the map's controls (ECO-103, DEV-15.19), decided on
  2026-12-05: `maplibreBasemapControl(switcher, options)` in
  `nogat-basemaps.js` and
  `.css`, a MapLibre GL JS control in the map's top-right corner, a 36 px
  button „Podkład mapy” with the layers icon whose title names the base map
  shown and whose modal dialog beside it holds `<nogat-basemaps>` unchanged
  (Esc, a click outside and a choice close it and return the focus to the
  button, the arrows only move, a sheet from the bottom up to 860 px, no
  button without an entry; `BASEMAP_TEXTS.control` and `close`); and the new
  `nogat-map-legend.js` and `.css`, the element `<nogat-map-legend>`: one card
  bottom-left, 196 px wide or 280 px for a part with `data-wide`, the heading
  „Legenda” folding it (`aria-expanded`), the fold kept under the GUI's
  `storage-key`, folded at the start up to 860 px, scrolling inside, the GUI's
  parts as `<section data-part data-label>` with the kit's rows
  (`.nogat-legend-row`, `.nogat-legend-swatch` fill, line or point,
  `.nogat-legend-ramp`, `.nogat-legend-note`), and `maplibreLegendControl` for
  the bottom-left corner. `nogat-kit.json` carries `1.5.0` and the hashes;
  `tests/browser/test_map_controls.py` runs both on MapLibre 6.14.0 under CSP
  `'self'` at 1440 and 390 px in both themes. `design/README.md` documents the
  map's corners and both elements, the specimen shows them on a drawn map
  with a legend shaped like Obserwator's, and Nogat's mockup of Hydrograf
  takes the control and one legend, its base maps leaving the layers panel.
- DEV-15.19 and ECO-103: a GUI with a map keeps its controls in the map's
  corners, one legend bottom-left in `<nogat-map-legend>`, zoom and the base
  map's credit bottom-right, the base-map switcher top-right in the dialog of
  the kit's control, never in the legend or a layers panel. Standard 1.8;
  the version lines of `standards/`, `ecosystem.yaml` and
  `error_registry.json` agree (HUB-6.1).
- DEV-20.14 and ECO-104, Copernicus Marine Service's in situ observations of
  the Baltic Sea (`INSITU_BAL_PHYBGCWAV_DISCRETE_MYNRT_013_032`) as a
  source, decided on 2026-12-06: DEV §20 gains the line CM „Generated using
  E.U. Copernicus Marine Service Information;
  https://doi.org/10.48670/moi-00032”, the credit of the licence's 2.4(a),
  at order 9 (G, SG and Z at 10 to 12), with no processed text, no short
  form and no terms line; a GUI's strip shows it in full, declared in
  `screen-lines` (DEV-20.5), and a deployment serving the data keeps the
  records of use of the licence's 2.6, its sync's version records and a
  count per dataset and UTC day of the series, files and analyses served,
  without any address. DEV-20.7 says why CMEMS takes no terms line, and
  ECO-060, ECO-064 and ECO-065 are amended. The regulamin's template and
  the operator's draft gain the block `cmems` after `pig` (CM, the duty of
  2.6 in the licence's words, the licence's link), `nogat-terms.html`
  regenerated and `nogat-kit.json` with the new hashes, within kit `1.5.0`,
  and the regulamin becomes 1.2 for it, since 1.1 is released (REL-1.4);
  `scripts/terms.py` knows the block and the contract tests read CM in it.
  The registry gains the data source `cmems` and `cmems` in Obserwator's
  sources; the map is regenerated.
- ECO-105 to ECO-108, the computation tools, decided on 2026-12-06:
  Statystyk, Meteorolog and Oceanolog beside Hydrolog, the name Hydrogeolog
  reserved without a registry row (ECO-105); Szkarpawa (`szkarpawa`), the
  framework of the computation tools, a run-time dependency pinned by tag in
  its own repository, its copies of the schemas, the error registry and the
  reference modules standing for the tools on it (ECO-106, DEV-15.6 amended
  and ERR-3, AGI-4.1, CMP-8.1 and DEV-12.9 with it); a computation version
  per command guarded by a reference corpus, by which consumers carry
  stored results (ECO-107, CMP-2.9); Hydrolog's moved commands as deprecated
  aliases through `0.14.x`, a bounded exception to principle 12 (ECO-108).
  ECO-003, ECO-050, ECO-052, ECO-066 and ECO-078 are amended.
- `computation_version` in the agent schemas, additive within `/1`
  (AGI-4.1, ECO-085): `commands-1` defines it, an optional integer from 1,
  a command's field, which `command-list-1`'s entry and `result-1` refer to;
  AGI-2.2, AGI-2.4 and AGI-4.2 name it, and contract tests take 1 and 7 and
  refuse 0, a negative, a fraction, a text, a boolean and null in all three.
- The registry gains Statystyk, Meteorolog and Oceanolog (`status: research`,
  `computes: true`, each routed to its `commands list`) and Szkarpawa
  (`status: research`, `https://github.com/Daldek/Szkarpawa`, the
  repository not created yet), with their planned edges: each tool to
  Szkarpawa, Meteorolog and Oceanolog to Statystyk, Hydrolog to Szkarpawa
  (`0.13.0`), Statystyk and Meteorolog (`0.14.x`), Obserwator to the three
  tools; the map and `AGENTS.md` are regenerated. `design/` gives the four a
  mark (histogram, cloud with rain, buoy, braces) and a `--tool-<name>` pair
  in both themes, in `tokens.css`, the specimen and `design/README.md`.
- DEV §1 lists the new projects and says that a library, a tool with no
  CLI, MCP or REST interface of its own, has no command catalog or routes;
  HUB-2.9 exempts it from routes, as `validate` does (`scripts/guide.py`,
  with a unit test). The lists of projects in `README.md`,
  `standards/README.md`, `standards/ci/ci.yml` and `standards/ci/README.md`
  name the new projects, the CI audit leaving out `szkarpawa`.

### Changed

- The registry's `branch` of Hydraulik is `develop`: `feature/sfincs-swmm`
  is merged into it, so `deps`, `drift` and `set check` read
  Hydraulik's `develop`. `AGENTS.md` and the map are regenerated
  (unchanged).

## [0.7.1] - 2026-12-03

### Added

- Release set `v0.7.1` (`release-sets/v0.7.1/`, REL-6.6, HUB-7.2), the
  patches of the English identifiers round (ECO-101; the merges, tags and
  deployments of 2026-12-03):
  candidate-20, verified by the workflow `verify-candidate` (run
  47047224108, Linux green on Python 3.12 and 3.15 and macOS 3.15, its
  macOS 3.12 job on a second attempt after a Hydrolog browser-test race;
  Windows reported and not blocking, ECO-097; each failure in the set's
  README), with each member's commit moved by `set bump --rev` to its
  annotated release tag, Kartograf `v0.10.1`, Obserwator `v3.5.1`, Hydrolog
  `v0.11.1`, Hydrograf `v0.8.1` (an app on its own lock, not installed by
  the set) and Archiwista `v0.5.1`. Each tag is the merge of its patch into
  the member's `main`, adding to the commit candidate-20 verified only the
  version, the CHANGELOG and docs, and the pins of the other members' new
  tags. The patches carry the English addresses and written names (DEV-2.6,
  ECO-101), `terms.html` (DEV-15.7), `guide/` (DEV-15.14) and kit 1.4.2,
  the Open Graph tags of standard 1.7 (DEV-15.18, ECO-102), Hydrolog's and
  Hydrograf's public names with their deprecated aliases (E17), Archiwista's
  English project folders with `layout` and `project-migrate` within
  `archiwista-project/1`, and Hydrolog's macOS test-race fixes. The lock
  keeps v0.7.0's 137 packages and third-party versions (`uv lock` without
  upgrades), so the release is a patch (HUB-7.4). As before, the set is
  installed as an environment, `uv sync --locked --no-dev --python 3.12` in
  `release-sets/v0.7.1/`, not with `uv tool install` (a deviation from
  HUB-7.1, HUB-7.2 and REL-6.1).
- Standard 1.7 is published: it reaches `main` with this release, and the
  merge commit is tagged `std-1.7` (HUB-6.1); its changes (ECO-101,
  ECO-102) are listed in `standards/README.md`. The GUI kit 1.4.2 is
  released with it.
- Social preview images of every project (ECO-102), decided on 2026-12-02:
  `uv run scripts/ecosystem.py social` renders `design/social/social-image.html`
  per project in Playwright's Chromium into `design/social/<project>/`:
  `og-image.png` (1200×630, a page's `og:image`) and
  `github-social-preview.png` (1280×640, a repository's social preview),
  each under 1 MB, from the dark tokens, the project's accent and mark,
  and Lato 2.015 vendored unmodified in `design/fonts/` with its OFL. It
  refuses a tagline over two lines and a file of 1 MB or more, and writes
  a contact sheet and mocks of LinkedIn's feed and small thumbnails into
  `design/social/review/` (not committed).
- DEV-15.18 and ECO-102, a public GUI's start page carries a
  `description`, the Open Graph tags and `twitter:card`
  `summary_large_image`, in English, the image's name and tagline: its
  image is the project's `og-image.png`, copied beside its marks, and the
  server fills `og:image` and `og:url` from the GUI's own address in
  `[nogat.gui]`, `og:url` with the request's path and query, leaving both
  out without it; `github-social-preview.png` stays in Nogat and is
  uploaded by hand. The tags' block is in `design/README.md` („Social
  preview”). Archiwista's favicon becomes its kit mark in `0.5.1`
  (DEV-15.3). Standard 1.7; no kit file changes, so the kit stays `1.4.2`.
- DEV-2.6 and ECO-101, English identifiers in addresses, written names and
  public names, decided on 2026-12-02 and released as patches: a
  GUI's address, its guide's anchors and the folders and files a tool
  writes or hands to a person are English, Polish proper names excepted;
  an address a release served stays valid, an old id as a permanent alias
  rewritten with `history.replaceState`, an old path by a `308`, and a
  folder renamed in a released layout is read under both names and moved
  only by a command that `--check` plans. ECO-101 records two bounded
  exceptions: Archiwista's project folders take English names within
  `archiwista-project/1` (to ECO-085, amended), and the public names this
  round renames keep their old names as deprecated aliases until each
  member's next minor (to principle 12). Standard 1.7; the
  version lines of `standards/`, `ecosystem.yaml` and
  `error_registry.json` read 1.7 (HUB-6.1).
- The registry's edge Hydrograf → Archiwista (`data`, `active`, `via:
  [file]`, `archiwista-project/1`): Hydrograf's bootstrap `--set` reads
  Archiwista's project file, which the registry did not show;
  `docs/ECOSYSTEM_MAP.md` regenerated.

### Changed

- A public GUI serves its terms at `terms.html`, its former path
  `regulamin.html` answering `308` to it (DEV-15.7, ECO-061 amended), and
  its guide at `guide/` (DEV-15.14). The examples of `nogat-server/1`
  name `/terms.html`, and `design/README.md` names `terms.html` throughout.
- The GUI kit becomes `1.4.2` (`1.4.1` is released with `v0.7.0`; REL-1.4,
  ECO-081): the class of the regulamin's line in the dialog and the welcome
  window is `nogat-sources-terms`, not `nogat-sources-regulamin`, and the
  comments of `nogat-sources.js` and `nogat-app-menu.js` name `terms.html`;
  nothing else changes. A GUI that styles the old class (Hydrograf's
  `frontend/css/app.css`) renames its selector when it copies the kit.
- `ecosystem.py drift` reports each member's copy of its own project's
  `og-image.png` from `design/social/` (DEV-15.18), and compares it with no
  other project's image.
- The registry and the hand-off's examples take the names the patches of
  the English identifiers round released (ECO-101): Hydrolog's
  route for agents is `hydrolog precip hyetograph`, its summaries name the
  four hyetographs and the `precip hyetograph` envelope, and Hydrograf's
  edge uses `BetaHyetograph`, `BlockHyetograph` and `EulerIIHyetograph`
  (Hydrolog `0.11.1`; the old names are deprecated aliases until `0.12.0`,
  which Hydraulik's edge notes). `archiwista-project/1`'s summary names
  Archiwista `0.5.1`'s folders `areas/`, `exports/` and `data/` with
  `.versions/` and `snapshot.json`, the member `layout` `"en"`, the old
  names it still reads and `archiwista project-migrate`; Hydrograf's edge
  to Archiwista reads the area under either name since `0.8.1`. The
  examples of `handoff-1.schema.json` write `hyetograph_type`.
  `docs/ECOSYSTEM_MAP.md` and `AGENTS.md` regenerated.

## [0.7.0] - 2026-12-02

### Added

- Release set `v0.7.0` (`release-sets/v0.7.0/`, REL-6.6, HUB-7.2), the
  release set of the round of 2026-12-01, the full set (decided on
  2026-11-30 and 2026-12-01): candidate-19, verified by the
  workflow `verify-candidate` (run 46766136632, Python 3.12 and 3.15 on Linux, its ubuntu 3.12 job on a second attempt after an Archiwista teardown flake; macOS failed only on Hydrolog's browser-test races fixed on its `develop` and Obserwator's known sources-strip flake, Windows reported and not blocking, ECO-097; each failure in the set's README), with each member's commit
  replaced by its annotated release tag, Kartograf `v0.10.0`, Obserwator
  `v3.5.0`, Hydrolog `v0.11.0`, Hydrograf `v0.8.0` (an app on its own lock,
  not installed by the set) and Archiwista `v0.5.0`. It carries every
  member's next minor: `kartograf server` and Kartograf's GUI, `hydrolog
  server` with jobs and Hydrolog's GUI as its client (ECO-093, ECO-095), the
  kit's chart module and shared base maps in the GUIs, Hydrograf's map on
  MapLibre GL JS, PIG-PIB's logger table in Obserwator, the GUI kit 1.4.1 and
  CAMELS-PL's full citation (ECO-100) in Kartograf and Obserwator; Hydrograf
  pins Kartograf, Obserwator and Hydrolog at their new tags, Archiwista
  Kartograf and Obserwator. The set installs Kartograf with its new extras
  `server` and `gui` beside `mcp`. Each tag is the commit candidate-19
  pinned. As before, the set is installed as an environment, `uv sync
  --locked --no-dev --python 3.12` in `release-sets/v0.7.0/`, not with `uv
  tool install` (a deviation from HUB-7.1, HUB-7.2 and REL-6.1).
- Standard 1.6 is published: it reaches `main` with this release, and the
  merge commit is tagged `std-1.6` (HUB-6.1); its change (ECO-100) is listed
  in `standards/README.md`. The GUI kit 1.4.1 is released with it.

### Changed

- CAMELS-PL's line L is the citation its authors ask for in the data
  description of each release („When using the data please cite”), its
  authors, year and title filled per release like its version and DOI,
  in full in files, `ATTRIBUTION.txt`, `attribution`, GeoPackage layer
  descriptions, the sources dialog and guides; only a GUI's strip shows it
  short, as the new short form LK „Źródło: CAMELS-PL `<version>`, CC BY
  4.0” with its DOI and licence linked, and the L of standards 1.2 to 1.5
  reads as L of its release (DEV §20, DEV-20.4, DEV-20.5, DEV-20.12,
  ECO-100, decided on 2026-11-29; standard 1.6). It
  changes no file of the GUI kit and keeps the regulamin 1.1; Kartograf
  0.10.0 and Obserwator 3.5.0 take the line.
- The registry records what the round of `v0.7.0` releases (the full set,
  decided on 2026-11-30): `hydrolog server` and `kartograf
  server` are Hydrolog's and Kartograf's REST interfaces at `/api/v1`, no
  longer `planned` (ECO-093, ECO-095), with the new service `hydrolog-server` (Hydrolog
  0.11.0: the catalog's routes, `nogat-server/1`, jobs, the key of its
  keyed commands, `precip pmaxtp` cached a day) and Kartograf's GUI
  (`kartograf gui serve`, the service `kartograf-gui`, and routes for
  planning a download on a map and for `script generate`; Kartograf
  0.10.0); their command lists carry each command's `rest`, Kartograf's
  plans their files' sources and addresses and its reports the lines G, SG
  and Z; Hydrolog's GUI is a client of its server. Obserwator 3.5.0's
  logger table of PIG-PIB: the capture
  `pl.pig.groundwater_logger` in `obserwator-store/1`, the hourly water
  temperature `pl.pig.groundwater_logger_subdaily` in `obserwator-data/1`,
  and the source `pig` names the loggers' temperature and pressures.
  CAMELS-PL in Obserwator is recorded as released in `v3.4.0`, and its
  edge to Kartograf's store is `active`. `docs/ECOSYSTEM_MAP.md` and
  `AGENTS.md` regenerated.

### Fixed

- The kit's base maps no longer give up an entry for its first tile that
  fails while its other tiles load (DEV-15.15, ECO-089). The watch of the
  first tiles behind `maplibreBasemap` and the vector layer of
  `leafletBasemap` read MapLibre's `isSourceLoaded`, which says a source is
  loaded from a tile's error until the map asks a new tile, its other tiles
  still loading (MapLibre GL JS 6.14.0 and 4.7.1); so when that error came
  first, `onFailure` ran and the base map came off with its tiles on their
  way. The watch now reads the tiles' own states (`areTilesLoaded`) at each
  failure and when the map is idle: an entry fails once every tile asked
  has answered and none loaded, as Obserwator's base map did since its
  3.3.0. Obserwator's e2e found it in its copy of kit `1.4.0`; a browser test
  holds the other tiles until the page has taken the first one's 503, with
  both adapters. The kit becomes `1.4.1`: `1.4.0` is released with
  `v0.6.0`, and a released number never names two sets of files (REL-1.4,
  ECO-081).

## [0.6.0] - 2026-11-29

### Added

- Release set `v0.6.0` (`release-sets/v0.6.0/`, REL-6.6, HUB-7.2), the
  release set of the round of 2026-11-29: candidate-18, verified by the
  workflow `verify-candidate` (run 46218271202, Python 3.12 on Linux and
  macOS, Windows reported and not blocking, ECO-097), with each member's
  commit replaced by its annotated release tag, Kartograf `v0.9.0`,
  Obserwator `v3.3.2`, Hydrolog `v0.10.2`, Hydrograf `v0.7.3` (an app on its
  own lock, not installed by the set) and Archiwista `v0.4.4`. It carries
  the members' patches of the round: the GUI kit 1.4.0 (ECO-099), the admin
  paths of every API version (ECO-098), the CI templates with `setup-uv`
  v10.4.0 and the copies of standard 1.4; Obserwator 3.3.2 also no longer
  aborts at exit after `series read` (Obserwator#3), and Hydrograf 0.7.3
  pins Obserwator `v3.3.2` and Hydrolog `v0.10.2`. Kartograf 0.9.0 is
  unchanged. Each tag is the commit candidate-18 pinned. As before, the set
  is installed as an environment, `uv sync --locked --no-dev --python 3.12`
  in `release-sets/v0.6.0/`, not with `uv tool install` (a deviation from
  HUB-7.1, HUB-7.2 and REL-6.1).
- Standard 1.5 is published: it reaches `main` with this release, and the
  merge commit is tagged `std-1.5` (HUB-6.1); its changes (ECO-098 and
  ECO-099, the kit `1.4.0`) are listed in `standards/README.md`.

### Changed

- A deployment protects `/admin`, `/admin/*` and `/api*/admin/*`, one
  pattern for the admin API of every version, instead of `/api/admin/*`,
  which missed Hydrograf's `/api/v1/admin/` (DEV-15.13, ECO-098; standard
  1.5).
- The readout of the kit's chart module steps over the x values of all the
  series it reads together, not of the first line alone (ECO-099; standard
  1.5): a series after another one, as Obserwator's live tail
  after its stored hours, is read by the pointer, the arrows, Home and End,
  and a zoom in stops at four x values of them all; at an x a series without
  a point there shows its value as drawn, and no row beyond its first and
  last point. A chart naming `readout.series` steps over that series alone,
  as before. `onReadout(index, x)` also gives x; its index, and that of
  `readout.show` and `readout.index()`, stays the point's in the data of
  `readout.series` or of the one series read, and over several series is
  that of x among their distinct x values. The kit becomes `1.4.0`, decided
  on 2026-11-29 (REL-1.4), carrying also the fix of the
  readout's box below and the fix of `nogat-command-form.js`.

### Fixed

- The readout's box of the kit's chart module takes its side of the cursor
  again by its texts' measured width, not only by their estimated one, so a
  box wider than its estimate no longer runs past the right edge of a narrow
  chart, as Obserwator found in its copy of the code: at 330 px a box of
  307 px stood at x = 50 and ended at 357 (ECO-099, kit `1.4.0`).
- The readout of the kit's chart module shows no row of a line, area or band
  between a point and a point without a value, as Hydrolog's own chart does;
  it read a value drawn toward zero there, as if across the gap (ECO-099,
  kit `1.4.0`).
- `set bump P` also moves the commit of each of P's `git+` entries in the
  candidate's `[tool.uv] override-dependencies`, extras kept; it moved only
  the `rev` of `[tool.uv.sources]`, and candidate-17's Obserwator override
  kept candidate-16's commit until fixed by hand (fffb4ee).

## [0.5.0] - 2026-11-28

### Added

- Release set `v0.5.0` (`release-sets/v0.5.0/`, REL-6.6, HUB-7.2), the
  release set of the round of 2026-11-28: candidate-17, verified by the
  workflow `verify-candidate` (run 46176893883, Python 3.12 on Linux, macOS
  and Windows; it passed on its second attempt of the ubuntu-latest 3.12
  job, the first failing one Obserwator test that aborted at exit after
  printing its output, Obserwator#3), with each member's commit replaced by
  its annotated release tag, Kartograf `v0.9.0`, Obserwator `v3.3.1`,
  Hydrolog `v0.10.1`, Hydrograf `v0.7.2` (an app on its own lock, not
  installed by the set) and Archiwista `v0.4.3`. It carries Obserwator 3.3.1
  with the source classes of state services and other sources (ECO-096) and
  the pin-only patches of its consumers, Hydrolog 0.10.1, Hydrograf 0.7.2
  and Archiwista 0.4.3. Kartograf 0.9.0 is unchanged. Each tag is the commit
  candidate-17 pinned. As before, the set is installed as an environment,
  `uv sync --locked --no-dev --python 3.12` in `release-sets/v0.5.0/`, not
  with `uv tool install` (a deviation from HUB-7.1, HUB-7.2 and REL-6.1).
- Standard 1.4 is published: it reaches `main` with this release, and the
  merge commit is tagged `std-1.4` (HUB-6.1); its changes (ECO-096 and
  ECO-097; the kit stays `1.3.0`) are listed in `standards/README.md`.

### Changed

- The source classes are state services and other sources (ECO-096,
  decided on 2026-11-27):
  `state` (IMGW-PIB, ČHMÚ, PIG-PIB) and `other` replace `nmhs` and `other`,
  PIG-PIB moving to „Służby państwowe” after a review of the released
  Obserwator `v3.3.0`; ECO-092 is amended.
- Windows is not blocking in any repository (ECO-097, decided on
  2026-11-28): the Windows jobs of `standards/ci/ci.yml` and of
  `verify-candidate` run and are reported, but a failure fails neither the
  workflow nor a merge, a release or a release set; the rulesets require the
  Linux and macOS `gate` jobs only (DEV-3.6). Linux is the priority platform,
  macOS stays blocking and Windows support is best effort (DEV-7.7, REL-6.5,
  REL-7.1); ECO-035 is amended. The members adopt it by copying
  `standards/ci/ci.yml` again.

### Fixed

- The kit's `<nogat-command-form>` keeps „Opcje dodatkowe” open and the
  focus in the field typed into when a keystroke draws the form again before
  the `toggle` event of the opening click: the element learnt the section's
  state from that event, a task later, so the form came back with the section
  closed and the focus on the page (a failure of the gate's full browser
  run). It reads the state when it draws.

## [0.4.0] - 2026-11-25

### Added

- Release set `v0.4.0` (`release-sets/v0.4.0/`, REL-6.6, HUB-7.2), the
  release set of the round of 2026-11-25: candidate-16, verified by the
  workflow `verify-candidate` (run 45652499176, Python 3.12 on Linux, macOS
  and Windows; the experimental Python 3.15 job on macOS failed one
  Obserwator e2e test, which is not blocking, REL-6.5), with each member's
  commit replaced by its annotated release tag, Kartograf `v0.9.0`,
  Obserwator `v3.3.0`, Hydrolog `v0.10.0`, Hydrograf `v0.7.0` (an app on its
  own lock, not installed by the set) and Archiwista `v0.4.2`. It carries
  Obserwator 3.3.0 with the providers fed by files, Gdańskie Wody and
  PIG-PIB's groundwater monitoring; Hydrolog 0.10.0 with the interval
  estimates and five hydrological signatures checked against CAMELS-PL;
  Hydrograf 0.7.0 with its API at `/api/v1` and the kit's base maps and
  charts; and Archiwista 0.4.2, which reads Obserwator 3.3.0. Kartograf
  0.9.0 is unchanged. The first run of candidate-16, 45626852114 at
  Obserwator `0f8fd31`, failed on Windows (no `tzdata` for PIG-PIB's
  `Europe/Warsaw` and three tests of paths and line endings) and on Linux
  (a race of the welcome window), each fixed in Obserwator's release
  branch. As before, the set is installed as an environment, `uv sync
  --locked --no-dev --python 3.12` in `release-sets/v0.4.0/`, not with `uv
  tool install` (a deviation from HUB-7.1, HUB-7.2 and REL-6.1).
- Standard 1.3 is published: it reaches `main` with this release, and the
  merge commit is tagged `std-1.3` (HUB-6.1); its changes (ECO-089 to
  ECO-095, kit `1.3.0`) are listed in `standards/README.md`.
- The kit's base maps (ECO-089): the catalogue
  `design/kit/nogat-basemaps.json` with Hydrograf's three base maps
  (`openfreemap` in the kit's grey style, the default; `gugik-osm` and
  `gugik-ortho`, bounded by Poland's box and never the default);
  `nogat-basemaps.js` with the switcher `<nogat-basemaps>`, the choice kept
  in the browser as `nogat-basemap`, and the adapters `maplibreBasemap`,
  `removeMaplibreBasemap`, `repaintMaplibreBasemap` for MapLibre GL JS and
  `leafletBasemap` for Leaflet, which check that a TileJSON's tiles stay on
  the entry's origin, draw a deployment's own base maps handed in the
  catalogue's shape and report a failing provider; `nogat-basemaps.css`
  with the credit in the map's attribution at 12 px, folded behind „i” at
  the first drag on a phone, and the grey style's colours in both themes.
  The rule DEV-15.15, the switcher in the specimen and `design/README.md`'s
  „Basemaps”; browser tests on MapLibre 6.14.0 and on Leaflet 1.9.4 with
  maplibre-gl-leaflet 0.0.22 over MapLibre 4.7.1, vendored as fixtures with
  their licences, every provider answered from tiles recorded by
  `tests/browser/basemaps/record.py`.
- The kit's charts (ECO-090): `design/kit/nogat-chart.js`,
  Obserwator's SVG engine with Hydrolog's short time axis in minutes and its
  PNG footer as one plain ES module, and `nogat-chart.css`, scoped by
  `.nogat-chart` with the tokens' light fallbacks. `drawChart` zooms a
  chart of a time or a value alike in every GUI: a drag selects the range
  (a rectangle of x and y with `zoom: "xy"`), Ctrl with the wheel or a
  trackpad's pinch zooms around the cursor while the wheel alone scrolls the
  page, Shift or the middle button pans, a double click, `0` and „Cały
  zakres” show the whole, two fingers pinch and pan on a phone, where a
  zoomable chart is drawn at the page's width; a lone „+” before a zoom,
  then the bar „−”, „+”, „Cały zakres” and the range shown, the y axis
  fitted to it; every zoom in stops at four points of the readout's series.
  For Archiwista and Hydrograf a second unit on a right-hand axis, gap
  spans, hollow and diamond points, an x axis without labels, `onReadout`,
  `onRange` with `plotWidth()` and `zoom.set`; for every GUI `CHART_TEXTS`
  and `spec.texts`, `spec.locale` and `spec.dateFormat`, and `toPng` with
  the providers' lines. The rule DEV-15.16, two charts in the specimen and
  `design/README.md`'s „Chart” and „Charts”; browser tests in Chromium under
  the GUIs' CSP at 1440 and 390 px in both themes, fingers by DevTools'
  touch events.
- The coverage of interval estimators (CMP-6.11, ECO-091): the reference module's
  `assert_coverage` simulates an interval, seeded, at one setting with at
  least 1,000 samples and asserts its coverage per level and element within
  three Monte Carlo standard errors of the level, of a known or reported
  coverage (`expected`) or above a bound (`at_least`), a bound not computed
  holding nothing; `assert_interval_properties` asserts lower ≤ upper and the
  intervals of the levels nested on one sample; the record `Coverage`, which
  round-trips through JSON, and `formulas_markdown(coverage=…)`, which lists
  it under its formula in `docs/FORMULAS.md`. Tested against the toy
  `toy_mean_interval` and three wrong copies of it (CMP-8.2). The copies of
  `nogat_formulas.py` in Kartograf, Obserwator, Hydrolog, Hydrograf and
  Hydraulik are behind until their next releases (CMP-8.1).
- PIG-PIB's groundwater monitoring as a data source (ECO-092): DEV §20 rows W and WP at
  order 8 (PIG-PIB, its Monitoring Wód Podziemnych, the times of creation
  and acquisition, CC BY 4.0; G, SG and Z become 9 to 11), the short form
  WK and the terms line RW (PIG-PIB's terms of reuse); DEV-20.13 says what
  carries them, DEV-20.7 links RW and DEV-20.8 names `mwp_auto` among the
  operational data. The kit's `<nogat-sources>` knows W, WP and WK and
  shows WK between CK and GK, „PIG-PIB” and „CC BY 4.0” linked; the
  regulamin's template and the operator's draft gain the block `pig` in
  place, `nogat-terms.html` regenerated, within kit `1.3.0` and regulamin
  1.1. `ecosystem.yaml`: the data source `pig`, `pig` in Obserwator's
  sources, its planned `pig-json/1` and PIG-PIB in the summaries of
  `obserwator-store/1`, `obserwator-archives`, `obserwator-data/1` and
  `archiwista-raw-root`; `docs/ECOSYSTEM_MAP.md` regenerated.
- Goniec, a QGIS plugin over the tools' servers (ECO-094): the profile `plugin` in DEV §1,
  its code in `<folder>/` at the root (DEV-5.1) and no routes (HUB-2.9);
  `schemas/ecosystem.schema.json` takes the profile and `distribution.qgis`,
  `validate` refuses that folder outside a plugin and takes a plugin
  without routes, AGENTS.md lists it as „QGIS plugin `<folder>`”, and the
  lists of Python distributions in `standards/ci/` leave it out.
  `schemas/exchange/server-1.schema.json`, `nogat-server/1`, what a server
  serves at `GET /api/v1/server` (services with their tool, version, API
  majors, capabilities, OGC API, GUI, instance, regulamin and lines;
  Latarnik's `state`, `release_set` and `flows`), with contract tests.
  DEV-20.5 rows for a clipboard copy and a desktop GIS layer. Regulamin 1.1
  and the operator's draft name a service's API and the programs using it,
  Goniec among them (§ 4 ust. 2), and the API within the limit of requests
  as the way for programs (§ 6 ust. 2), `nogat-terms.html` regenerated,
  within kit `1.3.0`. `ecosystem.yaml`: Goniec (`research`) with its
  planned runtime dependency on Obserwator over REST, and Obserwator's
  planned `obserwator-ogcapi` and `obserwator-hec`; `docs/ECOSYSTEM_MAP.md`
  and `AGENTS.md` regenerated. Goniec's mark `design/marks/goniec.svg` and
  its accent `--tool-goniec`.
- The kit's command builder (ECO-093): `design/kit/nogat-command-form.js`,
  `<nogat-command-form>` built from Hydrolog's catalog form as a plain
  custom element, and `nogat-command-form.css`. Generated from a command's
  commands-1 entry: a field per option by its type, section and Polish
  text, a choice per `one_of` (exactly one alternative of the command's,
  at most one option of a group), the fields `applies_to` shows, `excludes`
  disables and `requires` and `required_when` mark required, the path
  options left out with `paths="hidden"`, the line of the GUI's binding of
  the tool's `format_command` with „Kopiuj”, „Wklej polecenie” read by its
  `parse_command`, the tool's messages under the field `details.option`
  names; `options`, `setOption`, `check()`, `showError()` and the event
  `change`. The rule DEV-15.17, the builder in the specimen and
  `design/README.md`'s „Command builder”; browser tests in Chromium under
  CSP `'self'` on the catalog entries of Kartograf, Hydrolog and
  Obserwator (`tests/browser/command_form/catalogs.json`) at 1440 and
  390 px in both themes, and contract tests of its words and fixtures.
  commands-1 and AGI-2.3 gain the optional fields the form reads (an
  option's `items`, `exclusive_minimum`, `exclusive_maximum`, `format`,
  `section`, `requires`, `excludes`, `applies_to`, `required_when`,
  `i18n.pl`; a command's `one_of`), with which the catalogs of Kartograf,
  Hydrolog, Obserwator, Hydraulik and Retman validate unchanged.
  `nogat-server/1` names Kartograf's capabilities `catalog`, `plan` and
  `script`. `ecosystem.yaml`: Kartograf's `interfaces.rest`, planned, and
  its planned service `kartograf-server`; map and `AGENTS.md` regenerated.
- Latarnik, the access point of a deployment and its GUI hub, and every
  tool's server by one set of rules (ECO-095). AGI-6.7 to AGI-6.10:
  `nogat-server/1` at `GET /api/v1/server` and the command list at
  `/api/v1/commands/list` on every server, access and caching by the
  catalog (the tool's key `X-API-Key` on a run whose `rest.key` is true),
  the client's address only from a trusted proxy's `X-Forwarded-For` with
  relative links but OGC API's, and a long run as a job,
  `schemas/exchange/job-1.schema.json`, `nogat-job/1` (its seven states,
  the times each implies, the body of `POST /api/v1/jobs`), with contract
  tests. commands-1 takes the optional `rest` (`{method, path, key}`, the
  key following `effects.read_only` where absent, so Obserwator's present
  `rest` validates) and `long`, and refuses the groups `server` and `jobs`;
  command-list-1 takes `effects`, `check` and `rest`. The registry's
  `conflict` names the reasons `job_running`, `run_as_job` and
  `other_version`, `not_found` the reason `job_expired`
  (`standards/ERROR_REGISTRY.md` regenerated). `nogat-server/1`'s Latarnik
  example names the flow `point-design-hydrograph`, a service of another
  version and the GUIs on their own hosts. `ecosystem.yaml`: Latarnik
  (`research`, profile `app`, `interfaces.rest` `/api/v1`, the route `GET
  /api/v1/server`) with planned runtime dependencies over REST on
  Obserwator, Hydrolog, Hydrograf, Kartograf and Archiwista; map and
  `AGENTS.md` regenerated. Latarnik's mark `design/marks/latarnik.svg`, a
  lighthouse, and its accent `--tool-latarnik`.

### Changed

- Standard 1.3 opens on `develop` (HUB-6.1) with the kit's base maps and
  charts (DEV-15.15, DEV-15.16, ECO-089, ECO-090) and interval estimators
  (CMP-2.3, CMP-6.11, ECO-091).
- CMP-2.3: a spec lists the side and confidence level of an interval and its
  method among its conventions (ECO-091). An exact coverage is asserted
  within three Monte Carlo standard errors, not two, with the seed fixed
  once (amended 2026-11-25).
- The GUI kit is `1.3.0` (its base maps and its charts; REL-1.4, since the
  members of Nogat `v0.3.0`'s round carry `1.2.0`),
  with regulamin 1.1: § 8 ust. 7 of the template and of the operator's
  draft names the base map among the settings the browser keeps, and `nogat-terms.html` is regenerated. DEV-15.13 lets an
  admin page's map add its one base map's origin to the admin CSP, DEV-18.1
  lists the shared keys `basemaps`, `basemap_mirrors` and `basemap_extra`,
  and DEV-20.9 credits a GUGiK base map with its catalogue entry's credit
  (ECO-089).
- AGI-6.1: `POST` also for a read-only command whose inputs a URL cannot
  carry, each route the catalog's `rest`, a path option refused by a
  server; AGI-6.2: OpenAPI at `/api/v1/openapi.json` with a relative
  `servers` URL; AGI-6.5: authentication for a run that changes something
  on the server; AGI-2.2 and AGI-2.4 name the new optional fields; ERR-1
  points to the reasons in the registry's meanings; HUB-1.1 names
  `nogat-job/1` and Latarnik; DEV §1 lists Latarnik under `app`; the lists
  of the ecosystem's distributions in `standards/ci/` name `latarnik`.
  ECO-003, ECO-058 (stage 2 is Latarnik, `nogat.gui` retires) and ECO-059
  (Obserwator calls Hydrolog's program or server) are amended (ECO-095).
- `ecosystem.yaml` with Hydrograf's `/api/v1` (ECO-095; Hydrograf's ADR-091
  on its `develop` `cd9288a`, released in Hydrograf v0.7.0): its
  `interfaces.rest` `/api/v1`; its routes `GET
  /api/v1/watershed/delineate`, the hydrograph and the network as `POST
  /api/v1/jobs` with the commands `hydrograph generate` and `network
  delineate`, `POST /api/v1/network/preview`, `POST
  /api/v1/terrain/profile` and the new `POST /api/v1/precipitation/depth`
  (a catchment's PMAXTP design depth); its new provides
  `hydrograf-command-list/1`, `hydrograf-commands/1` and
  `hydrograf-result/1`, which replace `hydrograf-rest` on Latarnik's edge;
  `hydrograf-rest`, Retman's planned use and the note of its edge to
  Hydrolog on `/api/v1`. Hydrolog's `interfaces.rest` is `hydrolog server
  (/api/v1), planned` (H1), and the GUI services of Hydrolog and Obserwator
  no longer name the entry point group `nogat.gui` (G8, ECO-095). Map and
  `AGENTS.md` regenerated.
- README installs the set `v0.4.0` and names standard 1.3.

### Fixed

- The kit's `maplibreBasemap` and `removeMaplibreBasemap` empty the words of
  MapLibre's attribution control once no source is credited (after a failed
  base map or „bez podkładu”): MapLibre 6.14.0 only hides the empty control
  and kept the last base map's credit in it. Within kit `1.3.0`, before its
  release.

## [0.3.0] - 2026-11-25

### Added

- Release set `v0.3.0` (`release-sets/v0.3.0/`, REL-6.6, HUB-7.2), the
  release set of the round of 2026-11-24: candidate-15, verified by the
  workflow `verify-candidate` (run 45515449114, Python 3.12 on Linux, macOS
  and Windows), with each member's commit replaced by its annotated release
  tag, Kartograf `v0.9.0`, Obserwator `v3.2.1`, Hydrolog `v0.9.1`,
  Hydrograf `v0.6.1` (an app on its own lock, not installed by the set) and
  Archiwista `v0.4.1`. It carries Kartograf 0.9.0 with the catchments and
  gauging stations of CAMELS-PL and their terms line RD (ECO-086, ECO-088),
  Obserwator 3.2.0 and Archiwista 0.4.0, released on 2026-11-23 outside a
  release set, and Obserwator 3.2.1's fix of its feedback #10; Hydrolog
  0.9.1, Hydrograf 0.6.1 and Archiwista 0.4.1 change only their pins.
  candidate-13 failed on Windows (Kartograf's `ATTRIBUTION.txt` with CRLF
  endings) and macOS (a race in Obserwator's e2e test of groundwater) and
  candidate-14 on Linux (`systemd-analyze` warning about the runner's own
  units in Obserwator's test), each fixed in the member. As before, the set
  is installed as an environment, `uv sync --locked --no-dev --python 3.12`
  in `release-sets/v0.3.0/`, not with `uv tool install` (a deviation from
  HUB-7.1, HUB-7.2 and REL-6.1).
- Standard 1.2 is published: it reaches `main` with this release, and the
  merge commit is tagged `std-1.2` (HUB-6.1); its changes (ECO-084 to
  ECO-088, kit `1.2.0`) are listed in `standards/README.md`.
- PIG-PIB's groundwater monitoring in Obserwator `v3.3.0`, planned on
  2026-11-24: the points, the monthly verified readings captured before each
  swap, the hourly automatic measurements as an operational tier harvested
  by `OBJECTID` watermark, the provider `PIG` of class `other` under CC BY
  4.0, the lines W, WP, WK and the terms line RW; an interim capture by the
  operator from 2026-11-24.
- Large basins in one Hydrograf instance, planned on 2026-11-24:
  the network's topology first, then parts as sets of whole JCWP of at most
  90 M grid cells, checked before any bootstrap (every JCWP in one part,
  main-river outlet edges over 10 km², no cycle, the budget), on one grid per
  basin at a set cell size (5 m for the Barycz and the Bóbr; 1 m only
  where every JCWP's window fits the budget), joined at main-river inlets,
  side channels cut, one database for several basins and the upgrade of
  existing instances; H4's seam report on the Orla is reviewed before
  H5; Hydrograf `0.9.0`, after the small steps of `0.7.0` and the move to
  MapLibre in `0.8.0`; gauges only a possible extension.
- Interval estimation beside point estimation (Obserwator feedback #13),
  planned on 2026-11-24: confidence intervals of the flood,
  precipitation and low-flow quantiles computed by Hydrolog — a parametric
  bootstrap of the L-moments fits from the refits that already give the
  critical values of A², KZGW 2017's delta method for the maximum-likelihood
  fits — at 95 % and 68 % (KZGW's upper bound at β = 84 %), both stored by
  Obserwator and selectable there as bands and „[dolna–górna]”; its first step
  adds CMP-2.3's conventions of an interval and a rule of CMP §6 on the
  coverage of interval estimators.
- Goniec, a QGIS plugin over Obserwator's server, planned on
  2026-11-24: a shell (connections,
  attribution and regulamin, HTTP caching, CSV, clipboard and HEC exports)
  with one module per kind of server, 0.1 with Obserwator's; OGC API –
  Features and a public read-only `/api/v1` in Obserwator `v3.6.0` with
  caching headers by resource class, HEC-RAS and HEC-HMS tables and HEC-DSS
  files built on the server, every daily series PER-AVER at `2400`;
  GPL-2.0-or-later.
- Latarnik, the access point and the GUI hub, planned on 2026-11-24,
  replacing stage 2
  of the GUI platform: an optional project in front of the tools' servers,
  each tool still alone; `nogat-server/1` at `GET /api/v1/server` on every
  server, `/<tool>/v1/…` passed through, limits, caching, CORS and logs at one
  door, jobs as `nogat-job/1`, flows over the registry's exchanges; a server
  for Hydrolog; every GUI a static client of its tool's `/api/v1`.
- One set of base maps in the kit, shared by every GUI, planned on
  2026-11-24 for Kartograf's GUI and every other: Hydrograf's three base
  maps as the catalogue `nogat-basemaps.json`, a kit module and the switcher
  `<nogat-basemaps>` with adapters for MapLibre and Leaflet (Hydrograf's move
  to MapLibre a plan of its own), the kit's grey OpenFreeMap style, Polish
  credits in the map's attribution, the setting `basemaps` with a
  deployment's copies in `basemap_mirrors`, the choice remembered in the
  browser (`nogat-basemap`, named by § 8 ust. 7 of regulamin 1.1), never a
  GUGiK entry as the default, a deployment's own base maps in its server
  settings (`basemap_extra`, Archiwista's `BasemapConfig` form) with their
  credits and their exact origins in the CSP, and Obserwator `v3.5.0`
  deprecating `gui_basemap_url` and `gui_basemap_attribution`, translated
  at start into the new settings (amended 2026-11-24, below).
- Hydrograf's map on MapLibre, planned on 2026-11-24:
  Hydrograf's whole map
  off Leaflet and VectorGrid onto MapLibre GL JS 6.14.0 as Obserwator and
  Archiwista vendor it, in a minor after the one with the shared base maps,
  after browser tests of today's map that pass unchanged across the move;
  every zoom number one less, the pre-generated vector tiles from level 7
  and the sewer's from 9 so that each layer appears at today's scale, WebGL 2
  required, `Hydrograf.map` the only owner of the library; then the kit's
  Leaflet adapter retired (a kit minor, REL-1.4) and
  MapLibre recorded as the ecosystem's map library.
- Obserwator `v3.2.0`, two plans of 2026-11-23: the operational series —
  nightly captures
  of hydro-back's hourly operational data and ČHMÚ's `recent` day by user
  systemd timers, kept as an unverified tier, replaced by precedence with
  IMGW-PIB's monthly telemetry and ČHMÚ's validated hourly year, hourly
  series with a tier column within `obserwator-series/1`, a chart of the
  current readings, `rsync` snapshots of the store on a NAS — and the
  hydro-meteorological providers — provider adapters,
  captures of every answer, provider credentials, `time_unit`
  `hour`, ČHMÚ's groundwater. The first step of the first plan is in this
  entry.
  Released 2026-11-23 as Obserwator `v3.2.0` with Archiwista `v0.4.0`
  outside a release set (a REL-6.6 deviation; Nogat's release waited, and
  the set `v0.3.0` carries them); the registry describes the captures and
  the hourly series as released.
- The reasons `missing_credentials` and `invalid_credentials` of `forbidden`
  in the error registry, for a data provider's credential that is missing
  or rejected (ERR-1); its tables regenerated. `ecosystem.yaml` describes
  the captures of `obserwator-store/1` and the hourly series of
  `obserwator-series/1`, both planned for Obserwator `v3.2.0`.
- CAMELS-PL as a data source (ECO-086): DEV §20 rows L and LP (the exact
  release, its DOI, CC BY 4.0), E (the E-OBS acknowledgement) and D
  (G2DC-PL+, CC0 1.0) and the terms line RE (the ECA&D/E-OBS data policy);
  DEV-20.12 says what carries them, and a GUI or REST API serves the
  E-OBS series only where the deployment turns them on; CMP-6.10 pins the
  reference cases of a published data set, such as CAMELS-PL's signatures,
  to its release. The regulamin's template and the operator's draft gain
  the blocks `camels-pl` and `e-obs`. `ecosystem.yaml`: the data source
  `camels-pl`, Kartograf's planned product `kartograf-camels-pl`,
  Obserwator's planned provider CAMELS and the planned optional edge
  Obserwator → Kartograf; `docs/ECOSYSTEM_MAP.md` regenerated.
- The kit's `<nogat-sources>` shows the lines a GUI declares for its strip,
  the attribute `screen-lines` or the property `screenLines`
  (`{text, short, links}`), after its own lines while the view's data
  carry them, such as the line of Obserwator's provider fed by files
  (ECO-087); without it every
  rendering is unchanged. Documented in `design/README.md` and shown in
  the specimen.

### Changed

- Standard 1.2 opens on `develop` (HUB-6.1). DEV-20.8 is amended: the
  operational data of hydro.imgw.pl and its backend, IMGW-PIB's
  current-data API and telemetry, and ČHMÚ's `now` and `recent` are kept as
  they came, as captures in the raw root, in a dataset of the tier
  `operational` or `telemetry`; they are shown and exported only as that
  tier („dane operacyjne, niezweryfikowane”), never as the verified
  archive, and the operator sets per source whether they are served to the
  public (ECO-084). ECO-059 is amended: the deployment's timers run
  Obserwator's commands that write the raw root, and the backup of both
  roots is the deployment's `rsync` timer, not an Archiwista job.
- ECO-085, AGI-4.1: a new value of an existing field or a new form of an
  identifier stays within `/N` of a released document when a reader that
  does not know it can skip it, and every consumer that distinguishes by
  the field changes in the same plan and is deployed first; first uses are
  `time_unit` `hour` and the monthly slot of `obserwator-series/1`.
- DEV §20 is one table of provider lines (codes, text, processed text,
  order) that DEV-20.4 orders, with the short forms and the terms lines in
  tables of their own; every line keeps its code and its wording, and the
  line of a provider the table does not hold, declared by a deployment,
  follows them (ECO-087).
- The GUI kit is `1.2.0` (`screen-lines`, the blocks `camels-pl` and
  `e-obs`; REL-1.4, ECO-086); regulamin 1.0 stays.
- ECO-088, decided on 2026-11-24 on CAMELS-PL: DEV-20.12
  gives what CAMELS-PL took from IMGW-PIB (discharge, water levels,
  catchment boundaries) and what is derived from it the terms line RD as
  well as S and P, and DEV-20.7's sentence that CAMELS-PL's data take no
  terms line now covers only its other data; CAMELS-PL's licence is that of
  its release's Zenodo record (2.1.0: CC BY 4.0, the E-OBS catchment series
  excluded), the data description's CC BY-NC 4.0 disregarded. ECO-060 and
  ECO-086 are amended; `kartograf-camels-pl` in `ecosystem.yaml` names RD
  and `docs/ECOSYSTEM_MAP.md` is regenerated; BFI's discrepancy is not
  reported to CAMELS-PL's authors for now.
- The shared base maps, decided on 2026-11-24 (ECO-089): no base map a
  visitor adds in the browser, whose
  `connect-src https:` would let an injected script send data to any HTTPS
  server, but a deployment's own base maps in its server settings, each
  origin named in the CSP; and no REL-1.1 deviation in Obserwator `v3.5.0`,
  which keeps its two base-map settings deprecated and translates them at
  start.
- README installs the set `v0.3.0` and names standard 1.2.

## [0.2.0] - 2026-11-22

### Added

- Release set `v0.2.0` (`release-sets/v0.2.0/`, REL-6.6, HUB-7.2), the
  release set of the round of 2026-11-21: the candidate verified by the
  workflow `verify-candidate` with each member's commit replaced by its
  annotated release tag, Kartograf `v0.8.2`, Obserwator `v3.1.0`, Hydrolog
  `v0.9.0`, Hydrograf `v0.6.0` (an app on its own lock, not installed by the
  set) and Archiwista `v0.3.3`. It carries Hydrolog 0.9.0, with the fixes
  of the formula audit of 2026-11-18 and the computation standard, and its
  consumers, kit
  `1.1.0` in every GUI, the providers named by their national acronyms
  (ECO-082) and one pattern of file names (ECO-083). As before, the set is
  installed as an environment, `uv sync --locked --no-dev --python 3.12` in
  `release-sets/v0.2.0/`, not with `uv tool install` (a deviation from
  HUB-7.1, HUB-7.2 and REL-6.1).
- Standard 1.1 is published: it reaches `main` with this release, and the
  merge commit is tagged `std-1.1` (HUB-6.1); its changes are listed in
  `standards/README.md`.
- The topic document `standards/COMPUTATIONS.md`, prefix `CMP` (ECO-078):
  every formula of a project that computes is declared once by a spec,
  refuses physically impossible input and failed preconditions, warns
  outside its applicability range, never returns a non-finite or impossible
  value, and is verified by reference cases, oracles and generated range,
  type and property tests; gross defects are released at once. The
  registry's optional `computes` (HUB-2.1, its schema) marks such a
  project: Kartograf, Obserwator, Hydrolog, Hydrograf and Hydraulik. The
  topic documents, `ecosystem.yaml` and `error_registry.json` carry
  standard 1.1.
- ECO-079: an instance of a GUI that an operator other than the author runs
  may show the operator's logo and name in the top bar beside the project's
  mark, which stays as the favicon and in the top bar, the logo served from
  the GUI's own origin (DEV-15.3); it serves the operator's own regulamin in
  place of regulamin 1.0, whose statement of § 3 belongs to the author's
  instances (DEV-15.7, DEV-15.8).
- The kit's draft regulamin for operators, `design/kit/nogat-terms-operator.md`,
  in Polish, a template and not legal advice: the operator is the service
  provider and the controller of personal data, the software is provided as
  is under its licence, keeping the data providers' terms is the operator's
  and the author's part ends with the deployment; the fields and source
  blocks of regulamin 1.0, so a GUI builds and fills it the same way, plus
  two fields the operator writes in (`BY_HAND` in `scripts/terms.py`). Its
  hash is in `nogat-kit.json`, kit `1.1.0` (ECO-081).
- The registry names Obserwator's GUI, `obserwator gui serve`, and its
  service `obserwator-gui` with the instance section `[obserwator.instance]`
  of `nogat.toml`.
- The reference module of formulas, `standards/reference/nogat_formulas.py`
  (CMP-8.1), which every project that computes copies byte for byte:
  `FormulaSpec` and `TierBSpec` with sources, physical, applicability and
  typical ranges, test bounds, constraints, constants, outputs, properties
  and the trap checklist per family; `validate` and `check_outputs` (CMP §3,
  CMP §4) raising the project's own exceptions through a small `Errors`
  protocol and returning notices; the exact units table and `convert`; the
  generated range and type cases, `run_case`, the Hypothesis profiles and
  strategies and the property assertions (CMP-6.5, CMP-6.9); `assert_within`
  with reasons, reference cases with the tolerance of CMP-6.1 and the
  frozen-oracle reader (CMP-6.4); cards, `docs/FORMULAS.md` and the
  docstring, tolerance and spec checks (CMP-2.6, CMP-2.7, CMP-6.8). Its tests
  run it against a correct toy formula and wrong ones, each with one defect
  that a generator or an assertion catches (CMP-8.2).
- `schemas/formula/card-1.schema.json`, `nogat-formula-card/1`, the schema of
  the generated cards; `drift` reports the projects' copies of it and of the
  module.
- Hypothesis, mutmut and NumPy in the development dependencies (CMP-8.3).

### Changed

- ECO-083, DEV-19.21, DEV-15.5 (2026-11-21): a file a tool names
  for a user, a GUI's download, a REST attachment or a file a command writes
  into `output_dir` under a name it picks, is
  `<tool>_<content>_<qualifiers>.<extension>`. The kit's statistics file is
  `<project>_stats_<first>_<last>.csv` (`nogat` when the element names no
  project), was `<project>-stats-<first>-<last>.csv`; the hand-off file is
  `<producer>_handoff_<subject>.json`, the subject in lower-case ASCII with
  `-`, was `<subject>.handoff.json`; `nogat-handoff.js` exports that
  reduction as `nameSlug`. Their hashes are in `nogat-kit.json`, whose
  version stays `1.1.0`; `design/README.md`. Migration: a GUI copies the
  kit again and names its own downloads by the rule; a manual or label that
  names `….handoff.json` names the new file.
- ECO-082, DEV-2.5, DEV-20.5, DEV-20.6 (2026-11-21): an
  identifier naming a data provider uses its national acronym without
  diacritics and without its legal suffix, so ČHMÚ is `chmu` where it was
  `chmi` and IMGW-PIB `imgw` where it was `imgw-pib`: the registry's data
  sources `imgw` and `chmu` and exchange format `chmu-json/1`, the
  regulamin's block `chmu` in `nogat-terms.md`, `nogat-terms-operator.md`
  and `nogat-terms.html` (their hashes in `nogat-kit.json`, whose version
  stays `1.1.0`), `BLOCKS` of `scripts/terms.py` and `design/README.md`;
  texts for people keep „IMGW-PIB” and „ČHMÚ” and the address
  `opendata.chmi.cz` stays. A CSV's
  attribution columns are `attribution` and `terms_notice` only. Migration:
  a GUI lists the block `chmu` in its regulamin filling (`chmi` is refused)
  and copies the kit again; a project drops the CSV columns
  `attribution_source` and `attribution_processed`.
- ECO-081: the GUI kit's version becomes `1.1.0` (2026-11-21),
  for the draft regulamin for operators (ECO-079) and the strip folded on a
  phone (ECO-080); every GUI copies the manifest for the round's releases.
- ECO-080, DEV-20.5: on a screen up to 860 px wide the kit's
  `<nogat-sources>` folds its strip to one line, the lines cut with an
  ellipsis, then „więcej”, shown while the line cuts them, which unfolds the
  strip in place („zwiń” folds it again), and „Źródła i warunki”; wider
  screens are unchanged. The element's `expanded` property and attribute
  hold the state, `clipped` marks a cut line. Kit `1.1.0` (ECO-081).
- README installs the set `v0.2.0` and names standard 1.1.

### Fixed

- The first example of `nogat-handoff/1` records Hydrolog 0.9.0's result
  (formula audit of 2026-11-18): 57.9 m³/s at 400 min and 1,046,737.6 m³,
  was 57.8786 m³/s and 1,046,712.9 m³. The Beta hyetograph is built from
  exact differences of its distribution function (audit item T35) and
  Kirpich's time of concentration uses the source's constant 0.0078 for feet
  with the exact foot (−0.136 %, item T8). The schema itself is unchanged;
  Obserwator, Hydrolog, Hydrograf and Archiwista carry the new copy in their
  releases of this set (SHA-256 `10de3e18…`).
- `set verify` syncs the core dependencies of each member's own lock into a
  throwaway environment before the member's suite, so the uv cache holds
  them for its offline install tests, as in the member's own CI. On a fresh
  cache (`verify-candidate` of candidate-7, every runner) Obserwator's
  library-install tests could not install `pydantic-core` 2.50.1 of its own
  lock offline, since the candidate's sync had cached only the set's 2.50.4.

## [0.1.1] - 2026-11-20

### Added

- Release set `v0.1.1` (`release-sets/v0.1.1/`, REL-6.6, HUB-7.2), a patch
  release set: candidate-10 (`release-sets/candidate-10/`, verified by run
  44775327473 of verify-candidate) with each member's commit replaced by its
  annotated release tag, Kartograf `v0.8.2`, Obserwator `v3.0.1`, Hydrolog
  `v0.8.1`, Hydrograf `v0.5.2` (an app on its own lock, not installed by the
  set) and Archiwista `v0.3.2`; the same 127 packages and third-party
  versions as candidate-10's lock. It carries Hydrograf's pinned images with
  nginx 1.31.9, a security fix between sets (REL-6.6), Kartograf's hotfix of
  the USDA texture classes at clay = 20 % and 27 % (HSG B becomes C on those
  cells) and the members' defect fixes of 2026-11-18. Released from a branch
  of `main` (REL-2.4), so standard 1.1, in preparation on `develop`, is not
  part of it; the published standard stays 1.0.

### Changed

- README installs the set `v0.1.1`.

## [0.1.0] - 2026-11-17

### Added

- Release set `v0.1.0` (`release-sets/v0.1.0/`, REL-6.6, HUB-7.2), the first
  release of the ecosystem: candidate-6 with each member's commit replaced
  by its annotated release tag on the member's `main`, Kartograf `v0.8.0`,
  Obserwator `v3.0.0`, Hydrolog `v0.8.0`, Hydrograf `v0.5.0` (an app on its
  own lock, not installed by the set) and Archiwista `v0.3.0`; the same 127
  packages as candidate-6's lock. The `nogat` package (HUB §7, ADOPTION_PLAN
  5.4) does not exist yet, so the set is installed as an environment,
  `uv sync --locked --no-dev --python 3.12` in `release-sets/v0.1.0/`, not with
  `uv tool install` (a deviation from HUB-7.1, HUB-7.2 and REL-6.1).
- Standard 1.0 is published: it reaches `main` with this release, and the
  merge commit is tagged `std-1.0` (HUB-6.1, ADOPTION_PLAN 0.4). Known
  deviations: the legacy `standards/templates/` and `standards/configs/`
  are owned by root, so they reach `main` unchanged and replacing them
  stays a manual step (ADOPTION_PLAN 0.1, DOC-11.1); candidate-6 was
  verified only locally by `set verify`, not by the
  workflow `verify-candidate`, which reaches `main` with this release
  (REL-6.5); `develop` and `main` are merged
  locally without pull requests, as the members were, because `gh` is not
  installed (DEV-3.6, REL-2.1).
- `release-sets/candidate-5/pyproject.toml` and its `uv.lock`, universal for
  Linux, macOS and Windows (REL-6.4): Kartograf `[mcp]`, Obserwator
  `[full]`, Hydrolog `[all]` and Archiwista `[obserwator]` at the set's
  commits, the union of their `dev` groups; 127 packages, one version each.
  Hydrograf, an app, is not installed (REL-6.1).
- `scripts/ecosystem.py set verify --workdir DIR [--member P]` and the
  workflow `.github/workflows/verify-candidate.yml` (REL-6.5, ECO-077): each
  member's offline suite at its commit, in the candidate's environment or,
  for an app, on its own lock; members without the profile `tool` on Linux
  only. `set bump` moves the member's `rev` in the candidate's
  `pyproject.toml` and drops the recorded runs; `set readme --check` fails
  when the `pyproject.toml` installs other commits; `members.toml` records
  passing runs as `runs`, shown in the README.
- ECO-076, decided on 2026-11-16: the first `nogat` release is
  `0.1.0` and `nogat` stays `0.y` until the author makes a release `1.0.0`
  (HUB-7.4); `pyproject.toml` and `uv.lock` carry `0.1.0`.
- The integration run of candidate-5,
  the repeat the final integration run of 2026-10-25 left open: every
  member's suite in the candidate's environment and on its own lock, and
  eight flows offline. The known failures C1 to C6 (Kartograf does not treat
  `obserwator-data.json` as a store; an Archiwista test that depends on the
  umask; two Archiwista Firefox tests crashing with Playwright 1.65.2; three
  hints and plan rows; an Archiwista test that depends on timing under load)
  are left to the members' next releases.
- Release set `candidate-6` (REL-6.4): the members after their release
  documentation; a local `set verify` passes except the
  known C2 and C3, and the gate of Obserwator's release commit adds C7, a
  test that depends on the length of `TMPDIR`. The members are released
  from it, producers first: Kartograf `v0.8.0`, Obserwator `v3.0.0`,
  Hydrolog `v0.8.0`, Hydrograf `v0.5.0`, Archiwista `v0.3.0`.
  Documentation-only and pin-only commits ran reduced checks instead of the
  whole gate (decided on 2026-11-16, a deviation from
  DEV-7.6).
- Release set `candidate-5` (REL-6.4), the members of the first joint release
  (ECO-074): Kartograf `e14bc78`, Obserwator `f4f6a8d`, Hydrolog `3ce7ee8`,
  Hydrograf `939b55f` and Archiwista `800231c`; every pin between them
  matches the set. Retman and Hydraulik apply it in their own repositories.
- `schemas/agent/command-list-1.schema.json`: the summary
  `<tool>-command-list/1` of `commands list --json` gets its schema; AGI-2.4
  no longer says that `commands list` returns `<tool>-commands/1` (ECO-075).
  Kartograf's, Obserwator's and Hydrolog's lists validate against it
  unchanged.
- ECO-074: the author names the members of a release set (REL-6.1). The
  first set is Kartograf, Hydrograf, Hydrolog, Obserwator and Archiwista;
  Retman and Hydraulik join a later set;
  Hydrolog's next release is 0.8.0. ECO-054 is marked as amended.
- Release set `candidate-4` (REL-6.4), the members of the first release
  (the scope of 2026-11-14): Kartograf `c9afdd3`, Obserwator
  `0394af7`, Hydrolog `9e2cb61`, Retman `f6d9154`, and Archiwista as a new
  member at `0ff788e`; every consumer applied it except Hydraulik, which joins
  a later set. DEV-19.12 names Obserwator's data-root marker
  `obserwator-data.json`.

- DEV-17.6 and ECO-073 (2026-11-15): an agent runs a
  job that may last more than about 10 minutes as a user systemd unit with
  its output in files, not as a background job of its session, which ends
  with the session.

- Info texts of a GUI, decided on 2026-11-14 (ECO-069):
  DEV-15.14 gives every text behind „(i)”, in a help popover or in
  „Objaśnienie metod” one shape (a definition, then the formula with its
  symbols and units, how to read the value and the sources), Polish and
  impersonal, without the author's or operator's experience, internal
  identifiers, development status or implementation detail the user cannot
  act on, at most about 400 characters without the formula and the sources;
  `design/README.md` gains the section „Info texts” with one example.
- The path away from IMGW-PIB after the first joint release, a draft plan
  with the research on ERA5 instead of PMAXTP: the decisions of 2026-11-14
  (non-commercial today; the release scope; D, then R, A as its check, C
  only on demand; a written question to IMGW-PIB before any commercial
  start), Hydrograf's parts that depend on PMAXTP, steps for Nogat,
  Obserwator, Hydrolog and Hydrograf, and the open questions.
- One admin panel for every GUI, decided on 2026-11-13
  (ECO-067): DEV-15.13 puts
  the panel at `/admin/` (`/admin` answers `308`) and its API under
  `/api/admin/`, nothing else, so a deployment protects three paths; every
  admin route checks `X-Admin-Key` in constant time against
  `<PREFIX>ADMIN_API_KEY` or `<PREFIX>ADMIN_API_KEY_FILE`, read per request,
  and refuses with `401 unauthorized` and the reason
  `admin_key_not_configured`, `admin_key_missing` or `admin_key_invalid`;
  no key is generated or logged; one core API (`feedback`, `stats`,
  `status`); the page has no footer statement, regulamin link, app menu or
  stats count, `noindex`, `Cache-Control: no-store` and CSP `'self'`.
  DEV-15.12 sends its operator routes to DEV-15.13, DEV-15.4, DEV-15.7,
  DEV-15.8 and DEV-15.11 leave out the admin page, ERR-1 points to the new
  reasons. GUI kit 0.7.0 adds `nogat-admin.js` and `.css`: the shell
  `<nogat-admin>` (top bar, key prompt, „Zgłoszenia”, „Statystyki”, „Stan”
  and the app's own sections, the section in the URL hash, `adminFetch`,
  `auth="session"`) and the views `<nogat-admin-feedback>`,
  `<nogat-admin-stats>` (CSV built in the browser) and
  `<nogat-admin-status>`, each usable alone; `design/README.md`, the
  specimen `specimen-admin.html` on a fake API in the page, contract tests
  and browser tests against a fake API under CSP `'self'`.
- Lines for GUGiK, ISRIC SoilGrids and ČÚZK data (ECO-068, amending ECO-060 and
  ECO-064): DEV §20 gains G, SG and Z with the strip forms GK, SK and ZK,
  and DEV-20.9 to DEV-20.11; DEV-20.4 orders S, P, PS, PP, M, C, CP, G, SG,
  Z; `<products>`, `<period>` and `<date>` have one written form; a basemap
  loaded live from GUGiK is credited on the map. DEV-15.7: a GUI loads no
  script, style or font from another server. Kit 0.6.2: `<nogat-sources>`
  shows one GK naming the products of every G of the view, SK and ZK, with
  „CC BY 4.0” linked; contract and browser tests, the strip's line budget
  at 1440 px included.
- One logging convention for every server, decided on 2026-11-13 (ECO-066,
  amending ECO-062 and ECO-063): DEV-12.4 to DEV-12.9 define the access,
  application and lifecycle records of `nogat-log/1` (JSON Lines with fixed
  keys, `schemas/log/record-1.schema.json`), files
  `<state_dir>/<project>/logs/<kind>-YYYY-MM-DD.jsonl` that the server deletes
  after 14 days, standard output and error with lifecycle records and errors
  reduced to their type, the User-Agent as a class (`browser`, `bot`,
  `script`, `none`), query parameters that may carry personal data without
  their values, uvicorn's and nginx's own logs off and Docker's `local`
  driver; DEV-15.10 points to them and `state_dir` joins DEV-18.1 and
  DEV-18.2. The reference module `standards/reference/nogat_logging.py`
  (standard library only) implements them, with unit and contract tests;
  `drift` reports copies of the module and of `schemas/log/` (HUB-4.1,
  DEV-15.6); mypy, pytest and coverage take in `standards/reference/`. Kit
  0.6.1: § 8 ust. 3 of regulamin 1.0 says what reaches the journal and that
  the access log keeps only the kind of program.
- One compact strip of provider lines per GUI view, decided on 2026-11-13
  (ECO-064, amending ECO-060): DEV-20.5 and DEV-20.7 put on screen only S, P,
  PS, PP and CK, the new short ČHMÚ line „Źródło: ČHMÚ, CC BY 4.0”, each
  once, with „Źródła i warunki” opening every line and the terms; products
  keep the full lines. Kit 0.5.0 adds `<nogat-sources>`
  (`nogat-sources.js` and `.css`), which derives the strip from the API's
  `attribution` and `terms_notice`, and `fillSources()` for a GUI's welcome
  window; contract and browser tests, the specimen and `design/README.md`.
- Rules for public GUIs, decided on 2026-11-13 for the regulamin (ECO-062, amending
  ECO-061): Hydrograf, Hydrolog and Obserwator are used without signing in,
  Cloudflare Access guarding only the operator's admin parts, and Archiwista,
  private, serves no terms. DEV-15.8: the statement of what the services are
  in every footer; DEV-15.9: a rate limit per IP address held in memory only
  (300 requests in 60 s by default, `request_limit` and `request_window`;
  `429` with `Retry-After` and a Polish message); DEV-15.10: access logs
  without IP addresses, deleted after 14 days; DEV-15.11: anonymous daily
  statistics (an HMAC of IP address and User-Agent under a daily salt, in
  memory; daily totals in `<data_dir>/<project>/stats.jsonl`); DEV-15.12:
  „Zgłoś uwagę” without contact fields, with an automatic context and one
  report format, as JSON Lines in a GUI without a database; nine decisions
  in all, adopted in each public GUI, Obserwator's new form included.
- Station data and analyses (2026-11-13): ECO-059, amending ECO-054, gives the station data
  of IMGW-PIB and ČHMÚ one role per project: raw data in Archiwista,
  downloaded through Obserwator's library; the production data root
  (harmonized series, catalogs, analysis results) in Obserwator, with a
  backup in Archiwista; every computation in Hydrolog. The registry's
  planned edges Obserwator → Archiwista and Obserwator → Hydrolog, the
  planned items `archiwista-raw-root`, `obserwator-data` and
  `obserwator-analyses`, and the notes of Archiwista → Obserwator and
  Hydrolog → Obserwator; `docs/ECOSYSTEM_MAP.md` regenerated.
- One regulamin for every GUI, decided on 2026-11-13: GUI kit 0.2.0 adds the
  Polish template `nogat-terms.md`, the page `nogat-terms.html` generated
  from it by `ecosystem.py standard --write` (checked by the gate) and
  `nogat-terms.css`; fields filled from `[nogat.operator]` and `[nogat.gui]`
  of `nogat.toml` and from the project, blocks for data sources and personal
  data, the reference filling in `scripts/terms.py`. The app menu takes a
  `terms` attribute and ends its list with „Regulamin”. DEV-15.7 (the page
  at `regulamin.html`, the link in every view), the table `operator` in
  DEV-18.1, ECO-061; unit, contract and browser tests (the filled page under
  CSP `'self'` in both themes).
- Provider attribution in every product, decided on 2026-11-13: DEV §20 and
  ECO-060 hold the IMGW-PIB lines S and P (danepubliczne.imgw.pl and
  hydro.imgw.pl, with H for the latter), PS, PP and the monograph M for
  PMAXTP, C and CP for ČHMÚ under CC BY 4.0, verbatim; the IMGW-PIB
  terms-of-use notice N with the addresses of the terms; the surfaces and
  the forms in CSV, JSON, Parquet, ZIP, images, reports, API and CLI; data of
  hydro.imgw.pl never shown as archive. `nogat-handoff/1` gains the
  optional arrays `attribution` and `terms_notice` and stays `/1`
  (AGI-4.1); its examples carry the PMAXTP lines, and contract tests cover
  both fields. Projects copy the schema in their own branches (DEV-15.6).
- GUI platform stage 1, Nogat's steps 1 to 3 (2026-11-12):
  ECO-058 and DEV-15.4 to DEV-15.6 (the app menu, the hand-off, copies byte
  for byte); `[nogat] gui` in DEV-18.1; HUB-1.1 and ECO-050 name
  `schemas/exchange/`. The GUI kit 0.1.0 in `design/kit/`: the custom
  element `<nogat-app-menu>`, `nogat-handoff.js` (file name, text, clipboard
  with a fallback field, download, the schema check with Polish messages)
  and `nogat-kit.json`; the menu in the specimen and both mockups. Browser
  tests in `tests/browser/` (Playwright in the dev group; CI installs
  Chromium). `drift` reports each project's copies of Nogat's schemas, error
  registry, tokens, marks and kit as current, behind or modified (HUB-4.1).
- `node_provenance` in `nogat-handoff/1`, which stays `/1` (AGI-4.1): the
  optional origin of each node of a network payload, keyed by node id, each
  entry keyed by input like `provenance` (`watershed`, `runoff`, `rainfall`,
  `node` for a node's own fields) and taking precedence over it for its node.
  The schema's second example is a network of three subcatchments from
  Hydrograf; consumers on an older copy accept and ignore the field.
  Hydrograf's `delineate-network` writes
  it, Hydrolog's Sieć shows it and writes it back.
- Release set `candidate-3`, now the current one (REL-6.4): candidate-2's
  members with Hydrolog `759d7ef` -> `930915d`, its `origin/develop` with
  `nash_estimation` (W1) and structure-only networks (W2); Kartograf
  `d0990c8`, Obserwator `f9f4ee7` and Retman `320a7d6` unchanged. A
  candidate, not a release: no tags. `set check` reports `conflict` (exit 4)
  in Hydrograf, Hydraulik and Retman, which pin Hydrolog `759d7ef`, until
  each applies the set; candidate-2 is unchanged.
- Release set `candidate-2`, now the current one (REL-6.4, HUB-4.9):
  Kartograf `d0990c8`, Obserwator `f9f4ee7`, Hydrolog `3b84db6` and Retman
  `a9c04ad`, the heads of their `origin/develop` on 2026-11-10, recorded by
  `set bump`. Retman is recorded as a member of the first release set;
  Archiwista stays outside
  it. `set check` reports `conflict` until the consumers apply it: all of
  them pin candidate-1's commits, Hydrograf Hydrolog `4fad769`. Hydrolog
  applies first, because uv carries its Obserwator pin into consumers that
  install its `pmaxtp`, `gui` or `all` extra.
- `SECURITY.md`, `CONTRIBUTING.md` and `CONTRIBUTORS.md`, adapted from
  Archiwista's to the hub (DEV-13.7, DEV-16.2, DEV-16.4); `docs/CLA.md` and
  the pull-request template's CLA box wait for an approved
  text, and the entry left the Deviations of `CLAUDE.md`.
- `hydrolog-testing` in the registry: Hydrolog provides it, and Hydraulik's
  edge to Hydrolog exchanges it, because Hydraulik's contract tests read the
  `route network` tables and the `precip hietogram` envelope as
  `hydrolog.testing` builds them (DEV-10.6, Hydrolog ADR-0011, Hydraulik
  ADR-0010); `docs/ECOSYSTEM_MAP.md` regenerated.

- A station's series from Archiwista to Hydrolog: Hydrolog
  provides `hydrolog-series/1`, carried inside `nogat-handoff/1` (unchanged);
  Archiwista depends on Hydrolog (`kind: data`, `via: [file]`, `exchange:
  [hydrolog-series/1]`); `docs/ECOSYSTEM_MAP.md` regenerated.

- One set of pins:
  `release-sets/candidate-1/members.toml` holds Kartograf, Obserwator and
  Hydrolog at the heads of `origin/develop`, and its `README.md` is generated
  from it (gate: `set readme --check`). `scripts/ecosystem.py set check`
  lists every consumer's pin, read at `origin/<branch>` after a fetch,
  against the set and fails with `conflict` when one differs; `set apply
  --project P [--path DIR]` rewrites P's `[tool.uv.sources]` `rev` and
  `git+` URL refs to the full commits; `set bump P [--rev REF]` records a
  member's commit. The registry's optional `branch` names where a project's
  code lives (Hydraulik `feature/sfincs-swmm`); a differing pin is `conflict`
  (exit 4, HUB-4.8) instead of exit 1 (REL-6.4, HUB-2.1, HUB-4.9).

- Archiwista's sets for Hydrograf, decided on 2026-11-02 (D6 and D12
  open): Archiwista alone writes Kartograf
  data into the store it shares with Hydrograf; Hydrograf's bootstrap reads
  one closed set of a project strictly (`--project`, `--set`, the SHA-256 of
  every pin, the set's `pins_sha256`, registry codes with hints naming
  Archiwista's actions) and refuses `--bbox`, `--sheets` and
  `--boundary-file` against the shared store. Steps Kartograf (optional),
  Archiwista (the area fix; draft sets, „zestaw w budowie”, with
  `state`, `closed_at`, `closed_by` and `pins_sha256` in
  `archiwista-project/1`, a closed set frozen;
  Kaczawa's directory; the set of NMT 5 m 2020, BDOT10k and HSG built and
  closed in the web interface), Hydrograf (ADR-067, staging),
  S5 and the registry, whose `archiwista-project/1` gains the rule that
  consumers read only closed sets; the coverage of the Kaczawa area, the
  modes Kartograf's writers leave and the decisions D1 to D12
  (HUB-5.2, DEV-17.4).

- Registry: an optional `gui` interface, the command that serves a project's
  browser GUI (HUB-2.1, `schemas/ecosystem.schema.json`), listed in the
  interfaces of `AGENTS.md`. Hydrolog's is `hydrolog gui serve` (127.0.0.1:8070
  by default, or the module `hydrolog.gui:gui_module` of the entry point group
  `nogat.gui`), with the route „Open Hydrolog's GUI in the browser” and
  `hydrolog-gui` in its `provides`.

- `schemas/exchange/handoff-1.schema.json`: `nogat-handoff/1`, the envelope
  of data handed from one tool's GUI to another's (`created_at`, `producer`,
  `subject`, `provenance`, a domain-document `payload` such as
  `hydrolog-network/1`, an optional `result` for comparison), copied by
  projects like `schemas/agent/`; its example is a complete hand-off of
  Hydrolog's GUI; `tests/contract/test_handoff_schema.py`.

- `design/`: the shared visual identity of the ecosystem's GUIs, from
  debever.pl and Archiwista: `tokens.css` (light and dark), one 32 px mark
  per project in `marks/`, guidelines in `README.md` and `specimen.html`;
  `tests/contract/test_design.py` checks WCAG 2.2 AA contrast and a mark and
  accent for every project of `ecosystem.yaml` (ECO-055).
- DEV-15.3 and ECO-055: every GUI follows the identity in `design/`, with
  Archiwista's shell (top bar, navigation rail, resizable side panels); the
  `--rail-*` tokens and the layout guidelines; adoption rows for Archiwista,
  Hydrograf and IMGWTools in `standards/ADOPTION_PLAN.md`.
- `design/mockups/hydrograf/`: a static, clickable mockup of Hydrograf in the
  identity and Archiwista's shell (map and charts as inline SVG).
- `design/mockups/hydrolog/`: a static, clickable mockup of Hydrolog's GUI
  with numbers from the real CLI. The hydrograph section has no compute
  button and no variants: its result follows every change of the data. The
  network section draws the schematic vertically (sources at the top), opens
  the settings of any node in `hydrolog-network/1` terms on click and keeps
  an explicit compute.
- AGI-2.1: a tool whose CLI lines other projects store or pass on exposes
  `parse_command(line)` and `format_command(command, options=…, run=…)`, the
  canonical line being the form of every catalog example call; other tools
  MAY (Kartograf and IMGWTools have both).
- DEV-19.2 names `store_root()` as the shared read-only accessor of the default store root in
  the library of every producer (Kartograf and IMGWTools have it).
- `pyproject.toml` and `uv.lock`: the registry tooling runs in the locked
  project environment; ruff, mypy, pytest, shellcheck and actionlint come
  from the lock (DEV-5.3, DEV-6.3).
- Tests of `scripts/ecosystem.py` in `tests/`, run by the gate with an 80%
  coverage floor (DEV-7.5, DEV-7.6).
- `.gitattributes`, `.editorconfig` and `.env.example`; `.gitignore` in
  English and ignores `.env` (DEV-13.1, DEV-14.1).
- `CLAUDE.md` with the hub's deviations, a progress note and this
  changelog (DOC-1.1, DEV-1.2).
- `uv run scripts/ecosystem.py standard`, run by the gate: every cited
  requirement ID, section and decision resolves; IDs are defined once and
  in their document; relative links and anchors resolve; Nogat's files keep
  the DOC-1.7 budgets; the project lists typed in prose and the store markers
  of DEV-19.12 match `ecosystem.yaml`; the generated tables are fresh.
- The tables of `standards/ERROR_REGISTRY.md` §1 and §2 are generated from
  `error_registry.json` (`standard --write`); their wording is now the
  registry's.
- `schemas/agent/`: canonical JSON Schemas of `<tool>-result/1`,
  `<tool>-error/1` (generated from `error_registry.json` by
  `standard --write`) and `<tool>-commands/1`, with contract tests of the
  rules they enforce and of Nogat's own error documents (AGI-4.1, ECO-050).
- ECO-051 and DEV §19: one data-output convention for tools with a versioned
  store. Plain files (`--output-dir`, `-o`, `--output`) or the store
  (`--root`), the default store at `<data_dir>/<tool>`, preflight, staging and
  `--force`, store markers, the sidecar core and `files[]`; AGI-1.3, AGI-2.3,
  AGI-3.4, AGI-4.3, AGI-5.8, ERR-1, DEV-18.2, DEV-18.5 and DEV-18.6 refer to
  it.
- The plan to adopt DEV §19
  in the projects, producers first, then consumers, the integration check and
  the first release set (HUB-5.2, DEV-17.4); ADOPTION_PLAN phase 4 lists the
  items per project.
- `routes` in `ecosystem.yaml` and its schema: for each project the tasks that
  tool covers and the command that starts each, in the names of the tool's
  branch recorded in the registry (the CLI of the project, or an HTTP method
  for Hydrograf's REST API). `validate` checks that a route starts with its
  project's CLI, that a task is routed once and that every project but the hub
  has a route (HUB-2.9, ECO-052).
- `AGENTS.md`, generated from the registry by `uv run scripts/ecosystem.py
  agents` (`scripts/guide.py`): a routing table of task, tool and entry
  command, each row linking the tool's AGENTS.md as raw Markdown on `main`
  (the README of an app), the tools' blocks not inlined. `agents --check`
  fails with `conflict` when it is stale and is a step of `scripts/gate.sh`;
  a contract test compares the file with the generator and with the budget
  of DOC-1.7 (HUB-4.3, ECO-048, ECO-052). `nogat guide` and
  `nogat ecosystem agents` follow once the package exists (HUB-7.3).
- The record of a dry run of
  step 7 of the data-output plan: the six heads in one environment, each
  member's offline suite, four cross-tool flows, and the failures across
  members with their causes and owners (REL-6.4, REL-6.5, DEV-10.6).
- The record of the final run at
  the data-output heads (the eight heads in one environment, each member's own
  gate, eight cross-tool flows), its failures F1 to F8 with causes and owners,
  and the commits that fixed them; Hydrograf and Archiwista stay a known
  incompatible pair (`affine`) until pyflwdir 0.5.13 (REL-6.5, DEV-10.1).
- ECO-053: a consumer that pins a producer by commit declares a supported
  range from the producer's development version (`>=0.8.0.dev0,<0.9`),
  narrowed to the release with the tag, and checks versions with that range
  and `prereleases=True` (REL-5.6); tests find repository files from the test
  file, not through the installed package (REL-2.5); DEV-10.6 and REL-6.5
  name `<package>.testing` as the producers' module in the wheel.
- The plan of Archiwista's projects (2026-10-31):
  projects leave Kartograf and IMGWTools before their first tags and belong
  to Archiwista alone (`archiwista-project/1`: area, pins of any producer,
  activity, exports); each producer keeps download, check and the store and
  gains the command of a stored version; steps producers first, decisions D1
  to D7 settled as recommended (HUB-5.2, DEV-17.4).
- ECO-054: projects belong to Archiwista. The registry lists
  `archiwista-project/1` and drops `kartograf-project/1` and
  `imgw-project/1` from Kartograf, IMGWTools and the edges of Retman and
  Archiwista; `kartograf.testing` no longer builds projects; the store read
  APIs name `command_for_file` and `command_for_version`.
- Archiwista's route `archiwista project-export`: the input data of a
  project's set as flat category folders or a ZIP (ECO-054).

### Changed

- The documentation states the released `v0.1.0` and `std-1.0`: the README
  installs the set from `release-sets/v0.1.0/`; `standards/README.md`,
  `standards/ADOPTION_PLAN.md` (0.1, 0.3, 0.4, 5.2 to 5.4),
  the progress note and the plans of the
  first release set, the integration run of candidate-5, numbers from
  `main`, one set of pins, Archiwista's sets and the path away from
  IMGW-PIB record the releases and their deviations; `CLAUDE.md` records
  the deviation from HUB-7.1, HUB-7.2 and REL-6.1 until the `nogat` package
  exists. A4 and A5 of Archiwista's sets are done (project `kaczawa`, set
  `2026-1`, closed 2026-11-15); next, Hydrograf re-processes its production
  from that set into a separate staging instance, compared with
  production, which switches only once accepted; Obserwator rebuilds its
  analyses with Hydrolog 0.8.0 after the series of the ČHMÚ stations are
  downloaded.
- Documentation audited on 2026-11-15 before release-set candidate-5:
  the progress note gains the separator row of its Status table and states
  the scope of the first joint release (Nogat, Hydrograf, Hydrolog,
  Obserwator and Archiwista; Kartograf a pinned producer; Retman and
  Hydraulik later), the members' heads and the pins `set check` reports as
  different, the kit copies the four GUIs carry, Archiwista's step 6 of the
  unified logging and the missing candidate lock (REL-6.4) and
  `verify-candidate` (REL-6.5); the plans of the unified logging and of the
  regulamin link without a footer record their merges; `CHANGELOG.md` keeps
  one heading per kind of change under `[Unreleased]`.
- Everything is version 1 until the first release, decided on
  2026-11-14 (REL-1.4, ECO-072): every schema, document type, file format,
  protocol, the GUI kit and the regulamin stay version 1 until Nogat's
  release tag on `main`, then each project's; only the author's consent
  changes a version, and agents never raise one on their own. The kit's
  `nogat-kit.json` says `1.0.0` instead of 0.7.1, its files and hashes
  unchanged; copies are compared by hashes. AGI-4.1 needs the author's
  consent to raise a released schema number; DEV-15.7 and `design/README.md`
  refill the regulamin with each copy of the kit. Nogat's own schemas are
  all `/1`.
- One place for the admin keys of a deployment, decided on
  2026-11-14: DEV-15.13 and the admin section of `design/README.md` keep each
  GUI's key in `~/.config/nogat/keys/<project>-admin.key` (mode `0600`, or
  `0640` with a container's group) and hand the app only its path in
  `<PREFIX>ADMIN_API_KEY_FILE`.
- Processing lines do not describe the processing (ECO-071, decided on
  2026-11-14). CP is exactly „Dane ČHMÚ zostały przetworzone”,
  once for modified ČHMÚ data; P, PP, G, SG and Z already have detail-free
  wording and stay unchanged. Readers recognise old parenthetical CP lines
  as CP and deduplicate them; kit 0.7.1 adds CP to `LINES` and normalises
  old lines in its sources viewer. The regulamin's ČHMÚ example changes in
  place; the regulamin stays version 1.0 (only the author raises it)
  (DEV §20, DEV-20.3, DEV-20.4).
- The regulamin link without a footer, decided on 2026-11-14
  (ECO-070, amending ECO-061,
  ECO-062 and ECO-064): DEV-15.7 links „Regulamin” in exactly the app menu,
  a small, quiet link at the foot of the left rail (the last small item of
  a phone's bottom bar or sheet) and the welcome window, where the
  „Regulamin serwisu” of `fillSources()` is its only link; no footer or
  status bar carries the link or a statement. DEV-15.8 keeps the statement
  as the opening of § 3 only, DEV-15.13 and DEV-20.5 lose their footer.
  `design/README.md` describes `.rail-terms`; the specimen and both mockups
  link „Regulamin” from the menu and the rail. A browser test pins the
  welcome window's link; the kit and regulamin 1.0 are unchanged.
- Documentation audited against the code of 2026-11-14: the progress note
  holds only Status, Next and Open questions, without the dated snapshots
  and the finished items (DOC-6.1); the plans of the admin panel, the
  unified logging, the terms fix and the compact attribution record their
  Status and Results in every project; README, `CLAUDE.md`'s code map,
  `standards/README.md` and `design/README.md` name the GUI kit,
  `scripts/terms.py`, `tests/browser/`, the `set` commands, what `drift`
  and the gate check, the four GUIs, `test_kit_manifest.py` and the
  republication of regulamin 1.0 on 2026-11-14.

- Products carry only what the providers require and link the rest, a
  principle of 2026-11-13 (ECO-065, amending ECO-060 and ECO-064). DEV §20
  drops the terms-of-use
  notice N, our summary of the IMGW-PIB terms that also mis-stated their
  §3 ust. 2, and H, which no terms require; the terms lines name what they
  link: RD „Regulamin danych IMGW-PIB: …”, RH „Regulamin serwisu
  hydrologicznego IMGW-PIB: …”, RK „Regulamin danych PMAXTP: …”, and
  `terms_notice` holds only them. DEV-20.4 orders S, P, PS, PP, M, C, CP;
  DEV-20.7 forbids restating a provider's terms. GUI kit 0.6.0: the
  regulamin's source blocks hold the provider, its lines and the link to
  its terms or licence; `imgw-terms`, „W skrócie…” and every description
  of what a provider allows are gone; § 5 says once that the providers'
  terms govern data taken from the service, § 6, § 7 and § 9 no longer
  repeat it; regulamin still 1.0. `scripts/terms.py` has no derived
  blocks. The examples of `handoff-1.schema.json` carry RK alone; the
  hand-off stays `/1`.
- Regulamin 1.0 after its legal review, GUI kit 0.4.0 (ECO-063, amending
  ECO-062): the review's text, about a
  third shorter with the same twelve sections, fields and blocks, and the
  operator's decisions on it. § 3 says the service is not one of IMGW-PIB,
  ČHMÚ or another provider and shows their data processed; § 8 names the
  processor's whole traffic and its own security logs, the statistics
  without „anonimowe”, the art. 11 RODO limit of the rights, no sentence on
  automated decisions, no `sessionStorage`; § 7 „na własne ryzyko” and no
  liability for linked sites; § 12 the Polish text binding; „W skrócie…”
  before the IMGW-PIB notice. DEV-15.10 covers every log, error and
  application logs included (nginx's `limit_req_log_level` under its
  `error_log` level; app loggers without `client`). `[nogat] operator`
  (DEV-18.1) gains `mail_provider`, named in § 8, and the optional
  `mail_transfer` and `processor_cookie`; `scripts/terms.py` lets the three
  optional fields be empty, and contract tests pin which fields may be.
- The regulamin template is version 1.0, in GUI kit 0.3.0, rewritten to the
  decisions of 2026-11-13: one version and one date for the three
  public GUIs, a „Historia zmian” linked to the template's history; no
  reference to the act on electronic services; liability excluded except
  for intentional damage; contact by e-mail only; RODO requests answered
  within a month; the processor in two fields; the user addressed as „Ty”.
  The personal-data blocks (`cloudflare-access`, `accounts`,
  `session-cookie`, `feedback`, the derived `no-cookies`) and the field
  `log_retention_days` are gone; the data-source blocks stay. DEV-15.7
  covers public GUIs only; `[nogat] operator` (DEV-18.1) holds `name`,
  `email`, `terms_effective`, `processor` and `processor_transfer`, without
  `log_retention_days` and `cloudflare_access`. `scripts/terms.py` lets
  only `processor_transfer` be empty; contract tests pin the statement of
  DEV-15.8 in § 3 and the version against the history. The Hydrograf
  mockup's form loses its contact field.
- GUI platform stage 1 done (2026-11-12): Hydrolog, Hydrograf, Archiwista and
  Obserwator carry the kit's app menu and hand-off, merged and released.
- GUI plans split in two stages (2026-11-12): Nogat stays `hub`
  without a GUI. Stage 1: a menu in every GUI
  leading to the others, one hand-off by file and clipboard (a DEV §15 rule
  and the kit's `nogat-handoff.js`), and a report of schema, token and kit copies
  in `drift`. Stage 2, retitled „the GUI hub”: one window and one sign-in
  in a new project (working name `guihub`; C1), the kit kept in Nogat
  `design/kit/` (C2), deferred until stage 1 (C3); Hydrolog's existing GUI,
  the published hand-off and Obserwator's name taken in. Stage 1 decided on
  2026-11-12; stage 2 pending.
- Registry: Hydrograf's routes gain „Preview a network of subcatchments while
  placing control points (areas, reach lengths, outlines)” -> `POST
  /api/delineate-network/preview` (its ADR-081, `develop` `97498bb`);
  `AGENTS.md` regenerated. The progress note: the state of 2026-11-11
  (heads, pins, the instances, the open decisions) replaces the
  heads of 2026-11-10; the superseded rows of 2026-11-04 are dropped.
- Registry: Hydrograf's edge to Hydrolog gains `via: file` and the exchange
  `hydrolog-network/1`, with a note on the hand-offs (a watershed, ADR-068;
  a network, ADR-080, whose hand-off carries `node_provenance`), and
  Hydrograf's routes gain „Delineate a network of subcatchments at control
  points (closing section, tributaries, gauges)” -> `POST
  /api/delineate-network`; `AGENTS.md` and `docs/ECOSYSTEM_MAP.md`
  regenerated. Step 4 closes the node-provenance plan (done 2026-11-11,
  steps 2 to 4: Hydrograf `824bebd`, Hydrolog `3b28b15`). The progress
  note: Next 13 done; the release-set row and Next 10 name `candidate-3`,
  applied by Hydrograf, not yet by Retman and Hydraulik.
- Release set `candidate-2`: Retman `a9c04ad` -> `320a7d6` by `set bump`
  after a fetch, its `develop` once it applied the set; README regenerated.
- Every consumer applied release set `candidate-2` on 2026-11-10: Hydrograf
  `develop` `01ab00a` (head `fd0b533` after its docs), Retman `develop`
  `320a7d6`, Hydraulik `feature/sfincs-swmm` `d0f3938` (CN of water follows
  Hydrolog, 98), Archiwista `develop` `a656ee1`. `set check` after a fetch:
  every pin `ok`, exit 0; Hydraulik's Kartograf stays "not declared" (it
  calls the CLI). The progress note (heads and pins, Next 10) and the
  record of one set of pins follow.
- `CHANGELOG.md`: one `### Changed` in `[Unreleased]` (the entries of the
  second are merged into it) and the Obserwator `repo` entry once.
- Release set `candidate-2`: Hydrolog `3b84db6` -> `759d7ef`, its
  `origin/develop` after it applied the set (Obserwator `f9f4ee7`, gate
  green), recorded by `set bump` after a fetch; README regenerated. Kartograf,
  Obserwator and Retman unchanged.
- The decisions of 2026-11-09 on the open questions of
  the progress note: F6 is closed without a further rewrite of Hydrograf's
  `develop` or IMGWTools (rollback procedures and `candidate-1` name the
  current hashes); `affine<3` is a watch item until pyflwdir 0.5.13;
  Hydraulik stays `research` until `feature/sfincs-swmm` is merged; the
  merge order of `fix/hub-gaps` and `feature/data-output` is stale. Open:
  the publication of 1.0 and the root-owned legacy templates,
  `docs/CLA.md`, and the two plans below without a record of approval.
- `ecosystem.yaml`: Hydraulik's Kartograf edge names the BDOT10k GeoPackage
  (land cover and roads) that `terrain download` fetches; roads come from
  BDOT10k through Kartograf, not OpenStreetMap, and the entry keeps no direct
  data source. `docs/ECOSYSTEM_MAP.md` regenerated.
- The records of the integration dry run and of the final integration
  carry `Approved: 2026-10-24`, the approval of the data-output plan whose
  step 7 they are (DEV-17.4); the plans of the first release set and of a
  unified GUI have no record and keep none.

- The example of `nogat-handoff/1` carries Kamiennik's longest flow path (`flow_path_length_km` 15.88, `flow_path_slope_m_per_m` 0.0114), which Kirpich needs since Hydrolog `29138cc`; its `result` is Hydrolog's for it: 57.8786 m³/s at 400 min, 1,046,712.9 m³.

- Obserwator's registry `repo` is `https://github.com/Daldek/Obserwator` after the repository rename; HUB-3.1 and the ECO-057 note follow.

- IMGWTools becomes Obserwator with v3.0.0 (ECO-057). Registry: the
  project `Obserwator`, distribution and import name `obserwator`, the
  interfaces `obserwator`, `obserwator mcp` and `obserwator server`, its
  routes, the ids `obserwator-*` provided and consumed (`imgw-store/1` is
  `obserwator-store/1`, and likewise the others); the repository URL stays.
  HUB-3.1: a checkout is the directory named like the repository (the last
  segment of `repo`), so `deps` and `drift` read Obserwator from
  `IMGWTools/`; `drift` also matches a requirement by its
  `[tool.uv.sources]` URL, which finds Hydrograf's `imgwtools` pin. The
  standard texts (DEV-10.6, DEV-19.12 `obserwator-store.json`, the
  placeholders), ADOPTION_PLAN (6.1: the final `imgwtools` release points to
  `nogat-obserwator`), the error registry, the CI template's audit list, the
  design mark `obserwator.svg`, the token `--tool-obserwator` and the
  Hydrolog mockup follow; `AGENTS.md` and `docs/ECOSYSTEM_MAP.md` are
  regenerated. The provider IMGW-PIB and dated records keep their names.

- The standard is 1.0: numbers count from `main` (ECO-056). A version of the
  standard exists from its tag on `main` and `develop` carries the next one
  (HUB-6.1); a document's `<n>` increments only past a number released on
  the producer's `main` (AGI-4.1). The drafts called 2.0 and 2.1 are 1.0 in
  `standards/`, `ecosystem.yaml` and `error_registry.json`, tagged
  `std-1.0` with this release; `standards/legacy/v1.0/` is now
  `standards/legacy/shared-2026-01/`, the shared standards of 2026-01-29
  that preceded Nogat.

- The progress note: the stack is merged into `develop` (`ed3b8a0`,
  2026-11-03) and its topic branches deleted except
  `feature/hydrolog-gui-mockup`; Next 7 lists the tools' branches awaiting
  review and release.

- The plan of Archiwista's sets: status of 2026-11-03: A1 to A3 and H1
  done, A4 and A5 wait for acceptance, H2 and S5 postponed until after
  Hydrograf v0.5.0.

- `scripts/gate.sh` follows `standards/ci/gate.sh`: `uv sync --locked`, the
  DEV-7.2 rule set, mypy over `scripts/` and `tests/`, pytest with coverage.
- **Breaking:** `scripts/ecosystem.py` reports failures by the error
  registry (HUB-4.8, ECO-044): exit 7 `data_error` for an invalid registry or
  standard, 3 `not_found` for a missing file, 4 `conflict` for a stale map,
  stale generated tables or incompatible ranges, 2 `validation_error` for a
  wrong call, 1 only for a defect; the last stderr line is the
  `nogat-error/1` document. Migration: scripts that tested for exit 1 test
  for a non-zero exit or read the document.
- Standard 2.1, the draft published as 1.0 (ECO-056), settles the
  contradictions found in its review (ECO-042 to ECO-049 and consistency
  fixes; list in `standards/README.md`). The CI template and Nogat's CI
  check commits of `hotfix/*` pull requests into `main` (DEV-4.5).
- `ecosystem.yaml` and the map: `kartograf-store` and `imgw-store/1` name their
  root markers, and IMGWTools exchanges only `kartograf-store` with Kartograf
  because nested stores are refused by marker file name (DEV-19.12,
  DEV-19.14).
- `ecosystem.yaml` and the map follow the Kartograf and IMGWTools branches of
  the data-output work (ECO-051): plain files beside the store (`--output-dir`),
  `files[]` and the `--check` plan with its plain actions, the default roots and
  `store init`. The catalogs are the published `<tool>-command-list/1` and
  `<tool>-commands/1` (AGI-2.4, HUB-2.5) instead of `kartograf-catalog/1` and
  `imgw-catalog`, in the HUB-2.1 example too; `kartograf-store` is
  `kartograf-store/1`, the schema of its marker (DEV-19.12), as `imgw-store/1`
  is; new ids: `kartograf-result/1`, `kartograf-testing`, `imgw-archives` and
  `imgw-testing` (DEV-10.6). Retman's exchanges with both tools follow.
- `ecosystem.yaml` and the map follow Hydrolog's flood-routing branch
  (`feature/routing-network`): the documents `hydrolog-network/1` (the river
  network read by `route network`) and `hydrolog-hydrograph-csv` (the
  hydrograph table of every `route` command and, one `<id>.csv` per node, of
  `route network --output-dir`), the routing classes of `hydrolog-python-api`
  and the catalog documents `hydrolog-command-list/1` and `hydrolog-commands/1`
  instead of `hydrolog-catalog`; the notes on the IMGWTools and Kartograf files
  name `--output FILE` and `--output-dir`. Retman's planned exchange follows.
- `ecosystem.yaml` and the map follow Hydraulik's branch `feature/sfincs-swmm`:
  the three edges are `optional` (the user's own rasters and rain need none of
  them) with the facts of the code. Kartograf is a program that Hydraulik starts
  with `--output-dir` and `--check`, reading its `commands schema`, envelope and
  plan; IMGWTools and Hydrolog are the extra `rainfall` (`fetch_pmaxtp`, the four
  hietogram classes) or the documents their CLIs print, and `swmm run` and
  `model couple` read the hydrograph tables of `route network`
  (`hydrolog-hydrograph-csv`). The entry lists its `pyproject.toml`, has no
  direct data source (the `osm` access of the proof of concept is gone) and keeps
  the status `research`.
- `ecosystem.yaml`: Hydrograf's `python_manifests` is `backend/pyproject.toml` alone.
  Hydrograf replaced `backend/requirements.txt` with uv and `backend/uv.lock`
  (`a115135`), and `deps` noted the missing file.
- `ecosystem.yaml`: `uses` of Hydrograf's edge to Kartograf names the calls of its
  migration (`download_landcover`, `calculate_hsg`, `hsg_statistics`, `iter_store`,
  `list_segments`) instead of the removed `LandCoverManager` and `HSGCalculator`,
  and drops `Bdot10kProvider`, which only Hydrograf's tests patch.
- The data-output plan: its results hold the state of every
  project's branch on 2026-10-25, the pins of one project on another and the
  integration rule: until it is pushed, a pin names a local commit that
  only one local uv git cache holds, so the producers (IMGWTools,
  Kartograf, Hydrolog) are pushed before the consumers.
- `standards/ADOPTION_PLAN.md`: the data-output table has a state column, and
  a table at the end gives the progress of phases 2 to 4 per project on
  2026-10-25, from each project's progress note and branch; the items that
  wait for a decision are named as such.
- DEV-19.6, DEV-19.10, DEV-19.11 and DEV-19.20: a plain `output_dir` that is,
  or lies in, a store is refused before any request with `details.paths` the
  output directory (a store only below it is reported for each target's
  path); in store mode `--check` lists a root that is a `conflict`
  (`nested_store`, `not_empty`) as one `conflict` action of a successful plan
  and raises `store_unavailable` (`no_marker`) and an unreadable marker
  (`data_error`); both producers do the same.

### Removed

- Dead and duplicated code in `scripts/`: the two Markdown cell escapers of
  `ecosystem.py` and `guide.py` are one, `guide.cell`, which now also escapes
  `<` and `>` in AGENTS.md (no current entry has one; the files are
  unchanged); `load` reads `ecosystem.yaml` through `_read`, so an unreadable
  or non-UTF-8 registry is reported like every other file; `drift` no longer
  repeats the `no tags` case `_state` already gives; `terms.fill` loses its
  `markup` option, which only a test used (GUIs fill the HTML).

### Fixed

- The registry's Obserwator entry after its ADR-017: `obserwator-store/1` is
  the raw root (`<data_dir>/obserwator-raw`, `OBSERWATOR_RAW_ROOT`), and the
  data root and the stored analyses are `obserwator-data/1` and
  `obserwator-analyses/1`, implemented rather than planned; the edges
  Obserwator → Hydrolog (analyses build runs Hydrolog's `commands batch`) and
  Archiwista → Obserwator (its adapter reads the data root) are active.

- A flaky browser test of the admin panel: the section links of the
  navigation were read once, right after signing in, and CI (run of
  `3859a30`) read none; the test now waits for the four links.

- mypy on CI: `tests/unit/test_nogat_logging.py` passed the ASGI app's
  `Awaitable[None]` to `asyncio.run`, which takes a coroutine; the test now
  wraps the call in a coroutine.

- Regulamin 1.0, published in Hydrograf and Hydrolog on 2026-11-13, is
  corrected in place (ECO-068, kit 0.6.2): the
  block `gugik` names „Główny Urząd Geodezji i Kartografii – GUGiK” and
  links GUGiK's conditions of reuse instead of the geoportal's terms; the
  block `esri` is gone (Esri's basemaps need Esri software or an ArcGIS
  subscription) and `scripts/terms.py` refuses it; § 8 ust. 5 names the map
  layers of other providers beside the basemap; „Historia zmian” links the
  template's history on `develop`. `design/README.md` records the version
  and each GUI's blocks.
- GUI kit 0.5.1: „Regulamin” in the app menu and „Regulamin serwisu” in the
  `<nogat-sources>` dialog and in `fillSources()` open in a new tab
  (`target="_blank"`, `rel="noopener"`); they replaced the GUI's own tab,
  which in Hydrolog ended the in-memory session and deleted the uploaded
  files. DEV-15.7 requires it of every regulamin link; browser tests click
  both links and check that the GUI's tab stays.
- Registry: Hydrolog's edge to Kartograf named the HSG rules „Hydrolog
  ADR-025”; they are Kartograf's ADR-025 (Hydrolog's ADR-0025 is the
  structure alone in the schematic). Map regenerated.
- `tests/integration/test_check_commits.py` pins the commit check's settings
  (`GATE_CHECK_AUTHOR=1`, `GATE_AUTHOR_EMAIL`): it inherited CI's
  `GATE_CHECK_AUTHOR=0`, so the author test failed in every CI run since
  2026-11-04.
- Audit the 2026-10-28 project branch heads and manifests in
  the progress note; mark the early adoption and data-output snapshots as
  historical, and record completed `hydrolog.testing`, consumer migrations,
  remaining smoke/documentation work and the still-open integration repeat.
- The progress note reconciles adoption and integration status with the
  recorded 2026-10-25 fixes and pushed consumer pins; removes the stale
  “nothing is pushed” claim and makes the pending integration repeat, F6
  history work and separate-environment requirement explicit.
- `deps` no longer reports conflicts between overlapping ranges such as
  `<3` and `>2.5`.
- `drift` keeps VCS refs containing `/` (`@release/0.8`), labels a project
  without manifests "no manifest", and takes the newest final release tag as
  latest instead of a release candidate sorted after it.
- `drift` reads `[tool.uv.sources]` of a `pyproject.toml`: a `git` source
  with `rev`, `tag` or `branch`, a `path` or a `url` replaces the
  requirement's own pin, as uv installs it, so Hydrograf's commit pins of
  Kartograf, Hydrolog and IMGWTools are no longer shown as ranges that
  exclude the latest tag.
- The progress note: Hydrograf's row of 2026-11-03 names `develop`
  `d62646c`, the `certifi` exception to its freeze and the rebuild; Next 4
  no longer says `feature/visual-identity` is unmerged.
- Requirements files are read as pip reads them: line continuations,
  `--hash` options and `-r` includes.
- A missing or malformed `ecosystem.yaml`, JSON or manifest gives a one-line
  error naming the file instead of a traceback; `deps --installed` notes an
  environment it cannot list.
- `validate` reports a topic document of the standard without its
  "Part of standard X.Y" line.
- `standards/ci/check-commits.sh` rejects AI co-author trailers by the
  trailer name or the e-mail of the tool (Devin and GitHub bot addresses
  included) and no longer rejects people or prose that only mention a tool;
  only git's own `Revert "…"` subjects are exempt (DEV-4.1, DEV-4.3).

[Unreleased]: https://github.com/Daldek/Nogat/compare/v0.14.0...HEAD
[0.14.0]: https://github.com/Daldek/Nogat/compare/v0.13.0...v0.14.0
[0.13.0]: https://github.com/Daldek/Nogat/compare/v0.12.0...v0.13.0
[0.12.0]: https://github.com/Daldek/Nogat/compare/v0.11.0...v0.12.0
[0.11.0]: https://github.com/Daldek/Nogat/compare/v0.10.0...v0.11.0
[0.10.0]: https://github.com/Daldek/Nogat/compare/v0.9.0...v0.10.0
[0.9.0]: https://github.com/Daldek/Nogat/compare/v0.8.0...v0.9.0
[0.8.0]: https://github.com/Daldek/Nogat/compare/v0.7.1...v0.8.0
[0.7.1]: https://github.com/Daldek/Nogat/compare/v0.7.0...v0.7.1
[0.7.0]: https://github.com/Daldek/Nogat/compare/v0.6.0...v0.7.0
[0.6.0]: https://github.com/Daldek/Nogat/compare/v0.5.0...v0.6.0
[0.5.0]: https://github.com/Daldek/Nogat/compare/v0.4.0...v0.5.0
[0.4.0]: https://github.com/Daldek/Nogat/compare/v0.3.0...v0.4.0
[0.3.0]: https://github.com/Daldek/Nogat/compare/v0.2.0...v0.3.0
[0.2.0]: https://github.com/Daldek/Nogat/compare/v0.1.1...v0.2.0
[0.1.1]: https://github.com/Daldek/Nogat/compare/v0.1.0...v0.1.1
[0.1.0]: https://github.com/Daldek/Nogat/releases/tag/v0.1.0
