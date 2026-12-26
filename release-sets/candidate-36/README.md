# Release set candidate-36

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer but the registry's
outside consumers pins each member at the commit below, by the commit or by
a tag that names it. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`4281d2e66ab7485e1c28b8670950cc3b3f13c3bc`](https://github.com/Daldek/Kartograf/commit/4281d2e66ab7485e1c28b8670950cc3b3f13c3bc) |
| Obserwator | [`e01fb1eb3753f2992d5f42b4f1fa872fa7888f0b`](https://github.com/Daldek/Obserwator/commit/e01fb1eb3753f2992d5f42b4f1fa872fa7888f0b) |
| Hydrolog | [`fc53a7f97fb47d8886b82c62c9b3af446f19002b`](https://github.com/Daldek/Hydrolog/commit/fc53a7f97fb47d8886b82c62c9b3af446f19002b) |
| Hydrograf | [`49dc681a03433d3254941e1b695e8dca46739f2e`](https://github.com/Daldek/Hydrograf/commit/49dc681a03433d3254941e1b695e8dca46739f2e) |
| Archiwista | [`cdcbe0a5dd7adc739b0a27fc4d8611e8e505b257`](https://github.com/Daldek/Archiwista/commit/cdcbe0a5dd7adc739b0a27fc4d8611e8e505b257) |
| Statystyk | [`7620d189d710dcd753f64276c7d59441485a8390`](https://github.com/Daldek/Statystyk/commit/7620d189d710dcd753f64276c7d59441485a8390) |
| Meteorolog | [`388a483aad491e01278fc619476fa45a70eb8fcc`](https://github.com/Daldek/Meteorolog/commit/388a483aad491e01278fc619476fa45a70eb8fcc) |
| Szkarpawa | [`5e2164657c1ac20a89b63f6492fb549c8d39eee2`](https://github.com/Daldek/Szkarpawa/commit/5e2164657c1ac20a89b63f6492fb549c8d39eee2) |
| Tuga | [`4d2c2495a1162ca9a6f872e3e32ad033b0ac9b35`](https://github.com/Daldek/Tuga/commit/4d2c2495a1162ca9a6f872e3e32ad033b0ac9b35) |

## Verification

Not verified at these commits: no run of the workflow verify-candidate (REL-6.5).
