# Release set v0.12.0

The release set of the rounds of standard 1.13 (REL-6.6, HUB-7.2): the candidate
[candidate-34](../candidate-34/), whose members are at the commits their release tags name, with
each `rev` and override named by its tag. Every tag is annotated and points at the merge of the
member's release into its `main`. Against [v0.11.0](../v0.11.0/README.md) every member moves, and
Tuga, the servers' shared HTTP layer, joins. The set also publishes the round of candidate-30 of
2026-12-25, which released its members without `nogat` (REL-6.6). It is a minor (HUB-7.4).

| Member | Tag | Commit | Installed by this set |
|---|---|---|---|
| Kartograf | [`v0.16.0`](https://github.com/Daldek/Kartograf/releases/tag/v0.16.0) | `065639d2f437ce3967a6346e38ac8300f57872b7` | `kartograf[mcp,server]==0.16.0` |
| Obserwator | [`v3.14.0`](https://github.com/Daldek/Obserwator/releases/tag/v3.14.0) | `c0ac77f1e29c550a9a9dba02f9859f5a3fbed256` | `obserwator[full]==3.14.0` |
| Hydrolog | [`v0.18.0`](https://github.com/Daldek/Hydrolog/releases/tag/v0.18.0) | `afc6b14a4039349e5d6519bb024074103ceea07c` | `hydrolog[all]==0.18.0` |
| Hydrograf | [`v0.13.0`](https://github.com/Daldek/Hydrograf/releases/tag/v0.13.0) | `db1fc87a6b41a3e3b974f76d59c59b11be445726` | no: an app on its own lock (ECO-074, ECO-077) |
| Archiwista | [`v0.12.0`](https://github.com/Daldek/Archiwista/releases/tag/v0.12.0) | `f4d8fcb4da46f35dcee2231e91dabe7ee64cbaf9` | `archiwista[obserwator]==0.12.0` |
| Statystyk | [`v0.5.0`](https://github.com/Daldek/Statystyk/releases/tag/v0.5.0) | `f073f7cb941d901101d226176ffa2701043115ac` | `statystyk[all]==0.5.0` |
| Meteorolog | [`v0.4.0`](https://github.com/Daldek/Meteorolog/releases/tag/v0.4.0) | `97a5f18626f91af40e32cfb1e2c658b35110a406` | `meteorolog[all]==0.4.0` |
| Szkarpawa | [`v0.8.0`](https://github.com/Daldek/Szkarpawa/releases/tag/v0.8.0) | `a65507d511f56792e59848c5a89aee3cbfcdcec4` | `szkarpawa[all]==0.8.0` |
| Tuga | [`v0.1.0`](https://github.com/Daldek/Tuga/releases/tag/v0.1.0) | `4700b11f5179b33f2e338448f2077a20f72fc1aa` | `tuga[client,testing]==0.1.0` |

`pyproject.toml` and `uv.lock` give the installable members at their tags
and every third-party package at one version for Linux, macOS and Windows
(151 packages). Every member pins the others at these
tags; Hydraulik and Retman, outside consumers, pin older ones at their own pace (REL-6.4). The
`nogat` package (HUB §7) does not exist yet, so the set is installed as an
environment, not with `uv tool install`:

```bash
git clone --branch v0.12.0 https://github.com/Daldek/Nogat
cd Nogat/release-sets/v0.12.0
uv sync --locked --no-dev --python 3.12
```

The members' commands (`kartograf`, `obserwator`, `hydrolog`, `archiwista`,
`statystyk`, `meteorolog`) are then in `.venv/bin/`.

## Before you upgrade

- **Kartograf, Hydrolog and Hydrograf have no web page any more.** A deployment that shows one
  installs their front, Latarnik, first, or stays at the last release with the page: Kartograf 0.15,
  Hydrolog 0.17, Hydrograf 0.12. Latarnik's code is not published.
- **Options and commands have new names.** The old ones work for a time and warn; each member's
  CHANGELOG has the table and the release that removes them.
- **Obserwator computes most of its stored analyses again** at the next `analyses build`, because
  Statystyk 0.5 and Meteorolog 0.4 raised the versions of their computations. For a large store this
  takes many hours.

## Newer patches this set does not hold

Six patch releases came out on 2026-12-26, before the last member of this set was released:
Statystyk 0.5.1, Meteorolog 0.4.1, Hydrolog 0.18.1, Kartograf 0.16.1, Hydrograf 0.13.1 and, outside the
set, Hydraulik 0.2.1. They correct results in named cases, so read their CHANGELOGs. Hydrolog 0.18.1
and Meteorolog 0.4.1 still pin Statystyk 0.5.0, and Archiwista and Obserwator Kartograf 0.16.0; so
no set of these patches agrees in its pins yet. A tool can be installed by its own tag, in an environment
of its own.

## Verification

candidate-34 passed the workflow verify-candidate,
[run 51896901357](https://github.com/Daldek/Nogat/actions/runs/51896901357).
On Linux with Python 3.12 and 3.15 every member's suite passed, Hydrograf's and
Archiwista's included, which run on Linux only (DEV-7.7); on Windows, with both Pythons, every suite that runs
there. On macOS each of the two jobs had one failed test, a different one: on 3.12 Tuga's
`test_an_idle_client_is_forgotten_without_another_request`, a race in the test known since candidate-30, and on
3.15 a browser test of Obserwator, whose page showed the right values while the test's own list of requests
stayed empty. Each of them passed in the other job.

Its members differ from those of [candidate-33](../candidate-33/) by their
release commits: the version, the CHANGELOG, the producers' tags and ranges with
what names them, the lock and the interface snapshot. Hydrograf also has the repair of
the depressions that a second bootstrap doubled.
