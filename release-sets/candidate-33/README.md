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
| Hydrolog | [`2eeb9f2f3debce0848c4f78a380b12cc78e15372`](https://github.com/Daldek/Hydrolog/commit/2eeb9f2f3debce0848c4f78a380b12cc78e15372) |
| Hydrograf | [`51643007d74d6431d7e6e833178e8d79fd152c55`](https://github.com/Daldek/Hydrograf/commit/51643007d74d6431d7e6e833178e8d79fd152c55) |
| Archiwista | [`4d30d2d7f62789eb5ddd624f9bb8a64b861d0aa4`](https://github.com/Daldek/Archiwista/commit/4d30d2d7f62789eb5ddd624f9bb8a64b861d0aa4) |
| Statystyk | [`ad1e7af83fd34bb855e90607a6bddeca3b67bb20`](https://github.com/Daldek/Statystyk/commit/ad1e7af83fd34bb855e90607a6bddeca3b67bb20) |
| Meteorolog | [`22543e0f160152e72c87ba8e8c3832e8a3a0bd49`](https://github.com/Daldek/Meteorolog/commit/22543e0f160152e72c87ba8e8c3832e8a3a0bd49) |
| Szkarpawa | [`23a2eec70ca2d88092d506695e1d23740f0c0790`](https://github.com/Daldek/Szkarpawa/commit/23a2eec70ca2d88092d506695e1d23740f0c0790) |
| Tuga | [`4700b11f5179b33f2e338448f2077a20f72fc1aa`](https://github.com/Daldek/Tuga/commit/4700b11f5179b33f2e338448f2077a20f72fc1aa) |

## Verification

Not verified at these commits: no run of the workflow verify-candidate (REL-6.5).
