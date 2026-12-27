# Release set candidate-36

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer but the registry's
outside consumers pins each member at the commit below, by the commit or by
a tag that names it. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`d5914eb0dca3ab7b90f9e1318774f7e8af2d5cf9`](https://github.com/Daldek/Kartograf/commit/d5914eb0dca3ab7b90f9e1318774f7e8af2d5cf9) |
| Obserwator | [`05cb80ac424b52a7667afb0e46357a81edcba47a`](https://github.com/Daldek/Obserwator/commit/05cb80ac424b52a7667afb0e46357a81edcba47a) |
| Hydrolog | [`6d3d0453c2ed33e14ddc7211e8fadc293941e3e5`](https://github.com/Daldek/Hydrolog/commit/6d3d0453c2ed33e14ddc7211e8fadc293941e3e5) |
| Hydrograf | [`cbe48c5834e7019b3e83d8c6b01f4a56e07face1`](https://github.com/Daldek/Hydrograf/commit/cbe48c5834e7019b3e83d8c6b01f4a56e07face1) |
| Archiwista | [`0b4e02090bc8b1c419210bf0ab099590d9fd8f78`](https://github.com/Daldek/Archiwista/commit/0b4e02090bc8b1c419210bf0ab099590d9fd8f78) |
| Statystyk | [`7620d189d710dcd753f64276c7d59441485a8390`](https://github.com/Daldek/Statystyk/commit/7620d189d710dcd753f64276c7d59441485a8390) |
| Meteorolog | [`388a483aad491e01278fc619476fa45a70eb8fcc`](https://github.com/Daldek/Meteorolog/commit/388a483aad491e01278fc619476fa45a70eb8fcc) |
| Szkarpawa | [`5e2164657c1ac20a89b63f6492fb549c8d39eee2`](https://github.com/Daldek/Szkarpawa/commit/5e2164657c1ac20a89b63f6492fb549c8d39eee2) |
| Tuga | [`4d2c2495a1162ca9a6f872e3e32ad033b0ac9b35`](https://github.com/Daldek/Tuga/commit/4d2c2495a1162ca9a6f872e3e32ad033b0ac9b35) |

## Verification

Not verified at these commits: no run of the workflow verify-candidate (REL-6.5).
