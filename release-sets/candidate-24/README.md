# Release set candidate-24

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer pins each member
at the commit below. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`6445d9b171ecafe38c7ed0d68942692dd01447b3`](https://github.com/Daldek/Kartograf/commit/6445d9b171ecafe38c7ed0d68942692dd01447b3) |
| Obserwator | [`efda7db6ca3ce5029ddbebc7360d6e7286ab5427`](https://github.com/Daldek/Obserwator/commit/efda7db6ca3ce5029ddbebc7360d6e7286ab5427) |
| Hydrolog | [`d4a6cee4f24b7fd563802372334480a693aa0136`](https://github.com/Daldek/Hydrolog/commit/d4a6cee4f24b7fd563802372334480a693aa0136) |
| Hydrograf | [`3befaf540f21ec7ba608779dca4f77f5086b1933`](https://github.com/Daldek/Hydrograf/commit/3befaf540f21ec7ba608779dca4f77f5086b1933) |
| Archiwista | [`1fe8106e5809c42e74cc65f40ddb8858a7f656ce`](https://github.com/Daldek/Archiwista/commit/1fe8106e5809c42e74cc65f40ddb8858a7f656ce) |
| Statystyk | [`2a76a29702fb500f75f233180b47c352731d574a`](https://github.com/Daldek/Statystyk/commit/2a76a29702fb500f75f233180b47c352731d574a) |
| Meteorolog | [`7c7b22cdb18043c8467741861b57f019b000460f`](https://github.com/Daldek/Meteorolog/commit/7c7b22cdb18043c8467741861b57f019b000460f) |
| Szkarpawa | [`09a27adc32558123b83ad524c7767f65d1e9da7a`](https://github.com/Daldek/Szkarpawa/commit/09a27adc32558123b83ad524c7767f65d1e9da7a) |

## Verification

Passing runs of the workflow verify-candidate (REL-6.5):

- <https://github.com/Daldek/Nogat/actions/runs/49056540145>
