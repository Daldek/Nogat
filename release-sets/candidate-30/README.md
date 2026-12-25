# Release set candidate-30

<!-- Generated from members.toml by `uv run scripts/ecosystem.py set readme`; do not edit. -->

A candidate, not yet released (REL-6.4): every consumer but the registry's
outside consumers pins each member at the commit below, by the commit or by
a tag that names it. `uv run scripts/ecosystem.py set check` compares the
consumers' pins with it, `set apply --project <P>` writes them into a
consumer and `set bump <P>` moves a member.

| Member | Commit |
|---|---|
| Kartograf | [`171b63020fbf20711d7a092aa56278fb876b3a73`](https://github.com/Daldek/Kartograf/commit/171b63020fbf20711d7a092aa56278fb876b3a73) |
| Obserwator | [`eaec9b63975076f17285c8439ca41d7090a650b9`](https://github.com/Daldek/Obserwator/commit/eaec9b63975076f17285c8439ca41d7090a650b9) |
| Hydrolog | [`914925cb08734469e9851692679297755671de36`](https://github.com/Daldek/Hydrolog/commit/914925cb08734469e9851692679297755671de36) |
| Hydrograf | [`6d04d93e30b61b4167e01f84dc3f16261bf21c72`](https://github.com/Daldek/Hydrograf/commit/6d04d93e30b61b4167e01f84dc3f16261bf21c72) |
| Archiwista | [`6058e594259ed257409bed4fdc52e1d25360b335`](https://github.com/Daldek/Archiwista/commit/6058e594259ed257409bed4fdc52e1d25360b335) |
| Statystyk | [`9b52f2715e34d65fa234ab71537b69249e53d4e5`](https://github.com/Daldek/Statystyk/commit/9b52f2715e34d65fa234ab71537b69249e53d4e5) |
| Meteorolog | [`39ebf9bba1c67770285d542052669a2e1dc5679b`](https://github.com/Daldek/Meteorolog/commit/39ebf9bba1c67770285d542052669a2e1dc5679b) |
| Szkarpawa | [`fa76ffa14e5f19eeb498f7acde8191e2740a7c0c`](https://github.com/Daldek/Szkarpawa/commit/fa76ffa14e5f19eeb498f7acde8191e2740a7c0c) |
| Tuga | [`4700b11f5179b33f2e338448f2077a20f72fc1aa`](https://github.com/Daldek/Tuga/commit/4700b11f5179b33f2e338448f2077a20f72fc1aa) |

## Verification

Passing runs of the workflow verify-candidate (REL-6.5):

- <https://github.com/Daldek/Nogat/actions/runs/51704970524>
