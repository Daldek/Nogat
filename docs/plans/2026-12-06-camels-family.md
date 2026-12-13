# Plan: the CAMELS family — CAMELS-PL finished, CAMELS-CZ of ČHMÚ added, geometry by Kartograf and the rest by Obserwator

Approved: Fable, 2026-12-06, delegated by the author (session of 2026-12-06: „Plany zatwierdza Fable”, „Wszystkie pytania rozwiaz wg rekomendacji Fable.”); review `~/workspace/wt/logs/fable-camels-family.md`.

Status: approved, 2026-12-06, with the edits of Fable's review applied (verdict: approve with edits). Code may start in the order of Steps (DEV-17.4); P0 and P1 are operations already under way and need no plan. The design marks „[proposed]” what N1's ECO or a tool's ADR fixes; the open questions are decided.

Requirements: HUB-5.2 (producers first), DEV-17.4, DEV-17.5, DEV-3.3, DEV-19.5, DEV §20, ECO-059, ECO-084, ECO-085, ECO-086, ECO-088, ECO-100, REL-1.4. Builds on [`2026-11-22-camels-pl.md`](2026-11-22-camels-pl.md) (its steps 3 and 4), Kartograf ADR-062, Obserwator ADR-036 and ADR-037, Archiwista A-ADR-063.

## The author's requests (2026-12-06)

> „Co do CAMELS - fakt, masz racje, zapomnialem o tym. Dzialamy wg twojej propozycji.”

The proposal he accepted (research `/data/nmt/agent-tmp/camels-research.md`, recommendation A):

- CAMELS-PL: its release synced into Obserwator's raw root, then the loose ZIP on the NAS removed;
- further CAMELS-type datasets as CAMELS-PL: geometry in Kartograf (group `hydro`), series and attributes in Obserwator (a provider joined to the national provider);
- ECO-086's split kept. The hybrid „Kartograf fetches the whole ZIP” (the author's idea of 2026-11-22, „pobieranie całości i jakoś rozdzielić te w magazynie”) is not taken.

## Facts (checked 2026-12-06)

### CAMELS-PL in production

- **The raw root holds the release.** Obserwator `app-352` ran `obserwator store sync --datasets pl.camels.release --root /mnt/magazyn/agent-tmp/obserwator` as the user unit `obserwator-camels-sync`, 22:17:21–22:23:02.
  - It wrote `archives/versions/api/records/23275336/files/CAMELS_PL_2.1/2026-12-06_7e8425dd/CAMELS_PL_2.1.zip`, 1,670,805,350 B, with its sidecar.
  - The sidecar records the source `https://zenodo.org/api/records/23275336/files/CAMELS_PL_2.1.zip/content` (downloaded from Zenodo, not copied from the NAS) and SHA-256 `7e8425dd6e078150c98ad26ed4903a52052da1481f393a52f4ac936bbb15cf4e`.
  - That SHA-256 equals the pin of 2.1.0 in Obserwator's `_camels.RELEASES`, which ADR-036 C3 took from the NAS copy. The NAS copy and the stored release are therefore the same bytes; P3 checks this once more before deleting.
- **The loose copy** `/mnt/magazyn/agent-tmp/camels-pl/`:
  - `CAMELS_PL_2.1.zip`, 1,670,805,350 B, MD5 `05d4c1884d535c78299477ac8a00703a` (research);
  - `CAMELS_PL_Data_Description.pdf`, 352,689 B;
  - `x/`, an unversioned extract of 2,629 files that lacks `model_parameters/LSTM/`'s 150 files (research).
- **Kartograf's store** holds `hydro/pl_camels/country/pl_catchments.gpkg` and `pl_gauging-stations.gpkg` with sidecars (2026-11-29), and Obserwator's data root holds the catchments (ADR-037, Nogat [PROGRESS](../PROGRESS.md)).
- **Series not yet built.** The three series `pl.camels.forcing_eobs_daily`, `pl.camels.forcing_g2dc_daily` and `pl.camels.simulations_daily` and the catalog `pl.camels.attributes` read the raw root (ADR-036 C3), so they could not be built before today. They are built with Obserwator 3.6.0's deployment.
- **CAMELS-PL releases.** Zenodo lists 1.0.0 (20133183, CC BY-NC 4.0), 2.0.0 (23102156) and 2.1.0 (23275336, the newest), from `https://zenodo.org/api/records/23275336/versions`. The December release is announced but not out.
- **Archiwista** (`develop` `8000041`, release 0.6.0) lists the data root's `catchments/` (A-ADR-063). Its Obserwator adapter has no CAMELS-specific code:
  - `_SERIES_UNITS` maps `day`, `week`, `month`, `half_year` and `hour`;
  - its index has `CHECK (time_unit IN ('day', 'week', 'month', 'half_year', 'hour'))`.

  So it knows neither `pl.camels.release`'s `time_unit` `release` nor its raw layout `archives/versions/api/records/…`. On 2026-12-06, 23:00–23:12, Archiwista 0.6.0 (with Obserwator's plugin 3.5.1) ran a read-only full scan, with a temporary index of its own, over the production raw root `/mnt/magazyn/agent-tmp/obserwator`, which holds P0's `CAMELS_PL_2.1.zip`, and over the data root: 59,174 entries, 0 new problems, exit 0 (`/data/nmt/agent-tmp/rel/arch060/reindex.err`). The data root holds no `pl.camels.*` series yet, so the scan says nothing of them; that half of P2's first check is open. Step 4 of the CAMELS-PL plan is therefore open for the release and the three series.

