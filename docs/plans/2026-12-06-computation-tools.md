# Plan: the computation tools — Statystyk, Meteorolog and Oceanolog beside Hydrolog, one shared tool framework, computation versions per command

Status: draft, 2026-12-06. `Approved:` pending (DEV-17.4).

Requirements: HUB-5.2 (producers first), HUB §7, DEV-17.4, DEV-17.5, DEV-3.4, DEV-15.6, DEV-16.1, DEV §20, CMP-2.8, AGI-4.1, ECO-085, ECO-101, REL-1.1, REL-6.6.

## The author's requests (2026-12-06)

> „czy sie da zoptymalizowac przeliczanie tak, zeby moc ograniczyc sie do wybranych analiz lub stacji? nie widze potrzeby przeliczania wszystkiego, nawet tych elementow, gdzie kod sie nie zmienil.”

> „sprawdz mozliwosc dodania obserwacji in-situ z Marine Copernicus. Jestem szczegolnie zainteresowany danymi z boi na Baltyku. […] szczegolnie w ciesninach dunskich.” — „Bardzo zalezy mi szczegolnie na zasoleniu i pradach, ale temperatura i poziom morza tez sa wazne. Gdzie powinny byc wykonywane analizy? Hydrolog czy nowy projekt […]?”

> „Oceanolog bedzie dobra nazwa. Zastanawiam sie czy dla odchudzenia Hydrologa nie powinno sie tez z niego wyciagnac Statystyka i Meteorologa. […] Ewentualnie nad tym wszystkim powinna byc jakas wspolna warstwa obliczeniowa?” — „Napisz plan zbiorczy i dolacz plan wersji obliczen.”

Decided on 2026-12-06 and not part of this plan: the per-analysis carry and `--analyses` of Obserwator's `analyses build` (its ADR-046, `v3.6.0`). This plan replaces the draft `2026-12-06-computation-versions.md` (never merged); its content is part C below.

## Facts (checked 2026-12-06)

### Hydrolog (`develop` `2199720`, 0.11.1 + H1 of the feedback plan)

- 63 catalog commands: `stats` 15, `tc` 7, `route` 7, `meteo` 6, `cn` 4, `uh` 4, `commands` 4, `precip` 3, `soil` 3, `hydrometrics` 2, the rest one each.
- `src/hydrolog/statistics/` is the largest package, about 31,500 lines. It imports only Hydrolog's infrastructure (`_formulas`, `_serialization`, `_warnings`, `_ranges`, `exceptions`, `nogat_formulas`). No hydrological package imports it; only `operations`, `catalog`, `_formulas` and `visualization` do. A cut is technically clean.
- Its modules fall into three domains:
  - **general statistics:** `frequency`, `intervals`, `homogeneity`, `stationarity`, `harmonics`, `seasonality`, `events`, `duration`, `_types`;
  - **meteorology:** `meteo_precipitation`, `meteo_temperature`, `meteo_spi`, `meteo_spells`, `meteo_hydrothermal`, `meteo_snow`, `_climate`;
  - **hydrology:** `characteristic`, `low_flows`, `high_flows`, `baseflow`, `regime`, `signatures`, `volumes`, `_hydrological_year`.
- `high_flows` holds the extreme-value fits that `stats flood-frequency` calls. The fits are general; the hydrological year and the naming are not. Which parts move is the first task of S1.
- The tool framework is about 25,000 lines: `catalog` 16,761 (specs, dispatch, envelope, document, lines, notices), `server` 4,243, `cli` 3,120, `mcp` 1,215. It turns one catalog into CLI, REST, MCP and Python, with one envelope, error registry and formula specs. Kartograf and Obserwator each have their own framework of the same kind.
- `precipitation/` (about 4,000 lines: hyetographs, areal precipitation, PMAXTP) is the input of the design hydrograph. Hydrograf and Hydraulik import it.

### Consumers

