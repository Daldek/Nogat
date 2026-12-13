# Release set v0.9.0

The release set of the round of standard 1.9 (REL-6.6, HUB-7.2), its merges
and its tags approved by the author on 2026-12-13 („jest zgoda na scalenie i
wydania”): the candidate [candidate-24](../candidate-24/), whose members are
at their release tags, with each `rev` and override named by its tag. Every
tag is annotated and points at the merge of the member's release into its
`main`. Against [v0.8.0](../v0.8.0/README.md) it is a minor (HUB-7.4), the
releases of the plans `2026-12-12-archiwista-download-schedule.md` and
`2026-12-12-one-place-for-paths.md`: Obserwator 3.10.0 runs every scheduled
download as one `store sync` call (O1) and takes every station of ČHMÚ's
listing when a call names none; Archiwista 0.8.0 starts those calls from its
download schedule (A1), takes its default store and project directory from
`nogat.toml` and writes a project's store without `root` (S2); Hydrograf
0.8.4 reads such a project as its host's Kartograf store (S3). Archiwista and
Hydrograf pinned Obserwator's commit `efda7db` while its release was pending
(REL-5.3), and their releases pin its tag `v3.10.0`; Kartograf, Hydrolog,
Statystyk, Meteorolog and Szkarpawa keep the tags of `v0.8.0`. With it Nogat
publishes standard 1.9 (ECO-113, ECO-114); the kit stays 1.5.0.

