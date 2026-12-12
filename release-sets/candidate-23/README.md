# Release set candidate-23

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer pins each member
at the commit below. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`6445d9b171ecafe38c7ed0d68942692dd01447b3`](https://github.com/Daldek/Kartograf/commit/6445d9b171ecafe38c7ed0d68942692dd01447b3) |
| Obserwator | [`797e79688b95bc84a4a88636058207eecc880082`](https://github.com/Daldek/Obserwator/commit/797e79688b95bc84a4a88636058207eecc880082) |
| Hydrolog | [`d4a6cee4f24b7fd563802372334480a693aa0136`](https://github.com/Daldek/Hydrolog/commit/d4a6cee4f24b7fd563802372334480a693aa0136) |
| Hydrograf | [`500788dc4d6960e5d6e44ea30b0957ac688c2c5d`](https://github.com/Daldek/Hydrograf/commit/500788dc4d6960e5d6e44ea30b0957ac688c2c5d) |
| Archiwista | [`4e5605f00a93841f02e312d0467d701b6e8886d0`](https://github.com/Daldek/Archiwista/commit/4e5605f00a93841f02e312d0467d701b6e8886d0) |
| Statystyk | [`2a76a29702fb500f75f233180b47c352731d574a`](https://github.com/Daldek/Statystyk/commit/2a76a29702fb500f75f233180b47c352731d574a) |
| Meteorolog | [`7c7b22cdb18043c8467741861b57f019b000460f`](https://github.com/Daldek/Meteorolog/commit/7c7b22cdb18043c8467741861b57f019b000460f) |
| Szkarpawa | [`09a27adc32558123b83ad524c7767f65d1e9da7a`](https://github.com/Daldek/Szkarpawa/commit/09a27adc32558123b83ad524c7767f65d1e9da7a) |

## Verification

Passing runs of the workflow verify-candidate (REL-6.5):

- <https://github.com/Daldek/Nogat/actions/runs/48862989013>