- **Obserwator** (`v3.6.0`, 101 analyses) calls Hydrolog's program:
  - `stats` 83 times, of which 71 general: `mann-kendall` 28, `threshold-events` 20, `flood-frequency` 6, `seasonality` 4, `homogeneity` 3, `daily` 3, `monthly` 3, `duration-curve` 2, `harmonics` 2;
  - `stats` 12 times hydrological: `characteristic` 6, `low-flow-sequences` 2, `low-flow`, `regime`, `runoff-volume`, `baseflow`;
  - `meteo` 15 times;
  - `hydrometrics` 3 times.
- Obserwator's registry knows one program, `OBSERWATOR_HYDROLOG_COMMAND`, and stores `hydrolog-result/1` envelopes. Its GUI reads results by their schema names, e.g. `hydrolog-stats-homogeneity/1`.
- **Hydrograf** imports `hydrolog.runoff`, `morphometry`, `precipitation`, `routing`, `time`, `exceptions`, `operations` and `nogat_formulas`, none of `statistics`. Its source was searched outside `.venv`.
- **Hydraulik** imports the hyetograph classes. **Retman** maps phrases to Hydrolog's routes. **Latarnik** passes `hydrolog server` through. **Archiwista** writes hand-offs to Hydrolog's GUI.
- Nogat copies its shared files byte for byte (DEV-15.6: kit, tokens, schemas, `nogat_formulas.py`, `nogat_logging.py`). No member depends on a Nogat package at run time; HUB §7's `nogat` package is planned as an installer of the members (HUB-7.1), not as a library.

### Copernicus Marine, Baltic Sea in situ (`INSITU_BAL_PHYBGCWAV_DISCRETE_MYNRT_013_032`, DOI 10.48670/moi-00032)

- **Access.** Public HTTPS without a login: `https://s3.waw3-1.cloudferro.com/mdl-native-08/native/INSITU_BAL_PHYBGCWAV_DISCRETE_MYNRT_013_032/cmems_obs-ins_bal_phybgcwav_mynrt_na_irr_202311/`. It holds `index_{platform,latest,monthly,history}.txt` (CSV with `#` headers) and NetCDF4-classic files in three collections:
  - `latest/<YYYYMMDD>/`: daily files of the last 30 days;
  - `monthly/<type>/<YYYYMM>/`: from 2020;
  - `history/<type>/`: a platform's whole record in one file, rewritten monthly (`update_interval` P1M).
- **Values.** Each has a QC flag 0–9 (OceanSITES); each file has `data_mode` R, M or D.
- **Platforms.** On 2026-12-06 there were 274 fixed platforms with data in November 2026: 215 tide gauges, 48 moorings, 8 RF, 3 ADCP. 92 of them lie between 9.5–13.2°E and 54.2–57.8°N (Danish straits and western Baltic). Examples:
  - Darsser Schwelle 6600024 (BSH, from 1995): temperature and salinity at 9 depths, oxygen, chlorophyll, turbidity, meteorology; with the wave buoy 6600367 and the ADCP 6600024;
  - 6600379 at 55.0°N 13.15°E (DNV GL, from 2015): waves, temperature, salinity;
  - Drogden: DMI's sea level from 1992 and GEOMETOC's currents, temperature and salinity;
  - Flinten 7 and 16, Landskrona, Helsingborg, Øresund North;
  - currents at the Great Belt Bridge, Spodsbjerg and Gamla Lillebæltsbro;
  - over 60 tide gauges of DMI, DCA, SMHI and the German waterway offices.
