# Nogat

Nogat is the hub of tools for hydrology, meteorology and geodata in Poland
and Czechia. It is for people installing the released tools together or
checking their shared standard, project registry and host directories.

## Installation

1. Install Git, Python 3.12 or newer, and [uv](https://docs.astral.sh/uv/getting-started/installation/).
2. Install release set `v0.9.0` as an environment (not as a `nogat` command):

   ```bash
   git clone --branch v0.9.0 https://github.com/Daldek/Nogat.git
   cd Nogat/release-sets/v0.9.0
   uv sync --locked --no-dev --python 3.12
   ```

3. Check that a member's command is available:

   ```bash
   ./.venv/bin/kartograf --help
   ```

The set installs Kartograf 0.12.0, Obserwator 3.10.0, Hydrolog 0.14.2,
Archiwista 0.8.0, Statystyk 0.2.1, Meteorolog 0.1.1 and Szkarpawa 0.4.0
at their release tags. Hydrograf 0.8.4 is released separately, on its own
lock. Nogat publishes standard 1.9 (`std-1.9`).

## First use

From `Nogat/release-sets/v0.9.0`, return to the repository root and check
the host's directories, registry and generated map:

```bash
cd ../..
uv run --locked --no-dev scripts/doctor.py
uv run --locked --no-dev scripts/ecosystem.py validate
uv run --locked --no-dev scripts/ecosystem.py map --check
```

The doctor reports directory paths and their sources, paths set in systemd
units, stores outside `data_dir` and SMB shares without POSIX support. It
lists credential environment files by path without opening them; it writes
nothing. Use `uv run --locked --no-dev scripts/doctor.py --json` for a
`nogat-result/1` document.

## More

- [Usage and registry tooling](docs/USAGE.md)
- [Release set and member tags](release-sets/v0.9.0/README.md)
- [Shared standard](standards/README.md) · [Changelog](CHANGELOG.md)
- [Issues](https://github.com/Daldek/Nogat/issues) · [MIT licence](LICENSE)
- Author: [Piotr de Bever](https://debever.pl/) ·
  [LinkedIn](https://www.linkedin.com/in/piotr-de-bever/)
