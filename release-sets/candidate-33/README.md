# Release set candidate-33

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer but the registry's
outside consumers pins each member at the commit below, by the commit or by
a tag that names it. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`094d1119377d8fb1773976ef01f776647cf4b28f`](https://github.com/Daldek/Kartograf/commit/094d1119377d8fb1773976ef01f776647cf4b28f) |
| Obserwator | [`045aa23cd7a8b45123e4cb2123d70dddb99d267c`](https://github.com/Daldek/Obserwator/commit/045aa23cd7a8b45123e4cb2123d70dddb99d267c) |
| Hydrolog | [`8b06f1bd7c73e7545b0a25dc342dd29a35cba6f4`](https://github.com/Daldek/Hydrolog/commit/8b06f1bd7c73e7545b0a25dc342dd29a35cba6f4) |
| Hydrograf | [`e9bddaa142fbfe8fda3fd3cdb46cb8a1ed34cfe8`](https://github.com/Daldek/Hydrograf/commit/e9bddaa142fbfe8fda3fd3cdb46cb8a1ed34cfe8) |
| Archiwista | [`4d30d2d7f62789eb5ddd624f9bb8a64b861d0aa4`](https://github.com/Daldek/Archiwista/commit/4d30d2d7f62789eb5ddd624f9bb8a64b861d0aa4) |
| Statystyk | [`f82613a4b4023d3938a07a717adca8f0e96e244a`](https://github.com/Daldek/Statystyk/commit/f82613a4b4023d3938a07a717adca8f0e96e244a) |
| Meteorolog | [`14e26137b3cafaac4d5c41fcdc446a8a83c3b927`](https://github.com/Daldek/Meteorolog/commit/14e26137b3cafaac4d5c41fcdc446a8a83c3b927) |
| Szkarpawa | [`23a2eec70ca2d88092d506695e1d23740f0c0790`](https://github.com/Daldek/Szkarpawa/commit/23a2eec70ca2d88092d506695e1d23740f0c0790) |
| Tuga | [`4700b11f5179b33f2e338448f2077a20f72fc1aa`](https://github.com/Daldek/Tuga/commit/4700b11f5179b33f2e338448f2077a20f72fc1aa) |

## Verification

Not verified at these commits: no run of the workflow verify-candidate (REL-6.5).