- **Poland.** IMGW-PIB's tide gauges Gdańsk, Władysławowo, Ustka and Darłowo (sea level only) and BSH's 6600022 at 54.08°N 14.17°E.
- **Variables.** `SLEV` in m above each station's datum, `TEMP`, `PSAL`, `HCSP`/`HCDT` (current speed and direction), `VHM0` and other wave parameters, `DOX1`, `CHLT`, meteorology. Profiles have a `DEPTH` dimension, e.g. Darss 9 depths, DrogdenCU 12.
- **Licence:** Copernicus Marine Service licence, free.
  - 2.2: use, Value Added Products, Derivative Works and redistribution for any purpose.
  - 2.4: the credit on the page giving access: „Generated using E.U. Copernicus Marine Service Information; <DOI>” for derived products, „E.U. Copernicus Marine Service Information; <DOI>” for redistribution.
  - 2.6: the licensee keeps records of use and propagates that duty.
  - The SLA states the service free of charge until 30 June 2028.
- **Libraries** (PyPI, 2026-12-06): `gsw` 3.6.23 (TEOS-10) BSD-3-Clause; `utide` 0.4.0 MIT; `netCDF4` 1.7.5 MIT; `h5netcdf` 1.8.3 BSD. Obserwator has no NetCDF reader today.
- **Danish straits sample:** `/data/nmt/agent-tmp/cmems/baltic-fixed-active.csv` (243 platforms east of 9°E).

## Design

### A. The family of computation tools

