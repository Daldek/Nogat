# Release set candidate-35

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer but the registry's
outside consumers pins each member at the commit below, by the commit or by
a tag that names it. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`3d7416801c1735ab134700238e519c340ffaad5c`](https://github.com/Daldek/Kartograf/commit/3d7416801c1735ab134700238e519c340ffaad5c) |
| Obserwator | [`f393b861af735e759e1e29764abf02f36567fdad`](https://github.com/Daldek/Obserwator/commit/f393b861af735e759e1e29764abf02f36567fdad) |
| Hydrolog | [`aaeb013ad1e27cb024d92a2561d053fb5f6fa8de`](https://github.com/Daldek/Hydrolog/commit/aaeb013ad1e27cb024d92a2561d053fb5f6fa8de) |
| Hydrograf | [`4d69fdfd1625e301e8d26111d9d2c8da0b9f4659`](https://github.com/Daldek/Hydrograf/commit/4d69fdfd1625e301e8d26111d9d2c8da0b9f4659) |
| Archiwista | [`32184797a0b873b6207168d514cd06bb6b1dd5b9`](https://github.com/Daldek/Archiwista/commit/32184797a0b873b6207168d514cd06bb6b1dd5b9) |
| Statystyk | [`4257a1b75659b843e87e74ae94aebac1b5a8105b`](https://github.com/Daldek/Statystyk/commit/4257a1b75659b843e87e74ae94aebac1b5a8105b) |
| Meteorolog | [`dbb04a30dd586a156d7108dbc76d9c1df1128909`](https://github.com/Daldek/Meteorolog/commit/dbb04a30dd586a156d7108dbc76d9c1df1128909) |
| Szkarpawa | [`db0e403a610294009e36273eed0cbb97bc0ebcda`](https://github.com/Daldek/Szkarpawa/commit/db0e403a610294009e36273eed0cbb97bc0ebcda) |
| Tuga | [`f8d81baa920f53b2eea13e48db4d48c263012cc9`](https://github.com/Daldek/Tuga/commit/f8d81baa920f53b2eea13e48db4d48c263012cc9) |

## Verification

Not verified at these commits: no run of the workflow verify-candidate (REL-6.5).
