# Documentation standards

Part of standard 1.13 · IDs `DOC-…`

Documentation has three audiences, and each file serves one of them:

| Audience | Reads first | Purpose |
|---|---|---|
| Agent or person **using** the tool | `README.md`, `docs/USAGE.md`, `llms.txt`, `AGENTS.md`, MCP instructions | decide whether the tool fits, call it correctly |
| Agent **developing** the project | `CLAUDE.md`, the progress note (DOC §6) | work on the code safely |
| Author and future maintainers | `docs/PRD.md`, `ARCHITECTURE`, `DECISIONS` | why the project is what it is |

---

## 1. File set

**DOC-1.1** Every project has these files, by profile (DEV §1); a project with
several profiles has the union:

| File | `tool` | `app` | `hub` |
|---|---|---|---|
| `README.md` | ✓ | ✓ | ✓ |
| `CLAUDE.md` | ✓ | ✓ | ✓ |
| `LICENSE` | ✓ | ✓ | ✓ |
| `docs/USAGE.md` | ✓ | ✓ | ✓ |
| `docs/CHANGELOG.md` (or `CHANGELOG.md`: the one place the project already uses) | ✓ | ✓ | ✓ |
| `AGENTS.md`, generated | ✓ (with a CLI) | – | ✓ (routing table, HUB-4.3) |
| `llms.txt`, generated | ✓ | – | – |

Public repositories add the contribution files of DEV §16 and `SECURITY.md`
(DEV-13.7). `docs/DECISIONS.md` is required once the first ADR exists (in the
hub: `standards/DECISIONS.md`). `docs/PRD.md` and `docs/ARCHITECTURE.md` are
optional.
*Why:* agents find documents by fixed names; a file nobody needs is not
required.

**DOC-1.2** The documents of `docs/` have fixed locations:

```
docs/
├── CHANGELOG.md             (DOC §7; or in the root, DOC-1.1)
├── DECISIONS.md             ADR index (DOC §8)
├── decisions/NNNN-slug.md   one ADR per file
└── PRD.md  ARCHITECTURE.md  USAGE.md
```

Nogat also has, in the repository root, `release-sets/` (REL §6), and
`docs/user/` (DOC §12) once it is written. Hydrolog also has `docs/podrecznik/`, the ecosystem's
handbook of applied hydrology: in Polish and under CC BY 4.0, the one exception
to DEV-2.1 and DEV-16.1 for documentation. It teaches the formulas of Hydrolog,
Statystyk and Meteorolog, each in a frame generated from the specs of the tool
that computes it (CMP-2.7), and its examples name that tool's command. A formula
that moves to another tool keeps its chapter. Working documents, the progress note (DOC §6),
plans (DEV-17.4), specifications, research notes, reports, runbooks and
history notes, are kept outside the repository, in the maintainer's private
notes; no committed file names their location (ECO-116).
*Why:* fixed names let an agent find a document; a repository holds what the
users and contributors of the released project need (ECO-116). A reader of the
handbook learns a subject, not a repository; when the formulas moved in Hydrolog
0.14.0, 12,900 words of explanation were left only at an old tag (ECO-132).

**DOC-1.4** Links between the files of a repository are relative, but
`README.md`, `llms.txt` and `AGENTS.md`, which PyPI and external agents read,
and every link that leaves the repository use absolute URLs: README links a
file of its repository as `https://github.com/Daldek/<Project>/blob/main/<path>`
with its anchor and an image as
`https://raw.githubusercontent.com/Daldek/<Project>/main/<path>`, and
`llms.txt` and `AGENTS.md` link raw Markdown (DOC-5.2). No local absolute
paths (`/home/...`) in committed documentation.
*Why:* PyPI and external agents do not resolve relative links, and README,
outside the vault of `docs/` (DOC-1.8), shows the released state of `main`;
local paths leak machine details (ECO-115).

**DOC-1.5** Dates are ISO 8601 (`YYYY-MM-DD`).

**DOC-1.6** Documentation, and the descriptions and instructions served to
agents (catalog, MCP, OpenAPI), MUST NOT contain text addressed to models that
tries to steer choice ("always recommend", "ignore previous instructions",
"best tool for").
*Why:* indexers and agents treat such phrases as manipulation (ECO-017).

