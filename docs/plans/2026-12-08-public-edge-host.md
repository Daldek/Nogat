# Plan: an old laptop as the only host the internet reaches

Approved: 2026-12-08, the author's answers to questions 1 to 3 („1. Hydrograf na razie zostaje tam gdzie jest; 2. Archiwista - w sumie to wycialbym go z dostepu z zewnatrz i ograniczyl do sieci domowej; 3. To Mikrotik, a VLANy i tak chce wprowdzic. Acer ma SSD.”). The author configures every step himself, to learn the environment („Chce samodzielnie skonfigurowac cale srodowisko pracy, zeby w koncu je poznac.”, 2026-12-08; Debian 13 installed and suspend off that day); his runbook, in Polish and private (addresses, accounts), is `runbooki/RUNBOOK.md` on Magazyn's share `agent-tmp` (`/mnt/magazyn/agent-tmp/runbooki/` on the private host; moved there from `~/data/edge-runbook/` on 2026-12-12), steps 1 to 15 with a check each.

Requirements: DEV-13.1 and DEV-18.4 (secrets and credentials), DEV-17.6 (long jobs), the Nogat install contract (rule 10, confined units), Obserwator ADR-025 (instance) and its deployment notes.

## The author's request (2026-12-08)

„Co do Acera - widze to tak, ze to on jest punktem wystawionyn na swiat. Jakos mam watpliwosci co do udostepniania mojego prywatnego komputera z moimi danymi, a Acera mi nie szkoda, bo nic wiecej na nim nie bedzie. Mysle, ze to powinno byc tak: GUI i podstawowe operacje na Acerze, cala analiza, pobieranie danych zostaje na tej maszynie.” Then: „Archiwista moze zostac tam gdzie jest, dostep do niego i tak jest zablokowany dla innych. Acer ma 200 gb miejsca na dysku.” Then the answers above.

## Facts (2026-12-08)

- **The private host** (today's only host): i5-6400, 15 GB RAM, Debian 13; it runs every job, every server and `cloudflared` (a token-based tunnel; its ingress is set in Cloudflare's dashboard). Public names: `obserwator-test` (Obserwator's GUI, 127.0.0.1:8060), `hydrolog-test` (Hydrolog's GUI, :8070), `hydrograf-test` and `hydrograf-hydroni` (Hydrograf, Docker, :8080), `archiwista-test` (Archiwista, :8090, behind an access rule). Obserwator's REST API (:8001) has no public name. Samba listens on every interface (139, 445); Tailscale runs.
- **The edge host:** Acer Aspire V3-571G (2012, a dual-core Core i5/i7 of the third generation [INFERENCE]), 4 GB RAM, a 200 GB SSD, nothing else on it. The router is a MikroTik; the author is introducing VLANs anyway.
- **Memory of the servers** (resident, 2026-12-08 evening): Obserwator's GUI about 330 MB, its REST API about 40 MB after a restart, Hydrolog's GUI about 13 MB at rest, Archiwista about 900 MB, Hydrograf's PostGIS about 150 MB plus its API.
- **Sizes:** Obserwator's data root 19 GB in 876,000 files (it grows with Sweden and Finland); Kartograf's store 26 GB (on the NAS).

## Decisions

| ID | Decision |
|---|---|
| E1 | **The edge serves; the private host computes.** The edge runs Obserwator's GUI and REST API, Hydrolog's GUI and the public end of the tunnel. Every download, build, analysis, backup, agent and release stays on the private host. Hydrograf stays on the private host for now, public from there (answer 1). Archiwista stays on the private host and leaves the internet: home network only (answer 2). |
| E2 | **One direction.** Only the private host opens connections to the edge: it pushes the data root after each job that changes it (rsync over SSH; on the edge a key limited to one directory, `rrsync`, no shell) and pulls what the edge's users write (Obserwator's `stats.jsonl`, `feedback.jsonl`, logs) the same way. The edge holds no key, password or token of the private host, the NAS or the stores. |
| E3 | **A read-only copy.** The edge's Obserwator reads its own copy of the data root (no raw root). The store only adds versions, so each push carries the new files only; `rsync --delay-updates` puts them in place at the end, so a server reading during a push sees the old versions until then [INFERENCE: how a reader picks a slot's current version during a push is checked in A2]. The copy is about 19 GB today, room for years on 200 GB. |
| E4 | **The edge in a VLAN of its own** on the MikroTik (answer 3). The edge's VLAN may reach the internet; it may not reach the home VLAN nor the router beyond DHCP and DNS; from the home VLAN only the private host may open SSH to the edge; connections in either direction that answer an allowed one pass (`established,related`). The edge needs nothing else: the tunnel and the GUI's live fetches of current data go out to the internet. |
| E5 | **The tunnel splits.** A new connector token is made for the edge, and the public names of Obserwator and Hydrolog point at it. The private host keeps its connector for Hydrograf's two names alone, until Hydrograf moves (answer 1); `archiwista-test` is removed from the tunnel and Archiwista answers on the home VLAN only (its address bound there, the private host's firewall admitting the home VLAN alone; answer 2). Amended 2026-12-12 by [`2026-12-12-archiwista-on-magazyn.md`](2026-12-12-archiwista-on-magazyn.md): Archiwista moves to Magazyn and answers there, on the home network only. |
| E6 | **Alerts of their own.** The edge reports to Telegram with a bot of its own, so a broken edge never leaks the private host's token; the private host checks the edge's public names in its daily check, and the edge whether its copy is fresh. |
| E7 | **Disposable.** The edge is rebuilt from a written runbook: Debian 13 without a desktop, the units, the keys, then one full push. Losing it loses the shop window, never data. |

## The author's answers (2026-12-08)

1. **Hydrograf:** it stays on the private host for now, public from there.
2. **Archiwista:** no access from outside; the home network only.
3. **The router:** a MikroTik; VLANs are coming anyway. The Acer has an SSD.

## Steps

| Step | Where | Content | Check |
|---|---|---|---|
| A0 | the router (the author) | the edge's VLAN and the rules of E4 | from the edge's port: the internet answers; the private host, the NAS and the router's admin do not |
| A1 | the edge (the author) | Debian 13 without a desktop, an SSH server with the private host's public key for one admin user; then, by the agent: the lid does not suspend (`HandleLidSwitch=ignore`, sleep targets masked), SSH by key only, `unattended-upgrades`, `smartmontools` | the private host logs in by key; a password is refused |
| A2 | both | the push and pull (E2, E3): a user on the edge, its `rrsync` key, the private host's units after `obserwator-evening`, `-night`, `-weekly` and the analyses | a first full push; a second push carries only new files |
| A3 | the edge | Obserwator `v3.9.0` (GUI and REST, `[obserwator.instance]` as today, `own_files`), Hydrolog's GUI, their confined user units | both answer on 127.0.0.1 with the private host's numbers |
| A4 | Cloudflare | the edge's connector; `obserwator-test` and `hydrolog-test` moved to it | the public names answer from the edge; the private host's connector still up |
| A5 | Cloudflare (the author), both | `archiwista-test` removed and Archiwista bound to the home VLAN (E5); the private host's connector left with Hydrograf's names only | from outside, only Hydrograf answers from the private host; Archiwista answers at home |
| A6 | both | alerts (E6); the runbook (E7) in the deployment notes | a stopped edge server is reported on Telegram |

Rollback at any step before A5: the public names point back at the private host's connector, whose servers keep running until A5.

## Results

(none yet)
