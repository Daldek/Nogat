# Release set candidate-34

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer but the registry's
outside consumers pins each member at the commit below, by the commit or by
a tag that names it. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`065639d2f437ce3967a6346e38ac8300f57872b7`](https://github.com/Daldek/Kartograf/commit/065639d2f437ce3967a6346e38ac8300f57872b7) |
| Obserwator | [`c0ac77f1e29c550a9a9dba02f9859f5a3fbed256`](https://github.com/Daldek/Obserwator/commit/c0ac77f1e29c550a9a9dba02f9859f5a3fbed256) |
| Hydrolog | [`afc6b14a4039349e5d6519bb024074103ceea07c`](https://github.com/Daldek/Hydrolog/commit/afc6b14a4039349e5d6519bb024074103ceea07c) |
| Hydrograf | [`db1fc87a6b41a3e3b974f76d59c59b11be445726`](https://github.com/Daldek/Hydrograf/commit/db1fc87a6b41a3e3b974f76d59c59b11be445726) |
| Archiwista | [`f4d8fcb4da46f35dcee2231e91dabe7ee64cbaf9`](https://github.com/Daldek/Archiwista/commit/f4d8fcb4da46f35dcee2231e91dabe7ee64cbaf9) |
| Statystyk | [`f073f7cb941d901101d226176ffa2701043115ac`](https://github.com/Daldek/Statystyk/commit/f073f7cb941d901101d226176ffa2701043115ac) |
| Meteorolog | [`97a5f18626f91af40e32cfb1e2c658b35110a406`](https://github.com/Daldek/Meteorolog/commit/97a5f18626f91af40e32cfb1e2c658b35110a406) |
| Szkarpawa | [`a65507d511f56792e59848c5a89aee3cbfcdcec4`](https://github.com/Daldek/Szkarpawa/commit/a65507d511f56792e59848c5a89aee3cbfcdcec4) |
| Tuga | [`4700b11f5179b33f2e338448f2077a20f72fc1aa`](https://github.com/Daldek/Tuga/commit/4700b11f5179b33f2e338448f2077a20f72fc1aa) |

## Verification

Passing runs of the workflow verify-candidate (REL-6.5):

- <https://github.com/Daldek/Nogat/actions/runs/51896901357>
