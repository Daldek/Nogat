# Plan: the computation tools — Statystyk, Meteorolog and Oceanolog beside Hydrolog, one shared tool framework, computation versions per command

Status: approved, 2026-12-06. `Approved:` Fable, 2026-12-06, delegated by the author (session of 2026-12-06: „Otwarte pytania przekaz do modelu Fable. Ruszaj z praca po tym jak Fable odpowie na pytania i zatwierdzi poprawki.”); review `~/workspace/wt/logs/fable-computation-tools.md`.

Requirements: HUB-5.2 (producers first), HUB §7, DEV-17.4, DEV-17.5, DEV-3.4, DEV-15.6, DEV-16.1, DEV §20, CMP-2.8, AGI-4.1, ECO-085, ECO-101, REL-1.1, REL-6.6.

## The author's requests (2026-12-06)

> „czy sie da zoptymalizowac przeliczanie tak, zeby moc ograniczyc sie do wybranych analiz lub stacji? nie widze potrzeby przeliczania wszystkiego, nawet tych elementow, gdzie kod sie nie zmienil.”

> „sprawdz mozliwosc dodania obserwacji in-situ z Marine Copernicus. Jestem szczegolnie zainteresowany danymi z boi na Baltyku. […] szczegolnie w ciesninach dunskich.” — „Bardzo zalezy mi szczegolnie na zasoleniu i pradach, ale temperatura i poziom morza tez sa wazne. Gdzie powinny byc wykonywane analizy? Hydrolog czy nowy projekt […]?”

> „Oceanolog bedzie dobra nazwa. Zastanawiam sie czy dla odchudzenia Hydrologa nie powinno sie tez z niego wyciagnac Statystyka i Meteorologa. […] Ewentualnie nad tym wszystkim powinna byc jakas wspolna warstwa obliczeniowa?” — „Napisz plan zbiorczy i dolacz plan wersji obliczen.”

Decided on 2026-12-06 and not part of this plan: the per-analysis carry and `--analyses` of Obserwator's `analyses build` (its ADR-046, `v3.6.0`). This plan replaces the draft `2026-12-06-computation-versions.md` (never merged); its content is part C below.

### Added by the author on 2026-12-07

> „Dopisz do meteorologa potrzebe dodania analizy sily wiatru i kierunkow. Chce moc generowac wizualizacje rozy wiatrow. Oceanlogo musi miec analogiczne narzedzie do kieurnkow przeplywu, a do tego na pewno musza byc profile glebokosci z temperatura, zasoleniem i gestoscia (dla kazdego miesiaca) oraz analizy kierunkow falowania (czestosc, kierunek oraz parametry fali - nie pamietam jakie sie najczesciej wykorzystuje).”