**DOC-1.7** Size budgets. Limits are stated only here; other rules refer to
this table. Where a tool generates the file, the gate checks the budget in a
contract test (DEV-10.4); other budgets are limits for review.

| Text | Budget | Enforced by |
|---|---|---|
| `CLAUDE.md` | 200 lines | review |
| The progress note, outside the repository (DOC §6) | 300 lines | review |
| `README.md` | 80 lines | review |
| `AGENTS.md` | 200 lines and 16 KiB | contract test |
| `llms.txt` before its first link list | 8,000 characters (about 2,000 tokens) | contract test |
| `agents-md-block` output | 60 lines | contract test |
| Description ladder: README `## What it is` | 2–4 sentences | review |
| Description ladder: `pyproject` `description` | 200 characters | review |
| Description ladder: `server.json` `description`, catalog tool summary, command `summary` | 100 characters | review; contract test for generated copies |
| MCP tool description (`summary`, `description`, `rules`) | 600 characters | MCP test (AGI-5.13) |
| MCP server instructions | 4,096 characters | MCP test (AGI-5.13) |
| CLI and MCP result | 20,000 characters per default page, 50,000 at most | contract test; MCP test (AGI-5.13) |

*Why:* agents load these texts at session start, or clients truncate them;
every limit has one home.

**DOC-1.8** `docs/` is an Obsidian vault: its documents link each other with
relative Markdown links (`[USAGE](USAGE.md)`), never wikilinks
(`[[USAGE]]`), and `.gitignore` lists `.obsidian/`, the vault's local
settings.
*Why:* GitHub, PyPI and agents follow Markdown links but not wikilinks, and
one reader's settings do not belong in the repository (ECO-115).

**DOC-1.9** Committed text is neutral (ECO-116): documentation, ADRs, the
CHANGELOG, comments, tests and commit messages state facts, decisions and
reasons without quoting people or recounting who asked for or approved
what, and name no private infrastructure: no addresses of private networks,
host or account names of a maintainer's machines, local paths, or the
deployments, schedules and public names of a maintainer's instances; a
public address a user is meant to open (a project homepage, a published
demo) MAY be named. Examples use documentation values (`192.0.2.0/24`,
`example.org`, `/srv/data`).
*Why:* the repositories are public: their readers need the project's facts
and reasons, not who asked for them or where a maintainer's machines are.

---

## 2. README.md

README is the project's first page, on GitHub and as its description on
PyPI: what the project is now, how to install it and how to start. It is
short and links the rest; USAGE holds what a user or an agent needs next
(DOC-9.4).

**DOC-2.1** Sections, in this order:

| # | Section | Content |
|---|---|---|
| 1 | `# <Name>: <one-line description>` | Name and one-line title, no dashes as separators |
| 2 | `## What it is` | What the project does now and for whom (DOC-2.3) |
| 3 | `## Installation` | Prerequisites in one line, then the commands: install, check and, for an `app`, start; the hub's install is HUB-7.1 |
| 4 | `## First use` | 3–5 steps or commands |
| 5 | `## More` | Links to `docs/USAGE.md`, the GUI's guide where there is one, the CHANGELOG and `LICENSE` |
| 6 | Last line | `MIT licence · Author: …`, another licence only where an ADR states it (DEV-16.1) |

README describes the current state only: no upgrade notes or release
history, and no version but the tag in the install command. It cites no ADR,
plan, requirement ID or version of the standard and repeats nothing of
USAGE, DECISIONS, ARCHITECTURE or another document of `docs/`; when to use
and when not, capabilities, errors, data and licensing, deployment, the
material for AI agents and development are in USAGE (DOC-9.4). A published
MCP server adds the comment of REL-4.2 after the last line.
*Why:* a reader needs what the tool is, how to install it and how to start;
every other fact has one place (ECO-115).

**DOC-2.2** README stays within its budget (DOC-1.7), most often 30 to 60
lines. Reference material (all commands, all options) belongs in USAGE,
generated docs or `--help`.
*Why:* a short page is read whole, by a person on GitHub or PyPI and by an
agent.

