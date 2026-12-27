# Release set v0.14.0

The release set of the round in which every tool writes the present names of the fields
(REL-6.6, HUB-7.2); the former ones are still read. It is the candidate
[candidate-36](../candidate-36/), whose members are at the commits their release tags name, with
each `rev` and override named by its tag. Every tag is annotated and points at the merge of the
member's release into its `main`. Against [v0.13.0](../v0.13.0/README.md) every member moves. It is a
minor (HUB-7.4).

| Member | Tag | Commit | Installed by this set |
|---|---|---|---|
| Kartograf | [`v0.18.0`](https://github.com/Daldek/Kartograf/releases/tag/v0.18.0) | `22178d0a83f2966b72df0cdc1a2baac130e62853` | `kartograf[mcp,server]==0.18.0` |
| Obserwator | [`v3.16.0`](https://github.com/Daldek/Obserwator/releases/tag/v3.16.0) | `1f467c00741959a02a372cbe2223f5324a1a21ad` | `obserwator[full]==3.16.0` |
| Hydrolog | [`v0.20.0`](https://github.com/Daldek/Hydrolog/releases/tag/v0.20.0) | `c2c463d035ff08e09a0d54d0966ac12594ffef2d` | `hydrolog[all]==0.20.0` |
| Hydrograf | [`v0.16.0`](https://github.com/Daldek/Hydrograf/releases/tag/v0.16.0) | `04490f285c1a3f69b80ce3e76c61f65d53756b6c` | no: an app on its own lock (ECO-074, ECO-077) |
| Archiwista | [`v0.15.0`](https://github.com/Daldek/Archiwista/releases/tag/v0.15.0) | `38abb44f3c713a5548e7bc788527d4e2bea8848f` | `archiwista[obserwator]==0.15.0` |
| Statystyk | [`v0.6.0`](https://github.com/Daldek/Statystyk/releases/tag/v0.6.0) | `3b4f5b220fe7feee4fd8da0c44d7e4dcf844051f` | `statystyk[all]==0.6.0` |
| Meteorolog | [`v0.5.0`](https://github.com/Daldek/Meteorolog/releases/tag/v0.5.0) | `b3a0fc18c762f45f6bf42d399fa7ddd77fd54034` | `meteorolog[all]==0.5.0` |
| Szkarpawa | [`v0.9.0`](https://github.com/Daldek/Szkarpawa/releases/tag/v0.9.0) | `4e5a1aefe572145afd8430852faceef558b0201f` | `szkarpawa[all]==0.9.0` |
| Tuga | [`v0.1.1`](https://github.com/Daldek/Tuga/releases/tag/v0.1.1) | `4d2c2495a1162ca9a6f872e3e32ad033b0ac9b35` | `tuga[client,testing]==0.1.1` |

`pyproject.toml` and `uv.lock` give the installable members at their tags
and every third-party package at one version for Linux, macOS and Windows
(151 packages). At these tags every member pins the others at these
tags; Hydraulik and Retman, outside consumers, pin older ones at their own pace (REL-6.4). The
`nogat` package (HUB §7) does not exist yet, so the set is installed as an
environment, not with `uv tool install`:

```bash
git clone --branch v0.14.0 https://github.com/Daldek/Nogat
cd Nogat/release-sets/v0.14.0
uv sync --locked --no-dev --python 3.12
```

The members' commands (`kartograf`, `obserwator`, `hydrolog`, `archiwista`,
`statystyk`, `meteorolog`) are then in `.venv/bin/`.

## Before you upgrade

- **Documents and files have new names of fields**, `discharge_m3_per_s` in place of `discharge_m3s`, with the same
  numbers. A program of your own that reads them needs the tables in the members' CHANGELOGs. Obserwator writes both
  names until 4.0.0; files written before are read by every tool as they are.
- **Statystyk, Meteorolog, Hydrolog and Kartograf refuse the former names of their options;** the
  releases before warned. Calls stored in Archiwista's projects and schedules work on. Hydrolog refuses a network
  file with `hietogram_type`: rename the field to `hyetograph_type`.
- **Replace Obserwator and the programs beside it together**: stop the timer of `analyses build`, replace Obserwator, Hydrolog,
  Statystyk, Meteorolog and Oceanolog, then build. Obserwator 3.14.0 with the new programs loses an analysis without a word.
- **Obserwator computes most of its analyses once more** at that build, which takes many hours.
- **Hydrograf and Archiwista need Kartograf 0.18**, Hydrograf also Hydrolog 0.20. A Hydrograf with `sewer.enabled` prepares
  its data once more; nobody else does.
- **Kartograf computes a stored raster of soil groups once more**, with the same classes, and a new raster of heights names its
  height system beside the horizontal one.
- A few results change, such as the confidence intervals of monthly means in Statystyk; each member's CHANGELOG names them.

## Verification

candidate-36 went through the workflow verify-candidate,
[run 52155561157](https://github.com/Daldek/Nogat/actions/runs/52155561157). On Linux, macOS and Windows, with Python 3.12 and 3.15, every member's suite passed; Hydrograf's and Archiwista's
run on Linux only (DEV-7.7).

Hydraulik 0.4.0, Oceanolog 0.5.0 and Koga 0.3.0, released in the same round, are no members of the set.
Obserwator 3.17.0 came out while the set was being verified; Archiwista 0.15.0 pins 3.16.0, so the set keeps that.
