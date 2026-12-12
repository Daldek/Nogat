# Plan: Hydrograf in three environments, a clipped run, and its way to production

Approved: 2026-12-12, the author („Zatwierdzam.”), with his answers to its four questions (below); H1 to H6 and steps P1 to P6. The work starts after the release and the move of 2026-12-13.

Requirements: DEV-13.1 and DEV-18.4 (secrets and credentials), DEV-18.7 (one place for the data, one file for its paths), the edge plan `2026-12-08-public-edge-host.md` (E1, E2, E4, E7), `2026-12-12-one-place-for-paths.md` (S3), Hydrograf's ADR-067 (sets of an Archiwista project) and ADR-071 (runs by PGW units, `active_run.json`).

## The author's requests (2026-12-12)

- „W Hydrografie bede potrzebowal jeszcze jednej zmiany - przycinania wynikow do zlewni.” He weighed a point snapped to the flow line inside the bootstrap („ryzyko - zle wybiore punkt i przytne do zlego obszaru. Jako zabezpiecznie - trzymac zawsze surowe dane z analizy”), a separate manual step, and a river chosen from MPHP or BDOT10k.
- „Dobrze by bylo moc po prostu z mapy wybrac najnizsza zlewnie czastkowa, do wycinania, czyli tak jak teraz dziala zaznaczanie zlewni. Do tego potrzebny by byl identyfikator takiej zlewni, zeby moc w odpowiednim momencie uruchomic przycinanie. Nie wiem czy zawsze bede miec kod ID_HYD lub podobny z MPHP.”
- „Docelowo […] mamy srodowisko testowe, gdzie bedziemy sprawdzac wszystkie zmiany przed wdrozeniem na produkcje, srodowisko obliczeniowe, gdzie bedzie wykonywna praca analityczna, aktualizacje, itp oraz srodowisko produkcyjne, z ktorego beda korzystac uzytkownicy. I w tym srodowisku obliczeniowym powinno byc miejsce na przycinanie. Nie z GUI, ale tam powinny byc surowe wyniki z analizy, i przyciete po wykonaniu polecenia.”
- „Srodowiska testowe i obliczeniowe zostaja na tym komputerze, bo sa potrzebne tylko lokalnie. Srodowisko produkcyjne ma trafic docelowo na Acera lub inne miejsce. To jak beda przenoszone dane na produkcje nie jest ustalone. Zakladam, ze komputer obliczeniowy i produkcja moga stac w zupelnie roznych sieciach, wiec potrzebuje twojej rekomendacji, zeby to zrobic optymalnie.”

## Facts (2026-12-12)

