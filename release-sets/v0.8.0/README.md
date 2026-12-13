# Release set v0.8.0

The release set of the round of standard 1.8 (REL-6.6, HUB-7.2), started and
approved by the author on 2026-12-11 („Ok, wszystko wg rekomendacji”, „Tak,
przejdz do Nogata”), with its plans of patches after candidate-21 and
candidate-22, its merges and its tags approved the same day: the candidate
[candidate-23](../candidate-23/), whose members are at their release tags,
with each `rev` and override named by its tag. Every tag is annotated and
points at the merge of the member's release into its `main` (REL-2.4).
Against [v0.7.1](../v0.7.1/README.md) it is a minor (HUB-7.4): the members'
releases outside a set since `v0.7.1` (REL-6.6 deviation; Kartograf
`v0.11.0`, Obserwator `v3.5.2` to `v3.9.6`, Hydrolog `v0.12.0` to `v0.14.0`,
Archiwista `v0.6.0` to `v0.7.1`) and the round's patches. Kartograf 0.12.0
adds the group `sea` (EMODnet's bathymetry and coastline) and the state
territories of Estonia, Finland, Lithuania, Latvia and Slovakia; Obserwator
3.9.7 pins it and fixes a fixture that pytest 9.2 undid, and 3.9.8 makes its
browser test of „Morskie” wait for the map's source, which it had read
before the map set it (candidate-22's failure on macOS); Hydrolog 0.14.1,
the general statistics on Statystyk and the climatology on Meteorolog with
fifteen deprecated aliases (ECO-108), holds two scaling properties at
subnormal areas, and 0.14.2 pins Obserwator 3.9.8; Archiwista 0.7.2 reads
Kartograf 0.12 and pins both, 0.7.3 Obserwator 3.9.8; Hydrograf 0.8.2 pins
all three, 0.8.3 Obserwator 3.9.8 and Hydrolog 0.14.2. Hydrolog pins
Statystyk, Meteorolog and Szkarpawa, so the set holds them too, installed
and verified as members are (REL-6.4, ECO-106). With it Nogat publishes
standard 1.8 and kit 1.5.0.

| Member | Tag | Commit | Installed by this set |
|---|---|---|---|
| Kartograf | [`v0.12.0`](https://github.com/Daldek/Kartograf/releases/tag/v0.12.0) | `6445d9b171ecafe38c7ed0d68942692dd01447b3` | `kartograf[gui,mcp,server]==0.12.0` |
| Obserwator | [`v3.9.8`](https://github.com/Daldek/Obserwator/releases/tag/v3.9.8) | `797e79688b95bc84a4a88636058207eecc880082` | `obserwator[full]==3.9.8` |
| Hydrolog | [`v0.14.2`](https://github.com/Daldek/Hydrolog/releases/tag/v0.14.2) | `d4a6cee4f24b7fd563802372334480a693aa0136` | `hydrolog[all]==0.14.2` |
| Hydrograf | [`v0.8.3`](https://github.com/Daldek/Hydrograf/releases/tag/v0.8.3) | `500788dc4d6960e5d6e44ea30b0957ac688c2c5d` | no: an app on its own lock (ECO-074, ECO-077) |
| Archiwista | [`v0.7.3`](https://github.com/Daldek/Archiwista/releases/tag/v0.7.3) | `4e5605f00a93841f02e312d0467d701b6e8886d0` | `archiwista[obserwator]==0.7.3` |
| Statystyk | [`v0.2.1`](https://github.com/Daldek/Statystyk/releases/tag/v0.2.1) | `2a76a29702fb500f75f233180b47c352731d574a` | `statystyk[all]==0.2.1` |
| Meteorolog | [`v0.1.1`](https://github.com/Daldek/Meteorolog/releases/tag/v0.1.1) | `7c7b22cdb18043c8467741861b57f019b000460f` | `meteorolog[all]==0.1.1` |
| Szkarpawa | [`v0.4.0`](https://github.com/Daldek/Szkarpawa/releases/tag/v0.4.0) | `09a27adc32558123b83ad524c7767f65d1e9da7a` | `szkarpawa[all]==0.4.0` |

`pyproject.toml` and `uv.lock` give the installable members at their tags
and every third-party package at one version for Linux, macOS and Windows:
`uv lock` without upgrades kept candidate-23's 143 packages, which are
`v0.7.1`'s third-party versions with `cftime`, `hecdss` and `netcdf4`
(Obserwator's extras `hec` and `cmems`) and the three projects Hydrolog
pins. Every member pins the others at these tags (`set check`): Obserwator
Kartograf `v0.12.0`, Hydrolog Obserwator `v3.9.8`, Archiwista Kartograf
`v0.12.0` and Obserwator `v3.9.8`, Hydrograf all three on its own lock. The
`nogat` package (HUB §7) does not exist yet, so the set is installed as an
environment, not with `uv tool install`:

```bash
git clone --branch v0.8.0 https://github.com/Daldek/Nogat
cd Nogat/release-sets/v0.8.0
uv sync --locked --no-dev --python 3.12
```

The members' commands (`kartograf`, `obserwator`, `hydrolog`, `archiwista`,
`statystyk`, `meteorolog`) are then in `.venv/bin/`.

## Verification

candidate-23 passed the workflow verify-candidate,
[run 48862989013](https://github.com/Daldek/Nogat/actions/runs/48862989013),
on Linux with Python 3.12 and 3.15 and on macOS with Python 3.12 and 3.15:
every member's suite at its release tag, on Linux 3.15 Kartograf 9785,
Obserwator 5908, Hydrolog 13 959, Hydrograf 2809 (on its own lock),
Archiwista 3364, Statystyk 3342, Meteorolog 1787 and Szkarpawa 2359 passed;
on macOS 3.12 Obserwator's 5857, with the test of „Morskie” that 3.9.8 fixed.
Its Ubuntu 3.12 job passed on its third attempt (job 150400686776). The
first (job 150258658530) failed one Archiwista browser test,
`tests/e2e/test_preferences.py::test_the_basemap_and_the_year_type_follow_a_person_not_a_colleague[firefox]`
(„Clicking the checkbox did not change its state”), the second (job
150326876122) one Archiwista integration test,
`tests/integration/test_serve_team.py::test_serve_team_answers_its_origin_over_tls_only`
(`httpx.ReadTimeout`): neither touches the pins, both are flakes of the
tests, and their waits are being fixed on the members' `develop`. The Windows
jobs run and are reported, not blocking (ECO-097): they failed only in
Kartograf, Statystyk and Szkarpawa.

Two candidates failed before it. candidate-21 (run 48759448156) held the
members at the tags of the day, whose pins of each other disagreed, and
failed in an Obserwator fixture that pytest 9.2 undid and two Hydrolog
scaling properties at subnormal areas: the patches Kartograf 0.12.0,
Obserwator 3.9.7, Hydrolog 0.14.1, Archiwista 0.7.2 and Hydrograf 0.8.2
followed. candidate-22 (run 48816477089) failed on macOS 3.12 in
Obserwator's browser test of „Morskie”, which read the map's source before
the map set it: Obserwator 3.9.8 and the pin-only patches Hydrolog 0.14.2,
Archiwista 0.7.3 and Hydrograf 0.8.3 followed.

The members' `main` and `develop` CI passed, with re-runs of GitHub's
capacity cancellations on macOS and of Windows 3.12's 30-minute limit.
Archiwista's tag `v0.7.3` was pushed after the analysis of the same Firefox
flake and before its re-run ended; the re-run and the CI of `main` and
`develop` then passed.

Not in the set: Retman, Hydraulik, Koga and Oceanolog. No member pins them
(REL-6.4); they keep their own branches and tags.
