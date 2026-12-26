# Release set candidate-36

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer but the registry's
outside consumers pins each member at the commit below, by the commit or by
a tag that names it. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`ae4bc707268e7862ac70f5577101b991c9a02367`](https://github.com/Daldek/Kartograf/commit/ae4bc707268e7862ac70f5577101b991c9a02367) |
| Obserwator | [`7c44fca56e074766081d04ceac73a15fc0729a1b`](https://github.com/Daldek/Obserwator/commit/7c44fca56e074766081d04ceac73a15fc0729a1b) |
| Hydrolog | [`8da12d9b27df25d1fc46ecb6b78aa7a1a39445bc`](https://github.com/Daldek/Hydrolog/commit/8da12d9b27df25d1fc46ecb6b78aa7a1a39445bc) |
| Hydrograf | [`52fe4b169459243267d4316e12edd49547bb4cdf`](https://github.com/Daldek/Hydrograf/commit/52fe4b169459243267d4316e12edd49547bb4cdf) |
| Archiwista | [`569cde12cd4d33873551341f528d13768886dcb8`](https://github.com/Daldek/Archiwista/commit/569cde12cd4d33873551341f528d13768886dcb8) |
| Statystyk | [`8ae95fc46ae883aa16eea352344699c5bd6200e3`](https://github.com/Daldek/Statystyk/commit/8ae95fc46ae883aa16eea352344699c5bd6200e3) |
| Meteorolog | [`819cd894b3c534e8da522c787283c34d969aef87`](https://github.com/Daldek/Meteorolog/commit/819cd894b3c534e8da522c787283c34d969aef87) |
| Szkarpawa | [`f51760df81902b0b04323cb828467aa0f0a1c38a`](https://github.com/Daldek/Szkarpawa/commit/f51760df81902b0b04323cb828467aa0f0a1c38a) |
| Tuga | [`f8d81baa920f53b2eea13e48db4d48c263012cc9`](https://github.com/Daldek/Tuga/commit/f8d81baa920f53b2eea13e48db4d48c263012cc9) |

## Verification

Not verified at these commits: no run of the workflow verify-candidate (REL-6.5).
