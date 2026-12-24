# Release set v0.11.0

The release set of the round of standard 1.11 (REL-6.6, HUB-7.2): the candidate
[candidate-28](../candidate-28/), whose members are at the commits their release tags name, with
each `rev` and override named by its tag. Every tag is annotated and points at the merge of the
member's release into its `main`. Against [v0.10.0](../v0.10.0/README.md) every member moves. The
set also publishes the round of candidate-26 of 2026-12-18 and 2026-12-19, which released its
members without `nogat` (REL-6.6). It is a minor (HUB-7.4); the kit is 1.6.0.

| Member | Tag | Commit | Installed by this set |
|---|---|---|---|
| Kartograf | [`v0.14.0`](https://github.com/Daldek/Kartograf/releases/tag/v0.14.0) | `cc957650fc8b332aa896b2ad0f19ca70e32d5399` | `kartograf[gui,mcp,server]==0.14.0` |
| Obserwator | [`v3.12.0`](https://github.com/Daldek/Obserwator/releases/tag/v3.12.0) | `7fc6c89085236b4ccd6ac4d3716e2f9c1726280f` | `obserwator[full]==3.12.0` |
| Hydrolog | [`v0.16.0`](https://github.com/Daldek/Hydrolog/releases/tag/v0.16.0) | `df37f7f8d7a1198c717df0d684c4519aac2fc756` | `hydrolog[all]==0.16.0` |
| Hydrograf | [`v0.10.0`](https://github.com/Daldek/Hydrograf/releases/tag/v0.10.0) | `493f3b6c953f377d159aed0b9913e13ac2a2ce9d` | no: an app on its own lock (ECO-074, ECO-077) |
| Archiwista | [`v0.10.0`](https://github.com/Daldek/Archiwista/releases/tag/v0.10.0) | `e6e42698b9fafedb6697d197d76c432220cb1e46` | `archiwista[obserwator]==0.10.0` |
| Statystyk | [`v0.3.0`](https://github.com/Daldek/Statystyk/releases/tag/v0.3.0) | `bb1d869f8fc37d7f4182baff52afdedc79eb40d3` | `statystyk[all]==0.3.0` |
| Meteorolog | [`v0.2.0`](https://github.com/Daldek/Meteorolog/releases/tag/v0.2.0) | `2d48e095752a8bcb8a5dbf35e18c4c36f87787e5` | `meteorolog[all]==0.2.0` |
| Szkarpawa | [`v0.6.0`](https://github.com/Daldek/Szkarpawa/releases/tag/v0.6.0) | `15139cbcf1652df40d0bd10ae85031b0d9d0c571` | `szkarpawa[all]==0.6.0` |

`pyproject.toml` and `uv.lock` give the installable members at their tags
and every third-party package at one version for Linux, macOS and Windows,
the versions of v0.10.0 (143 packages). Every member pins the others at these
tags (`set check`); Hydraulik and Retman, outside consumers, pin older ones at
their own pace (REL-6.4). The `nogat` package (HUB §7) does not exist yet, so
the set is installed as an environment, not with `uv tool install`:

```bash
git clone --branch v0.11.0 https://github.com/Daldek/Nogat
cd Nogat/release-sets/v0.11.0
uv sync --locked --no-dev --python 3.12
```

The members' commands (`kartograf`, `obserwator`, `hydrolog`, `archiwista`,
`statystyk`, `meteorolog`) are then in `.venv/bin/`.

## A pair that does not work together

Obserwator 3.12.0's analyses do not run on the set's Hydrolog 0.16.0:
`obserwator analyses build` and the analyses its GUI computes on request call
`stats` and `meteo` commands that Hydrolog 0.15.0 removed, and Hydrolog
answers `not_found`. They need Hydrolog 0.12.0 in an environment of its own,
named by `OBSERWATOR_HYDROLOG_COMMAND`:

```bash
uv venv --python 3.12 hydrolog-0.12.0
uv pip install --python hydrolog-0.12.0/bin/python \
  "hydrolog @ git+https://github.com/Daldek/Hydrolog@v0.12.0"
export OBSERWATOR_HYDROLOG_COMMAND="$PWD/hydrolog-0.12.0/bin/hydrolog"
```

Reading stored analyses and the rest of Obserwator need no Hydrolog.

## Kartograf's page on Windows

The page of Kartograf 0.14.0 (`kartograf gui serve`) stays empty on a Windows
system whose registry gives `.mjs` files no script type, as on GitHub's Windows
runners. The command line, the server, the library, Linux and macOS are not
affected.

## Verification

candidate-28 passed the workflow verify-candidate,
[run 51474385040](https://github.com/Daldek/Nogat/actions/runs/51474385040): on Linux
with Python 3.12 and 3.15 every member's suite, on macOS with 3.12 every
member's but those of the apps Hydrograf and Archiwista, which run on Linux only
(DEV-7.7); the macOS 3.15 job got no runner. The Windows jobs are reported, not
blocking (ECO-097): on 3.12 and 3.15 alike the suites of Kartograf, Statystyk and
Szkarpawa failed, and those of Obserwator, Hydrolog and Meteorolog passed.
Statystyk's and Szkarpawa's failures are of their tests: path separators and line
ends. Kartograf's show a fault of the program, described above.

Its members differ from those of [candidate-27](../candidate-27/) only by their
release commits: the version, the CHANGELOG, the producers' tags and ranges with
what names them, the lock and the interface snapshot. candidate-27 passed in
[run 51336617418](https://github.com/Daldek/Nogat/actions/runs/51336617418): on
Linux with Python 3.12 and 3.15 every member's suite, on macOS with 3.12 every
member's but those of the apps Hydrograf and Archiwista, which run on Linux only
(DEV-7.7); the macOS 3.15 job was cancelled before it got a runner. The Windows
jobs are reported, not blocking (ECO-097): on 3.12 and 3.15 alike the suites of
Kartograf, Statystyk and Szkarpawa failed, as in v0.10.0's run, and those of
Obserwator, Hydrolog and Meteorolog passed.

Not in the set: Retman, Hydraulik, Koga and Oceanolog. No member pins them
(REL-6.4); they keep their own branches and tags.
