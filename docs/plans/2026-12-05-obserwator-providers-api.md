# Plan: Obserwator's API for more providers and countries (report #19)

Status: approved 2026-12-05 by the author's answers: questions 1, 2, 5, 6 and 7 as recommended, 3 against it (all four providers); question 4 replaced by 4a after the facts were corrected (the grammar is already published), and 4a answered as recommended („co do pytania 4 to zostawiamy wg twojej propozycji”).

Requirements: HUB-5.2, DEV-17.4, DEV-17.5 and DEV-3.4 (each project in its own session and branch), DEV-17.2 (decisions as ADRs), AGI-4.1 and ECO-085 (additions within `/1`), REL-1.4 (a new `/N` only with the author's consent), DEV-2.5 (provider acronyms), DEV-8.2 (units in names), HUB-2.9 (routes). Also Obserwator ADR-001 (IMGW-20, the dataset key), ADR-002 (REST from the catalog), ADR-003 D1 and D3 (station identity, WIGOS of ČHMÚ), ADR-028 (national names), ADR-029 (provider adapters), ADR-030 (captures), ADR-033 (`<ID>-<code>`), ADR-034, ADR-035; Nogat plans [`2026-11-24-qgis-plugin.md`](2026-11-24-qgis-plugin.md) (Goniec, its O1 in Obserwator `v3.6.0`) and [`2026-11-24-latarnik.md`](2026-11-24-latarnik.md).

## The report

„Zgłoś uwagę” #19 of 2026-12-05 18:50 UTC, from Obserwator 3.5.1 (short):

1. The group `current` is shaped by IMGW-PIB. ČHMÚ has its `*_now` datasets, but not through this group. The report proposes one neutral command, e.g. `current read --dataset … --variable …`, with the present commands as aliases.
2. The variables exist only in code and their units are ad hoc. The report proposes a versioned file `obserwator-variables/1`: id, unit (UCUM or CF), definition and each provider's codes. A new variable is then an entry, additive in `/1`.
3. The station code pattern in the schemas lists concrete formats, so a code from another system forces a new pattern, which a client validating with the old schema rejects. The report proposes WIGOS as the target, or an opaque pattern with the provider's prefix.
4. The dataset key requires a country (`^[a-z]{2}\.`), and supranational sets (EFAS, GRDC, ERA5) have none. The report proposes settling a convention (`eu.`, `xx.`).

Suggested order: 2 → 1 → 3.

## Facts (checked 2026-12-05)

Obserwator `develop` `a4a02db` (3.5.1), its catalog read with `uv run obserwator commands schema` and `datasets list --json`; the sibling checkouts of Archiwista, Hydrolog, Hydrograf, Retman, Kartograf and Hydraulik.

### 1. `current`

- Five public commands: `current hydro`, `meteo`, `synop`, `warnings` and `hydro-states` (`commands.py:828-920`). Each is a GET route `/api/v1/current/<verb>` (ADR-002) and an MCP tool. Their attribution lines are IMGW-PIB's only (`commands.py:3751-3755`), and so is the option: `current hydro`'s `station` has the pattern `^[0-9]{9}$`.
- `current poll` writes the capture spool (ADR-030) and is no route.
- The results mirror IMGW-PIB's answers: `HydroCurrentData` has `water_level_cm`, `flow_m3s`, `water_temp_c` with their dates, `ice_phenomenon`, `flow_stale`; `MeteoCurrentData` has `air_temp_c`, `wind_speed_ms`, `precipitation_10min_mm` (`models.py:362-540`).
- ČHMÚ's `cz.chmu.hydro_now` and `meteo_now` (`datasets.py:1667`, `1686`), PIG-PIB's automatic points and Gdańskie Wody's measurements are capture datasets (operational tier). No public command returns their current values; only the GUI's private `api/current` and the hourly series read them.
- No other project calls a `current` command, route or function (Archiwista, Hydrolog, Hydrograf, Retman, Kartograf, Hydraulik searched; Hydrograf's only hit is an old `imgwtools` in a virtual environment). Goniec's plan (S1, S2) serves `current *` from a cached snapshot and builds the collections `latest-<provider>-<kind>`; Latarnik passes routes through.

### 2. Variables

- Each `DatasetDescriptor` has `variables`, a map from id to a unit string (`datasets.py:577-645` and every descriptor). `datasets list --json` publishes it, e.g. `pl.imgw.hydro_daily`: `{"H": "cm", "Q": "m3/s", "T": "degC"}`.
- There are about 50 ids and 20 unit strings. Prose notes exist: `variable_notes` of 20 datasets in `datasets list`, e.g. `pl.imgw.hydro_daily`'s `H`: „Water level of the day (COSTAN); no value where IMGW-PIB's database has no data (9999 or NULL in the source file)”. There is no definition per variable shared by the datasets and no machine-readable mapping of a provider's own codes (ČHMÚ `SRA` → `P`, IMGW-PIB's columns) outside the parsers (`_parsing/chmu.py:66`, `ELEMENT_VARIABLES`).
- The unit strings are in files people and programs read:
  - CSV headers `Q [m3/s]`, which Hydrolog reads;
  - the Parquet metadata `variables`;
  - `obserwator-series-export/1`'s `variables`;
  - the sidecar `series.json`.
- Changing a string would therefore change those files. Some of the strings are not UCUM codes: `degC` is `Cel` in UCUM, `l/s` is `L/s`, and `okta` has no UCUM code [INFERENCE from UCUM's tables, not checked for every unit].

### 3. Station codes

- The code's grammar, `STATION_CODE_PATTERN` (`datasets.py:43-53`), is four disjoint forms: nine IMGW-PIB digits, a WIGOS identifier (ČHMÚ, ADR-003 D3), one to six digits of PIG-PIB (ADR-035), and `<ID>-<code>` (ADR-033; `GDANSKIEWODY-<no>`, ADR-034). A code names its provider; identity is the pair (provider, code) (ADR-003 D1).
- The published schemas `schemas/obserwator-series-export-1.schema.json` and `obserwator-stations-export-1.schema.json` carry `^([0-9]{9}|0-[0-9]{1,5}-[0-9]{1,5}-[0-9A-Z]{1,16}|[1-9][0-9]{0,5})$`, without `<ID>-<code>`. An export of a Gdańskie Wody station or of a provider fed by files is a valid code that fails Obserwator's own schema. This is a defect of today, latent because Gdańskie Wody is off by default and has no history.
- No catalog carries a WIGOS identifier besides ČHMÚ's own codes. IMGW-PIB's nine digits are no WIGOS form.
- Retman extracts nine-digit IMGW-PIB codes from Polish text (`retman/extractors/stations.py:38`). No consumer copies the grammar of the schemas.

### 4. Dataset keys

- `DATASET_KEY_PATTERN` is `^[a-z]{2}\.[a-z][a-z0-9]*\.[a-z][a-z0-9_]*$` (`datasets.py:55`, IMGW-20), in both published schemas.
- The first part is the country of the source. `pl.camels.*` (ADR-036) is a Polish set by others than IMGW-PIB.
- The provider is found by the key's prefix (`pl.imgw`, `cz.chmu`), not by the country alone. Old keys stay readable through `DATASET_KEY_ALIASES` (ADR-028).
- `xx.` and `eu.` already match the pattern. A convention for them changes no schema and no code until the first such source.
- ISO 3166-1 never assigns `XA`–`XZ` (user-assigned codes); `EU` is exceptionally reserved for the European Union.

### The rule that applies

ECO-085: „A released document, store layout or identifier grammar stays at its `/N` when a change only adds an optional field (AGI-4.1), a new value of an existing field, or a new form of an identifier …, provided that a reader of `/N` that does not know the addition can leave that entry out without failing, and that every consumer in the registry that distinguishes by the field is changed in the same plan, released in the same round, producers first (HUB-5.2)…”.

So a looser pattern, a new optional field, a new command and a new document are all within `/1`. Changing the result of an existing command or a unit string is not.

## Design

### P2. One registry of variables, published as `obserwator-variables/1`

- In code: one registry `obserwator.variables`. Each entry has:
  - `id` (as today: `H`, `Q`, `snow_cover`, …);
  - `unit`: today's string, unchanged, the one every file already carries;
  - `ucum`: the UCUM code, or null where none exists;
  - optionally a CF `standard_name`;
  - a definition in English and Polish from the message catalog (ADR-006);
  - the kind (hydro, meteo, groundwater).
- Each provider adapter maps its own codes to the ids. The parsers' tables (ČHMÚ's `ELEMENT_VARIABLES`, IMGW-PIB's columns) are read from that map instead of being written twice.
- `DatasetDescriptor.variables` names ids from the registry, and a test checks each one's unit against it.
- Out: the document `obserwator-variables/1` (`{schema, variables: [{id, unit, ucum, standard_name?, kind, definition, providers: {IMGW: [...], CHMU: [...]}}]}`). It comes from a new catalog command `variables list` (CLI, `GET /api/v1/variables/list`, MCP), with its schema published in `schemas/`.
- `datasets list` keeps its map; it may gain the optional `variables_document` naming the schema.
- The datasets' `variable_notes` stay: they say what one dataset's column is in its source (codes, missing-value markers), while the registry says what the variable is.
- A new variable is a new entry: additive within `/1` (ECO-085, a new value).

### P1. A neutral command beside the present ones

- `current read` with options `provider`, `kind` (hydro, meteo, groundwater), optional `station` (any code of the provider's grammar) and `variables` (ids of P2).
- It returns `obserwator-current/1`: one row per station and variable, `{provider, station, variable, value, unit, time, flag, tier}`, with the lines of the providers it read (ADR-012).
- Sources (question 3, the author: all four): IMGW-PIB's hydro and meteo (the answers `current hydro` and `current meteo` read), ČHMÚ's `hydro_now` and `meteo_now` (the files the capture already asks), PIG-PIB's automatic points (`mwp_auto`'s hours, the night's capture's source) and Gdańskie Wody's measurements. A provider the instance does not serve is refused as every command refuses it (ADR-025); Gdańskie Wody stays off by default and needs its key (ADR-034), so its rows come only where an operator turned it on.
- The present five commands stay as they are, with their results and routes: they are IMGW-PIB's views of its own answers (warnings, states, synop have no neutral form). They are not aliases, because an alias would change their results, which ECO-085 does not allow within `/1`.
- Goniec's `latest-<provider>-<kind>` collections then read `current read`, one code path for every provider (an amendment of the Goniec plan's S1, step G0 below).

### P3. The identity is (provider, code); the schemas name no grammar

- The published schemas take an opaque form for `station_code`: `^[0-9A-Za-z][0-9A-Za-z._-]{0,63}$`. Every code of today matches it, so the change only loosens the pattern (ECO-085).
- The provider's own grammar stays where it is checked and is already published: `datasets providers` returns one `obserwator-provider/1` per provider with `station_code_pattern` (2026-12-05: `IMGW` `^[0-9]{9}$`, `CHMU` the WIGOS form, `GDANSKIEWODY` `^GDANSKIEWODY-[1-9][0-9]{0,2}$`, `PIG` `^[1-9][0-9]{0,5}$`, `CAMELS` `^[0-9]{9}$`). The loosened schemas' description names it.
- This also fixes the latent defect of the missing `<ID>-<code>`.
- The rule for a new provider (an erratum of ADR-033): its codes are either `<ID>-<code>` or a WIGOS identifier when the provider publishes them so. A bare national number joins the disjoint grammars only by an ADR.
- WIGOS as the one identifier is not proposed:
  - IMGW-PIB's codes are not WIGOS identifiers, and mapping them needs OSCAR/Surface's data, outside Obserwator.
  - An optional catalog property `wigos_id` is a later, additive step if a source gives it (question 5).

### P4. A convention, no change

- The first part of a key is the country of the source's provider. A source with no single country takes `xx` (ISO 3166-1's user-assigned range, never assigned), e.g. a later `xx.grdc.discharge_daily` or `xx.era5.*`.
- The pattern already admits it, so the convention is only recorded: an erratum of ADR-001 (IMGW-20) and the README's dataset section.
- `eu` is not used: it names the European Union, not a source's scope, and GRDC and ERA5 are global.

