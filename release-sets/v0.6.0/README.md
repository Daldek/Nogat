# Release set v0.6.0

The release set of the round of 2026-11-29 (REL-6.6, HUB-7.2): the
candidate [candidate-18](../candidate-18/) with each member's commit
replaced by its release tag. Every tag is annotated and points at the merge
commit of the release on the member's `main`. Against
[v0.5.0](../v0.5.0/README.md) it brings the GUI kit 1.4.0, whose chart
readout steps over every series it reads, places its box by its measured
width and shows no value in a gap, with the K1 fix of
`nogat-command-form.js` (ECO-099), the admin paths `/api*/admin/*` of every
API version (ECO-098) and the CI templates with `setup-uv` v10.4.0, in the
members' patches: Obserwator 3.3.2 (its `series read` no longer aborts at
exit, Obserwator#3, and its charts read every series), Hydrolog 0.10.2,
Hydrograf 0.7.3 (pinning Obserwator v3.3.2 and Hydrolog v0.10.2) and
Archiwista 0.4.4, each with the copies of standard 1.4 and pinning the new
tags. Kartograf 0.9.0 is unchanged. With it Nogat publishes standard 1.5.

| Member | Tag | Commit | Installed by this set |
|---|---|---|---|
| Kartograf | [`v0.9.0`](https://github.com/Daldek/Kartograf/releases/tag/v0.9.0) | `4cd96785b926ed199b9878a9d3b691b2dc403cc5` | `kartograf[mcp]==0.9.0` |
| Obserwator | [`v3.3.2`](https://github.com/Daldek/Obserwator/releases/tag/v3.3.2) | `e4fb74d9bccb7733c02836bd3ece219d28015029` | `obserwator[full]==3.3.2` |
| Hydrolog | [`v0.10.2`](https://github.com/Daldek/Hydrolog/releases/tag/v0.10.2) | `5b44b4b2b594ab7e8c7c1f61aed590fe2742a937` | `hydrolog[all]==0.10.2` |
| Hydrograf | [`v0.7.3`](https://github.com/Daldek/Hydrograf/releases/tag/v0.7.3) | `7e6a350400f65c048d1f32f92c904f7094aed2fe` | no: an app on its own lock (ECO-074, ECO-077) |
| Archiwista | [`v0.4.4`](https://github.com/Daldek/Archiwista/releases/tag/v0.4.4) | `8006af158cc41f4e4a5e6be1eba6b42f86d2a6d2` | `archiwista[obserwator]==0.4.4` |

`pyproject.toml` and `uv.lock` give the installable members at their tags
and every third-party package at one version for Linux, macOS and Windows:
the same 137 packages and third-party versions as candidate-18's lock.
candidate-18 pinned each member at the merge commit its tag now names, so
every tag adds no commit: the set differs from the candidate only by naming
the tags instead of the commits. The `nogat` package (HUB §7) does not exist
yet, so the set is installed as an environment, not with `uv tool install`:

```bash
git clone --branch v0.6.0 https://github.com/Daldek/Nogat
cd Nogat/release-sets/v0.6.0
uv sync --locked --no-dev --python 3.12
```

The members' commands (`kartograf`, `obserwator`, `hydrolog`, `archiwista`)
are then in `.venv/bin/`.

## Verification

candidate-18 passed the workflow verify-candidate with Python 3.12 on Linux
and macOS, its Windows jobs run and reported, not blocking (ECO-097),
[run 46218271202](https://github.com/Daldek/Nogat/actions/runs/46218271202).
This set installs from its lock with `uv sync --locked --no-dev --python
3.12`, and each member reports its release version.
