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
| A | **Computed again only where the computation changed.** The fingerprint of a stored analysis names the computing program's `computation_version` of the command it called (Nogat CMP-2.9, `result-1`), not the program's package version, so a release of Hydrolog, Statystyk or Meteorolog recomputes only the analyses whose command changed. | Obserwator O1 of `2026-12-06-computation-tools.md` (C3, with `--full` to force everything) | inside O1 |
| B | **Full builds scheduled and yielding.** A full or large build runs as a user unit at night or on a weekend, one provider at a time, `Nice=10`, `CPUWeight=20`, `IOWeight=20`, `--workers 4` at night and `2` by day, `MemoryMax` set; the GUI, REST and the night jobs keep priority. A runbook in the deployment notes and a template unit. | deployment (the author's instance) | configuration |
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

- **B1** (2026-12-08): `~/.config/systemd/user/obserwator-analyses@.service` (`Nice=10`, `CPUWeight=20`, `IOWeight=20`, `MemoryMax=6G`, `OnFailure` to Telegram) runs `~/.local/lib/obserwator/obserwator-analyses.sh <label>`: it waits up to 4 h while the night, backup or monthly CMEMS job runs, takes 4 workers from 20:00 to 02:00 and at weekends and 2 otherwise (`WORKERS` overrides), its scratch on `/data/nmt/obserwator/scratch`, `ANALYSES_ARGS` for the stations or analyses. Its smoke in check mode (`--check`) reported both providers current: 3,240 and 2,321 stations carried, 0 computed, so ADR-046's carry-forward already spares the routine builds.
