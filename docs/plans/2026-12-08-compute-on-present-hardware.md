# Plan: computing Obserwator's data on the present hardware as the national services grow

Approved: 2026-12-08, the author, who chose A, B, D and E and rejected C („Nie, liczyć wszystkie”); every station keeps its full set of analyses.

Requirements: DEV-17.4, HUB-5.2, DEV-17.6 (long jobs), ADR-046 of Obserwator (analyses computed again only when their inputs change).

## The author's request (2026-12-08)

„Ilosc danych znacznie urosnie, wiec trzeba zaplanowac optymalizacje wykonywania obliczen i analiz. Chcialbym, zebys przedstawil mi rozne alternatywy, ktore pozwola pozostac przy obecnym sprzecie.” The alternatives went to him by Telegram the same day; his answers are above.

## Facts (2026-12-08)

- Host: Intel Core i5-6400 (4 cores, 2015), 15 GB RAM; `/` an SSD of 224 GB with 36 GB free; `/data` a 1 TB HDD (489 GB free) holding Obserwator's data root (19 GB); the raw root on the NAS over CIFS (`/mnt/magazyn/agent-tmp/obserwator`).
- The full analyses build of 3.6.0 (2026-12-07, `--workers 3`): 5,561 stations (IMGW-PIB 3,240, ČHMÚ 2,321), about 180,000 results, 07:35–15:02, about 4.8 s per station; every station computed, none carried (the stored records predated ADR-046).
- `obserwator-night`: 02:30–07:25 wall time, 51 min of CPU, 5.3 GB peak: it waits on the network and the paced requests, not on the processor.
- Sweden and Finland add some 3,000–4,000 stations (SMHI's meteorological and hydrological networks, SYKE, FMI, active and closed) [estimate]; a full build of every station would take some 12–13 hours at today's rate.
- Today a new Hydrolog version changes every station's fingerprint (ADR-046 D7: the version is part of it), so each Hydrolog release means a full build.

## Decisions

| ID | Decision | Project, step | Cost |
|---|---|---|---|
| A | **Computed again only where the computation changed.** The fingerprint of a stored analysis names the computing program's `computation_version` of the command it called (Nogat CMP-2.9, `result-1`), not the program's package version, so a release of Hydrolog, Statystyk or Meteorolog recomputes only the analyses whose command changed. | Obserwator O1 of [`2026-12-06-computation-tools.md`](2026-12-06-computation-tools.md) (C3, with `--full` to force everything) | inside O1 |
| B | **Full builds scheduled and yielding; weekends for the large ones.** The author's rule of 2026-12-08: „weekend jest czasem na wieksze analizy i przeliczenia … w tygodniu nie chce tracic zasobow, ktore moga byc potrzebne uzytkownikom”. A full or large build (analyses of a provider, a backfill's series, a rebuild after a method change) runs as a user unit from Saturday 00:00 to Monday 06:00, one provider at a time, `--workers 4`; on a weekday only what the night's jobs need, and a large build started then waits for the weekend unless the author asks for it. Every such unit runs with `Nice=10`, `CPUWeight=20`, `IOWeight=20` and `MemoryMax`; the GUI, REST and the night jobs keep priority. A runbook in the deployment notes and a template unit. | deployment (the author's instance) | configuration |
| F | **The night in two phases** (the author's approval of 2026-12-08: „Uklad 22:00 / 00:30 UTC jest ok … Wydaj te zmiane jako patch”). An evening phase at 22:00 local runs what no day closes: the telemetry (IMGW-PIB's monthly zips, ČHMÚ's listing, PIG-PIB's points and readings), PIG-PIB's harvests by watermark and the build of their hourly series (the night's one heavy step, 50 min and 5.3 GB). The harvest phase starts at 00:30 UTC (01:30 CET, 02:30 CEST), after the UTC day closes and after ČHMÚ publishes its `recent` day (about 00:20 UTC): hydro-back's and ČHMÚ's harvests, each paced over a fixed duration rather than to a clock time, the sealing of the polled captures' closed days and the hourly series of the days harvested; it ends about 05:00 in winter and 06:00 in summer. The weekly or monthly backup moves from Sunday 07:00 to Saturday 23:30, after the evening phase; the daily check from 08:00 to 07:05. | Obserwator patch `3.8.2` (its deployment templates and jobs script), then the deployment | a patch |
| C | Rejected by the author: no analyses limited to long records; every station keeps its full set. | — | — |
| D | **Measured before optimised.** A profile of `analyses build` on a sample of stations (the time in Obserwator, in the program's start, in JSON, in each command), then a decision, with numbers, on the batch size, the workers, or calling the programs as libraries (ADR-016 D3 makes them programs); nothing changes before the measurement. | Obserwator, an investigation recorded in this plan's Results, then its own step if a change pays | a session |
| E | **Disk.** Parquet written with zstd (smaller series on the HDD and in backups); the builds' scratch (`TMPDIR`) and the caches on `/data`, not on the SSD; the deferred `store prune` of old versions decided with the numbers of D. zstd changes every Parquet's bytes, so the first build after it gives new versions and, by ADR-046's digest of a station's Parquet, computes every analysis once: it lands in the same minor as the national services, whose first build computes everything anyway. | Obserwator (the national services' minor) and the deployment | one full build, already due |

## Steps

| Step | Project | Content | Depends on | Check |
|---|---|---|---|---|
| B1 | the author's instance | `obserwator-analyses@.service` template with B's limits; the deployment notes' runbook | — | a build of one provider under the template, the GUI answering within its usual time |
| D1 | Obserwator | the profile of D on 50 stations of each provider, recorded in Results | — | numbers per phase |
| A1 | Obserwator | A, inside O1 | H1 | O1's check: the second build computes nothing |
| E1 | Obserwator | zstd for the stored Parquet; the scratch on the data root's disk by default where it is not set | the national services' minor | its gate; the new versions' sizes against the old |

## Results

- **B1** (2026-12-08): `~/.config/systemd/user/obserwator-analyses@.service` (`Nice=10`, `CPUWeight=20`, `IOWeight=20`, `MemoryMax=6G`, `OnFailure` to Telegram) runs `~/.local/lib/obserwator/obserwator-analyses.sh <label>`: it waits up to 4 h while the night, backup or monthly CMEMS job runs, its scratch on `/data/nmt/obserwator/scratch`, `ANALYSES_ARGS` for the stations or analyses. Its smoke in check mode (`--check`) reported both providers current: 3,240 and 2,321 stations carried, 0 computed, so ADR-046's carry-forward already spares the routine builds. Amended the same day for B's weekend rule: 4 workers from Saturday 00:00 to Monday 06:00; on a weekday it waits for the weekend unless `NOW=1` is set (the author's request), then 2 workers.
- **F** (2026-12-08): Obserwator `v3.8.2` (`hotfix/night-schedule` from `v3.8.1`, gate 5,538 passed, 93.08 %; tag `5409935`, merged back into `develop` `42dd709`): `obserwator-jobs.sh evening` (22:00 local) and `night` (00:30 UTC), each harvest's `--pace-until` now plus its minutes (hydro-back 150, ČHMÚ 75, PIG-PIB's tables 10 and 5; at most 23:59), the backup timer Saturday 23:30. Deployed as `app-382` at 17:44–17:45 (`~/data/deploy-2026-12-08-obserwator/ROLLBACK.md`): `obserwator-telemetry` replaced by `obserwator-evening`, the daily check at 07:05 and counting the evening; both phases exit 0 in check mode with the units' variables. The monthly full copy (about 7 h 40 min with its restore test) runs through the night of its Sunday; a version published meanwhile may lack its sidecar in that copy, which `store scan` reports and the next snapshot completes.
