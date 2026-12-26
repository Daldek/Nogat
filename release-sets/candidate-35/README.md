# Release set candidate-35

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer but the registry's
outside consumers pins each member at the commit below, by the commit or by
a tag that names it. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`41ea7df7b1c6113f4eda347bb14d80eee93f205c`](https://github.com/Daldek/Kartograf/commit/41ea7df7b1c6113f4eda347bb14d80eee93f205c) |
| Obserwator | [`b27e5380f5322f07a41ed2cdcb999b73a914ab0f`](https://github.com/Daldek/Obserwator/commit/b27e5380f5322f07a41ed2cdcb999b73a914ab0f) |
| Hydrolog | [`e4fc77cc8c211c066b6aafb702a08da9471860f0`](https://github.com/Daldek/Hydrolog/commit/e4fc77cc8c211c066b6aafb702a08da9471860f0) |
| Hydrograf | [`58c6e8e181eec92efcf0aa4e244a289472d157c5`](https://github.com/Daldek/Hydrograf/commit/58c6e8e181eec92efcf0aa4e244a289472d157c5) |
| Archiwista | [`7ecf42b6370b81bf84813d0047465ce5f4f0a912`](https://github.com/Daldek/Archiwista/commit/7ecf42b6370b81bf84813d0047465ce5f4f0a912) |
| Statystyk | [`0c07dcbe6783be5d1eabec8dfe28e23f2035f19d`](https://github.com/Daldek/Statystyk/commit/0c07dcbe6783be5d1eabec8dfe28e23f2035f19d) |
| Meteorolog | [`16c80818d266556aea6b88ce7553edc36d94605e`](https://github.com/Daldek/Meteorolog/commit/16c80818d266556aea6b88ce7553edc36d94605e) |
| Szkarpawa | [`a337ce103c8f8646e68803cb2b5cca0c9ce4eb56`](https://github.com/Daldek/Szkarpawa/commit/a337ce103c8f8646e68803cb2b5cca0c9ce4eb56) |
| Tuga | [`f8d81baa920f53b2eea13e48db4d48c263012cc9`](https://github.com/Daldek/Tuga/commit/f8d81baa920f53b2eea13e48db4d48c263012cc9) |

## Verification

Not verified at these commits: no run of the workflow verify-candidate (REL-6.5).
