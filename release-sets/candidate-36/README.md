# Release set candidate-36

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer but the registry's
outside consumers pins each member at the commit below, by the commit or by
a tag that names it. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`22178d0a83f2966b72df0cdc1a2baac130e62853`](https://github.com/Daldek/Kartograf/commit/22178d0a83f2966b72df0cdc1a2baac130e62853) |
| Obserwator | [`1f467c00741959a02a372cbe2223f5324a1a21ad`](https://github.com/Daldek/Obserwator/commit/1f467c00741959a02a372cbe2223f5324a1a21ad) |
| Hydrolog | [`c2c463d035ff08e09a0d54d0966ac12594ffef2d`](https://github.com/Daldek/Hydrolog/commit/c2c463d035ff08e09a0d54d0966ac12594ffef2d) |
| Hydrograf | [`04490f285c1a3f69b80ce3e76c61f65d53756b6c`](https://github.com/Daldek/Hydrograf/commit/04490f285c1a3f69b80ce3e76c61f65d53756b6c) |
| Archiwista | [`38abb44f3c713a5548e7bc788527d4e2bea8848f`](https://github.com/Daldek/Archiwista/commit/38abb44f3c713a5548e7bc788527d4e2bea8848f) |
| Statystyk | [`3b4f5b220fe7feee4fd8da0c44d7e4dcf844051f`](https://github.com/Daldek/Statystyk/commit/3b4f5b220fe7feee4fd8da0c44d7e4dcf844051f) |
| Meteorolog | [`b3a0fc18c762f45f6bf42d399fa7ddd77fd54034`](https://github.com/Daldek/Meteorolog/commit/b3a0fc18c762f45f6bf42d399fa7ddd77fd54034) |
| Szkarpawa | [`4e5a1aefe572145afd8430852faceef558b0201f`](https://github.com/Daldek/Szkarpawa/commit/4e5a1aefe572145afd8430852faceef558b0201f) |
| Tuga | [`4d2c2495a1162ca9a6f872e3e32ad033b0ac9b35`](https://github.com/Daldek/Tuga/commit/4d2c2495a1162ca9a6f872e3e32ad033b0ac9b35) |

## Verification

Passing runs of the workflow verify-candidate (REL-6.5):

- <https://github.com/Daldek/Nogat/actions/runs/52155561157>
