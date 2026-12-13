# Release set v0.5.0

The release set of the round of 2026-11-28 (REL-6.6, HUB-7.2): the
candidate [candidate-17](../candidate-17/) with each member's commit
replaced by its release tag. Every tag is annotated and points at the merge
commit of the release on the member's `main`. Against
[v0.4.0](../v0.4.0/README.md) it brings Obserwator 3.3.1, whose source
classes are state services and other sources, PIG-PIB moving to „Służby
państwowe” (ECO-096, plan `docs/plans/2026-11-27-state-services-class.md`),
and the pin-only patches of its consumers: Hydrolog 0.10.1, Hydrograf 0.7.2
(0.7.1 pinned Obserwator v3.3.1, 0.7.2 Hydrolog v0.10.1) and Archiwista
0.4.3, each pinning the new tags. Kartograf 0.9.0 is unchanged. With it Nogat
publishes standard 1.4.

| Member | Tag | Commit | Installed by this set |
|---|---|---|---|
| Kartograf | [`v0.9.0`](https://github.com/Daldek/Kartograf/releases/tag/v0.9.0) | `4cd96785b926ed199b9878a9d3b691b2dc403cc5` | `kartograf[mcp]==0.9.0` |
| Obserwator | [`v3.3.1`](https://github.com/Daldek/Obserwator/releases/tag/v3.3.1) | `78a065309f222a8107d02c1a68c7792e7cd884bd` | `obserwator[full]==3.3.1` |
| Hydrolog | [`v0.10.1`](https://github.com/Daldek/Hydrolog/releases/tag/v0.10.1) | `6e61a61662bde51eff9ae1a19a29fbab3911842c` | `hydrolog[all]==0.10.1` |
| Hydrograf | [`v0.7.2`](https://github.com/Daldek/Hydrograf/releases/tag/v0.7.2) | `e78d9b99b7e6b103f7bac7b87f0074ab38d30092` | no: an app on its own lock (ECO-074, ECO-077) |
| Archiwista | [`v0.4.3`](https://github.com/Daldek/Archiwista/releases/tag/v0.4.3) | `d72e4b00eda1d2218e4947dfc32e21d9b7d399d5` | `archiwista[obserwator]==0.4.3` |

`pyproject.toml` and `uv.lock` give the installable members at their tags
and every third-party package at one version for Linux, macOS and Windows:
the same 137 packages and third-party versions as candidate-17's lock.
candidate-17 pinned each member at the merge commit its tag now names, so
every tag adds no commit: the set differs from the candidate only by naming
the tags instead of the commits. The `nogat` package (HUB §7) does not exist
yet, so the set is installed as an environment, not with `uv tool install`:

```bash
git clone --branch v0.5.0 https://github.com/Daldek/Nogat
cd Nogat/release-sets/v0.5.0
uv sync --locked --no-dev --python 3.12
```

The members' commands (`kartograf`, `obserwator`, `hydrolog`, `archiwista`)
are then in `.venv/bin/`.

## Verification

candidate-17 passed the workflow verify-candidate on Linux, macOS and Windows
with Python 3.12,
[run 46176893883](https://github.com/Daldek/Nogat/actions/runs/46176893883),
which passed on its second attempt of the ubuntu-latest 3.12 job: the first
attempt failed one Obserwator test that aborted at exit after printing its
output (the teardown of pyarrow's threads,
[Obserwator#3](https://github.com/Daldek/Obserwator/issues/3)). This set
installs from its lock with `uv sync --locked --no-dev --python 3.12`, and
each member reports its release version.
