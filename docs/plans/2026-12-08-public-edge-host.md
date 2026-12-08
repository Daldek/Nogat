# Plan: an old laptop as the only host the internet reaches

Status: Proposed (questions 1 to 3 open).

Requirements: DEV-18 (secrets and confinement), DEV-17.6 (long jobs), the Nogat install contract (rule 10, units), Obserwator ADR-025 (instance) and its deployment notes.

## The author's request (2026-12-08)

„Co do Acera - widze to tak, ze to on jest punktem wystawionyn na swiat. Jakos mam watpliwosci co do udostepniania mojego prywatnego komputera z moimi danymi, a Acera mi nie szkoda, bo nic wiecej na nim nie bedzie. Mysle, ze to powinno byc tak: GUI i podstawowe operacje na Acerze, cala analiza, pobieranie danych zostaje na tej maszynie.” Then: „Archiwista moze zostac tam gdzie jest, dostep do niego i tak jest zablokowany dla innych. Acer ma 200 gb miejsca na dysku.”

## Facts (2026-12-08)

- **The private host** (today's only host): i5-6400, 15 GB RAM, Debian 13; it runs every job, every server and `cloudflared` (a token-based tunnel; its ingress is set in Cloudflare's dashboard). Public names: `obserwator-test` (Obserwator's GUI, 127.0.0.1:8060), `hydrolog-test` (Hydrolog's GUI, :8070), `hydrograf-test` and `hydrograf-hydroni` (Hydrograf, Docker, :8080), `archiwista-test` (Archiwista, :8090, behind an access rule). Obserwator's REST API (:8001) has no public name. Samba listens on every interface (139, 445); Tailscale runs.
- **The edge host:** Acer Aspire V3-571G (2012, a dual-core Core i5/i7 of the third generation [INFERENCE]), 4 GB RAM, a 200 GB disk, nothing else on it.
- **Memory of the servers** (resident, 2026-12-08 evening): Obserwator's GUI about 330 MB, its REST API about 40 MB after a restart, Hydrolog's GUI about 13 MB at rest, Archiwista about 900 MB, Hydrograf's PostGIS about 150 MB plus its API.
- **Sizes:** Obserwator's data root 19 GB in 876,000 files (it grows with Sweden and Finland); Kartograf's store 26 GB (on the NAS).

## Decisions

| ID | Decision |
|---|---|
| E1 | **The edge serves; the private host computes.** The edge runs Obserwator's GUI and REST API, Hydrolog's GUI and the public end of the tunnel. Every download, build, analysis, backup, agent and release stays on the private host. Archiwista stays on the private host (the author: its access is blocked for others). |
| E2 | **One direction.** Only the private host opens connections to the edge: it pushes the data root after each job that changes it (rsync over SSH; on the edge a key limited to one directory, `rrsync`, no shell) and pulls what the edge's users write (Obserwator's `stats.jsonl`, `feedback.jsonl`, logs) the same way. The edge holds no key, password or token of the private host, the NAS or the stores. |
| E3 | **A read-only copy.** The edge's Obserwator reads its own copy of the data root (no raw root). The store only adds versions, so each push carries the new files only; `rsync --delay-updates` puts them in place at the end, so a server reading during a push sees the old versions until then [INFERENCE: how a reader picks a slot's current version during a push is checked in A2]. The copy is about 19 GB today, room for years on 200 GB. |
| E4 | **The edge apart from the home network.** A guest network or VLAN on the router (question 3); otherwise the private host's and the NAS's firewalls refuse the edge's address. The edge needs only the internet (the tunnel, the GUI's live fetches of current data) and one way in: SSH from the private host. |
| E5 | **The tunnel moves.** A new connector token is made for the edge, the public names of Obserwator and Hydrolog point at it, and the private host's connector is removed with its token. Archiwista: reached over Tailscale only (the private host then has no public name at all), or a second tunnel of the private host for its name alone (question 2). |
| E6 | **Alerts of their own.** The edge reports to Telegram with a bot of its own, so a broken edge never leaks the private host's token; the private host checks the edge's public names in its daily check, and the edge whether its copy is fresh. |
| E7 | **Disposable.** The edge is rebuilt from a written runbook: Debian 13 without a desktop, the units, the keys, then one full push. Losing it loses the shop window, never data. |

## Questions to the author

1. **Hydrograf:** on 4 GB beside Obserwator it is tight (PostGIS, its API and a watershed computation at a time). (a) It stays on the private host, still public from there; (b) it stays there and leaves the internet; (c) the edge gets 8 GB (two DDR3 SO-DIMM slots [INFERENCE]) and Hydrograf moves.
2. **Archiwista's way in:** Tailscale only (recommended: the private host then has nothing public) or its public name on a tunnel of the private host.
3. **The router:** a guest network or VLANs?

## Steps

| Step | Where | Content | Check |
|---|---|---|---|
| A1 | the edge | Debian 13 without a desktop; the lid does not suspend (`HandleLidSwitch=ignore`, sleep targets masked); SSH by key only; `unattended-upgrades`; the network apart (E4) | from the edge, the private host's SSH and Samba and the NAS do not answer |
| A2 | both | the push and pull (E2, E3): a user on the edge, its `rrsync` key, the private host's units after `obserwator-evening`, `-night`, `-weekly` and the analyses | a first full push; a second push carries only new files |
| A3 | the edge | Obserwator `v3.9.0` (GUI and REST, `[obserwator.instance]` as today, `own_files`), Hydrolog's GUI, their confined user units | both answer on 127.0.0.1 with the private host's numbers |
| A4 | Cloudflare | the edge's connector; `obserwator-test` and `hydrolog-test` moved to it | the public names answer from the edge; the private host's connector still up |
| A5 | both | the private host's connector removed (E5), Archiwista as question 2 says, Hydrograf as question 1 says | from outside, nothing answers from the private host |
| A6 | both | alerts (E6); the runbook (E7) in the deployment notes | a stopped edge server is reported on Telegram |

Rollback at any step before A5: the public names point back at the private host's connector, whose servers keep running until A5.

## Results

(none yet)
