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
| Obserwator | [`eb203c486827d091cdb78e3d26b6e2bdda337095`](https://github.com/Daldek/Obserwator/commit/eb203c486827d091cdb78e3d26b6e2bdda337095) |
| Hydrolog | [`e0078694e6521f7f2c633438b5e026bfd0f609fa`](https://github.com/Daldek/Hydrolog/commit/e0078694e6521f7f2c633438b5e026bfd0f609fa) |
| Hydrograf | [`faa100ca8bc6019b1211f3b8c7b87866190488b4`](https://github.com/Daldek/Hydrograf/commit/faa100ca8bc6019b1211f3b8c7b87866190488b4) |
| Archiwista | [`7f12d6cd10ff31bd435a1d5899137052f308e3ce`](https://github.com/Daldek/Archiwista/commit/7f12d6cd10ff31bd435a1d5899137052f308e3ce) |
| Statystyk | [`7620d189d710dcd753f64276c7d59441485a8390`](https://github.com/Daldek/Statystyk/commit/7620d189d710dcd753f64276c7d59441485a8390) |
| Meteorolog | [`388a483aad491e01278fc619476fa45a70eb8fcc`](https://github.com/Daldek/Meteorolog/commit/388a483aad491e01278fc619476fa45a70eb8fcc) |
| Szkarpawa | [`5e2164657c1ac20a89b63f6492fb549c8d39eee2`](https://github.com/Daldek/Szkarpawa/commit/5e2164657c1ac20a89b63f6492fb549c8d39eee2) |
| Tuga | [`4d2c2495a1162ca9a6f872e3e32ad033b0ac9b35`](https://github.com/Daldek/Tuga/commit/4d2c2495a1162ca9a6f872e3e32ad033b0ac9b35) |

## Verification

Passing runs of the workflow verify-candidate (REL-6.5):

- <https://github.com/Daldek/Nogat/actions/runs/52075000764>
