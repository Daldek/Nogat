# Plan: Archiwista downloads every provider's raw data on a schedule

Approved: 2026-12-12, the author („Archiwista mógłby wtedy przejąć całe zarządzanie danymi surowymi od dostawców, co wyeliminowałoby konflikty”; „Od razu budujemy harmonogram w Archiwiście. 2 i 3 – wg rekomendacji”; „D1 – ok”; then „ok, wg rekomendacji” for questions 1 to 3): the roles R1 to R4, decisions D1 to D9 and the steps below.

Requirements: Nogat ECO-059 (the raw data to Archiwista, which orders their downloads through Obserwator's library), ECO-084 (captures), DEV-18.7 ([`2026-12-12-one-place-for-paths.md`](2026-12-12-one-place-for-paths.md)), DEV §19; Archiwista's ADR-034 to ADR-044 (producers' commands, the `check` and `download` jobs, one job per row, the controls) and A-ADR-056 (Obserwator's two roots); Obserwator's ADR-017 (two roots), ADR-030, ADR-031, ADR-035, ADR-041 and ADR-048 (captures, harvests, watermarks, the national services).

## The author's request (2026-12-12)

„Analizy Obserwatora mogą zostać u niego lokalnie, po prostu dane surowe muszą iść przez Archiwistę, a z tego Obserwator z Hydrologiem budują analizy. Ewentualna kopia zapasowa obliczeń trafia do magazynu wersjonowanego Archiwisty. Skoro Archiwista potrafi wywoływać polecenia Kartografa, to powinien móc też wywoływać polecenia Obserwatora. I to on powinien pobierać te dane i je zapisywać, a Obserwator tylko je czyta i uruchamia analizy.” Then: build the schedule in Archiwista at once, no intermediate step with timers on Magazyn; the copy of the data root on Magazyn serves as both backup and Archiwista's source; Hydrolog unchanged.

## Facts (2026-12-12)

- **Archiwista already runs Obserwator's downloads** on a person's command: its adapter offers `obserwator store sync` (`adapter/obserwator/actions.py`, `STORE_COMMANDS`), with `--datasets`, `--years`, `--months` and `--stations`, as a `check` or `download` job. It schedules nothing but scans (`jobs/scheduler.py`, `ScanScheduler`, a tick a minute).
- **Today's downloads run from the private host's timers.** `obserwator-jobs.sh` (670 lines of bash) holds the logic:
  - the evening at 22:00 (IMGW-PIB's telemetry, ČHMÚ's hourly check, PIG-PIB's points, readings and harvests by watermark);
  - the night at 00:30 UTC (the harvests of IMGW-PIB and ČHMÚ by the days since the last whole harvest, the gaps of ČHMÚ, the sealing of the other captures' closed days);
  - `current` at :15 of every hour (`obserwator current poll`);
  - the weekly run on Saturday at 07:00 (SMHI, Syke, FMI).

  Besides those, `obserwator-cmems-monthly.sh` runs on the 4th, `pig-capture` (a separate script) at 07:15, and the backfills are started by hand. The script keeps its state in `<state_dir>/obserwator/timers/`: each harvest's last day (`<dataset>.harvested`) and ČHMÚ's gaps (`gaps.json`). It computes `--pace-until`, waits for DNS, serialises the runs (`jobs.lock`, `jobs.queue`), and after each download builds the series of what it stored.
- **The captures come from two places:** `current poll` and the GUI's live fetches write answers into a spool in `<state_dir>`; the night seals each closed UTC day into the raw root.
- The builds (`series build`, `store catalog`, `analyses build`) need no network: they read the raw root and write the data root.

## Roles (approved)

| ID | Role |
|---|---|
| R1 | **Archiwista, on the host of the data (Magazyn), is the only writer of every raw root**: Kartograf's store and Obserwator's raw root. Every download, scheduled or by hand, is a job of Archiwista that calls the producer's command. The captures of current data are left out until the author decides on them (D5). |
| R2 | **Obserwator and Hydrolog build, on the computing host (the private host)**: series, catalogs and analyses into Obserwator's data root on a local disk, reading the raw root read-only over the share. Obserwator's GUI and API serve from that data root. Hydrolog computes the analyses on Obserwator's request, as today. |
| R3 | **The data root's copy on Magazyn** (`<data_dir>/obserwator`) is pushed from the computing host after its builds. It is the backup of the computations and Archiwista's `obserwator_data` of its store, one copy for both. |
| R4 | **Hydrolog unchanged.** |

## Decisions [proposed]

| ID | Decision |
|---|---|
| D1 | **The logic belongs to the tool, the clock to Archiwista.** Everything `obserwator-jobs.sh` knows about a source's downloads moves into Obserwator's own commands, so that one call does a whole job: a harvest's days since its last whole harvest (the watermark kept in the raw root, not in a host's `state_dir`), its pacing from a duration (`--pace-minutes`, not a clock time), ČHMÚ's gaps, Monday's extra PIG-PIB tables, and the waiting for DNS. Archiwista knows only when, in which order, and what to report. The download part of the bash script and its state go; the captures stay as D5 says. |
| D2 | **A schedule is a file, edited in the file or in the GUI.** `[[schedule]]` tables in Archiwista's `config.toml`, one per job: `id`, `name`, `producer`, `command`, `options` (the call as `commands format` prints it), `when` (systemd's `OnCalendar` syntax, `Europe/Warsaw` or `UTC` named), `after` (the id of a schedule that must end first that day, optional), `catch_up` (run once at start if missed, as `Persistent=true`), `enabled`. The file is the only place a schedule lives: the GUI's view „Harmonogram” in „Zadania” reads it, and an administrator's change there (permission `schedule.manage`) writes it back, as „Ustawienia” already writes `config.toml` (`PUT /settings`), logged as `schedule.update` with before and after, and applied without a restart. A hand edit of the file is read at the next start or by `archiwista schedule reload`. `archiwista doctor` checks it. |
| D3 | **A scheduled run is a `download` job** of the actor `scheduler`, through the adapter and its plan, with the existing claims, the network limit and the one-job-per-store rule; no new kind of job. A run still going when its next time comes is not started twice; a missed run with `catch_up` starts once. |
| D4 | **Order instead of locks.** `after` replaces `jobs.lock` and `jobs.queue`: the night's IMGW-PIB harvest, then ČHMÚ's; the weekly providers one after another. The supervisor's one-writer-per-store rule keeps two jobs apart, so no lock file is needed. |
| D5 | **Captures stay on the computing host for now** (the author, 2026-12-12: „Na razie zostawmy regularne odpytywanie, ale zostaje to na tym komputerze. Decyzje co dalej robić z tymi danymi podejmę później, a do tego czasu niczego nie tracimy.”). `current poll` keeps its hourly timer on the computing host, and the GUI's live fetches keep writing the spool in its `state_dir`, as today. They are neither sealed into the raw root on Magazyn nor scheduled in Archiwista, so the computing host writes nothing there. Nothing is lost: the spool is kept whole and copied daily to `<data_dir>/backup/obserwator-spool` (a backup, not a store). The author decides later whether these data are archived (by Archiwista), kept as they are, or dropped. Step O1 checks which builds read sealed captures of these datasets, and records it. |
| D6 | **Builds follow by time, not by signal.** The computing host keeps one timer, `obserwator-build`, after each download window (by default 06:30 and 23:45 local, the weekly one on Saturday 12:00), running `series build`, `store catalog` and the weekend's `analyses build` as today. Each build is incremental and idempotent: a download still running leaves its older versions, and the next build takes the rest. Then it pushes the data root to Magazyn (R3) with `rsync -aH`. |
| D7 | **Reports.** A scheduled job that ends `failed` (or `partial` twice in a row) runs the command in `[schedule_alert] command` with the job's summary on its standard input; on Magazyn that is a script sending it to Telegram. `nogat-daily-check` reads the schedule's last runs through Archiwista's API. |
| D8 | **Backfills and one-off downloads** are `download` jobs a person starts in Archiwista, resumable as `store sync` is. |
| D9 | **Outside Obserwator.** CMEMS's monthly run is a schedule like the others (`store sync` of its datasets). `pig-capture` (a script outside Obserwator) is not moved until it is an Obserwator command; until then it keeps its timer on the computing host and writes its own staging, which is not a raw root. |

## Questions for the author

1. **Where a schedule is edited** (D2). Recommended: in both places with one source, the file: the GUI shows it and an administrator edits it there, and the GUI writes the file, so it stays readable and comparable. Alternatives: the file only, the GUI read-only (simplest code; every change by hand on Magazyn); or the GUI only, the schedule kept in Archiwista's state database (no file to read or compare).
2. **Alerts** (D7). Recommended: a command hook, with a Telegram bot of Magazyn's own (as the edge host has, so that no host holds another's token). Alternative: Archiwista sends e-mail itself; a new dependency and its credentials.
3. **The builds' times** (D6). Recommended: a fixed time after each window, as above. Alternative: Archiwista notifies the computing host when a download ends; immediate, but a connection from Magazyn to the home network, which the data VLAN forbids.

