# Plan: the national services of Sweden, Finland, Estonia, Lithuania, Denmark, Latvia and Slovakia in Obserwator

Approved: 2026-12-08, the author („Ok, dalej kontynuuj prace autonomicznie. Oczekuje, ze wdrozysz w Kartografie nowe zrodla danych (granice panstw, chyba ze bedzie ostry konflikt z licencja), a w Obserwatorze zaczniesz prace nad Szwecja i Finlandia.”): steps N and K, and steps I and O for Sweden and Finland first; the other countries follow in the same minor. Every merge, release and deployment keeps the author's approval; questions go to the author by Telegram.

Requirements: DEV-17.4, HUB-5.2, DEV §20, ECO-085, ECO-096, the provider intake of `2026-11-20-hydromet-providers.md`.

## The author's answers (2026-12-08)

- Aim: „Trzeba zaczac pracowac nad kolejnymi krajowymi zrodlami dla Obserwatora, ktore wyjda jako osobny minor, albo zostanie to podpiete do juz zaplanowanych.” Countries: Slovakia, Lithuania, Latvia, Estonia, Finland, Sweden and Denmark.
- Release: „Ok, bedzie to osobny (duzy) minor.” One Obserwator minor, not part of O1, O-w or O3 of `2026-12-06-computation-tools.md`.
- Licences: „Co do licencji, to wydaje mi sie, ze mozemy przyjac je tak jak sa i pracowac z nimi wg twoich rekomendacji.” Each provider's licence is taken as published: CC0 and CC BY as for ČHMÚ and Copernicus Marine, LHMT's CC BY-SA 4.0 with its share-alike (question 1).

## Facts (desk research of 2026-12-08)

Seven read-only research agents, one per country, read the services' pages, licences and API documents; their reports are kept in `/data/nmt/agent-tmp/sources-2026-12-08/sources-<cc>.md`. The rows marked „checked” were fetched again by the session on 2026-12-08; the rest are the reports' and are checked again by each provider's intake note (step O, below) before code.

