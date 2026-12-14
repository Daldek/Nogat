# Release set v0.10.0

The release set of the round of standard 1.10 (REL-6.6, HUB-7.2), its merges
and its tags of 2026-12-14: the candidate [candidate-25](../candidate-25/), whose members are
the members of [v0.9.0](../v0.9.0/README.md) at the same release tags, with each `rev` and override
named by its tag. Every tag is annotated and points at the merge of the member's release into its
`main`. Against v0.9.0 no member moves: the round publishes standard 1.10, the short README with its
links on `main` and `docs/` as an Obsidian vault (ECO-115) and neutral repositories whose working
documents are kept outside git (ECO-116, DOC-1.9). The members' changes of 1.10 are documentation on
their `develop` and wait for their next releases. It is a minor (HUB-7.4) of the standard's round;
the kit stays 1.5.0.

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

`pyproject.toml` and `uv.lock` give the installable members at their tags
and every third-party package at one version for Linux, macOS and Windows:
they are those of v0.9.0, the version `0.10.0` apart (`uv lock` without
upgrades kept its 143 packages). Every member pins the others at these tags
(`set check`), with the rows of v0.9.0 accepted: Hydrolog `v0.14.2` pins
Obserwator by its tag `v3.9.8`, whose range `obserwator>=3.1.0,<4` contains
the 3.10.0 the set installs, and Hydraulik and Retman are not members of the
set. The `nogat` package (HUB §7) does not exist yet, so the set is installed
as an environment, not with `uv tool install`:

```bash
git clone --branch v0.10.0 https://github.com/Daldek/Nogat
cd Nogat/release-sets/v0.10.0
uv sync --locked --no-dev --python 3.12
```

The members' commands (`kartograf`, `obserwator`, `hydrolog`, `archiwista`,
`statystyk`, `meteorolog`) are then in `.venv/bin/`.

## Verification

candidate-25 passed the workflow verify-candidate,
[run 49306529934](https://github.com/Daldek/Nogat/actions/runs/49306529934),
on Linux with Python 3.12 and 3.15 and on macOS with Python 3.12 and 3.15:
every member's suite at the candidate's commits, on Linux Kartograf 9785,
Obserwator 5923, Hydrolog 13 959, Hydrograf 2818 (on its own lock),
Archiwista 3576, Statystyk 3342, Meteorolog 1787 and Szkarpawa 2359 passed;
on macOS, where the apps Hydrograf and Archiwista do not run (DEV-7.7),
Kartograf 9783, Obserwator 5882, Hydrolog 13 849, Statystyk 3342, Meteorolog
1786 and Szkarpawa 2358 passed on 3.12 and 3.15. The macOS 3.12 job ran four
times: one attempt was cancelled before it got a runner; one failed in
Hydrolog's browser test
`tests/e2e/test_charts.py::test_on_a_phone_the_hydrograph_spans_the_page_and_fingers_read_and_zoom_it`
(the drawn width 348 px for 333 ± 1), which passed at the same commit in
v0.9.0's run and in the next attempt; three further attempts were cancelled
because no hosted runner took the job; the last one passed.

The Windows jobs run and are reported, not blocking (ECO-097). On 3.12 and
3.15 alike they failed in Kartograf (23 failed, 23 errors), Statystyk (1
failed) and Szkarpawa (5 failed), the same tests as in v0.9.0's run (its
README names them: Kartograf's GUI browser tests on the MIME type of the map
module, Statystyk's reference corpus and Szkarpawa's path separators and
CRLF). Obserwator, Hydrolog and Meteorolog passed on Windows; Hydrograf and
Archiwista, apps, run on Linux only.

Not in the set: Retman, Hydraulik, Koga and Oceanolog. No member pins them
(REL-6.4); they keep their own branches and tags.
