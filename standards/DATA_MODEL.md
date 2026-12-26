# Data model: names, time, places and files of the data

Part of standard 1.14 · IDs `DAT-…`

What a station, a day, a height or a version is called must not depend on the
tool that wrote it. These rules bind every project that writes, stores or
exchanges data. Requirements follow the reading rules of
[README.md](README.md); the reasons stand together in ECO-135.

---

## 1. The rules in short

| Rule | In short | Example |
|---|---|---|
| DAT-1.1 | Readers learn a new name first, writers use it last | a reader takes `station_code` and `station` before any tool stops writing `station` |
| DAT-1.2 | A stored file is never rewritten for a name | a file with `discharge_m3s` is read for good |
| DAT-1.3 | What a schema cannot show has a test | `test_a_daily_value_stands_in_the_middle_of_its_day` (DAT-3.3) |
| DAT-2.1 | A station is its provider and its code | `"provider": "IMGW", "station_code": "149180010"`; in one text `IMGW:149180010` |
| DAT-2.2 | A dataset key begins with the area of the data | `pl.imgw.hydro_daily`, `eu.cmems.tide_gauge_hourly`, `global.isric.soilgrids` |
| DAT-2.3 | One short id per provider | `"provider": "GUGIK"`, and `gugik` in a key; „GUGiK” for people |
| DAT-2.4 | Codes are text, as published | `"station_code": "0-203-1-001000"`; `"teryt": "0201"`, never `201` |
| DAT-3.1 | A moment is UTC with `Z` | `"downloaded_at": "2026-12-24T10:15:00Z"` |
| DAT-3.2 | A time without a zone is refused between tools | `2024-05-01T06:00` in a person's CSV is read as UTC, with a notice |
| DAT-3.3 | A daily value says when its day begins | `"interval": {"zone": "UTC", "start": "06:00", "length": "P1D", "label": "start"}` |
| DAT-3.4 | The hydrological year has the number of the year it ends in | 2024 is 1 November 2023 to 31 October 2024 |
| DAT-4.1 | A field ends in its unit | `discharge_m3_per_s`, `temperature_degc` |
| DAT-4.2 | A series states its unit, and a result repeats it | `"variable": "Q", "unit": "m3/s"`; in a CSV the column `Q [m3/s]` |
| DAT-5.1 | x is east, y is north | `"bbox": [16.0, 50.5, 16.5, 51.0], "crs": "EPSG:4326"` |
| DAT-5.2 | A height names what it is above | `"elevation_m": 257.3, "vertical_crs": "EPSG:9651"` |
| DAT-5.3 | An area is measured on the national map plane | `area_km2` of a Polish catchment in EPSG:2180 |
| DAT-6.1 | A reader passes over a field it does not know | a file of the next version still opens |
| DAT-6.2 | One form of CSV | `date,H [cm],Q [m3/s]` |
| DAT-6.3 | A missing value is empty, never a number | `null` in JSON, an empty cell in CSV; never `-999` or `NaN` |
| DAT-6.4 | A file that is not JSON also names its schema | the Parquet key `obserwator_schema` |
| DAT-7.1 | A result says who made it and from what | `"provenance": {"producer": …, "computation": …, "inputs": […]}` |
| DAT-7.2 | The provider's lines are an array | `"attribution": ["Źródło: …", "…"]` |
| DAT-7.3 | A stored result stays valid while its command's version does | `"computed_with": {"tool": "statystyk", "command": "series trend", "computation_version": 3}` |
| DAT-8.1 | A copy of a store is marked and is never written | `obserwator-replica.json` in its root |
| DAT-8.2 | The tool says which version is current | `obserwator store versions --json` |
| DAT-8.3 | Only the operator deletes a stored version | `obserwator store prune … --check` |
| DAT-9.1 | One tool fetches each dataset | PMAXTP: Obserwator alone |
| DAT-9.2 | First the store, then the provider | a sheet the store holds is not downloaded again |
| DAT-9.3 | A program introduces itself and does not insist | `kartograf/0.15.0 (+https://github.com/Daldek/Kartograf)` |
| DAT-10.1 | One name for one thing | `latitude`, never `lat` or `latitude_deg` |