## Release

- Obserwator `v3.6.0` already carries Goniec's O1, which makes `/api/v1` public for clients outside the machine, and the reports' items of plan [`2026-12-05-obserwator-feedback.md`](2026-12-05-obserwator-feedback.md). P1 is best released before or with O1, so that the first public clients start on the neutral command (question 1).
- P2 is P1's producer (P1's rows name P2's ids and units), so P2 comes first in the same branch. P3's schema change and P4's convention are small and go with them.
- Consumers:
  - Retman reads Obserwator's command list (`obserwator-command-list/1`), so it gains `variables list` and `current read` without a change of its own [INFERENCE: whether Retman keeps its own allow-list of commands was not checked]; its Polish phrasing of the new commands is optional, R1.
  - Archiwista distinguishes by no field P1 to P4 change. It reads keys and codes as text; its slot keys carry dataset keys, and the convention of P4 adds none now.
  - Goniec's plan is amended (G0) before its O1 is built.
  - Latarnik passes routes through.

## Steps

| Step | Project, release | Content | Check |
|---|---|---|---|
| G0 | Nogat, this plan | the Goniec plan's S1 amended: `latest-<provider>-<kind>` from `current read`; the registry's new contracts `obserwator-variables/1` and `obserwator-current/1`, and a route „Read the current values of any provider's stations” (`obserwator current read`, HUB-2.9) once O1 is released | `ecosystem.py validate`, `agents --check` |
| O1 | Obserwator `v3.6.0`, on `feature/providers-api` from `develop` after the patch 3.5.2 | P2, P1, P3, P4: one ADR (the registry of variables, the neutral command, the opaque code, the key convention) with errata of ADR-001, ADR-033; schemas `obserwator-variables-1` and `obserwator-current-1`; the two export schemas loosened; AGENTS.md and llms.txt regenerated | contract tests Python = CLI = REST = MCP for the two commands; every descriptor's variables in the registry with their units; every code of the fixture root valid against the loosened schemas, a `GDANSKIEWODY-1` export among them; `current read` of IMGW-PIB equal to `current hydro`'s values on a recorded answer |
| R1 | Retman, after O1 (optional) | the Polish phrasing of `current read` and `variables list` | its gate |
| O2 | Goniec's O1, in the same `v3.6.0` | built on `current read` | that plan's checks |

