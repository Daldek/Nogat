# Ecosystem hub (Nogat)

Part of standard 1.14 · IDs `HUB-…`

Requirements for Nogat as the hub of the ecosystem (ECO-001, ECO-002).

---

## 1. Role

**HUB-1.1** Nogat holds:
1. this standard (`standards/`), the schemas of the shared agent
   documents (`schemas/agent/`, AGI-4.1) and of the documents exchanged
   between GUIs or between a server and its clients (`schemas/exchange/`:
   the hand-off `nogat-handoff/1`, the description of a server
   `nogat-server/1`, a server's job `nogat-job/1`) or left beside written files
   (`nogat-provenance/1`), the visual identity
   (`design/`, DEV-15.3) and the API page of the REST servers (`design/kit/`,
   AGI-6.12); Nogat itself runs no GUI (ECO-058), and Latarnik, in a private
   repository, is the required front of a public deployment (ECO-120);
2. the project registry (`ecosystem.yaml`);
3. tooling that reads the registry (drift report, workspace sync, MCP
   configuration, routing table for agents, checks of this standard);
4. the user package `nogat`, which installs the whole ecosystem with one
   command (HUB §7, ECO-026).

**HUB-1.2** Nogat does not contain code of other projects, as submodules,
copies or vendored packages; the `nogat` package depends on their releases.
*Why:* submodules pin commits and conflict with active development and
history rewrites; the registry references repositories instead.

## 2. Registry `ecosystem.yaml`

**HUB-2.1** The registry records structure only: what only Nogat knows. Its
fields are those of `schemas/ecosystem.schema.json`, shown below;
`outside_consumers` (the consumers `set check` does not hold to the set,
HUB-4.9), `python_manifests`, `branch` (the branch holding a project's code
when it is not `develop`, HUB-4.9), `own_components` (the directory of the GUI
components a project keeps as its own code, DEV-15.6), `routes`,
`interfaces.gui` (the command that serves the project's browser GUI on the
user's computer, given only by a project that has one), `interfaces.ogcapi`
(the ids of the collections its server serves under `/ogcapi/`, each unique in
the registry, AGI-6.9; a collection served only by some instances is listed
too), `interfaces.ports` (HUB-2.10), `computes` (true for a project whose
formulas fall under CMP §1; absent means false), `distribution.qgis` (a
plugin's folder, DEV §1, DEV-5.1, given by a plugin only) and, in a dependency,
`uses` and `note` are optional. `visibility` is `private` for a project whose
repository is closed (DEV §1); no public project depends on it. A project with
`status: paused` has no `routes`, says so in the first lines of its README with
the versions it works with, gets no `request` issue from a release round, and
the decision that pauses it names the day by which it returns or is archived.

```yaml
schema: nogat-ecosystem/1
standard_version: "1.0"       # HUB-6.1
outside_consumers: [Hydraulik]   # HUB-4.9
providers:                    # HUB-2.7
  - {id: isric, name: ISRIC – World Soil Information, country: NL}
data_sources:                 # HUB-2.7
  - {id: soilgrids, provider: isric, name: ISRIC SoilGrids, country: GLOBAL, url: https://soilgrids.org, licence: "…"}
projects:
  - name: Hydraulik
    summary: Hydrodynamic toolkit over SFINCS, SWMM and D-Flow FM.   # budget DOC-1.7
    profiles: [tool]          # tool | app | hub | plugin
    status: research          # active | research | paused | archived
    repo: https://github.com/Daldek/Hydraulik
    python_manifests: [pyproject.toml]   # HUB-2.8
    visibility: public        # public | private
    distribution:
      pypi: null              # null until published
      import_name: hydraulik
    interfaces:
      cli: hydraulik
      mcp: null
      rest: null
      python: hydraulik
    routes:                   # HUB-2.9: a task and the command that starts it
      - task: Run a SFINCS flood model and read its maxima and water balance   # max 100 characters
        command: hydraulik model run   # the CLI name first, or an HTTP method for a REST route
    data_sources: []          # ids from top-level data_sources accessed directly
    provides: []              # HUB-2.5: {id, kind, summary} offered to other projects
    depends_on:
      - project: Kartograf
        kind: optional        # runtime | optional | dev | data   (data = reads another project's files or store)
        status: active        # active | planned
        via: [cli]            # library | cli | mcp | rest | service | store | file
        exchange: [kartograf-commands/1, kartograf-download/1]   # ids from Kartograf provides
        uses: [soil hsg]      # optional: public symbols or commands used
        note: free text       # optional
```

*Why:* ECO-034; versions, pins and release tags are read from the
repositories (HUB-4.1).

**HUB-2.3** The registry is validated by a JSON Schema in the gate
(`schemas/ecosystem.schema.json`, `uv run scripts/ecosystem.py validate`).

**HUB-2.4** No local paths in `ecosystem.yaml`.

**HUB-2.5** Each project lists what it offers to other projects in
`provides` (`id`, `kind`, `summary`). `kind` is one of `dataset`, `sidecar`,
`store`, `manifest`, `document`, `catalog`, `library`, `service`, `contract`.
Versioned document kinds keep their own id (`kartograf-meta/1`).

**HUB-2.6** Each `depends_on` entry records `status`, `via` and `exchange`,
the ids from the producer's `provides` that cross the boundary; entries MAY
add `uses` (public symbols) and `note`. A dependency on a package has `library`
in `via`, and the consumer's manifests pin it. A program the consumer runs or a
server it calls (`cli`, `mcp`, `rest`, `service`) is `runtime` or `optional`
without `library`, and no manifest names it. Reading exported files or another
project's store markers alone is kind `data`. Two projects MAY depend on each
other in these ways, never by packages (`validate` checks it).
*Why:* the dependency graph alone does not tell which formats a producer
must keep stable or which consumer breaks when a document kind changes; a
program runs in an environment of its own, so a pin of it would say nothing.

**HUB-2.7** The organisations that publish data are defined once in top-level
`providers` (`id`, `name` for people, `country` of the organisation); the id is
the one of DAT-2.3. Their services and data sets are `data_sources` (`id`,
`provider`, `name`, `country` of the data, `url`, `licence`), and projects list
the ids of those they access directly. `validate` refuses a source without a
listed provider and a provider without a source.
*Why:* one organisation gives several sets under several licences, and a product
named as a provider was a second id for one organisation (ECO-135).

**HUB-2.8** Projects with Python code list their committed dependency files
in `python_manifests` (repository-relative, for example `pyproject.toml`,
`backend/requirements.txt`); the drift and dependency reports read them
(HUB-4.1, HUB-4.6).

**HUB-2.9** Each project except the hub, a private or paused project, which has
none, and a plugin and a library, which have no CLI or REST interface (DEV §1),
lists its `routes`, the rows of the
routing table (HUB-4.3): a `task` of at most 100 characters and the
`command` that starts it, beginning with the project's CLI or, for a REST
interface, with an HTTP method. A task is routed once in the whole registry,
and `repo` is a github.com URL, where the guides are linked. `validate`
checks these rules.
*Why:* an agent chooses a tool by task; a task that two tools claim sends it
to the wrong one, and a command of another tool cannot start the task (ECO-052);
a plugin is reached through QGIS, not by a command (ECO-094), and a library
through the tools built on it (ECO-106).

**HUB-2.10** Each project with a server registers the default port of each in
`interfaces.ports`, the server's name and its port (`server`, `gui`), and
serves on it unless a setting names another. A port belongs to one server of
the registry; a project that runs as two instances on one host registers one
for each. `validate` checks both.
*Why:* six servers shared one default port, so two tools could not run side by
side as installed (ECO-125).

## 3. Local workspace

**HUB-3.1** By default, repositories are resolved as siblings of Nogat, in a
directory named like the repository: the last path segment of the registry
`repo`, which may differ from `name` when a project is renamed and its
repository is not. Obserwator's checkout is `Obserwator/` since the
repository was renamed (ECO-057).

**HUB-3.2** A different layout is set with `NOGAT_WORKSPACE`, the directory
that holds the checkouts.

**HUB-3.3** `nogat workspace sync` clones missing repositories into the
workspace and reports dirty trees, unpushed commits and branches that do not
follow DEV-3.1. It never pulls or modifies a dirty repository.
*Why:* users of the tools need no clones; they install packages (REL §3).

## 4. Generated outputs

**HUB-4.1** `uv run scripts/ecosystem.py drift` (`nogat ecosystem drift` once
the package exists, HUB-7.3) reads the checkouts (HUB §3) and prints, for each
active runtime or optional dependency, the consumer's pin from its
`python_manifests` against the producer's latest `v*` tag, and states whether
it is current, behind, a commit or branch pin, or a range that excludes the
latest tag. It also reports each project's copies of Nogat's schemas, error
registry, reference modules (DEV-12.9), tokens, marks, social image and the
kit's API page as current, behind (the Nogat commit named) or modified
(DEV-15.6), and names the directory of a project's own components.
`sync <project>` refreshes every such copy in the project's checkout from a tag
of the standard, or from `--ref` while a version is in preparation, adds the ones
the project must hold and lists them in the README beside its error registry;
`--check` writes nothing and names each copy that is behind.

**HUB-4.2** `nogat mcp config --client claude|cursor|codex|vscode` prints a
configuration with every ecosystem MCP server, from registry data.

**HUB-4.3** Nogat `AGENTS.md` is generated from the registry
(`uv run scripts/ecosystem.py agents`): a routing table (task → tool → entry
command) built from the `routes` of HUB-2.9, with a link to each tool's
AGENTS.md, or to the USAGE of an `app`, which has none (DOC-1.1, DOC-9.4), as
raw Markdown on `main` (DOC-1.4, DOC-5.2); a private project has no row and no
link (DEV §1). The tools' blocks (AGI-8.2) are not
inlined, and the budget of DOC-1.7 applies. `agents --check` fails with
`conflict` when the file is stale; the gate runs it.
*Why:* an agent working from Nogat needs to know which tool covers a task
without opening every repository; inlining every block would exceed the
budget (ECO-048, ECO-052).

**HUB-4.5** `docs/ECOSYSTEM_MAP.md` is generated from the registry
(`uv run scripts/ecosystem.py map`): data-flow diagram, project table,
dependency table (kind, route, exchanged ids), what each project provides and
who consumes it, external data sources. It shows structure only: no versions
and no pins. `map --check` fails with `conflict` when the file is stale; the
gate runs it.
*Why:* people and agents need one view of which tool feeds which and what
breaks when a format changes.

**HUB-4.6** `uv run scripts/ecosystem.py deps` compares third-party
requirements across the checkouts: ranges declared by two or more projects,
and ranges no single version satisfies (`conflict`). `--installed` adds the
Python version and package versions of each checkout's `.venv` and lists
packages that differ. It prepares a candidate (REL-6.4).

**HUB-4.7** `uv run scripts/ecosystem.py standard` checks the standard: every
cited requirement ID, section and decision exists, IDs are defined once in
their document, relative links and the absolute links to Nogat's files on
GitHub resolve, README links Nogat's files only by their address on `main`
(DOC-1.4), Nogat's files keep the budgets of DOC-1.7, project lists in prose
and the store markers of DEV-19.12 match the registry, and generated tables
are fresh (`--write` regenerates them). The gate runs it.

**HUB-4.8** Nogat's scripts report failures by the registry: a malformed
input is `data_error`, a missing one `not_found`, a stale generated file,
incompatible ranges or a pin outside the release set `conflict`, a wrong
call `validation_error`, a defect `internal_error`; the last stderr line is
the `nogat-error/1` document (AGI-4.3).
*Why:* agents handle the hub's tools like any other tool (ECO-044).

**HUB-4.9** `uv run scripts/ecosystem.py set` keeps the pins of the current
candidate (REL-6.4). `set check [--ref <branch>]` reads the candidate's
`members.toml`, fetches each consumer, reads its `python_manifests` at
`origin/<branch>` (`develop` unless the registry gives `branch`; with
`--ref`, the consumer's branch of that name, local or on origin, where it
has one, as a milestone checks its plan branches) and lists every pin of a
member or of an active dependency against the set's commit; it writes
nothing and runs before every merge that changes a pin, not in the gate. A
pin by tag is a commit pin when the tag, peeled in the producer's fetched
checkout, names the member's commit in the set (`ok`); a tag missing from
that checkout makes the consumer `unreadable`, never `ok`. The registry's
`outside_consumers` lists the consumers that are not members and pin members
at their own pace, each a project with `python_manifests` (`validate`
checks it): `set check` lists such a consumer's pins that differ from the
set as `outside` and does not fail on them, and every other consumer must
hold the set's commits. It fails while the candidate names no exact version of
a build backend a consumer declares (REL-6.4). Its table, outside rows
included, stays with the working documents outside the repository (ECO-116),
never in `release-sets/`, so a private consumer's pins stay out of the public
record.
`set apply --project <P> [--path <dir>]` rewrites P's pins, the `rev`
of `[tool.uv.sources]` and the ref of a `git+` URL, to the full commits, and
a `tag` source whose tag, peeled in the producer's fetched checkout, names
another commit to a `rev` at the set's commit (one that names it stays), and
changes nothing else. `set bump <P> [--rev <ref>]` records the commit `ref`
resolves to in P's fetched checkout (default `origin/<branch>`) in
`members.toml`, moves P's `rev` of `[tool.uv.sources]` and the ref of P's
`git+` entries of `[tool.uv] override-dependencies` in the candidate's
`pyproject.toml`, drops the recorded runs and regenerates the README; then
`uv lock --project <candidate>`. `set readme
--check`, in the gate, fails when the README is stale or the `pyproject.toml`
installs other commits than `members.toml` or an app, or names a build backend
at another version than Nogat's own `pyproject.toml` (DEV-6.3). `set verify
--workdir <dir> [--member <P>]` runs the suites of REL-6.5 on the machine it runs on.
*Why:* consumers that pin one producer at different commits cannot be
installed together (REL-6.1); an outside consumer moves its pins in its own
sessions, and the record of a set is public (ECO-122).

## 5. Agents operating from Nogat

**HUB-5.2** A cross-project change starts with a plan of Nogat's (DEV-17.4),
kept outside the repository with its working documents (ECO-116), that lists
the affected projects and the order, producers first.

## 6. Standard versioning

**HUB-6.1** The version of the standard (MAJOR.MINOR) is in
`standards/README.md`; `ecosystem.yaml` carries it as `standard_version`.
A version exists from its tag on `main`: when changes reach `main`, the
merge commit is tagged `std-X.Y`. `develop` carries the next version, listed
in the changelog of `standards/README.md`, and starts X.(Y+1) after the tag.
Projects cite requirement IDs, not versions, and record deviations as
DEV-1.2 says.
`uv run scripts/ecosystem.py validate` (`nogat ecosystem validate` once the
package exists) checks that `standard_version`, the version line of
`standards/README.md`, `standard_version` in `error_registry.json` and the
`Part of standard X.Y` header of every topic document agree.
*Why:* a tag marks what projects can copy (ERR-3); unpublished drafts need
none and bind no user (ECO-046, ECO-056).

## 7. The `nogat` package

**HUB-7.1** Nogat is published as `nogat`. One command installs every
ecosystem tool and all their Python dependencies at the versions of one
release set:

```
uv tool install nogat
```

The package does not exist yet: a release set is installed as an environment,
as its README says. Once it exists and until every member is on PyPI, a `nogat`
release is a git tag, installed with
`uv tool install git+https://github.com/Daldek/Nogat@vX.Y.Z`; `nogat` goes to
PyPI once all members are there. uv is the only documented installer. System
components are not installed but checked by `nogat doctor`: Docker, the
SFINCS engine, PostgreSQL with PostGIS, GPU drivers and the model server used
by Retman.
*Why:* ECO-026; users get one consistent working environment instead of
separate installations with different versions of the same libraries.

**HUB-7.2** A `nogat` release is a release set (REL §6). Its `pyproject.toml`
depends on every member at an exact version (a direct reference to the
member's tag until the member is on PyPI, REL-5.1) and on every third-party
package of the set's `uv.lock` at an exact version, with environment markers.
The dependency list is generated from the lock, and the gate fails when it is
stale. `nogat` is therefore installed in its own environment (`uv tool`), not
added to projects with their own dependencies; a project that needs one tool
depends on `nogat-<project>` with a range (REL-5.2).
*Why:* a wheel cannot carry a lock file; exact dependencies are the only way
one install command reproduces the verified set.

**HUB-7.3** The package exposes each member's commands (`<tool>`,
`<tool>-mcp`) through `[project.scripts]` entries pointing at the members'
entry functions, so one install puts them on `PATH`. The `nogat` command has
two groups, is exempt from the command shape of AGI §3 and reports errors as
HUB-4.8 says:
- for users: `nogat init` (writes `nogat.toml` and creates the data and cache
  directories, checking that hard links work; DEV-18.1, DEV-18.2),
  `nogat doctor` (installed versions against the set; settings and their
  sources, credentials present or missing and store sizes, from
  `<tool> config show --json` of each member with profile `tool`, DEV-18.6;
  the external prerequisites of HUB-7.1), `nogat mcp config` (HUB-4.2),
  `nogat guide` (routing table, HUB-4.3);
- for maintenance, run in a Nogat checkout: `nogat ecosystem validate | map |
  agents | deps | drift | standard` (replacing `scripts/ecosystem.py`),
  `nogat workspace sync` (HUB-3.3).

The package includes `ecosystem.yaml` as package data, read by `nogat mcp
config`, `nogat guide` and the maintenance commands; DEV-5.4 applies (a test
proves the file is in the built wheel).

**HUB-7.4** The `nogat` bump is the largest bump of any member since the
previous `nogat` release, where a minor bump of a `0.y` member and a removed
member count as major and an added member as minor; raising the minimum
Python is major; third-party and development-tool updates alone are minor,
because the set is tested, except a security fix between sets, which is a
patch (REL-6.6). The first release is `0.1.0`; while `nogat` is `0.y`, a
major bump raises the minor number (REL-1.1). Only the author makes a release
`1.0.0`, once every tool is in a set, stable and tested by users.
*Why:* ECO-026, ECO-076; the number tells users whether an upgrade may break
their scripts.
