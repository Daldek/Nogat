# Release set candidate-19

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer pins each member
at the commit below. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`8a343f4656f43feb3135073d1505462e6a08013b`](https://github.com/Daldek/Kartograf/commit/8a343f4656f43feb3135073d1505462e6a08013b) |
| Obserwator | [`9495553485e8f1c4d8530bb1525344f1a811a9d6`](https://github.com/Daldek/Obserwator/commit/9495553485e8f1c4d8530bb1525344f1a811a9d6) |
| Hydrolog | [`fd52b3715bb7f1b08593e97d909a410e4c358c27`](https://github.com/Daldek/Hydrolog/commit/fd52b3715bb7f1b08593e97d909a410e4c358c27) |
| Hydrograf | [`281ae3ef43c6ad8609337cda294c34380c1d0022`](https://github.com/Daldek/Hydrograf/commit/281ae3ef43c6ad8609337cda294c34380c1d0022) |
| Archiwista | [`b830e25baf793525e4abc068454f5115ed3a8029`](https://github.com/Daldek/Archiwista/commit/b830e25baf793525e4abc068454f5115ed3a8029) |

## Verification

Passing runs of the workflow verify-candidate (REL-6.5):

- <https://github.com/Daldek/Nogat/actions/runs/46766136632>
