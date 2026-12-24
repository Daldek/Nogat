# Nogat: the hub of tools for hydrology, meteorology and geodata in Poland and Czechia

## What it is

Nogat ties the ecosystem's tools together. Its release set installs the released tools
into one environment at versions verified to work together. It also holds the rules all
projects share, the project registry with the map of their dependencies, the visual
identity and API page, and a doctor that checks a host's data directories. It is for people
installing the tools together and for those working on the ecosystem's projects.

## Installation

Prerequisites: Git and [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
git clone --branch v0.11.0 https://github.com/Daldek/Nogat.git
cd Nogat/release-sets/v0.11.0
uv sync --locked --no-dev --python 3.12
./.venv/bin/kartograf --help
```

## First use

From the repository root (`cd ../..`):

1. Check the host's directories: `uv run --locked --no-dev scripts/doctor.py`
2. Validate the project registry: `uv run --locked --no-dev scripts/ecosystem.py validate`
3. Check that the dependency map is current:
   `uv run --locked --no-dev scripts/ecosystem.py map --check`
4. Run the installed tools from `release-sets/v0.11.0/.venv/bin/`.

## More

- [Usage](https://github.com/Daldek/Nogat/blob/main/docs/USAGE.md)
- [Changelog](https://github.com/Daldek/Nogat/blob/main/CHANGELOG.md)
- [Licence](https://github.com/Daldek/Nogat/blob/main/LICENSE)

MIT licence · Author: [Piotr de Bever](https://debever.pl/)
([LinkedIn](https://www.linkedin.com/in/piotr-de-bever/))
