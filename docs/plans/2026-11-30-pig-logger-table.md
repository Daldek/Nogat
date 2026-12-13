# Plan: PIG-PIB's logger table (`mwp_auto` table 1) in Obserwator, the groundwater temperature as an hourly series

Approved: 2026-11-30, the author (in session: „akceptuję wg rekomendacji”)

Status: approved 2026-11-30 (the author), every open question as recommended; O1 to O4 for Obserwator `v3.5.0`, on its `integration/3.5.0` and topic branches; N1 done on 2026-11-30 (Nogat `feat/round-0.7.0`, merged once `v3.5.0` is tagged; Results); A1, S1 and D1 open. Facts checked on 2026-11-30 against S0's staging (`/mnt/magazyn/agent-tmp/obserwator-staging/pig/`, the table-1 answers of the runs `2026-11-27T204702Z`, `2026-11-28T061601Z`, `2026-11-29T061500Z` and `2026-11-30T061501Z`: 1,851 pages, 1,848,282 rows), against three live requests the same day (`~/data/tmp/pig-logger-probe-2026-11-30/`: the table's statistics and description, and its rows stored from 15:00 UTC that day, with `manifest.jsonl`), and against Obserwator `develop` `f893785` (3.4.1, whose release is under way). It follows [`2026-11-24-pig-groundwater.md`](2026-11-24-pig-groundwater.md) (the PIG plan): its open question 6 as amended on 2026-11-27 leaves Obserwator's harvest, dataset and import of this table to „the next patch's or a small plan's”. This is that plan. No code before the `Approved:` line (DEV-17.4).

