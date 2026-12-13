# Plan: English identifiers in the GUIs' addresses, in the names the tools write and in the public names

Approved: 2026-12-02, the author (in session: „Co do pytań otwartych: 2 - nie, zostajmy przy /1; 10 - niech wejdą do fixów, bo to był jawny błąd; reszta ok.”)

Status: approved 2026-12-02 (the author): open questions 1 and 3 to 9 as recommended; 2 against the recommendation, so Archiwista's project file stays `archiwista-project/1` (E7, E15); 10 against it, so the public names with Polish words are renamed in these patches, each old name a deprecated alias until its member's next minor (E16, E17). Also recorded: the author's earlier decisions of the same day („The author's decisions on the round”): Hydrolog `0.11.1` carries `2451af8` and `bf7d76e`; Hydrolog and Archiwista are deployed with their patches (D1, D4); Obserwator's feedback #14 is closed as a user error. Revised for the answers on 2026-12-02. Done on 2026-12-03: N1, K1 to A1, C1 (candidate-20), R1 (the members' tags), N2 and Nogat `v0.7.1` with `std-1.7`; D1 and D2 deployed the same day, D3 and D4 follow (Nogat's [PROGRESS](../PROGRESS.md#next), Next 22). Facts were checked on 2026-12-02 in the code of each member's `develop`: Kartograf `8e35b0fa`, Obserwator `9d1f60e` (its `develop` has since gained only a research note, `b7c8e35` merged in `c4c2cf5`), Hydrolog `1f386a3`, Hydrograf `3f047f9` (in `~/workspace/wt/hydrograf-develop`), Archiwista `004132b` and Nogat `dd53a90`; for the answers also at Archiwista's tags `v0.4.4` and `v0.5.0`, Hydrograf's `v0.8.0` and Hydrolog's `v0.10.2`, and in two consumers outside the round, Retman `develop` `6f213da` and Hydraulik `feature/sfincs-swmm` `7064408`. They were also checked in the user units of this host and, read only, in Archiwista's production settings and the listing of its project tree. Lines are those of these commits. Names this plan proposes are marked „[proposed]”.

Requirements: HUB-5.2 (the order, producers first), DEV-17.4, DEV-17.5 and DEV-3.4 (each project in its own session and branch), DEV-17.2 (decisions as ADRs), DEV-2.1, DEV-2.4, DEV-2.5, DEV-15.2 and AGI-1.6 (English identifiers), DEV-15.6 and DEV-15.7 (the kit, the regulamin), DEV-15.14 (the guide), DEV-19.5, DEV-19.10 and DEV-19.21 (written files, `--check`), AGI-4.1, AGI-4.2 and ECO-085 (versions of documents and layouts, notices), REL-1.1, REL-1.4, REL-2.1, REL-2.4, REL-6.4, REL-6.5 and REL-6.6 (versions, consent, releases, hotfixes, the set), DEV-3.1 (hotfix branches), HUB-6.1 and HUB-7.4 (the standard's and Nogat's numbers), Nogat's principle 12 („leave no shim behind”, E17's exception), ECO-005, ECO-061, ECO-083.

## The author's decision (2026-12-02)

> „Ujednolicamy do angielskiego, przygotuj plan, który obejmie też Archiwistę. Wydajemy to jako fixy.”

Unify to English, Archiwista included, and ship it as fixes, that is as patch releases. The decision followed a read-only review of the same day; this plan checks its findings in the code (Facts).

### The author's decisions on the round (2026-12-02, later the same day)

1. **Hydrolog's fixes ship.** Hydrolog `0.11.1` also carries the macOS test-race fixes already on its `develop`: `2451af8` and `bf7d76e`, merged in `2fd721b` and `1f386a3`. Its step H1 and its CHANGELOG name them.
2. **Deployment is part of this round.**
   - Hydrolog and Archiwista are deployed with their language patches. Production runs Hydrolog's GUI at `0.10.2` and Archiwista at `0.4.4` (`~/data/archiwista-public/app`, with Kartograf `0.9.0` and Obserwator `3.3.2` in its environment). So D1 goes `0.10.2` → `0.11.1` and D4 `0.4.4` → `0.5.1`. Each covers what `0.11.0` and `0.5.0` need, read from their CHANGELOGs, and D4 also migrates the Hydroni projects.
   - Obserwator `3.5.1` (D2) and Hydrograf `0.8.1` (D3) are deployed too.
   - Each deployment still needs the author's go when it is reached. That is not a blocker for writing or approving this plan.
3. **Obserwator's feedback #14 is closed** (a user error). It is not in this round.
4. **The next minor round, `v0.8.0`, starts in parallel** on integration branches. The patches are therefore cut from each member's `main` (its release tag) plus the fixes already on its `develop`. The next minor's work rebases onto the renamed identifiers („Release”, „The patches and the next minor”).
5. **The answers to the open questions** („Co do pytań otwartych: 2 - nie, zostajmy przy /1; 10 - niech wejdą do fixów, bo to był jawny błąd; reszta ok.”):
   - questions 1 and 3 to 9: as recommended;
   - question 2, no: there is no `archiwista-project/2`, and the project file stays `archiwista-project/1` (E7, E15);
   - question 10, into the patches: the public names with Polish words were an explicit error under DEV-2.1 and DEV-2.4, so this round renames them (E16). By the coordinator's decision of the same day (SemVer), each old name stays a deprecated alias for the patch line only, and the member's next minor removes it (E17).

## Goal

1. **Addresses.** Every identifier a person sees in a GUI's address is English: the path of a page or file the GUI serves, a hash route and each part of it that the GUI names, a query parameter's name and value, and an anchor of the GUI's guide.
2. **Written names.** Every name of a folder or file that a tool writes or hands to a person is English: Archiwista's project layout and the category folders of its exports, Hydrolog's example files.
3. **Public names.** Every public name with a Polish common word is English: a command, an MCP tool, a route, an option, a field of a request, a result or a document, a code, a Python module, class or function (E16).
4. **Nothing that works stops working.**
   - An old address opens what it opened, and the address bar then shows the English form.
   - An Archiwista project keeps working under 0.5.1 before and after its migration.
   - An old public name keeps answering through the patch line, with a notice `deprecated` or a `DeprecationWarning`; the member's next minor removes it (E17).
5. **What stays.** Text for people stays Polish, and so do Polish proper names (DEV-2.4: PMAXTP, BDOT10k, NMT, CAMELS, TERYT).
6. **Patch releases only:**
   - Kartograf `0.10.1`, for the regulamin's path (E6);
   - Obserwator `3.5.1`, Hydrolog `0.11.1`, Hydrograf `0.8.1` and Archiwista `0.5.1`;
   - Nogat `v0.7.1`, with standard 1.7 and kit `1.4.2`.

## Facts (checked on 2026-12-02)

### The standard

- **Identifiers are English already; addresses and written folders are not named.**
  - DEV-2.1 makes identifiers English, and DEV-2.4 translates common words.
  - AGI-1.6 makes command, option and enum names English; DEV-15.2 does so for `data-*` attributes and CSS classes.
  - No rule names a GUI's address or the folders a tool writes, so each project chose its own: Obserwator and Hydrolog mix Polish and English ids in one address, and all five GUIs serve a Polish path (`instrukcja`, `regulamin.html`).
- **The standard asks for a Polish path itself.** DEV-15.7 (ECO-061) serves the terms at `regulamin.html` (`standards/DEVELOPMENT_STANDARDS.md:565-567`). The kit names the file `nogat-terms.html`.
- **Downloads were renamed without their old names.** ECO-083 says „No old name is kept beside a new one.” Nobody links a download's name from outside. Addresses are linked: Obserwator's are in a published LinkedIn post.
- **A renamed layout is a new version.** By ECO-085, a change of a released layout that a reader not knowing it cannot skip increments `/N`, with the author's consent (REL-1.4).
- **Deprecation has no rule.** The standard names no deprecated alias; its one precedent is ECO-089's, under which Obserwator `v3.5.0` deprecates two settings and translates them at start (`standards/DECISIONS.md:2547-2549`). Principle 12 says „Break freely before 1.0, but leave no shim behind” (`standards/README.md:23`), and REL-1.1 lets a `0.y` minor break. A notice of a result is `{level, code, message}`, `level` `info` or `warning` (AGI-4.2, `schemas/agent/result-1.schema.json`).
- **Numbers.**
  - The standard's version is MAJOR.MINOR (HUB-6.1). `develop` carries the next one, 1.7, not started yet (`standards/README.md:3` names 1.6). It is published when `develop` reaches `main`.
  - The `nogat` bump is the largest bump of a member since the last release (HUB-7.4), so a round of patches gives `v0.7.1`.
  - `v0.1.1`, the only patch set so far, went from a branch of `main` and left out the standard in preparation (`CHANGELOG.md:729-744`).
- **The next decision number.** ECO-100 is the last on `develop` (`standards/DECISIONS.md:3153`); no branch of Nogat uses the next two numbers.

### Where the members start

| Member | `develop` | Commits after the tag, shipping in the patch | Deployed |
|---|---|---|---|
| Kartograf | `8e35b0fa` | `8e35b0fa`, a PROGRESS entry | no GUI on this host: no user unit; Nogat's PROGRESS lists the ports 8060, 8070, 8080 and 8090 only |
| Obserwator | `c4c2cf5` | none: `b7c8e35` (merged in `c4c2cf5`) is a research note, docs only, and stays on `develop` | `obserwator-public.service`, `app-350` (`v3.5.0`), :8060, obserwator-test |
| Hydrolog | `1f386a3` | `2451af8` and `bf7d76e` (merged in `2fd721b` and `1f386a3`): the macOS races of three browser tests | `hydrolog-gui.service`, `~/workspace/Hydrolog-gui` at `v0.10.2`, :8070, hydrolog-test |
| Hydrograf | `3f047f9` | none (the back-merge of `v0.8.0`) | `hydro_api` and `hydro_nginx` at `v0.8.0`, :8080, hydrograf-test |
| Archiwista | `004132b` | `9e04bcf`: the Obserwator tiers tests left out without the extra | `archiwista-public.service`, `~/data/archiwista-public/app` at `v0.4.4` with Kartograf `0.9.0` and Obserwator `3.3.2`, :8090, archiwista-test |

- **Pins (the tags of `v0.7.0`).** Obserwator pins Kartograf. Hydrolog pins Obserwator. Hydrograf pins all three. Archiwista pins Kartograf and Obserwator.
- **An edge the registry lacks.** Hydrograf's bootstrap reads Archiwista's project file:
  - `backend/utils/archiwista_project.py:43-44`: `archiwista-project/1` and `obszary`;
  - `:404-406`: a schema above 1 is `project_schema_unsupported`;
  - `:489`: the area must lie under `obszary/`.
  - `ecosystem.yaml` gives Hydrograf no edge to Archiwista and `archiwista-project/1` no consumer.
- **Versions.** Every `develop` still carries its released version, without `.devN` (REL-1.1).

### What is Polish today

The full tables are in „Renames”; this is the shape.

- **Obserwator.**
  - **The address.** `?station=&section=&view=&lat=&lon=&method=&catchment=&upstream=` (`gui/web/src/state.js:22-61`). The names are English, `view` is English (`:11`), and `method` is POT or AMP.
  - **10 of the 24 values of `section=` are Polish.** The lead cards `stacja`, `dane`, `teraz`, `zlewnia` and `pobierz` and the meteo cards `opady`, `susze`, `temperatura`, `snieg` and `trendy`. Beside them stand `camels` and the hydro cards `characteristic`, `rating`, `extremes`, `lowflow`, `duration`, `regime`, `temperature` and `trends` (`sections/hydro/index.js:25-56`).
  - **No collision.** Hydro `temperature` and `trends` never meet meteo `temperatura` and `trendy`, since a station shows only the analysis cards of its kind (`panel.js:69-71`). So the meteo cards can take the same English ids.
  - **The guide.** It is served at `instrukcja/` by the static mount. 109 of its 121 anchors are Polish, and 37 of the app's 41 links into it name a Polish anchor (`sections/common.js:211`). The guide shows `section=dane`, `stacja`, `teraz` and `pobierz` as examples (`instrukcja/index.html:122`, `:154`, `:160-162`).
  - **The regulamin.** `regulamin.html` (`gui/_app.py:2513`).
  - **Already English.** The store, the downloads, the CLI and REST (`_file_names.py`, `output.py:65-70`). The raw root keeps IMGW-PIB's own directory names `dane_hydrologiczne` and `dane_meteorologiczne` (`datasets.py:1049`, `:1065`), as the provider publishes them (DEV-2.5).
  - **Internal.** 10 module files and their constants, and 213 message keys: `meteo.opady.*` (134), `meteo.susze.*` (55), `station.zlewnia.*` (15) and nine title keys. Also the list of Polish ids that the contract test lets through its check of inline Polish (`tests/contract/test_gui_web.py:39-52`).
- **Hydrolog.**
  - **The hash.** Its five sections are Polish: `#hydrogram`, `#siec`, `#statystyka`, `#kalkulatory` and `#polecenia` (`gui/web/src/router.js:8-14`). So is one path, the comparison of the tc methods `#kalkulatory/porownanie-tc` (`sections/kalkulatory/state.js:20-21`).
  - **The other paths are English or a person's.** `#polecenia/<group>/<verb>` takes the catalog's words, `#hydrogram/tc_method/<method>` the method's, and `#siec/<node id>` a person's id.
  - **Guide and regulamin.** 87 of the guide's 90 anchors are Polish. Its examples `przyklady/siec.json` and `przyklady/stacja.csv` are downloaded under those names (`instrukcja/index.html:341`, `:493`). The regulamin is `regulamin.html` (`gui/_app.py:122`).
  - **Who builds a Hydrolog hash.** Obserwator's „Otwórz Hydrologa” opens `<hydrolog>/#statystyka` (`Obserwator/src/obserwator/gui/web/src/sections/handoff.js:92`). Nothing else in the other repositories links into Hydrolog's hash.
  - **What Hydrolog writes is English.** `hydrolog_*`, `out/`, `network.json`, `inflows.csv`, `ATTRIBUTION.txt`. The review's claim of Polish directories that Hydrolog writes is wrong.
  - **What is Polish inside.** Its source folders `sections/{hydrogram,siec,statystyka,kalkulatory,polecenia}/`, and the browser's storage keys `hydrolog-gui/<section>/1` named after them (`persist.js:16`, `:24-26`).
  - **Public names.** The command `precip hietogram`, its option `hietogram_type` and 23 other public names carry the Polish word („Public names with Polish words” below). The hash path `#polecenia/precip/hietogram` takes the catalog's words, so it follows the command.
- **Hydrograf.**
  - **No state in the address.** `js/api.js:310-395` builds only the queries of `/api/v1`. The kit's admin hash names English sections (`frontend/admin/index.html:37`, `:49`, `:114`, `:127`).
  - **Guide and regulamin.** The guide is `/instrukcja/` (`docker/nginx.conf:128-133`, `backend/api/endpoints/site.py:47`, `frontend/js/info.js:30`). 50 of its 122 anchors are Polish; the other 72 are English field names after the letter `o-`, or proper names. The regulamin is `/regulamin.html` (`backend/core/terms.py:34`).
  - **Already English.** The backend's data directories and every download (`hydrograf_*`).
  - **Public names.** The fields `hietogram_type`, `hietogram_alpha`, `hietogram_beta` and `hietogram_types` and the reason `unknown_hietogram_type` („Public names with Polish words” below).