**DAT-1.1** A renamed field reaches its users in this order: first every reader
takes both names, then every consumer of the readers, then the writers write the
new one. The new name counts where both stand; one that holds `null` counts as absent,
and a reader may refuse two that say different things. AGI-4.1 says when the number of a
document changes, and DAT §10 lists the names.

**DAT-1.2** A stored version is never rewritten for a new name, key or form: a
reader takes the old one for good. A rule that changes a *value* binds data
built from then on, and no rule of this document asks for a recomputation.
*Why:* a stored version is known by the SHA-256 of its bytes.

**DAT-1.3** `NC-DATA` (AGI-4.7) holds a project's published schemas, its REST
documents and its dataset keys to these names. What a schema cannot show, such as
the hour a day begins, the system of a stored height, a refused time or the bytes
of a CSV, each project holds by a test of its own that names the rule.

---

## 2. Identifiers

**DAT-2.1** A station is the pair `provider` and `station_code`; every document,
table and address that names a station has both. Where one text is needed it is
`<provider>:<code>`. That text is never the name of a file or a directory, and in
a relative link it stands after a `/`. The option stays `--station` and takes
either form; a bare code that two providers share is `validation_error`. An
address already published with a bare code stays (DEV-2.6).
*Why:* the codes of two providers may be equal, a colon is no part of a file
name on Windows, and a link that begins `IMGW:` reads as an address of another
kind.

**DAT-2.2** A dataset key is `<scope>.<provider>.<name>`, in lower case:
`^([a-z]{2}|eu|global)\.[a-z][a-z0-9]*\.[a-z][a-z0-9_]*$`. The scope is the area
the data cover, not the seat of the provider: the code of one country, `eu` for
several countries of Europe and its seas, `global` for more. A renamed key keeps
its old form as an alias (DEV-19.16, `dataset_key`).

**DAT-2.3** A provider has one id, its acronym of DEV-2.5: in upper case in a field
`provider`, in lower case in a key, a slug and the registry. A product is not a
provider. The name for people comes from the registry.

**DAT-2.4** A code that someone else gives is text, exactly as published, with its
leading zeros: a station, a map sheet, a unit of TERYT (2, 4 or 7 digits), a
catchment. `release` is the provider's edition of the data, `version` the version
in a store. An id that names a file has only ASCII letters, digits, `.`, `-` and
`_`, 64 at most.

---

## 3. Time

**DAT-3.1** A moment in a document, a table or a store is RFC 3339 in UTC with
`Z`. A reader takes any offset and compares moments, not texts. The time a person
reads is local and names its zone.

**DAT-3.2** A document between tools with a time that has no zone is malformed:
`data_error`, reason `time_without_zone`; given as an option or in a request it is
`validation_error` with the same reason. In a person's own file such a time is read
as UTC, with the notice `assumed_utc`. A provider's time of an unknown zone is stored as a date, or
as the provider's text.

**DAT-3.3** A daily value keeps the date the provider gave it. Its variable
declares `interval`: the hour the day begins (`start`, in `zone`), how long it is
(`length`), and whether the date is the one it begins or ends on (`label`: `start`
or `end`); `{"known": false}` where the provider does not say. A reading of one
moment has the length `PT0H`. Where the meaning of a variable changed, `interval` is
`{"known": false, "periods": […]}`: each period is an interval of its own with `from`
and `to`, its first and last date, absent at an open end. A program that needs one
moment takes the middle of the interval, that of the date's period where it reads
periods, and noon UTC when it is not known.
*Why:* one provider's day begins at 06 UTC, the next one's at 18 the day before;
taken for the same, two series stand half a day apart. A program that does not know
`periods` reads `known` `false` and errs by half a day at most, never by a wrong rule.

