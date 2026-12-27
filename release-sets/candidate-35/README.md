# Release set candidate-35

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer but the registry's
outside consumers pins each member at the commit below, by the commit or by
a tag that names it. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`f1a68015fd582610afbef44f53658d4e94ff139d`](https://github.com/Daldek/Kartograf/commit/f1a68015fd582610afbef44f53658d4e94ff139d) |
| Obserwator | [`7c076c21ba93a1c6feab248d36c2ad5ec880dc3d`](https://github.com/Daldek/Obserwator/commit/7c076c21ba93a1c6feab248d36c2ad5ec880dc3d) |
| Hydrolog | [`96b25514af6559fc1d086ac9389399d2bfe56813`](https://github.com/Daldek/Hydrolog/commit/96b25514af6559fc1d086ac9389399d2bfe56813) |
| Hydrograf | [`d655911d53b51a440a114ee29eca1f81c62c5b83`](https://github.com/Daldek/Hydrograf/commit/d655911d53b51a440a114ee29eca1f81c62c5b83) |
| Archiwista | [`9a2e5053cdb8032d7943d7b6e33f01b1ca53b56f`](https://github.com/Daldek/Archiwista/commit/9a2e5053cdb8032d7943d7b6e33f01b1ca53b56f) |
| Statystyk | [`b905afbc3c5d644a251f701db0234d5cdb6013f6`](https://github.com/Daldek/Statystyk/commit/b905afbc3c5d644a251f701db0234d5cdb6013f6) |
| Meteorolog | [`9cd9b076526b6a20b8d1ea1394164898ece58bf6`](https://github.com/Daldek/Meteorolog/commit/9cd9b076526b6a20b8d1ea1394164898ece58bf6) |
| Szkarpawa | [`911a7395823f795e139da57fa258163a314b3cf6`](https://github.com/Daldek/Szkarpawa/commit/911a7395823f795e139da57fa258163a314b3cf6) |
| Tuga | [`4700b11f5179b33f2e338448f2077a20f72fc1aa`](https://github.com/Daldek/Tuga/commit/4700b11f5179b33f2e338448f2077a20f72fc1aa) |

## Verification

Passing runs of the workflow verify-candidate (REL-6.5):

- <https://github.com/Daldek/Nogat/actions/runs/52031790458>