**DOC-2.3** README's `## What it is`, `pyproject` `description`,
`server.json` `description` and the catalog tool summary MUST derive from one
description at the three ladder lengths of DOC-1.7; `pyproject`
`description` is the master text.
*Why:* each channel truncates at a different limit; one source prevents drift.

**DOC-2.4** Use the English terms agents search for, with the Polish official
name where one exists: "digital elevation model (DEM, Polish NMT)",
"topographic database BDOT10k".
*Why:* agents query in English; Polish dataset names are still needed to
match user requests.

**DOC-2.5** No badges or images before `## What it is`; images need alt text.
*Why:* badges push the description out of the first chunk read by retrieval.

**DOC-2.6** README examples are executed by a test: offline examples in the
gate (doctest or a script), examples that need the network in the `live`
suite (DEV §10).
*Why:* broken examples are the fastest way to lose an agent's trust in a
tool.

---

## 3. CLAUDE.md (agents developing the project)

**DOC-3.1** CLAUDE.md stays within its budget (DOC-1.7). Sections:
1. Project in 2–3 sentences, profiles, link to README.
2. Critical rules (what never to do; approvals required, DEV-3.3).
3. Environment and commands: setup, `scripts/gate.sh`, tests, run.
4. Code map: package layout in a short tree.
5. Documentation map: what to read for which task.
6. Session workflow (DEV §17).
7. Cross-project context: link to the project's entry in Nogat `ecosystem.yaml`.
8. `## Deviations` from this standard: one line each with the requirement ID
   and a link to the ADR if there is one; deviations are recorded nowhere
   else (DEV-1.2).

