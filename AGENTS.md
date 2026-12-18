# Nogat - guide for agents

> Generated from `ecosystem.yaml`: `uv run scripts/ecosystem.py agents`. Do not edit it by hand.

## Purpose and scope

Nogat is the hub of an ecosystem of tools for hydrology, meteorology and geodata in Poland and Czechia: Kartograf, Obserwator, Hydrolog, Hydrograf, Hydraulik, Retman, Archiwista, Goniec, Latarnik, Statystyk, Meteorolog, Oceanolog, Szkarpawa and Koga. It holds the shared standard, the project registry and the map of what feeds what. It downloads and computes nothing itself.

Use it to find the tool for a task and the command to start with, then read that tool's guide, linked in the table; and to plan a change that spans projects: a plan comes first (DEV-17.4, HUB-5.2), producers before consumers.

Not for running a task: call the tool. Its guide gives its options, flows and error codes.

## Routing table

One row per task. A tool that is not `active` is marked in its row; an app has no AGENTS.md, so its link is its USAGE.

| Task | Tool | Entry command |
|---|---|---|
| Download elevation models (NMT, NMPT), LAZ point clouds or contours of an area | [Kartograf][kartograf] | `kartograf elevation download` |
| Download orthophotos of an area | [Kartograf][kartograf] | `kartograf imagery download` |
| Download land cover of an area (BDOT10k, CORINE and others) | [Kartograf][kartograf] | `kartograf landcover download` |
| Download a SoilGrids soil layer of an area | [Kartograf][kartograf] | `kartograf soil download` |
| Classify hydrologic soil groups (HSG) of an area from SoilGrids texture it downloads itself | [Kartograf][kartograf] | `kartograf soil hsg` |
| Download boundaries, cadastre, 3D models, names, maps or geodetic data (find the group first) | [Kartograf][kartograf] | `kartograf commands list` |
| Read what a Kartograf store already holds | [Kartograf][kartograf] | `kartograf store overview` |
| Plan a download of an area on a map in the browser, then copy its command or a script | [Kartograf][kartograf] | `kartograf gui serve` |
| Write a bash or PowerShell script that downloads an area's data on another machine | [Kartograf][kartograf] | `kartograf script generate` |
| Find IMGW-PIB or ČHMÚ stations by name, river or code | [Obserwator][obserwator] | `obserwator stations find` |
| Download archive data of stations into a versioned store | [Obserwator][obserwator] | `obserwator store sync` |
| Download archive files as published, as plain files | [Obserwator][obserwator] | `obserwator datasets download` |
| Read the series of a station from the store | [Obserwator][obserwator] | `obserwator series read` |
| Export the series of a station as CSV with the provider's attribution | [Obserwator][obserwator] | `obserwator series export` |
| Fetch current hydrological data of IMGW-PIB stations (live, not stored) | [Obserwator][obserwator] | `obserwator current hydro` |
| Get PMAXTP design precipitation of a point in Poland | [Obserwator][obserwator] | `obserwator pmaxtp fetch` |
| Compute the time of concentration of a watershed | [Hydrolog][hydrolog] | `hydrolog tc watershed` |
| Compute effective precipitation of a rain by SCS-CN | [Hydrolog][hydrolog] | `hydrolog scs effective` |
| Build a design hyetograph (block, triangular, Beta, Euler II) | [Hydrolog][hydrolog] | `hydrolog precip hyetograph` |
| Compute the design direct-runoff hydrograph of a watershed | [Hydrolog][hydrolog] | `hydrolog hydrograph generate` |
| Route a hydrograph through a reach, a reservoir or a river network | [Hydrolog][hydrolog] | `hydrolog route network` |
| Compute morphometry indicators of a watershed | [Hydrolog][hydrolog] | `hydrolog morphometry watershed` |
| Classify hydrologic soil groups (HSG) from clay, sand and silt rasters you already have | [Hydrolog][hydrolog] | `hydrolog soil hsg` |
| Open Hydrolog's GUI in the browser | [Hydrolog][hydrolog] | `hydrolog gui serve` |
| Delineate the watershed of a point in Poland and read its parameters | [Hydrograf][hydrograf] | `GET /api/v1/watershed/delineate` |
| Generate a design hydrograph for a point in Poland from PMAXTP rainfall | [Hydrograf][hydrograf] | `POST /api/v1/jobs {"command": "hydrograph generate", "options": …}` |
| Delineate a network of subcatchments at control points (closing section, tributaries, gauges) | [Hydrograf][hydrograf] | `POST /api/v1/jobs {"command": "network delineate", "options": …}` |
| Preview a network of subcatchments while placing control points (areas, reach lengths, outlines) | [Hydrograf][hydrograf] | `POST /api/v1/network/preview` |
| Cut a terrain profile along a line | [Hydrograf][hydrograf] | `POST /api/v1/terrain/profile` |
| Compute the PMAXTP design depth of a catchment for a duration and a probability | [Hydrograf][hydrograf] | `POST /api/v1/precipitation/depth` |
| Check which engines (SFINCS, SWMM, D-Flow FM) this machine can run | [Hydraulik][hydraulik] (research) | `hydraulik engines check` |
| Fetch terrain, land cover and soil groups of a model area through Kartograf | [Hydraulik][hydraulik] (research) | `hydraulik terrain download` |
| Write a design rain table from a Hydrolog shape and a PMAXTP depth | [Hydraulik][hydraulik] (research) | `hydraulik rainfall build` |
| Write a sea level, tide or river discharge series as a model's boundary file | [Hydraulik][hydraulik] (research) | `hydraulik boundary build` |
| Build a SFINCS flood model directory from terrain and rain | [Hydraulik][hydraulik] (research) | `hydraulik model build` |
| Run a SFINCS flood model and read its maxima and water balance | [Hydraulik][hydraulik] (research) | `hydraulik model run` |
| Couple a SFINCS model with an EPA SWMM sewer network | [Hydraulik][hydraulik] (research) | `hydraulik model couple` |
| Run a SWMM sewer network alone with an inflow hydrograph | [Hydraulik][hydraulik] (research) | `hydraulik swmm run` |
| Plan a download, export or calculation written in Polish, then run it once confirmed | [Retman][retman] | `retman plan run` |
| Browse a Kartograf store on a map in the browser | [Archiwista][archiwista] | `archiwista serve` |
| Search the file catalog of a Kartograf store from a script | [Archiwista][archiwista] | `archiwista search` |
| Export the input data of a project's set (one year, one purpose) as flat category folders or a ZIP | [Archiwista][archiwista] | `archiwista project-export` |
| List the download schedule of Archiwista's host with each entry's next and last run | [Archiwista][archiwista] | `archiwista schedule list` |
| List the services of a deployment with each one's API base, version, GUI and regulamin | [Latarnik][latarnik] (research) | `GET /api/v1/server` |
| Compute flood quantiles from annual maxima, for example of an Obserwator export | [Statystyk][statystyk] (research) | `statystyk series frequency` |
| Find a general statistic of a series: frequency, trend, homogeneity, seasonality, durations | [Statystyk][statystyk] (research) | `statystyk commands list` |
| Find a climate index of a station: precipitation, temperature, SPI, spells, snow | [Meteorolog][meteorolog] (research) | `meteorolog commands list` |
| Find a sea analysis: TEOS-10, stratification, currents, Baltic inflows, sea level, tides | [Oceanolog][oceanolog] (research) | `oceanolog commands list` |

