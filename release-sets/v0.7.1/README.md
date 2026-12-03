# Release set v0.7.1

The release set of the English identifiers round (REL-6.6, HUB-7.2; plan
[`2026-12-02-english-identifiers.md`](../../docs/plans/2026-12-02-english-identifiers.md),
approved by the author on 2026-12-02, its merges, tags and deployments on
2026-12-03): the candidate [candidate-20](../candidate-20/) with each
member's commit moved to its release tag (`set bump <Member> --rev <tag>`).
Every tag is annotated and points at the merge of the member's patch
branch `hotfix/english-identifiers` into its `main` (REL-2.4). Against
[v0.7.0](../v0.7.0/README.md) it is a patch of every member (HUB-7.4):
English names in the GUIs' addresses, their guides' anchors and the folders
the tools write (DEV-2.6, ECO-101), each old address kept by a permanent
alias or a `308`; the terms at `terms.html` (DEV-15.7) and the guides at
`guide/` (DEV-15.14); the GUI kit 1.4.2; the Open Graph tags of a public
GUI's start page (DEV-15.18, ECO-102); Hydrolog's and Hydrograf's public
names with `hietogram` renamed to `hyetograph`, each old name a deprecated
alias until the member's next minor (ECO-101's second exception);
Archiwista's project folders in English within `archiwista-project/1`,
with the member `layout` and `archiwista project-migrate`; and Hydrolog's
fixes of its macOS test races. Kartograf 0.10.1, Obserwator 3.5.1 (pinning
Kartograf `v0.10.1`), Hydrolog 0.11.1 (pinning Obserwator `v3.5.1`),
Hydrograf 0.8.1 (pinning Kartograf, Obserwator and Hydrolog at their new
tags) and Archiwista 0.5.1 (pinning Kartograf and Obserwator at theirs)
carry the copies of kit 1.4.2. With it Nogat publishes standard 1.7.

| Member | Tag | Commit | Installed by this set |
|---|---|---|---|
| Kartograf | [`v0.10.1`](https://github.com/Daldek/Kartograf/releases/tag/v0.10.1) | `78c6eff8e59ceba22dc781f391d71291e4563693` | `kartograf[gui,mcp,server]==0.10.1` |
| Obserwator | [`v3.5.1`](https://github.com/Daldek/Obserwator/releases/tag/v3.5.1) | `043a5706b9c00d466d2d97d17d59a3c8aebc404f` | `obserwator[full]==3.5.1` |
| Hydrolog | [`v0.11.1`](https://github.com/Daldek/Hydrolog/releases/tag/v0.11.1) | `ef65601f662cd9a1de429bc8590637bff0cb948c` | `hydrolog[all]==0.11.1` |
| Hydrograf | [`v0.8.1`](https://github.com/Daldek/Hydrograf/releases/tag/v0.8.1) | `754bd7c581955562b7a198b010b015ed02566890` | no: an app on its own lock (ECO-074, ECO-077) |
| Archiwista | [`v0.5.1`](https://github.com/Daldek/Archiwista/releases/tag/v0.5.1) | `3c40134ab2cfcaae2ad0f8640cb95b7014568b8e` | `archiwista[obserwator]==0.5.1` |

`pyproject.toml` and `uv.lock` give the installable members at their tags
and every third-party package at one version for Linux, macOS and Windows:
`uv lock` without upgrades kept the same 137 packages and third-party
versions as candidate-20's lock, which are v0.7.0's. candidate-20 pinned
each member at the head of its patch branch; each tag's merge adds to it
only the release: the version, the CHANGELOG and docs, and the pins of the
other members' new tags with their locks (Obserwator's also the tag in one
message, the install hint of its extra `catchments`). The `nogat` package
(HUB §7) does not exist yet, so the set is installed as an environment, not
with `uv tool install`:

```bash
git clone --branch v0.7.1 https://github.com/Daldek/Nogat
cd Nogat/release-sets/v0.7.1
uv sync --locked --no-dev --python 3.12
```

The members' commands (`kartograf`, `obserwator`, `hydrolog`, `archiwista`)
are then in `.venv/bin/`.

## Verification

candidate-20 passed the workflow verify-candidate,
[run 47047224108](https://github.com/Daldek/Nogat/actions/runs/47047224108),
on Linux with Python 3.12 and 3.15 and on macOS 3.15: every member's suite
at its patch branch's head, Kartograf 9566, Obserwator 4909, Hydrolog
19 398, Hydrograf 2809 (on its own lock) and Archiwista 3289 passed. Its
macOS 3.12 job passed on its second attempt (job 144105236517); the first
(job 144049900956) failed one Hydrolog browser test,
`tests/e2e/test_charts.py::test_on_a_phone_the_hydrograph_spans_the_page_and_fingers_read_and_zoom_it`:
the chart's viewBox, 348 px, was read against its container's 333 px
before the redraw that follows a resize of the scrollbar's width, a race of
the test on the phone's viewport and a flake. The Windows jobs run and are
reported, not blocking (ECO-097): they failed only on Kartograf's GUI
browser tests, its bash scripts and one MCP path test, as in candidate-19
(attempt 1 jobs 144049901404 and 144049901560, attempt 2 jobs 144105236896
and 144105236947).

The members' releases (R1) did not run their local release gates again,
by the author's decision of 2026-12-03, where the diff from the gated head
of the patch branch held only the release: Hydrolog, Hydrograf and
Archiwista; each patch's pull request, `main` and `develop` CI served as
its gate. Kartograf (`kartograf-release-gate`, 9565 passed) and Obserwator
(`obserwator-release-gate`, 4909 passed; its release also changed the
message above) had run theirs before the decision. The CI of the members'
`main` and `develop` passed, with two re-runs: Kartograf's `develop` macOS
3.15 on its second attempt (an order race of
`tests/integration/test_cli.py::TestSheetListExitCode`), and Archiwista's
`develop` after the merge of `main` (run
[47103623073](https://github.com/Daldek/Archiwista/actions/runs/47103623073)),
whose gate job on Python 3.12 failed its first attempt on a timeout of a
slow runner (1 h 02 min against 40 to 51 min elsewhere):
`tests/integration/test_serve_team.py::test_serve_team_answers_its_origin_over_tls_only`,
an `httpx.ReadTimeout` of its first TLS request, with 3290 passed. Its tree
equals `main`'s, whose gate passed; the coordinator re-ran the job.

This set installs from its lock with `uv sync --locked --no-dev --python
3.12`, and each member reports its release version (Kartograf 0.10.1,
Obserwator 3.5.1, Hydrolog 0.11.1, Archiwista 0.5.1).
