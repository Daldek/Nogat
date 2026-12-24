# Release set candidate-28

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer but the registry's
outside consumers pins each member at the commit below, by the commit or by
a tag that names it. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`cc957650fc8b332aa896b2ad0f19ca70e32d5399`](https://github.com/Daldek/Kartograf/commit/cc957650fc8b332aa896b2ad0f19ca70e32d5399) |
| Obserwator | [`7fc6c89085236b4ccd6ac4d3716e2f9c1726280f`](https://github.com/Daldek/Obserwator/commit/7fc6c89085236b4ccd6ac4d3716e2f9c1726280f) |
| Hydrolog | [`df37f7f8d7a1198c717df0d684c4519aac2fc756`](https://github.com/Daldek/Hydrolog/commit/df37f7f8d7a1198c717df0d684c4519aac2fc756) |
| Hydrograf | [`493f3b6c953f377d159aed0b9913e13ac2a2ce9d`](https://github.com/Daldek/Hydrograf/commit/493f3b6c953f377d159aed0b9913e13ac2a2ce9d) |
| Archiwista | [`e6e42698b9fafedb6697d197d76c432220cb1e46`](https://github.com/Daldek/Archiwista/commit/e6e42698b9fafedb6697d197d76c432220cb1e46) |
| Statystyk | [`bb1d869f8fc37d7f4182baff52afdedc79eb40d3`](https://github.com/Daldek/Statystyk/commit/bb1d869f8fc37d7f4182baff52afdedc79eb40d3) |
| Meteorolog | [`2d48e095752a8bcb8a5dbf35e18c4c36f87787e5`](https://github.com/Daldek/Meteorolog/commit/2d48e095752a8bcb8a5dbf35e18c4c36f87787e5) |
| Szkarpawa | [`15139cbcf1652df40d0bd10ae85031b0d9d0c571`](https://github.com/Daldek/Szkarpawa/commit/15139cbcf1652df40d0bd10ae85031b0d9d0c571) |

## Verification

Passing runs of the workflow verify-candidate (REL-6.5):

- <https://github.com/Daldek/Nogat/actions/runs/51474385040>