- **Archiwista.**
  - **Addresses.** Views and parameters are English (`web/src/routes.js:50-79`). The guide is served at `/instrukcja` (`app.py:101`, `:288`, `web/src/shell.js:55`). Its file is already `web/guide/index.html`, without anchors, with 12 Polish names of pictures.
  - **The project layout.** `obszary/` (`projects/document.py:44`), `eksport/` (`:45`), the default data folder `dane/` (`config.py:67`, `:1010`), and `.wersje/` with `migawka.json` (`owndata/document.py:32`, `:34`).
  - **The manifest records the area's folder.** `archiwista-project.json` names it in `area.path` (`projects/document.py:643-652`). It also names it in the options of plan groups' calls (`projects/files.py:90`, `:479`; ADR-049 erratum 3).
  - **REST shows the paths:**
    - `area.path` (`api/models.py:353`);
    - an export's `local` and `aliases` (`api/models_exports.py:28-29`);
    - the data folder's `path` (`api/models_owndata.py:117`) and a snapshot's directory (`:338`).
  - **Export category folders.** 16 of the 30 that the adapters give are Polish common words (`adapter/kartograf/adapter.py:83-113`). They are the members of the export's ZIP (`projects/exports.py:520-522`), so they reach the person's machine.
- **Kartograf.** Only `regulamin.html` (`gui/terms.py:35`, `gui/app.py:45`, `:145`, `:182`). The evidence for the rest is in „Checked and unchanged”.
- **Nogat's kit.**
  - The admin panel's own sections are English (`design/kit/nogat-admin.js:1110-1114`). A GUI adds its sections by `data-admin-section`; all of them are English.
  - `regulamin.html` appears in DEV-15.7, in `design/README.md:218`, `:313`, `:324`, `:331` and `:594`, in the comments of `nogat-app-menu.js:7` and `nogat-sources.js:2`, `:8`, and in the examples of `schemas/exchange/server-1.schema.json:117`, `:138`.
  - One class of the kit is Polish: `nogat-sources-regulamin` (`nogat-sources.js:305`, `nogat-sources.css:200`).

### Public names with Polish words (the audit of 2026-12-02)

Every public surface of the five members was read at the commits of the Status: the catalogs' commands, options and values (so the CLI, the MCP tools and the servers' routes), the REST paths, queries and models, the Python packages' `__all__`, the domain schemas, the error and notice codes with their `details`, the settings and the environment variables. Text for people, the catalogs' `*_pl` translations and the names E2 keeps are not counted.

- **Hydrolog: 25 names, all of one word, `hietogram` (a hyetograph).**
  - The command `precip hietogram`, with its MCP tool `hydrolog_precip_hietogram` and its route `/api/v1/precip/hietogram` (`catalog/groups/precip.py:291-292`, `catalog/spec.py:1055-1058`).
  - The option `hietogram_type` of `precip hietogram`, `hydrograph generate` and `report generate` (`precip.py:62-70`, `hydrograph.py:188`). It is also a field of the network document `hydrolog-network/1` (`schemas/hydrolog-network-1.schema.json:984-992`) and of the results `hydrolog-precip-hietogram/1` and `hydrolog-hydrograph-generate/1`.
  - The result's schema id `hydrolog-precip-hietogram/1` (`precip.py:317`), and the code `unknown_hietogram_type`: a notice of `report generate` and a reason of a network's rainfall (`_warnings.py:595-605`, `routing/rainfall.py:166-167`).
  - 19 Python names: 3 modules, 8 classes, 6 functions, the registry `HIETOGRAMS`, and the keyword and attribute `hietogram` (the table in „Renames”).
- **Hydrograf: 5 names, the same word.**
  - The request fields `hietogram_type`, `hietogram_alpha` and `hietogram_beta` of `hydrograph generate` (`backend/models/schemas.py:1198-1211`).
  - The result fields `hietogram_type` of its metadata (`:1406`) and `hietogram_types` of `hydrograph scenarios` (`:2023`, `hydrograf-scenarios/1`).
  - The reason `unknown_hietogram_type` (`api/endpoints/hydrograph.py:636-641`).
  - Its hand-off to Hydrolog writes Hydrolog's field `hietogram_type` (`core/handoff.py:198-231`), and it imports Hydrolog's classes and module (`api/endpoints/hydrograph.py:22-26`, `core/formula_versions.py:20`).
- **Kartograf, Obserwator and Archiwista: none of their own.**
  - Kartograf translates GUGiK's fields in what it writes (`godlo` → `sheet`, `aktualnosc` → `acquisition_date`, `store.py:242-262`), and `teryt` is a proper name (DEV-2.4). The values of `--level` are the national registers' unit types, which E2 keeps.
  - Obserwator's commands, options, values, dataset keys, codes, settings and variables are English (`commands.py:176-211`, `:393-664`, `datasets.py:133`). The Polish fields it carries are IMGW-PIB's, PIG-PIB's and Gdańskie Wody's own (`datasets.py:1096`), which E2 keeps.
  - Archiwista's commands and options (`cli.py`, `commands/`), its routes and models, its codes and reasons, its settings (`config.py`) and its one variable `ARCHIWISTA_LOG_LEVEL` are English; its metavars (`PROJEKT`) are translated text. Its Polish names are the layout and the export categories, already in this plan.
- **Who outside the round uses Hydrolog's names.** Both pin an older Hydrolog commit (Retman `e5df06d`, Hydraulik `759d7ef`), so the patches do not reach them.
  - Retman calls `precip hietogram` with `hietogram_type` and reads the result's `hietogram_type` (`src/retman/tools/hydrolog/calls.py:68`, `:76`, `:86-87`, `describe.py:115`, `manifest.py:120`). It lists the schema id in its developer's check of the catalog (`devtools/readers/hydrolog.py:24`).
  - Hydraulik's `feature/sfincs-swmm` uses the four shape classes and reads the document `precip hietogram --json` prints, with its `hietogram_type` when present (`src/hydraulik/data/rainfall.py:5-8`, `:188-194`, `:294`). Its own options `--hietogram-type` and `--hietogram` and its reason `invalid_hietogram` carry the word too (`catalog/commands.py:1634`, `:1649`, `data/rainfall.py:176`).
- **Who reads Hydrolog's network document.** Only Hydrolog: `route network` and its GUI. Hydrolog `0.10.2` and `0.11.0` require `hietogram_type` in a design rainfall and refuse a field they do not know (`unknown_field`; `routing/rainfall.py:457-468`, the same at `v0.10.2`).

### What older readers do with a project in the new names (checked in code)

Under `/1` (question 2) nothing tells an older reader that a project was migrated. Read at Archiwista's tags `v0.4.4` and `v0.5.0`, whose code is the same in every line cited except `config.py` (at `v0.4.4` its lines are `:56` and `:930`), and at Hydrograf's `v0.8.0`:

- **Archiwista 0.5.0 and 0.4.4, a project with an area.** `parse_document` refuses an `area.path` outside `obszary/`: the file is `invalid_project_file` (`409 conflict`) with `details` `{"pointer": "/area/path", "rule": "area_path"}` (`projects/document.py:643-652`, `errors.py:508-520`).
  - The project is listed by its directory's name with that problem, its file not used, so without its area, sets and pins (`index/projects.py:274-286`, `services/projects.py:160-168`).
  - Archiwista never writes over the file, and refuses to delete the project (`projects/files.py:198-245`, `:296`). The data stay as they are. Both production projects have an area.
- **The same, a project without an area.** It reads, but:
  - its exports are not listed, since only `eksport/` is looked at (`projects/exports.py:257-275`);
  - its default data folder is `<project>/dane` (`config.py:1010`), so `data/` reads as missing;
  - in a data folder of `own_data_dirs` only `.wersje/` is listed (`owndata/scan.py:807-835`): the snapshots under `.versions/` leave its index (`index/writer.py:2008-2025`), their files untouched, and the scan of working files skips the dot folder;
  - a plan group's call naming `areas/<id>.geojson` reaches the producer as written, not as the project's file (`projects/files.py:90`, `:462-482`), so running the calls again fails;
  - what it writes goes under the old names, an area into `obszary/` (`projects/files.py:395-397`), an export into `eksport/`, a snapshot into `.wersje/`: a mixed project. A manifest member it does not know is kept (`projects/document.py:8`, `projects/files.py:212-213`).
- **Hydrograf 0.8.0.** Its reader refuses the same `area.path`: `data_error` with the reason `project_file_invalid`, `details` `pointer` `/area/path` and `rule` `area_path` (`backend/utils/archiwista_project.py:390-396`, `:482-492`).
  - It reads a project for the bootstrap's `--set` (`utils/kartograf_set.py:233`) and for `instance.json` (`scripts/write_instance_info.py:360-364`).
  - It reads no export, data folder or snapshot, and ignores the members it does not read (`:13-14`).
- **So the draft's claim holds, with one correction.** Hydrograf's refusal is its own `project_file_invalid` (`data_error`), not Archiwista's `invalid_project_file`, and Hydrograf misses nothing else, since it reads only the area and the sets.

### Archiwista's production (read only)

- **The settings.** `~/data/archiwista-public/xdg-config/archiwista/config.toml`: `project_dirs = ["/mnt/magazyn/agent-tmp/hydroni/projekty"]`, `own_data_dirs = {}`, team mode, one store `agent-tmp`.
- **The tree.** Two projects, each a manifest and one area:
  - `h07/`: `archiwista-project.json` (1,354,468 bytes) and `obszary/eb8368eedf80211d.geojson`;
  - `kaczawa/`: `archiwista-project.json` (204,484 bytes) and `obszary/12c5f5bc60611491.geojson`.
  - There is no `dane/`, `eksport/`, `.wersje/` or `migawka.json`. `hydroni/projekty` is the deployment's own path and stays.