| Country | Provider (state service) | Data | Licence | Access | Verdict |
|---|---|---|---|---|---|
| Sweden | SMHI | meteorological observations (`metobs`), hydrological observations (`hydroobs`: discharge, water temperature, ice) | CC BY 4.0 | REST API, no key; checked: 1,008 stations of `metobs` parameter 1, 697 of `hydroobs` parameter 1 (active and closed) | ready |
| Sweden | SGU | groundwater levels | CC0 1.0 | OGC API – Features, no key | ready |
| Finland | SYKE | water level, discharge, water temperature, ice, snow (Hydrologiarajapinta, OData) | CC BY 4.0 | no key; checked: `Paikka` and `Suure` answer (`Accept: application/json`), the level in cm | ready |
| Finland | FMI | meteorological observations (WFS stored queries) | CC BY 4.0 | WFS 2.0, no key; checked: `describeStoredQueries` answers | ready |
| Estonia | Keskkonnaagentuur (Riigi Ilmateenistus) | meteorological observations, river and lake levels, discharge, sea level | CC BY 4.0 | XML of current observations (checked: answers), JSON and CSV of hydrology, no key | ready |
| Lithuania | LHMT | 97 hydrological stations (daily level, discharge, hourly water temperature, from 2000), 18 meteorological (archive from 2013-10-10) | CC BY-SA 4.0 | `api.meteo.lt`, no key, 180 requests a minute and 20,000 a day per address; checked: `hydro-stations` lists 97 | ready, share-alike (question 1) |
| Lithuania | LGT | monthly groundwater levels, 74 boreholes, from 2022-10 | CC BY 4.0 | data.gov.lt | ready |
| Denmark | DMI | meteorological observations (`metObs`, `climateData`), coastal sea level (`oceanObs`) | CC BY 4.0 | REST (OGC API – Features), no key; checked: `metObs` answers without a key | ready |
| Denmark | Miljøstyrelsen and other owners through VanDa (Danmarks Miljøportal's register of surface-water data; its hydrometry API `vandah`) | water level, discharge | CC0 1.0 [report] | checked: `vandah.miljoeportal.dk/api/stations` lists 3,356 stations without a key, 1,912 of Miljøstyrelsen and the rest of municipalities, utilities and Banedanmark; a sampled station's `water-levels` answered empty | to verify (question 3) |
| Latvia | LVĢMC | 34 meteorological and 74 hydrological stations, hourly | CC0 1.0 | data.gov.lv (CKAN), no key; 48 hours of operational data and 365 days of archive only | partial: older data on request (question 2) |
| Slovakia | SHMÚ | meteorological observations | CC BY 4.0 | opendata.shmu.sk, no key | ready |
| Slovakia | SHMÚ | 414 hydrological stations | CC BY-NC-SA 4.0 through DanubeHIS; directly only with SHMÚ's permission | not usable as published (question 2) |

What this changes in Obserwator:

- **More than one service per country.** Sweden, Finland and Denmark split meteorology and hydrology between two institutions; each is a provider of its own (ADR-043's provider interface), with its own lines.
- **Non-state stations in VanDa.** VanDa lists stations of municipalities, utilities and Banedanmark beside Miljøstyrelsen's: they belong to ECO-096's class `other`, Miljøstyrelsen's to `state`.
- **Share-alike.** LHMT's data and every product adapted from them are CC BY-SA 4.0; a product mixing them with CC BY-NC data (CAMELS-CZ) cannot satisfy both.
- **Datums and units.** Levels in cm above a gauge zero (SYKE), in m above a national datum, or sea level on national datums (DMI, Estonia); each intake note records the datum, and no conversion is made between them.
- **Volumes.** No service gives yearly packages as IMGW-PIB and ČHMÚ do: the backfill is paced API requests (LHMT's daily limit bounds it at 20,000 a day), sized in each intake note before the first sync, as CMEMS's was (plan `2026-12-06-computation-tools.md`, question 8).
- **Official borders (step K).** A read-only research agent named on 2026-12-08 the national mapping agencies' datasets that carry each state's territory (its report: `/data/nmt/agent-tmp/sources-2026-12-08/borders.md`; licences and endpoints mostly not fetched, so step K checks each before code): Lantmäteriet's administrative borders (SE, SWEREF 99 TM), Maanmittauslaitos's division into administrative areas or its INSPIRE administrative units (FI, ETRS-TM35FIN), Maa- ja Ruumiamet's current administrative division (EE, L-EST97), the INSPIRE administrative units of Registrų centras (LT) and of Valsts zemes dienests (LV), DAGI of Klimadatastyrelsen through Dataforsyningen (DK) and ZBGIS of ÚGKK SR (SK). Administrative units are a high-value dataset of Implementing Regulation (EU) 2023/138 (geospatial), so each must be open under CC BY 4.0 or more permissive terms; which of them carry the territorial sea, as PRG's `A00_Granice_panstwa` does, or stop at the coastline, as RÚIAN's landlocked `STATY_P` cannot show, decides the coastal margin of the check for sea-level and island stations. EuroGeographics' EuroBoundaryMap (1:100,000) covers all seven but is not a national register; it is not used.

## Options

1. **One provider per minor** (as PIG-PIB, CAMELS-PL and CMEMS came): rejected by the author's answer.
2. **One minor with every ready provider, the rest when their terms clear** (chosen): one Obserwator minor carries SMHI, SGU, SYKE, FMI, Keskkonnaagentuur, LHMT, LGT, DMI, SHMÚ's meteorology, LVĢMC's 365 days and VanDa if question 3 is answered; SHMÚ's hydrology and LVĢMC's older archive follow in a patch or the next minor once their providers answer.
3. **Wait for every provider**: rejected; SHMÚ's and LVĢMC's answers have no date.

## Steps (producers first)

| Step | Project, release | Content | Depends on | Check |
|---|---|---|---|---|
| N | Nogat, standard minor | DEV §20 lines for SMHI, SGU, SYKE, FMI, Keskkonnaagentuur, LHMT (with its share-alike), LGT, DMI, VanDa (Miljøstyrelsen and the other owners), LVĢMC and SHMÚ, each in the provider's own words; the registry's entries; the routing table's rows | approval | Nogat's gate, `validate` |
| K | Kartograf, a minor | the official state borders of Sweden, Finland, Estonia, Lithuania, Latvia, Denmark and Slovakia from their national registers (question 5), downloaded as PRG's and RÚIAN's are, with each register's licence and line | approval | its gate; each border downloads and its sidecar names the register, the licence and the day |
| I | Obserwator `docs/` | one intake note per provider (the rows of `2026-11-20-hydromet-providers.md`), each with its licence's text, its datums, the sizing of its backfill and the overlap with neighbours (cross-border rivers: Tornio/Torne between SE and FI, Narva between EE and RU, the Danube between SK and its neighbours) | approval | every row answered with evidence and a date |
| O | Obserwator, one minor after `3.8.x` | the adapters of step I's providers that are ready, their catalogs, raw stores, hourly and daily series, current data at the rate each source declares (P16), the class of each station, the lines, the GUI's map and exports; the packaged borders of the new countries built by `scripts/build_borders.py` from step K's files (ADR-018), used by the catalogs' check and as the map's background without a base map; an ADR of the minor | N, I, K | its gate; per provider a station's month equals the source's values; every station inside its country's border; the GUI shows each country's stations with their lines |
| A | Archiwista, a minor if needed | the new countries' datasets listed under their countries, not Poland's (`2026-11-20-hydromet-providers.md` step 5's note) | O | its gate; a scan of a store with the new datasets |
| D | the author's instance | the providers enabled in `nogat.toml`, the backfills run at night, paced | O, A | the deployment's checks |

O's order inside the minor follows readiness: SMHI and SYKE/FMI, then Keskkonnaagentuur and LHMT/LGT, then DMI and VanDa, then LVĢMC and SHMÚ's meteorology. O starts after O-w of `2026-12-06-computation-tools.md` (the hourly wind series of IMGW-PIB's synop terms), whose series SMHI's, FMI's and DMI's hourly wind reuse; it depends on none of O1 and O3.

## Open questions

1. **LHMT's share-alike.** Decided by the author on 2026-12-08 (above): Obserwator serves LHMT's data under CC BY-SA 4.0; every product adapted from them is marked so, carries LHMT's line and is never mixed with CC BY-NC data (CAMELS-CZ) in one product; the regulamin adds no restriction to them.
2. **Letters to SHMÚ and LVĢMC.** Decided by the author on 2026-12-08: „Nie przygotwuj pism do SHMU ani LVGMC w tym momencie.” SHMÚ's hydrology and LVĢMC's archive older than 365 days stay out until the author decides otherwise.
3. **VanDa.** Measurements of a station answered empty: the intake note checks the hydrometry API's parameters, the terms of Danmarks Miljøportal (`miljoeportal.dk/dataansvar/vilkaar-for-brug`) and whether Miljødata is the intended extraction path (VanDa's page calls VanDa an entry system); if it needs an account, it waits as Gdańskie Wody's did.
4. **Groundwater.** Decided by the author on 2026-12-08: „Najpierw wchodzi meteo i hydro, a pozniej podziemne, chyba ze bedzie latwo to polaczyc z jednego zrodla.” SGU and LGT, separate institutions, come after this minor; a service already adapted for meteorology or hydrology whose groundwater comes through the same API (as ČHMÚ's did) may carry it in this minor, if its intake note shows no new access or terms.
5. **The map outside Poland and Czechia.** Decided by the author on 2026-12-08: (a) the base maps unchanged („bez zmian”): OpenFreeMap covers every country, GUGiK's two entries stay Poland's; (b) the catalogs' border check (ADR-018) uses the official state borders of the new countries' national registers, downloaded by Kartograf („znajdz oficjalne granice panstw, czyli jest to zadanie dla Kartografa”; step K), simplified and packaged as PRG's and RÚIAN's are, each with its register's line (DEV §20, step N); (c) the background without a base map draws them beside PRG and RÚIAN („to wynika z pkt. 2”); (d) the author's instance starts on Poland, zoomed out further than the GUI's first view of Poland and Czechia today („ustaw na Polske, ale z wiekszym oddalniem niz teraz”): the instance's settings name no box today (ADR-025 D6: `all`, `featured`, `area`; an `area` in `focus` draws its outline), so Obserwator's next minor adds a start box to `[obserwator.instance]`, and step D sets it.
6. **Accounts for Sweden's and Denmark's borders.** Step K found on 2026-12-08 that Finland's, Estonia's, Lithuania's, Latvia's and Slovakia's registers download without an account, while Lantmäteriet's „Kommun, Län och Rike” (a Geotorget account with the product's permission) and DAGI through Datafordeler (a user and an API key) do not, both under CC BY 4.0. Decided by the author on 2026-12-08: no accounts for now („Na razie bez kont”); step K ships the five open registers, and Sweden's and Denmark's stations are checked against no official border until the accounts exist (the catalog records them unchecked, the map draws no background border for them).

## Results

None yet.