Part W of the design and the steps M1, X1, O-w and O3 carry it. These are required content of Meteorolog `0.1.0` and Oceanolog `0.1.0`, not later additions.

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
| **Meteorolog** | climatology of a station: precipitation and temperature indices, SPI, spells, hydrothermal coefficient, snow; **wind**: speed statistics and its direction, the wind rose (W1) | `hydrolog.statistics.meteo_*`, `_climate`, the `meteo` commands; wind new |
| **Oceanolog** | the sea: TEOS-10 (absolute salinity, density, potential temperature), stratification and halocline from profiles, **monthly depth profiles of temperature, salinity and density (W3)**, vector statistics of currents (mean vector, **the current rose by depth (W2)**, persistence, inflow and outflow periods), **waves: the wave rose, the joint table of height and period and the wave parameters (W4)**, Major Baltic Inflows at the Darss Sill and Drogden, sea level on one datum, surges, tide separation, marine heatwaves (Hobday) | new |
| **Hydrogeolog** (reserved, not built in this plan) | groundwater: the Standardized Groundwater Index (SGI), recessions of heads and of springs (Maillet, Meinzer's variability), recharge by water-table fluctuation, barometric efficiency from hourly heads and air pressure, the response of heads to precipitation and evaporation (Pastas, MIT) | new, when its trigger (H-G below) is met |

- Dependencies go one way: Hydrolog, Meteorolog and Oceanolog use Statystyk; Statystyk uses no domain.
- Every tool is profile `tool` (DEV §1) with CLI, MCP, REST, Python and its own error codes from Nogat's registry, and follows the computation standard (CMP).
- Hydrolog keeps its GUI. Its statistics views call Statystyk's library.
- Hydrolog keeps every moved command as a deprecated alias that dispatches to Statystyk or Meteorolog through `0.14.x`, with the notice `deprecated` naming the new program and command and `0.15.0`, which removes the aliases and with them Hydrolog's dependency on Meteorolog (question 4; a bounded exception to principle 12 in N1's ECO, ECO-101's form).
- **H-G. Hydrogeolog's trigger.** Obserwator holds groundwater data but no groundwater analysis (its registry: 73 hydro, 28 meteo, 0 groundwater). On 2026-12-06 its records are short:
  - PIG-PIB's hourly heads: about 800 points from 2023-07;
  - PIG-PIB's readings: one published month at a time, 1,255 points, kept from 2026-11;
  - the loggers' temperature: from 2026-10-27;
  - ČHMÚ's groundwater datasets: declared, not built on the author's instance.

  Until then O1 gives groundwater series Statystyk's general analyses where the record allows them (seasonality, events below a threshold, duration curves; trends and frequencies only past their minimum years). Hydrogeolog is built when both hold: a record of decades (ČHMÚ's daily groundwater history built, or PIG-PIB's archive obtained), and at least the SGI and the recessions asked for. Its plan then follows this one's pattern (F, C, a registry entry).
- Statystyk's names are neutral where Hydrolog's were not: `stats flood-frequency` becomes `statystyk series frequency`. Open question 4.

### W. Wind, currents, waves and monthly profiles (the author, 2026-12-07)

- **W1, Meteorolog: wind.** Inputs: an hourly or 10-minute series of speed [m/s] and direction [°, from which the wind blows]; gusts where given. Commands (group and verbs follow AGI-1.6; exact names in M1's ADR):
  - the **wind rose**: the share of time per direction sector (16 by default, 8 or 36 as options) and speed class (default the Beaufort scale, or given bounds), calms (speed below a threshold, default 0.5 m/s) apart; per year, season or month; the result is the table and, with `--output rose.svg`, the drawn rose (the kit's colours and marks, the data's attribution under it);
  - speed statistics: mean, percentiles, the Weibull fit (shape k, scale c) of speeds, the mean power density, the share of hours over thresholds, gust maxima and the gust factor;
  - direction statistics: the prevailing direction, the mean vector (resultant direction and steadiness), per month and season.
  - Sources: IMGW-PIB's synop terms (hourly, O-w), Gdańskie Wody's hourly meteorology and ČHMÚ's 10-minute `now` data (both already stored with `wind_direction`), CMEMS platforms' wind if O-w takes it. IMGW-PIB's daily synop has speed only, so its rose cannot be drawn from it.
- **W2, Oceanolog: the current rose.** W1's rose on currents: direction the current flows to (oceanographic convention, stated in the result), speed classes in m/s (default 0.1 m/s steps), per depth of a profile platform (each ADCP bin or mooring level) and per month; the same table and SVG output. Beside it the vector statistics already in A (mean vector, persistence, inflow and outflow periods through the straits).
- **W3, Oceanolog: monthly depth profiles.** For a profile platform: per calendar month and per year-month, at each depth, temperature, practical and absolute salinity, conservative temperature and density (σ₀ and in-situ, TEOS-10 through `gsw`), with the mean, the median, the 10th and 90th percentiles and the count of hours; the climatological month (all years) and each year's month; drawn with depth on the vertical axis. The halocline and thermocline depth per month come from the same profiles (stratification in A).
- **W4, Oceanolog: waves.** From CMEMS wave buoys (`VHM0` → significant wave height Hm0, `VZMX` → maximum height Hmax, `VTPK` → peak period Tp, `VTM02` → mean zero-crossing period Tm02, `VMDR` → mean direction; peak direction `VPED` and Tm01 where a buoy gives them):
  - the **wave rose**: share of time per direction sector (where the waves come from) and Hm0 class (0.5 m steps by default);
  - the **joint table of Hm0 and Tp** (the scatter diagram used in design and operability), and of Hm0 and direction;
  - the parameters per month, season and year: mean, percentiles and maximum of Hm0, Hmax, Tp and Tm02, the wave power per metre of crest (P = ρg²Hm0²Te/(64π), Te from Tm01 or ≈1.2·Tm02, the choice stated), the duration of storms over an Hm0 threshold (Statystyk's threshold events) and Hm0's return values (Statystyk's frequency);
  - the directional spread and the swell/wind-sea split are left out: the in situ product carries no spectra.
- **Visualisation.** The tools return each rose and profile as data in their result and as an SVG file on request, in the kit's style; Obserwator's GUI draws them from the stored results in O3 (W1 on meteorological stations' cards, W2–W4 on the sea's cards).

### F. One tool framework, `szkarpawa`

- The framework of Hydrolog (catalog, dispatch, envelope, error registry, lines, notices, formula specs and versions, computation versions of C, CLI, REST with `nogat-server/1` and `nogat-job/1`, MCP) becomes a library in its own repository, `Szkarpawa` (the author named it on 2026-12-06, question 1), published as `szkarpawa` (import `szkarpawa`), a member of the registry with a planned edge from each computation tool. It is not HUB §7's installer `nogat`, which is released last (REL-6.6) while `szkarpawa` is released first.
- Each tool declares its catalog and functions; `szkarpawa` generates the interfaces. The tool keeps its prefix in every name it publishes (`statystyk-result/1`, `statystyk_` MCP tools, `/api/v1`): AGI's naming does not change.
- This is a run-time dependency, unlike DEV-15.6's copies. An ECO decision records why: four computation tools copying 25,000 lines would mean four fixes per defect. It also amends DEV-15.6 for this one package.
- `szkarpawa` follows semver (REL-1.1). A tool pins a compatible range. A release set pins one version for all (REL-6.6).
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
  - It lives in `szkarpawa`'s test helpers, so every tool has the same check.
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
  - **Area:** every fixed platform of the product (the whole Baltic with the Kattegat; 274 with data in November 2026), the author's decision of 2026-12-06 (question 8). The catalog takes every fixed platform of `index_platform.txt`, with or without data in November 2026 (a platform that ended, like 1000044, keeps its record). Before the first sync of `monthly/` and `history/`, O2 records in Results the counts (the Facts give one file both 274 and 243 east of 9°E) and the volume from the `Content-Length` of a sample of each collection; the backfill then runs at night, paced, over as many nights as it needs, as the PIG plan's S0 did; `latest/` nightly, at most 274 small files.
  - **Variables:** salinity, currents, temperature and sea level; waves where a platform has them.
  - **Collections:** `latest/` for current data and `current read`, `monthly/` for the store. `history/` is used once per platform for the record before 2020; its monthly rewrite is never versioned as a new archive.
  - **Identifiers:** provider `CMEMS`, keys `xx.cmems.*` (P4 of `2026-12-05-obserwator-providers-api.md`), codes `CMEMS-<platform_code>` (ADR-033 erratum).
  - **Platforms in several files.** One station is one platform. Its types are datasets: tide gauge, mooring, ADCP.
  - **Series by depth.** Single-level values (sea level, temperature, salinity, currents at one level) are ordinary `obserwator-series/1` series, one per platform, variable and level, the level in the key form O2's ADR decides. Profiles (Darss 9 depths, DrogdenCU 12) are a new document, `obserwator-profile/1` [proposed; O2's ADR, ADR-047 if nothing lands first, decides the name], never an additive layout of `obserwator-series/1`, so a reader of that document meets nothing new (ECO-085). O2 checks Archiwista's current adapter against a store holding CMEMS data; if it fails, Archiwista gains step A1 released before D.
  - **Datum.** Each station's datum is in the catalog, and sea level is never compared across datums.
  - **QC.** Flags are mapped to Obserwator's flags. Only 1 and 2 count as values by default.
  - **Lines.** A new DEV §20 line CM: the credit in the form of licence 2.4(a), „Generated using E.U. Copernicus Marine Service Information; https://doi.org/10.48670/moi-00032”, for every row Obserwator serves — Obserwator changes format, so none of it is „redistribution” in the licence's definition („neither format nor data modified”) — and the record-keeping duty of 2.6 (question 9). The licence's text and date are kept with the store's terms, since 8.1 lets the service revise it.
  - **Borders.** ADR-018's border check of a catalog does not apply to sea platforms; the instance's area gains sea areas.
- **O-c. Oceanolog's analyses** in the registry for CMEMS stations; Statystyk's general ones (frequency of sea level maxima, trends of temperature and salinity) as for any series.

## Steps

| Step | Project, release | Content | Depends on | Check |
|---|---|---|---|---|
| N1 | Nogat, standard 1.8 | ECO decisions from ECO-104 (the family A with Hydrogeolog's name reserved, `szkarpawa` F with DEV-15.6 amended, C4, the deprecated aliases of H1 as a bounded exception to principle 12), CMP-2.9, `computation_version` added to `result-1`, `command-list-1` and `commands-1` (additive, AGI-4.1), DEV §20 line CM, registry entries of Statystyk, Meteorolog and Oceanolog (`status: research`) and of `szkarpawa`, marks and accents of the three tools | approval | Nogat's gate, `validate` |
| F1 | `szkarpawa` `0.1.0`, own repository (question 1) | the framework copied from Hydrolog's `develop` `2199720` with its tests (Hydrolog's own copy goes in F2), C1's field and C2's corpus helpers; a git dependency pinned by tag (question 2) | N1 to merge and tag; may start on a branch on the day of approval | its gate; Hydrolog's catalog loads on it in a smoke test (the suite is F2's check) |
| H0 | Hydrolog `0.12.0` | the release of today's `develop` (the feedback plan's H1) as planned, before any move | approval to release | its gate |
| F2 | Hydrolog `0.13.0` | Hydrolog on `szkarpawa`; its own framework removed; `hydrolog.exceptions`, `operations`, `nogat_formulas` and every module Hydrograf and Hydraulik import stay importable under their names; C1 and C2 for its 63 commands | F1, H0 | its gate, the corpus; Hydrograf's and Hydraulik's suites green against it |
| S1 | Statystyk `0.1.0`, new repository | the general statistics cut from Hydrolog `0.12.0` with their git history; neutral names (question 4); C1/C2 | F1, H0 | its gate; on the corpus inputs it shares with F2, its results equal Hydrolog `0.12.0`'s for each moved command |
| M1 | Meteorolog `0.1.0`, new repository | the meteorological statistics, on Statystyk; the wind (W1), its rose as data and as an SVG file | F1, S1 | as S1; the rose against a hand-counted fixture (sectors, classes, calms); speeds of a known Weibull sample give its parameters within tolerance |
| H1 | Hydrolog `0.14.0` | depends on Statystyk and Meteorolog; the moved commands are aliases with `deprecated` through `0.14.x`, removed in `0.15.0`, which also ends the dependency on Meteorolog; its GUI on Statystyk's library | F2, S1, M1 | its gate; Hydrograf's and Hydraulik's suites unchanged; they re-pin in the next release set (REL-5.3), no code change |
| O1 | Obserwator `3.7.0` (or `3.8.0`, see below) | O-a, C3 (`--full`), the 86 definitions moved to `statystyk` and `meteorolog`; its ADR says whether the first build translates the stored fingerprints of the 15 that stay or recomputes them | H1 | its gate; the first build recomputes the moved definitions and what the ADR says of the rest, the second build computes nothing |
| O2 | Obserwator `3.7.0` (or `3.8.0`, see below) | O-b: provider CMEMS, its datasets and catalog, series and profiles (O2's ADR, ADR-047 if nothing lands first), NetCDF reader (`netCDF4` or `h5netcdf`), the sizing of question 8's area in Results before the backfill | N1 (line CM) to merge; may start on a branch on the day of approval | its gate; every fixed platform of the product in the catalog, the Danish straits' platforms synced and served first; Archiwista's current adapter scans a store with CMEMS data without failing |
| X1 | Oceanolog `0.1.0`, new repository | TEOS-10 (`gsw`), stratification and halocline, monthly depth profiles of T, S and density (W3), currents' vector statistics and the current rose by depth (W2), waves (W4), Major Baltic Inflows, sea level on one datum and surges, tides (`utide`), marine heatwaves | F1, S1 | its gate; TEOS-10 against `gsw`'s check values; MBI against published events (e.g. December 2014); the roses with W1's fixture rules; W4's parameters on a CMEMS wave buoy month against the file's own values |
| O-w | Obserwator, the minor after O2 | the series W1 and W4 need: an hourly IMGW-PIB synop series from `pl.imgw.meteo_synop_terms` (wind speed, direction, gusts; no parser reads it today) and CMEMS's `WSPD`/`WDIR` where a platform has them, if O3 shows them; its ADR | O2 | its gate; a synop station's month equals the terms file's rows |
| O3 | Obserwator, the minor after O1 and O-w | O-c: Oceanolog's analyses for CMEMS stations (W2–W4 among them), Meteorolog's wind rose on the meteorological stations' cards, the GUI's cards for the sea with the roses and the monthly profiles drawn by the kit's charts | O1, O2, O-w, X1, M1 | its gate; GUI screenshots of a wind rose, a current rose, a wave rose and a monthly profile |
| R1 | Retman, Latarnik | the routes of the new tools | S1, M1, X1 | their gates |
| D | the author's instance | the tools installed, Obserwator's programs configured, CMEMS synced | each release | the deployment's checks |

Order by HUB-5.2: Nogat (N1), `szkarpawa` (F1), Hydrolog `0.12.0` (H0) and `0.13.0` (F2), Statystyk (S1), Meteorolog (M1), Hydrolog `0.14.0` (H1), Oceanolog (X1), Obserwator (O1, O2, O3), Retman and Latarnik (R1); Hydrograf and Hydraulik re-pin Hydrolog in the release set and change no code. Archiwista reads Obserwator's store (ECO-085): O2 adds nothing to `obserwator-series/1`, and if its check of Archiwista's adapter fails, Archiwista gains a step A1 released before D.

O2 depends only on N1 and runs in parallel with F1 to H1; O1 and O2 share `3.7.0` only if both are ready at once — otherwise the one ready first takes `3.7.0`, the other `3.8.0`, and O3 `3.9.0`. X1 can start once S1's interfaces are fixed, before S1's release; it lands after S1's tag.

## When work can start

- **Now, without approval:** finishing Obserwator `v3.6.0` (gate, release with the author's approval). It does not touch this plan.
- **On the day of approval:** N1, F1 and O2 in parallel, on branches (DEV-17.4's line is this plan's status line). They touch no released interface. F1 copies the framework and removes nothing from Hydrolog; it merges and tags after N1's ECO. O2 merges after N1's line CM and after `v3.6.0` is on `develop`; its backfill of `monthly/` and `history/` onto the shared store waits for the sizing in Results and Archiwista's check. Every merge, release and deployment keeps the author's approval.
- **After H0:** F2 and S1. Hydrolog `0.12.0` carries the feedback plan's H1, which Obserwator `v3.6.0`'s parts and short months need. Releasing it first keeps the move apart from new results.
- **After S1:** M1 and X1. **After O2:** O-w (it needs no new tool). **After H1:** O1. O3 last.

## Risks

- **Moved names.** Obserwator, Retman and agents' routes name `hydrolog stats|meteo …`. The aliases keep them working for one minor; Retman and AGENTS.md follow in R1.
- **Run-time coupling to `szkarpawa`.** A defect there reaches every tool. Semver ranges, the release set's pin and `szkarpawa`'s own gate limit it. Kartograf and Obserwator stay outside until they choose to move.
- **A computation version not raised.** C2 catches only what its inputs exercise, so its inputs must cover each command's branches (CMP §6). A dependency update (NumPy, SciPy) can ask many bumps at once (question 6). `--full` remains.
- **CMEMS.**
  - Free service guaranteed until 2028-06-30.
  - Licence 2.6's record-keeping duty passes to the public instance's users.
  - The datums of sea level differ by country.
  - `history/` files are rewritten monthly.
  - Platforms change institution or code over time (e.g. 1000044 ends 2026-06).

## Open questions

1. **`szkarpawa` as a run-time dependency.** Decided (Fable, 2026-12-06): yes, for the computation tools (F), an ECO decision amending DEV-15.6 for this one package — four copies of 25,000 lines would be four fixes per defect, and `drift` was made for files nobody edits, not for a framework every tool extends. `szkarpawa` has its own repository, `Szkarpawa` (the author named it on 2026-12-06: a library that is never a tool of its own takes the name of a distributary of the Vistula delta, as Nogat does; ECO-106), not a package inside Nogat's: REL-1.1 gives a repository one version source and one `vX.Y.Z` tag line, and REL-6.6 releases `nogat` last while a producer every tool depends on is released first. Kartograf and Obserwator stay on their own frameworks until their own plans.
2. **How `szkarpawa` is distributed.** Decided (Fable, 2026-12-06): a git dependency pinned by tag (REL-5.1, as HUB-7.2 already does for members), until the author decides the members publish to PyPI; `szkarpawa` then goes first, having no dependency on any member. Only the pin changes in the tools.
3. **Repositories.** Decided (Fable, 2026-12-06): one repository per tool (Statystyk, Meteorolog, Oceanolog), as every member: the registry, the routes, REL-2.1 and REL-6.6 work per repository, and Meteorolog's releases must not wait for Statystyk's nor the reverse.
4. **Statystyk's command names.** Decided (Fable, 2026-12-06): neutral (`frequency`, `trend`, `homogeneity`, `harmonics`, `seasonality`, `threshold-events`, `duration-curve`, `aggregate daily|monthly`; `mann-kendall` becomes `trend` with the method as an option only if its default keeps today's result, C1 — otherwise `mann-kendall` stays a command). Amended (Fable, 2026-12-07, under the author's delegation): a command is `<group> <verb>` (AGI-1.6, AGI-3.1, Szkarpawa 0.1.0), so the analyses take the group `series` — `series frequency`, `series trend` (`--method mann_kendall`, its default and only method, the result unchanged), `series homogeneity`, `series harmonics`, `series seasonality`, `series threshold-events`, `series duration-curve` — and `aggregate daily|monthly` keeps its group; REST `/api/v1/<group>/<verb>`, operation_id `statystyk_<group>_<verb>`, corpus `<group>/<verb>.json`, result schemas `statystyk-<group>-<verb>/1`. One real group and no invented verbs keep the paths predictable; the alternative (each word a group with a verb such as `fit` or `test`) was not taken. Statystyk itself carries no alias: a new tool has no past. The aliases live in Hydrolog: `hydrolog stats <old>` and `hydrolog meteo <old>` dispatch to the new program through `0.14.x` with the notice `{"level": "warning", "code": "deprecated"}` naming program, command and `0.15.0`, which removes them; `commands list`, MCP's tool list and OpenAPI show them no more (ECO-101's form). N1's ECO records this as a bounded exception to principle 12, since ECO-101's covers only its own names.
5. **Design precipitation.** Decided (Fable, 2026-12-06): stays in Hydrolog. `precipitation/` is the input of the design hydrograph, Hydrograf and Hydraulik import it, and Meteorolog describes a station's climate, not a design storm. A dependency Meteorolog → Hydrolog is not opened (A: dependencies go one way).
6. **What a computation version counts** (C2). Decided (Fable, 2026-12-06): the exact canonical result. The corpus stores the canonical `result` itself beside its digest, so a failing gate shows what changed and by how much. One bounded case: a dependency update (NumPy, SciPy, `gsw`) whose only differences are floating values within a relative 1e-12 re-records the corpus without a bump, in a commit that names the dependency and the largest difference; the gate prints that figure and nothing else decides it. A difference above it, or in any other field, is a bump. **Amended (Fable, 2026-12-07, under the author's delegation)** after S1 found that a corpus recorded on the author's machine does not reproduce on GitHub's runners with the same NumPy and SciPy (18 of 96 cases within 1e-12; five `series frequency` MLE and least-squares fits at relative 2e-8): the digest identifies the recording and is not compared; non-float values must be identical; floats pass when |a−b| ≤ bound · max(1, |a|, |b|), the bound 1e-12, or 1e-6 for a case whose record carries `iterative: <reason naming the optimizer>`, set by the recording author, per case and never per command, reviewed with the recorded result (the path really iterates; closed-form siblings stay unflagged). Adding or removing a flag is a corpus change, not a bump. The comparison must pass on every machine with the pinned dependencies, CI included; a value outside its bound is a change, never „a different CPU”. Any deliberate change to a flagged case's optimizer, start, tolerances or method is a bump however small the result moves. Szkarpawa `0.3.0` carries the rule.
7. **A full build anyway** (C3). Decided (Fable, 2026-12-06): none by rule; `--full` when the operator wants it (about 5 h on production, 2026-12-06). A program's minor says nothing a command's version does not; `analyses build --check` (ADR-046) shows the count before any night's build.
8. **CMEMS's first area.** Decided by the author, 2026-12-06: „Obserwator na start powinien od razu dostac caly Baltyk.” — every fixed platform of the product (274 with data in November 2026), not only the Danish straits and the Polish coast.
9. **Licence 2.6 on the public instance.** Decided (Fable, 2026-12-06): both, and neither blocks O2. The instance's records of use are (a) the sync's own version records — which CMEMS files it took, when, their digests — and (b) a count per CMEMS dataset and day of the series, files and analyses served, kept as the instance's statistics, with no address and apart from the 14-day access log (DEV-15.10). The regulamin's data section names the duty for users who take the data further, in the words of 2.6 („maintain records to document and trace use”), beside the credit of 2.4(a) — form (a) for everything Obserwator serves, since Obserwator changes format and the licence's „redistribution” is „neither format nor data modified”. The question to Copernicus Marine's user support (what records a public service is expected to keep) is sent when O2 starts; the answer goes to Results and amends (b) if it asks more. The regulamin's version is the kit's business (REL-1.4).
10. **Hydrogeolog.** Decided (Fable, 2026-12-06): reserved (A, H-G), the tool built at its trigger; groundwater series get Statystyk's general analyses in O1 where the record allows. The name is reserved in N1's ECO decision, not in the registry: a registry row needs a repository and a plan, and I cannot verify that `validate` knows a status `planned`. A tool of three analyses over three years of heads would be a release with nothing to compare against.

## Results

- **N1** (2026-12-06), branch `feat/n1-computation-tools`, not merged: `41f93da` ECO-104 (Copernicus Marine as a source, DEV §20 line CM at order 9, DEV-20.14, the regulamin block `cmems` inside kit 1.5.0 and regulamin 1.1); `a911119` ECO-105 (the family, Hydrogeolog's name reserved), ECO-106 (Szkarpawa, DEV-15.6 amended), ECO-107 (C4), ECO-108 (Hydrolog's aliases through 0.14.x), CMP-2.9, `computation_version` in `result-1`, `command-list-1` and `commands-1`, registry entries of Statystyk, Meteorolog, Oceanolog and Szkarpawa (`status: research`), four marks and accents. Nogat's gate: 1,430 passed. Open for the author: whether the kit's `cmems` block makes kit 1.5.1 if Obserwator `v3.6.0` ships kit 1.5.0 first (REL-1.4). Decided by Fable for the author on 2026-12-06 (decision 7): kit `1.5.0` keeps its number, not being released, and Obserwator's `v3.6.0` copies it with the block; the regulamin, 1.1 being released since `v0.4.0`, becomes 1.2 for the block.
- **F1** (2026-12-06), `~/workspace/Szkarpawa` `develop` `87fd2f9`, local, `0.1.0.dev0`, not tagged: Hydrolog `2199720`'s framework made generic over a `Tool` (CLI, MCP, REST with `nogat-server/1` and `nogat-job/1`), `computation_version` (C1), `szkarpawa.testing.corpus` (C2), `szkarpawa.testing.formulas`, `plan_json_schema(tool)`. Gate: 2,243 passed, coverage 94.89 % (the two verbatim Nogat copies left out of coverage; to confirm). Smoke on a scratch copy of Hydrolog's `src/hydrolog`: 63 commands load with `computation_version` 1; `tc kirpich` through the CLI and `uh scs` through REST valid against `result-1`; the corpus fails on Kirpich ×1.01 naming the command (largest relative difference 0.0099) and reports ×(1+4e-15) as the bounded case.
  - **For F2:** Hydrolog deletes its framework copy (about 25,000 lines: `catalog/{spec,dispatch,envelope,document,lines}.py`, the framework part of `notices.py`, `groups/{config,meta,_output}.py`, `operations/{meta,config,_outputs}.py`, `cli/`, `mcp/`, `server/`, `agent_guide.py`, `_atomic`, `_progress`, `_serialization`, `_formula_versions`, `_settings`, `_errors`, the generic parts of `_formulas`, `_ranges`, `_warnings`, `_attribution`, `nogat_formulas.py`, `schemas/nogat/`) and declares `hydrolog/tool.py` (16 domain groups, `NOTICES` extending `FRAMEWORK_NOTICES`, 53 formula modules, its provider lines as `Tool.attribution`, the admin key, its guide, renderers and MCP text). `hydrolog.exceptions`, `operations` and `nogat_formulas` stay importable; its warnings subclass `SzkarpawaWarning`. Behaviour that differs from `2199720`: `config show` lists the tool's API key before the admin key; `format_command` writes a former option name as the current one; batch progress counts calls; a page's failed start cleans up.
  - **Tagged** (2026-12-07), `https://github.com/Daldek/Szkarpawa`, approved by the author on 2026-12-07 (the repository created for the tag and F2/S1): `v0.1.0` (tag object `6aa7783`) on `main` `5ea248a`, the merge of `chore/release-0.1.0` (`d26fba5`, off `develop` `41c7adb`), back-merged into `develop` (`c73ebb2`); the copied Nogat files equal Nogat `develop` `1d3340e` (the three agent schemas of N1's merge `f4f7657`). The coverage omission of the two verbatim Nogat modules is confirmed by Fable's decision 6 of 2026-12-06 (`fable-pending-2026-12-06.md`): the `omit` entry names both files and the decision, and the contract tests check both copies' SHA-256. Gate on `chore/release-0.1.0` as a user unit: 2,243 passed, 13 skipped, coverage 94.89 %. Then `v0.2.0` (tag object `a31b4b6`) on `main` `31aebd0`, the merge of `chore/release-0.2.0` (`f4da5ec`), back-merged into `develop` (`0c2cb07`): the command line's render hooks F2 asked for to keep Hydrolog 0.12.0's human output (`Tool.interval_estimates`, `Tool.result_view`, `Rendered(lines, title=False)`, a renderer's `None`), new API, so a minor by REL-1.1 (the coordinator's decision of 2026-12-07); gate 2,254 passed, coverage 94.93 %. F2 and S1 pin `v0.2.0`. CI (`ci.yml`) on `main` and `develop` at both tags: run `success`; `gate` on Ubuntu and macOS, Python 3.12 and 3.15, and `dependency audit` green; Windows (both Pythons, not blocking, ECO-097) fails 5 tests: three `test_page.py` comparisons of served files with CRLF line ends from the checkout, `test_to_json_is_strict_utf8_json` and `test_written_files_are_relative_to_the_case`, where the corpus writes `$CASE\out.txt` (a path separator in the canonical form, so a corpus recorded on Windows would differ from Linux's). The registry entry of Szkarpawa already names the repository and has no version, so it is unchanged.
  - **`v0.3.0`** (2026-12-07), tag object `8ee7a7c` on `main` `cfb403f`, the merge of `chore/release-0.3.0` (`5f0e7be`, off `develop` `2bdf379`), back-merged into `develop` (`b15a919`): the corpus rule Fable decided for the author on 2026-12-07 (question 6 amended): a case holds when its non-float values are identical and every pair of floats has `|a - b| <= bound * max(1, |a|, |b|)`, the bound 1e-12, or 1e-6 for a case whose record carries `"iterative": "<reason naming the optimizer>"`, set per case by its recording author (`load` refuses a blank or non-string reason and a flag on the command; `record` keeps a flag and sets none); the stored digest identifies the recording and is not compared; the failing finding `within_bound` is gone. A minor by Fable's decision. Gate on `chore/release-0.3.0`: 2,274 passed, 13 skipped, coverage 94.96 %. CI on `main` and `develop`: run `success`, Ubuntu, macOS and the audit green, Windows the same 5 failures. F2 and S1 pin `v0.3.0` and flag their iterative cases.
- **Question 8's sizing** (O2, 2026-12-06, from the S3 listing and HEAD requests): `index_platform.txt` lists 1,328 platforms, 433 of them fixed (TG 240, MO 175, RF 14, AD 4), all in O2's catalog; 276 have data in `monthly/202611` (245 east of 9°E, 31 west: North Sea and German Bight). The Facts' 274 is the whole product; 243 is `baltic-fixed-active.csv`, filtered east of 9°E from `index_history.txt`. Volumes: `monthly/` 19,330 files, 1.763 GB (2020-01 to 2026-11, about 0.25 GB a year); `history/` 436 files, 0.732 GB (353 with records before 2020, back to 1860); `latest/` about 14.7 MB a day. The backfill is about 2.5 GB.
- **O2** (2026-12-06), Obserwator `feature/cmems` `82b1804` (from `a396318`), not merged: provider CMEMS (ADR-047), the kind `sea`, the catalog of the 433 fixed platforms, the NetCDF reader (extra `cmems`), hourly series, `obserwator-profile/1` and `profiles read` (44 commands), `current read` from `latest/`, line CM, records of use of licence 2.6 (every file a server writes from CMEMS data counts as a file), the sea's platforms off the GUI's map until O3. Gate: 5,499 passed. Smoke in fresh roots: DrogdenCU's salinity profile (1, 5, 11 m), Drogden's sea level from the store and live, each with CM. The question to Copernicus Marine's support is drafted, not sent. Archiwista's check fails once a store holds profiles (`DATA_TREES` lacks `profiles` and `catchments`), so step **A1** in Archiwista is needed before it re-pins Obserwator to O2's release; without profiles it passes.
