# Release set candidate-26

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer but the registry's
outside consumers pins each member at the commit below, by the commit or by
a tag that names it. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`074840d78da4fbce118d9e4404be1b9050dd50dd`](https://github.com/Daldek/Kartograf/commit/074840d78da4fbce118d9e4404be1b9050dd50dd) |
| Obserwator | [`fca440961a8b74733d2bb25d898a01fb9919041a`](https://github.com/Daldek/Obserwator/commit/fca440961a8b74733d2bb25d898a01fb9919041a) |
| Hydrolog | [`fedc89dbc5365a11224c24c86b22a70c8b6663a2`](https://github.com/Daldek/Hydrolog/commit/fedc89dbc5365a11224c24c86b22a70c8b6663a2) |
| Hydrograf | [`756dab23977905dcfa66e6500155a61c70fa8953`](https://github.com/Daldek/Hydrograf/commit/756dab23977905dcfa66e6500155a61c70fa8953) |
| Archiwista | [`144895b3f11000b87ea9c83e1d62bb6fd12863ac`](https://github.com/Daldek/Archiwista/commit/144895b3f11000b87ea9c83e1d62bb6fd12863ac) |
| Statystyk | [`7d040f0d1b0f0df7e416aa57086d052c59554be1`](https://github.com/Daldek/Statystyk/commit/7d040f0d1b0f0df7e416aa57086d052c59554be1) |
| Meteorolog | [`ed0f1a65fffac1176e084786209c6dd9e0a99b18`](https://github.com/Daldek/Meteorolog/commit/ed0f1a65fffac1176e084786209c6dd9e0a99b18) |
| Szkarpawa | [`f6b18dcd70eae60981bcce35a0731cca7feece83`](https://github.com/Daldek/Szkarpawa/commit/f6b18dcd70eae60981bcce35a0731cca7feece83) |

## Verification

Passing runs of the workflow verify-candidate (REL-6.5):

- <https://github.com/Daldek/Nogat/actions/runs/50248662599>
