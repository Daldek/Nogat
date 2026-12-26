# Release set candidate-35

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer but the registry's
outside consumers pins each member at the commit below, by the commit or by
a tag that names it. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`84f850d96b6e759dd19ced7af3b115b84a2504c2`](https://github.com/Daldek/Kartograf/commit/84f850d96b6e759dd19ced7af3b115b84a2504c2) |
| Obserwator | [`371527d9464e2ffff184901cff9e31a56cdcade5`](https://github.com/Daldek/Obserwator/commit/371527d9464e2ffff184901cff9e31a56cdcade5) |
| Hydrolog | [`e4fc77cc8c211c066b6aafb702a08da9471860f0`](https://github.com/Daldek/Hydrolog/commit/e4fc77cc8c211c066b6aafb702a08da9471860f0) |
| Hydrograf | [`4a631ca7c31ad15f860ad8c5c9bc39009e5fbdb1`](https://github.com/Daldek/Hydrograf/commit/4a631ca7c31ad15f860ad8c5c9bc39009e5fbdb1) |
| Archiwista | [`eb1d37b774ab8da3d88c9ee989a200e005fd4064`](https://github.com/Daldek/Archiwista/commit/eb1d37b774ab8da3d88c9ee989a200e005fd4064) |
| Statystyk | [`0c07dcbe6783be5d1eabec8dfe28e23f2035f19d`](https://github.com/Daldek/Statystyk/commit/0c07dcbe6783be5d1eabec8dfe28e23f2035f19d) |
| Meteorolog | [`16c80818d266556aea6b88ce7553edc36d94605e`](https://github.com/Daldek/Meteorolog/commit/16c80818d266556aea6b88ce7553edc36d94605e) |
| Szkarpawa | [`a337ce103c8f8646e68803cb2b5cca0c9ce4eb56`](https://github.com/Daldek/Szkarpawa/commit/a337ce103c8f8646e68803cb2b5cca0c9ce4eb56) |
| Tuga | [`f8d81baa920f53b2eea13e48db4d48c263012cc9`](https://github.com/Daldek/Tuga/commit/f8d81baa920f53b2eea13e48db4d48c263012cc9) |

## Verification

Passing runs of the workflow verify-candidate (REL-6.5):

- <https://github.com/Daldek/Nogat/actions/runs/51939612175>