| Member | Tag | Commit | Installed by this set |
|---|---|---|---|
| Kartograf | [`v0.12.0`](https://github.com/Daldek/Kartograf/releases/tag/v0.12.0) | `6445d9b171ecafe38c7ed0d68942692dd01447b3` | `kartograf[gui,mcp,server]==0.12.0` |
| Obserwator | [`v3.10.0`](https://github.com/Daldek/Obserwator/releases/tag/v3.10.0) | `25791e34eeb3a3a499d88337e9ed3a16cce7a385` | `obserwator[full]==3.10.0` |
| Hydrolog | [`v0.14.2`](https://github.com/Daldek/Hydrolog/releases/tag/v0.14.2) | `d4a6cee4f24b7fd563802372334480a693aa0136` | `hydrolog[all]==0.14.2` |
| Hydrograf | [`v0.8.4`](https://github.com/Daldek/Hydrograf/releases/tag/v0.8.4) | `346d611cd9213fbecb0066b82ff0062948bf6a46` | no: an app on its own lock (ECO-074, ECO-077) |
| Archiwista | [`v0.8.0`](https://github.com/Daldek/Archiwista/releases/tag/v0.8.0) | `e49363c23a84b6eb39acf08cc1297494305d7187` | `archiwista[obserwator]==0.8.0` |
| Statystyk | [`v0.2.1`](https://github.com/Daldek/Statystyk/releases/tag/v0.2.1) | `2a76a29702fb500f75f233180b47c352731d574a` | `statystyk[all]==0.2.1` |
| Meteorolog | [`v0.1.1`](https://github.com/Daldek/Meteorolog/releases/tag/v0.1.1) | `7c7b22cdb18043c8467741861b57f019b000460f` | `meteorolog[all]==0.1.1` |
| Szkarpawa | [`v0.4.0`](https://github.com/Daldek/Szkarpawa/releases/tag/v0.4.0) | `09a27adc32558123b83ad524c7767f65d1e9da7a` | `szkarpawa[all]==0.4.0` |

The tags of Obserwator, Hydrograf and Archiwista point at the merges of their
release branches, which change against the commits candidate-24 verified
(`efda7db`, `3befaf5`, `1fe8106`) only what REL-2.1 lists: the version and
its statements, the CHANGELOG and, in the consumers, Obserwator's pin with
`uv.lock` (REL-6.6). Hydrograf was released before Archiwista, whose 0.8.0
writes projects with stores that name no `root` (Archiwista's ADR-066).

`pyproject.toml` and `uv.lock` give the installable members at their tags
and every third-party package at one version for Linux, macOS and Windows:
`uv lock` without upgrades kept candidate-24's 143 packages and their
third-party versions. Every member pins the others at these tags (`set
check`): Obserwator Kartograf `v0.12.0`, Archiwista Kartograf `v0.12.0` and
Obserwator `v3.10.0`, Hydrograf all three on its own lock. Two rows of `set
check` are accepted: Hydrolog `v0.14.2` pins Obserwator by its tag `v3.9.8`,
whose range `obserwator>=3.1.0,<4` contains the 3.10.0 the set installs (the
override of `pyproject.toml`), and Hydraulik and Retman are not members of
the set. The `nogat` package (HUB §7) does not exist yet, so the set is
installed as an environment, not with `uv tool install`:

```bash
git clone --branch v0.9.0 https://github.com/Daldek/Nogat
cd Nogat/release-sets/v0.9.0
uv sync --locked --no-dev --python 3.12
```

The members' commands (`kartograf`, `obserwator`, `hydrolog`, `archiwista`,
`statystyk`, `meteorolog`) are then in `.venv/bin/`.

## Verification

candidate-24 passed the workflow verify-candidate,
[run 49056540145](https://github.com/Daldek/Nogat/actions/runs/49056540145),
on Linux with Python 3.12 and 3.15 and on macOS with Python 3.12 and 3.15:
every member's suite at the candidate's commits, on Linux 3.15 Kartograf
9785, Obserwator 5923, Hydrolog 13 959, Hydrograf 2818 (on its own lock),
Archiwista 3576, Statystyk 3342, Meteorolog 1787 and Szkarpawa 2359 passed;
on macOS, where the apps Hydrograf and Archiwista do not run (DEV-7.7),
Obserwator's 5882 passed on 3.12 and 3.15. Two earlier runs of candidate-24
were cancelled: 49049781138, before Hydrograf moved to `8e84e0f` (an unused
test import that failed `ruff check`), and 49050021749, before Obserwator
moved to `efda7db` (its browser test of the sea stations waits for the map's
source, which macOS 3.12 had read before the map added it) and Archiwista to
`1fe8106` (its browser tests find the years field by its exact label, not
the new `last_years` beside it).

The Windows jobs run and are reported, not blocking (ECO-097). On 3.12 and
3.15 alike they failed in Kartograf, Statystyk and Szkarpawa:

- Kartograf's GUI browser tests (23 failed and 23 errors in
  `tests/e2e/test_basemaps.py` and `tests/e2e/test_gui_flow.py`): the test
  server served the module `vendor/maplibre-gl/maplibre-gl.mjs` as
  `text/plain`, which the browser's strict MIME check refuses for a module
  script, so no map opened;
- Statystyk's reference corpus (`tests/contract/test_reference_corpus.py`,
  1 failed): two cases, `series mean-vector` and `series rose`, recorded
  `error.details.path` with Windows' separators,
  `$CASE\tests\fixtures\direction_pairs.json` and
  `$CASE\tests\fixtures\wind_hourly.csv` for the corpus's `$CASE/…`;
- Szkarpawa's path separators (2 failed): `$CASE\out.txt` for
  `$CASE/out.txt` (`tests/unit/test_corpus.py`) and `\x\y` for `/x/y`
  (`tests/unit/test_catalog_core.py`);
- CRLF: Szkarpawa's served page ended its lines with `\r\n` in three tests of
  `tests/integration/server/test_page.py`.

Obserwator, Hydrolog and Meteorolog passed on Windows; Hydrograf and
Archiwista, apps, run on Linux only.

The members' release gates and CI passed. Obserwator's gate on
`chore/release-3.10.0` passed locally (5923 passed, coverage 93.18 %), and so
did its CI of `main` (run 49072282060, every job, Windows included) and of
`develop` (49072270420). Hydrograf's gate on `chore/release-0.8.4` passed
locally (2818 passed, coverage 88.27 %), and so did its CI of `main`
(49075013212) and of `develop` (49072746907). Archiwista's local gate on
`chore/release-0.8.0` was stopped by the out-of-memory killer at its 3 GB
limit, under a heavy load of the host, after about 59 % of its tests (one
error and two failures shown, not named); its gate was then the CI of
`develop` at the merge `e1ff896`, run 49079851109, whose Python 3.12 job
failed in the flaky browser test
`test_compare.py::test_fade_slider_changes_opacity` and passed when the
failed job was run again.

Not in the set: Retman, Hydraulik, Koga and Oceanolog. No member pins them
(REL-6.4); they keep their own branches and tags.