[kartograf]: https://raw.githubusercontent.com/Daldek/Kartograf/main/AGENTS.md
[obserwator]: https://raw.githubusercontent.com/Daldek/Obserwator/main/AGENTS.md
[hydrolog]: https://raw.githubusercontent.com/Daldek/Hydrolog/main/AGENTS.md
[hydrograf]: https://raw.githubusercontent.com/Daldek/Hydrograf/main/docs/USAGE.md
[hydraulik]: https://raw.githubusercontent.com/Daldek/Hydraulik/main/AGENTS.md
[retman]: https://raw.githubusercontent.com/Daldek/Retman/main/AGENTS.md
[archiwista]: https://raw.githubusercontent.com/Daldek/Archiwista/main/docs/USAGE.md
[latarnik]: https://raw.githubusercontent.com/Daldek/Latarnik/main/docs/USAGE.md
[statystyk]: https://raw.githubusercontent.com/Daldek/Statystyk/main/AGENTS.md
[meteorolog]: https://raw.githubusercontent.com/Daldek/Meteorolog/main/AGENTS.md
[oceanolog]: https://raw.githubusercontent.com/Daldek/Oceanolog/main/AGENTS.md

## Tools

| Tool | Status | Interfaces | What it is |
|---|---|---|---|
| Kartograf | active | CLI `kartograf`, MCP `kartograf-mcp`, REST `kartograf server (/api/v1)`, Python `kartograf`, GUI `kartograf gui serve` | Downloads Polish and Czech geodata (DEM, imagery, land cover, soil) as plain files or a store. |
| Obserwator | active | CLI `obserwator`, MCP `obserwator mcp`, REST `obserwator server (/api/v1)`, Python `obserwator`, GUI `obserwator gui serve` | IMGW-PIB and ČHMÚ hydro-meteo data, PMAXTP; plain files or a versioned store with Parquet series. |
| Hydrolog | active | CLI `hydrolog`, MCP `hydrolog mcp`, REST `hydrolog server (/api/v1)`, Python `hydrolog`, GUI `hydrolog gui serve` | Hydrologic calculations (tc, SCS-CN, hydrographs, routing, statistics, HSG); library, CLI, MCP, GUI. |
| Hydrograf | active | REST `/api/v1` | Web app (FastAPI + PostGIS) for watershed delineation and design hydrographs. |
| Hydraulik | research | CLI `hydraulik`, Python `hydraulik` | Hydrodynamic toolkit: finds, feeds, runs and reads SFINCS, SWMM and D-Flow FM. |
| Retman | active | CLI `retman`, Python `retman` | Polish natural-language command layer over Kartograf, Obserwator and Hydrolog. |
| Archiwista | active | CLI `archiwista`, REST `/api/v1` | Web browser and manager of Kartograf and Obserwator stores and their download schedule. |
| Goniec | research | QGIS plugin `goniec` | QGIS plugin over the tools' servers; 0.1 shows Obserwator's stations, current data and series. |
| Latarnik | research | REST `/api/v1` | Optional access point and GUI hub of a deployment; routes, limits and caches the tools' servers. |
| Statystyk | research | CLI `statystyk`, MCP `statystyk mcp`, REST `statystyk server (/api/v1)`, Python `statystyk` | General statistics of a series: frequencies, trends, homogeneity, seasonality; CLI, MCP, REST. |
| Meteorolog | research | CLI `meteorolog`, MCP `meteorolog mcp`, REST `meteorolog server (/api/v1)`, Python `meteorolog` | Climatology of a station: precipitation and temperature indices, SPI, spells, snow; CLI, MCP, REST. |
| Oceanolog | research | CLI `oceanolog`, MCP `oceanolog mcp`, REST `oceanolog server (/api/v1)`, Python `oceanolog` | The sea: TEOS-10, stratification, currents, Baltic inflows, sea level, tides; CLI, MCP, REST. |
| Szkarpawa | research | Python `szkarpawa` | Framework of the computation tools: catalog, envelope, errors, formula specs, CLI, REST and MCP. |
| Koga | research | none | Model of a sea on Hydraulik's engines, the Baltic first; boundaries for coastal models. |