- **[INFERENCE: the files were not read]** Each manifest records its area as `obszary/<id>.geojson`. Plan groups' calls may name it so too: ADR-049 erratum 3, and `kaczawa`'s set `2026-2` was built of four calls (Nogat [PROGRESS](../PROGRESS.md#next), Next 4).
- **The version.** The unit runs `v0.4.4`. Its layout constants and its refusal of a schema above 1 are those of 0.5.0 (`projects/document.py:44-45` and `:358-361` at both tags).

## Design

### Decisions

| ID | Decision | Rejected alternative |
|---|---|---|
| E1 | **Scope: what the patches rename.**<br>• (a) Addresses: pages' and files' paths, hash routes and the parts a GUI names, query names and values, every `id` of a guide's page (any id can be a fragment), and the static files under a guide.<br>• (b) Names a tool writes or hands to a person: Archiwista's layout and export categories, Hydrolog's examples and the default name of a new network.<br>• (c) Internal identifiers that carry the same words, in the same change: module files and folders, constants and components, message keys, storage keys (moved once), `data-*` values, element ids, CSS classes, test files. DEV-2.1 and DEV-15.2 already require them English (question 6).<br>• (d) Public names with a Polish common word: commands, MCP tools, routes, options, fields of requests, results and documents, codes, and Python modules, classes and functions (E16, question 10). | Addresses only: `{ id: "data" }` in `dane.js` beside the key `station.dane.title` would give one card two names. |
| E2 | **What stays.**<br>• Text for people: labels, messages, the guides' prose, the regulamin's text, CLI metavars such as `PROJEKT`.<br>• Polish proper names (DEV-2.4): PMAXTP, BDOT10k, NMT, NMPT, CAMELS, TERYT (`--teryt`), PRG, RCN, ZABAGED, MZP, and `ORTO`, the name of GUGiK's PZGIK service.<br>• The national registers' own unit types in Kartograf's `--level`: PRG's `wojewodztwo`, `powiat`, `gmina`, `jednostka-ewidencyjna` and `obreb` beside RÚIAN's `kraj`, `okres`, `obec` and `katastralni-uzemi`, chosen as „national names” by Kartograf's ADR-042 D9 (`docs/DECISIONS.md:3506-3512`). They also name the store's segments `boundaries/pl_prg_<level>/`, a layout of `kartograf-store/1`.<br>• Providers' own names: the fields of IMGW-PIB (`stacja`, `id_stacji`), PIG-PIB and Gdańskie Wody that Obserwator keeps as given, IMGW-PIB's directories `dane_hydrologiczne` (DEV-19.5), and providers' layers such as `pozostale_obszary_jcwp`.<br>• Names a person gives: project directories such as `kaczawa`, export names, a data folder set in `own_data_dirs`, `hydroni/projekty`; a person's ids in an address (`#network/<node id>`).<br>• History: CHANGELOGs, ADRs, stored feedback contexts and logs with old ids. | Translating proper names: users and agents search for them (DEV-2.4).<br>Translating `--level`: a recorded choice of the registers' own terms, not an error, and a change of a store's layout, not a patch. |
| E3 | **Names.**<br>• English, lower case, words joined by `-` in addresses and anchors (as Archiwista's `station-compare`); folders one word each (`areas`, `exports`, `data`, `.versions`), the file `snapshot.json`; export categories in the upper case of their siblings (`CONTOURS`).<br>• A card keeps the word of its view or its keys: `teraz` → `current` (as `view=current`), `stacja` → `info` (its keys are `station.info.*`).<br>• The meteo cards take the hydro cards' ids `temperature` and `trends`. A guide's anchors are page-wide, so its meteo parts become `methods-air-temperature…` and `methods-meteo-trends`. | Polish everywhere, which the review proposed for Obserwator: identifiers are English (DEV-2.1), and four of the five GUIs are mostly English already.<br>Card ids prefixed by kind (`air-temperature`): one card type would get two names. |
| E4 | **Old addresses are permanent aliases.**<br>• Each GUI keeps one alias table per address part, beside the code that reads that part: Obserwator's `state.js` (sections), Hydrolog's `router.js` (sections), `sections/calculators/state.js` (`porownanie-tc`) and `sections/commands/state.js` (`precip/hietogram`, E16), and each guide's own script (anchors).<br>• The reader maps an old id to its new id, and the page writes the new one with `history.replaceState`, without a new history entry.<br>• An alias is never written, never offered in a link and never removed.<br>• Tests 1, 2, 4 and 5: a browser test opens every alias and sees its card and the new address. A contract test checks that every alias's target is a current id, that no alias key is a current id, and that every link of the app and the guide names a current id. | No aliases, as ECO-083 did for files: a published link would land on the first card or section, without a word.<br>Aliases for one release: a post has no expiry. |
| E5 | **Old paths redirect for good.**<br>• A page's or file's old path answers `308` to the new one, with a relative `Location`. So a mount prefix stays (Hydrolog's GUI runs under any prefix, `router.js:1-3`), and the browser keeps the fragment (RFC 9110 §10.2.2).<br>• The guide is at `guide/` in every GUI; Archiwista's folder is named so already. `instrukcja/…` answers `308` to `guide/…`, and Hydrolog's two example files are redirected by name.<br>• Pictures and stylesheets are not aliased: the page fetches them, and nobody links them. | Serving both paths: two addresses for one page, and two entries in the statistics. |
| E6 | **The regulamin at `terms.html`** (question 1).<br>• `regulamin.html` answers `308` to it.<br>• `nogat-server/1`'s `terms.url` and each GUI's own answers name `terms.html`.<br>• DEV-15.7 and ECO-061 change. The page's title and text stay „Regulamin”. | Keeping `regulamin.html` as the document's name: a written exception to the new rule. |
| E7 | **Archiwista's layout, within `archiwista-project/1`** (question 2: the author kept `/1`).<br>• `obszary/` → `areas/`, `eksport/` → `exports/`, the default `dane/` → `data/`, `.wersje/` → `.versions/`, `migawka.json` → `snapshot.json`; the manifest's `area.path` and the calls' area options under `areas/`.<br>• The schema stays `archiwista-project/1`. ECO-085 would increment it, since an older reader cannot skip a renamed area path; the author declined the increment, so the rename is a recorded exception to ECO-085 (E14), contained by E11, E12 and E15.<br>• 0.5.1 writes a project in its own names: a new or migrated project in the English names, with E15's marker; a project not yet migrated in its old names, so that it does not become mixed. The snapshot's document `archiwista-snapshot/1` does not change. | `archiwista-project/2`, the draft's recommendation: the author answered no to question 2. |
| E8 | **Migration by an explicit command** (questions 3 and 4).<br>• `archiwista project-migrate PROJEKT [--check] [--json]` and its route `POST /api/v1/projects/{project}/migration` [proposed names], as every project command has one (A-ADR-049).<br>• `--check` plans it (DEV-19.10).<br>• `archiwista doctor` names each project by its layout: one in the old names, which `project-migrate` moves; one migrated or new, which only Archiwista 0.5.1 or newer and Hydrograf 0.8.1 or newer read; and, as a warning, a mixed one, with both paths. | Migrating on the next write: it would rename a person's folders unasked (QGIS projects point into `dane/` and `eksport/`). The project would also become unreadable to an older Archiwista on the same share the moment anyone pins. |
| E9 | **Reading under `/1`: by the recorded paths, the new names or the old ones.**<br>• The area and the calls' area files by the path the manifest records, under `areas/` or `obszary/`.<br>• Exports and snapshots under both names (`exports/` and `eksport/`, `.versions/` and `.wersje/`, `snapshot.json` and `migawka.json`), listed together. An entry present under both names is a `conflict`, and the listing shows the one under the project's names.<br>• The default data folder is the folder of the project's names when it exists, else the other one. With both present the project's own is used and the other is reported.<br>• `doctor` and `project-migrate --check` name every mixed state: an interrupted migration, a folder moved by hand, or folders an older Archiwista wrote into a migrated project.<br>• Archiwista never overwrites, merges or deletes an entry: `project-migrate` moves an old folder's entries into the new one only where no namesake stands, and two data folders stay apart. | Reading only the names of the marker: what an older Archiwista writes into a migrated project would be hidden.<br>Merging two versions of one entry, or two data folders: two versions of one file can stand under the two names. |
| E10 | **Exports and snapshots.**<br>• An export folder moves whole, and its content stays as written: an export records what was handed over, and its `README.txt` names its files (question 8).<br>• New exports get the English category folders, in a project not yet migrated too: the categories are content, not layout.<br>• A snapshot is renamed in place to `.versions/<path>/<label>/snapshot.json`, its bytes unchanged. Its ref `snapshot:<project>:<label>:<path>` holds neither name (`refs.py:3-6`), so pins, previews and links stay.<br>• The exports keep their `changed_since`, which compares the project file's time with each export (`projects/exports.py:257-293`). | Renaming the category folders inside old exports: their `README.txt` would name folders that no longer exist. |
| E11 | **Rollback** to 0.5.0, or to production's 0.4.4.<br>• A project in the old names works unchanged.<br>• A migrated or new project is not refused cleanly, since it is still `/1` („What older readers do with a project in the new names”). With an area its file is `invalid_project_file` and its sets and pins are not shown; without one its exports, data folder and snapshots are missed, and what it writes lands under the old names. Its data stay intact.<br>• So an older version never runs against a migrated project. D4 backs up the project files before migrating, and its `ROLLBACK.md` stops 0.5.1, restores the backup, and only then starts 0.4.4. Archiwista's CHANGELOG gives the steps by hand: rename the folders back, set back `area.path` and the calls' options, and remove the marker. | A reverse command: code kept for one rollback, a shim Nogat's twelfth principle forbids. |
| E12 | **Consumers first.**<br>• Hydrograf 0.8.1 reads an area under `areas/` before any project in the new names reaches it: D3 before D4, ECO-085's order.<br>• Every Archiwista that reads a project folder is 0.5.1 before a project there is migrated. D4 upgrades production's only one; the release notes say so for any other installation (R2).<br>• Hydrolog reads before Hydrograf writes: Hydrolog 0.11.1 reads `hyetograph_type` in a network document before Hydrograf 0.8.1's hand-off writes it (D1 before D3), since 0.10.2 refuses it (E17).<br>• Hydrolog's new sections are deployed before Obserwator links to them (D1 before D2). Until then, Obserwator's link lands on Hydrolog's first section. | — |
| E13 | **Release:** patches only (Release). The standard becomes 1.7 and the kit `1.4.2`, published with Nogat `v0.7.1` and its candidate-20. | A minor round: against the author's „jako fixy”. |
| E14 | **The record.**<br>• A new ECO decision, the next free number when it lands. It also records E7's exception to ECO-085 and E17's exception to principle 12, each with its bounds.<br>• A new rule of DEV §2, numbered when it lands (DEV-2.5 is the last).<br>• DEV-15.7, DEV-15.14, ECO-061 and ECO-085 amended.<br>• The texts are below. | — |
| E15 | **A marker of the layout, within `/1`.**<br>• The manifest's optional member `layout` [proposed], with the one value `"en"` [proposed]: the project's folders carry 0.5.1's names. `project-migrate` writes it last, with the manifest, and 0.5.1 writes it in every new project.<br>• An addition ECO-085 keeps at `/1`: Archiwista 0.5.0 and 0.4.4 ignore a member they do not know and keep it when they write (`projects/document.py:8`, `projects/files.py:212-213`), and Hydrograf ignores it (`archiwista_project.py:13-14`).<br>• 0.5.1 reads it to choose the names it writes (E7), and `doctor` to tell a finished migration from an interrupted one or from old folders an older Archiwista wrote (E8, E9). The project card's `layout` in REST, `en` or `pl`, lets the GUI's texts name the project's own folders.<br>• It does not stop an older reader; E11 and E12 do. | No marker: a project without folders would give no sign of its names, and a mixed one no sign of which names are its own.<br>A number such as `layout: 2`: a second version beside the schema's, which the author declined. |
| E16 | **Public names in the patches** (question 10).<br>• Every public name with a Polish common word becomes English in the patches: Hydrolog's 25 and Hydrograf's 5 („Public names with Polish words”, „Renames”). Kartograf, Obserwator and Archiwista have none of their own.<br>• `hietogram` becomes `hyetograph`, the word the code already uses (`block_hyetograph`, Hydrograf's downloads `hydrograf_hyetograph_*`), in each name's own form: `precip hyetograph`, `hyetograph_type`, `BetaHyetograph`.<br>• Hydrograf 0.8.1 moves to Hydrolog 0.11.1's new names; Nogat's registry, `AGENTS.md` and the examples of `nogat-handoff/1` follow once the tags exist (N2).<br>• The GUI's hash `#commands/precip/hietogram` becomes a permanent alias of `#commands/precip/hyetograph` (E4). | The draft's plan of its own for the next minors: the author called the Polish names an explicit error, to be fixed now. |
| E17 | **Compatibility in a patch: deprecated aliases for the patch line only** (the coordinator's decision of 2026-12-02, SemVer).<br>• The new English name is primary. The old one stays accepted through the patch line (Hydrolog 0.11.x, Hydrograf 0.8.x), and the member's next minor in the `v0.8.0` round removes it (Hydrolog 0.12.0, Hydrograf 0.9.0; Follow-ups).<br>• CLI, MCP and REST: the old command, tool or route answers as the new one, with the notice `{"level": "warning", "code": "deprecated"}` naming the replacement and the minor that removes it. `commands list`, MCP's tool list and OpenAPI show only the new name.<br>• Inputs: an old option, keyword or field is accepted; given beside the new one, both must agree.<br>• Outputs: a field nobody else in the ecosystem reads carries the new name only. A field another member reads carries both for the patch line: `hietogram_type` in `precip hyetograph`'s result (Retman, Hydraulik). Hydrolog's network document carries the new name only, although Hydrolog reads what Hydrograf writes: Hydrolog 0.10.2 and 0.11.0 refuse a field they do not know, so carrying both would not help them, and D1 comes before D3.<br>• Python: the old modules, classes, functions, keywords and attributes resolve to the new ones with a `DeprecationWarning`.<br>• A deliberate, time-boxed exception to principle 12 („leave no shim behind”), recorded in the ECO decision. It expires with those minors. | No aliases, as principle 12 asks: a patch would break every caller of the old names, against SemVer, Retman and Hydraulik among them once they take 0.11.1.<br>Aliases kept for good, as E4 keeps addresses: a public name is not a published link, and REL-1.1 lets a `0.y` minor break. |

### The standard's change (draft)

- **The new rule of DEV §2** [proposed]: „A GUI's address (the path of a page or file it serves, its hash route and each part of it the GUI names, a query parameter's name and value), an anchor of its guide, and the name of a folder or file that a tool writes or hands to a person are English, Polish proper names excepted (DEV-2.4); a name a person gives and a provider's own name stay as given (DEV-19.5). An address that a release served stays valid: the GUI maps an old form to the current one as a permanent alias and rewrites it with `history.replaceState`, an old path answers `308` to the new one, and a folder renamed in a released layout is read under both names and moved only by a command that `--check` plans (DEV-19.10).” *Why:* published links outlive releases, and identifiers have one language (ECO-0NN).
- **DEV-15.7:** „serves its terms at `terms.html` beside its start page (its former path `regulamin.html` answers `308` to it)”; the rest unchanged.
- **DEV-15.14:** „the GUI's guide (instrukcja)” becomes „the GUI's guide (at `guide/`)”.
- **ECO-0NN, English identifiers in addresses, written names and public names; published addresses stay valid:**
  - *Decision:* E1 to E6; E7's renamed layout within `archiwista-project/1`, with E15's marker; E16 and E17.
  - *Why:* the author's decision of 2026-12-02 and the review's findings: two GUIs mixing two languages in one address, Polish paths in all five, a Polish project layout. The author's answers of the same day kept `/1` and put the public names into the patches.
  - *Rejected:* the alternatives of E3, E4, E7, E8 and E17, and ECO-083's „no old name” applied to addresses.
  - *Two bounded exceptions.* E7 renames a released layout within `/1`, against ECO-085's increment, by the author's decision; it holds because the consumers read the new names first, no older Archiwista runs against a migrated project, and the marker tells the layouts apart (E11, E12, E15). E17 keeps deprecated aliases in patches, against principle 12, until each member's next minor of the `v0.8.0` round.
  - *Consequence:* the new rule; DEV-15.7, DEV-15.14, ECO-061 and ECO-085 („Amended by ECO-0NN”); kit `1.4.2`; the examples of `server-1.schema.json` and `handoff-1.schema.json`; the registry; the members' patches of this plan.
- **ECO-085's amendment line:** „Amended by ECO-0NN: Archiwista's folder names change within `archiwista-project/1` by the author's decision of 2026-12-02, an exception ECO-0NN bounds; the rule stands for every other change.”
- **The changelog of 1.7** in [`standards/README.md`](../../standards/README.md), and the version lines of HUB-6.1.

### Archiwista's migration

| 0.5.0's names | 0.5.1's names | Defined at |
|---|---|---|
| `obszary/` | `areas/` | `projects/document.py:44` |
| `eksport/`, `eksport/<name>.zip` | `exports/`, `exports/<name>.zip` | `:45` |
| `dane/` (the default data folder) | `data/` | `config.py:67`, `:1010` |
| `.wersje/` | `.versions/` | `owndata/document.py:32` |
| `migawka.json` | `snapshot.json` | `:34` |
| `area.path` and the calls' area options: `obszary/<id>.geojson` | `areas/<id>.geojson` | `:643-652`, `projects/files.py:90`, `:479`, `services/projects.py:465` |
| no `layout` | `layout`: `"en"` (E15) | new |

The schema stays `archiwista-project/1` (`projects/document.py:42`) on both sides.

`project-migrate PROJEKT`:

1. **Refused, with nothing changed,** while:
   - the project file cannot be read;
   - another writer holds its lock (`.archiwista-project.lock`);
   - a job of the project waits or runs;
   - a snapshot is being made in its data folder (`.incoming/` not empty).

   These are `project-delete`'s refusals (ADR-049 erratum 2), plus the last.
2. **The plan.** `--check` stops here, with a successful result even when it lists a conflict (DEV-19.10).
   - Each pair is `rename`, `move entries` (both names present), `unchanged` or `conflict`.
   - It lists the snapshot files to rename and the manifest's changes: `area.path`, the number of calls' options, and `layout`.
   - A data folder set in `own_data_dirs` is a person's and keeps its name; only its `.wersje/` and `migawka.json` move. To keep `dane/`, a person first sets it in `own_data_dirs`.
3. **A conflict** refuses the project, with nothing moved: the default data folder present under both names, or one entry (an area file, an export with its ZIP, a snapshot) present under both.
   - The error is `conflict` with `details.reason` `migration_conflict` [proposed] and both paths in `details.paths`.
4. **The run,** under the project's lock, in this order:
   - the snapshot files, `.wersje/`, `dane/`, `eksport/` and `obszary/`, each an `os.rename` within one file system, so nothing is copied. A folder whose new name exists already (an interrupted run, or what an older Archiwista wrote) gives up its entries one by one, and is removed once empty;
   - last, the manifest, written atomically as today with `area.path`, the calls' options and `layout`, and keeping its previous modification time.

   An interrupted run leaves a project that 0.5.1 reads (E9) and `doctor` names as mixed, since the marker comes last; running it again completes it. A finished project is `unchanged`.
5. **Afterwards** its data folder is scanned and its card indexed again, so the GUI and REST name the new paths at once. The activity log records the migration.

In production (D4), `h07` and `kaczawa` each change `obszary/` → `areas/`, `area.path` and any calls' options, and gain `layout`; their `schema` stays `archiwista-project/1`. Nothing else exists there.

## Renames

Every rename, by member; the anchors of the guides are in Appendices A to C. „Visible as” says where a person meets the name.

### Nogat

| Old | New | Defined at | Visible as |
|---|---|---|---|
| `regulamin.html` | `terms.html` | DEV-15.7 (`standards/DEVELOPMENT_STANDARDS.md:567`); `design/README.md:218`, `:313`, `:324`, `:331`, `:594`; comments `design/kit/nogat-app-menu.js:7`, `design/kit/nogat-sources.js:2`, `:8`; examples `schemas/exchange/server-1.schema.json:117`, `:138` | the address of every public GUI's terms |
| `nogat-sources-regulamin` | `nogat-sources-terms` | `design/kit/nogat-sources.js:305`, `design/kit/nogat-sources.css:200` | a CSS class (internal) |
| `archiwista-project/1`'s summary | the same id; the summary names 0.5.1's folders, the old names still read, and the marker `layout` (E7, E15) | `ecosystem.yaml:533-535` | the registry's exchange; with the new edge Hydrograf → Archiwista: `kind: data`, `status: active`, `via: [file]`, `exchange: [archiwista-project/1]`, the bootstrap's `--set` |
| DEV-15.14's „(instrukcja)” | „(at `guide/`)” | `standards/DEVELOPMENT_STANDARDS.md:734` | the rule's text |
| `hydrolog precip hietogram` | `hydrolog precip hyetograph` | Hydrolog's route `ecosystem.yaml:284-285`; generated into `AGENTS.md:37` | the registry's route for agents |
| „the four hietograms”, „the precip hietogram envelope” | „the four hyetographs”, „the precip hyetograph envelope” | `hydrolog-python-api` and `hydrolog-testing`, `ecosystem.yaml:326`, `:338` | the registry's summaries |
| `BetaHietogram`, `BlockHietogram`, `EulerIIHietogram` | `BetaHyetograph`, `BlockHyetograph`, `EulerIIHyetograph` | Hydrograf's edge to Hydrolog, `uses`, `ecosystem.yaml:403` | the registry's edge |
| `hietogram_type` | `hyetograph_type` | the examples of `nogat-handoff/1`, whose payload is `hydrolog-network/1` (`schemas/exchange/handoff-1.schema.json:163`, `:226`) | a schema's examples |

Unchanged:
- the admin panel's sections `feedback`, `stats` and `status`;
- the storage keys `nogat-theme`, `nogat-basemap` and `<project>/admin-key/1`;
- the downloads `<project>_stats_…` and `<producer>_handoff_…`;
- Hydraulik's edge to Hydrolog (`ecosystem.yaml:464-470`), which names what Hydraulik's branch uses; only its note gains that those names are deprecated in Hydrolog 0.11.1 and removed in 0.12.0 (Follow-ups).

[`docs/ECOSYSTEM_MAP.md`](../ECOSYSTEM_MAP.md) and `AGENTS.md` are regenerated from the registry (`map --check`, `agents --check`).

### Obserwator

| Old | New | Defined at | Visible as |
|---|---|---|---|
| `section=stacja` | `section=info` | `gui/web/src/sections/stacja.js:266` | `?section=` |
| `section=dane` | `section=data` | `sections/dane.js:570`; opened first `main.js:62` | `?section=` |
| `section=teraz` | `section=current` | `sections/teraz.js:352`; `main.js:62` | `?section=` |
| `section=zlewnia` | `section=catchment` | `sections/zlewnia.js:114` | `?section=` |
| `section=pobierz` | `section=download` | `sections/pobierz.js:206` | `?section=` |
| `section=opady` | `section=precipitation` | `sections/meteo/index.js:31` | `?section=` |
| `section=susze` | `section=drought` | `:32` | `?section=` |
| `section=temperatura` | `section=temperature` | `:33` | `?section=` |
| `section=snieg` | `section=snow` | `:34` | `?section=` |
| `section=trendy` | `section=trends` | `:35` | `?section=` |
| `instrukcja/` | `guide/` | the folder `gui/web/instrukcja/` (static mount); links `ui/top-bar.js:114`, `sections/common.js:211`, `sections/intervals.js:246`; the quiet access log `gui/_app.py:195` | a page's path; `308` |
| `regulamin.html` | `terms.html` | `gui/_app.py:2513`, `:2146-2151`, `:196`; `api/session`'s `terms` `:839` | a page's path; `308`; an API value |
| 109 anchors of the guide | Appendix A | `gui/web/instrukcja/index.html` | `guide/#…` |
| `instrukcja.js`, `instrukcja.css` | `guide.js`, `guide.css` | `gui/web/instrukcja/` | static files |
| `img/ekran.png`, `analiza.png`, `pobierz.png`, `pomiary-biezace.png`, `telefon.png` | `img/screen.png`, `analysis.png`, `download.png`, `current-measurements.png`, `phone.png` | `gui/web/instrukcja/img/` | static files |

- **Kept.** The parameters' names, `view`, `method`, `catchment=0`, `upstream=1` and `nogat=1`; the eight hydro ids and `camels`; `img/pmaxtp.png`. Also the guide's 12 English or proper anchors: `toc-title`, `camels`, `hydro`, `meteo`, `pmaxtp`, `pmaxtp-title`, `csv-excel`, `imgw`, `hydro-imgw`, `camels-pl`, `chmu`, `pig`.
- **Internal (E1 c).**
  - Modules: `sections/{stacja,dane,teraz,zlewnia,pobierz}.js` → `{info,data,current,catchment,download}.js`, and `sections/meteo/{opady,susze,temperatura,snieg,trendy}.js` → `{precipitation,drought,temperature,snow,trends}.js`.
  - Constants and components: `STACJA`, `DANE`, `TERAZ`, `ZLEWNIA`, `POBIERZ` → `INFO`, `DATA`, `CURRENT`, `CATCHMENT`, `DOWNLOAD`, with their components.
  - 213 message keys:
    - `meteo.opady.*` → `meteo.precipitation.*` (134), `meteo.susze.*` → `meteo.drought.*` (55), `station.zlewnia.*` → `station.catchment.*` (15);
    - `station.{stacja,dane,teraz,pobierz}.title` → `station.{info,data,now,files}.title`, each into the namespace its card's keys already use;
    - `meteo.title.{opady,susze,temperatura,snieg,trendy}` → `meteo.title.{precipitation,drought,temperature,snow,trends}`.
  - The contract test's `SECTION_IDS` (`tests/contract/test_gui_web.py:39-52`) becomes the alias table's keys.
  - 20 test files open cards by id: 19 in `tests/e2e/` (`test_station.py` has 18 such lines) and the contract test.

### Hydrolog

| Old | New | Defined at | Visible as |
|---|---|---|---|
| `#hydrogram` | `#hydrograph` | `gui/web/src/router.js:9`; `sections/index.js:7`; `sections/hydrogram/state.js:53` | the hash |
| `#siec` | `#network` | `router.js:10`; `sections/index.js:8`; `sections/siec/state.js:80` | the hash |
| `#statystyka` | `#statistics` | `router.js:11`; `sections/index.js:9`; `sections/statystyka/state.js:41`; Obserwator's link `sections/handoff.js:92` | the hash |
| `#kalkulatory` | `#calculators` | `router.js:12`; `sections/index.js:10`; `sections/kalkulatory/state.js:18` | the hash |
| `#polecenia` | `#commands` | `router.js:13`; `sections/index.js:11`; `sections/polecenia/state.js:15` | the hash |
| `#kalkulatory/porownanie-tc` | `#calculators/tc-comparison` | `sections/kalkulatory/state.js:20-21` | the hash's path |
| `instrukcja/` | `guide/` | the folder `gui/web/instrukcja/`; links `ui/top-bar.js:127`, `ui/welcome.js:115`, `ui/info.js:333`, `ui/empty-hint.js:21` | a page's path; `308` |
| `instrukcja/przyklady/siec.json`, saved as `siec.json` | `guide/examples/hydrolog_network_example.json` | `instrukcja/index.html:341`; `tests/contract/test_gui_example_network.py:17` | a URL and a download (DEV-19.21); `308` |
| `instrukcja/przyklady/stacja.csv`, saved as `stacja.csv` | `guide/examples/hydrolog_station-series_example.csv` | `instrukcja/index.html:493`; `tests/e2e/test_statystyka.py:76` | a URL and a download (DEV-19.21); `308` |
| `regulamin.html` | `terms.html` | `gui/_app.py:122-123`, `:571-572`, `:759`; `gui/_terms.py:51` | a page's path; `308`; `api/terms`; `nogat-server/1`'s `terms.url` |
| 87 anchors of the guide | Appendix B | `gui/web/instrukcja/index.html` | `guide/#…` |
| `instrukcja.js`, `instrukcja.css` | `guide.js`, `guide.css` | `gui/web/instrukcja/` | static files |
| `img/{ekran,siec-edycja,objasnienie,telefon,hydrogram,kalkulatory,eksport,statystyka,siec,polecenia,siec-hydrograf}.png` | `img/{screen,network-editing,info-text,phone,hydrograph,calculators,export,statistics,network,commands,network-hydrograf}.png` | `gui/web/instrukcja/img/` | static files |
| a new network's document name `siec.json` | `network.json` | `sections/siec/state.js:83` | the source's name in the panel „Dane” |

- **Kept.** `#commands/<group>/<verb>` with the catalog's words (`precip/hietogram` follows the command to `precip/hyetograph`, its old path a permanent alias, E16), `#hydrograph/tc_method/<method>`, `#network/<node id>` and `#calculators/<group>/<verb>`; the anchors `theme`, `toc-title` and `terms`.
- **Internal (E1 c).**
  - Folders and files: `sections/{hydrogram,siec,statystyka,kalkulatory,polecenia}/` (45 files) → `sections/{hydrograph,network,statistics,calculators,commands}/`, and `labels/{hydrogram,siec,statystyka,kalkulatory,polecenia}.js` likewise.
  - The identifiers that carry those words: `siecInputs`, `siecNodes`, `siecSubcatchment`, `siecLines`, `hydrogramInputs`, `hydrogramProblems` and the labels' exports.
  - The storage keys `hydrolog-gui/{hydrogram,siec,statystyka,kalkulatory,polecenia}/1` → `hydrolog-gui/{hydrograph,network,statistics,calculators,commands}/1`. Each moves once, at its first read, as `moveEarlier` moves the older shapes (`persist.js:34-44`), so a person's inputs survive.
  - The run channels, keys of the browser only (`api.js:30-34`): `hydrogram`, `hydrogram-pmaxtp`, `siec-layout`, `siec-node-pmaxtp`, `siec-pmaxtp`, `siec-schematic`, `statystyka-jednorodnosc`, `statystyka-krzywe`.
  - The guide's 28 Polish `data-example` and `data-paste` values (e.g. `hydrogram-q`, `statystyka-q10-ci`, `stacja-first`) and the element id `siec-schem-title`.
  - The hand-off's targets: `handoff/handoff.js:101-109`, `:236-267`; `handoff/handoff-panel.js:85-91`, `:172-177`.
  - Tests: the e2e files `test_{hydrogram,kalkulatory,polecenia,siec,siec_editor,siec_rainfall,siec_subcatchment,statystyka}.py` get English names; 21 test files name the hashes.
  - The names of the public renames below that are not public: `_HIETOGRAM_TYPES` and `HIETOGRAM_OPTIONS` (`catalog/groups/precip.py:17`, `:62`), `HietogramType`, `HIETOGRAM_TYPES` and `build_hietogram` (`operations/precip.py:65-67`, `:188`), `HIETOGRAM_TYPES` and `HIETOGRAM_NOTES` (`reports/templates.py:44`, `:51`), and the GUI's stored `hietogram_type`, which moves with its storage key. The files `precipitation/hietogram.py`, `visualization/hietogram.py`, `reports/sections/hietogram.py`, `schemas/hydrolog-precip-hietogram-1.schema.json`, `tests/unit/test_hietogram.py` and `examples/02_hietogramy.ipynb` take the new word; 39 test files name the old one.

**Public names (E16, E17).** Hydrolog's 25; „In 0.11.x” says how the old name answers until `0.12.0` removes it.

| Old | New | Defined at | In 0.11.x |
|---|---|---|---|
| `precip hietogram`, its MCP tool `hydrolog_precip_hietogram` and its route `/api/v1/precip/hietogram` | `precip hyetograph`, `hydrolog_precip_hyetograph`, `/api/v1/precip/hyetograph` | `catalog/groups/precip.py:291-292`; the route from `catalog/spec.py:1055-1058` | each answers as the new one, with the notice `deprecated`; only the new one is listed |
| `hietogram_type` | `hyetograph_type` | the option of `precip hietogram` (`precip.py:62-70`), `hydrograph generate` (`hydrograph.py:188`) and `report generate` (its options are `hydrograph generate`'s, `report.py:73`); the keyword of `hydrolog.operations` (`precip_hietogram`, `compute_hydrograph`, `hydrograph_generate`, `report_generate`) and of `hydrolog.testing` (`design_storm`, `hietogram_envelope`, `write_hietogram_envelope`); `ReportConfig.hietogram_type` (`reports/generator.py:76`); `HydrographRun.hietogram_type` and `HydrographGenerateResult.hietogram_type` (`operations/hydrograph.py:157`, `:263`); a field of the results `hydrolog-precip-hietogram/1` and `hydrolog-hydrograph-generate/1` (their schemas `:9`, `:24` and `:25`, `:98`) | accepted on input everywhere. Outputs: the precip result carries both, since Retman (`describe.py:115`) and Hydraulik (`data/rainfall.py:294`) read it; the hydrograph result and the Python results carry the new one only |
| `hietogram_type` of a `design` rainfall in `hydrolog-network/1` | `hyetograph_type` | `schemas/hydrolog-network-1.schema.json:984-992`; `routing/rainfall.py:450-468` | read under either name; written under the new one only (the GUI's saved network, `DesignStorm.to_document`, `hydrolog.testing`), since only Hydrolog reads it (E17) |
| `hydrolog-precip-hietogram/1` | `hydrolog-precip-hyetograph/1` | `precip.py:317`; `schemas/hydrolog-precip-hietogram-1.schema.json` | both commands answer the new id; no reader dispatches on it at run time |
| `unknown_hietogram_type` | `unknown_hyetograph_type` | the notice code of `UnknownHietogramType`, with its details key `hietogram_type` (`_warnings.py:595-605`, `catalog/notices.py:335`); the `details.reason` of a network's rainfall (`routing/rainfall.py:166-167`) | the new one only: only Hydrolog's GUI reads it (`labels/notices.js:247`) |
| `hydrolog.precipitation.hietogram` | `hydrolog.precipitation.hyetograph` | `precipitation/hietogram.py`; Hydrograf imports it (`core/formula_versions.py:20`) | the old module imports the new one, with a `DeprecationWarning` |
| `Hietogram`, `HietogramResult`, `BlockHietogram`, `TriangularHietogram`, `BetaHietogram`, `EulerIIHietogram` | `Hyetograph`, `HyetographResult`, `BlockHyetograph`, `TriangularHyetograph`, `BetaHyetograph`, `EulerIIHyetograph` | `precipitation/hietogram.py:173`, `:213`, `:1741`, `:1790`, `:1894`, `:2099`; `precipitation/__init__.py:36-42` | the old names resolve to the new classes, with a `DeprecationWarning` |
| `precip_hietogram`, `PrecipHietogramResult` | `precip_hyetograph`, `PrecipHyetographResult` | `operations/precip.py:312`, `:72`; `operations/__init__.py:169-172` | the same |
| `HIETOGRAMS` | `HYETOGRAPHS` | `routing/rainfall.py:166`; `routing/__init__.py:108` | the same |
| `hydrolog.visualization.hietogram`, `plot_hietogram`, `plot_hietogram_comparison` | `hydrolog.visualization.hyetograph`, `plot_hyetograph`, `plot_hyetograph_comparison` | `visualization/hietogram.py:21`, `:139`; `visualization/__init__.py:112-114` | the same |
| `hydrolog.reports.sections.hietogram`, `generate_hietogram_section` | `hydrolog.reports.sections.hyetograph`, `generate_hyetograph_section` | `reports/sections/hietogram.py:19`; `reports/sections/__init__.py:9`, `:18` | the same |
| `hietogram_envelope`, `write_hietogram_envelope` | `hyetograph_envelope`, `write_hyetograph_envelope` | `testing.py:771`, `:828`, the module consumers' contract tests use | the same |
| `UnknownHietogramType` | `UnknownHyetographType` | `_warnings.py:595`, the category of the warning | the same |
| the keyword and attribute `hietogram` | `hyetograph` | `DesignStorm(…, hietogram)` and `DesignStorm.hietogram` (`routing/rainfall.py:308-309`, `:333`), `plot_rainfall_runoff` (`visualization/combined.py:23`), `HydrologyReportGenerator.generate` (`reports/generator.py:132`), `HydrographRun.hietogram` (`operations/hydrograph.py:147`) | the old keyword or attribute, with a `DeprecationWarning` |

The docs that name them change with them: `README.md`, `AGENTS.md`, `docs/USAGE.md`, `INTEGRATION.md`, `FORMULAS.md`, `COMPUTATION_PATHS.md`, `SCOPE.md` and `PRD.md`; the CHANGELOG's history and the ADRs stay.

### Hydrograf

| Old | New | Defined at | Visible as |
|---|---|---|---|
| `/instrukcja/` | `/guide/` | the folder `frontend/instrukcja/`; pages through the API `docker/nginx.conf:128-133`, `docker/nginx-ssl.conf.template:125-127`, `backend/api/endpoints/site.py:4`, `:47`; `frontend/js/info.js:30`, `:375`; `frontend/index.html:45`, `:653`; `scripts/bump_asset_versions.py:29`; `CLAUDE.md:61-62`, `:117` | a page's path; `308` (nginx) |
| `/regulamin.html` | `/terms.html` | `backend/core/terms.py:34`; `site.py:53-58`; `backend/models/schemas.py:1923`; `frontend/index.html:79`; `frontend/instrukcja/index.html:36`; `.env.example:76` | a page's path; `308`; `GET /api/v1/terms`'s `url`; `nogat-server/1`'s `terms.url` |
| 50 anchors of the guide | Appendix C, with 4 `guide` values of `frontend/js/info-texts.js` | `frontend/instrukcja/index.html` | `guide/#…` |
| `instrukcja.css`, `prezentacja.css` | `guide.css`, `presentation.css` | `frontend/instrukcja/` | static files |
| `Hydrograf-v2-{profil,siec-drzewo,zaawansowany,siec,zlewnia,hydrogram,rzezba,opad,warstwy,telefon}.png`, `Hydrograf-tryby.png` | `Hydrograf-v2-{profile,network-tree,advanced,network,catchment,hydrograph,relief,rainfall,layers,phone}.png`, `Hydrograf-modes.png` | `frontend/instrukcja/` | static files |

- **Kept.** The guide's `start`, `sfincs`, `mzp`, the theme ids, and `o-` followed by an English field name (the letter `o-` stays: it is not a word, and 68 info texts name it). Also the app's English element ids, the admin sections, the downloads and the data directories.
- **Internal (E1 c).** The element ids `acc-hietogram`, `hietogram-form`, `hydro-hietogram-type`, `hietogram-error`, `hietogram-results`, `chart-hietogram` and `hietogram-balance` (`frontend/index.html`, `js/feedback.js:15`, `js/info.js:34`), and the chart's id (`frontend/js/hydrograph.js:405`), become `…hyetograph…`; so do `HIETOGRAM_TYPES`, `_hietogram` and `_custom_hietogram` (`backend/api/endpoints/hydrograph.py:600-662`) and `renderHietogramChart` (`frontend/js/charts.js:420`). Seven test files and the docs `ARCHITECTURE.md`, `COMPUTATION_PIPELINE.md`, `DATA_MODEL.md` and `integrations/HYDROLOG.md` name them.
- **Hydrolog's names (E16).** `backend/api/endpoints/hydrograph.py:22-26` imports `Hyetograph`, `HyetographResult`, `BlockHyetograph`, `BetaHyetograph` and `EulerIIHyetograph`, `core/formula_versions.py:20` the module `hydrolog.precipitation.hyetograph`, and `scripts/analyze_watershed.py:675` `BetaHyetograph`. Hydrograf 0.8.1 pins Hydrolog `v0.11.1`, so none of its code uses a deprecated name.
- **The hand-off (E12, E17).** `core/handoff.py:198-231` writes `hyetograph_type` in the network's design rainfall, which Hydrolog 0.11.1 reads (D1 before D3).
- **A consumer of Archiwista (E12).** `backend/utils/archiwista_project.py:44` and `:482-492` accept the area under `areas/` or `obszary/`, as the manifest records it; `:404-410` keep `/2` and above `project_schema_unsupported`; a member such as `layout` stays ignored. `backend/tests/unit/test_bootstrap_set.py:475`, which expects `/2` refused, stays.

**Public names (E16, E17).** Hydrograf's 5; „In 0.8.x” says how the old name answers until `0.9.0` removes it.

| Old | New | Defined at | In 0.8.x |
|---|---|---|---|
| `hietogram_type`, `hietogram_alpha`, `hietogram_beta` (request) | `hyetograph_type`, `hyetograph_alpha`, `hyetograph_beta` | `HydrographRequest` (`backend/models/schemas.py:1198-1211`): the options of `hydrograph generate` in `POST /api/v1/jobs` and in `commands schema`; sent by `frontend/js/api.js:238-240` | accepted, with the notice `deprecated` in the result's envelope; `commands schema` shows the new ones |
| `hietogram_type` (result) | `hyetograph_type` | `HydrographMetadata` (`schemas.py:1406`) in `hydrograph generate`'s result; also, with `hietogram_alpha` and `hietogram_beta`, in the rainfall's JSON the page hands to a person (`frontend/js/rain-export.js:93-95`) | the new one only: only Hydrograf's own page reads it, and no member reads that file |
| `hietogram_types` | `hyetograph_types` | `ScenariosResponse` (`schemas.py:2023`): `GET /api/v1/hydrograph/scenarios`, `hydrograf-scenarios/1` | the new one only, for the same reason |
| `unknown_hietogram_type` | `unknown_hyetograph_type` | the `details.reason` and its message (`api/endpoints/hydrograph.py:636-641`, `core/messages.py:454`) | the new one only |

### Archiwista

The layout is in „Archiwista's migration” above: 5 names, the marker `layout` and the area references; the schema stays `archiwista-project/1`. Archiwista has no public name of its own with a Polish word besides these and the export categories („Public names with Polish words”).

| Old export category | Its product | New |
|---|---|---|
| `ORTO_SKOSNE` | `oblique-orto` | `OBLIQUE_ORTO` |
| `INTENSYWNOSC` | `intensity` | `INTENSITY` |
| `WARSTWICE` | `contours` | `CONTOURS` |
| `GRANICE` | `admin` | `BOUNDARIES` |
| `ADRESY` | `addresses` | `ADDRESSES` |
| `PRG_SPECJALNE` | `special` | `PRG_SPECIAL` |
| `GEOMORFOLOGIA` | `geomorphology` | `GEOMORPHOLOGY` |
| `EWIDENCJA` | `map` (EGiB, the Czech cadastral map) | `CADASTRE` |
| `BUDYNKI` | `buildings` | `BUILDINGS` |
| `SIATKA_3D` | `mesh` | `MESH_3D` |
| `DRZEWA` | `trees` | `TREES` |
| `NAZWY` | `geographic` | `NAMES` |
| `NAZWY_SWIAT` | `world` | `WORLD_NAMES` |
| `MAPY` | `topographic` | `MAPS` |
| `OSNOWA` | `control` | `GEODETIC_CONTROL` |
| `GEOIDA` | `geoid` | `GEOID` |

All 16 are defined in `adapter/kartograf/adapter.py:83-113` and are visible as the export's folders and the members of its ZIP. Kept: `NMT`, `NMPT`, `LAZ`, `ORTO`, `TRUE_ORTO`, `BDOT`, `BDOO`, `CORINE`, `ZABAGED`, `SOILGRIDS`, `HSG`, `RCN`, `HYDRO`, and `IMGW` (`adapter/obserwator/adapter.py:822-824`).

| Old | New | Defined at | Visible as |
|---|---|---|---|
| `/instrukcja` | `/guide` | `app.py:101`, `:288`; `web/src/shell.js:55`; `server.py:104` (docstring) | a page's path; `308` |
| `01-mapa.webp`, `02-wybor.webp`, `03-karta-pliku.webp`, `04-u-zrodla.webp`, `05-okno-planu.webp`, `06-pobrania-w-tle.webp`, `07-zadania.webp`, `08-projekt.webp`, `09-logowanie.webp`, `10-menu-konta.webp`, `11-udostepnianie.webp`, `12-dziennik.webp` | `01-map.webp`, `02-selection.webp`, `03-file-card.webp`, `04-at-source.webp`, `05-plan-window.webp`, `06-background-downloads.webp`, `07-jobs.webp`, `08-project.webp`, `09-sign-in.webp`, `10-account-menu.webp`, `11-sharing.webp`, `12-log.webp` | `web/guide/` | static files under `/static/guide/` |

- **Texts that name a folder name the project's own.** They are in `web/src/labels/projects.js:90-96` and `:186`, in `messages/cli.py` (`:901-906`, `:958-959`, `:1127-1128`, `:2037-2042`, `:2083-2104`, `:2121-2150`) and `messages/fix.py` (`:364`, `:419-441`), in the API's descriptions (`api/models.py:3199`, `:3242`; `api/models_owndata.py:117`, `:124`), and in the docs: README, USAGE, SPEC, AGENT_API and ADR-049. In the GUI and REST they follow the project card's `layout` (E15), so the dialog of a project not yet migrated still says `obszary/`.
- **Kept.** The views and parameters, `#token=`; `archiwista-project.json`, `.archiwista-project.lock`, `.incoming/`, `README.txt` and `ATTRIBUTION.txt`; the downloads `archiwista_*`; the app's data `index.sqlite`, `state.sqlite`, `jobs/`, `areas/`, `work/`, `previews/`, `cache/` and `logs/`.
- **Tests that pin the names.**
  - `obszary`: 35 lines in 10 files; `eksport`: 46 in 6; `.wersje`: 49 in 7; `migawka`: 19 in 5.
  - The default `dane` as a path (`/ "dane"`): 88 lines in 22 files.

### Kartograf

| Old | New | Defined at | Visible as |
|---|---|---|---|
| `regulamin.html` | `terms.html` | `src/kartograf/gui/terms.py:35-36`; `gui/app.py:7`, `:45`, `:142-145`, `:182`; `gui/__init__.py:97` | a page's path; `308`; the GUI's `site.json` |

### Checked and unchanged

- **Kartograf.**
  - The GUI keeps no address state: only `gui/web/src/api.js:75-80` builds queries. It has no guide and no admin page.
  - Its downloads are `kartograf.txt`, `kartograf.sh` and `kartograf.ps1` (`gui/web/src/outputs.js:12`).
  - Its store's trees are the `storage_subdir` of `sources/registry.py`: English groups with providers' segments. `nmt` and `nmpt` are official names, and `orto` is GUGiK's PZGIK service `ORTO` (`sources/registry.py:717`, `:934`).
  - `kampanie/` is only recognised, as the layout of 0.7.x (`marker.py:204`, `:232`).
  - `script generate` writes to standard output or the caller's `--output`. Its script fetches the plan's files under their units' names (DEV-19.5) and appends to `ATTRIBUTION.txt` (`script.py:49`, `:894`, `:1134`).
- **Obserwator.** The store's markers and directories (`output.py:65-70`), the file names (`_file_names.py`) and the deploy scripts' own names. Its Polish raw-root directories are IMGW-PIB's (`datasets.py:1049`, `:1065`).
- **Hydrolog.** What it writes: `out/`, `tables`, `logs`, `jobs.json`, `network.json`, `inflows.csv`, `ATTRIBUTION.txt` and `hydrolog_node-hydrograph_<id>.csv`.
- **Hydrograf.** The backend's directories (`data/`, `nmt`, `hydro`, `tiles`, `dem_tiles`, `results`…). The downloads `hydrograf_*`: `frontend/js/charts.js:240`, `:263`, `:293`, `:394`; `js/hydrograph.js:413`, `:420`; `js/rain-export.js:72`, `:101`, `:143`.
- **Archiwista.** The GUI's addresses and the app's data directories.
- **Public names** („Public names with Polish words”). Kartograf's, Obserwator's and Archiwista's are English but for what E2 keeps: TERYT, Kartograf's `--level` values, and the providers' own fields.
- **Storage keys.**
  - Obserwator: `obserwator-lang`, `obserwator-active-only`, `obserwator-layout`, `obserwator-welcome`.
  - Hydrograf: `hydrograf-welcome-hidden`, `hydrograf-panel-widths`, `hydrograf-coord-system`.
  - The kit: `nogat-theme`, `nogat-basemap`.

## Release

| Member | Version | Carries | Pins, at the set's tags |
|---|---|---|---|
| Kartograf | `0.10.1` | `terms.html`; the copies of kit `1.4.2` and `server-1.schema.json`; `8e35b0fa` | — |
| Obserwator | `3.5.1` | its renames; the kit's copy | Kartograf `v0.10.1` |
| Hydrolog | `0.11.1` | its renames, the public ones with their deprecated aliases (E17); the notice code `deprecated`; the copies of the kit and `server-1.schema.json`; `2451af8` and `bf7d76e` (merged in `2fd721b` and `1f386a3`) | Obserwator `v3.5.1` |
| Hydrograf | `0.8.1` | its renames, the public ones with their deprecated aliases; Hydrolog's new names; the reader of `areas/`; the copies of the kit and `server-1.schema.json` | Kartograf `v0.10.1`, Obserwator `v3.5.1`, Hydrolog `v0.11.1` |
| Archiwista | `0.5.1` | its renames: the layout's English names within `/1`, `layout` and `project-migrate`; the kit's copy; `9e04bcf` | Kartograf `v0.10.1`, Obserwator `v3.5.1` |
| Nogat | `v0.7.1` | standard 1.7, kit `1.4.2`, the release set `v0.7.1` from candidate-20, the registry | — |

- **Why patches hold.**
  - Every old address keeps working (E4, E5).
  - Every project in the old names keeps working unchanged under 0.5.1 until a person migrates it (E7, E8).
  - Every renamed public name keeps answering under its old name through the patch line, with a notice `deprecated` or a `DeprecationWarning` (E17).
  - What is added: the new names, one command with its route (`project-migrate`), the optional manifest member `layout`, and the notice code `deprecated`. What changes: values of paths in answers (`terms.url`, Archiwista's paths after a migration), the id of one result document (`hydrolog-precip-hyetograph/1`), and the output fields that only their own member reads (E17).
- **What a patch cannot hold.**
  1. A project in the new names, migrated or new, cannot be read by Archiwista 0.5.0 or older, nor by Hydrograf 0.8.0 or older. With an area they report its file as invalid; without one, Archiwista misses its exports, data folder and snapshots and writes the old names beside them („What older readers do with a project in the new names”). With `/1` kept (question 2) no version number warns them; E11, E12 and E15 contain it, and D4's order keeps production clear of it.
  2. `project-migrate` is a new command and route in a patch; it only applies the fix (question 4).
  3. A network document or a hand-off written with `hyetograph_type` (Hydrolog 0.11.1's GUI, Hydrograf 0.8.1) is refused by Hydrolog 0.11.0 and older (`unknown_field`). D1 comes before D3, and both CHANGELOGs say so.
  4. The new public names are additions in a patch, and removing the old ones breaks their callers. That waits for each member's next minor, where REL-1.1 allows it (E17). Obserwator, the one member past 1.0, renames no public name, so no 3.x minor has to break.
- **The standard: 1.7, there is no patch of it.** HUB-6.1 numbers the standard MAJOR.MINOR, so any change is 1.7. It is published with Nogat `v0.7.1` from `develop`, tagged `std-1.7`. It cannot go from a branch of `main`, as `v0.1.1` did: the members' patches follow the amended DEV-15.7, and next to the published 1.6 they would deviate from it.
- **Nogat `v0.7.1` is a patch.** By HUB-7.4 every member's bump is a patch. Candidate-20 keeps candidate-19's third-party versions (`uv lock` without upgrades): third-party updates would make it a minor.
- **Kit `1.4.2`,** with the author's consent (REL-1.4): one class and three comments, no change of behaviour. Every GUI copies it in its patch (DEV-15.6).
- **The order of release** (REL-6.6, HUB-5.2): N1 merged into Nogat's `develop`, then Kartograf, Obserwator, Hydrolog, Hydrograf and Archiwista, then N2 and Nogat `v0.7.1`. Hydrograf before Archiwista is also ECO-085's order for the layout's new names, and Hydrolog before Hydrograf the order of the network document's new field (E12).

### The patches and the next minor

- **Where a patch is cut.** Each patch branch `hotfix/english-identifiers` (DEV-3.1, REL-2.4) starts at its member's release tag on `main` and merges the fixes already on `develop` after that tag. Those are `develop`'s only commits so far: Hydrolog's `2fd721b` and `1f386a3` (with `2451af8` and `bf7d76e`), Archiwista's `9e04bcf`, Kartograf's `8e35b0fa`. Obserwator's `develop` holds only the research note `b7c8e35` (merged in `c4c2cf5`), which stays there. So no work of the next minor enters a patch.
- **How a patch is released.** As a hotfix (REL-2.4): the patch's pull request goes into `main`, the author tags the merge, and `main` is merged back into `develop`. First it is verified with the others in candidate-20 (REL-6.5), whose `set bump` names the patch branches' commits.
- **The next minor.** `v0.8.0`'s integration branches start in parallel. Each takes the renames when its member's `main` is merged back into `develop`: it merges or rebases onto that `develop` before its own merge. From then on:
  - new code uses only the English ids;
  - an alias table never gains a key, since a new id was never released under a Polish name;
  - a new message key, module, storage key or guide anchor follows E3;
  - a conflict in a renamed file is resolved toward the new names;
  - no new code uses a name E17 deprecates, and Hydrolog 0.12.0 and Hydrograf 0.9.0 remove those names (Follow-ups).
- **Obserwator `3.6.0`.** Its GUI step of the PIG-PIB logger table (the hourly water temperature `T` in a station's section; plan [`2026-11-30-pig-logger-table.md`](2026-11-30-pig-logger-table.md), Follow-ups) is built on `3.5.1`'s names. The card is `section=data` (`sections/data.js`, keys `station.data.*`), not `dane`, and any new card id, anchor or key is English from its first commit.
- **Nogat.** Standard 1.8 starts on `develop` after the tag `std-1.7` (HUB-6.1).

## Steps

Each step runs in its own session and branch under the project's `CLAUDE.md` (DEV-3.4, DEV-17.5), records its decisions as ADRs (DEV-17.2) and runs long jobs as user units (DEV-17.6). Nothing starts before this plan's `Approved:` line. K1 to A1 run in parallel once N1 is merged, each copying N1's kit from Nogat's `develop`. HG1 takes Hydrolog's new names from H1's branch while it works, and its pin moves to `v0.11.1` at R1.

| # | Project | Change | Depends on | Verified by |
|---|---|---|---|---|
| N1 | Nogat, `feat/english-identifiers` | Standard 1.7: the ECO decision with its two bounded exceptions (E7, E17), the new rule of DEV §2, DEV-15.7, DEV-15.14, the amendment lines of ECO-061 and ECO-085, the changelog of 1.7, the version lines (HUB-6.1). Kit `1.4.2`: `nogat-sources.js`, `nogat-sources.css`, the comments, `nogat-kit.json`, `design/README.md`. The examples of `server-1.schema.json`. `ecosystem.yaml`: the edge Hydrograf → Archiwista (`data`, `active`, `via: [file]`, `archiwista-project/1`, the bootstrap's `--set`), which holds today; map and agents regenerated. CHANGELOG, [PROGRESS](../PROGRESS.md). | `Approved:` | the gate (`standard`, `validate`, `map --check`, `agents --check`); Test 14 |
| K1 | Kartograf `0.10.1`, `hotfix/english-identifiers` | `terms.html` and the `308` of `regulamin.html`; the copies of the kit and the schema; an erratum to its GUI's ADR; CHANGELOG, PROGRESS | N1 | Test 10; its gate |
| O1 | Obserwator `3.5.1`, `hotfix/english-identifiers` | its table: the alias table, the redirects, the guide's alias script and texts, the internal renames, the kit's copy; an ADR „English identifiers” | N1 | Tests 1–4; the full gate with e2e |
| H1 | Hydrolog `0.11.1`, `hotfix/english-identifiers` | its table: the section aliases, `porownanie-tc` and `precip/hietogram`, the storage moves, the redirects, the examples, the internal renames, the copies of the kit and the schema. Its public names (E16) with their deprecated aliases and the notice code `deprecated` (E17): the catalog, CLI, MCP and server, the network document read under both names and written under the new, the Python package and `hydrolog.testing`, the docs. An ADR on its routes, guide, examples and public names. Its CHANGELOG `[0.11.1]` names the deprecations and their removal in 0.12.0, and the macOS race fixes `2451af8` and `bf7d76e` (merged in `2fd721b` and `1f386a3`) | N1 | Tests 4–7 and 15; the full gate, `-m nightly` included |
| HG1 | Hydrograf `0.8.1`, `hotfix/english-identifiers` | its table: nginx's and `site.py`'s redirects, the guide's alias script (`frontend/js/guide.js`), the reader of `areas/` within `/1` (E9, E12), the copies of the kit and the schema, `bump_asset_versions.py`. Its public names with their deprecated aliases (E16, E17), and Hydrolog 0.11.1's names in its imports and its hand-off. An ADR | N1, H1's names | Tests 4, 8, 9 and 16; its gate |
| A1 | Archiwista `0.5.1`, `hotfix/english-identifiers` | E7–E11 and E15: the layout's pairs, the readers by recorded path and by both names, `layout`, `project-migrate` and its route, `doctor`'s report of each project's layout, the export categories, `/guide` and the pictures, the texts, the kit's copy. An ADR amending A-ADR-049 (decisions 1, 4 and 13, errata 2, 3 and 8) and SPEC 4.7.1. Its CHANGELOG says that Archiwista 0.5.0 or older and Hydrograf 0.8.0 or older cannot read a project in the new names, and gives E11's steps by hand | N1 | Tests 11–13; the full gate, about 55 min as a user unit |
| C1 | Nogat, `chore/candidate-20` | `release-sets/candidate-20/` copied from candidate-19; `set bump` of each member at the head of its patch branch (`--rev`); `uv lock --project` without upgrades; `set readme`; the members apply the pins (`set apply`); `verify-candidate` | K1–A1 ready on their patch branches with green gates | the run's URL in `members.toml`; `set check` |
| R1 | each member, then Nogat, with the author's approval of each merge and tag (REL-2.1, REL-2.4) | Producers first (Kartograf, Obserwator, Hydrolog, Hydrograf, Archiwista): each patch's pull request into `main` with its version, CHANGELOG and pins (commit → tag); the tag; `main` merged back into `develop`. Then N2, then Nogat `v0.7.1` with `release-sets/v0.7.1/`, its merge into `main` tagged `v0.7.1` and `std-1.7` | C1 | the tags; `set readme --check`; the set's README |
| N2 | Nogat, `feat/english-identifiers-registry` | The registry and the hand-off's examples take the released names, as the round of `v0.7.0` did once its tags existed: `archiwista-project/1`'s summary, with 0.5.1's folders and `layout` (E7, E15); Hydrolog's route `precip hyetograph`, its summaries, Hydrograf's `uses` and Hydraulik's note (E16); the examples of `handoff-1.schema.json` (`hyetograph_type`); map and agents regenerated. CHANGELOG, [PROGRESS](../PROGRESS.md) | the members' tags of R1; before Nogat `v0.7.1` | `validate`, `map --check`, `agents --check`; Test 14 |
| D1 | hydrolog-test; the author's go when reached | `~/workspace/Hydrolog-gui` from `v0.10.2` to `v0.11.1`, the first 0.11 on that host, with what `0.11.0`'s CHANGELOG needs:<br>• `hydrolog gui serve` is now `hydrolog server` with the page: one process and `/api/v1`, its jobs on worker processes, an ended job kept an hour;<br>• the GUI's private API and its sessions are gone;<br>• the environment is synced from the lock with the extra `gui`, which brings Obserwator `v3.5.1`;<br>• the key `HYDROLOG_API_KEY_FILE` in the unit, else the keyed commands (`commands batch`, `config show`) answer `401`;<br>• the unit's `gui serve` options checked against `0.11.1`'s `--help`.<br>Rollback: the checkout and environment of `v0.10.2` (`ROLLBACK.md`) | R1 | Acceptance 1 for Hydrolog, through the tunnel; the charts' zoom; `GET /api/v1/server`; `precip hietogram` and `precip hyetograph` (Acceptance 6) |
| D2 | obserwator-test; the author's go when reached | a parallel install `app-351` from `v3.5.1`, the units switched; rollback to `app-350` | D1 | Acceptance 1, the addresses of the LinkedIn post among them |
| D3 | hydrograf-test; the author's go when reached | the image `hydrograf-api:0.8.1` and nginx's configuration (the redirects); rollback to the images and configuration of `0.8.0` | D1 (E12), R1 | Acceptance 1; a hand-off of a network opens in hydrolog-test's Hydrolog; Acceptance 6 |
| D4 | archiwista-test; the author's go when reached | A backup first: `hydroni/projekty`'s project files (manifests and `obszary/`) and Archiwista's index, state and settings.<br>Then `v0.4.4` → `v0.5.1` as `0.5.0`'s CHANGELOG says:<br>• `uv sync --locked --all-extras` installs Kartograf `v0.10.1` and Obserwator `v3.5.1`; the adapter reads only Kartograf 0.10, so the environment's `0.9.0` must go (`source_incompatible` otherwise);<br>• the settings' `[[basemaps]]` tables, exactly the two built-ins, are read as `basemaps = ["openfreemap", "gugik-osm"]`; `doctor` warns until the next save writes the new form;<br>• `doctor` and `GET /sources` must be clean, and `doctor` names `h07` and `kaczawa` as in the old names.<br>Before the migration (E12): D3 done, so Hydrograf 0.8.1 reads `areas/`; no other Archiwista older than 0.5.1 reads `hydroni/projekty`, the author's own machines included (R2).<br>Then the Hydroni projects: `project-migrate h07 --check` and `kaczawa --check`, the two runs, and `doctor` naming both as migrated and none as mixed.<br>`ROLLBACK.md` (E11): stop 0.5.1, restore the backup, and only then start 0.4.4 | D3, R1 | Acceptance 3 |

## Tests

On each member's fixtures, unless marked otherwise:

1. **Obserwator, browser: the cards.**
   - Each of the 10 old `section=` values, with a station of its kind, opens the card it opened, and the address shows the new id.
   - The other parameters, `catchment=0`, `upstream=1` and the history's length are unchanged; an unknown id behaves as today.
   - The old guide's examples are among them: `?station=149190310&section=dane`, `stacja`, `teraz`, `pobierz`.
2. **Obserwator, contract: the alias table.** Every alias's target is a card id of its kind, and no alias key is a current id. The check of inline Polish (`test_gui_web.py`) lets through exactly the alias keys.
3. **Obserwator, server: the paths.**
   - `instrukcja/`, `instrukcja/index.html` and a file under it answer `308` to `guide/…` with a relative `Location`; `regulamin.html` answers `308` to `terms.html`.
   - `terms.html` is the filled regulamin of a public instance, and `404` otherwise; `api/session` names `terms.html`.
   - The access log keeps `guide/` and `terms.html` quiet, as it kept the old paths (`_app.py:195-196`).
4. **Every guide (Obserwator, Hydrolog, Hydrograf), browser and contract: the anchors.**
   - Each old anchor of Appendices A to C scrolls to its part, and the address shows the new one.
   - Every alias's target exists, and no alias key is an id of the page.
   - Every `href="#…"` of the guide, and every guide link of the app (`guide=`, `guide:`, `anchor=`), names an id of the page.
5. **Hydrolog, browser: the hash.**
   - `#hydrogram`, `#siec`, `#statystyka`, `#kalkulatory`, `#polecenia`, `#polecenia/uh/nash`, `#kalkulatory/porownanie-tc`, `#hydrogram/tc_method/kirpich` and `#siec/W3` open what they opened. The address shows the new hash without a new history entry.
   - Back and Forward work between sections; a hand-off read in each section lands on its new hash.
   - Obserwator's link `#statistics` opens Statystyka.
6. **Hydrolog, browser: storage.** A value stored under `hydrolog-gui/siec/1` appears under `hydrolog-gui/network/1`, and the old key is gone. With both keys present, the new one wins. „Wyczyść” removes the new key.
7. **Hydrolog, server.**
   - Test 3's redirects, also under a mount prefix, and the two example files by their old URLs.
   - `download=` names `hydrolog_network_example.json` and `hydrolog_station-series_example.csv`, and the example network loads (`tests/contract/test_gui_example_network.py`).
   - `nogat-server/1`'s `terms.url` is `terms.html`.
8. **Hydrograf, integration.**
   - nginx answers `308` from `/instrukcja/` and from a file under it to `/guide/…`, and from `/regulamin.html` to `/terms.html`.
   - `/guide/index.html` passes through the API as the other pages do (`test_site.py`); `GET /api/v1/terms` and `/api/v1/server` name `/terms.html`.
   - The public views link `/terms.html` (`test_frontend_kit.py`), and `bump_asset_versions.py --check` passes.
9. **Hydrograf, unit: the project file.** `read_project` reads a `/1` project with its area under `obszary/` and one under `areas/`, with or without `layout`; an area under any other folder stays `project_file_invalid`, and `/2` stays `project_schema_unsupported` (`test_bootstrap_set.py:475`). The bootstrap's `--set` reads a migrated copy of a project.
10. **Kartograf.** `regulamin.html` answers `308` to `terms.html`; the page and `site.json` name `terms.html`.
11. **Archiwista: the migration.**
    - `--check` lists every rename and the manifest's changes, and changes nothing.
    - A project in the old names with every folder (an area, two exports with ZIPs, a data folder with snapshots) gets the new names and `layout`, and stays `archiwista-project/1`. Every file is byte-identical under its new path; `area.path` and the calls' options are rewritten; its pins, groups and exports' `changed_since` are unchanged.
    - A second run is `unchanged`, and a run stopped after any step completes when run again; until then `doctor` names the project mixed.
    - A folder under both names gives up its entries. An entry, or the default data folder, under both names is a `conflict` naming both paths, with nothing moved.
    - A data folder in `own_data_dirs` keeps its name. A running job or a snapshot in progress refuses the migration.
12. **Archiwista: reading and writing.**
    - A project written by 0.5.0 (a fixture) reads as before: areas, exports, snapshots and previews. A write into it uses its old names.
    - A new project has the new names and `layout`, and is `archiwista-project/1`; a new export's categories are English, in a project in the old names too.
    - A migrated project into which 0.5.0 wrote an export under `eksport/` and a snapshot under `.wersje/` (a fixture): both are listed, `doctor` names the project mixed, and `project-migrate` moves them.
    - The REST answers and the GUI's texts name the project's own folders. `doctor` names each project's layout: the old names, the new ones, or mixed.
13. **Archiwista: the GUI.** `/instrukcja` answers `308` to `/guide`, and the guide shows its 12 pictures.
14. **Nogat.** The kit's browser tests with `terms.html` (`tests/browser/test_kit.py`); the examples of `test_server_schema.py`, and of `test_handoff_schema.py` with `hyetograph_type`; the kit's hashes in `nogat-kit.json`; `standard` (IDs, links), `validate` (the versions agree at 1.7), and `agents --check` with `precip hyetograph`.
15. **Hydrolog: the public names.**
    - `precip hyetograph` gives what `precip hietogram` gave, under the id `hydrolog-precip-hyetograph/1` and with both `hyetograph_type` and `hietogram_type`. `precip hietogram`, its MCP tool and its route `/api/v1/precip/hietogram` give the same with the notice `deprecated`. `commands list`, MCP's `tools/list` and OpenAPI name only the new command.
    - `hietogram_type` given to `precip hyetograph`, `hydrograph generate` or `report generate`, to their Python functions, or in a network's rainfall, gives the result of `hyetograph_type`, with the notice or the warning; both given and different is a `validation_error`.
    - A network document with `hietogram_type` runs under `route network`; one written by the GUI, `DesignStorm.to_document` or `hydrolog.testing` carries `hyetograph_type` only.
    - Every old Python name of the table imports or resolves, with a `DeprecationWarning`, to the new object (`pytest.warns`).
    - The GUI's `#commands/precip/hietogram` opens `precip hyetograph`, and the address shows the new path.
16. **Hydrograf: the public names.**
    - `hydrograph generate` with `hietogram_type`, `hietogram_alpha` and `hietogram_beta` gives the result of the new names, with the notice `deprecated`; `commands schema` names only the new options.
    - Its result, `hydrograph scenarios`, the rainfall's JSON and the error of an unknown type name only `hyetograph_type`, `hyetograph_types` and `unknown_hyetograph_type`.
    - A network's hand-off carries `hyetograph_type`, and Hydrolog 0.11.1 reads it (a contract test with `hydrolog.testing`).
    - Hydrograf's modules import with Hydrolog's `DeprecationWarning` turned into an error.

## Acceptance

1. **Old addresses.** On each deployment after D1 to D3, every old address of „Renames” opens what it opened on 2026-12-02, and the address bar shows the English form. The addresses of Obserwator's LinkedIn post are among them.
2. **No Polish common word left** in a routing table, a guide's ids, a server's paths, a new Archiwista project's layout, an export's categories, or a public name of the five members, outside E2's list and E17's deprecated aliases (the contract tests of Tests 2, 4, 12, 15 and 16, and a final search in each member).
3. **Archiwista's production after D4.**
   - `h07` and `kaczawa` have `areas/` and `layout`, and are still `archiwista-project/1`; `doctor` names both migrated and none mixed.
   - Their cards, their areas on the map, their groups and their pins are as before D4: the manifests differ only in `area.path`, the calls' area options and `layout`.
   - Hydrograf 0.8.1 reads `kaczawa`.
   - No Archiwista older than 0.5.1 reads `hydroni/projekty`.
4. **The set.** `verify-candidate` passes on candidate-20 under REL-6.5's rules; every member and Nogat are tagged, and so is `std-1.7`.
5. **Text unchanged.** The diff of the members' translation resources and guides changes no text for people, except where it names a renamed path or folder.
6. **Public names.** On hydrolog-test after D1 and hydrograf-test after D3, each renamed public name answers under its new name, its old name answers the same with the notice `deprecated`, and the catalogs, MCP's tool list and OpenAPI show only the new names. Hydrograf's page computes a design hydrograph and hands a network over to Hydrolog, which opens it.

## Risks

- **R1. A reference missed:** a test, a doc, a server's list of quiet paths, nginx, a CSS selector of an anchor.
  - Mitigation: the contract tests of Tests 2, 4, 12, 15 and 16, and a final search for the old words in each member.
  - A missed old link still works through its alias.
- **R2. An older reader of a project in the new names,** such as an Archiwista 0.5.0 on a desktop beside 0.5.1 on a server, both reading one shared folder, or a Hydrograf 0.8.0 bootstrapping from a set. Under `/1` it does not refuse cleanly: with an area it reports an invalid file, and without one it misses the exports, data folder and snapshots and writes the old names beside them („What older readers do with a project in the new names”).
  - Mitigation: the migration is explicit (E8). Consumers come first (E12): Hydrograf 0.8.1 before D4, and every Archiwista on a share at 0.5.1 before its projects are migrated; the release notes say so. `doctor` names a migrated or mixed project, `project-migrate` repairs a mixed one (E9, E15), and D4 keeps a backup.
  - What is left: a person who keeps an older Archiwista on a shared folder sees a migrated project as broken until he upgrades. The author accepted that with `/1`.
- **R3. Links into renamed folders,** such as QGIS projects pointing into `dane/` or `eksport/`.
  - Mitigation: the migration is explicit, `--check` names every folder, and `own_data_dirs` keeps a data folder's name.
- **R4. A rollback after a migration** restores D4's backup, and changes made in between are lost. So D4 migrates only after the deployment has been checked.
- **R5. Hydrolog-test and archiwista-test jump a minor.** Hydrolog goes `v0.10.2` → `v0.11.1`, bringing the whole 0.11 line, its server and jobs. Archiwista goes `v0.4.4` → `v0.5.1`, bringing Kartograf 0.10, Obserwator 3.5 and the base maps' new settings. D1 and D4 follow those CHANGELOGs, each needs the author's go, and each has its own rollback.
- **R6. Caches.** Browsers keep a `308` for good, which suits a permanent alias. The redirect refreshes Cloudflare's cache of the old guide's page. Hydrograf's assets carry `?v=` hashes (`bump_asset_versions.py`).
- **R7. The candidate's run.** `v0.7.0`'s macOS failures were the members' test races. Hydrolog's are fixed on its `develop`; Obserwator's known flake of the sources strip is not, and may fail macOS again. A failure is fixed in the member and gives a new candidate (REL-6.5).
- **R8. History keeps the old ids:** stored feedback contexts (`addressParameters`, `state.js:70-72`), access logs and statistics. The admin panel shows them as stored.
- **R9. The size of the internal renames:** 213 message keys and 45 of Hydrolog's files, and Hydrolog's 25 public names with their aliases. They are mechanical, and the catalogs' contract tests check them (`KEYS` of `test_gui_web.py:29`), but they make a large diff for a patch. The author kept them in the patches (questions 6 and 10).
- **R10. Removing the aliases breaks saved files.** Hydrolog 0.12.0 removes `hietogram_type` (E17), but people keep network documents with it: the GUI's saved `network.json`, the hand-offs. A reader of a released document that stops accepting a field changes what an older document can do, so by AGI-4.1 it would need `hydrolog-network/2`, with the author's consent (REL-1.4).
  - Mitigation: the removal step asks the author whether `hydrolog-network/1` keeps reading the old field or `hydrolog-network/2` comes (Follow-ups). Until then the 0.11.x line reads both.
- **R11. Consumers outside the round keep the old names.** Retman and Hydraulik call `precip hietogram`, pass `hietogram_type` and read the result's `hietogram_type`; Hydraulik's own options carry the word.
  - Mitigation: both pin an older Hydrolog commit, and the 0.11.x line answers their names. They move before they pin Hydrolog 0.12.0 (Follow-ups).
- **R12. Older Hydrologs and the new network field.** Hydrolog 0.11.0 and older refuse a design rainfall with `hyetograph_type` (`unknown_field`), so a network saved by 0.11.1, or a hand-off from Hydrograf 0.8.1, does not open in them.
  - Mitigation: D1 before D3, and the CHANGELOGs of 0.11.1 and 0.8.1 say it. Production runs one Hydrolog, deployed first.
- **R13. Kartograf's `--level` stays national (E2).** If the author wants those values English too, that changes `kartograf-store/1`'s segment names, which Archiwista reads: a plan of its own for a minor, not this round.

## Open questions (answered by the author, 2026-12-02)

1. **The regulamin's path: `terms.html`, with a permanent `308` from `regulamin.html`?**
   - Answered 2026-12-02: as recommended.
   - *Recommended:* yes (E6). It is a GUI's path like any other, and the kit names the file `nogat-terms.html` already; the page stays „Regulamin”.
   - Its cost: Kartograf `0.10.1` joins the round, DEV-15.7 and ECO-061 change, and so do the examples of `server-1.schema.json`.
   - Keeping `regulamin.html` would have made it one written exception to the new rule, and Kartograf would have left the round.
2. **`archiwista-project/2`?** Only the author's consent changes a version (REL-1.4).
   - Answered 2026-12-02: no („2 - nie, zostajmy przy /1”). The project file stays `archiwista-project/1`; E7, E9, E11, E12 and E15 carry the layout's rename within it.
   - *Recommended, not taken:* yes (E7 of the draft). ECO-085 asks for it, since a reader of `/1` cannot skip a renamed area path. Archiwista 0.5.0 and 0.4.4 and Hydrograf 0.8.0 would then have refused a migrated project cleanly (`unsupported_project_schema`, `project_schema_unsupported`), not as a broken file.
   - Staying at `/1`, as answered: those versions report a project with an area as an invalid file (Archiwista's `invalid_project_file`, Hydrograf's `project_file_invalid`), and Archiwista misses `exports/`, `data/` and `.versions/` without a word („What older readers do with a project in the new names”, checked in code).
3. **When does a project migrate?**
   - Answered 2026-12-02: as recommended.
   - *Recommended:* only by `project-migrate`; until then a project keeps its names (E8).
   - Migrating automatically on the next write needs nobody to act, but it renames folders a person's tools point to, and it breaks older installations on the same share without a warning.
4. **A new command in a patch?**
   - Answered 2026-12-02: as recommended.
   - *Recommended:* `project-migrate` and its route in 0.5.1. They are additive, and they only apply the fix.
   - The alternatives: an option of `doctor`, which today only reports; or Archiwista's renames in 0.6.0, against the author's „jako fixy”.
5. **The guides' anchors: 246 ids in three guides, 163 of them linked by a table of contents or the app.**
   - Answered 2026-12-02: as recommended.
   - *Recommended:* rename them all, with an alias table in each guide's script (E1, E4). They are in the address whenever the app's „(i)” opens the guide.
   - The alternatives: only the 163 linked ones, which leaves Polish ids that any link can still name; or none.
6. **The internal identifiers: now or later?**
   - Answered 2026-12-02: as recommended.
   - *Recommended:* in the same patches (E1 c). DEV-2.1 and DEV-15.2 already require them English, and a later rename would touch the same files again.
   - The alternative: each member's next minor, the patches renaming only addresses and written names (R9).
7. **Hydrolog-test before obserwator-test (D1, D2)?**
   - Answered 2026-12-02: as recommended.
   - *Recommended:* yes, so that Obserwator's link to `#statistics` lands where it says.
   - Otherwise the link opens Hydrolog's first section until D1.
8. **The content of existing exports?**
   - Answered 2026-12-02: as recommended.
   - *Recommended:* left as written (E10).
   - Renaming their category folders during the migration would make each export's `README.txt` name folders that no longer exist.
9. **Kit `1.4.2`?** Only the author's consent changes its version (REL-1.4).
   - Answered 2026-12-02: as recommended.
   - *Recommended:* yes, for the class `nogat-sources-terms` and the comments that name the terms' path. No behaviour changes.
10. **The public names with Polish words, outside this round?**
    - Answered 2026-12-02: no, into the patches („10 - niech wejdą do fixów, bo to był jawny błąd”): their Polish names were an explicit error under DEV-2.1 and DEV-2.4. E16 renames them, and E17, the coordinator's decision of the same day, keeps each old name a deprecated alias until its member's next minor.
    - *Recommended, not taken:* a plan of their own for the members' next minors, renamed without aliases (REL-1.1 allows a break in a `0.y` minor), with Hydrograf and Hydraulik changed in the same plan.
    - Aliases there would be the shims Nogat's twelfth principle forbids; E17 makes them a bounded exception, removed in those minors.

## Follow-ups (outside this plan's steps)

- **Removing the deprecated aliases (E17)** in the `v0.8.0` round's minors, each named in its member's CHANGELOG under Removed:
  - Hydrolog `0.12.0`: the command `precip hietogram` with its MCP tool and route, the option and keyword `hietogram_type`, the field `hietogram_type` beside `hyetograph_type` in `hydrolog-precip-hyetograph/1`, and every old Python name of its table; the notice code `deprecated` goes unless something else uses it.
  - Hydrograf `0.9.0`: the request fields `hietogram_type`, `hietogram_alpha` and `hietogram_beta`.
  - `hydrolog-network/1`'s `hietogram_type`: people keep files with it, so that step asks the author whether `/1` keeps reading it or `hydrolog-network/2` comes (R10; AGI-4.1, REL-1.4).
  - The GUI's hash alias `#commands/precip/hietogram` stays, as every address alias does (E4).
- **Retman and Hydraulik move to Hydrolog's new names** before either pins Hydrolog 0.12.0 (R11). Retman: `tools/hydrolog/calls.py:68`, `:76`, `:86-87`, `describe.py:115`, `manifest.py:120`, `devtools/readers/hydrolog.py:24`. Hydraulik: `data/rainfall.py` and `catalog/commands.py` on `feature/sfincs-swmm`; its own `--hietogram-type`, `--hietogram` and `invalid_hietogram` are Hydraulik's public names, for its own plan. Nogat's registry then names Hydraulik's new uses.
- **Kartograf's downloads** `kartograf.txt`, `.sh` and `.ps1` lack DEV-19.21's content word: a matter of form, not of language.
- **Removing Archiwista's reader of the old names,** in a later minor, once no project in them is known to remain (`doctor` names them, E8).
- **Kartograf's `--level`,** only if the author wants it English: a change of `kartograf-store/1`'s segments, for a minor of its own (R13).

## Appendices: the guides' anchors

„Line” is the line of the guide's page at the commits of the Status. „Linked from”: `guide` is the guide's own `href="#…"`; `app` is a link of the app (`guide=`, `guide:`, `anchor=`), which changes with the anchor. Every old anchor is a key of the guide's alias table (E4).

### Appendix A: Obserwator, `gui/web/instrukcja/index.html` → `gui/web/guide/index.html` (109 of 121 ids)

| Line | Old | New | Linked from |
|---|---|---|---|
| `:41` | `tresc` | `content` | guide |
| `:77` | `na-start` | `getting-started` | guide |
| `:79` | `na-start-title` | `getting-started-title` | — |
| `:81` | `czym-jest` | `what-it-is` | guide |
| `:82` | `czym-jest-title` | `what-it-is-title` | — |
| `:95` | `czego-oczekiwac` | `what-to-expect` | guide |
| `:96` | `czego-oczekiwac-title` | `what-to-expect-title` | — |
| `:115` | `trzy-kroki` | `three-steps` | guide |
| `:116` | `trzy-kroki-title` | `three-steps-title` | — |
| `:128` | `ekran` | `screen` | guide |
| `:130` | `ekran-title` | `screen-title` | — |
| `:143` | `panele` | `panels` | — |
| `:146` | `telefon` | `phone` | guide |
| `:153` | `adres` | `address` | guide |
| `:172` | `mapa` | `map` | guide |
| `:174` | `mapa-title` | `map-title` | — |
| `:177` | `znaki` | `symbols` | guide |
| `:190` | `lista` | `list` | guide |
| `:201` | `pomiary-biezace` | `current-measurements` | guide, app |
| `:231` | `wykres-godzinowy` | `hourly-chart` | guide |
| `:235` | `podklad` | `basemap` | — |
| `:247` | `serwis-operatora` | `operator-service` | guide |
| `:262` | `stacja` | `station` | guide |
| `:264` | `stacja-title` | `station-title` | — |
| `:268` | `karty` | `cards` | guide, app |
| `:285` | `zlewnia` | `catchment` | guide, app |
| `:299` | `dane` | `data` | guide |
| `:315` | `analizy` | `analyses` | guide |
| `:364` | `wykresy` | `charts` | guide |
| `:375` | `metody` | `methods` | guide |
| `:377` | `metody-title` | `methods-title` | — |
| `:380` | `metody-characteristic` | `methods-characteristic` | guide |
| `:383` | `metody-characteristic-wartosci` | `methods-characteristic-values` | app |
| `:400` | `metody-characteristic-progi` | `methods-characteristic-thresholds` | app |
| `:410` | `metody-rating` | `methods-rating` | guide |
| `:413` | `metody-rating-krzywa` | `methods-rating-curve` | app |
| `:425` | `metody-rating-okresy` | `methods-rating-periods` | app |
| `:430` | `metody-extremes` | `methods-extremes` | guide |
| `:433` | `metody-extremes-maksima` | `methods-extremes-maxima` | app |
| `:446` | `metody-extremes-jednorodnosc` | `methods-extremes-homogeneity` | app |
| `:451` | `metody-extremes-minima` | `methods-extremes-minima` | app |
| `:459` | `metody-lowflow` | `methods-lowflow` | guide |
| `:462` | `metody-lowflow-q` | `methods-lowflow-q` | app |
| `:480` | `metody-lowflow-h` | `methods-lowflow-h` | app |
| `:489` | `metody-lowflow-zrodla` | `methods-lowflow-sources` | — |
| `:494` | `metody-przedzialy` | `methods-intervals` | app |
| `:506` | `metody-duration` | `methods-duration` | guide, app |
| `:509` | `metody-duration-curve` | `methods-duration-curve` | — |
| `:512` | `metody-duration-classes` | `methods-duration-classes` | — |
| `:520` | `metody-duration-zones` | `methods-duration-zones` | — |
| `:523` | `metody-duration-zrodla` | `methods-duration-sources` | — |
| `:530` | `metody-regime` | `methods-regime` | guide, app |
| `:533` | `metody-regime-daily` | `methods-regime-daily` | — |
| `:539` | `metody-regime-parde` | `methods-regime-parde` | — |
| `:556` | `metody-regime-seasonality` | `methods-regime-seasonality` | — |
| `:564` | `metody-regime-zrodla` | `methods-regime-sources` | — |
| `:575` | `metody-temperature` | `methods-temperature` | guide, app |
| `:578` | `metody-temperature-harmonics` | `methods-temperature-harmonics` | — |
| `:586` | `metody-temperature-days` | `methods-temperature-days` | — |
| `:589` | `metody-temperature-years` | `methods-temperature-years` | — |
| `:592` | `metody-temperature-zrodla` | `methods-temperature-sources` | — |
| `:598` | `metody-trends` | `methods-trends` | guide, app |
| `:601` | `metody-trends-mann-kendall` | `methods-trends-mann-kendall` | — |
| `:608` | `metody-trends-runoff` | `methods-trends-runoff` | — |
| `:615` | `metody-trends-baseflow` | `methods-trends-baseflow` | — |
| `:623` | `metody-trends-zrodla` | `methods-trends-sources` | — |
| `:636` | `metody-opady` | `methods-precipitation` | guide |
| `:639` | `metody-opady-sumy` | `methods-precipitation-totals` | app |
| `:647` | `metody-opady-rezim` | `methods-precipitation-regime` | app |
| `:677` | `metody-opady-dni` | `methods-precipitation-days` | app |
| `:684` | `metody-opady-duze` | `methods-precipitation-heavy` | app |
| `:691` | `metody-opady-maksima` | `methods-precipitation-maxima` | app |
| `:698` | `metody-opady-kwantyle` | `methods-precipitation-quantiles` | app |
| `:707` | `metody-susze` | `methods-drought` | guide |
| `:710` | `metody-susze-ciagi` | `methods-drought-spells` | app |
| `:717` | `metody-susze-spi` | `methods-drought-spi` | app |
| `:739` | `metody-susze-wzgledny` | `methods-drought-relative` | app |
| `:757` | `metody-temperatura` | `methods-air-temperature` | guide |
| `:766` | `metody-temperatura-srednie` | `methods-air-temperature-means` | app |
| `:775` | `metody-temperatura-paski` | `methods-air-temperature-stripes` | app |
| `:803` | `metody-temperatura-dni` | `methods-air-temperature-days` | app |
| `:812` | `metody-temperatura-harmoniki` | `methods-air-temperature-harmonics` | app |
| `:821` | `metody-temperatura-hydrotermiczny` | `methods-air-temperature-hydrothermal` | app |
| `:850` | `metody-snieg` | `methods-snow` | guide, app |
| `:862` | `metody-trendy` | `methods-meteo-trends` | guide, app |
| `:899` | `pobieranie` | `downloads` | guide |
| `:901` | `pobieranie-title` | `downloads-title` | — |
| `:908` | `szeregi` | `series` | app |
| `:916` | `lista-stacji` | `station-list` | app |
| `:923` | `zlewnia-pliki` | `catchment-files` | guide |
| `:930` | `wyniki-analiz` | `analysis-results` | app |
| `:933` | `pmaxtp-pliki` | `pmaxtp-files` | — |
| `:936` | `przekazanie` | `handoff` | guide, app |
| `:945` | `wiersz-polecen` | `command-line` | guide |
| `:968` | `czytanie` | `reading-files` | — |
| `:997` | `licencje` | `licences` | guide |
| `:999` | `licencje-title` | `licences-title` | — |
| `:1022` | `pmaxtp-warunki` | `pmaxtp-terms` | — |
| `:1054` | `granice` | `borders` | guide |
| `:1062` | `mapa-zrodla` | `map-sources` | guide |
| `:1065` | `gdzie-wiersze` | `where-lines-appear` | guide |
| `:1072` | `cytowanie` | `citing` | — |
| `:1084` | `regulamin` | `terms` | guide |
| `:1086` | `regulamin-title` | `terms-title` | — |
| `:1088` | `serwis-publiczny` | `public-service` | guide |
| `:1092` | `prywatnosc` | `privacy` | guide |
| `:1102` | `zglos-uwage` | `feedback` | guide |
| `:1108` | `slowniczek` | `glossary` | guide |
| `:1110` | `slowniczek-title` | `glossary-title` | — |

### Appendix B: Hydrolog, `gui/web/instrukcja/index.html` → `gui/web/guide/index.html` (87 of 90 ids)

| Line | Old | New | Linked from |
|---|---|---|---|
| `:36` | `tresc` | `content` | guide |
| `:79` | `na-start` | `getting-started` | guide |
| `:81` | `na-start-title` | `getting-started-title` | — |
| `:83` | `czym-jest` | `what-it-is` | guide |
| `:84` | `czym-jest-title` | `what-it-is-title` | — |
| `:90` | `czego-oczekiwac` | `what-to-expect` | guide |
| `:91` | `czego-oczekiwac-title` | `what-to-expect-title` | — |
| `:110` | `pytania` | `questions` | guide |
| `:111` | `pytania-title` | `questions-title` | — |
| `:123` | `kto` | `who` | guide |
| `:124` | `kto-title` | `who-title` | — |
| `:133` | `trzy-kroki` | `three-steps` | guide |
| `:134` | `trzy-kroki-title` | `three-steps-title` | — |
| `:144` | `slowniczek` | `glossary` | guide |
| `:145` | `slowniczek-title` | `glossary-title` | — |
| `:160` | `ekran` | `screen` | guide |
| `:162` | `ekran-title` | `screen-title` | — |
| `:196` | `powiekszenie` | `zoom` | guide |
| `:206` | `hydrogram` | `hydrograph` | guide |
| `:208` | `hydrogram-title` | `hydrograph-title` | — |
| `:223` | `przyklad` | `example-hydrograph` | guide, app |
| `:266` | `siec` | `network` | guide |
| `:268` | `siec-title` | `network-title` | — |
| `:283` | `elementy-sieci` | `network-elements` | — |
| `:299` | `budowanie-sieci` | `network-building` | guide |
| `:316` | `klawisze-schematu` | `schematic-keys` | — |
| `:340` | `przyklad-siec` | `example-network` | app |
| `:359` | `siec-z-hydrografa` | `network-from-hydrograf` | guide |
| `:375` | `statystyka` | `statistics` | guide |
| `:377` | `statystyka-title` | `statistics-title` | — |
| `:392` | `przyklad-statystyka` | `example-statistics` | guide, app |
| `:403` | `kalkulatory` | `calculators` | guide |
| `:405` | `kalkulatory-title` | `calculators-title` | — |
| `:413` | `przyklad-kalkulatory` | `example-calculators` | app |
| `:433` | `polecenia` | `commands` | guide |
| `:435` | `polecenia-title` | `commands-title` | — |
| `:448` | `przyklad-polecenia` | `example-commands` | app |
| `:454` | `analizy-stacji` | `station-analyses` | guide |
| `:456` | `analizy-stacji-title` | `station-analyses-title` | — |
| `:459` | `analizy-stacji-dane` | `station-analyses-data` | — |
| `:467` | `analizy-stacji-polecenia` | `station-analyses-commands` | — |
| `:484` | `analizy-stacji-okres` | `station-analyses-period` | — |
| `:492` | `przyklad-stacja` | `example-station` | — |
| `:496` | `analizy-stacji-zrodla` | `station-analyses-sources` | — |
| `:509` | `eksport` | `export` | guide |
| `:511` | `eksport-title` | `export-title` | — |
| `:527` | `zrodla-danych` | `data-sources` | guide |
| `:530` | `przekazanie` | `handoff` | guide |
| `:543` | `telefon` | `phone` | guide |
| `:545` | `telefon-title` | `phone-title` | — |
| `:555` | `twoje-dane` | `your-data` | guide |
| `:567` | `problemy` | `troubleshooting` | guide |
| `:569` | `problemy-title` | `troubleshooting-title` | — |
| `:589` | `uruchomienie` | `running-locally` | guide |
| `:591` | `uruchomienie-title` | `running-locally-title` | — |
| `:605` | `metody` | `methods` | guide |
| `:607` | `metody-title` | `methods-title` | — |
| `:610` | `metody-czas-koncentracji` | `methods-concentration-time` | — |
| `:613` | `metoda-tc-kirpich` | `method-tc-kirpich` | app |
| `:616` | `metoda-tc-nrcs` | `method-tc-nrcs` | guide, app |
| `:619` | `metoda-tc-giandotti` | `method-tc-giandotti` | app |
| `:622` | `metoda-tc-faa` | `method-tc-faa` | app |
| `:625` | `metoda-tc-kerby` | `method-tc-kerby` | guide, app |
| `:637` | `metoda-tc-kerby-kirpich` | `method-tc-kerby-kirpich` | guide, app |
| `:641` | `metody-opad-projektowy` | `methods-design-rainfall` | — |
| `:644` | `metoda-rain-source` | `method-rain-source` | app |
| `:650` | `metoda-rain-euler-ii` | `method-rain-euler-ii` | guide, app |
| `:653` | `metoda-rain-timestep` | `method-rain-timestep` | guide, app |
| `:659` | `metody-opad-efektywny` | `methods-effective-rainfall` | — |
| `:662` | `metoda-losses-scs-cn` | `method-losses-scs-cn` | guide, app |
| `:667` | `metody-hydrogram-jednostkowy` | `methods-unit-hydrograph` | guide |
| `:670` | `metoda-uh-scs` | `method-uh-scs` | app |
| `:673` | `metoda-uh-nash` | `method-uh-nash` | app |
| `:677` | `metoda-uh-clark` | `method-uh-clark` | guide, app |
| `:680` | `metoda-uh-snyder` | `method-uh-snyder` | app |
| `:684` | `metody-trasowanie` | `methods-routing` | — |
| `:687` | `metoda-routing-muskingum` | `method-routing-muskingum` | app |
| `:692` | `metoda-routing-muskingum-cunge` | `method-routing-muskingum-cunge` | app |
| `:697` | `metoda-routing-cascade` | `method-routing-cascade` | app |
| `:701` | `metoda-routing-level-pool` | `method-routing-level-pool` | app |
| `:705` | `metody-statystyka` | `methods-statistics` | — |
| `:708` | `metoda-stats-flood-frequency` | `method-stats-flood-frequency` | guide, app |
| `:713` | `metoda-stats-distributions` | `method-stats-distributions` | app |
| `:717` | `metoda-stats-fit-method` | `method-stats-fit-method` | app |
| `:721` | `metoda-stats-fit` | `method-stats-fit` | guide, app |
| `:725` | `metoda-stats-plot` | `method-stats-plot` | app |
| `:729` | `metoda-stats-homogeneity` | `method-stats-homogeneity` | app |

### Appendix C: Hydrograf, `frontend/instrukcja/index.html` → `frontend/guide/index.html` (50 of 122 ids)

| Line | Old | New | Linked from |
|---|---|---|---|
| `:31` | `tresc` | `content` | guide |
| `:32` | `spis` | `toc` | — |
| `:38` | `na-start` | `getting-started` | guide |
| `:38` | `na-start-title` | `getting-started-title` | — |
| `:39` | `czym-jest` | `what-it-is` | guide |
| `:52` | `czego-oczekiwac` | `what-to-expect` | guide |
| `:73` | `zastosowania` | `uses` | — |
| `:78` | `pytania` | `questions` | guide |
| `:88` | `kto` | `who` | guide |
| `:98` | `jak-zaczac` | `how-to-start` | — |
| `:100` | `trzy-kroki` | `three-steps` | guide |
| `:109` | `slowniczek` | `glossary` | guide |
| `:118` | `zanim-zaczniesz` | `before-you-start` | guide |
| `:130` | `ekran` | `screen` | guide |
| `:145` | `tryby` | `modes` | — |
| `:161` | `warstwy` | `layers` | guide |
| `:185` | `podklady` | `basemaps` | — |
| `:220` | `linie-splywu` | `flow-lines` | guide |
| `:275` | `wyznaczanie` | `delineation` | guide |
| `:287` | `wynik` | `result` | — |
| `:310` | `parametry` | `parameters` | — |
| `:339` | `rzezba` | `relief` | — |
| `:353` | `objasnienia` | `explanations` | — |
| `:372` | `hietogram` | `hyetograph` | guide |
| `:396` | `wlasna-seria` | `custom-series` | guide |
| `:411` | `krok-opad` | `step-rainfall` | — |
| `:427` | `hydrogram` | `hydrograph` | guide |
| `:443` | `krok-amc` | `step-amc` | guide |
| `:456` | `zaawansowany` | `advanced` | guide |
| `:471` | `przekazanie` | `handoff` | guide |
| `:490` | `siec` | `network` | guide |
| `:505` | `siec-wynik` | `network-result` | guide |
| `:520` | `krok-sfincs` | `step-sfincs` | guide |
| `:534` | `hydrogram-sfincs` | `hydrograph-sfincs` | — |
| `:553` | `profil` | `profile` | guide |
| `:569` | `telefon` | `phone` | guide |
| `:584` | `uwagi` | `feedback` | guide |
| `:599` | `problemy` | `troubleshooting` | guide |
| `:600` | `objasnienia-wielkosci` | `quantities-explained` | guide |
| `:600` | `objasnienia-wielkosci-title` | `quantities-explained-title` | — |
| `:602` | `o-parametry` | `o-parameters` | — |
| `:726` | `o-ksztalt` | `o-shape` | app |
| `:760` | `o-rzezba` | `o-relief` | app |
| `:781` | `o-siec-rzeczna` | `o-river-network` | app |
| `:808` | `o-siec-zlewni` | `o-catchment-network` | — |
| `:857` | `o-opad` | `o-rainfall` | — |
| `:874` | `o-hydro-hietogram-type` | `o-hydro-hyetograph-type` | app |
| `:939` | `o-hydrogram` | `o-hydrograph` | — |
| `:1047` | `o-modele-hj` | `o-uh-models` | guide |
| `:1088` | `o-metody-tc` | `o-tc-methods` | guide |
