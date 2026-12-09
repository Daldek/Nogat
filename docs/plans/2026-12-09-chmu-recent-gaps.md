# Plan: ČHMÚ's missing and short day files told and asked again in Obserwator

Approved in principle: 2026-12-09, the author („1 i 2 ok, 3 zapisz na przyszlosc”): D1 and D2 below; D3 deferred. The details (thresholds, option names, the release) await his approval of this plan.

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
| D1 | **Told.** The harvest of `cz.chmu.hydro_recent` reports, per station and UTC day, the files ČHMÚ did not publish (`missing`, a 404) and the day files that end early (`short`: a 200 whose last 10-minute time is before 23:00 UTC [proposed]), as counts in the harvest summary, lists of stations and a warning line each. The envelope stays `ok` and the exit code 0: a file ČHMÚ does not publish is not a unit of ours that failed, and the night's flow and marker stay as they are. The night writes both lists to `<state_dir>/obserwator/timers/cz.chmu.hydro_recent.gaps.json`; the deployment's `daily-check.sh` reports on Telegram when the night's `missing` and `short` stations exceed the previous night's by 5 or more [proposed], naming them and the first time each lacks. | Obserwator O1; the deployment D |
| D2 | **Asked again.** After the harvest, the night reads the listing of `hydrology/recent/data/` once and, for the last 40 closed UTC days, asks again only the station-day files that the raw root holds no 200 answer for and that the listing now has, or whose listed modification time is later than the captured answer's time or whose size differs. The same pacing and phase as the harvest (a handful of requests on a usual night); the listing kept as a capture like every answer (ADR-030); the months touched built again, as the harvest's months are. The option's name and shape (for example `store sync -d cz.chmu.hydro_recent --repair`) are Obserwator's ADR. No evidence yet that ČHMÚ publishes a day late or rewrites one; D2 costs one listing a night either way, and its counts in Results will tell within weeks. | Obserwator O1; the deployment D |
| D3 | **Deferred** (the author, 2026-12-09): ČHMÚ's validated hourly files (`cz.chmu.hydro_hourly`, the verified tier that replaces the operational hours of `cz.chmu.hydro_subdaily` hour by hour) as the final fill, where a station's logger kept what the operational feed lost. Today `CHMU_HOURLY_STATIONS` is unset, so the evening skips even its check, and the schedule only checks those files, never syncs them. To decide later: which stations (a list or all), how often, and whether the evening syncs them. | — |

Out of scope: hydro-back's gaps (`pl.imgw.hydro_operational` asks a window of hours, not day files; its 404 and empty answers are a question of their own).

## Steps

| Step | Project | Content | Depends on | Check |
|---|---|---|---|---|
| O1 | Obserwator | D1's counts, lists and warnings in the harvest; D2's listing comparison and second requests; `obserwator-jobs.sh night` writing `gaps.json` and running D2 after the ČHMÚ harvest; an ADR (or an ADR-030 erratum); USAGE "Timers", CHANGELOG; release as the author decides (a new option: a minor) | this plan's approval | its gate; a replay of 2026-12-07 and 2026-12-08 from the raw root and the live listing: the 20 stations' short 2026-12-07 and missing 2026-12-08 told, and nothing asked again while ČHMÚ's files stay as they are |
| D | the author's instance | O1's release as a parallel install; `daily-check.sh` reading `gaps.json` | O1 | a night in check mode, then a real night: `gaps.json` written, the daily check silent on a usual night and loud on a forced one |

## Results

None yet.
