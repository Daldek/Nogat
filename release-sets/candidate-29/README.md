# Release set candidate-29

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
| Hydrolog | [`00b15bfd7dcb1883ec6e8cab3c06e55794c10cb0`](https://github.com/Daldek/Hydrolog/commit/00b15bfd7dcb1883ec6e8cab3c06e55794c10cb0) |
| Hydrograf | [`2485e1f602cf626ffd2a8ea6383399b8ce8d7a79`](https://github.com/Daldek/Hydrograf/commit/2485e1f602cf626ffd2a8ea6383399b8ce8d7a79) |
| Archiwista | [`e6e42698b9fafedb6697d197d76c432220cb1e46`](https://github.com/Daldek/Archiwista/commit/e6e42698b9fafedb6697d197d76c432220cb1e46) |
| Statystyk | [`5af5d041a0281df53e07a1ad61c41345c9621c41`](https://github.com/Daldek/Statystyk/commit/5af5d041a0281df53e07a1ad61c41345c9621c41) |
| Meteorolog | [`5f6a51110a3e074fa4be583fa704c478c68c014c`](https://github.com/Daldek/Meteorolog/commit/5f6a51110a3e074fa4be583fa704c478c68c014c) |
| Szkarpawa | [`783857e0d5419bad8da8d17c48b12d6de1e98059`](https://github.com/Daldek/Szkarpawa/commit/783857e0d5419bad8da8d17c48b12d6de1e98059) |
| Tuga | [`285d93f3077059b1f0ae81e812105654d8a7106b`](https://github.com/Daldek/Tuga/commit/285d93f3077059b1f0ae81e812105654d8a7106b) |

## Verification

Not verified at these commits: no run of the workflow verify-candidate (REL-6.5).