**DAT-3.4** Hydrological year N runs from 1 November N−1 to 31 October N. Its
winter half is November to April, its summer half May to October. The same year
serves the data of every provider; where a provider counts otherwise, its own year
stands beside in `provider_year`. A document with years has `year_type`,
`hydrological` or `calendar`; a table that holds both names them `hydro_year` and
`calendar_year`. Statystyk computes the hydrological year; a project that cannot
import it copies `hydrological_year.json` (DEV-15.6) and tests its own function
with those cases.

---

## 4. Units

**DAT-4.1** DEV-8.2 binds every field and column a program stores, returns or
hands on, not only its code and options.

**DAT-4.2** A series of a provider keeps the provider's name of the variable (`Q`,
`H`) and declares `unit`, a text of the units table (CMP-4.3); its values are
stored in the provider's unit. A program that reads a series compares the unit
with the one it needs, and converts it or refuses. A result computed from a series
has `variable` and `unit`.
*Why:* a flow in litres per second read as cubic metres is a thousand times too
large and looks right.

---

## 5. Places

**DAT-5.1** In every document, file and API x is east and y is north, whatever
order the CRS itself has. `EPSG:4326` means longitude, then latitude; `OGC:CRS84`
is accepted for it. Documents between tools give a place as `longitude` and
`latitude`, or as coordinates with their `crs`; a store keeps the provider's CRS
and declares it in `horizontal_crs`. A box is `bbox`, four numbers in the order of
AGI-3.14, with `crs`.

**DAT-5.2** A height, or a water level that is a height, has `vertical_crs` beside
it, a key of the table below: an EPSG code, or a name where EPSG has no height. A
system defined by years or by an epoch has `vertical_epoch` too: a decimal year is a
number (`2000.0`, `2023`), and only a span of years is a text (`"1986-2005"`), since no
one year stands for it. A raster of heights
has both systems in the file, as one compound CRS (`EPSG:2180+9651`). Heights are compared or joined
only when their keys, and their epochs, are equal; others are converted first or
refused. Another EPSG code of a height is as good; a new name is added here first.

<!-- generated: height-systems from standards/vocabulary.json by `uv run scripts/ecosystem.py standard --write`; do not edit -->
| Key | System of heights | Replaces |
|---|---|---|
| `EPSG:9651` | PL-EVRF2007-NH, Poland's system in force | `PL-EVRF2007-NH`, `EVRF2007` |
| `EPSG:9650` | PL-KRON86-NH, Poland's former system | `PL-KRON86-NH`, `KRON86`, `Kronsztad86` |
| `EPSG:8357` | Baltic 1957 (Bpv), Czechia and Slovakia | `Bpv` |
| `EPSG:5621` | EVRF2007, the European frame | – |
| `EPSG:7837` | DHHN2016, Germany | `DHHN2016` |
| `EPSG:5613` | RH 2000, Sweden | `RH2000` |
| `EPSG:3900` | N2000, Finland | `N2000` |
| `EPSG:5717` | N60, Finland's former system | `N60` |
| `EPSG:9663` | EH2000, Estonia | `EH2000` |
| `EPSG:7700` | LV 2000, Latvia | – |
| `EPSG:9666` | LAS07, Lithuania | `LAS07` |
| `EPSG:5799` | DVR90, Denmark | `DVR90` |
| `BSCD2000` | height above the chart datum of the Baltic Sea; EPSG has it only as a depth | `BSCD2000(DHHN2016)`, `BSCD2000(DVR90)`, `BSCD2000(EH2000)`, `BSCD2000(N2000)`, `BSCD2000(PL-EVRF2007-NH)`, `BSCD2000(RH2000)` |
| `LAT` | height above the lowest astronomical tide; EPSG has it only as a depth | – |
| `MSL` | height above the mean sea level of the years in `vertical_epoch` | – |
<!-- end generated -->

*Why:* two Polish systems differ by about 0.16 m, and nothing in the numbers shows it.

**DAT-5.3** An area is planar, in the national CRS: EPSG:2180 in Poland, EPSG:5514
in Czechia, the UTM zone elsewhere. A document whose areas are measured on the
ellipsoid says `"area_method": "ellipsoidal"`.

