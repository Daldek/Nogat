# Release set v0.13.0

The release set of standard 1.14's first round (REL-6.6, HUB-7.2), in which every tool learns to read the
present names of the fields and still writes the former ones: the candidate
[candidate-35](../candidate-35/), whose members are at the commits their release tags name, with
each `rev` and override named by its tag. Every tag is annotated and points at the merge of the
member's release into its `main`. Against [v0.12.0](../v0.12.0/README.md) every member but Tuga moves, and the
patch releases of 2026-12-26, which that set did not hold, are in. It is a minor (HUB-7.4).

| Member | Tag | Commit | Installed by this set |
|---|---|---|---|
| Kartograf | [`v0.17.0`](https://github.com/Daldek/Kartograf/releases/tag/v0.17.0) | `f1a68015fd582610afbef44f53658d4e94ff139d` | `kartograf[mcp,server]==0.17.0` |
| Obserwator | [`v3.15.0`](https://github.com/Daldek/Obserwator/releases/tag/v3.15.0) | `7c076c21ba93a1c6feab248d36c2ad5ec880dc3d` | `obserwator[full]==3.15.0` |
| Hydrolog | [`v0.19.0`](https://github.com/Daldek/Hydrolog/releases/tag/v0.19.0) | `96b25514af6559fc1d086ac9389399d2bfe56813` | `hydrolog[all]==0.19.0` |
| Hydrograf | [`v0.15.0`](https://github.com/Daldek/Hydrograf/releases/tag/v0.15.0) | `d655911d53b51a440a114ee29eca1f81c62c5b83` | no: an app on its own lock (ECO-074, ECO-077) |
| Archiwista | [`v0.14.0`](https://github.com/Daldek/Archiwista/releases/tag/v0.14.0) | `9a2e5053cdb8032d7943d7b6e33f01b1ca53b56f` | `archiwista[obserwator]==0.14.0` |
| Statystyk | [`v0.5.2`](https://github.com/Daldek/Statystyk/releases/tag/v0.5.2) | `b905afbc3c5d644a251f701db0234d5cdb6013f6` | `statystyk[all]==0.5.2` |
| Meteorolog | [`v0.4.2`](https://github.com/Daldek/Meteorolog/releases/tag/v0.4.2) | `9cd9b076526b6a20b8d1ea1394164898ece58bf6` | `meteorolog[all]==0.4.2` |
| Szkarpawa | [`v0.8.1`](https://github.com/Daldek/Szkarpawa/releases/tag/v0.8.1) | `911a7395823f795e139da57fa258163a314b3cf6` | `szkarpawa[all]==0.8.1` |
| Tuga | [`v0.1.0`](https://github.com/Daldek/Tuga/releases/tag/v0.1.0) | `4700b11f5179b33f2e338448f2077a20f72fc1aa` | `tuga[client,testing]==0.1.0` |

`pyproject.toml` and `uv.lock` give the installable members at their tags
and every third-party package at one version for Linux, macOS and Windows
(151 packages). At these tags every member pins the others at these
tags; Hydraulik and Retman, outside consumers, pin older ones at their own pace (REL-6.4). The
`nogat` package (HUB §7) does not exist yet, so the set is installed as an
environment, not with `uv tool install`:

```bash
git clone --branch v0.13.0 https://github.com/Daldek/Nogat
cd Nogat/release-sets/v0.13.0
uv sync --locked --no-dev --python 3.12
```

The members' commands (`kartograf`, `obserwator`, `hydrolog`, `archiwista`,
`statystyk`, `meteorolog`) are then in `.venv/bin/`.

## Before you upgrade

- **Archiwista, Hydrograf's scripts and Hydraulik refuse the former names of their commands and
  options;** the releases before warned. In Statystyk, Meteorolog, Oceanolog, Hydrolog and Kartograf
  they work until the next minor of each, in Obserwator until 4.0.0.
- **CORINE Land Cover needs a CLMS account in Kartograf.** Without its key file a request ends with
  `forbidden`; the preview picture is asked for by `--format PNG`.
- **Hydrograf runs migration 011** at the start and loads nothing again. Where sheets of the terrain
  model overlap, the newer flight counts from the next preprocessing on.
- **Archiwista reads the descriptions of every file of a store once again** after the upgrade; for a
  large store this takes a while.
- **Obserwator computes a part of its 101 analyses once more** at the next `analyses build`: the 13 of
  the commands whose version Hydrolog 0.19 raised, with the same values, the 15 that Meteorolog 0.4.1
  corrected, and those that use them. From a set before v0.12.0 it computes most of them, and that takes
  many hours.
- The files and results you have stay valid; each member's CHANGELOG names its exceptions.

## Verification

candidate-35 went through the workflow verify-candidate,
[run 52031790458](https://github.com/Daldek/Nogat/actions/runs/52031790458). On Linux and on Windows, with
Python 3.12 and 3.15, every member's suite passed; Hydrograf's and Archiwista's run on Linux only (DEV-7.7). On
macOS every suite was green but for two tests, whose causes are known, so the run as a whole reads as failed:

| Test | Red on macOS | Cause | Green |
|---|---|---|---|
| Tuga, `test_an_idle_client_is_forgotten_without_another_request` | 3.12 and 3.15 | the test, not the program: it sleeps half as long as the window it measures, and a slow machine oversleeps | in Tuga 0.1.1, which repairs it: [3.12](https://github.com/Daldek/Tuga/actions/runs/51998072073/job/160777264022), [3.15](https://github.com/Daldek/Tuga/actions/runs/51988190010/job/160769098086) |
| Obserwator, `test_the_trends_of_the_winter_half_year_stand_beside_the_annual_ones` | 3.12, in one attempt | a fault of the page: see below | in this run at the same commit: [3.12](https://github.com/Daldek/Nogat/actions/runs/52031790458/job/160930870075), [3.15](https://github.com/Daldek/Nogat/actions/runs/52031790458/job/160879909041) |

A third test of Obserwator, `test_the_bare_key_of_admin_and_its_short_flags_still_work`, was red once on Windows in an
[earlier run](https://github.com/Daldek/Nogat/actions/runs/52021853356) and is green in this one: one random key in 64
begins with „-” and is taken for an option.

**Known faults of Obserwator 3.15.0**, whose repair comes with its next release: after you choose another analysis on its page, for
example the winter half-year instead of the year, the former numbers stand under the new name until the new ones
arrive, a moment on most machines. And `admin revoke KEY` refuses a key that begins with „-”; write `--key-id KEY`.

Hydraulik 0.3.0, Oceanolog 0.4.0 and Koga 0.2.0, released in the same round, are no members of the set.
Tuga 0.1.1 came out while the members were being released, which pin 0.1.0; it renews the copies of Nogat's
files and its tests, and a server or a client works as with 0.1.0.