## Open questions

1. **When.** *Recommended:* O1 in `v3.6.0`, before Goniec's O1, so the public `/api/v1` starts with the neutral command. *Alternative:* `v3.7.0` with the Latarnik plan's O1; Goniec's collections then start on `current hydro` and `meteo` and move later.
2. **The present `current` commands.** *Recommended:* they stay as IMGW-PIB's views, neither aliases nor deprecated. *Alternative:* deprecated in favour of `current read`, removed in v4.0.0 (`warnings`, `hydro-states` and `synop` have no neutral form, so they would stay anyway).
3. **The providers of `current read` at first.** *Recommended:* IMGW-PIB and ČHMÚ. PIG-PIB's automatic points and Gdańskie Wody (off by default, its terms unknown, ADR-034) follow in a later minor. *Alternative:* all four now.
4. **Where a provider's code grammar is published.** Asked as „in `datasets list`, or a new `providers list`”. Both would repeat what exists: `datasets providers` (`obserwator-provider/1`) already carries each provider's `station_code_pattern`, name, country, key prefix, licence and lines.
   - In `datasets list` it would be copied into every dataset of a provider. Readers would get two sources of one fact, and nothing more.
   - A `providers list` would be a second command and a second document of the same descriptors: one more route, MCP tool, schema and registry entry to keep equal.