---

## 6. Files

**DAT-6.1** No schema of a document between tools closes its objects. A reader
passes over a field it does not know; in a file a person wrote it adds the notice
`unknown_field`, which names it. This rule is about data that programs exchange: a
file of a program's settings refuses an unknown key, since a misspelt one would
give a wrong result.
*Why:* a closed schema makes every added field a break (AGI-4.1), and a misspelt
name must still be seen.

**DAT-6.2** A CSV that a program writes is UTF-8 without a byte-order mark, with a
comma, a decimal point, CRLF line ends and quotes only where needed (RFC 4180). Its
header is English; a quantity is `<name>_<suffix>`, or `<variable> [<unit>]` in a
series. Its dates and moments are those of DAT §3. A reader takes a byte-order mark
and LF too.

**DAT-6.3** A missing value is `null` in JSON and in a table of a store, and an
empty cell in CSV. JSON never has `NaN` or an infinity. A provider's own code for a
gap becomes a missing value with a flag that says why.

**DAT-6.4** A file that is not JSON holds the id of its schema under
`<tool>_schema`, `<tool>-<kind>/<n>`: in the metadata of a Parquet file, a GeoTIFF,
a NetCDF file and a GeoPackage. A CSV has no place for it: its form is a schema of
the package, named in the catalog.

---

## 7. Provenance

**DAT-7.1** A result a program stores or exports has one block `provenance`:

| Member | Holds |
|---|---|
| `producer` | `tool` and `version` of the program that wrote it |
| `computation` | `command`, `computation_version` and `formula_versions` (CMP-2.8, CMP-2.9), where it was computed |
| `inputs` | for each input `provider`, `dataset`, `version` and `sha256`, as far as known; never only a path |

The result envelope already says the first two (AGI-4.2) and adds `inputs` alone.
The sidecar of a store has the same facts in its own fields (DEV-19.16), and a
hand-off names the origin of each input (`nogat-handoff/1`). A CSV or a plain
directory has the block beside it in `PROVENANCE.json`: one per file, by its name
(`nogat-provenance/1`, `schemas/exchange/provenance-1.schema.json`). A document
without the block is one of unknown provenance, not an error. A project with a
database keeps the block in a table of it.

**DAT-7.2** The lines of DEV §20 are an array of texts, `attribution` and
`terms_notice`, in every document and every file's metadata. A program finds the
lines from the provider and the dataset; the stored array serves a reader that does
not know them. No program splits a joined text (`license.attribution` of an older
sidecar) for a dataset it knows.

**DAT-7.3** A stored result says in `computed_with` its `tool`, `version`,
`command`, `computation_version` and `formula_versions`. It is taken over, not
computed again, while the command and its `computation_version` are the same,
also after the command moved to another tool.

---

## 8. Stores

**DAT-8.1** A store has one place where it is written: the raw data on the host with
the storage, computed data on the host that computes them. A copy on another host
is a replica, marked by `<tool>-replica.json` in its root. A command that writes
refuses it, `conflict` with the reason `replica`; a command that reads does not
mind. A computation away from the storage reads replicas pushed to it, never the
storage itself.
*Why:* two copies of one store that are both written cannot be joined again.

**DAT-8.2** Each slot of a store has one current version, and the tool says which:
`<tool> store versions` lists it, and the read API returns it. A link at a fixed
path is a cache, checked against that answer before use. A current version that is
broken is `data_error`; an older one is never given in its place without a word.

**DAT-8.3** A source store loses a version only by the command `store prune`, run by
the operator, with `--check` before it. It never takes a current version or one a
project pins, and no age, size or timer runs it. A replica may hold the current and
the pinned versions alone, and its push may delete the rest.
*Why:* everything can be built again from the source store, and nothing can replace
it.

---

## 9. Downloads

**DAT-9.1** Each dataset has one tool that asks its provider: Kartograf for maps
and boundaries, Obserwator for stations and PMAXTP, Koga for models of the sea and
the climate. Another project takes the data from that tool or its store.