## Calling a tool

Every tool (profile `tool`) is called the same way:

1. **Discover, do not guess:** `<tool> commands list` lists the commands; `<tool> commands schema --command "<group> <verb>"` gives the options of one, with values and examples.
2. **Check, then run:** a command that writes has `--check`, which plans without effects; run the plan first.
3. **Read the result:** `status` of the envelope is `ok`, `partial` or `failed` (exit 0, 10, 11); `partial` and `failed` are results, not errors: read `items` and retry only the failed units.
4. **Decide by code:** an error is a document on the last line of stderr; its `code` and exit code come from the shared error registry (below).
5. **Know where data goes:** `--output-dir` (`-o`) writes plain files and `--output` one file; `--root` writes the versioned store of Kartograf and Obserwator (default `<data_dir>/<tool>`); `--force` replaces existing files and nothing else is overwritten; an `--output-dir` inside a store is refused with `conflict`.

## More

- [Ecosystem map](https://raw.githubusercontent.com/Daldek/Nogat/main/docs/ECOSYSTEM_MAP.md): data flow, what each project provides and who consumes it
- [Registry](https://raw.githubusercontent.com/Daldek/Nogat/main/ecosystem.yaml): the projects, their interfaces, routes and exchanged data
- [Error registry](https://raw.githubusercontent.com/Daldek/Nogat/main/standards/ERROR_REGISTRY.md): the codes and exit codes of every tool
- [Agent interface standard](https://raw.githubusercontent.com/Daldek/Nogat/main/standards/AGENT_INTERFACE.md): the catalog, CLI, result and error documents every tool follows

Developing this repository? Read CLAUDE.md.