4a. **Instead** *(recommended)*: no new place. The loosened schemas say „the code's grammar is the provider's `station_code_pattern` of `datasets providers`”, `current read`'s `--provider` takes that command's ids, and a client (Goniec, Latarnik) learns the providers and their grammars from it. *Alternative:* keep the question open.
5. **WIGOS.** *Recommended:* no `wigos_id` now; a later optional catalog property if a source gives it. *Alternative:* a step now that maps IMGW-PIB's stations from OSCAR/Surface (outside Obserwator's sources; its terms and coverage of hydrological posts not checked).
6. **Units.** *Recommended:* the files keep today's strings; the registry adds `ucum` beside them. *Alternative:* UCUM codes in the files, a change of every CSV header (`Cel` for `degC`) that Hydrolog and people read, so a `/2` of the exports with the author's consent (REL-1.4).
7. **P4's word.** *Recommended:* `xx` for a source with no single country. *Alternative:* `eu` for European sources and `xx` for global ones.

## Results

On 2026-12-05 the facts were corrected after the answers: the provider's grammar is already published (`datasets providers`), and 20 datasets have `variable_notes`.

- G0, first part (2026-12-06, Nogat `docs/goniec-g0`): the Goniec plan's S1 amended, the `latest-<provider>-<kind>` collections reading `current read`. The registry's contracts `obserwator-variables/1` and `obserwator-current/1` and the route of `current read` follow once O1 is released, as the step says.