**DAT-9.2** In a deployment a program looks in the deployment's store first and asks
the provider only for what is missing there.

**DAT-9.3** Every request introduces the program: `<tool>/<version> (+<address of
the project>)`, without a person's name or address. It has a timeout, and retries
as DEV-13.2 says; a provider that asks in `Retry-After` for more than a minute is not
asked again. A scheduled download that failed is tried once more, an hour later;
after that it waits for its next time and is reported. A project that downloads
copies `nogat_http.py` (DEV-15.6), which holds these numbers.
*Why:* a provider that knows who asks can write to us instead of closing the door.

---

## 10. The names

**DAT-10.1** The fields of this model have these names in every document, table and
file. A name in the third column is read where the present one is absent (DAT-1.1).
An option of a command keeps the name AGI-3.4 gives it.

<!-- generated: data-fields from standards/vocabulary.json by `uv run scripts/ecosystem.py standard --write`; do not edit -->
| Name | What it holds | Replaces | Rule |
|---|---|---|---|
| `provider` | the id of who publishes the data, upper case: `IMGW` | – | DAT-2.3 |
| `station_code` | the station's code as its provider writes it, text | `station` | DAT-2.1 |
| `dataset` | the key of the dataset, as written: `pl.imgw.hydro_daily` | – | DAT-2.2 |
| `dataset_key` | the present key of `dataset`, where that one was renamed | – | DAT-2.2 |
| `release` | the provider's edition of the data | – | DAT-2.4 |
| `version` | the version in a store, a directory below its root | – | DAT-2.4 |
| `interval` | the day of a daily value: `zone`, `start`, `length`, `label`, or `known: false`, with `periods` where it changed | – | DAT-3.3 |
| `year_type` | `hydrological` or `calendar` | – | DAT-3.4 |
| `hydro_year` | the hydrological year | – | DAT-3.4 |
| `calendar_year` | the calendar year | – | DAT-3.4 |
| `provider_year` | the provider's own year, where it counts otherwise | – | DAT-3.4 |
| `variable` | the name of a series' variable, the provider's: `Q` | – | DAT-4.2 |
| `unit` | the unit of the values, a text of the units table | – | DAT-4.2 |
| `longitude` | degrees east | `longitude_deg`, `lon` | DAT-5.1 |
| `latitude` | degrees north | `latitude_deg`, `lat` | DAT-5.1 |
| `crs` | the system of the coordinates beside it: `EPSG:2180` | – | DAT-5.1 |
| `bbox` | `[min_x, min_y, max_x, max_y]`, with `crs` | – | DAT-5.1 |
| `horizontal_crs` | the system of the coordinates in a stored file | – | DAT-5.1 |
| `vertical_crs` | the system of the heights: a key of the table of DAT-5.2 | `datum`, `datum_name` | DAT-5.2 |
| `vertical_epoch` | the epoch or the years that define the system of the heights | `datum_epoch` | DAT-5.2 |
| `gauge_zero_vertical_crs` | the system of a gauge's zero, beside `gauge_zero_m` | `gauge_zero_datum` | DAT-5.2 |
| `series_vertical_crs` | the system of the levels a program was given, where its result has another | `series_datum` | DAT-5.2 |
| `area_method` | `ellipsoidal`, where an area is not planar | – | DAT-5.3 |
| `provenance` | where a result comes from: `producer`, `computation`, `inputs` | – | DAT-7.1 |
| `computed_with` | the tool, its version and the command's version of a stored result | `hydrolog_version` | DAT-7.3 |
| `attribution` | the provider's lines, an array | – | DAT-7.2 |
| `terms_notice` | the lines with the provider's terms, an array | – | DAT-7.2 |
| `tier` | how far the provider has verified the data; `verified` when absent | – | DEV-19.16 |
<!-- end generated -->

**DAT-10.2** A field that only takes the suffix of the units table (DAT-4.1) stands,
old name beside new and project by project, in `renamed_fields` of
`standards/vocabulary.json`.