Requirements: HUB-5.2, DEV-17.4, DEV-17.5 and DEV-3.4 (each project in its own session and branch), DEV-17.2, DEV-17.6 and ECO-073, DEV-18.5, DEV §19 (DEV-19.21), DEV §20 (DEV-20.5, DEV-20.7, DEV-20.8, DEV-20.13), DEV-15.14, ECO-084, ECO-085, ECO-092, REL-1.1. Also Obserwator ADR-030, ADR-031 and ADR-035 (W3, W8 to W11, W15, D4, D7, D8, D11 to D13 and its erratum of 2026-11-30 for issue #9), and the PIG plan's S0.

## The author's request (2026-11-27)

> „dodaj do przechwytywania”

S0 has captured the table daily since that evening (part `mwp_auto-1-appended`). Obserwator has no dataset for it, and `store import --staging` leaves these answers out. Nogat's [PROGRESS](../PROGRESS.md) (item 16) gives the table to Obserwator's next release.

## Goal

1. Obserwator keeps every row of `mwp_auto` table 1 as it came: the raw water temperature and both pressures. It uses the same watermark harvest and capture as table 2, so no row is lost once the source's one-month window drops it.
2. Obserwator takes in S0's staging of the table, from 2026-11-27 on.
3. The water temperature becomes an hourly series of the tier `operational`, served by the CLI, the library and REST. The GUI comes in a later step.

## Facts (checked 2026-11-30)

### The table

- **The layer:** `hydrogeologia/mwp_auto/MapServer/1`, „MWP - dane pomiarowe bez walidacji (temperatura, ciśnienie)”, a `Table`.
  - `maxRecordCount` 1000; `supportsStatistics` true.
  - `dateFieldsTimeReference`: „Central European Standard Time”, `respectsDaylightSaving` true, as table 2's.
  - No description and no `timeInfo` (`layer.json` of the probe).
- **Fields** (identical in all 1,851 pages):

  | Field | Type | Holds |
  |---|---|---|
  | `pomiar_id` | Double | an integer equal to `OBJECTID` in every row |
  | `pa_lokacja_id` | Integer | the logger's location; one per point |
  | `mwp_otwor_id` | Integer | the point's `ID` of `mwp` layer 0 (alias „Nr punktu MWP”) |
  | `nazwa_punktu` | String(60) | e.g. „II.1144.1 Rybojedzk”; one per point |
  | `dzien`, `miesiac`, `rok` | SmallInteger | the stored day |
  | `czas_pomiaru` | Date | the stored time, returned as an epoch |
  | `pomiar_nazwa` | String(50) | „Temperature”, „Air Pressure” or „Pressure1” |
  | `wartosc_pomiaru` | Double | the value |
  | `jednostka` | String(50) | „°C” (`Temperature`) or „bar” (both pressures) |
  | `OBJECTID` | OID | grows with the load |

- **No row lacks a field:** no field is null in any row, and no `mwp_otwor_id` is 0. So this table has no rows without their point's id, unlike table 2's 9,469 rows under `PSH_MONITORING_ID` 0 (Obserwator issue #9).

### Quantities and values

| `pomiar_nazwa` | Rows | Points | Range | Notes |
|---|---|---|---|---|
| `Temperature` [°C] | 603,982 | 777 | −2.481 to 27.708; 0.1 % 6.63, median 10.03, 99.9 % 19.40 | point medians 6.63 to 20.93. 22 points vary by less than 0.01 °C in the month, 7 of them not at all. The resolution is 0.00024 °C or 0.01 °C, by logger |
| `Air Pressure` [bar] | 622,169 | 801 | 0.9031 to 1.0550 | — |
| `Pressure1` [bar] | 622,131 | 801 | −0.0848 to 4.3008, plus 646 rows of `999999999` | the sentinel at 4 points, 613 rows of it at point 2410 |

- **Points without a temperature:** 24 points have no `Temperature` rows.
- **`Pressure1` means different things at different points:**
  - At 15 points, all among those 24, it is about 0 bar: the median of `Pressure1 − Air Pressure` is below −0.5 bar. [INFERENCE: a sensor that measures against the air, not absolutely.]
  - At 3 points (8349, 9049, 8409), the median of `Pressure1 − Air Pressure` is within 0.02 bar, so the logger is not under water. Point 8349's „water temperature” runs from −2.48 to 27.71 °C.
- **Table 2 is derived from table 1's pressures:**
  - Where both tables hold the same hour (table 2's rows captured since 2026-11-27), table 2's depth is `a − k·(Pressure1 − Air Pressure)`. The median `k` is 10.21 m/bar (10th to 90th percentile 9.94 to 10.32), and |r| > 0.99 at 535 of 691 points.
  - The hourly changes align best at no shift (125 of the 125 points tested).
  - So both pressures are the inputs of a quantity Obserwator already stores. The temperature exists nowhere else in it.

### Points

- **Identity:** 801 `mwp_otwor_id`s, each with one `pa_lokacja_id` and one name.
- **Against `mwp` layer 0:** 798 are among its 3,505 points. The three that are not, 9553, 9554 and 10930, are the points #4's warning already names for table 2.
- **Against `mwp_auto` layer 0:** 598 are among its 626 points. 203 points with a logger are missing from it, and 28 of its points have no table-1 rows. ADR-035 D8 takes `hydrogeology.automatic` from that layer.
- **Against table 2:** its run of 2026-11-30 holds 721 points, 719 of them in table 1.

### Time

- **The service converts the stored time as it does table 2's (the PIG plan's W9):**
  - In all 1,848,282 rows, `rok`/`miesiac`/`dzien` equal the Europe/Warsaw wall date of the returned epoch, and the UTC date in only 1,770,361.
  - A clause on the stored time selects by the stored time: `czas_pomiaru >= TIMESTAMP '2026-11-30 15:00:00'` returned rows from Warsaw wall time 15:00:00 to 15:30:01.
  - Statistics give stored times unconverted.
- **The stored time is UTC:**
  - The PIG plan's Facts showed it with table 1's own `Air Pressure` against IMGW-PIB's UTC SYNOP hours.
  - It holds again through table 2: table 2's depth follows table 1's pressures at no shift, and both tables carry the same stamps.
  - The probe of 2026-11-30 16:24 UTC found no row stored after 15:30:01.
- **Off-hour stamps:**
  - 90.1 % of rows are stamped in minute 0, mostly `hh:00:00` to `hh:00:05`.
  - 9.9 % are stamped in other minutes: 80 points log off the hour. Point 9312 logs at `hh:21:22`, plus an `hh:00:01` row every six hours.
  - Table 2 carries the same stamps at those points (9312: 62 rows at `:21:22` and 10 at `:00:01`), and its hours are floored (W9).
- **Hours:**
  - Floored to the hour, 5,473 pairs of rows share a point, quantity and hour, at 29 points. 14 of those points have about 400 pairs each. 1,799 pairs hold equal values.
  - No two rows share a point, quantity and epoch, within a load or across the three loads, so no revision was seen.
  - A point logs about hourly: the median is 23.6 stamps a point-day.
- **Summer time:** no transition falls in the data. On the next summer-time start (2027-03-28), the stored 01:00 and 02:00 will come back as one epoch, as table 2's did. S0 asks the stored hour 02 by a clause of its own for table 2 only (its `TIME` field), not for table 1.

### Loading and the window

- **The window:** the table holds the stored days from 31 days back to the current one.
  - On 2026-11-27 its first row was stored 2026-10-27 00:00.
  - At 16:24 UTC on 2026-11-30 it held 1,737,775 rows, `OBJECTID` 315,673,081 to 319,267,056, stored from 2026-10-30 00:00:00 to 2026-11-30 15:30:01.
  - Of the rows S0 captured, 168,155 (stored 2026-10-27 to 2026-10-29) are no longer at the source. The staging is their only copy.
- **Contents change without notice:** on 2026-11-24, the PIG plan found the table stale, 2026-08-25 to 2026-09-25 at 785 points. By 2026-11-27 it was current.
- **Appended by `OBJECTID`, late rows included:** a row loaded late gets a higher `OBJECTID`, as the 2026-11-27 amendment found. The `OBJECTID`s are unique across the staging, and each run continued from the last one's watermark:

  | Run | Rows | `OBJECTID` | Stored | Stored ≥ 3 days before the run |
  |---|---|---|---|---|
  | `2026-11-27T204702Z` (the window) | 1,736,369 in 1,737 pages | 315,326,851–318,925,691 | 2026-10-27 00:00 – 2026-11-27 16:00:01 | — |
  | `2026-11-28T061601Z` | 0 | — | — | — |
  | `2026-11-29T061500Z` | 56,620 in 57 pages | 318,925,694–319,039,148 | 2026-11-10 03:00 – 2026-11-28 16:00:01 | 6,236 |
  | `2026-11-30T061501Z` | 55,293 in 56 pages | 319,039,151–319,151,203 | 2026-11-19 12:00 – 2026-11-29 15:05:27 | 5,569 |

- **When it is loaded:** in the daytime. No row arrived between 21:57 UTC on 2026-11-27 and 06:17 UTC on 2026-11-28, and rows stored up to 15:30 were in the table at 16:24 UTC on 2026-11-30. [INFERENCE: one or a few loads a day.] A full day holds about 56,000 rows: 2026-11-01 holds 56,007, against 801 points × 3 quantities × 24 hours = 57,672.
- **Size:**
  - Plain JSON is about 0.28 MB a page, 15.5 MB a day, and 518 MB for the staging so far. `du` reports 81 MB on the NAS.
  - Gzip shrinks it about 17-fold: about 0.9 MB a day, or 0.33 GB a year, in Obserwator's container of answers.

## Where it starts (Obserwator `develop` `f893785`, 3.4.1)

- **The capture of `mwp_auto`:**
  - `pl.pig.groundwater_operational` is one capture dataset whose source address is the whole service, `server_dir` `mwp_auto/MapServer` (`datasets.py`).
  - Its harvest asks layer 0, table 2's count, table 2's rows after the watermark and table 2's stored hour 02 (`PigAdapter.harvest_requests`, `harvest_answer`; `_AUTO_ROWS = "2"`).
  - The watermark is `extra.capture.watermark` of the newest capture (`_harvested_mark`, ADR-035 D4).
- **The import:** `store import --staging` matches an answer to the first source whose address prefixes it (`store/staging.py`, `_match`).
  - A table-1 answer therefore matches `pl.pig.groundwater_operational`. `harvest_answer` refuses it, so it is left out and counted in the notice `staging_left_out`.
  - The import of 2026-11-27 on production ran before S0 took table 1.
- **The hourly series:** `pl.pig.groundwater_subdaily` (W8) is built by month (`store/subdaily.py`), with the notices `hour_revised`, `hour_unresolved`, `hour_future` (D7), `point_without_id` (the erratum of 2026-11-30, #9) and #4's warning of points missing from the points layers.
  - The night builds the months from the first day of the rows the harvest stored (the erratum of 2026-11-27 to W11 and D13).
  - On 2026-11-30 the night built the PIG-PIB hourly series of 823 stations (41 months) in 47 min, at a peak of 5.4 GB (Nogat [PROGRESS](../PROGRESS.md) item 19).
- **The water temperature elsewhere:** the variable `T` [degC] is ČHMÚ's groundwater temperature (`_GROUNDWATER_VARIABLES`) and IMGW-PIB's and ČHMÚ's water temperature in their hydro datasets.
- **The GUI:**
  - `_session_datasets` (`gui/_app.py`) serves every series dataset of a served provider, except a private source's and E-OBS's without `e_obs`. „Dane” offers a station's datasets in its switch (`sections/dane.js`). A new series of PIG-PIB's points would therefore appear there without a GUI step.
  - PIG-PIB has no stored analyses (ADR-035 D12).
  - The water-temperature analyses of a hydro station (`sections/hydro/temperature.js`: the annual harmonics, the days at or above 15, 20 and 25 °C and below 1 °C, each year's maximum) read daily series of years.
- **The night job:** `WATERMARKED` in `deploy/obserwator-jobs.sh` is one triple: `pl.pig.groundwater_operational 02:45 pl.pig.groundwater_subdaily`. IMGW-PIB's harvest follows until 05:00.

## Design

### Decisions proposed

| ID | Decision | Rejected alternative |
|---|---|---|
| L1 | **Scope: the water temperature becomes a series; both pressures stay raw.**<br>• Every row of the table is captured and kept as it came, the pressures included, and served as raw versions (W13).<br>• Only `Temperature` becomes a series. | Series of `Air Pressure` and `Pressure1` too. They are the inputs of table 2's depth, which Obserwator already holds (Facts: `k` 10.21 m/bar). `Pressure1` also measures different things at different points: about 0 bar at 15 points, the air at 3. No consumer has asked for them. (Open question 1.) |
| L2 | **Two new datasets** (the table below):<br>• the capture `pl.pig.groundwater_logger`, slug `pig_groundwater_logger`;<br>• the hourly series `pl.pig.groundwater_logger_subdaily`, slug `pig_groundwater_logger_subdaily`, variable `T` [degC] only.<br>Both are named by their source, the loggers, not by the quantity, so a later variable needs no new name. | Table 1's answers in `pl.pig.groundwater_operational`: one capture would then hold two tables with separate `OBJECTID` ranges (60 million against 315 million) and need two watermarks in its sidecar (D4). Its nights would also differ from the bytes of the existing captures.<br>`T` added to `pl.pig.groundwater_subdaily`: that would change an existing dataset's variables and inputs and rebuild every month from 2015, over two inputs of different spans (table 2 from 2026-01 with older stray rows, table 1 from 2026-10-27). (Open question 2.) |
| L3 | **Tier, publication and lines:**<br>• Both datasets are `operational`: DEV-20.8 already names `mwp_auto` „without validation”. They are `public` by default (CC BY 4.0), as W10.<br>• W, WP and RW (DEV-20.13), P8's notice and the regulamin's block `pig` stay unchanged.<br>• The info text (DEV-15.14) and the dataset note say what `T` is: „temperatura wody mierzona czujnikiem rejestratora, bez walidacji; gdy rejestrator nie jest zanurzony, to temperatura powietrza w otworze”. | `verified`: PIG-PIB calls the table „bez walidacji”. |
| L4 | **The harvest, by watermark, as W9:**<br>• the table's count (`returnCountOnly`, `where` `1=1`);<br>• every row after the watermark: `where=OBJECTID > <last>`, `orderByFields=OBJECTID`, 1,000 a page, each page from the last `OBJECTID` of the one before, until a page is short;<br>• on a summer-time start day among the new rows, the stored hour 02 by a clause on `czas_pomiaru` (`czas_pomiaru >= TIMESTAMP '<day> 02:00:00' AND czas_pomiaru < TIMESTAMP '<day> 03:00:00'`).<br>The watermark is the last `OBJECTID` of the newest `pl.pig.groundwater_logger` capture, or 0 without one: the whole window, about 1,740 pages. The day's answers are one capture of the run's UTC day (`country_day`, ADR-030 D3 erratum). A count smaller than the rows captured is `rows_removed`, as for table 2: the window drops old rows every day, so the notice compares the count with the rows of the window's days only [proposed; the ADR decides]. No layer 0: table 2's capture and `mwp` layer 0 hold the points. | Harvesting by stored day: late rows arrive up to 19 days after their day (Facts), and the window drops a day after 31. |
| L5 | **The night:**<br>• `WATERMARKED` becomes a list (`deploy/obserwator-jobs.sh`, D13): table 2 until 02:40, then table 1 until 02:45. IMGW-PIB still starts at 02:45.<br>• Each harvest builds its hourly series for the months of the rows it stored.<br>• Pacing: at least 5 s between requests within the deadline. About 56 pages a night take about 5 min.<br>• A night that stops at the deadline leaves the rest to the next night, which continues from the watermark. | A timer of its own: the units in `deploy/systemd/` stay unchanged (ECO-084). The 06:45 telemetry run: it is not a harvest, and table 2's machinery already does this one's work. |
| L6 | **The import of S0's staging** (W15, D11):<br>• `store import --staging` takes the table-1 answers to `pl.pig.groundwater_logger`'s capture of the run's UTC day: the count, the rows after a watermark, the stored hour 02.<br>• The source matched to an answer is the longest address that prefixes it, so `mwp_auto/MapServer/1` goes before `mwp_auto/MapServer`.<br>• The runs already imported write nothing new except their table-1 answers. A second import is `unchanged`.<br>• `--check` plans it. | Leaving S0's capture out: its first run holds rows the source no longer has (168,155 rows of 2026-10-27 to 2026-10-29). |
| L7 | **The hourly series `pl.pig.groundwater_logger_subdaily`** (ADR-031), built from `pl.pig.groundwater_logger`:<br>• one version per month, slot `series:pl.pig.groundwater_logger_subdaily:<YYYY-MM>`; first year 2026; one tier, `operational`.<br>• **Rows:** `pomiar_nazwa` „Temperature” with `jednostka` „°C” is `T`, as stored. The pressures are left out by L1, without a notice.<br>• **Refused:** a quantity or unit the parser does not know, a value of `999999999` and a stored date (`rok`/`miesiac`/`dzien`) that differs from the stored time's. Each such row leaves the series with a notice [proposed codes: `quantity_unknown`, `value_sentinel`, `date_mismatch`]. No row of the staging meets the first or the third; `999999999` occurs only in `Pressure1` so far.<br>• **Time:** as W9. The epoch's Europe/Warsaw wall time is read as UTC and floored to the hour. The pair of a summer-time start day is resolved by the stored-hour-02 page, or else left out (`hour_unresolved`).<br>• **Same hour:** rows of one point and hour count once when equal; otherwise the later `OBJECTID` wins (`hour_revised`). That is table 2's rule, so the depth and the temperature of an hour come from the same rows.<br>• **Future times:** a time after its answer's is `hour_future` (D7).<br>• **Points:** the code is `mwp_otwor_id`. A missing one, or one ≤ 0, stays in the capture and leaves the series (`point_without_id`, the #9 rule). A point missing from the points layers keeps its rows and is named in #4's warning.<br>• **Rebuilds:** a month is rebuilt whenever a capture brings rows of it, however late. | Rounding `T` to 0.01 °C: a resolution of 0.00024 °C at some loggers would be lost.<br>A plausibility filter, e.g. dropping rows where the logger reads no water column: that is a validation the source does not make, so it would not be „as stored” (open question 8). |
| L8 | **Served at first by the CLI, the library and REST:**<br>• `series read\|export` of `pl.pig.groundwater_logger_subdaily` (CSV, JSON, Parquet; e.g. `obserwator_series_pl.pig.groundwater_logger_subdaily_6495.csv`, DEV-19.21) with W, WP and RW (DEV-20.5);<br>• `/api/v1` as any series;<br>• the capture through `datasets files\|download` and Archiwista as any raw version.<br>The GUI's session leaves the series out until the GUI step (`_session_datasets`), so „Dane” does not offer it yet. | The GUI now: the panel's „Dane” would offer it as a third dataset of a point, and a point card or analyses would need their own design. A month of raw values supports no threshold analysis of the hydro kind, whose figures need years of daily series. (Open question 3.) |
| L9 | **The catalog is unchanged:** `hydrogeology.automatic` stays D8's, from `mwp_auto` layer 0. The 203 points with a logger but no row in layer 0 are an item of the intake note. | `automatic` from table 1's points: a second definition of one flag. |
| L10 | **S0 for table 1 until the release has caught up:** S0 keeps its part `mwp_auto-1-appended` until D1 has imported every run and the night has captured a whole calendar month of table 1. The PIG plan's retirement rule, applied to this part. | Stopping S0's part at the release: one failed night would then be a loss at the source within 31 days. |

### Datasets

| Dataset | Source | Tier | `time_unit` | `archive_scope` | One version holds | Built into |
|---|---|---|---|---|---|---|
| `pl.pig.groundwater_logger` | `mwp_auto` table 1 | operational | `hour` | `country_day` | the night's answers: the count, the rows appended since the previous night whatever days they cover, the stored-hour-02 page where L4 asks for it | `pl.pig.groundwater_logger_subdaily` |
| `pl.pig.groundwater_logger_subdaily` | built | operational | `hour` | — (series, `series:<key>:<YYYY-MM>`) | — | — |

### Load and storage

| Item | Requests | On the wire | When |
|---|---|---|---|
| The rows appended since the last night, with the count | about 57 | about 0.9 MB | nightly |
| A first harvest without a watermark (not planned: L6 sets it) | about 1,740 | about 30 MB | once |

- **Raw root:** about 0.33 GB a year, plus the import's 30 MB of the staging so far.
- **Data root:** one hourly value per point and hour, about 0.56 million values a month at 777 points [INFERENCE: a few MB of Parquet a month].
- **Night:** a few minutes more. The series build reads only the month or two that the night's rows touch.
- **S0's staging:** about 15.5 MB of plain JSON a day until L10 retires its part.

## Release

**Proposed: Obserwator `v3.5.0`,** beside its approved content (the shared base maps and the charts) and whatever else the author gives it (open question 4):

- **Not a patch:** two datasets and a series are features, a minor by REL-1.1. The 2026-11-27 amendment named „the next patch's or a small plan's”; with new datasets it is a minor.
- **No hurry from the data:** S0 holds every row since 2026-10-27, and L6 takes them in.
- **The one date:** the summer-time start on 2027-03-28. S0 does not ask table 1's stored hour 02, so if D1 has not run by 2027-03-01, step S1 adds the page to S0.
- **No renumbering:** the approved plans keep their versions, Goniec's `v3.6.0` among them.

## Steps

Each step runs in its own session and branch under the project's `CLAUDE.md` (DEV-3.4, DEV-17.5), records its decisions as ADRs (DEV-17.2) and runs long jobs as user units (DEV-17.6). Nothing starts before this plan's `Approved:` line.

| # | Project | Change | Depends on | Verified by |
|---|---|---|---|---|
| S1 | Operator, only if D1 has not run by 2027-03-01 | S0 asks table 1's stored hour 02 of a summer-time start day by `czas_pomiaru`, as it asks table 2's by `TIME` | — | The run after 2027-03-28 holds the page; the manifest's part ends `complete` |
| O1 | Obserwator `v3.5.0` | An ADR „PIG-PIB's logger table” (L1–L10; it amends ADR-035 W3, W8, W9, W11 and W15); the two datasets in the registry; messages pl/en (titles, notes, the info text of L3, the new notices); the intake note `docs/providers/pig.md` (the Quantities, History and Stations rows, „The time of `mwp_auto`” for table 1, the open questions of the sensors and of the 203 points); the item of Obserwator's `docs/PROGRESS.md` › Release 3.5.0: „PIG-PIB's logger table (Nogat plan `2026-11-30-pig-logger-table.md`, its ADR): `pl.pig.groundwater_logger` and the hourly water temperature `pl.pig.groundwater_logger_subdaily`, the import of S0's table 1” | `Approved:` | The ADR's review; `datasets list` names both with their tier, `time_unit` and `archive_scope`; every other dataset's bytes unchanged |
| O2 | Obserwator | The harvest of L4 (`harvest_requests`, `harvest_answer`, `capture_extra` with the period, watermark and count of `pl.pig.groundwater_logger`; the DST clause on `czas_pomiaru`); the longest-prefix match of L6 and `store import --staging` of table 1 | O1 | Tests 1–7; a live harvest into a throwaway root |
| O3 | Obserwator | The series of L7; `series read\|export` and REST with W, WP and RW; the GUI's session without it (L8); the fixture variant `groundwater_pl` with table-1 rows of a few points | O2 | Tests 8–15; the variants `complete_pl_cz` and `groundwater` byte-identical |
| O4 | Obserwator | `deploy/obserwator-jobs.sh` (L5), the deployment guide's „Timers”, USAGE („PIG-PIB groundwater (Poland)”: the table of datasets, the night's commands, a paragraph „Logger temperature”), README (DEV-18.5: the table holds 31 days at the source) | O2, O3 | Test 16; a night on a test instance, with the spacing of requests in its log |
| N1 | Nogat, with or after O1's merge | `ecosystem.yaml`: the summaries of `obserwator-store/1` and `obserwator-data/1` name the logger capture and the hourly water temperature; the data source `pig`'s name gains „logger temperature and pressures”; map and agents regenerated; CHANGELOG, [PROGRESS](../PROGRESS.md). No rule changes: DEV-20.8 and DEV-20.13 already cover `mwp_auto` | O1 | `ecosystem.py validate`, `map --check`, `agents --check`, `standard`; the gate |
| A1 | Archiwista, its next release only if needed | A contract test with the `groundwater_pl` fixture: a capture and an hourly series of a second PIG-PIB source. Code only if its adapter or GUI names datasets (ECO-085) | O3 | Test 17; `archiwista doctor` 0 errors |
| D1 | Operator, with the author's approval | Obserwator `v3.5.0` deployed; `store import --staging` of the whole staging (the table-1 runs since 2026-11-27); `series build --dataset pl.pig.groundwater_logger_subdaily --start 2026-10-27`; the night job of O4; S0's part `mwp_auto-1-appended` stopped by L10 | all | Acceptance 1–6 |

## Tests

On fixtures cut from S0's staging (a few points: 6495, an off-the-hour logger such as 9312, a point without temperature such as 2410 with its sentinel, the dry logger 8349, and a point missing from the points layers such as 10930), unless marked otherwise:

1. The harvest asks the count, then `OBJECTID > <watermark>` page by page from the last `OBJECTID` of the page before, until a short page. With no logger capture it starts at 0, and after an import it continues from S0's last watermark (`318925691`-style values, from the recorded addresses).
2. `harvest_answer` of `pl.pig.groundwater_logger` takes table 1's count, rows after a watermark and DST page, and nothing of table 2. `pl.pig.groundwater_operational`'s takes nothing of table 1.
3. A summer-time start day among the new rows asks its stored hour 02 by `czas_pomiaru`, with the clause in the recorded address.
4. A count smaller than the window's rows captured gives `rows_removed`. The window's daily drop of old days gives no notice.
5. `{"error": …}` with HTTP 200, and an HTML answer, are `source_unavailable` with nothing written.
6. The import of a staging with table-1 runs: each run's table-1 answers land in its UTC day's capture of `pl.pig.groundwater_logger`, and `staging_left_out` no longer counts them. `--check` plans the same. A second import is `unchanged`.
7. The longest prefix wins: an answer of `mwp_auto/MapServer/1/query` matches `pl.pig.groundwater_logger`, and one of `…/2/query` matches `pl.pig.groundwater_operational`.
8. `Temperature`/„°C” rows become `T` as stored; the pressures leave the series without a notice.
9. A quantity or unit the parser does not know gives `quantity_unknown`, a value of `999999999` gives `value_sentinel`, and a stored date that differs from the stored time gives `date_mismatch`. Each row leaves the series.
10. Time: the epoch's Warsaw wall time is read as UTC and floored. 9312's `hh:21:22` and its `hh:00:01` of one hour are one pair: equal values count once, and otherwise the later `OBJECTID` wins with `hour_revised`. Of a 2027-03-28-style recorded pair at one epoch, the 01:00 and 02:00 are resolved by the DST page, or else left out with `hour_unresolved`.
11. A row of an earlier month arriving late lands in that month, whose slot is rebuilt.
12. A point id ≤ 0 or missing gives `point_without_id`. Point 10930 keeps its rows and is named in #4's warning.
13. A time after its answer's time gives `hour_future`.
14. `series read|export --dataset pl.pig.groundwater_logger_subdaily --station 6495`: hourly `T`, tier `operational`, with W, WP and RW in the CSV's last two columns and in Parquet's metadata. The same through `/api/v1`.
15. The GUI's session lists `pl.pig.groundwater_subdaily` and not `pl.pig.groundwater_logger_subdaily`.
16. `obserwator-jobs.sh` (its test of the night's plan): table 2 until 02:40, table 1 until 02:45, then IMGW-PIB.
17. Archiwista's contract test on the extended fixture.
18. `@pytest.mark.live`, skipped offline: one page of table 1 after a recent `OBJECTID`, with the fields of the Facts.

## Acceptance

1. **The import:** after D1's import, `pl.pig.groundwater_logger` holds a capture for each UTC day of S0's table-1 runs, from 2026-11-27. `series read --dataset pl.pig.groundwater_logger_subdaily --station 6495 --start 2026-10-27 --end 2026-10-29` gives hours that the source no longer holds.
2. **The night:** after a night of the release's job, the raw root holds the night's capture of `pl.pig.groundwater_logger`: the count and every row appended since the previous night, each answer as it came, with a sidecar whose watermark is the last `OBJECTID` of its pages.
3. **No row lost:** for a stored day older than three weeks, each point's `Temperature` rows in the captures equal the rows the service still holds for it (one live check by point and stored day at D1).
4. **A repeated import or harvest:** a second import is `unchanged`. A night with no new rows adds no hour to the series.
5. **No other change:** the other datasets' fixture bytes, and Hydrolog's and Archiwista's suites, pass unchanged; the GUI's „Dane” of a PIG-PIB point offers what it offered before.
6. **The load:** no more than one request per 5 s to `cbdgmapa.pgi.gov.pl` in the night's PIG-PIB part (the job's log).

## Risks

- **R1. An unlisted, changing interface.**
  - dane.gov.pl's dataset 170 describes the automatic database („wyniki surowych pomiarów ciśnienia i temperatury … raz na godzinę”, the PIG plan's Facts) but lists no REST query of it. The table was stale on 2026-11-24 and current on 2026-11-27.
  - Mitigation: the harvest refuses an unknown layout with a notice. L7's notices name unknown quantities and units. Each night records the table's count (L4), so a stale table shows as a count and a watermark that stop moving.
- **R2. The window is 31 days.** A gap longer than that loses rows that no request recovers: the request form of the PIG plan offers the depth and the yield, not the loggers' raw values.
  - Mitigation: S0 runs until L10 retires it. The staging has S0's weekly copy.
  - [INFERENCE: not observed] Rows loaded more than 31 days after their stored day would never appear in the table.
- **R3. Summer time.** Before 2027-03-28, either D1 runs or S1 is done. Otherwise that day's stored 01:00 and 02:00 of table 1 cannot be told apart (`hour_unresolved`, never a guess).
- **R4. What the sensors measure.** At 3 points the logger is not under water, so `T` is the air in the bore. 15 points' `Pressure1` is not absolute. 22 points' temperature is flat within 0.01 °C.
  - Mitigation: the tier, the label „dane operacyjne, niezweryfikowane” and L3's info text. No filter (open question 8).
- **R5. The time base,** as the PIG plan's R5: a change on PIG-PIB's side moves every hour. Test 18 runs at each release, and the night's depth and pressure stay aligned at no shift (Facts).
- **R6. The night's time and memory.** The existing PIG-PIB build peaks at 5.4 GB. This series reads one or two months a night [INFERENCE: well under that]. O4's test night measures it.
- **R7. The GUI by default.** `_session_datasets` serves every series dataset, so without L8's exclusion the series would reach „Dane” before its GUI step. Test 15 guards it.
- **R8. Imperva.** About 57 requests more a night, at 5 s.
  - Mitigation: a block is `source_unavailable`, and the next night continues from the watermark.
  - Only a block longer than the window loses data (R2).

## Open questions (answered by the author, 2026-11-30)

1. **Which quantities become series: the water temperature only, or the pressures too?**
   - Answered 2026-11-30: as recommended.
   - *Recommended:* the water temperature only (L1). Both pressures are captured and kept raw.
   - They are table 2's inputs: its depth is `a − k·ΔP` with `k` about 10.21 m/bar and |r| > 0.99 at 535 of 691 points, and that depth is already a series.
   - `Pressure1`'s meaning differs between loggers.
   - A later plan may add them as variables of the same series (L2's name allows it) if a consumer needs them.
2. **Dataset ids and tier?**
   - Answered 2026-11-30: as recommended.
   - *Recommended:* `pl.pig.groundwater_logger` (capture) and `pl.pig.groundwater_logger_subdaily` (series, `T` [degC]), both `operational` and `public` by default (L2, L3).
   - `T` is the variable name ČHMÚ's groundwater datasets and IMGW-PIB's and ČHMÚ's hydro datasets already use for water temperature.
   - Not `T` added to `pl.pig.groundwater_subdaily`, nor table 1 inside `pl.pig.groundwater_operational`.
3. **Does the GUI show the water temperature now (the PIG-PIB point card, threshold analyses), or the store and REST only at first?**
   - Answered 2026-11-30: as recommended.
   - *Recommended:* store, CLI, library and REST only at first, with the GUI's session leaving the series out (L8).
   - A GUI step comes after a few months of data: „Dane”'s switch with `T`, and a mention on the point card.
   - Threshold analyses of groundwater temperature need a new analysis kind for groundwater and at least a year of data, so they belong in a later plan.
4. **Which Obserwator release?**
   - Answered 2026-11-30: as recommended.
   - *Recommended:* the next minor, `v3.5.0` (Release), not a 3.4.x patch.
   - S0 keeps the data safe until then. Only 2027-03-28 sets a deadline, which S1 covers.
5. **Import S0's staging?**
   - Answered 2026-11-30: as recommended.
   - *Recommended:* yes, by `store import --staging` extended as L6, at D1, before the first night harvests the table.
   - The night then continues from S0's last watermark. Without the import, the release's first harvest would start at 0 and could not recover the days the window has already dropped (168,155 rows by 2026-11-30).
6. **Retention, given the one-month window?**
   - Answered 2026-11-30: as recommended.
   - *Recommended:* keep every answer, pressures included, in the raw root for good (ADR-030; about 0.33 GB a year).
   - Keep S0's part running until L10 retires it, and the staging until the author removes it.
   - The series is rebuilt from the raw root, so it needs no retention of its own.
   - Do not prune the pressures: they are the only raw form of table 2's depth.
7. **S0's stored-hour-02 page for table 1 (S1)?**
   - Answered 2026-11-30: as recommended.
   - *Recommended:* only if D1 has not run by 2027-03-01. The operator adds it to S0 then.
   - Otherwise the release's harvest asks for it (L4).
8. **Filter implausible temperatures (a logger out of the water, the sentinel)?**
   - Answered 2026-11-30: as recommended.
   - *Recommended:* leave out only `999999999` (`value_sentinel`) and keep every other value as stored. The info text and the intake note name the dry and flat loggers.
   - A validation, against the logger's water column for instance, is PIG-PIB's „walidacja” that the table explicitly lacks. If wanted, it belongs to a later plan.

## Follow-ups (outside this plan's steps)

- **The GUI step:** „Dane”'s switch with `T` at a PIG-PIB point, and the point card's mention of the logger.
- **Analyses of groundwater temperature,** once a year of hours exists.
- **The pressures as series,** if a consumer asks (open question 1).
- **`hydrogeology.automatic`** for the 203 points with a logger missing from `mwp_auto` layer 0, if PIG-PIB's layer stays behind its table (L9).

## Results

- N1 (2026-11-30, Nogat `feat/round-0.7.0`, not merged: it records Obserwator `v3.5.0` as released, so it merges once that tag exists, in the round of Nogat `v0.7.0`), after O1 to O4 on Obserwator's `integration/3.5.0` (ADR-041): `obserwator-store/1` names the capture `pl.pig.groundwater_logger` (water temperature, air pressure and sensor pressure as stored, every row after the last `OBJECTID`, operational, public by default) and `obserwator-data/1` the hourly water temperature `pl.pig.groundwater_logger_subdaily` (`T` [degC] as stored, operational, served by the CLI, the library and REST, not yet by the GUI), each „since v3.5.0”; the data source `pig`'s name gains „logger temperature and pressures”. Map and `AGENTS.md` regenerated (`AGENTS.md` unchanged by N1: no route names the datasets). `validate`, `map --check`, `agents --check` and `standard` pass; Nogat's gate is not run on this shared machine, its contract and unit tests are.