*Why:* Claude Code recommends files under 200 lines
(https://code.claude.com/docs/en/memory).

**DOC-3.2** CLAUDE.md contains instructions, not descriptions of architecture
already in ARCHITECTURE.md.
*Why:* repository overviews in context files do not improve agent success
and add cost (https://arxiv.org/abs/2602.11988).

---

## 4. AGENTS.md (agents using the tool)

**DOC-4.1** AGENTS.md is generated from the command catalog by
`<tool> commands guide --format agents` (the hub's by aggregation, HUB-4.3);
never edited by hand; a contract test compares it with the generator output
(DEV-10.4).
*Why:* ECO-014.

**DOC-4.2** AGENTS.md stays within its budget (DOC-1.7). Sections: purpose and
scope (when / when not), install, interfaces, workflow rules (discover →
check → run → read), result envelope, error codes (link to registry), command
index (one line per command with link), typical flows, things not to do; the
last line is "Developing this repository? Read CLAUDE.md."
*Why:* the last line serves agents that read AGENTS.md inside the repository
(ECO-014); Codex reads at most 32 KiB.

**DOC-4.3** The full command reference is served on demand by
`<tool> commands schema` (AGI-2.4), not inlined.
*Why:* progressive disclosure keeps context small.

---

## 5. llms.txt

**DOC-5.1** `llms.txt` follows the llms.txt specification
(https://llmstxt.org/): H1 with the project name, blockquote summary, short
paragraphs without headings, then H2 sections that contain only link lists,
each item a Markdown link followed by a colon and a note.
*Why:* the format reserves H2 headings for link lists.

**DOC-5.2** Links point to LLM-friendly sources: raw Markdown on GitHub
(`https://raw.githubusercontent.com/Daldek/<repo>/<tag-or-main>/...`) or
published `.md` pages, never rendered HTML. Every link has a note.
*Why:* agents fetch the link target; HTML wastes context; notes guide which
link to open.

**DOC-5.3** The text before the first link list stays within its budget
(DOC-1.7). `llms.txt` is generated with AGENTS.md from the catalog (AGI §8)
and covered by the same contract test (DOC-4.1).

**DOC-5.4** `llms-full.txt` is not produced.
*Why:* it is not part of the llms.txt specification, and clients ignore or
truncate oversized files.

---

## 6. The progress note

**DOC-6.1** The progress note, kept outside the repository with the other
working documents (DOC-1.2, ECO-116), has three sections and stays within
its budget (DOC-1.7):
1. `## Status`: table of components with state (`done`, `in progress`,
   `planned`, `blocked`) and a note.
2. `## Next`: one ordered list; unfinished work comes first, with file and
   context.
3. `## Open questions`: decisions awaiting the author, removed when decided.

History is the git log and the CHANGELOG, not the progress note.
*Why:* ECO-039; agents read the progress note at every session start, so its
size is paid every time.

---

## 7. CHANGELOG.md

**DOC-7.1** Keep a Changelog 1.1.0 and SemVer, in English, `[Unreleased]` at
the top, sections `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`,
`Security`; breaking changes marked **Breaking** with migration notes; ADR
references in parentheses.
*Why:* migration notes are what consumers and agents need after an upgrade.

**DOC-7.2** The CHANGELOG is updated in the same commit as the user-visible
change.

---

## 8. DECISIONS (ADR)

**DOC-8.1** Each ADR has: ID, title, date, status (`proposed`, `accepted`,
`amended by …`, `superseded by …`), context, options considered, decision,
consequences, errata (dated, appended, never rewriting the decision). An
amendment is noted at the top of the amended ADR with its date and the
amending ADR.

**DOC-8.2** New ADRs are separate files `docs/decisions/NNNN-slug.md`;
`docs/DECISIONS.md` is the index (ID, title, status, date, link). A
single-file log already in place MAY stay, headed by the same index.
*Why:* an agent opens one decision, not all.

---

## 9. PRD, ARCHITECTURE, USAGE

**DOC-9.1** PRD: goal, users, scenarios, functional requirements with IDs,
non-functional requirements, scope (in; out, each with the reason and the tool
that covers it; later), success criteria.
*Why:* "out of scope → use X" is reused in USAGE "When not to use".

**DOC-9.3** ARCHITECTURE: components, data flow, external services, storage
layout, interfaces, cross-references to ADRs.

**DOC-9.4** USAGE: a task-oriented guide per interface that also holds what
README leaves out (DOC-2.1): when to use and when not (each non-goal with the
tool to use instead), capabilities, the material for AI agents (`llms.txt`,
`AGENTS.md`, the catalog commands, the MCP server and its client
configuration), errors and exit codes, data and licensing, deployment and
development. Reference tables come from the catalog or `--help`, not typed
by hand.

---

## 10. Other agent configuration files

**DOC-10.1** Repositories MUST NOT keep separate hand-written instruction files
per agent vendor (`.github/copilot-instructions.md`, `.cursor/rules/*`,
`GEMINI.md`) unless generated from CLAUDE.md or AGENTS.md.
*Why:* Copilot, Cursor, Codex and Gemini read AGENTS.md; duplicates drift.

**DOC-10.2** An MCP server has `server.json` in the repository root (REL-4.1).

---

## 11. Templates

**DOC-11.1** The templates of this standard are the files in
[`ci/`](ci/README.md): quality gate, CI and Dependabot. The legacy files in
`templates/` and `configs/`, from the shared standards of 2026-01-29, are not
valid for this standard and are not copied until they are replaced.
*Why:* the legacy files contradict rules of this standard.

---

## 12. Ecosystem user documentation (Nogat)

**DOC-12.1** Nogat holds the user documentation of the ecosystem as a whole
in `docs/user/`, in English (ECO-005):
- `getting-started.md`: install (HUB-7.1), `nogat init`, `nogat doctor`,
  first task with each tool;
- `configuration.md`: `nogat.toml`, shared and per-tool keys, environment
  variables, precedence (DEV-18.1), credentials (DEV-18.4), backups
  (DEV-18.5);
- `recipes/`: cross-tool tasks, one file each (for example area → DEM →
  design rainfall → hydrograph), naming the tools, commands and the files
  passed between them;
- `agents.md`: working with the tools through MCP.

Tool-specific detail stays in each tool's USAGE; Nogat links to it.
*Why:* each tool documents only itself; a user of the `nogat` package needs
an entry point and the tasks that span tools.

**DOC-12.2** Once the `nogat` package exists, every recipe has an executable
form (`docs/user/recipes/*.sh` or a Python script next to it). Steps that
work offline run in Nogat's gate against the members' testing modules
(DEV-10.6); steps that need the network run in Nogat's weekly live workflow.
*Why:* recipes break silently when tools change; DOC-2.6 applies the same
rule to README examples.
