# Release set candidate-29

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer but the registry's
outside consumers pins each member at the commit below, by the commit or by
a tag that names it. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`b965b8e761a6fe40993d615c7a2a1f39d03705e1`](https://github.com/Daldek/Kartograf/commit/b965b8e761a6fe40993d615c7a2a1f39d03705e1) |
| Obserwator | [`0dfbf0efe83d5b786eb585b483a2e62ab27c8903`](https://github.com/Daldek/Obserwator/commit/0dfbf0efe83d5b786eb585b483a2e62ab27c8903) |
| Hydrolog | [`47ad935756cd74dec14c41d557e046c39c2b2112`](https://github.com/Daldek/Hydrolog/commit/47ad935756cd74dec14c41d557e046c39c2b2112) |
| Hydrograf | [`180f76db84a261e06e8a8fd0755204c87207c658`](https://github.com/Daldek/Hydrograf/commit/180f76db84a261e06e8a8fd0755204c87207c658) |
| Archiwista | [`e6e42698b9fafedb6697d197d76c432220cb1e46`](https://github.com/Daldek/Archiwista/commit/e6e42698b9fafedb6697d197d76c432220cb1e46) |
| Statystyk | [`b10d3b33f1651366e8c82f8f8726dde3944b0377`](https://github.com/Daldek/Statystyk/commit/b10d3b33f1651366e8c82f8f8726dde3944b0377) |
| Meteorolog | [`e625b8966d5846fa5d7beb1c4046f9f14012b371`](https://github.com/Daldek/Meteorolog/commit/e625b8966d5846fa5d7beb1c4046f9f14012b371) |
| Szkarpawa | [`bd5552bba8dbd21abbf0c119f75377147864fb91`](https://github.com/Daldek/Szkarpawa/commit/bd5552bba8dbd21abbf0c119f75377147864fb91) |
| Tuga | [`a79cb409e767606b1e65252dd1103fbc8c8a3433`](https://github.com/Daldek/Tuga/commit/a79cb409e767606b1e65252dd1103fbc8c8a3433) |

## Verification

Not verified at these commits: no run of the workflow verify-candidate (REL-6.5).
