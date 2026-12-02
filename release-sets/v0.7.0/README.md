# Release set v0.7.0

The release set of the round of 2026-12-01 (REL-6.6, HUB-7.2): the
candidate [candidate-19](../candidate-19/) with each member's commit
replaced by its release tag. Every tag is annotated and points at the merge
commit of the release on the member's `main`. Against
[v0.6.0](../v0.6.0/README.md) it brings every member's next minor: the REST
servers of the catalog, `kartograf server` with Kartograf's GUI (`kartograf
gui serve`) and `hydrolog server` with jobs, of which Hydrolog's GUI is now a
client (ECO-093, ECO-095); the kit's chart module in Obserwator, Hydrolog
and Archiwista and its shared base maps in Obserwator, Kartograf and
Archiwista; Hydrograf's map on MapLibre GL JS; PIG-PIB's logger table in
Obserwator 3.5.0, with its catchment card hiding the catchment (Obserwator#5,
Obserwator#6); the GUI kit 1.4.1, whose base map stays when its first tile
fails while its others load; and CAMELS-PL's full citation of standard 1.6
(ECO-100) in Kartograf and Obserwator. Kartograf 0.10.0, Obserwator 3.5.0,
Hydrolog 0.11.0, Hydrograf 0.8.0 (pinning Kartograf, Obserwator and
Hydrolog at their new tags) and Archiwista 0.5.0 (pinning Kartograf and
Obserwator at theirs) carry the copies of standard 1.5's error registry and
kit 1.4.1. With it Nogat publishes standard 1.6.

| Member | Tag | Commit | Installed by this set |
|---|---|---|---|
| Kartograf | [`v0.10.0`](https://github.com/Daldek/Kartograf/releases/tag/v0.10.0) | `8a343f4656f43feb3135073d1505462e6a08013b` | `kartograf[gui,mcp,server]==0.10.0` |
| Obserwator | [`v3.5.0`](https://github.com/Daldek/Obserwator/releases/tag/v3.5.0) | `9495553485e8f1c4d8530bb1525344f1a811a9d6` | `obserwator[full]==3.5.0` |
| Hydrolog | [`v0.11.0`](https://github.com/Daldek/Hydrolog/releases/tag/v0.11.0) | `fd52b3715bb7f1b08593e97d909a410e4c358c27` | `hydrolog[all]==0.11.0` |
| Hydrograf | [`v0.8.0`](https://github.com/Daldek/Hydrograf/releases/tag/v0.8.0) | `281ae3ef43c6ad8609337cda294c34380c1d0022` | no: an app on its own lock (ECO-074, ECO-077) |
| Archiwista | [`v0.5.0`](https://github.com/Daldek/Archiwista/releases/tag/v0.5.0) | `b830e25baf793525e4abc068454f5115ed3a8029` | `archiwista[obserwator]==0.5.0` |

`pyproject.toml` and `uv.lock` give the installable members at their tags
and every third-party package at one version for Linux, macOS and Windows:
the same 137 packages and third-party versions as candidate-19's lock.
candidate-19 pinned each member at the merge commit its tag now names, so
every tag adds no commit: the set differs from the candidate only by naming
the tags instead of the commits. Kartograf is installed with its new extras
`server` and `gui` beside `mcp`, the extras its gate installs. The `nogat`
package (HUB §7) does not exist yet, so the set is installed as an
environment, not with `uv tool install`:

```bash
git clone --branch v0.7.0 https://github.com/Daldek/Nogat
cd Nogat/release-sets/v0.7.0
uv sync --locked --no-dev --python 3.12
```

The members' commands (`kartograf`, `obserwator`, `hydrolog`, `archiwista`)
are then in `.venv/bin/`.

## Verification

candidate-19 passed the workflow verify-candidate on Linux with Python 3.12
and 3.15, [run 46766136632](https://github.com/Daldek/Nogat/actions/runs/46766136632): every member's suite at its tag, Kartograf 9562,
Obserwator 4880, Hydrolog 19 298, Hydrograf 2769 (on its own lock) and
Archiwista 3207 passed. Its ubuntu-latest 3.12 job passed on its second
attempt (job 143125420680); the first (job 143067225316) failed Archiwista's
`tests/integration/test_serve.py::test_token_revoke_all_ends_agent_sessions_of_running_server`
at the teardown of its fixture (`tests/fixtures/local_server.py:166`: the
server's thread still alive 10 s after its stop, on a hosted runner under
coverage), the test's body passed, as it did on 3.15 and in Archiwista's
gate: a known flake to watch. Its macOS jobs failed only on browser tests
that read a page before the task that draws it, the members' test races,
not their code (the coordinator's decision of 2026-12-02 to release, as
candidate-18 with its macOS failure):

- attempt 1, macOS 3.12 (job 143067225369): Hydrolog's
  `tests/e2e/test_polecenia.py::test_no_file_is_offered_and_a_series_read_in_the_browser_runs_inline`
  and `tests/e2e/test_charts.py::test_chart_redraws_its_svg_in_place_keeps_a_range_of_the_same_data_and_unmounts`;
  macOS 3.15 (job 143067225333, experimental): the same `test_polecenia`
  test;
- attempt 3, macOS 3.12 (job 143173310240): Hydrolog's `test_charts` test
  again and the teardown of
  `tests/e2e/test_js_units.py::test_the_context_of_a_report_names_the_view_station_inputs_and_version`
  (a page error of a section still loading), with `test_polecenia` passed;
  Obserwator's
  `tests/e2e/test_sources.py::test_a_view_has_one_strip_with_the_lines_of_the_map_and_the_panel[hydro-1440]`,
  the known flake of the sources strip at 1440 px of candidate-16 and
  candidate-18, which passed in attempt 1.

Hydrolog's `test_charts` and `test_js_units` races, and `test_polecenia`'s,
are fixed on Hydrolog's `develop` (`2451af8`, `bf7d76e`, its CI green on
macOS) and ship with its next release. The Windows jobs run and are
reported, not blocking (ECO-097): Kartograf's GUI browser tests and its bash
scripts fail there (jobs 143067224826, 143067225440).
This set installs from its lock with `uv sync --locked --no-dev --python
3.12`, and each member reports its release version.