| Tool | Domain | From |
|---|---|---|
| **Statystyk** | general statistics of a series: extreme-value fits and their intervals, trends (Mann–Kendall, Sen), homogeneity, stationarity, harmonics, seasonality, events over a threshold, duration curves, daily and monthly aggregates | `hydrolog.statistics` (general part), `stats` commands that are general |
| **Hydrolog** | hydrology: time of concentration, SCS-CN, unit hydrographs, design hydrograph, routing, networks, morphometry, soils, design precipitation, characteristic levels, low flows, baseflow, regime, volumes, signatures, hydrometrics | what remains |
| **Meteorolog** | climatology of a station: precipitation and temperature indices, SPI, spells, hydrothermal coefficient, snow | `hydrolog.statistics.meteo_*`, `_climate`, the `meteo` commands |
| **Oceanolog** | the sea: TEOS-10 (absolute salinity, density, potential temperature), stratification and halocline from profiles, vector statistics of currents (mean vector, rose, persistence, inflow and outflow periods), Major Baltic Inflows at the Darss Sill and Drogden, sea level on one datum, surges, tide separation, marine heatwaves (Hobday) | new |
| **Hydrogeolog** (reserved, not built in this plan) | groundwater: the Standardized Groundwater Index (SGI), recessions of heads and of springs (Maillet, Meinzer's variability), recharge by water-table fluctuation, barometric efficiency from hourly heads and air pressure, the response of heads to precipitation and evaporation (Pastas, MIT) | new, when its trigger (H-G below) is met |

- Dependencies go one way: Hydrolog, Meteorolog and Oceanolog use Statystyk; Statystyk uses no domain.
- Every tool is profile `tool` (DEV §1) with CLI, MCP, REST, Python and its own error codes from Nogat's registry, and follows the computation standard (CMP).
- Hydrolog keeps its GUI. Its statistics views call Statystyk's library.
- Hydrolog keeps every moved command as a deprecated alias that dispatches to Statystyk or Meteorolog for one minor (ECO-101's pattern), with a `deprecated` notice naming the new program and command.
- **H-G. Hydrogeolog's trigger.** Obserwator holds groundwater data but no groundwater analysis (its registry: 73 hydro, 28 meteo, 0 groundwater). On 2026-12-06 its records are short:
  - PIG-PIB's hourly heads: about 800 points from 2023-07;
  - PIG-PIB's readings: one published month at a time, 1,255 points, kept from 2026-11;
  - the loggers' temperature: from 2026-10-27;
  - ČHMÚ's groundwater datasets: declared, not built on the author's instance.

  Until then O1 gives groundwater series Statystyk's general analyses where the record allows them (seasonality, events below a threshold, duration curves; trends and frequencies only past their minimum years). Hydrogeolog is built when both hold: a record of decades (ČHMÚ's daily groundwater history built, or PIG-PIB's archive obtained), and at least the SGI and the recessions asked for. Its plan then follows this one's pattern (F, C, a registry entry).
- Statystyk's names are neutral where Hydrolog's were not: `stats flood-frequency` becomes `statystyk frequency`. Open question 4.

### F. One tool framework, `nogat-core`

- The framework of Hydrolog (catalog, dispatch, envelope, error registry, lines, notices, formula specs and versions, computation versions of C, CLI, REST with `nogat-server/1` and `nogat-job/1`, MCP) becomes a library in Nogat's repository, published as `nogat-core` (import `nogat_core`). It is not HUB §7's installer `nogat`.
- Each tool declares its catalog and functions; `nogat-core` generates the interfaces. The tool keeps its prefix in every name it publishes (`statystyk-result/1`, `statystyk_` MCP tools, `/api/v1`): AGI's naming does not change.
- This is a run-time dependency, unlike DEV-15.6's copies. An ECO decision records why: four computation tools copying 25,000 lines would mean four fixes per defect. It also amends DEV-15.6 for this one package.
- `nogat-core` follows semver (REL-1.1). A tool pins a compatible range. A release set pins one version for all (REL-6.6).
- Statystyk, Meteorolog and Oceanolog use it from their first version. Hydrolog moves to it with the split. Kartograf and Obserwator move later, each in its own plan, or never if the cost is not worth it.

### C. A computation version per command

- **C1.** Each catalog command of a computation tool has an integer `computation_version`, starting at 1.
  - It is raised whenever the command's result or error for the same input and options can change: a formula, a default, input handling, a dependency's numerics.
  - It is published additively (ECO-085, AGI-4.1) in `commands list`, `commands schema` and every envelope, beside `formula_versions`.
  - A new option whose default keeps today's result needs no bump; a new output field does (a stored result without it differs from a new one).
  - A command moved by A keeps its version.
- **C2.** A reference corpus guards the bump. `tests/reference/` holds, per command, recorded inputs and options and the SHA-256 of the canonical `result`, or of the `error` code and `details`.
  - A changed digest with an unchanged version fails the gate and names the command; a raised version re-records the digests in the same commit.
  - Notices' text and the lines are left out.
  - It lives in `nogat-core`'s test helpers, so every tool has the same check.
- **C3.** A consumer compares the command's version.
  - Obserwator's per-result fingerprint (ADR-046) takes `(program, command, computation_version)` instead of the program's package version wherever the program publishes it.
  - `analyses build --full` recomputes everything.
  - Each stored result keeps the program, its package version and the command's version (CMP-2.8).
- **C4.** CMP-2.9 records C1 and C2 for every project that stores or exports computed results. An ECO decision lets consumers carry results across a producer's releases by the command's version.

### O. Obserwator: several programs, the sea

- **O-a. Several programs.** Each definition of the analyses registry names its program, `hydrolog`, `statystyk`, `meteorolog` or `oceanolog`, configured as `OBSERWATOR_<PROGRAM>_COMMAND`.
  - A server without a program says so per analysis, as it says it today without Hydrolog.
  - The GUI reads each result by its schema and reads the former `hydrolog-*` schema names of stored versions until they are rebuilt.
  - The first build after a definition moves to another program recomputes the definitions that moved. Their result schema changes, so their fingerprints change.
- **O-b. Copernicus Marine (CMEMS), first scope** (the author's priorities):
  - **Area:** every fixed platform of the product (the whole Baltic with the Kattegat; 274 with data in November 2026), the author's decision of 2026-12-06 (question 8).
  - **Variables:** salinity, currents, temperature and sea level; waves where a platform has them.
  - **Collections:** `latest/` for current data and `current read`, `monthly/` for the store. `history/` is used once per platform for the record before 2020; its monthly rewrite is never versioned as a new archive.
  - **Identifiers:** provider `CMEMS`, keys `xx.cmems.*` (P4 of `2026-12-05-obserwator-providers-api.md`), codes `CMEMS-<platform_code>` (ADR-033 erratum).
  - **Platforms in several files.** One station is one platform. Its types are datasets: tide gauge, mooring, ADCP.
  - **Series by depth.** A new series form keeps the `DEPTH` dimension, an additive `obserwator-series/1` layout or a new document, decided in O3's ADR.
  - **Datum.** Each station's datum is in the catalog, and sea level is never compared across datums.
  - **QC.** Flags are mapped to Obserwator's flags. Only 1 and 2 count as values by default.
  - **Lines.** A new DEV §20 line CM with the credit of licence 2.4, its DOI and the record-keeping duty of 2.6.
  - **Borders.** ADR-018's border check of a catalog does not apply to sea platforms; the instance's area gains sea areas.
- **O-c. Oceanolog's analyses** in the registry for CMEMS stations; Statystyk's general ones (frequency of sea level maxima, trends of temperature and salinity) as for any series.

## Steps

| Step | Project, release | Content | Depends on | Check |
|---|---|---|---|---|
| N1 | Nogat, standard 1.8 | ECO decisions (the family A, `nogat-core` F with DEV-15.6 amended, C4), CMP-2.9, DEV §20 line CM, registry entries of Statystyk, Meteorolog and Oceanolog (`status: research`) and of Hydrogeolog (`status: planned`, question 10) and of `nogat-core`, marks and accents | approval | Nogat's gate, `validate` |
| F1 | Nogat `nogat-core` 0.1 | the framework moved out of Hydrolog's `develop`, with its tests, C1's field and C2's corpus helpers; published to PyPI or installed from git (open question 2) | N1 | its gate; Hydrolog's suite green on it (F2) |
| H0 | Hydrolog `0.12.0` | the release of today's `develop` (the feedback plan's H1) as planned, before any move | approval to release | its gate |
| F2 | Hydrolog `0.13.0` | Hydrolog on `nogat-core`; C1 and C2 for its 63 commands | F1, H0 | its gate, the corpus |
| S1 | Statystyk `0.1.0`, new repository | the general statistics cut from Hydrolog with their git history; neutral names; C1/C2 | F1 | its gate; the corpus digests equal Hydrolog's for each moved command |
| M1 | Meteorolog `0.1.0`, new repository | the meteorological statistics, on Statystyk | F1, S1 | as S1 |
| H1 | Hydrolog `0.14.0` | depends on Statystyk and Meteorolog; the moved commands are aliases with `deprecated`; its GUI on Statystyk's library | S1, M1 | its gate; Hydrograf's and Hydraulik's suites unchanged |
| O1 | Obserwator `3.7.0` | O-a, C3 (`--full`), the definitions moved to `statystyk` and `meteorolog` | H1 | its gate; one build: only the moved definitions recomputed |
| O2 | Obserwator `3.7.0` | O-b: provider CMEMS, its datasets and catalog, series by depth, NetCDF reader (`netCDF4` or `h5netcdf`) | N1 (line CM) | its gate; the straits' platforms synced and served |
| X1 | Oceanolog `0.1.0`, new repository | TEOS-10 (`gsw`), stratification and halocline, currents' vector statistics, Major Baltic Inflows, sea level on one datum and surges, tides (`utide`), marine heatwaves | F1, S1 | its gate; TEOS-10 against `gsw`'s check values; MBI against published events (e.g. December 2014) |
| O3 | Obserwator `3.8.0` | O-c: Oceanolog's analyses for CMEMS stations, the GUI's cards for the sea | O1, O2, X1 | its gate; GUI screenshots |
| R1 | Retman, Latarnik | the routes of the new tools | S1, M1, X1 | their gates |
| D | the author's instance | the tools installed, Obserwator's programs configured, CMEMS synced | each release | the deployment's checks |

Order by HUB-5.2: Nogat, `nogat-core`, Statystyk, Meteorolog, Hydrolog, Oceanolog, Obserwator, Retman.

O2 depends only on N1 and can run in parallel with F1 to H1. X1 can start once S1's interfaces are fixed, before S1's release.

## When work can start

- **Now, without approval:** finishing Obserwator `v3.6.0` (gate, release with the author's approval). It does not touch this plan.
- **On the day of approval:** N1, F1 and O2 in parallel, on branches. They touch no released interface.
- **After H0:** F2 and S1. Hydrolog `0.12.0` carries the feedback plan's H1, which Obserwator `v3.6.0`'s parts and short months need. Releasing it first keeps the move apart from new results.
- **After S1:** M1 and X1. **After H1:** O1. O3 last.

## Risks

- **Moved names.** Obserwator, Retman and agents' routes name `hydrolog stats|meteo …`. The aliases keep them working for one minor; Retman and AGENTS.md follow in R1.
- **Run-time coupling to `nogat-core`.** A defect there reaches every tool. Semver ranges, the release set's pin and `nogat-core`'s own gate limit it. Kartograf and Obserwator stay outside until they choose to move.
- **A computation version not raised.** C2 catches only what its inputs exercise, so its inputs must cover each command's branches (CMP §6). A dependency update (NumPy, SciPy) can ask many bumps at once (question 6). `--full` remains.
- **CMEMS.**
  - Free service guaranteed until 2028-06-30.
  - Licence 2.6's record-keeping duty passes to the public instance's users.
  - The datums of sea level differ by country.
  - `history/` files are rewritten monthly.
  - Platforms change institution or code over time (e.g. 1000044 ends 2026-06).

## Open questions

1. **`nogat-core` as a run-time dependency.** *Recommended:* yes, for the computation tools now (F), an ECO decision amending DEV-15.6 for it. *Alternative:* each new tool copies Hydrolog's framework byte for byte with `drift`, as the kit is copied (about 25,000 lines per tool).
2. **How `nogat-core` is distributed.** *Recommended:* PyPI, as members will be (REL-2.1). *Alternative:* a git dependency pinned by tag until the members publish.
3. **Repositories.** *Recommended:* one repository per tool (Statystyk, Meteorolog, Oceanolog), as every member. *Alternative:* one repository with several packages for Statystyk and Meteorolog.
4. **Statystyk's command names.** *Recommended:* neutral (`frequency`, `trend`, `homogeneity`, `harmonics`, `seasonality`, `threshold-events`, `duration-curve`, `aggregate daily|monthly`), Hydrolog's names as aliases for one minor. *Alternative:* Hydrolog's names kept (`flood-frequency`).
5. **Design precipitation.** *Recommended:* stays in Hydrolog (an input of the design hydrograph; Hydrograf and Hydraulik import it). *Alternative:* to Meteorolog.
6. **What a computation version counts** (C2). *Recommended:* the exact canonical result. *Alternative:* a relative tolerance (e.g. 1e-12) for floating values.
7. **A full build anyway** (C3). *Recommended:* none by rule; `--full` when the operator wants it. *Alternative:* a full build with every program's minor.
8. **CMEMS's first area.** Decided by the author, 2026-12-06: „Obserwator na start powinien od razu dostac caly Baltyk.” — every fixed platform of the product (274 with data in November 2026), not only the Danish straits and the Polish coast.
9. **Licence 2.6 on the public instance.** *Recommended:* the regulamin names the duty and the instance keeps its access log of CMEMS files (DEV-15.10 allows no addresses, so a count per file and day). *Alternative:* ask Copernicus Marine's user support what 2.6 requires of a redistributor before O2.
10. **Hydrogeolog.** *Recommended:* reserved (A, H-G): the name in the registry as `planned`, groundwater series on Statystyk's general analyses in O1, the tool built at its trigger. *Alternative:* build it now beside Oceanolog, its first version limited to what about three years of hourly heads allow (seasonality, recessions, barometric efficiency, Pastas' response).

## Results

None yet.
