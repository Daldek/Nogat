# Plan: ČHMÚ's missing and short day files told and asked again in Obserwator

Approved: 2026-12-09, the author: D1 and D2 („1 i 2 ok, 3 zapisz na przyszlosc”), D3 deferred; released as a patch of Obserwator, without a new option or field („Wydajemy to jako poprawke”); the plan merged into `develop` with his consent. The thresholds marked [proposed] stand until he changes them.

Requirements: DEV-17.4, HUB-5.2, ADR-030 of Obserwator (captures, the night's harvest), ADR-031 (hourly series of the tiers).

## The author's question (2026-12-09)

„CHMU - w jaki sposob mozemy zabezpieczyc sie przed takimi lukami?”, after the night of 2026-12-09 left 21 ČHMÚ stations without their day 2026-12-08.

## Facts (2026-12-09)

- The night of 2026-12-09 (`obserwator-night`, `app-391`): `store sync -d cz.chmu.hydro_recent` asked 549 stations for 2026-12-08 at 03:00–04:12 UTC, 550 requests, `failed=0`, exit 0; 21 answers were 404. The nights of 2026-12-06 to 2026-12-08 had 1–2 each (`0-203-1-396000` from 2026-11-30, `311000` from 2026-12-03, `089500` on 2026-12-04); none of those files has appeared since.
- 20 of the 21 stations stopped at ČHMÚ on 2026-12-07 between 14:20 and 15:30 UTC: their `hydrology/now/data/<WIGOS>.json` ends there, and so does their `20261207_<WIGOS>.json` (`Last-Modified` 2026-12-08 00:20 GMT), harvested the night before without any notice. The gap began a day earlier than the 404s show. `311000` has had no file since 2026-12-03 and no `now` file.
- Four of the 21 asked again at about 08:40 UTC on 2026-12-09: still 404. Polling more often would not have helped: ČHMÚ itself holds nothing after 15:00 UTC on 2026-12-07.
- `hydrology/recent/data/` is one HTML listing of 183,267 files from `20260101_…` (about 11 months kept), each with its modification time and size, fetched in about 14 s; 543–548 files a day, 528 for 2026-12-08.
- A 404 counts as an answer: the harvest reports `failed=0`, exits 0, and `obserwator-jobs.sh night` moves `<state_dir>/obserwator/timers/cz.chmu.hydro_recent.harvested`, so the next night starts at the next day and a station-day missed is never asked again. A short day file is stored as any other.
- A harvest reaches at most 40 days back; `series build` of `cz.chmu.hydro_subdaily` reads the capture days up to 43 days after a month, so an answer captured weeks later still enters its month when that month is built again.

## Decisions

| ID | Decision | Project, step |
|---|---|---|
| D1 | **Told.** The harvest of `cz.chmu.hydro_recent` tells, per station and UTC day, the files ČHMÚ did not publish (`missing`, a 404) and the day files that end early (`short`: a 200 whose last 10-minute time is before 23:00 UTC [proposed]), as warnings in the envelope's existing `notices` (two new codes, for example `day_files_missing` and `day_files_short`, each naming its stations and days) and their warning lines; `HarvestReport` and the result's fields stay as they are. The envelope stays `ok` and the exit code 0: a file ČHMÚ does not publish is not a unit of ours that failed, and the night's flow and marker stay as they are. `obserwator-jobs.sh night` writes both lists from those notices to `<state_dir>/obserwator/timers/cz.chmu.hydro_recent.gaps.json`; the deployment's `daily-check.sh` reports on Telegram when the night's `missing` and `short` stations exceed the previous night's by 5 or more [proposed], naming them and the first time each lacks. | Obserwator O1; the deployment D |
| D2 | **Asked again.** The existing harvest (`store sync -d cz.chmu.hydro_recent --pace-until`), with no new option, reads the listing of `hydrology/recent/data/` once and, for the last 40 closed UTC days, adds to its requests only the station-day files that the raw root holds no 200 answer for and that the listing now has, or whose listed modification time is later than the captured answer's time or whose size differs. The same pacing and phase (a handful of requests on a usual night); the listing kept as a capture like every answer (ADR-030); the months touched built again, as the harvest's months are. No evidence yet that ČHMÚ publishes a day late or rewrites one; D2 costs one listing a night either way, and its counts in Results will tell within weeks. | Obserwator O1; the deployment D |
| D3 | **Deferred** (the author, 2026-12-09): ČHMÚ's validated hourly files (`cz.chmu.hydro_hourly`, the verified tier that replaces the operational hours of `cz.chmu.hydro_subdaily` hour by hour) as the final fill, where a station's logger kept what the operational feed lost. Today `CHMU_HOURLY_STATIONS` is unset, so the evening skips even its check, and the schedule only checks those files, never syncs them. To decide later: which stations (a list or all), how often, and whether the evening syncs them. | — |

Out of scope: hydro-back's gaps (`pl.imgw.hydro_operational` asks a window of hours, not day files; its 404 and empty answers are a question of their own).

## Steps

| Step | Project | Content | Depends on | Check |
|---|---|---|---|---|
| O1 | Obserwator | D1's notices in the harvest; D2's listing comparison inside the harvest; `obserwator-jobs.sh night` writing `gaps.json`; an ADR-030 erratum; USAGE "Timers", CHANGELOG; the patch `3.9.3` from `hotfix/chmu-recent-gaps` (off `v3.9.1`, rebased on `v3.9.2` when the author put an SMHI patch first), merged back into `develop` (REL-2.4) | this plan | its gate; a replay of 2026-12-07 and 2026-12-08 from the raw root and the live listing: the 20 stations' short 2026-12-07 and missing 2026-12-08 told, and nothing asked again while ČHMÚ's files stay as they are |
| D | the author's instance | O1's release as a parallel install; `daily-check.sh` reading `gaps.json` | O1 | a night in check mode, then a real night: `gaps.json` written, the daily check silent on a usual night and loud on a forced one |

## Results

- **O1** (2026-12-09): Obserwator `v3.9.3` (tag on `main` `87d409b`, back-merged into `develop` `3c52aed`; gate 5,891 passed in 3,170 s). The ČHMÚ adapter keeps each day file's last H, Q and T time (the forecasts left out) through the request's `follow` hook and, after the run, warns `day_files_missing` and `day_files_short` through a new adapter hook `harvest_review` (ADR-029 erratum), nothing for IMGW-PIB and PIG-PIB; a full harvest into a raw root reads the listing once (24.4 MB, kept in the spool) and asks again, for the 40 closed days whose captures the raw root holds, the files the listing now names without a held 200 or with a later time or another size (`day_files_asked_again`; a failed listing warns `day_files_listing_failed` and the harvest goes on); `obserwator-jobs.sh night` runs that harvest with `--json` and writes `gaps.json`. ADR-030 erratum, USAGE, CHANGELOG. Checks: the listed size equals the held body for all 27,833 held answers; D2 read-only against the production raw root and the live listing for `end` 2026-12-08 selects nothing (the 21 missing files are still unlisted, the short 2026-12-07 files unchanged since 00:20 UTC); a replay of 2026-12-07 and 2026-12-08 for the 21 stations and a control station (44 live requests, a throwaway spool) warns 22 missing (`311000` also on 2026-12-07) and the 20 short files with their last times (14:20–15:30), the control station not named.
- **D** (2026-12-09): `app-393` at 14:29 (`cutover-393.sh`; `obserwator-jobs.sh` installed from the tag, the old one kept as `.392`); the night in check mode exits 0 and writes no `gaps.json`, as designed; the first real night is 2026-12-10. `~/.local/lib/nogat-notify/daily-check.sh` reads `gaps.json` and reports when the night's stations exceed the previous night's by 5 or more, naming the new ones from their first lacking time; checked with a stub notifier on files shaped like 2026-12-08 and 2026-12-09 (silent at 1, reporting at 21, silent on the same night twice).