## Steps

Producers first (REL-6.6).

| Step | Project | Content | Check |
|---|---|---|---|
| O1 | Obserwator | D1: the watermarks and ČHMÚ's gaps in the raw root, `--pace-minutes`, the DNS wait, Monday's tables, each as part of its command; `deploy/obserwator-jobs.sh` reduced to the builds of D6, `current poll` and the spool's daily backup (D5); which builds read sealed captures of the current datasets, recorded | a night and an evening run as single commands give the same files and series as the script on a copy of the raw root |
| A1 | Archiwista | D2 to D4, D7, D8: the schedule file, the scheduler's runs, „Harmonogram”, the alert hook, `doctor`'s checks; Obserwator pinned at O1's release | a test schedule runs, orders, skips a running job, catches up, alerts on a failure |
| N1 | Nogat | ECO: the raw roots are written by Archiwista's host only (R1), the captures of current data excepted until the author decides (D5); the registry's routes and edges | the standard's gate |
| W1 | the hosts, with the author | together with the move of [`2026-12-12-archiwista-on-magazyn.md`](2026-12-12-archiwista-on-magazyn.md): the timers of the private host off (except `obserwator-build`, `obserwator-current` and `pig-capture`), the schedule on Magazyn on, the first night watched | a night and an evening with no alert; the series of that night served by the GUI the next morning |

