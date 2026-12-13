# Plan: Obserwator's „Zgłoś uwagę” reports #9 to #18 into the next releases

Status: approved 2026-12-05 by the author's answers to the open questions: 1, 2, 3, 5, 7 and 8 as recommended; 4 without R4; 6 not now. A1 done the same day.

Requirements: HUB-5.2, DEV-17.4, DEV-17.5 and DEV-3.4 (each project in its own session and branch), DEV-17.2 (decisions as ADRs), DEV-3.3 (approvals), REL-2.4 (a patch as a hotfix), DEV §19 (DEV-19.21), DEV §20 (CSV attribution). Also Obserwator ADR-012, ADR-013, ADR-016 (Hydrolog computes, Obserwator shows), ADR-022 (the joined daily meteo record) and ADR-027.

## The reports

Read on 2026-12-05 from `~/.local/share/nogat/obserwator/feedback.jsonl`, which `obserwator gui serve` of `app-351` (v3.5.1, :8060, obserwator-test) writes. Nothing was marked or deleted.

| # | Date | Read | Text (short) | State |
|---|---|---|---|---|
| 9 | 2026-11-23 | no | Zoom, pan and reset on the charts of every app | the plan [`2026-11-24-unified-charts.md`](2026-11-24-unified-charts.md) |
| 11 | 2026-11-23 | no | Obserwator as a QGIS plugin | the plan [`2026-11-24-qgis-plugin.md`](2026-11-24-qgis-plugin.md) (Goniec, Obserwator `v3.6.0`) |
| 12 | 2026-11-23 | no | Download single stations or packages as an archive (zip, tar.gz); are packages built ahead or on request? | open, R3 |
| 13 | 2026-11-24 | yes | Interval estimation beside point estimation | done in Obserwator `v3.4.0` (ADR-038) |
| 14 | 2026-11-24 | no | „Po pobraniu dane nie działają.” | closed as a user error ([`2026-12-02-english-identifiers.md`](2026-12-02-english-identifiers.md)) |
| 15 | 2026-11-24 | no | An advanced view of mean precipitation sums and runoff, perhaps isometric | open, R6 |
| 16 | 2026-11-24 | no | „Pomiary bieżące”: a kind of station cannot be hidden | open, R1 |
| 17 | 2026-11-24 | no | PMAXTP: the stations vanish from the map, the person may not know what to do; an instruction or a view of PMAXTP as on IMGW-PIB's site | open, R4 |
| 18 | 2026-12-05 | no | Snow and half-year maxima of the Kaczawa and the Bóbr: four defects, four suggestions | F1 to F5, R2, R5, R7 |
| 19 | 2026-12-05 | no | The API for more providers and countries: a neutral `current read` (the group `current` is IMGW-PIB's only, `cz.chmu.hydro_now` and `meteo_now` are outside it), a versioned variables file `obserwator-variables/1`, an opaque station code with the provider's prefix or WIGOS, a dataset key without a country (`eu.`/`xx.`) | outside this plan: plan [`2026-12-05-obserwator-providers-api.md`](2026-12-05-obserwator-providers-api.md) (public contracts of `/api/v1`, MCP and the store schemas; DEV-17.4, HUB-5.2) |

## Facts (checked 2026-12-05)

Obserwator `develop` `a4a02db` (v3.5.1 and two documents), Hydrolog `develop` `1f386a3`, the data root `~/data/obserwator-310/data` (series versions `imgw_meteo_climate_daily/2026-09-15_d7f495bb`, `imgw_meteo_precip_daily/2026-09-15_1c4e047e`, `imgw_meteo_synop_daily/2026-11-10_b11f7874`, analyses `pl.imgw/2026-11-29_c0224175`) and the raw root `/mnt/magazyn/agent-tmp/obserwator`.

### F1. The snow analysis drops a station's climate series when its precipitation series has fresh snow (#18.1, #18.2)

- The analysis `snow` has two variants (`store/analysis_registry.py:1197-1213`): the first needs `snow_cover` and `fresh_snow`, the second `snow_cover` alone. `_plan` (`store/analyses.py:649-668`) takes the first variant that some dataset satisfies. For the record it takes the first such dataset, then the later datasets of `_METEO_JOINED` that also satisfy the variant.
- Only `pl.imgw.meteo_precip_daily` has `fresh_snow`; the climate and synoptic sets do not. So at a station whose precipitation series has both variables, the first variant is planned on that series alone, and the station's earlier synoptic or climate snow cover is never read.
- Karpacz 250150220: climate `snow_cover` 1961-01-01 to 2014-12-31 (19,262 values), precipitation 2015-01-01 to 2023-02-28 (1,758). The stored analysis has 2015 to 2023. Jakuszyce 250150170: climate 1994 to 2014 (7,660), precipitation 2015 to 2025-09 (2,983).
- 73 stations are affected: an earlier climate snow series is dropped at 72 of them, an earlier synoptic one at 1. Examples: 249190350 (climate 1961–2019, precipitation 2020–2025) and 249200470 (1961–2022, 2022–2025).
- Jelenia Góra 350150500 is not in the precipitation set. The first variant fails there and the second joins synoptic (1966–) with climate (1961–1965). That is why it looks right.
- #18.2 follows from this. „Sezony” of every section is bound to the record years of the analysis's inputs (`YearRange`, `gui/web/src/sections/common.js:299-307`; `recordYears`, `sections/meteo/util.js`). At Karpacz those years are 2015 to 2023, so 1961 disables „Przelicz”. The button gives no reason.

### F2. Days missing from an IMGW-PIB precipitation file are taken as unknown snow (#18.1: „0 sezonów”, „bez dość pomiarów”)

- IMGW-PIB's `o_d_<MM>_<YYYY>.csv` has no row for some days of a station. Karpacz in October 2016 has no rows for the 17th, 20th, 23rd and 27th.
- `parse_meteo_precip_daily` (`_parsing/meteo.py:221-231`, docstring `:456-458`) gives an absent day in a month with the station's rows `P = 0.0` flagged `no_phenomenon`, but leaves `snow_cover` and `fresh_snow` `missing`.
- Hydrolog then counts a winter only when every month from October to May has enough days (WMO-No. 1203; `hydrolog/statistics/meteo_snow.py`), so whole winters drop out. At Karpacz in 2016/17, 71 of 243 days are `missing`, 105 `no_phenomenon` and 67 have a value. At Jakuszyce every winter from 2014/15 to 2023/24 has 25 to 114 missing days.
- The files themselves show what an absent row means. Five winter months were checked, December 2016, January and February 2017, January and February 2021: 94,453 rows, 48,247 of them with snow cover above 0. They hold 3,996 absent days whose day before and day after both have rows. Only 2 of those days have snow cover above 0 on both sides.
- So an absent row is a day without precipitation and without snow cover, as the parser already assumes for `P`. Older files carry no snow readings at all: January 2006 and January 2010 have none above 0. The rule therefore holds only for a month in which the station's rows carry snow readings.

### F3. Legnica's gaps are in the source (#18.4)

- Legnica 351160415 is in the synoptic set (`snow_cover` 1966–2026) and in the climate set (1961–1965 only). It has no precipitation series, so there is nothing to join.
- The synoptic file marks its snow cover with status 8 („brak pomiaru”):
  - every day of October to May in 2015/16 and 2016/17 (`s_d_415_2015.csv`, `s_d_415_2016.csv`; e.g. 2016-01-10 to 2016-01-12, while P has values);
  - about a third of the days from 2020/21 on (e.g. 2021-10-02 and 2021-10-03; 88 to 98 days a winter).
- Obserwator follows the status, which is correct. The answer to #18.4 is the source. The GUI can show it better (R5).

### F4. Jelenia Góra's winter 2006/07 is complete and plausible (#18.3)

- Every day from October to May has a reading (no `missing`), and the stored analysis has `complete: true`, `cover_days: 14`, `max_depth_cm: 38` on 2007-01-25.
- The 14 days are 11-02 to 11-04, 12-29 to 12-30, 01-24 to 01-30 and 03-21 to 03-22.
- The 38 cm follows 17.3 mm at −4.0 °C on 2007-01-24, then decreases to 33, 27, 30, 10 and 7 cm and melts by 2007-01-31 at +4.3 °C.
- No defect. The answer to #18.3 is these readings.

### F5. „Przelicz” disabled without a reason (#18.2)

`YearRange` disables its button when a year lies outside `first`–`last` and says nothing. The fix is a short line naming the record's years when that happens. It touches every section with years, GUI only.

## What exists for the requests

- **R1 (#16).** The station list has the switch „Rodzaj stacji” (`gui/web/src/list.js:43-61`, `filters.kind`). „Pomiary bieżące” (`gui/web/src/current.js`) has no such switch. GUI only, small.
- **R2 (#18.8).** No section table has its own CSV. The station's series and its stored analyses are offered whole in „Pobierz” (`sections/download.js`, `api/downloads/{code}`). A table's CSV must carry the columns `attribution` and `terms_notice` (ADR-012, DEV §20). Its name comes from `_file_names` (DEV-19.21), which the page reads from `api/downloads/{code}`. GUI and private API, small.
- **R3 (#12).** „Pobierz” serves each series and each analysis file separately. Each is built from the data root on request; nothing is packed ahead. A station's ZIP (its files with `ATTRIBUTION.txt`) is a new route of the private API, medium. Packages of many stations, e.g. a dataset or an area, are a larger question: they mean size limits and possibly REST.
- **R4 (#17).** The view already says what to do (`pmaxtp.form.hint`, `pmaxtp/form.js:63`; `pmaxtp.result.empty`, `pmaxtp/result.js:113`), but in the panel, not on the map, and the stations' layer is hidden.
  - IMGW-PIB's map is a raster that its API does not serve: Obserwator gets one cell per request (PROGRESS „Native PMAXTP grid”).
  - So „a view as IMGW-PIB's” would mean asking every cell of Poland, hundreds of thousands of cells of about 0.01°, against the point API. Not proposed.
- **R5 (#18.4, #18.3).** The snow table lists incomplete winters as text („bez dość pomiarów”) without saying which months fall short. Hydrolog's `SnowYear` gives `complete` only, not the days missing per month.
- **R6 (#15).** Monthly means, sums and climate stripes exist; a 3D or isometric chart does not, and Nogat's chart module (`nogat-chart.js`) draws 2D only. The request names no statistic, period or reading.
- **R7 (#18.5, #18.6).**
  - `characteristic.Q` and `characteristic.H` already hold each year's winter, summer and annual minimum, mean and maximum (`years[].winter|summer|annual`). The trends read only `/annual/{statistic}` (`_trend`, `analysis_registry.py:963-972`). Trends of the half-years are therefore registry entries and section rows over Hydrolog's existing `stats mann-kendall`, Obserwator only.
  - `homogeneity.Q` runs Hydrolog's `stats homogeneity` on the annual maxima. The command also takes `values` and `years`, so the winter and summer maxima can be tested the same way.
  - Mann–Whitney and Kolmogorov–Smirnov already compare the two parts at `split_year`. Their counts, means and medians are not in `hydrolog-stats-homogeneity/1` (`HomogeneityResult`, `hydrolog/statistics/homogeneity.py:849-880`).
  - The snow analysis takes `first_year` and `last_year`, so two periods are two computations on request. Its summary has `mean_cover_days` and `mean_max_depth_cm`, no medians.
- **R8 (#18.7).** No source in the stores marks a gauge downstream of a reservoir. CAMELS-PL's nine attribute files (`_camels.py:230-243`) have no such field. [INFERENCE] IMGW-PIB's catalogs have none either (not every field checked). A list kept by the operator would be a new kind of data: a plan of its own.

## Proposal

| Step | Project, release | Content |
|---|---|---|
| O1 | Obserwator `v3.5.2`, a hotfix from `main` (question 1) | F1 (question 2), F2 (question 3), F5; an erratum of ADR-022 and of the parser's rule; tests: Karpacz-like and Jelenia-Góra-like fixtures for `_plan`, a precipitation file with absent days in a month with and without snow readings |
| D1 | the author's instance, after O1 | `series build --dataset pl.imgw.meteo_precip_daily` (the changed rule), then `analyses build` of `snow` for IMGW-PIB, each `--check` first, with a rollback note as in earlier deployments |
| H1 | Hydrolog `0.12.0`, the `v0.8.0` round (question 5) | `stats homogeneity`: each part's `n`, mean and median in `hydrolog-stats-homogeneity/1` (optional fields); `meteo snow`: each winter's months that fail the completeness rule (an optional field of `SnowYear`), which R5 shows (the coordinator's addition of 2026-12-05: the rule is Hydrolog's, so the months it rejects come from Hydrolog) |
| O2 | Obserwator `v3.6.0`, beside Goniec's O1 and the PIG-PIB logger table's GUI step (question 4) | R1, R2, R5 and R7, each on its own topic branch from `develop`; every new id, key and anchor in English ([`2026-12-02-english-identifiers.md`](2026-12-02-english-identifiers.md)) |
| A1 | the admin panel, after the answers | done 2026-12-05: #9, #11 and #14 marked read (`PATCH api/admin/feedback/{id}`, 200 each; #13 already was); unread now #12, #15, #16, #17, #18. Each other report is marked once its step is released |

Producers first: H1 before O2's display of the parts' medians (R7) and of the short months (R5). O2's other items do not wait for H1.

## Open questions

1. **When the snow fixes ship.** *Recommended:* `v3.5.2` now. They are defects of data shown today at 73 stations and of every precipitation station's winters. No interface changes, and the deployment rebuilds one series and the snow analyses. *Alternative:* with `v3.6.0` in the `v0.8.0` round.
2. **F1, the joined record of a station with climate and precipitation series.** *Recommended:* join every dataset of `_METEO_JOINED` that holds `snow_cover`, in its order. Fresh snow then counts where the precipitation series gives it, and the section says over which winters its means are taken. *Alternative:* fall back to the variant without fresh snow whenever that gives a longer record, which drops fresh snow at those 73 stations.
3. **F2, absent days of a precipitation file.** *Recommended:* in a month in which the station's rows carry a snow reading (a value or status 9), an absent day gets `snow_cover` and `fresh_snow` 0.0 flagged `no_phenomenon`, as `P` already does. In other months they stay `missing`. *Alternative:* keep `missing` and let Hydrolog's completeness rule decide, which leaves most precipitation stations' winters out.
4. **What `v3.6.0` takes** (several): R1 the kind switch in „Pomiary bieżące”; R2 a CSV of the snow table and of the half-year table (and of the other section tables); R4 the stations faded under the PMAXTP view with the hint on the map; R5 the incomplete winters with their short months; R7 trends and homogeneity of the winter and summer half-years, and two periods of snow side by side (means). *Recommended:* all five.
5. **The parts' medians (#18.5).** *Recommended:* H1 in Hydrolog `0.12.0`, shown by Obserwator once released. *Alternative:* no medians; the two-sample tests' p-values only.
6. **R3 (#12).** *Recommended:* a station's ZIP in „Pobierz” (its series files and `ATTRIBUTION.txt`, built on request, private API) in `v3.6.0`; packages of many stations not now. *Alternative:* later, with REST.
7. **R6 (#15) and R8 (#18.7).** *Recommended:* not in these releases. R6 waits for the author to name the statistics and the reading. R8 waits for a plan of a curated list of influenced gauges (source, format, who keeps it).
8. **The admin panel.** *Recommended:* mark #9, #11 and #14 read now, the others when their step is released.

### The author's answers (2026-12-05)

1. `v3.5.2` now. 2. Join every dataset with snow cover. 3. 0 cm, `no_phenomenon`. 4. R1, R2, R5, R7; not R4. 5. H1 in Hydrolog `0.12.0`. 6. Not chosen for `v3.6.0`: R3 waits. 7. Both deferred. 8. Marked now.

## Results

2026-12-05, first on topic branches; then, with the author's approval of four steps („Zatwierdzam 4 kroki.”), O1 released and deployed, H1 merged into Hydrolog's `develop` and the plans merged into Nogat's `develop` (below).

- **O1, Obserwator `hotfix/snow-series`** (off `v3.5.1`): `1493c98` F2, `700da2b` F1, `8ad504b` F5, `69ef9b3` docs. Two decisions of the coordinator while it was built:
  - F2 is applied per variable. Snow cover gets 0 where the month's rows read snow cover; fresh snow gets 0 where they read fresh snow. 12 precipitation posts read snow cover and never fresh snow (e.g. Sosnowiec-Juliusz 250190580), and a shared rule would have invented their fresh snow.
  - `AnalysisInput.partial` changes the registry digest, so D1's `analyses build` is a full one. A precipitation series records `extra.method` 2 in its sidecar, so `series build --check` reports the 3.5.1 series `outdated` although no archive changed.
  - The planner over the deployment's real series indexes changes `snow` at exactly 73 of 5,561 stations and nothing else.
  - On request through the GUI's private API, 1961–2023 on the data root of 2026-12-05, 3.5.1 against the branch:
    - Karpacz 250150220: 0 complete winters → 50.
    - Jakuszyce 250150170: 1 → 21.
    - Jelenia Góra 350150500: 65 and 65, unchanged.
  - Parsing Karpacz's raw files of 2016/17: 71 missing days → 0.
- **H1, Hydrolog `feature/homogeneity-parts-snow-months`** (off `develop` `72bab46`): `daf5dca` the parts, `6222f8f` `short_months`, `b0c0041` docs (ADR-0079), `b14b77d` the GUI's tiles of `stats homogeneity` kept as before.
- **O2, Obserwator `integration/3.6.0-feedback`** (off `develop` `a4a02db`), with O1 merged in:
  - R1: `feature/current-kind-filter` `c249139`.
  - R5: `feature/snow-short-months` `780a309`.
  - R2: `feature/table-csv` `0299fe2`, `c34daad`, `2c7373d`. The CSV is written by a new `POST api/files/table/{code}` of the private API (ADR-013 erratum).
  - R7: `feature/half-year-tests` `a6bc80a`, `6717c95`, `c60395c`, with 14 new analyses.
  - `7fbd3fe`: the CSV of the tables R7 added.
  - The registry grows to 101 analyses. One full `analyses build` after 3.6.0 covers both digest changes.
- **Gates (2026-12-05):** each ran as a user unit with `TMPDIR` on `/data`, in a directory without the setgid bit.
  - Obserwator `hotfix/snow-series`: GATE OK, 4914 passed. The first run had 2 failures from the setgid bit of `/data/nmt` (a new directory `0o2700`, not `0o700`), not from the code; the two tests pass in a directory without it.
  - Obserwator `integration/3.6.0-feedback`: GATE OK (2408 s).
  - Hydrolog `feature/homogeneity-parts-snow-months`: GATE OK, 19403 passed.
- **Released (2026-12-05):** Obserwator `v3.5.2`, the release commit `4592fa3` on `hotfix/snow-series`, merged into `main` (`78830a1`), tagged `v3.5.2` and merged back into `develop` (`f3bcf68`). Hydrolog `feature/homogeneity-parts-snow-months` merged into `develop` (`2199720`); its version stays `0.11.1` until `0.12.0`. Nogat's three plans and kit 1.5.0 merged into `develop` (`a63189b`).
- **D1 (2026-12-05):** `v3.5.2` as the parallel install `app-352`, the six user units switched at 22:48:46; rollback in `~/data/deploy-2026-12-05-obserwator/ROLLBACK.md`.
  - `series build --dataset pl.imgw.meteo_precip_daily`, after a `--check` that reported it `outdated`: 22:49–22:59, exit 0, 1,653 stations, the version `2026-09-15_34856839` beside `2026-09-15_1c4e047e`. REST and the GUI read it without a restart.
  - On request on production, 1961–2023, Hydrolog `0.10.0`: Karpacz 58 complete winters (5 incomplete), Jakuszyce 29 from 1994 (1 incomplete), Jelenia Góra 62 (1 incomplete). The branch's 50, 21 and 65 above were not counted the same way: 65 complete winters do not fit in 1961–2023's 63; the stored Jelenia Góra has 65 over 1961–2027. Not traced further.
  - The full `analyses build` (`--check`: IMGW-PIB 3,240 and ČHMÚ 2,321 stations computed, 0 carried forward) ran as the transient user unit `obserwator-analyses-2026-12-06`, timed after the night run and the weekly backup: 2026-12-06 08:15–13:07, exit 0. It wrote `pl.imgw/2026-12-06_6bae95b3` (83,247 results ok, 1,457 failed) and `cz.chmu/2026-12-06_ae271518` (66,785 ok, 1,126 failed); the build of 2026-11-29 had 83,248 and 1,456 for IMGW-PIB and the same for ČHMÚ.
  - Stored `snow` on the new version: Karpacz 250150220 58 complete winters 1961–2023 (was 0), Jakuszyce 250150170 31 over 1994–2026 (was 1), Jelenia Góra 350150500 65 over 1961–2027 (unchanged).
  - The one result changed for the worse: `snow` of Sukowice 250180380 now fails with Hydrolog's `data_error` `negative_value`. Its climate series, joined by F1, holds a snow cover of -1 cm on 1969-08-01, as IMGW-PIB's `k_d_1969.csv` gives it (empty status). One other station, 249220080, failed the same way before (-16 cm). Obserwator passes negative snow cover through unchanged.
