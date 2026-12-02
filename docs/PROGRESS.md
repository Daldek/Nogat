# Progress

Audited on 2026-11-15 against Nogat's `develop` (`c9a0516`), updated 2026-11-16 by the
candidate's lock, `verify-candidate`, the integration run, the members' releases, Nogat's
release `v0.1.0` with standard 1.0 (`std-1.0`, 2026-11-17), the closed set `kaczawa`/`2026-1`
and the `origin/develop` of the projects after `git fetch`, on 2026-11-22 for Nogat `v0.2.0`
(`std-1.1`), on 2026-11-25 for `v0.3.0` (`std-1.2`) and `v0.4.0` (`std-1.3`), on 2026-11-28 for `v0.5.0` (`std-1.4`), on 2026-11-29 for `v0.6.0` (`std-1.5`), on 2026-11-30 for the round after it (Obserwator `v3.4.0` and `v3.4.1` deployed, the members' `develop` after the merges of 2026-11-29) and on 2026-12-02 for `v0.7.0` (`std-1.6`); release-set pins by `set check`.
History is the git log, the CHANGELOG and each plan's Results (DOC-6.1). IMGWTools is
called Obserwator from v3.0.0 (ECO-057); its local checkout may still be the directory
`IMGWTools`.

## Deployment and storage (author's decision 2026-11-15)

- **Archiwista store `agent-tmp`** ("Magazyn agent-tmp") on NAS: CIFS mount at /mnt/magazyn/agent-tmp (//magazyn.local/agent-tmp), holds:
  - kartograf = /mnt/magazyn/agent-tmp/hydroni/kartograf (kartograf-store/1)
  - obserwator raw = /mnt/magazyn/agent-tmp/obserwator (2825 archives, moved from ~/data/obserwator-target/raw)
  - project kaczawa = /mnt/magazyn/agent-tmp/hydroni/projekty/kaczawa (area 792 km², set 2026-1 closed 2026-11-15T00:00:04Z: 194 NMT sheets, 10 BDOT10k counties, 1 HSG raster, no PGW units file)
  - BDOT10k counties and unpinned data also held
  - NAS usage: 66 GB of 300 GB
- **Obserwator data** (processed, local, served fast) = ~/data/obserwator-310/data (Obserwator 3.1.0 layout, since 2026-11-23; the 3.0 root moved to `/data/nmt/deploy-backup-2026-11-22/obserwator-target-data`)
- **Patch releases deployed 2026-11-18** (the author's approval; as on 2026-11-16: checkouts detached at the tags, venvs `uv sync --locked --all-extras --reinstall-package <pkg>`, then the unit restarted; each smoke-checked on 127.0.0.1 and its public host):
  - Hydrolog `v0.8.1`, Obserwator `v3.0.1` and Archiwista `v0.3.1`, each superseded by the deployments below (their rollbacks in `~/data/deploy-2026-11-22/ROLLBACK.md`)
  - Hydrograf `v0.5.1` on :8080 (`~/workspace/Hydrograf` detached at the tag; image `hydrograf-api:latest` rebuilt with Kartograf 0.8.1, Obserwator 3.0.1, Hydrolog 0.8.1; no migration, no new variables); the hydrograph of a daily step gives the Polish notice `uh_substeps`; Hydroni :8081 unchanged (stopped 2026-11-28, below). Production keeps the data of Archiwista's set `kaczawa/2026-2` it took on 2026-11-17 (backup in `/data/nmt/hydrograf-backup-2026-11-17/`); the staging instance `hgstaging` that cut it was removed on 2026-11-18 (the author's decision: containers, volume `hgstaging_postgres_data`, worktree `~/workspace/Hydrograf-staging`, `~/data/hydrograf-staging`), and its README, cut scripts and logs are kept in `/mnt/magazyn/agent-tmp/archiwum-2026-11-18/hydrograf-staging/`
- **The round's releases deployed 2026-11-22/23** (the author's approval „Jeżeli wszystko przejdzie, to masz zgodę na wdrożenie na produkcję”; rollback commands in `~/data/deploy-2026-11-22/ROLLBACK.md`, backups in `/data/nmt/deploy-backup-2026-11-22/`):
  - Hydrolog `v0.9.0` (`hydrolog-gui.service`, `~/workspace/Hydrolog-gui`, was `v0.8.1`); a GUI computation answers `formula_versions`
  - Hydrograf `v0.6.0` (image rebuilt, was `v0.5.1`; image `hydrograf-api:rollback-2026-11-22`, `hydro_db` dump; no migration). Production's `hydro_api` runs `docker-compose.yml` + `docker-compose.override.yml` (`./backend` bind-mounted, `--reload`), not the prod overlay, which needs `secrets/db_password.txt` absent here: a checkout reloads the old image at once (about 10 min unhealthy on 2026-11-22), so check out and recreate together. A 137 km² hydrograph takes about 150 s, beyond nginx's 120 s (504 through the GUI), the same on `v0.5.1`: Hydrograf's backlog (jobs since `v0.7.0`, deployed 2026-11-28)
  - Obserwator `v3.1.0` in a parallel install: `obserwator-public.service` from `~/data/obserwator-public/app-310` with Hydrolog `v0.9.0` in `~/data/obserwator-public/hydrolog-090` (`OBSERWATOR_HYDROLOG_COMMAND`); the data root built from the raw root by `~/data/obserwator-310/build.sh` (7 series, catalogs IMGW 3,811 and CHMU 2,486 stations, analyses of 3,240 + 2,321 stations, 0 problems; 9.5 h, 4.2 GB). `app-target` and `~/workspace/Hydrolog-obs` are no longer used; only 3.1.0 runs `store sync` on the raw root
  - Archiwista `v0.3.3` (`~/data/archiwista-public/app`, was `v0.3.1`) with Kartograf 0.8.2 and Obserwator 3.1.0; `obserwator_data` points at the new root; `reindex --store agent-tmp` 1,645 s, the 27 versions of the old root marked missing, none pinned (all 3,336 pins are Kartograf's)
- **Deployed 2026-11-27** (the author's approval „ok, obserwator.capture wg rekomendacji” and the approved plan `2026-11-27-state-services-class.md`; rollback in `~/data/deploy-2026-11-27/ROLLBACK.md`, backups in `/data/nmt/deploy-backup-2026-11-27/`): Archiwista `v0.4.2` (index completed in place, `doctor` 0 errors), then Obserwator `v3.3.0` and the same day `v3.3.1` (`app-331`, Hydrolog `v0.10.0` in `hydrolog-0100`), the data root unchanged.
  - `[obserwator.capture]` in `~/.config/nogat/nogat.toml`: hydro.imgw.pl's four backend sources `public` (E2). `meteo_details` and the IMGW catalog (3,811); PIG-PIB's staging imported, catalog 3,505 points, readings (1,255 stations) and hourly series of 2015-03…2026-11 built month by month (about 75 s and 5.2 GB each). Timers: `obserwator-current` and `obserwator-backup` on; the first monthly backup to `/mnt/magazyn/agent-tmp/backup` runs (slow over CIFS); the first backfill (`night --start 2026-10-19`, unit `obserwator-backfill-2026-11-27c`) ended 2026-11-28 23:33 (exit 0, 5.4 GB peak) and turned on `obserwator-night` (02:30) and `obserwator-telemetry` (06:45). S0's `pig-capture*` timers stay until the first whole month is captured and imported; since 2026-11-27 S0 also captures `mwp_auto`'s table 1 (water temperature and pressures; the PIG plan's question 6, amended), which Obserwator does not read yet. Telegram notifications (the author's request of 2026-11-27, bot `@Skryba_ai_bot` to his private chat; token and chat id in `~/.config/nogat/secrets/telegram.env`, 0600; scripts in `~/.local/lib/nogat-notify/`; removal in `ROLLBACK.md`): a failed `obserwator-night`, `-telemetry` or `-backup` (`OnFailure=notify-telegram@%n.service`); `obserwator-public`, `obserwator-api`, `archiwista-public` or `hydrolog-gui` down for good (5 starts in 10 minutes end the restarts, then `OnFailure=`); `nogat-daily-check.timer` at 08:00 reports a job that did not run in its period, silent otherwise; `nogat-traffic-summary.timer` at 10:00 sends the last closed UTC day of Obserwator, Hydrolog and Hydrograf (their `stats.jsonl`, the requests, 429 and 5xx of their access logs, new „Zgłoś uwagę” reports); Hydroni and Archiwista keep no daily totals; `obserwator-current` is left out (the author).
  - The first timed night (2026-11-29 02:30–07:30) succeeded: IMGW-PIB `hydro_operational` 910 stations, 1,728 requests, 0 failed; ČHMÚ `hydro_recent` 547 stations, 1,095 requests, 0 failed; 5.4 GB peak; telemetry 06:45–06:51; weekly backup 07:00–07:56 to `/mnt/magazyn/agent-tmp/backup/obserwator/weekly/2026-11-29`. The PIG-PIB build warned of 5 measurement points absent from its points catalog (9390, 9551–9554): checked that day, PIG-PIB publishes their readings (9553 „II.1887.1 Stamirowi” and 9554 „II.1688.1 Boreczek” also hourly since July 2026) but not the points in `mwp/MapServer/0` or `mwp_auto/MapServer/0` under any key, while Obserwator's catalog copy of 05:49Z equals the live 3,505 points, so a publication gap at PIG-PIB, no refresh to run; the depths are kept without H n.p.m. until PIG-PIB publishes them (the daily telemetry run then picks them up); not reported to PIG-PIB (the author, 2026-11-29); the hourly build drops their H_asl without the warning, an Obserwator gap for its next release ([Obserwator#4](https://github.com/Daldek/Obserwator/issues/4)).
- **Deployed 2026-11-28** (the author's approval „Zrob wdrozenie calosci”, after Obserwator's night build; rollback in `~/data/deploy-2026-11-28/ROLLBACK.md`, backups in `/data/nmt/deploy-backup-2026-11-28/`): Archiwista `v0.4.3` (`~/data/archiwista-public/app`, was `v0.4.2`; index and state copied; `doctor` 0 errors); Hydrolog GUI `v0.10.1` (`~/workspace/Hydrolog-gui`, was `v0.9.0`; old venv copied); Hydrograf `v0.7.2` (was `v0.6.0`; image `hydrograf-api:0.7.2` built from `git archive`, `hydrograf-api:rollback-2026-11-28`, `hydro_db` dump 110 MB, no migration; downtime about 7.6 s; `/api/v1` with hydrograph and network as jobs, so the old 504 of a long hydrograph through nginx is gone; the delineation's outlet is now the lower end of the segment, by design (E7-GAP-04, `57901ef`), area unchanged 149.7772 km²; Cloudflare Access covers `/api/v1/admin/*` since the author changed `api/admin/*` to `api*/admin/*` the same day, verified (Status, Admin panel))
- **Deployed 2026-11-29** (the author's approval „zrob wdrozenie nowych wersji”, after the first timed Obserwator night; rollback in `~/data/deploy-2026-11-29/ROLLBACK.md`, backups in `/data/nmt/deploy-backup-2026-11-29/`): Obserwator `v3.3.2` as the parallel install `app-332` (`app-331` kept), every user unit switched (public, api, backup, night, current, telemetry), Hydrolog of its analyses still `hydrolog-0100`, downtime at most 15 s; the hourly chart's live tail now readable (End shows „H (pobrane teraz…)”); Archiwista `v0.4.4` (`doctor` 0 errors, about 13 s); Hydrolog GUI `v0.10.2` (about 4 s); Hydrograf `v0.7.3` (image `hydrograf-api:0.7.3`, rollback image `hydrograf-api:rollback-2026-11-29`, `hydro_db` dump 110 MB, no migration, only `api` recreated, about 7 s; delineation unchanged 149.78 km²).
- **Deployed 2026-11-29, second round** (the author's approval „Wydać Obserwator v3.4.0 i wdrożyć”; rollback in `~/data/deploy-2026-11-29b/ROLLBACK.md`, backups in `/data/nmt/deploy-backup-2026-11-29b/`): Obserwator `v3.4.0` (released that day outside a release set: #4, the intervals' O1, CAMELS-PL's step 3) as the parallel install `app-340` (`app-331`, `app-332` kept), all six user units switched; downtime GUI about 11 s, REST about 3 s; everything served before still served unchanged; CAMELS listed as a provider (with `pl.camels.forcing_g2dc_daily`) though production holds no CAMELS-PL data yet, no card or line shown; E-OBS's datasets hidden (`e_obs` off). The intervals' D1 done: `obserwator-analyses-2026-11-29` (transient user unit, Hydrolog `0.10.0` of `hydrolog-0100`, 3 workers, 14:43–22:38, exit 0, output `~/data/obserwator-310/out-analyses-2026-11-29.json`) recomputed all 5,561 stations: IMGW-PIB `analyses/versions/pl.imgw/2026-11-29_c0224175` (3,240 stations, 83,248 results ok, 1,456 failed against 1,472 on 2026-11-23) and ČHMÚ `cz.chmu/2026-11-29_a9359fa9` (2,321, 66,785 ok, 1,126 failed against 1,143), the failures as before short or incomplete series (`low_flow.Q`, rating curves, trends, quantiles of few years); intervals stored in 1,061 of 1,101 IMGW-PIB and 747 of 777 ČHMÚ `flood_frequency.Q` results and every `duration_curve.Q`; the GUI took both versions without a restart, and the public „Ekstrema” show the band, „PU 95 %” and the 95 %/68 % switch for Warszawa-Bulwary 152210170 and Labský důl 0-203-1-000400 (screenshots `extremes-imgw.png`, `extremes-chmu.png` beside the rollback). The 2026-11-23 versions stay in the data root.
- **CAMELS-PL catchments on production 2026-11-29** (the author's approval „zrob to”; rollback in `~/data/deploy-2026-11-29b/ROLLBACK.md`): Kartograf `0.9.0` (app-340's venv) downloaded CAMELS-PL 2.1.0's `hydro/pl_camels` into the store `agent-tmp` (`pl_catchments.gpkg` 95.7 MB, `pl_gauging-stations.gpkg`, about 56 MB of range reads; Archiwista sees them after its next `reindex`); `obserwator catchments build` (unit `obserwator-catchments-2026-11-29`, 408 s, 858 MB peak) published `catchments/versions/imgw_catchments/2026-10-07_f002980a`: 869 catchments, 3 repaired, 11,597 upstream pairs; the public GUI took it without a restart (Krzyżanowice 5,883.5 km², 11 upstream). Open, in Obserwator [#8](https://github.com/Daldek/Obserwator/issues/8): the public sources dialog shows CAMELS-PL's L with its placeholders unfilled („CAMELS-PL <version> (Brzezińska i in., <year>), https://doi.org/<doi>”), while the station panel and the strip are filled, and the catchments lack LP. CAMELS-PL's attributes (`store sync` of the release, `store catalog --provider CAMELS`) are not on production.
- **Deployed 2026-11-30** (the author's approval „Zrób wdrożenie v3.4.1”; rollback in `~/data/deploy-2026-11-30/ROLLBACK.md`, backups in `/data/nmt/deploy-backup-2026-11-30/`): Obserwator `v3.4.1` (item 16: #7, #8, #9, the 68 % labels) as the parallel install `app-341` (`app-331`, `app-332`, `app-340` kept), all six user units switched at 18:30; downtime GUI about 12 s, REST about 3 s; shapely 2.2.0 with GEOS 3.14.1 were already in `app-340` (v3.4.0's lock), so the freeze differs only in the app's path; `deploy/` unchanged, `nogat.toml` untouched, no analyses rebuild (Hydrolog `0.10.0` of `hydrolog-0100`). REST serves what it served (providers and datasets unchanged); the GUI no longer lists CAMELS and `pl.camels.forcing_g2dc_daily` without their data on this root, nor E-OBS's and G2DC-PL+'s lines, and gives CAMELS-PL's L filled from the catchments with LP (#8). `obserwator catchments build` (unit `obserwator-catchments-2026-11-30`, app-341, Nice 10; `--check` `newer` before, `current` after; 18:33–18:38, 257 s, 1.45 GB peak) published `catchments/versions/imgw_catchments/2026-10-07_8943cec7`: method 2 of #7, 869 catchments, 3 repaired, 11,597 upstream pairs, LP among its lines; the GUI took it without a restart, REST at once; `2026-10-07_f002980a` stays in the data root (app-340 reads method 2 too, so a program rollback leaves the catchments). Smoke on `obserwator-test.debever.pl` in headless Chromium, no page errors: Krzyżanowice 149180010 with the strip „CAMELS-PL 2.1.0, CC BY 4.0 · Dane CAMELS-PL zostały przetworzone”, L and LP in full in „Źródła i warunki”, and one line where Branice, Chałupki and Krzyżanowice share the divide (Chałupki's outline off Krzyżanowice's line within 200 m of it: 12.2 km in `f002980a`, 0.4 km in `8943cec7`); PIG-PIB point 2179's readings; Kłodzko 150160180's „Ekstrema” with „68 % (górna granica 84 %)” and „PU 68 %: 570–952 (górna granica jednostronna 84 %)” (screenshots beside the rollback). The night of 2026-12-01 is the first on `v3.4.1`.
- **Hydroni stopped 2026-11-28** (the author: „Instancja Hydroni Hydrografa jest do wylaczenia, bez usuwania danych.”): `docker compose -p hydroni stop` (`DOCKER_HOST=unix:///var/run/docker.sock`); `hydroni_nginx`, `hydroni_api`, `hydroni_db` Exited, restart policy `unless-stopped` changed to `no`; 127.0.0.1:8081 closed, production :8080 answers 200. Kept: volume `hydroni_postgres_data`, `~/workspace/Hydrograf-hydroni`, `~/data/hydrograf-hydroni/` (config, secrets, tiles, hydro, cache), `/mnt/magazyn/agent-tmp/Hydroni/hydrograf/`, `/mnt/magazyn/agent-tmp/hydroni`. Rollback: `docker update --restart=unless-stopped hydroni_nginx hydroni_api hydroni_db`, then `docker compose -p hydroni start` in the worktree. The tunnel's ingress for `hydrograf-hydroni.debever.pl` is in the Cloudflare dashboard (token-run tunnel), its removal the author's step; until then the host gives an origin error
- **Deleted** in cleanup: test stores and e2e outputs; Hydrograf cache (12 GB old layout); data/nmt.pre-recut. On 2026-11-18 `/` was full (0 B free, the meteo series build failed): the pytest temporary data of the gates, the venvs of `release-sets/*`, the checkouts of `set verify` and Docker's unused build cache were deleted, the scratch of 2026-11-01 to 2026-11-15 in `~/data/tmp`, the gates' logs, `~/tmp/nogat-run-2026-11-16`, `~/tmp/release-2026-11-16` and `~/workspace/archiwista-scratch` moved to `/mnt/magazyn/agent-tmp/archiwum-2026-11-18/` (the share keeps no symbolic links); 46 GB free after. Left in `~/data/tmp` because their copy is incomplete: `arch-tidy`, `h1-smoke`, `kclean`, `o1`, `o2` and two Firefox profiles (about 3 GB)
- **Backups** retained: `/data/nmt/deploy-backup-2026-11-22/` (before the deployment of the round: `hydro_db`, Archiwista's index, state and settings, the old Obserwator data root), image `hydrograf-api:rollback-2026-11-22`; `/data/nmt/deploy-backup-2026-11-18/`, image `hydrograf-api:rollback-2026-11-18`; `/data/nmt/deploy-backup-2026-11-16/`, image `hydrograf-api:rollback-2026-11-16`; ~/data/archiwista-public/backup-2026-11-14-v1/ and earlier ROLLBACK.txt

## Status

| Component | State | Note |
|---|---|---|
| Long jobs (DEV-17.6, ECO-073) | done | merged 2026-11-15 (`c0a9f36`); long-running tasks run as user systemd units outside the agent's session |
| Standard 1.0 | done 2026-11-17 | `std-1.0`, with `v0.1.0`; the changelog of `standards/README.md` lists it |
| Standard 1.1 | done, in 0.2.0 | `std-1.1`; the changelog of `standards/README.md` lists its changes |
| Standard 1.2 | done, in 0.3.0 | `std-1.2`, 2026-11-25; the changelog of `standards/README.md` lists its changes |
| Standard 1.3 | done, in 0.4.0 | `std-1.3`, 2026-11-25; the changelog of `standards/README.md` lists its changes |
| Standard 1.4 | done, in 0.5.0 | published to `main` with `v0.5.0` on 2026-11-28, its merge commit tagged `std-1.4` (HUB-6.1): the source classes `state` (IMGW-PIB, ČHMÚ, PIG-PIB) and `other`, `nmhs` gone (ECO-092 amended, ECO-096); Windows not blocking in any repository (DEV-3.6, DEV-7.7, REL-6.5, REL-7.1, ECO-035, ECO-097); the changelog of `standards/README.md` lists them. With it the K1 fix of the kit's `nogat-command-form.js` (Hub gate and CI), within kit 1.3.0, whose version stays |
| Standard 1.5 | done, in 0.6.0 | published to `main` with `v0.6.0` on 2026-11-29, its merge commit tagged `std-1.5` (HUB-6.1): one Access pattern `/admin`, `/admin/*` and `/api*/admin/*` for the admin API of every version (DEV-15.13, ECO-098); kit 1.4.0, whose chart readout steps over every series it reads, takes its box's side by its measured width and shows no value in a gap, with the K1 fix (DEV-15.16, ECO-090, ECO-099); the changelog of `standards/README.md` lists them |
| Standard 1.6 | done, in 0.7.0 | published to `main` with `v0.7.0` on 2026-12-02, its merge commit tagged `std-1.6` (HUB-6.1): ECO-100, CAMELS-PL's L is the citation its data description asks for, LK on the strip (DEV §20, DEV-20.4, DEV-20.5, DEV-20.12); no kit file changed, regulamin 1.1; Kartograf 0.10.0 and Obserwator 3.5.0 write it; the changelog of `standards/README.md` lists it |
| Registry and schema | done | `ecosystem.yaml`, `schemas/ecosystem.schema.json` (profiles `tool`, `app`, `hub` and `plugin`); `routes` name the commands of every tool's integration branch (HUB-2.9) |
| `validate`, `map`, `agents`, `deps`, `drift`, `standard`, `set` | done | `scripts/ecosystem.py`, errors by the registry (HUB-4.8); `drift` also reports the projects' copies of the schemas, the error registry, `nogat_logging.py`, `nogat_formulas.py`, the tokens, the marks and the kit (HUB-4.1, DEV-15.6) |
| Hub gate and CI | done | `scripts/gate.sh` on `uv.lock`, tests in `tests/` (unit, integration, contract, browser). K1, a gate test of the kit's `nogat-command-form.js` failing under load (2026-11-27), was a defect of the form, fixed 2026-11-28 with a regression test and released in kit 1.4.0; Hydrolog 0.10.2, Hydrograf 0.7.3 and Archiwista 0.4.4 copy it, Obserwator carries no command form |
| Canonical agent-interface schemas | done | `schemas/agent/`, contract tests (ECO-050) |
| Hand-off schema `nogat-handoff/1` | done | `schemas/exchange/handoff-1.schema.json`, with `node_provenance` (2026-11-10) and the optional `attribution` and `terms_notice` (ECO-060) |
| Server description `nogat-server/1`, job `nogat-job/1` | done, in 0.4.0 | `schemas/exchange/server-1.schema.json` (ECO-094, AGI-6.7) and `job-1.schema.json` (AGI-6.10, ECO-095, merged at `f5f6e67`); served by Hydrograf's `/api/v1` since `v0.7.0` (HG1), by `kartograf server` (K4) and `hydrolog server` (H1), on their `develop` since 2026-11-29 and released in Kartograf `0.10.0` and Hydrolog `0.11.0` (item 21), then by Obserwator from `v3.6.0` (O1) and Latarnik (L1) |
| Data-output convention (ECO-051) | done in Nogat | DEV §19, AGI-3.4; plan `docs/plans/2026-10-24-data-output.md` |
| Generated `AGENTS.md` (HUB-4.3) | done | from the `routes` of the registry, `agents --check` in the gate; the guide links name `main`: they resolve for Nogat and the members of `v0.1.0`, and for Retman and Hydraulik once each is merged there |
| Visual identity and GUI kit (DEV §15) | done | `design/`: tokens, marks, specimen, mockups; kit 1.1.0 in 0.2.0 (app menu, sources strip, hand-off, regulamin and its draft for operators, admin panel; ECO-081), 1.2.0 in 0.3.0 (`screen-lines`, the blocks `camels-pl` and `e-obs`; ECO-086, ECO-087), 1.3.0 in 0.4.0 (base maps, charts, command builder, the lines W, WP and WK, regulamin 1.1; ECO-089, ECO-090, ECO-092, ECO-093; since `1a68cc7` `nogat-basemaps.js` empties the words of MapLibre's stale credit, which Hydrograf's MapLibre move found) and 1.4.0 in 0.6.0 (the chart readout over every series, its box by its measured width, no value in a gap, the K1 fix; ECO-099, the author's consent of 2026-11-29), whose version moves only with the author's consent (REL-1.4); Hydrolog, Hydrograf and Archiwista copy kit 1.4.0 in their releases of `v0.6.0`, Obserwator the 11 files of it its GUI carries. Kit 1.4.1 in 0.7.0 (approved by the author and merged on 2026-11-30): the first-tile watch of `nogat-basemaps.js` reads the tiles' own states, so a base map whose first tile fails while its others load stays; Obserwator's e2e found it in step 2 of the shared base maps; Kartograf, Obserwator, Hydrolog, Hydrograf and Archiwista copy it in their releases of `v0.7.0` |
| Provider attribution and regulamin (DEV §20, ECO-060 to ECO-065, ECO-068, ECO-071, ECO-080, ECO-086, ECO-087, ECO-092, ECO-096) | done in Nogat | CP is exactly „Dane ČHMÚ zostały przetworzone”; old CP lines with details count as CP. DEV §20 is one table of provider lines that DEV-20.4 orders (ECO-087), with CAMELS-PL's, E-OBS's and G2DC-PL+'s lines (ECO-086) in standard 1.2 and PIG-PIB's (ECO-092) in 1.3. Regulamin 1.0, corrected in place (ECO-068, ECO-071; kit 1.0.0) and republished 2026-11-14 (`terms_effective` 2026-11-14) by Hydrograf, Hydrolog and Obserwator; only the author raises its version. One `<nogat-sources>` strip per view in the four GUIs, folded to one line on a phone (ECO-080) in their releases of `v0.2.0`; plans `2026-11-13-provider-attribution.md`, `2026-11-13-gui-terms.md`, `2026-11-13-compact-attribution.md`, `2026-11-13-terms-fix.md`, `2026-11-21-phone-sources-strip.md`. The source classes `state` (PIG-PIB among them) and `other` (ECO-096, 2026-11-27, plan `2026-11-27-state-services-class.md`): N1 done; Obserwator `v3.3.1` released (`78a0653`, merged back into `develop`) and deployed; R1 released in `v0.5.0` |
| Unified logging (DEV-12.4 to DEV-12.9, ECO-066) | done | Nogat, Hydrograf, Hydrolog, Obserwator (GUI, REST server) and Archiwista (step 6, its A-ADR-057, `8573a93`) merged; deleting the journal entries written before the migration waits for the author's root step; plan `2026-11-13-unified-logging.md` |
| Formula reference module (CMP-8.1, standard 1.1) | done, in 0.2.0 | `standards/reference/nogat_formulas.py` and `schemas/formula/card-1.schema.json`, tested against right and wrong toy formulas (CMP-8.2); step 2 of plan `2026-11-18-computation-standard.md`; Hydrolog 0.9.0 copies it. `assert_coverage`, `assert_interval_properties` and `Coverage` (CMP-6.11, ECO-091) in 0.4.0; Hydrolog 0.10.0, the only member with a copy, copies them (Nogat `6920f91`) |
| Admin panel (DEV-15.13, ECO-067) | done | at `/admin/` in Hydrograf, Hydrolog and Obserwator, deployed 2026-11-14; Archiwista has no `/admin/` page: its view „Zgłoszenia” uses `/api/v1/admin/feedback` with its sign-in and `feedback.manage` (step 5 of the plan; a deviation in its CLAUDE.md since `5aced6c`, released in `v0.3.0`); Cloudflare Access on hydrograf-test, hydrolog-test and obserwator-test: `/admin`, `/admin/*` and `/api/admin/*` set by the author on 2026-11-23 (step 6), `api/admin/*` changed to `api*/admin/*` (ECO-098) by the author on 2026-11-28 and verified that day (302 to Access on `/api/v1/admin/status`, `/api/admin/status`, `/admin`, `/admin/`; public pages 200); plan `2026-11-13-admin-panel.md` |
| Info texts (DEV-15.14, ECO-069) | done in Nogat | merged 2026-11-14 (`6e4e71b`); the GUIs revise their texts (Next 1) |
| Regulamin link without a footer (DEV-15.7, DEV-15.8, ECO-070) | done | merged 2026-11-14 (`3a161ca`); Hydrograf, Hydrolog and Obserwator merged and deployed the same day; plan `2026-11-14-no-footer.md` |
| One set of pins (HUB-4.9, REL-6.4) | done for the members | `v0.7.0`: candidate-19, verified by `verify-candidate` (run 46766136632; Linux green on 3.12 and 3.15, macOS red only on members' test races, every failure in `release-sets/v0.7.0/README.md`), at the tags Kartograf `v0.10.0`, Obserwator `v3.5.0`, Hydrolog `v0.11.0`, Hydrograf `v0.8.0` and Archiwista `v0.5.0`. Before it candidate-6 became `v0.1.0`, candidate-10 `v0.1.1`, candidate-12 `v0.2.0`, candidate-15 `v0.3.0`, candidate-16 `v0.4.0`, candidate-17 `v0.5.0` and candidate-18 `v0.6.0`, each set's tags in its `release-sets/v*/README.md`. Retman and Hydraulik differ until they apply a later set |
| Members' releases (REL-2.1, REL-6.6) | done | tags on `main` since 2026-11-16 (Kartograf `v0.8.0`, Obserwator `v3.0.0`, Hydrolog `v0.8.0`, Hydrograf `v0.5.0`, Archiwista `v0.3.0`; `docs/plans/2026-11-16-candidate-5-integration.md`; merged locally without pull requests, `gh` is not installed, with the author's approval); each round's tags are in its set's README and the CHANGELOG; outside a set, Obserwator `v3.2.0` and Archiwista `v0.4.0` on 2026-11-23 (REL-6.6 deviation, carried by `v0.3.0`) and Obserwator `v3.3.1` on 2026-11-27. 2026-11-29: Obserwator `v3.3.2`, Hydrolog `v0.10.2`, Hydrograf `v0.7.3` and Archiwista `v0.4.4` (kit 1.4.0 and the copies of standard 1.4; the CI templates in all but Hydrograf; Obserwator's `series read` no longer aborts at exit, Obserwator#3); Kartograf's and Retman's `develop` synced (kit 1.4.0, error registry 1.4, CI templates), not released; Hydraulik's copies on `feature/sfincs-swmm` behind. Outside a set, carried by `v0.7.0`: Obserwator `v3.4.0` (2026-11-29) and `v3.4.1` (2026-11-30). 2026-12-01, the round of `v0.7.0` (Next 21), every member's next minor with kit 1.4.1 and the error registry of standard 1.5: Kartograf `v0.10.0`, Obserwator `v3.5.0`, Hydrolog `v0.11.0`, Hydrograf `v0.8.0` and Archiwista `v0.5.0`, each pinning its producers' new tags |
| `verify-candidate` (REL-6.5, ECO-077) | done | `set verify` and `.github/workflows/verify-candidate.yml`, on `main` since `v0.1.0`; it verified candidate-7 (after its releases) and every released candidate since candidate-10, the last candidate-19 (`v0.7.0`, run 46766136632), each run in its set's README; candidate-17's run passed on its second attempt after Obserwator#3, fixed in `v3.3.2`. Failed runs (candidate-13, candidate-14, candidate-16's first) were fixed in the member; candidate-6 was verified only on this machine by `set verify` (REL-6.5 deviation) |
| Windows non-blocking (ECO-097) | done | the author, 2026-11-28: „Windowsa traktujemy jako nieblokujacego we wszystkich repo, priorytetem jest Linux.”; DEV-3.6, DEV-7.7, REL-6.5 and REL-7.1 amended; `standards/ci/ci.yml` and `verify-candidate.yml` run `windows-latest` with `continue-on-error`; Obserwator `v3.3.2`, Hydrolog `v0.10.2` and Kartograf's and Retman's `develop` copy the templates; Archiwista's CI runs Linux only |
| Final integration run | done 2026-11-16 | at candidate-5 (`docs/plans/2026-11-16-candidate-5-integration.md`): every member passes in the candidate's environment and on its own lock except the known failures C1 to C6, and C7 came up in the gate of Obserwator's release commit; all are left to the next releases by the author's decision (Kartograf: `obserwator-data.json` not a store; Archiwista: a umask-dependent test and two Firefox 159 crashes with the set's Playwright 1.65.2; Obserwator: a test that depends on the length of `TMPDIR`) |
| Nogat's version (ECO-076) | done, 0.7.0 | `v0.7.0` 2026-12-02 with `std-1.6`, the release set `release-sets/v0.7.0/` (REL-6.6); `v0.6.0` 2026-11-29 with `std-1.5`; `v0.5.0` 2026-11-28 with `std-1.4`; `v0.4.0` 2026-11-25 with `std-1.3`; `v0.3.0` 2026-11-25 with `std-1.2`; `v0.2.0` 2026-11-22 with `std-1.1`; `v0.1.1` (`a973bf0`) 2026-11-20, the patch release set from `main` (REL-2.4), merged back into `develop`; `v0.1.0` 2026-11-17; `1.0.0` only by the author's decision (HUB-7.4) |
| `nogat` package (HUB §7) | planned | not in `v0.7.0`: the set installs as an environment, `uv sync --locked --no-dev --python 3.12` in `release-sets/v0.7.0/`, not with `uv tool install` (ADOPTION_PLAN 5.4; a deviation from HUB-7.1, HUB-7.2 and REL-6.1, CLAUDE.md); no member has a publish workflow (REL-2.1 step 5) |

## Next

1. Info texts of a GUI (ECO-069, DEV-15.14, example in `design/README.md`):
   Hydrograf, Hydrolog, Obserwator and Archiwista revise their „(i)” texts,
   help popovers and „Objaśnienie metod” to it, method detail beyond about
   400 characters moving to their guides.
2. Unified logging: deleting `claude-agent`'s user journal, with the
   mockup's 673 lines of client addresses, waits for the author's one root
   step (`docs/plans/2026-11-13-unified-logging.md`, „Journal entries
   written before the migration”).
3. Station data and analyses (ECO-059, plan
   `docs/plans/2026-11-12-station-data-and-analyses.md`, approved
   2026-11-13): N1 done; next Hydrolog's H1 to H4 under its own plan, then
   R1, O1 to O4 and Obserwator's GUI plan. Deferred: IMGW-PIB's terms
   (question 4; the author, 2026-11-28: „Pytania o warunki i przeglad regulaminu na razie odkladamy. Runbookiem zajme sie pozniej.”).
4. Follow-ups owned by the members, each in its own session:
   - Hydrograf re-processes its production from Archiwista's project
     `kaczawa` (H2 and S5 of 7; the admin-panel store re-processing the
     author deferred on 2026-11-15 to after the first joint release). Its
     set `2026-2` was built in the web interface by the plan's A5 and
     closed by `piotr` on 2026-11-17 (an agent's session on the author's
     request): four calls, 222 pins, the inputs of `2026-1` with the PGW
     units of the area (`hydro/pl_pgw`, 2023-09-15). The bootstrap has no
     cut to the area (`--units` is ADR-071's processing, the same results):
     the staging instance `hgstaging` (127.0.0.1:8083, v0.5.0; its README
     in `~/data/hydrograf-staging/`) gave 981.5 km² at 10 000 m² with 594
     outlets. Cut on 2026-11-17 by the runbook's scripts as production was
     (kaczawa2's K3–K12, adapted: the project's area as the boundary, and
     the 10 km² outlet segment cut to it because it runs on past the
     outlet), it equals production: the stream tables per threshold
     (792.009 km², one outlet), the land cover, `bdot_streams`, the
     depressions and every probe point. It differs in the soil groups
     (B 90.98 / C 8.66 % against 90.78 / 8.86 %, the set's raster) and the
     PMAXTP grid of the mosaic's box (depths up to about 0.75 % higher).
     Production took these data on 2026-11-17 (Deployment and storage);
     the cut belongs in Hydrograf (S5), so a later re-processing needs no
     hand-run scripts.
   - Obserwator: the user unit `chmi-night` (2026-11-16/17,
     `~/tmp/chmi-night/`) downloaded the daily archives of the 2,474 ČHMÚ
     stations into the raw root (41,271 files, none failed), built
     `cz.chmi.hydro_daily` and rebuilt the analyses with Hydrolog 0.8.0;
     the defects it found went into Obserwator `v3.0.1` and Hydrolog
     `v0.8.1`, and `cz.chmi.meteo_daily` was built on 2026-11-21
     (Deployment and storage). Obserwator's copies in `schemas/nogat/` are
     those of `std-1.1` (its D6,
     `docs/plans/2026-11-04-obserwator-agent-contracts.md`).
   - Left from the patch round of 2026-11-17 (git history of this file):
     Hydrograf's E3-04 (needs the author's amendment of its ADR-083) and its
     PROGRESS Next 17; Archiwista's E2-05 (needs a geometry-countries API of
     Kartograf), its e2e success path of the map's „Ustaw jako obszar
     projektu…” no longer exercised, and the flaky
     `test_verify_runs_offline_and_marks_each_pin_while_network_jobs_say_why[firefox]`
     and `test_worker_logs_warnings_and_errors_as_app_records_and_deletes_nothing`.
   - Minors planned on 2026-11-17: Hydrograf E3-02, E3-03, E5b-02, E5b-04;
     Kartograf E2-09/KH; Archiwista E2-10, E7-02; Hydrolog's rating-curve
     periods from detected stage shifts at a steady discharge, with
     gauge-zero changes the user may give (Obserwator's report #3; IMGW-PIB
     publishes only the current gauge zero, and its archived Q are
     homogenised); Obserwator shows or hides the unreliable periodic curves
     with a warning, its station card saying IMGW's daily Q come from IMGW's
     own rating curves. Steps 7 and 10 of the computation standard
     (`2026-11-18-computation-standard.md`). Deleting the branches
     `feature/verify-candidate` and `chore/candidate-6` is the author's.
5. Retman and Hydraulik join a later set (ECO-074): each applies its pins
   and does step 4 of `docs/plans/2026-11-03-numbering-from-main.md`
   (references and the emitted `standard_version`; Hydraulik's
   `feature/sfincs-swmm` still copies `standard_version` 2.1) before its
   next merge into `main`; Hydraulik's code is on `feature/sfincs-swmm`.
   The plan's other steps are done: 1 to 5 for Nogat and the members of
   `v0.1.0`, 6 with `std-1.0`.
6. Archiwista `v0.3.0`, released 2026-11-16 in the first joint release,
   holds v0.3, v0.4 and the projects (decision D2 of
   `docs/plans/2026-10-31-archiwista-projects.md`).
   Deferred: the author's three-computer run of its v0.4 LAN runbook (the author, 2026-11-28: „Runbookiem zajme sie pozniej.”). Gaps found
   in use: Kartograf KD-3/KD-4 (Archiwista's „U źródła” offers only nmt, nmpt
   and laz) and KH (plans show no size); Kartograf's LAZ sidecars carry no
   survey work, so Archiwista's „pobrane” badge never matches LAZ (a
   `request` issue for Kartograf, not filed).
7. Archiwista's sets as Hydrograf's only Kartograf input
    (`docs/plans/2026-11-02-archiwista-sets-for-hydrograf.md`): A1 to A5 and
    H1 done; A4 and A5 as the project `kaczawa` and its set `2026-1`, closed
    2026-11-15 (Deployment and storage). H2 and S5 are next: the staging
    re-processing of 4.
8. Visual identity (`docs/plans/2026-11-01-visual-identity.md`): step 5,
    Archiwista's copy of `tokens.css`, is not on its `develop` (it ships the
    kit). GUI platform stage 2 is Latarnik: plan `docs/plans/2026-11-24-latarnik.md`,
    approved 2026-11-24; N1 (`f5f6e67`, ECO-095) in standard 1.3; HG1 in Hydrograf `v0.7.0` (ADR-091) and N2's
    part for it merged (`ff18ee8`): the registry's Hydrograf on `/api/v1`, Hydrolog's REST planned, no `nogat.gui`;
    H1 merged into Hydrolog's `develop` on 2026-11-29 (`c6eb55f`, not released; item 17); N2's Hydrolog part (`interfaces.rest`) with its release; its repository is the author's to create.
9. Retman's evaluation rows of the operations added for Kartograf,
    Obserwator and Hydrolog are unmeasured: no model server on this machine.
10. Hydrograf without IMGW-PIB, a to-do that the first joint release
    unblocks; no code before the plan's `Approved:` line (DEV-17.4): draft
    plan `docs/plans/2026-11-14-independence-from-imgw.md` (`Approved:
    pending`) with the research
    `2026-11-14-independence-from-imgw/era5-instead-of-pmaxtp.md`; the
    author's decisions of 2026-11-14: non-commercial today, so PMAXTP stays;
    then D (user rainfall), R (ERA5/CERRA × published coefficients from
    IMGW-PIB HVD gauges), A as its check, C only on demand; a written
    question to IMGW-PIB before any commercial start.
11. Operator's instance (`2026-11-21-obserwator-instance.md`, approved):
    steps 1–5 in Obserwator `3.1.0` and Nogat `0.2.0` (ECO-079, Obserwator
    ADR-025; kit `1.1.0`); step 6, the provider fed by files, is in Obserwator
    `v3.3.0` (its ADR-033; the author, 2026-11-22). The lawyer's review of the operator's
    draft regulamin is deferred (the author, 2026-11-23, an actual deployment
    at a client first; 2026-11-28) and blocks no release.
12. Obserwator `v3.2.0` and Archiwista `v0.4.0`, released 2026-11-23 outside a release set, carried by `v0.3.0`:
    the plans `2026-11-16-operational-series.md` and `2026-11-20-hydromet-providers.md` (approved 2026-11-23 by
    Fable for the author, review `~/workspace/wt/logs/fable-obserwator-3.2.0.md`), their Results. Production (D1)
    is the author's: Archiwista `0.4.0` first, then Obserwator `3.2.0`, `[obserwator.capture]`, the first backup,
    the timers, the backfill. Released 2026-11-25: Obserwator `v3.3.0` (the provider fed by files; Gdańskie Wody
    built and off by default, the question of its terms deferred by the author on 2026-11-28), Hydrolog `0.10.0`; CAMELS-PL in `v3.4.0` (2026-11-29; Kartograf's product is in `v0.9.0`; its catchments on production, its attributes not, Deployment and storage). PIG-PIB's groundwater monitoring in Obserwator `v3.3.0` (plan `docs/plans/2026-11-24-pig-groundwater.md`; approved 2026-11-24 by Fable for the author, review `~/workspace/wt/logs/fable-pgi-groundwater.md`): the points, the monthly readings (verified; each publication captured before the service replaces it) and the hourly automatic measurements (operational, by `OBJECTID` watermark) of `cbdgmapa.pgi.gov.pl`'s `hydrogeologia/mwp` and `mwp_auto`; provider `PIG`, class `other`, CC BY 4.0 by dane.gov.pl's record 170; the lines W, WP, WK and the terms line RW (ECO-092, DEV-20.13). S0, the operator's interim capture, runs since 2026-11-24 outside every store into the staging `/mnt/magazyn/agent-tmp/obserwator-staging/pig/`: the user timers `pig-capture.timer` (daily 07:15), `pig-capture-backfill.timer` (the backfill of `mwp_auto`, nightly) and `pig-capture-backup.timer` (the weekly copy, Sunday 07:30); O4 imports it. O1 to O6 are released (its ADR-035); O4's smoke on the real staging (2026-11-25): the check 46 s, the import 108 s at a peak RSS of 248 MB, a second import `unchanged` in 54 s; the hourly series of 2026-01 to 2026-07, 743 stations, about 60 s a month at a peak RSS of 5.4 GB (watch the night job's memory). A1 (Archiwista's lines) and D1 (production) open.
13. Large basins in one Hydrograf instance: plan `docs/plans/2026-11-16-large-basins.md` (merged into `develop` at `160db1d`), approved by the author on 2026-11-24 with his answers to Fable's review (`~/workspace/wt/logs/fable-large-basins.md`): the network's topology, then parts of whole JCWP within 90 M grid cells checked before any bootstrap, several basins in one database, the cell size his per basin (5 m for the Barycz and the Bóbr). Hydrograf `0.9.0`, after `0.7.0`'s small steps and `0.8.0`'s MapLibre move.
14. Interval estimation beside point estimation (Obserwator feedback #13): plan `docs/plans/2026-11-24-interval-estimation.md`, approved by the author on 2026-11-24 with the answers to its questions 1 to 6, reviewed by Fable on 2026-11-24 (`~/workspace/wt/logs/fable-interval-estimation.md`): Hydrolog computes the intervals of the flood, precipitation and low-flow quantiles (a parametric bootstrap of the L-moments fits, KZGW 2017's delta method of the maximum-likelihood fits) at 95 % and 68 %, Obserwator stores both and shows them, selectable, as bands and „[dolna–górna]”; N1 first, then Hydrolog `0.10.0`, then Obserwator (`v3.4.0` or `v3.5.0`, whichever first runs Hydrolog `0.10.0`), one `analyses build` after both. N1 (2026-11-25: CMP-2.3, CMP-6.11, an exact coverage within three Monte Carlo standard errors with the seed fixed once, the plan amended that day; ECO-091 and `assert_coverage` in the reference module) is in standard 1.3 and H1 in Hydrolog `v0.10.0`; O1 released in Obserwator `v3.4.0` and D1 done on 2026-11-29 (Deployment and storage), so the plan's steps are all done; the labels of the 68 % level are an open question below.
15. Approved by the author on 2026-11-24 after Fable's reviews (`~/workspace/wt/logs/fable-{unified-charts,qgis-plugin,latarnik,shared-base-maps,hydrograf-maplibre}.md`), merged into `develop`: `docs/plans/2026-11-24-unified-charts.md` (one chart module in the kit, Obserwator feedback #9; step 1, `nogat-chart.js` and `.css` with DEV-15.16 and ECO-090 in kit `1.3.0`, released; step 5 in Hydrograf `v0.7.0`), `2026-11-24-qgis-plugin.md` (Goniec, feedback #11; Obserwator `v3.6.0`; step N1 of 2026-11-25 in standard 1.3: ECO-094, the profile `plugin`, `nogat-server/1`, Goniec `research` in the registry, regulamin 1.1's API and Goniec; next O1, Obserwator's `/ogcapi/`, public `/api/v1`, caching and `series hec`), `2026-11-24-latarnik.md` (item 8), `2026-11-24-shared-base-maps.md` (answers 1–9, amended; step 1, `nogat-basemaps.json`, `.js` and `.css` with DEV-15.15 and ECO-089 in kit `1.3.0`, released; step 4 in Hydrograf `v0.7.0`) and `2026-11-24-hydrograf-maplibre.md` (step 1 in Hydrograf `v0.7.0`; step 2 on Hydrograf's `feat/maplibre` (`385a36c`, its ADR-092, e2e 87 passed), not merged, for Hydrograf `0.8.0`; its tile timing on the deployment's `hydro_db` within the plan's budget: the streams' first level p95 0.94–1.01× the level above (at most 2,155 ms), at 1:10 000 1.43–2.45× (at most 23.6 ms), the land cover 0.88× and 1.59×, the sewer without data; the guide's map pictures to be retaken on the live service); Kartograf's GUI is its own plan (Kartograf `plan/kartograf-gui`). Not released, on Kartograf's `develop`: its GUI plan's K1 to K5 (ADR-063: the form's catalog fields, where a plan's files come from and the detached plan, `script generate`, `kartograf server` at `/api/v1`, `kartograf gui serve` on the kit's base maps and command builder), K6 (its documents) and K7's offline tests (merged 2026-11-29, `f98c2c3b`; K7's live runs of (b) and (c) on the author's machine and his review open), the Polish texts of its catalog with their letters, folded to ASCII at the terminal (ADR-053 amendment 1), and Nogat's lines G, SG and Z in its files, plans and reports (ADR-064, E2-04).
16. Left by the round of 2026-11-29 (Nogat `v0.6.0`, every member deployed the same day):
    Obserwator `v3.4.0` took [#4](https://github.com/Daldek/Obserwator/issues/4) (closed: fixed in `v3.4.0` by
    `77d7491`), CAMELS-PL and the intervals' O1 (items 12 and 14). Obserwator `v3.4.1`, released 2026-11-30
    outside a release set with the author's approval („Przejdź do scalenia i wydania przygotowanych poprawek.”),
    takes the fixes of `integration/fixes-2026-11-30` (`e015160`, merged `--no-ff` into `develop` at `f893785`;
    release commit `83d6356` on `chore/release-3.4.1`, `main` `bf16d89` tagged `v3.4.1`; gate on the release
    branch 4784 passed, 47 skipped, coverage 92.8 %, 36 min 46 s; `tests/e2e` 183 passed, 45 skipped on the
    integration branch): [#9](https://github.com/Daldek/Obserwator/issues/9) (PIG-PIB's rows without a point id,
    item 19), the 68 % labels of the intervals (the author's approval of 2026-11-30: „68 % (górna granica 84 %)”
    on the switch, „górna granica jednostronna 84 %” at „PU” and in the tables, the method's caveat in the info
    text), [#8](https://github.com/Daldek/Obserwator/issues/8) (LP on the catchments, which Obserwator reprojects,
    repairs and simplifies; no unfilled L in the sources dialog, nor a provider listed without data),
    [#7](https://github.com/Daldek/Obserwator/issues/7) (nested catchments drawn with one shared boundary: the
    pieces of each group cleaned into one coverage whose shared edges are simplified once per level, method 2) and
    the race of `tests/e2e/test_catchments.py::test_a_station_without_a_catchment_says_so_and_nothing_is_drawn`
    (its helper `drawn()` now waits for the map); #7, #8 and #9 closed. Deployed 2026-11-30 with the author's
    approval („Zrób wdrożenie v3.4.1”; Deployment and storage): `app-341`, whose shapely 2.2.0 and GEOS 3.14.1
    `app-340` already had, and one `catchments build` after the switch, which published `2026-10-07_8943cec7`
    (method 2) in 257 s at a peak of 1.45 GB. Obserwator's next release, `v3.5.0`, is item 20. Obserwator's analyses
    still run Hydrolog `0.10.0` (`hydrolog-0100`), whose computations
    0.10.1 and 0.10.2 leave unchanged. Hydraulik's `feature/sfincs-swmm` carries Nogat's copies of before
    standard 1.4 and the CI templates of before ECO-097 (its own session). Obserwator's `nogat-kit.json` is the
    manifest without the kit files its GUI does not use, so `drift` names it `modified` by design. Disk: `/` 88 %
    and `/data` 86 % full (2026-11-29 evening); Docker's unused images (about 10 GB: the Hydrograf rollback images of 2026-11-16, -18
    and -22 and older ones) and the stopped Hydroni's volume are the author's to delete;
    `hydrograf-api:rollback-2026-11-28` and `-29` and Obserwator's `app-331`, `app-332` and `app-340` are the current rollbacks.
17. Topic branches of 2026-11-29 (after `v0.6.0`), merged into each member's `develop` and pushed the same day
    with the author's approval („Zrob scalenie galezi”); Obserwator's then released as `v3.4.0` (above).
    - Obserwator `integration/camels-intervals-4` (`c08f865`, gate 4765 passed): [#4](https://github.com/Daldek/Obserwator/issues/4)
      (the hourly PIG-PIB build tells points missing from the points layers); the intervals' O1 (ADR-038:
      `confidence_level` `[0.95, 0.68]`, bands and „[dolna–górna]”, D1's rebuild the author's); CAMELS-PL's step 3
      (ADR-036: provider `CAMELS`, `pl.camels.release` kept whole, the series `forcing_eobs_daily`,
      `forcing_g2dc_daily`, `simulations_daily` and the catalog `pl.camels.attributes` joined to IMGW-PIB's gauges,
      `--release`, E-OBS's series off in the GUI and REST unless `e_obs = on` (decision 8); ADR-037: catchments
      from Kartograf's store, `catchments build|list|export`, the card „Zlewnia” with the upstream gauges faint).
      Smoke on CAMELS-PL 2.1.0: 869 catchments, 3 repaired, 11,597 upstream pairs. `simulations_daily` stays off
      with E-OBS: HBV was calibrated with E-OBS-based Hargreaves PET and both models run to 2025-10-31, past
      G2DC-PL+'s end; open models need step 6's rerun on E-OBS_EU or G2DC-PL+.
    - Hydrolog `feature/hydrolog-server` (`a575aff`, gate 19,294 passed): H1 of the Latarnik plan (ADR-0075 with
      amendments G4 and G8): `hydrolog server` on `/api/v1` from the catalog, `nogat-server/1`, `nogat-job/1`,
      OpenAPI 3.1, the key of `commands batch` and `config show`; the GUI as its client without sessions or uploads;
      `view attribution`; `route network --include-schematic`; the entry point `nogat.gui` removed. N2 (the
      registry's `interfaces.rest`) with its release.
    - Kartograf `docs/gui-k6-k7` (`10871d2a`, gate 9530 passed): its GUI plan's K6 and K7's offline tests
      (`tests/contract/test_parity_rest.py`); K7's live runs of (b) and (c) and the review are the author's.
18. Standard 1.6, CAMELS-PL's full citation (the author's decision of 2026-11-29, after checking L against
    CAMELS-PL's data description §2, „When using the data please cite: Brzezińska, W., Marcinkowski, P., Dolich,
    A., Perz, A. E., Maharjan, A., Piniewski, M., Kardel, I., Loritz, R., & Wrzesiński, D. (2026). CAMELS-PL:
    hydro-meteorological time series and landscape attributes for 869 catchments in Poland (Version 2.1.0)
    [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.23275336”): ECO-100, merged into `develop` on 2026-11-30
    with the author's approval (item 20), `std-1.6` with Nogat `v0.7.0` on 2026-12-02. L is „Źródło danych: `<authors>`
    (`<year>`). `<title>` (Version `<version>`) [Dataset]. Zenodo. https://doi.org/`<doi>`, licencja CC BY 4.0
    (…)”, authors, year and title filled per release from its description (whose authors' order differs from the
    record's), in full in files, `ATTRIBUTION.txt`, `attribution`, GeoPackage layer descriptions, the dialog and
    guides; the strip shows LK „Źródło: CAMELS-PL `<version>`, CC BY 4.0” through `screen-lines`; the L of 1.2–1.5
    reads as L of its release. Kit and regulamin unchanged. Then Kartograf's sidecar and plain writes and
    Obserwator (lines, guide, its strip's short) copy it, released in `v0.10.0` and `v3.5.0` (stored versions keep their lines
    until rebuilt). Watch: the description calls the data supplementary to Brzezińska et al.'s manuscript
    („submitted”); once published, whether L cites it too.
19. The first night on Obserwator `v3.4.0` (2026-11-30 02:30–07:18, exit 0, 5.4 GB peak as the night before):
    PIG-PIB 21 requests, IMGW-PIB `hydro_operational` 910 stations and 1,728 requests, ČHMÚ `hydro_recent` 547 and
    548, none failed; six current datasets of IMGW-PIB sealed; hourly series PIG-PIB 823 stations (41 months from
    2023-07, 47 min, as the night before), IMGW-PIB 889, ČHMÚ 548; telemetry 06:45–06:48 and `current` hourly
    succeeded. #4's warning (#4 closed, fixed in `v3.4.0`) now names the points missing from PIG-PIB's points
    layers: 9553, 9554 and the new 10930 („II.1958.1 Mala Wies”, 38 rows 2026-11-24…26, in neither `mwp/0`'s
    3,505 points nor `mwp_auto/0`'s 626: PIG-PIB's, not reported, as decided for #4), and „0”: PIG-PIB publishes
    9,469 rows of `mwp_auto/2` with
    `PSH_MONITORING_ID` 0 under 23 wells' names (21 of them also under a real id; times 2017, 2025, 2026 and
    four in 2136), which Obserwator `v3.4.0` takes as one point „0”, drops unstored and counts in its warnings:
    [#9](https://github.com/Daldek/Obserwator/issues/9), fixed in `v3.4.1` (item 16; closed, deployed 2026-11-30):
    such rows stay in the captures, out of the series and those counts, told per month by `point_without_id`, not
    recovered by their name (the author's conservative default).
20. The author's decisions of 2026-11-30 („1. Ok; 2. Zostaw tak; 3. …; 4. ok; 5. akceptuję wg rekomendacji.”): kit 1.4.1 approved and merged into `develop` (`fix/kit-basemaps-first-tile`), released with `v0.7.0`; standard 1.6 merged into `develop` (item 18), published with `v0.7.0`; the plan `docs/plans/2026-11-30-pig-logger-table.md` approved, every open question as recommended. Obserwator `v3.5.0`, released 2026-12-01 in the round of the set (item 21), from its `integration/3.5.0` and the topic branches `feature/catchment-view`, `feature/kit-charts`, `feature/kit-basemaps`, `feature/pig-logger` and `feature/camels-full-citation`: [#5](https://github.com/Daldek/Obserwator/issues/5) and [#6](https://github.com/Daldek/Obserwator/issues/6) as built (a hidden catchment hides everything; the filter does not narrow the map of current measurements), the charts' step 2 (its English chart words approved), the base maps' step 2 (the warnings of the deprecated base-map keys stay in the app's log and `config show`), the PIG logger table's O1–O4 and the copy of standard 1.6's CAMELS-PL L.
21. The round of Nogat `v0.7.0` (release set candidate-19): the full set, every member's planned next minor (the author's decision of 2026-11-30), Obserwator `v3.5.0` released with the set rather than before it. Branches per member, prepared in parallel from each `develop`: Kartograf `integration/0.10.0` (its GUI, K5, and `kartograf server`, K4, of the Kartograf GUI plan; the shared base maps' step 5; standard 1.6's CAMELS-PL L), Hydrolog `integration/0.11.0` (`hydrolog server`, the Latarnik plan's H1; the charts' step 3), Obserwator `integration/3.5.0` (item 20), Hydrograf `integration/0.8.0` (the MapLibre plan's step 2) and Archiwista `integration/0.5.0` (the charts' step 4, the base maps' step 3, the PIG logger table's A1). Retman and Hydraulik are not in the set (item 5). Order of the round (HUB-5.2): Nogat, Kartograf, Hydrolog, Obserwator, Hydrograf, Archiwista; each member's full gate runs later, one at a time. Nogat's part, branch `feat/round-0.7.0`, merged into `develop` at `9af8422`: the registry records what these minors release — the Latarnik plan's N2 for H1 and K4 (Hydrolog's and Kartograf's `interfaces.rest` without `planned`, the services `hydrolog-server` and `kartograf-gui`, `kartograf server` released, Kartograf's GUI and two routes, `kartograf gui serve` and `script generate`, the catalogs' `rest`), the PIG logger plan's N1 (`pl.pig.groundwater_logger` in `obserwator-store/1`, the hourly water temperature `pl.pig.groundwater_logger_subdaily` in `obserwator-data/1`, the source `pig`'s name), and CAMELS-PL in Obserwator since `v3.4.0` (no longer planned; its edge to Kartograf `active`). Released 2026-12-01 with the author's approval („Kontynuuj w kierunku wydania całego zestawu.”, after K7), producers first (HUB-5.2), each by its own previous release's procedure, its full gate once on its release branch: Kartograf `v0.10.0` (release commit `7d9bdbda`, `main` `8a343f46`; 9,561 passed, 94.9 %), Obserwator `v3.5.0` (`661c61e`, `main` `9495553`; 4,880 passed, 92.8 %), Hydrolog `v0.11.0` (`ed2529c`, `main` `fd52b37`; 19,298 passed, 93.6 %, `-m nightly` 21), Hydrograf `v0.8.0` (`d1ff335`, `main` `281ae3e`; 2,769 passed, 88.2 %, db 161, e2e 87; its own lock, the known `affine` conflict with Archiwista, Open questions) and Archiwista `v0.5.0` (`69d01ab`, `main` `b830e25`; 3,211 passed, 93.4 %), each consumer pinning its producers' new tags; the members ship the copies of `develop` (the error registry's `standard_version` 1.5, kit 1.4.1). Then candidate-19 (`651dfb9`) by `set bump` to the tags, Kartograf with its new extras `server` and `gui`, verified by `verify-candidate` (run 46766136632: Linux 3.12 and 3.15 green, ubuntu 3.12 on its second attempt after Archiwista's teardown flake in `tests/fixtures/local_server.py:166`, its server's thread alive 10 s after its stop under coverage, a flake to watch; macOS failed, attempt 1 Hydrolog's `test_polecenia` and `test_charts` (3.12, job 143067225369) and `test_polecenia` (3.15, job 143067225333), attempt 3 Hydrolog's `test_charts` and the teardown of `test_js_units` (fixed on Hydrolog's `develop` in `2451af8` and `bf7d76e`, shipping with its next release; `test_polecenia` passed) and Obserwator's `test_sources` at 1440 px (the known flake of candidate-16 and candidate-18; job 143173310240); Windows Kartograf's, not blocking; the coordinator's decision to release), the release set `v0.7.0` and Nogat `v0.7.0` (2026-12-02), whose registry and error registry state standard 1.6, tagged `std-1.6`. Not deployed: each deployment is the author's decision. Not in this round: the MapLibre plan's step 3 (the kit's Leaflet adapter removed after Hydrograf `0.8.0`'s release, kit `2.0.0` or a minor with the author's consent).

Ports of the local GUIs: 8060 Obserwator, 8070 Hydrolog
(`hydrolog gui serve`), 8080 Hydrograf, 8090 Archiwista; 127.0.0.1:8001 Obserwator's REST API (`obserwator-api.service`, read-only, since 2026-11-27; on 192.168.88.9:8001 until the same evening, when ufw blocked the LAN anyway), reached from the LAN through an SSH tunnel (`ssh -N -L 8001:127.0.0.1:8001`); 8000, the old IMGWTools API container `imgwtools-api`, stopped on 2026-11-27 (the author: „Nie będzie już nigdy potrzebna”) and removed the same evening with its volume `docker_api_keys`, image `docker-app` and network `docker_default`; the
`nogat-specimen` container keeps 8765 and serves `design/` of the shared checkout, on `develop` since 2026-11-15 (the container had exited when checked that day).
Hydrograf's other instance, Hydroni 8081, stopped on 2026-11-28 (Deployment and storage). Public hosts: `hydrograf-test`, `hydrolog-test`, `archiwista-test` and `obserwator-test.debever.pl`.

## Open questions

- Replacing the legacy `standards/templates/` and `standards/configs/`
  (ADOPTION_PLAN 0.1): the author's step, because those files are owned by
  root and the agents here have no root; they reached `main` unchanged with
  `std-1.0`, a known deviation.
- `docs/CLA.md` (DEV-16.2): its text needs the author's approval, then the
  pull-request template's CLA box (DEV-16.4); until then no external pull
  request is merged. Private vulnerability reporting (DEV-13.7) is the
  author's GitHub setting; GitHub's API reported it off on 2026-11-09.
- No record of approval, so no `Approved:` line (DEV-17.4):
  `2026-10-20-unified-gui.md` (an idea); `2026-11-27-obserwator-on-mikrus.md`, Obserwator's public GUI on a Mikrus VPS with its data built at home, dropped by the author on 2026-11-27 because Mikrus would be a processor of the visitors' data, kept for a later decision with its measurements and the steps before resuming.
- Watch: Hydrograf keeps `affine<3` until pyflwdir 0.5.13 (ADR-062); until
  then Hydrograf and Archiwista run in separate environments.
- Hydrograf's network method (ADR-080), recorded with proposals in its
  `docs/PROGRESS.md`, no work until the author asks („na razie nic nie
  rób”): a large unpointed tributary entering mid-reach stays in the
  przyrzecze, routed nowhere; reach lengths by D8 4–7 % longer than BDOT10k;
  reach slopes from end-point elevations noisy on short or flat reaches; the
  50 m mouth tolerance is arbitrary (reaches of 50–200 m get a notice and a
  button only); elements over 250 km² lie beyond SCS-CN's validity (a notice
  only).