## Results

- N1 (2026-12-12, Nogat `standards/one-place-for-data`, commit `32a36b4`, not merged): ECO-113 (R1 to R4, D1 to D9 in short, the captures and `pig-capture` excepted), ECO-059 and ECO-084 amended, DEV-20.8 naming the spool; the registry's `archiwista-raw-root`, Archiwista's edges to Kartograf and Obserwator (with `kartograf-commands/1` and `obserwator-commands/1`, against which a schedule entry is checked) and Obserwator's edge to the raw root say who writes what; no route added, as Archiwista's schedule commands do not exist yet (HUB-2.9). Standard 1.9; hub gate 1,432 passed.
- N1 merged into `develop` (`54b4edc`) and released with standard 1.9 in Nogat `v0.9.0` (2026-12-13). With the releases below the registry's edges say since which versions, and Archiwista routes `archiwista schedule list` (HUB-2.9).
- O1 (2026-12-13): Obserwator `v3.10.0` (tag `25791e3`, its ADR-056): every scheduled download is one `store sync` call, with `--pace-minutes`, `--dns-wait-minutes` (also of `store check`) and `--last-years`; a harvest of every station records itself in `extra.capture.harvest` of its answers' sidecar (of `cz.chmu.hydro_recent` also its gaps) and, without `--start`, asks the days since the last whole harvest it records (at most 40); PIG-PIB's chemistry and watch list asked once a week; `deploy/obserwator-jobs.sh` keeps only `build` (timer `obserwator-build`, with the spool's copy to `<data_dir>/backup/obserwator-spool` and the optional push of the data root) and `current`, its `evening`, `night` and `weekly` removed. Gate 5,923 passed.
- A1 (2026-12-13): Archiwista `v0.8.0` (tag `e49363c`, its A-ADR-065; Obserwator pinned at `v3.10.0`): `[[schedule]]` tables of `config.toml` run each producer's command as a `download` job of the actor `scheduler` (`when` in systemd's `OnCalendar` syntax with a named zone, `after`, `catch_up`, `enabled`; a running entry not started twice); the tab „Harmonogram” of „Zadania” and `GET`, `POST`, `PUT`, `DELETE /schedule` for administrators with `schedule.manage`, each entry checked against its producer's catalog; `archiwista schedule list|reload`; `archiwista doctor` checks the schedule; `[schedule_alert] command` on a failed run or two `partial` in a row. Its CI of `develop` (run 49079851109) the gate. Not deployed; W1 is the author's, with the move of [`2026-12-12-archiwista-on-magazyn.md`](2026-12-12-archiwista-on-magazyn.md).