- **One deployment today.** Hydrograf runs on the private host as three containers in rootful Docker (`hydro_db` PostGIS 16, `hydro_api`, `hydro_nginx`), public through the private host's Cloudflare connector (`hydrograf-test`, `hydrograf-hydroni`). The same instance computes and serves: a bootstrap writes the tables and files the users read.
- **Its size** (measured 2026-12-12): the database 357 MB (`stream_network` 103 MB, `stream_catchments` 85 MB, `depressions` 73 MB, `precipitation_data` 62 MB, `land_cover` 15 MB); `data/` 933 MB; `frontend/tiles/` 2.8 GB; `frontend/data/` 108 MB; about 4.2 GB in all. Memory: the API 147 MiB, PostGIS 27 MiB at rest.
- **A run** (ADR-071): rasters under `<output_dir>/unit_runs/<token>/` (VRT mosaics, per-unit GeoTIFFs, `report.json`), recorded in `processing_runs` (`staging`, `active`, `superseded`, `failed`; one active at a time); `publish_run` replaces the rows of `stream_network` and `stream_catchments` in one transaction and then rewrites `<output_dir>/active_run.json`, the only file the API reads to find the rasters.
- **The tables are not per run.** `stream_network`, `stream_catchments`, `land_cover`, `soil_hsg`, `bdot_streams` and `depressions` hold one set of rows, replaced by each bootstrap; only `precipitation_data` (the PMAXTP grid) is kept across runs. So what users see is the whole instance: the tables, the active run's rasters, the MVT tiles, `frontend/data/` (overlays, `instance.json`).
- **A sub-catchment's key** is `(threshold_m2, segment_idx)`: `segment_idx` is dense per threshold and given anew by each run, so it names a sub-catchment of one run only. The API returns it (`identify`, the tiles' feature properties); the GUI shows no identifier.
- **No export or import of a run exists.** `clean.py` removes, `bootstrap.py` rebuilds; the schema is Alembic's (migrations 001 to 007, hand-written SQL).
- **The edge plan** (approved 2026-12-08) already fixes the rules for a public host: the edge serves, the private host computes (E1, which kept Hydrograf on the private host „for now”); only the private host opens connections, by SSH with a key limited to one directory (`rrsync`), and the edge holds no key, password or token of the private host (E2); the edge is disposable (E7). The Acer has 4 GB RAM and a 200 GB SSD, and is to serve Obserwator's GUI and REST API and Hydrolog's GUI as well.
- **Tailscale** runs on the private host (tailnet with the author's phone and a Raspberry Pi).

## Decisions

| ID | Decision |
|---|---|
| H1 | **Three environments, two places.** *Test* and *compute* on the private host, *production* on the Acer or any other host. Test: its own compose project, database, ports and data (a small area), for every candidate version before production; nothing public. Compute: the working instance where bootstraps, clips and analyses run, with the full and the clipped runs side by side; its GUI on the home network only, to look at results and pick sub-catchments. Production: a released version, data only from published runs (H4), nothing computed there. This amends the edge plan's E1 for Hydrograf. |
| H2 | **The identifier of a sub-catchment** is `run_id/threshold_m2/segment_idx` (e.g. `12/10000/4821`), shown in the panel of „Wybierz zlewnię” and of „Identyfikuj” of the compute environment with a „Kopiuj” button. No MPHP code is needed. Because `segment_idx` belongs to one run, the clip (H3) records with it the outlet point of that sub-catchment, from which the same clip can be made again on a later run (snapped to the stream as `snap_point` does). |
| H3 | **The clip is a command, never part of the bootstrap.** `python -m scripts.clip_run --from <id> [--dry-run]` (the name is a working one) reads the full run, takes the watershed of the named sub-catchment's outlet on that run's flow directions, and writes a new run beside it: the rasters masked to the watershed and cropped to its box, the sub-catchments upstream of the outlet whole (they come from the same flow directions, so none is cut; at each threshold only the one that holds the outlet is cut there), the streams, land cover, soil groups, depressions and tiles within it. The full run is never changed or removed; a wrong clip is undone by clipping again. `--dry-run` prints the outlet, the area, the share of the full run and a warning when the watershed touches the edge of the DEM data (the set lacks sheets upstream). Clipping happens after the full run is computed, so no edge of the analysis area is taken for an outlet. |
| H4 | **A published run is a bundle.** `python -m scripts.export_run --run <id> <dir>` writes one directory: `manifest.json` (Hydrograf's version, the Alembic revision, the run's id, the set or area it came from, every file with its size and SHA-256), the run's rasters, a `pg_dump -Fc` of the result tables (data only, the run's rows), `frontend/data/` and the tiles. `python -m scripts.import_run <dir>` on production checks the manifest and every file, refuses a bundle of a newer schema than its own, restores the tables into a staging schema, swaps them in one transaction, rewrites `active_run.json` and keeps the previous bundle for one step back. Production needs no Kartograf store, no Archiwista and no network access to anything of the private host. |
| H5 | **The transport (the recommendation): push over SSH, inside a WireGuard tunnel (Tailscale), from the compute host only.** See „The transport” below. |
| H6 | **Versions go test → production, data go compute → production.** Code reaches production only as a tag that ran in test; a bundle is imported only by a production whose version reads its Alembic revision (H4), so code is deployed before the data that needs it. |

## The transport

Requirements: the compute host and production may sit in different networks, both behind NAT or one with a public address; the private host is never reachable from outside (the edge plan's reason: „mam watpliwosci co do udostepniania mojego prywatnego komputera z moimi danymi”); a bundle is a few GB (about 4.2 GB for today's instance, less for a clipped run), sent after each new run, not daily.

| Option | How | For | Against |
|---|---|---|---|
| **A. SSH push through Tailscale** (recommended) | Production joins the tailnet; a Tailscale ACL lets only the compute host reach production's port 22, and nothing reach the compute host. The compute host runs `rsync -a --partial --link-dest=<previous bundle>` into `inbox/<run>/` with a key limited by `rrsync` to that directory (the edge plan's E2), then one restricted command starts `import_run`. | Works across any two networks without opening a port on either router (both ends connect out; Tailscale traverses NAT, or relays through DERP). The same key and direction rules as the edge plan. Only changed files travel (`--link-dest`, `--partial` resumes a broken transfer). Production holds no credential of the private host. | Depends on Tailscale's coordination service for setup (the data itself is end-to-end encrypted by WireGuard). One more agent on production. |
| B. SSH push to a public address | As A, but production exposes port 22 to the internet (or Cloudflare Access for SSH). | No tailnet. | A public SSH port to harden and watch, or a Cloudflare Access setup per host; on the Acer at home it means a port forward on the MikroTik. |
| C. Object storage as a mailbox (S3-compatible, e.g. Cloudflare R2) | The compute host uploads the bundle; production downloads it with a read-only token. | Neither side reaches the other; production can be anywhere, also a managed host without SSH. | A third service and its bills; a credential on production; no `rsync` deltas, so each changed file is sent whole; two copies to keep consistent. |
| D. Production pulls from the compute host | | | Rejected: the private host would have to be reachable, which E2 forbids. |

