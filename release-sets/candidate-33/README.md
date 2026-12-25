# Release set candidate-33

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer but the registry's
outside consumers pins each member at the commit below, by the commit or by
a tag that names it. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`8c431cfa6531c44e5a743b164dc14a6f98954eb4`](https://github.com/Daldek/Kartograf/commit/8c431cfa6531c44e5a743b164dc14a6f98954eb4) |
| Obserwator | [`c85f8f786882cf7dc14eee8337a099498b3c71c4`](https://github.com/Daldek/Obserwator/commit/c85f8f786882cf7dc14eee8337a099498b3c71c4) |
| Hydrolog | [`a4b4253e5dd0481c3a867dfd6325b929ed1d533b`](https://github.com/Daldek/Hydrolog/commit/a4b4253e5dd0481c3a867dfd6325b929ed1d533b) |
| Hydrograf | [`a18b610da1762322047ae9535ddde460bc35608f`](https://github.com/Daldek/Hydrograf/commit/a18b610da1762322047ae9535ddde460bc35608f) |
| Archiwista | [`2d52c528939da8354f0c66c90202f8955d479c26`](https://github.com/Daldek/Archiwista/commit/2d52c528939da8354f0c66c90202f8955d479c26) |
| Statystyk | [`f82613a4b4023d3938a07a717adca8f0e96e244a`](https://github.com/Daldek/Statystyk/commit/f82613a4b4023d3938a07a717adca8f0e96e244a) |
| Meteorolog | [`14e26137b3cafaac4d5c41fcdc446a8a83c3b927`](https://github.com/Daldek/Meteorolog/commit/14e26137b3cafaac4d5c41fcdc446a8a83c3b927) |
| Szkarpawa | [`23a2eec70ca2d88092d506695e1d23740f0c0790`](https://github.com/Daldek/Szkarpawa/commit/23a2eec70ca2d88092d506695e1d23740f0c0790) |
| Tuga | [`4700b11f5179b33f2e338448f2077a20f72fc1aa`](https://github.com/Daldek/Tuga/commit/4700b11f5179b33f2e338448f2077a20f72fc1aa) |

## Verification

Not verified at these commits: no run of the workflow verify-candidate (REL-6.5).
