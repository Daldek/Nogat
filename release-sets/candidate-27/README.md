# Release set candidate-27

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer but the registry's
outside consumers pins each member at the commit below, by the commit or by
a tag that names it. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`abc38713f6ae78cfc4c783f1a7419357f86cee93`](https://github.com/Daldek/Kartograf/commit/abc38713f6ae78cfc4c783f1a7419357f86cee93) |
| Obserwator | [`bcdac70fa73ad7a7741ba46c1a51e518ce220b35`](https://github.com/Daldek/Obserwator/commit/bcdac70fa73ad7a7741ba46c1a51e518ce220b35) |
| Hydrolog | [`55d02edcc4aaba8b1d2167b9c865cac87e8c2ec7`](https://github.com/Daldek/Hydrolog/commit/55d02edcc4aaba8b1d2167b9c865cac87e8c2ec7) |
| Hydrograf | [`d894d1814467e3ee4fbd3701cf105d497124b18e`](https://github.com/Daldek/Hydrograf/commit/d894d1814467e3ee4fbd3701cf105d497124b18e) |
| Archiwista | [`4526d93a05bdd43bcd236d10f2b1b1854ee1b691`](https://github.com/Daldek/Archiwista/commit/4526d93a05bdd43bcd236d10f2b1b1854ee1b691) |
| Statystyk | [`93aea6ff6ec55f9f7a4955627ed2f912661abcca`](https://github.com/Daldek/Statystyk/commit/93aea6ff6ec55f9f7a4955627ed2f912661abcca) |
| Meteorolog | [`c34d33e48922b4e3f38d230faeade1379808caf6`](https://github.com/Daldek/Meteorolog/commit/c34d33e48922b4e3f38d230faeade1379808caf6) |
| Szkarpawa | [`230551e4a5366ed9f7cde5e0cad6f114cb932e06`](https://github.com/Daldek/Szkarpawa/commit/230551e4a5366ed9f7cde5e0cad6f114cb932e06) |

## Verification

Passing runs of the workflow verify-candidate (REL-6.5):

- <https://github.com/Daldek/Nogat/actions/runs/51336617418>