Recommended: **A**, with **B** as its fallback for a production host that cannot run Tailscale, and **C** only if production ever moves to a platform without SSH. On the Acer at home, A and the edge plan's direct SSH over the VLAN are the same transfer with a different route; choosing A from the start means nothing changes when production leaves the home network.

## The author's answers (2026-12-12)

1. **The transport:** A, SSH through Tailscale („Opcja A.”). B stays the fallback for a production host that cannot run Tailscale.
2. **Production's host:** the Acer; if P5 shows it too weak, a VPS or another computer („Acer, ale jak bedzie za slaby to idziemy w VPS, albo ogarne inny komputer.”). Measured on the private host on 2026-12-12 at rest: the API 147 MiB, PostGIS 27 MiB, nginx 2 MiB; under a large catchment's delineation it is measured in P5, and each container gets a memory limit there.
3. **Bundles kept on production:** the current one and one before it („Biezaca i 1 poprzednia.”), about 8.4 GB at today's size.
4. **The identifier in the GUI:** in both „Wybierz zlewnię” and „Identyfikuj” of the compute environment („W obu panelach.”).

## Steps

| Step | Project, where | Content | Check |
|---|---|---|---|
| P1 | Hydrograf | H2: the identifier in the panels of the compute environment and in the API's answers | the panel shows `run/threshold/segment` and „Kopiuj” copies it |
| P2 | Hydrograf | H3: `clip_run` with `--dry-run`; the clipped run recorded in `processing_runs` with its source run and outlet | on the Hydroni run: a clipped run whose sub-catchments add up to the watershed's area; the full run unchanged (its file hashes and row counts) |
| P3 | Hydrograf | H4: `export_run` and `import_run` with the manifest and the schema check | a bundle exported on the private host imports into an empty database of the test environment and answers the same as the compute environment for five points |
| P4 | Hydrograf, the private host (the agent) | H1: the test and compute environments as two compose projects with their own databases, ports and directories under `cache_dir` and `state_dir` (DEV-18.7), started through a small Hydrograf script (working name `scripts/compose`) that reads `data_dir`, `cache_dir` and `state_dir` of `nogat.toml` (`nogat_table()`), sets compose's variables and runs `docker compose "$@"`, the open part of S3 of `2026-12-12-one-place-for-paths.md` (the author's answer of 2026-12-12: „ok”; Nogat's `nogat service render` replaces the script once the install contract and the `nogat` package exist); PostGIS moved to `<state_dir>/hydrograf/postgres` with its data migrated; data_dir mounted read-only at its host path; the compute environment's GUI on the home network only | both run side by side; `docker compose config` of each shows the stores under `data_dir` and the database under `state_dir`; `nogat doctor` reports no deviation for Hydrograf |
| P5 | production host (the author), the private host (the agent) | H5 as answered: the tailnet or the address, the restricted key, the inbox, a released Hydrograf; the first bundle | a second push of the same bundle sends no file; production answers from the imported run; its public names move to production's connector |
| P6 | Nogat | the edge plan's E1 amended; the install contract's notes on an environment; the deployment notes | the hub gate |

P1 and P2 can start after S3 of `2026-12-12-one-place-for-paths.md`; P3 is independent of them; P4 waits for P3, P5 for P4 and the author's answers.

**Flood runs (P7, not yet approved).** The author lifted the pause of Hydraulik's integration on 2026-12-12 on one condition: „trzeba najpierw uniezaleznic Hydrografa od IMGW i ich licencji, oraz innych licencji, ktore nie pozwalaja na komercyjne wykorzystanie danych. Zakladam, ze Hydrograf bedzie produktem komercyjnym, nawet jezeli teraz dostep bedzie w pelni darmowy i bez kont (ale bedzie je trzeba niedlugo wprowadzic, w ramach calego ekosystemu Nogat).” SWMM is not offered yet but must be deployable at any moment, and the tests run on a much smaller area than the Kamiennik's 37 km² (10.9 h for 36 simulated hours at 5 m on 2 threads). P7 (Hydraulik's fixes of the Kamiennik findings and SFINCS v2.5.0, a Hydrograf command in the compute environment for a sub-catchment of H2 and a design rain, the result as a layer in the bundle of H4) is written as steps after the licence audit (`/home/claude-agent/data/tmp/hydrograf-licence-audit.md`, started 2026-12-12) and the author's decisions on it; `2026-11-14-independence-from-imgw.md` (PMAXTP only) is widened by the audit.

The test area (the author, 2026-12-12: „Zlewnia 887. Liczymy na natywnej siatce Hydrografa, czyli 5m.”): the sub-catchment above segment 887 at threshold 100,000 m² of the current run, 2.39 km² in Złotoryja (centroid 15.9176° E, 51.1133° N), 34 % built up, Strahler order 3, about 96,000 cells at 5 m. Its identifier is re-made by H2's outlet point on a later run.

## Results

(none yet)