### CAMELS-CZ of ČHMÚ (Zenodo, read from the API and the ZIPs' central directories by HTTP range requests)

- **Record.** Concept 17338510 ([10.5281/zenodo.17338510](https://doi.org/10.5281/zenodo.17338510)) has three versions:
  - 1.0, record 17338511, 2025-10-13, no files;
  - 1.1, record [17593968](https://zenodo.org/records/17593968), 2025-11-12: `CAMELS-CZ.tgz`, `CAMELS-CZ-Hourly.tgz` and `Caravan-Extension-CZ.zip`;
  - the newest, record [17769325](https://zenodo.org/records/17769325), 2025-11-30, with no version label, titled „Caravan-CZ hourly - A global community dataset for large-sample hydrology for Czechia”.

  Its creators are the Czech Hydrometeorological Institute, Jakub Krejčí and Grey Nearing. The metadata licence of all three versions is `cc-by-4.0`.
- **Files of 17769325.** Zenodo publishes the size and MD5 of each:

  | File | Bytes | MD5 | Content |
  |---|---|---|---|
  | `CAMELS-CZ.zip` | 706,970,757 | `f614413ba5c58630ce5cae4ed1fc7e3c` | daily streamflow, ERA5-Land and ČHMÚ forcing |
  | `Caravan-Extension-CZ.zip` | 913,172,886 | `201ca7897c52adca3ca32811c0f6d457` | daily streamflow and ERA5-Land forcing |
  | `CAMELS-CZ-Hourly.zip` | 2,336,125,195 | `182308706b70a616045ca12ecfd6466f` | hourly streamflow, ERA5 and ČHMÚ forcing, 2016–2025 |

- **`CAMELS-CZ.zip`** has 507 entries:
  - `attributes/camelscz/`: `attributes_caravan_camelscz.csv` (249 gauges, 15 columns of climate indices), `attributes_hydroatlas_camelscz.csv` (250 gauges, 197 columns) and `attributes_other_camelscz.csv` (250 gauges: `gauge_id`, `area`, `country`, `gauge_lat`, `gauge_lon`, `gauge_name`);
  - `shapefiles/camelscz/camelscz_basin_shapes.{shp,shx,dbf,prj,cpg}`;
  - `timeseries/csv/camelscz/` and `timeseries/netcdf/camelscz/`, 249 files each, 1,937,317,109 B unpacked together;
  - `license/camelscz/license_camels_cz.md`.
- **Daily CSV.** Each file has 46 columns: `date`, `streamflow`, 39 ERA5-Land columns (suffix `_ERA5_LAND`) and five ČHMÚ columns (`temperature_2m_{max,min,mean}_CHMI`, `total_precipitation_sum_CHMI`, `potential_evaporation_sum_FAO_PENMAN_MONTEITH_CHMI`). `camelscz_U4326000.csv` runs from 1980-01-01 to 2025-01-01.
- **Gauges.** `attributes_other` names 250 gauges and the shapefile and series 249. `P4153300` (12,177 km², 49.633° N 14.247° E) has attributes only.
- **Shapefile.** 249 polygons in WGS 84 (`.prj` `GCS_WGS_1984`). There is no gauge geometry; the gauges' points are only the coordinates in `attributes_other`.
  - Fields: `gauge_id` (`camelscz_<code>`), `id` (six digits), `ID_FEWS` (e.g. `U4326000`), `BasinArea`, `CHMI_Googl` (`CHMI_Forecast/Google_Forecast` on every record).
  - The five members are byte-equal (CRC) in `CAMELS-CZ.zip` and `Caravan-Extension-CZ.zip`. `CAMELS-CZ-Hourly.zip`'s `.dbf` differs (CRC `d35d6745`).
  - Members of `CAMELS-CZ.zip` (SHA-256 computed from the unpacked bytes):

    | Member | Bytes | CRC | SHA-256 |
    |---|---|---|---|
    | `.shp` | 53,320,368 (40,159,867 deflated) | `32f0a163` | `92d9fb8031178d978cc05e96284484ebda4df780f9c6d06da4f50f1b4be42c52` |
    | `.shx` | 2,092 | `b3628eb8` | `c158260eb6cd0c22db8ca6fd4769cd3063d55eec0594a1407cdea1adf770392c` |
    | `.dbf` | 84,605 | `d40cea7e` | `563bc258059f19540c88be9137c2d874bdf46e274ef25b9ca05b53a1fbc7b5d2` |
    | `.prj` | 145 | `af437f55` | `a02a27b1d1982c8516d83398e85a3c8b1aef1713c13ef4d84d7bde17430c07c4` |
    | `.cpg` | 5 | `0e813c50` | `3ad3031f5503a4404af825262ee8232cc04d4ea6683d42c5dd0a2f2a27ac9824` |

- **Codes.** The shapefile's `id` is ČHMÚ's station number (`DBC`). All 249 values are in ČHMÚ's `https://opendata.chmi.cz/hydrology/historical/metadata/meta1.json` (831 stations), whose `objID` is `0-203-1-<DBC>`, the WIGOS form Obserwator's provider `CHMU` uses (`_WIGOS_CODE`).
  - The letter code is not a rule: `ID_FEWS` = letter + `4` + `DBC` holds for 240 gauges. Nine differ, e.g. `P4163200` → `163300`, `L8LUCI00` → `169500`, `O8SACE00` → `277000`, `24042409` → `216000` (Žatec, Ohře).
  - Positions: 248 gauges of `attributes_other` lie within 0.5 km of ČHMÚ's station (median 4 m). Žatec lies 7.7 km off.
- **Licence, contradicted inside.** The record's metadata says CC BY 4.0. Each ZIP's licence file says: „The Creative Commons Attribution 4.0 International License [CC-BY-NC-4.0](https://creativecommons.org/licenses/by-nc/4.0/) applies to all data in this repository.” The record's description states no licence.
- **Citation.** The record's „How to Cite” asks for: „Krejči, J. & Nearing, G. (2025). CAMELS-CZ: A catchment attributes and meteorology dataset for large-sample studies in Czechia [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.17593968”. The DOI is written as a Google search address, and it is 1.1's DOI, not that of record 17769325.
- **Coverage relevant to PL** (research): Labe at Děčín (`P4245000`, 51,236 km²) and Ústí, 12 gauges in the Odra, Opava and Ostravice region, about 10 in the Lužická Nisa and Liberec area, and Morava/Dyje.
- **ERA5-Land** ([CDS](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-land), the catalogue API `api/catalogue/v1/collections/reanalysis-era5-land`) is under `CC-BY-4.0`, DOI 10.24381/cds.e2161bac. Users „must” cite the catalogue entry and attribute the Copernicus programme:
  - „Generated using or contains modified Copernicus Climate Change Service information <2019>. Neither the European Commission nor ECMWF is responsible for any use that may be made of the Copernicus information or data it contains.”
  - „Muñoz Sabater, J. (2019): ERA5-Land hourly data from 1950 to present. Copernicus Climate Change Service (C3S) Climate Data Store (CDS). DOI: 10.24381/cds.e2161bac”
- **HydroATLAS** (the source of `attributes_hydroatlas`): „licensed under a Creative Commons Attribution (CC-BY) 4.0 International License” ([hydrosheds.org/hydroatlas](https://www.hydrosheds.org/hydroatlas)).
- **ČHMÚ open data** are CC BY 4.0 (DEV §20, C).

### Other CAMELS-type datasets (research of 2026-12-06; Caravan-DE re-read today)

| Dataset | Relevance to PL/CZ | Licence | This plan |
|---|---|---|---|
| [Caravan-DE](https://zenodo.org/records/14755229) v1.1.1 (2025-01-28, `caravan_de.zip` 6,085,830,462 B) | 8 gauges on the Lausitzer Neiße (Zittau 1, Hartau 1, Rosenthal 1, Görlitz, Podrosche 3, Klein Bademeusel, Schlagsdorf, Guben 2), whose catchments reach into CZ and PL | CC BY 4.0 | question 7 |
| [CAMELS-DE](https://zenodo.org/records/16755906) 1.1.0 | no gauge on the Oder, Neiße or Elbe main stems; the same layout as CAMELS-PL | CC BY 4.0 | not added |
| [GRDC-Caravan](https://zenodo.org/records/15349031) 0.6 | CZ 29, DE border gauges, no PL | ČHMÚ's data CC BY-NC-ND 3.0 CZ inside | not added (ND; the same ČHMÚ gauges come under CC BY 4.0 directly) |
| [EStreams](https://zenodo.org/records/17598150) 1.4 | PL 1,287, CZ 566, no streamflow series | CC BY-NC 4.0, E-OBS | not added |
| [LamaH-CE](https://zenodo.org/records/5153305) 1.0 | 61 ČHMÚ gauges of the Danube basin, no PL | CC BY vs. CC BY-SA, a no-warning clause on ČHMÚ's data | not added (tar.gz without range reads, frozen since 2021) |
| [Caravan](https://zenodo.org/records/15530022) 1.6 | no PL; CZ only within LamaH | per subset | not added |
| CAMELS-CZ of Charles University (Jeníček et al.; [EGU26-5442](https://doi.org/10.5194/egusphere-egu26-5442), [camels.cz](https://www.camels.cz/)) | 453 catchments in CZ | not published as data | watch list |
| CAMELS-SK, -AT, -LT, Baltic | none found | — | — |

## Design

### The family rule (generalised ECO-086)

The rule holds for every CAMELS-type dataset the ecosystem takes, CAMELS-PL included:

- **Geometry goes to Kartograf.** A product of the group `hydro`: the release's boundary members read by HTTP range requests (the whole ZIP as fallback) and kept as published (DEV-19.5).
- **The rest goes to Obserwator.** Under a provider of the dataset, joined (`joins`) to the national provider whose gauges these are:
  - the release kept whole in the raw root;
  - series and the attribute catalog built from it;
  - catchments read from Kartograf's store into a derived slot of the national provider.
- **Observed discharge is not built twice.** When the dataset's streamflow equals what Obserwator already holds from the national provider, it is not built again (CAMELS-PL: IMGW-PIB's, equal on nine gauges).
- **Releases are pinned in each tool.** Each tool pins the releases it supports by record id, the ZIP's size and MD5, and the size, CRC and SHA-256 of each member it reads (ADR-062 decision 3, ADR-036 C3).
  - A release without a version label is named by its record id (question 3).
  - The concept record only tells that a newer release exists; a new release enters by a patch release of each tool after its layout is checked.
- **A dataset is ingested only under a licence that allows the ecosystem's use** (ECO-088). When the publisher's record and a file inside the release disagree, the more restrictive licence governs and is recorded. Attribution travels with every export.
- **Each piece carries only its own lines.** A Kartograf file carries no forcing lines.
- **Archiwista** gets the new values through its existing Kartograf and Obserwator adapters, changed and released before a producer writes them on the shared store (ECO-085).

### CAMELS-PL: finished (P0–P3)

- **P0** (done 2026-12-06): `pl.camels.release` 2.1.0 is in the raw root (Facts).
- **P1, with Obserwator 3.6.0's deployment:**
  - `series build` of the three `pl.camels.*` series and `store catalog --provider CAMELS`;
  - E-OBS stays off on the public instance (`[obserwator.instance] e_obs` unset, ADR-036 C8);
  - `catchments build` is `unchanged` (ADR-037 C5).
  - its writes to the shared data root wait for P2's read-only check (ECO-085, Steps).
- **P2, Archiwista: the rest of step 4 of [`2026-11-22-camels-pl.md`](2026-11-22-camels-pl.md).** Its scan of the raw root gains:
  - the slot of `pl.camels.release`: `time_unit` `release` and the layout `archives/versions/api/records/<record>/files/<stem>/<label>_<sha8>/`;
  - the data root's `series/versions/camels_*` and `stations/versions/camels_attributes`;
  - RD with S and P on CAMELS-PL's IMGW-PIB data (ECO-088).

  Kartograf's `hydro/pl_camels` goes through its Kartograf adapter, as any segment (it is in the store since 2026-11-29). The release is backed up by the deployment's `rsync` timer (ECO-084), not by an Archiwista job.
- **P3: the loose copy removed.** Two conditions come first:
  - `sha256sum` of `camels-pl/CAMELS_PL_2.1.zip` equals the stored release's `7e8425dd…`;
  - the backup copy of the raw root (ECO-084) holds the release.

  Then `CAMELS_PL_2.1.zip` and `x/` are deleted. The PDF stays: it is the only local copy of the data description from which L's fields come (ADR-036's erratum of 2026-11-30), and it is 352 KB (question 8).
- **The December release of CAMELS-PL.** When published, it enters by a Kartograf patch and an Obserwator patch after each checks its layout (ADR-062, ADR-036), and then by `store sync --release` into the raw root. It is no new step of this plan.

### CAMELS-CZ of ČHMÚ (N1, K1, O1, A1)

**Keys** (question 2, decided: by publisher, so that Charles University's CAMELS-CZ can take its own):

| Where | Key [proposed] | Kept free for Charles University |
|---|---|---|
| Nogat registry, data source | `camels-cz-chmu` | `camels-cz-cuni` |
| Kartograf descriptor, segment (ADR-044 D7) | `cz.camels.chmu`, `hydro/cz_camels_chmu` | `cz.camels.cuni` |
| Obserwator provider, key prefix (`[A-Z][A-Z0-9]{1,15}`, `DATASET_KEY_PATTERN`) | `CAMELSCHMU`, `cz.camelschmu.*` | another token |

**Kartograf (K1): geometry.**

- **Command.** `hydro download --product camels --country cz --whole-country`, the descriptor `cz.camels.chmu` (provider name „CAMELS-CZ (ČHMÚ)”), EPSG:4326, licence `CC-BY-NC-4.0` (question 1).
- **Release.** Record 17769325, file `CAMELS-CZ.zip`, its size and MD5 above, the five members' size, CRC and SHA-256 above.
  - The release is named `17769325` and labelled `2025-11-30` (question 3).
  - Record 1.1 (17593968) is refused: its CAMELS-CZ is a `.tgz`, which range requests cannot read, and a newer record superseded it. Record 1.0 has no files.
- **Engine.** `release_files` gains themes of several members (question 6): a `ReleaseFile` names a set (the shapefile's five members by one stem pattern). The unit is stored when every member checks; the main member is `.shp`; the sidecar names each member's path, size, CRC and SHA-256.
  - About 40.2 MB is transferred by range of the 707 MB ZIP.
  - Only the catchments theme exists. The release has no gauge geometry: the points stay in Obserwator's catalog.
- **Store.** `hydro/cz_camels_chmu/country/cz_catchments.shp` with its four companions, as published.
- **Lines.** C and CP (ČHMÚ, question 4) and LC [proposed, N1], LC naming CC BY-NC 4.0. A terms line only if N1 decides that the NC clause needs one (Lines below).
- **Restricted.** The segment `hydro/cz_camels_chmu` is left out of `kartograf gui serve` and of every public read until N1 records ČHMÚ's written CC BY confirmation (question 1). How: the descriptor `cz.camels.chmu` carries a `restricted` flag [proposed; K1's ADR], and Kartograf's servers leave a restricted segment out unless the instance turns on a switch for it, off by default. The flag travels with the descriptor, so no public instance keeps a segment list in step. Obserwator's `catchments build` reads the store through Kartograf's read API, which is no public read, and is gated by Obserwator's own switch `camels_cz`.
- **CAMELS-PL is unchanged:** a run of 2.1.0 is `unchanged`.

**Obserwator (O1): attributes, series, the join, the catchments.**

- **Provider `CAMELSCHMU`** (short name „CAMELS-CZ (ČHMÚ)”, country CZ, `joins = "CHMU"`, codes `_WIGOS_CODE`). It has no station list of its own: its gauges are ČHMÚ's, as CAMELS-PL's are IMGW-PIB's (ADR-036 C1).
- **The code mapping, U-codes to WIGOS:**
  - `camelscz_<ID_FEWS>` → the shapefile's `id` (DBC) → `0-203-1-<DBC>`.
  - The table is built from the release's `.dbf`, never from the letter code, since 9 of 249 differ.
  - It is checked against `CHMU`'s station catalog: a code missing there is a warning and the gauge is left out.
  - `P4153300` (attributes only, no `id`) is left out with a notice.
  - Žatec's 7.7 km offset is a warning in the catalog build, not a failure.
- **Datasets** [proposed]:
  - `cz.camelschmu.release`: the ZIP `CAMELS-CZ.zip` as published, `time_unit` `release`, the raw layout `archives/versions/api/records/17769325/files/CAMELS-CZ/…`, ADR-036's checks (size, MD5, layout, series headers) before any write (question 5: the hourly ZIP is not taken now);
  - `cz.camelschmu.forcing_era5land_daily`: the 39 ERA5-Land catchment means;
  - `cz.camelschmu.forcing_chmu_daily`: ČHMÚ's precipitation, temperatures and FAO Penman–Monteith PET;
  - `cz.camelschmu.attributes`: the catalog of the three attribute files, joined into the `CHMU` station of the same WIGOS code (`properties.camels`, ADR-036 C6 and C10).
- **Streamflow is not built again** when it equals `cz.chmu.hydro_daily`. The record's `streamflow` is Caravan's specific discharge [Caravan's format, to be confirmed by O1's ADR]. O1 compares at least nine gauges day by day after the area conversion and records the result in Results; on a difference, O1's ADR decides and the author is told.
- **Catchments of ČHMÚ's gauges:** the derived slot `catchments:cz.chmu.catchments`, read from Kartograf's store by its read API (ADR-037 C1 to C9 for `CHMU`):
  - no reprojection (WGS 84 already);
  - repaired geometries named;
  - outlines at 20 m and 200 m;
  - the upstream gauges by the 99 % rule;
  - the instance's `CHMU` filter.
- **GUI.** On an instance with `camels_cz` on, the ČHMÚ station panel gains „Zlewnia” and the CAMELS-CZ attributes, shown as for IMGW-PIB's gauges; with it off, the panel shows neither (below).

**All `cz.camelschmu.*` restricted** (question 1).

- Every `cz.camelschmu.*` dataset, its attributes merged into the `CHMU` stations (`properties.camels`) and the derived slot `catchments:cz.chmu.catchments`, with the „Zlewnia” panel of ČHMÚ's stations in the GUI, sit behind one instance switch `camels_cz` (`[obserwator.instance]`, `ProviderAdapter.restricted`), off on the public instance. It is a switch of its own, not `e_obs`.
- ERA5-Land-derived series are not exempt: ERA5-Land is CC BY 4.0, but the catchment means are the dataset's product and carry its licence.
- CAMELS-CZ has no E-OBS series.
- CAMELS-PL's gating is unchanged (ECO-086 decision 8).

**Lines (N1, DEV §20)** [proposed; N1's ECO fixes codes and wording]:

| Code | Text | Processed text | Order |
|---|---|---|---|
| LC, LCP | Źródło danych: Krejči, J. & Nearing, G. (2025). CAMELS-CZ: A catchment attributes and meteorology dataset for large-sample studies in Czechia [Dataset]. Zenodo. https://doi.org/10.5281/zenodo.17769325, licencja CC BY-NC 4.0 (https://creativecommons.org/licenses/by-nc/4.0/) | Dane CAMELS-CZ zostały przetworzone | after L, LP |
| EL | Generated using or contains modified Copernicus Climate Change Service information 2019. Neither the European Commission nor ECMWF is responsible for any use that may be made of the Copernicus information or data it contains. Muñoz Sabater, J. (2019): ERA5-Land hourly data from 1950 to present. Copernicus Climate Change Service (C3S) Climate Data Store (CDS). DOI: 10.24381/cds.e2161bac, licencja CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/) | — | after E |

- **The short form** LCK is „Źródło: CAMELS-CZ (ČHMÚ), CC BY-NC 4.0”.
- **What carries which lines:**
  - every CAMELS-CZ product carries LC, and LCP once processed;
  - the streamflow, the `_CHMI` forcing and the boundaries carry C and CP (question 4);
  - the ERA5-Land series and the Caravan climate indices derived from them carry EL;
  - the HydroATLAS attributes carry LC only (within the release and under its licence, as G2DC-PL+'s means within CAMELS-PL).
- **A terms line or the link** (DEV-20.7): N1 decides whether CC BY-NC 4.0's non-commercial clause needs a terms line in RE's form or is satisfied by the licence's link in LC, LCP and LCK, and records the decision in the ECO. ČHMÚ's lines name the licence with its link.
- **When ČHMÚ confirms CC BY in writing,** the change of LC's, LCP's and LCK's licence text is a kit patch and an erratum of N1's ECO, not a new ECO.
- **The kit's regulamin** gains the blocks `camels-cz` and `c3s`, in the kit's next minor. The regulamin's version follows REL-1.4 as in ECO-086: a GUI that keeps neither block fills the same page.

**Hydrolog.** No step:

- CAMELS-CZ publishes no hydrological signatures. Its Caravan climate indices are Meteorolog's domain ([`2026-12-06-computation-tools.md`](2026-12-06-computation-tools.md)).
- Step 6 of the CAMELS-PL plan (forcing for the author's simulations) waits for the author. It may then read ERA5-Land and ČHMÚ forcing for CZ from an Obserwator instance with `camels_cz` on (CC BY-NC 4.0, question 1); it needs no E-OBS notice.

### Watch list

- **CAMELS-CZ of Charles University** (Jeníček et al., 453 catchments; EGU26-5442, camels.cz): no data release yet. Once it is published, a plan of its own uses the keys kept free above and checks its licence and codes the same way.
- **CAMELS-PL's December release:** patches of Kartograf and Obserwator (above).
- **A new record of CAMELS-CZ (ČHMÚ):** read its layout, then patch K1's and O1's registries. A record without a version gets its record id as the name.
- **Caravan-DE's eight Lausitzer Neiße gauges** (question 7): not taken now; revisited if Obserwator gains a German provider to join them to.

## Steps

| Step | Project, release | Content | Depends on | Check |
|---|---|---|---|---|
| P0 | Obserwator, production operation | `pl.camels.release` 2.1.0 synced into the raw root (done 2026-12-06, unit `obserwator-camels-sync`) | — | the sidecar's SHA-256 equals `_camels.RELEASES`' pin `7e8425dd…` (done) |
| P1 | Obserwator `v3.6.0`, the deployment | `series build` of the three `pl.camels.*` series, `store catalog --provider CAMELS`; `e_obs` off on the public instance; `series/versions/camels_*` and `stations/versions/camels_attributes` written to the shared data root only after P2's read-only check of them | P0; P2's read-only check passed or skipped-with-warning (ECO-085); the deployment's approval | 869 gauges in each series' index; `datasets list` on the public instance shows neither the release nor the E-OBS series nor the simulations; `catchments build` `unchanged` |
| P2 | Archiwista, its next release (the CAMELS-PL plan's step 4) | first, its current scan run read-only over a copy of the raw and data roots holding P0, before P1 writes `series/versions/camels_*` and `stations/versions/camels_attributes` to the shared data root (ECO-085). The raw-root half is done: Archiwista 0.6.0 (Obserwator's plugin 3.5.1), 2026-12-06 23:00–23:12, read-only with a temporary index over the production raw root holding P0 and the data root, 59,174 entries, 0 new problems, exit 0 (Facts). The data-root half is open: no `pl.camels.*` series exist yet, so P1's series and catalog are built into a copy of the data root and scanned there. If that scan fails rather than skips on the `release` unit or the new layout, P2 becomes an Archiwista patch release that precedes P1. Then the unit `release`, the raw layout `api/records/…`, the `camels_*` series and the catalog `camels_attributes` in its Obserwator adapter and index, RD with S and P (ECO-088), as skipped-with-warning where it cannot show a value (ECO-085) | — (P0 is written already) | its gate; a scan of that copy lists the release, the three series and the catalog with their lines and fails on nothing |
| P3 | the NAS, an operation with the author's approval | `CAMELS_PL_2.1.zip` and `x/` deleted from `/mnt/magazyn/agent-tmp/camels-pl/`; the PDF kept (question 8) | P0; the backup copy holds the release (ECO-084) | `sha256sum` of the loose ZIP equals `7e8425dd…` before deletion; Obserwator's `store check --datasets pl.camels.release` passes after it |
| N1 | Nogat, the next standard minor | an ECO decision: the family rule above, in ECO-088's words; CAMELS-CZ of ČHMÚ as a source under CC BY-NC 4.0, recorded as the governing licence with the conflict of the record (CC BY 4.0) and the licence file (CC BY-NC 4.0) as the reason (questions 1 to 4); ERA5-Land as a source of its forcing; DEV §20 rows LC, LCP and EL, the short form LCK, a new rule of DEV §20 in DEV-20.12's form (which data carry them); DEV-20.7: whether the NC clause needs a terms line in RE's form or is satisfied by the licence's link, decided and recorded; the kit's blocks `camels-cz` and `c3s` (kit minor); the registry's data sources `camels-cz-chmu` and `era5-land`, Kartograf's product `kartograf-camels-cz-chmu`, Obserwator's provider `CAMELSCHMU`. The ECO records that the author asks the dataset's authors about the licence himself (question 1) and that an answer confirming CC BY is a kit patch and an N1 erratum. N1 also checks that ECO-088's own CAMELS-PL ruling (the PDF says NC, the record CC BY) reads consistently with the rule as applied here; CAMELS-PL is not reopened | approval | Nogat's gate, `validate`, `standard` |
| K1 | Kartograf, its next minor | multi-member release themes in `release_files` (question 6); the descriptor `cz.camels.chmu` with record 17769325 pinned, licence `CC-BY-NC-4.0` and the `restricted` flag; record 1.1 refused; lines C, CP and LC naming CC BY-NC 4.0; `kartograf.testing` builds a CZ store for O1; ADR | N1 merged (it does not wait for the answer on the licence) | its gate. Tests, on local fixtures only, no network in pytest: a synthetic ZIP with a five-member shapefile for the range requests and the multi-member theme; a pinned size changed in a test is `release_layout` with nothing written. Live checks, run by hand and recorded in Results: 17769325 read by range (about 40 MB), the five members' SHA-256 equal to those above; `hydro download --product camels --country pl` `unchanged` |
| O1 | Obserwator, its next free minor after the computation-tools plan's (`v3.7.0`–`v3.9.0` held there) | provider `CAMELSCHMU`, its four datasets behind the switch `camels_cz`, the code mapping from the `.dbf`, the catalog joined into `CHMU`, the streamflow comparison, `catchments:cz.chmu.catchments` from K1's store, the GUI, lines, ADR, manual | N1, K1 released | its gate. Tests, on local fixtures only, no network in pytest: synthetic CSV headers and a fixture `.dbf` for the code mapping. Live checks, run by hand against a private raw and data root, not `/mnt/magazyn`'s shared raw and data roots, until A1 is deployed in D1 (ECO-085), and recorded in Results: `store sync --datasets cz.camelschmu.release` checks the MD5 `f614413b…`; `Caravan-Extension-CZ.zip` adds nothing to `CAMELS-CZ.zip` (question 5); 249 codes mapped, each found in `CHMU`'s catalog; both forcing series built for 249 gauges; the streamflow comparison on ≥ 9 gauges; a ČHMÚ station's panel shows its catchment with the upstream ones faint (screenshot) |
| A1 | Archiwista, its next minor | the segment `hydro/cz_camels_chmu` with a multi-member unit (Kartograf adapter, question 6); the provider `CAMELSCHMU`, its datasets and `catchments:cz.chmu.catchments` (Obserwator adapter); ECO-085 additive values | P2, K1, O1 released | its gate; a scan of K1's and O1's test stores lists every new slot |
| D1 | the author's instance | Kartograf K1, Obserwator O1, Archiwista A1 deployed; `hydro download --product camels --country cz`; `store sync --datasets cz.camelschmu.release`; `series build`, `store catalog --provider CAMELSCHMU`, `catchments build`; `camels_cz` off and `hydro/cz_camels_chmu` out of the public instance | A1 deployed before K1 or O1 writes the shared store (ECO-085, question 6) | the deployment's checks; Archiwista's scan after it fails on nothing |

Order by HUB-5.2: Obserwator's operations (P0, P1) and Archiwista's P2 finish CAMELS-PL first and touch no interface of the plan. P2's read-only check gates P1's writes to the shared data root (ECO-085); if it fails rather than skips, an Archiwista patch release comes before P1. Then Nogat (N1), Kartograf (K1), Obserwator (O1), Archiwista (A1), deployment (D1), under CC BY-NC 4.0 whatever the answer on the licence; an answer confirming CC BY changes only the lines and the switch's default, by patches. P3 needs only P0 and the backup. P2 may start now: Obserwator 3.4.0 has written these values since 2026-11-29, and P0 wrote the release on the shared store today.

## Risks

- **Archiwista and the release already on the store.** P0 wrote `pl.camels.release` on the shared store before Archiwista accepts the unit `release` (ECO-085 asks the reverse), and the store is append-only, so it is not rolled back. Archiwista 0.6.0's read-only scan of the raw root holding it found no new problem (P2); the series are checked by P2 before P1 writes them, so the order holds for them.
- **CAMELS-CZ's licence.** The record says CC BY 4.0, the file inside says CC BY-NC 4.0 under the CC BY title. CC BY-NC 4.0 governs and is recorded (ECO-088, question 1), so every `cz.camelschmu.*` dataset and Kartograf's segment are restricted. If ČHMÚ confirms CC BY in writing, the switch, the flag and the lines change by patches, not a redesign.
- **The CHMU station panel under CC BY-NC.** The switch `camels_cz` must also hide the catchment and the CAMELS-CZ attributes in the ČHMÚ station panel, or a public instance leaks NC data through the national provider `CHMU`.
- **ECO-088 paraphrased.** The draft of this plan paraphrased ECO-088 as „the publisher's record governs the licence”; that paraphrase must not be copied into N1's ECO.
- **Irregular versions.** 1.0 has no files, 1.1 is `.tgz`, and the newest has no version and a title („Caravan-CZ hourly”) other than the citation's. A next record may change the layout again. The pins refuse it until checked.
- **The citation's DOI** names 1.1, whose files differ from 17769325's (question 3).
- **The code mapping** rests on the `.dbf`'s `id`. A next record may drop it; then the mapping must come from `attributes_other` by position against ČHMÚ's catalog, and Žatec shows that positions can be 7.7 km off.
- **Two downloads of one record:** Kartograf reads about 40 MB by range, Obserwator the 707 MB ZIP whole. This is accepted, as for CAMELS-PL.
- **Obserwator's minor numbers** are held by the computation-tools plan up to `v3.9.0`, so O1 may wait for a free minor.

## Open questions

1. **CAMELS-CZ's licence.** Decided (Fable, 2026-12-06), confirmed by the author on 2026-12-07 („Przyjmij teraz bardziej restrykcyjna, a ja sie dopytam autora.”): CC BY-NC 4.0 governs and is recorded until the dataset's authors state otherwise in writing; the draft's alternative, corrected, is the design. Every `cz.camelschmu.*` dataset, the derived slot `catchments:cz.chmu.catchments` and Kartograf's segment are restricted behind one instance switch; LC and LCK name CC BY-NC 4.0 with its link. The author asks the dataset's authors (Jakub Krejčí, ČHMÚ) himself; the steps do not wait for the answer. The draft's recommendation (CC BY 4.0, served by default) is what happens only after a written confirmation. Reason: ECO-088 says that when sources conflict the more restrictive licence governs and is recorded, and the draft's „the record governs” misstated the rule; the licence file inside the bytes the ecosystem would redistribute (`CAMELS-CZ/license/camelscz/license_camels_cz.md`, read 2026-12-07) says „The Creative Commons Attribution 4.0 International License [CC-BY-NC-4.0](https://creativecommons.org/licenses/by-nc/4.0/) applies to all data in this repository.”, naming CC BY but linking CC BY-NC, while the record's metadata says `cc-by-4.0`. The same file cites the earlier record 17593968 (through a Google search address), not 17769325 (question 3). If the authors confirm CC BY, the switch and the lines are a patch, as the draft noted.
2. **Keys of ČHMÚ's dataset.** Decided (Fable, 2026-12-06): by publisher — `camels-cz-chmu`, `cz.camels.chmu` / `hydro/cz_camels_chmu`, provider `CAMELSCHMU` with `cz.camelschmu.*`; `-cuni` kept free. Two datasets share the name; keying by publisher avoids renaming published keys (ECO-101) when Charles University releases its data.
3. **CAMELS-CZ's release name and L's DOI.** Decided (Fable, 2026-12-06): the release is named `17769325` and labelled `2025-11-30`; LC cites the authors, year and title with the DOI 10.5281/zenodo.17769325 and no version string, and names CC BY-NC 4.0 (question 1). ECO-100 keeps `<doi>` the DOI of the record whose bytes the product holds, and 17593968's files differ from the stored ones; a record without a version label can only be named by its id.
4. **ČHMÚ's line C.** Decided (Fable, 2026-12-06): C and CP on the streamflow, the `_CHMI` forcing and the boundaries. The gauges, the measurements and the boundaries (`CHMI_Forecast` per the `.dbf`) are ČHMÚ's; ECO-088's reasoning for IMGW-PIB's RD on CAMELS-PL's boundaries applies the same way, and attribution must travel with exports.
5. **Which ZIPs Obserwator keeps.** Decided (Fable, 2026-12-06): `CAMELS-CZ.zip` only; O1 confirms in Results that `Caravan-Extension-CZ.zip` adds nothing; the hourly ZIP waits for a request. `CAMELS-CZ.zip` holds both forcings and the shapefile at 707 MB; 3.2 GB more for a redundant ZIP and an unrequested hourly set is not justified.
6. **Kartograf's store of a shapefile.** Decided (Fable, 2026-12-06): one unit, the `.shp` main file plus its four companions as published, each member's size, CRC and SHA-256 in the sidecar. DEV-19.5 requires bytes as published; a ZIP Kartograf made would be a new container with no publisher's checksum. Archiwista's Kartograf adapter gains multi-member units in A1 before K1 writes the shared store.
7. **Caravan-DE's Neiße gauges.** Decided (Fable, 2026-12-06): not now; watch list. There is no German provider to join, 6.09 GB for 8 gauges, and IMGW-PIB covers the Polish bank. The boundary-only alternative is cheap but creates a product with no series behind it.
8. **The rest of the NAS folder.** Decided (Fable, 2026-12-06): delete the ZIP and `x/` after P3's two conditions; keep the PDF. The PDF is 352 KB, is the source of L's fields and is in no store of the ecosystem; the ZIP and the incomplete extract are redundant once the raw root and its backup hold the release.

## Results
