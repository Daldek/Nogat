# Agent interface standard

Part of standard 1.13 · IDs `AGI-…`

How a project exposes its functionality to programs and AI agents: Python
library, CLI, MCP server, REST API, `llms.txt` and `AGENTS.md`. It applies to
profile `tool` in full and to profile `app` for the documents (AGI §4), the
REST API (AGI §6) and languages (AGI §9). Until the `nogat` package exists,
the `hub`'s scripts report errors as AGI-3.3 and ERR say and are exempt from
the rest of AGI §3; the hub takes part in AGI §8 through the routing table of
HUB-4.3 (ECO-044, ECO-048).

The goal (ECO-017) is that an agent which needs Polish/Czech spatial data,
hydrological computation, IMGW/ČHMÚ observations or flood modelling finds
these tools, judges correctly whether they fit, and calls them right the
first time. Agents select by precise scope, names, schemas and recoverable
errors; they do not respond to claims of superiority (DOC-1.6).

---

## 1. Principles

**AGI-1.1** Every operation is declared once in a command catalog. The Python
public API, CLI, MCP tools, REST routes, `AGENTS.md`, `llms.txt`, OpenAPI and
reference documentation are generated from it or tested against it.
*Why:* drift between interfaces is the main source of wrong agent calls.

**AGI-1.2** The same operation has the same name, the same option names, the
same defaults, the same result document and the same error codes in every
interface (AGI-3.4, AGI §4, ERR §2).
*Why:* an agent switches interfaces (MCP in one session, CLI in another,
library in generated code) without relearning.

**AGI-1.3** Read-only operations are the default; writing operations offer a
`check` mode (plan without effects, DEV-19.10); MCP servers start read-only;
destructive operations need an explicit flag (replacing files: `--force`,
DEV-19.9).
*Why:* agents execute autonomously; a plan without effects can be confirmed
before anything is written.

**AGI-1.4** Everything an agent needs to call an operation (list, schema,
examples, errors) is available without network or credentials.

**AGI-1.5** Details come on demand: catalog summary → command schema → full
guide. No response exceeds the result budget (DOC-1.7).
*Why:* agent clients truncate large outputs.

**AGI-1.6** Command names, option names, enum values, codes and JSON keys are
English and identical in all languages; only human-readable text is
translated (AGI §9).

---

## 2. Command catalog

**AGI-2.1** Each project with profile `tool` exposes `list_commands()`,
`command_schema(command)`, `validate_command(command, **options)`,
`check_command(command, **options)` and `run_command(command, **options)` in
its public API. `validate_command` checks the options against the command's
schema and returns them with defaults filled, without planning or effects, or
raises `validation_error`; `check_command` returns the plan of `--check`. A
project whose CLI lines other projects store or pass on also exposes
`parse_command(line)`, which reads a line into the command, its options and
its run flags, and `format_command(command, options=…, run=…)`, which writes
them back as the canonical line, the form of every catalog example call; other
projects MAY.
*Why:* an orchestrating assistant can drive any tool generically through
these five functions; a consumer reads and writes a tool's CLI lines without a
copy of its parser.

**AGI-2.2** Each command declares:

| Field | Meaning |
|---|---|
| `name` | `<group> <verb>` as typed in the CLI, English, lowercase |
| `operation_id` | `<tool>_<group>_<verb>`, snake_case, unique in the ecosystem; also the MCP tool name and OpenAPI `operationId` |
| `function` | public Python function implementing it |
| `summary` | one sentence starting with a verb (budget DOC-1.7) |
| `description` | what it does, **when to use**, **when not to use (and what instead)**, main limit |
| `options` | list of options (AGI-2.3) |
| `result` | result document schema id (`<tool>-<kind>/<n>`) and cardinality (`single`, `bounded`, `unbounded`) |
| `effects` | `read_only` (bool), `writes` (`none`, `add`, `replace`, `delete`), `idempotent` (bool), `network` (bool), `destructive` (bool) |
| `check` | catalog name of the command that plans this one without effects, or `null` |
| `families` | MCP tool families for `--tools` (AGI-5.8); `core` marks the core family (AGI-5.12) |
| `rules` | short imperative rules for agents |
| `examples` | at least one `{call, result}`: a complete CLI call and an excerpt of its result |
| `errors` | registry codes the command can raise |
| `i18n` | Polish texts for human-readable fields |

`summary`, `description` and `rules` together are the MCP tool description
(AGI-5.3) and fit its budget (DOC-1.7). A command MAY declare `rest`, its
route on the tool's server (AGI-6.1, AGI-6.8), and `long`, true when a run
can outlast a request (AGI-6.10); a command of a project that computes
declares `computation_version` (CMP-2.9).
*Why:* when-not and examples most improve agent tool choice
(https://www.anthropic.com/engineering/writing-tools-for-agents,
https://arxiv.org/abs/2602.14878); `effects` feeds the MCP annotations
(AGI-5.4).

**AGI-2.3** Each option declares: `name` (snake_case), `type`, `unit` (when
physical: a text of the units table, CMP-4.3; for a mapping the unit of its
values; none where another option gives it, as `--crs` that of a box, which the
description says), `required`, `default`, `enum` with a one-line meaning per value,
`min`/`max`, `pattern`, `examples`, `description`, mutual exclusion groups
(`one_of`, at most one of a group given), and whether it is a path
(`path_role`: `input`, `output`, `root`; the write targets of DEV-19.1 have
`output` and `root`). An option MAY declare what a form of the command
reads: `items`, the type of an array's items or their JSON
Schema; `exclusive_minimum`, `exclusive_maximum`; `format` (`date`,
`date-time`); `section`, the English title of its group in a form and in
the help; the options a call that gives it also gives (`requires`) or does
not give (`excludes`); where it applies (`applies_to`) and where it is
required (`required_when`), each `{option: true | [values]}`, `true` for an
option given; and `i18n.pl` with its `description`, `section` and the
meaning of each `enum` value by the value. A command MAY declare `one_of`,
alternatives, each a list of option names, of which exactly one is given
in full.
*Why:* enums and bounds let agents fill parameters without reading prose;
`path_role` drives the sandbox (AGI-5.8); a form reads the rules a tool
already checks instead of a copy of them in each GUI (ECO-093).

**AGI-2.4** The catalog is serialised in two documents (schemas in
AGI-4.1): the summary `<tool>-command-list/1`, one entry per command with
at least `name`, `operation_id`, `summary` and `read_only`, and MAY carry
`effects`, `check`, `rest` (the route as the server that answers the list
serves it, AGI-6.8) and `computation_version` (CMP-2.9), returned by
`<tool> commands list --json` and the MCP tool `<tool>_commands_list`; and
the full catalog `<tool>-commands/1`, returned by `<tool> commands schema
[--command "<group> <verb>"] --json` and the MCP tool
`<tool>_commands_schema` (AGI-5.9).
*Why:* discovery starts from a short list; the options, rules and examples
of every command in one answer cost an agent's context before it has chosen
a command (ECO-075).

---

## 3. CLI

**AGI-3.1** Shape: `<tool> <group> <verb> [--option value ...]`; one
executable per project; option flags are kebab-case forms of option names
(`--output-dir` ↔ `output_dir`).

**AGI-3.2** `--json` prints exactly one JSON document (the result envelope,
AGI-4.2) on stdout and nothing else. Without `--json`, a human-readable
rendering. Logs, progress and warnings go to stderr. Outcomes `partial` and
`failed` (exit 10 and 11) print the envelope; an error (ERR §2) prints
nothing on stdout.
*Why:* stdout then always parses as the declared result type
(https://clispec.dev/).

**AGI-3.3** On an error, the last line of stderr is the error document
(AGI-4.3) as compact JSON, in both modes; the exit code comes from the
registry. Outcomes (ERR §1) print no error document.
*Why:* ECO-019; agents read the last stderr line without parsing prose.

**AGI-3.4** Where the concept applies, projects MUST use these option names:

<!-- generated: shared-options from standards/vocabulary.json by `uv run scripts/ecosystem.py standard --write`; do not edit -->
| Option | Meaning |
|---|---|
| `--json` | machine output |
| `--lang` | language of human-readable output, `pl` or `en` (AGI-9.2) |
| `--check` | plan without effects; the only option for it (DEV-19.10) |
| `--yes` | confirm without prompt |
| `--output` | the one output file of a command that writes exactly one file (DEV-19.1) |
| `--output-dir`, `-o` | directory for plain output files, no metadata; `-o` is its short form and no other option's (DEV-19.1) |
| `--root` | store root; default the store's fixed name under `data_dir` (DEV-18.2, DEV-19.2) |
| `--project` | project manifest path or name |
| `--bbox` + `--bbox-crs` or `--crs` | bounding box `min_x,min_y,max_x,max_y` and its CRS |
| `--geometry` + `--layer` | area from a vector file |
| `--teryt` | Polish administrative unit code |
| `--station` / `--stations` | station identifier(s) |
| `--start` / `--end` | ISO dates or datetimes |
| `--years` | year range `YYYY-YYYY` or list |
| `--force` | ignore caches and existing results: replace existing target files in plain mode, fetch again in store mode and never overwrite a version (DEV-19.9) |
| `--workers` | parallelism |
| `--limit` / `--cursor` | pagination |
| `--allow-dir` | sandbox root (MCP) |
| `--verbose` / `--quiet` | log level |
<!-- end generated -->

*Why:* shared names let agents transfer knowledge between tools.

**AGI-3.5** Non-interactive by default when stdin is not a TTY: no prompts,
`--yes` to confirm; every input is settable by flag, environment variable or
file, except credentials, which have no flag. A credential comes from
`<config>/nogat/keys/<tool>-<name>.key`, then from the file named by
`<TOOL>_<NAME>_FILE`, never from a variable that holds it; nothing secret goes on a command line, in a unit file, in a compose
`environment` or in a log (DEV-13.1, DEV-18.4).

**AGI-3.6** No ANSI colour when stdout is not a TTY, when `NO_COLOR` is set
or with `TERM=dumb`.

**AGI-3.7** `--help` starts with one sentence saying what the command does,
lists enum values with meanings, and ends with examples. `--version` prints
the package version.

**AGI-3.8** `<tool> commands guide --format agents|llms|agents-md-block`
renders AGENTS.md, llms.txt and the block of AGI-8.2 (AGI §8); `<tool> mcp`
starts the MCP server (AGI §5).

---

## 4. Documents: result, error, domain

**AGI-4.1** Every machine-readable document has a top-level `schema` field
`<tool>-<kind>/<n>`. Adding optional fields keeps `<n>`, so consumers accept
unknown fields; removing or changing meaning increments it, with the
author's consent (REL-1.4), but only past a number released on the
producer's `main`: a breaking change to an unreleased
document keeps its number. A new value of an existing field or a new form of
an identifier is additive under the conditions of ECO-085. The schemas of the
result envelope, the error
document and the catalog are Nogat's `schemas/agent/` (`result-1`,
`error-1`, `command-list-1`, `commands-1`); each project copies them with
`error_registry.json` (ERR-3), a tool on Szkarpawa through it (DEV-15.6),
and its contract tests validate its documents against them. Domain schemas
are published in the package (`src/<package>/schemas/`) and listed in the
catalog.
*Why:* one schema per shared document; prose alone let projects drift while
each claimed AGI-1.2 (ECO-050); a number no release carried binds no
consumer (ECO-056).

**AGI-4.2** The result envelope `<tool>-result/1`:

| Field | Type | Meaning |
|---|---|---|
| `schema` | string | `<tool>-result/1` |
| `tool` | string | `<tool>` |
| `version` | string | package version |
| `command` | string | catalog command name |
| `check` | bool | true if this was a plan |
| `status` | `ok` \| `partial` \| `failed` \| `cancelled` | overall outcome |
| `result` | object, list or null | domain document (`<tool>-<kind>/<n>`), a list of them, or null when nothing was produced |
| `items` | list | per-unit outcome for batch operations: `{id, status, code?, reason?, message?}`; `status` is `ok` or `failed`, a failed unit has `code`; `partial` has both kinds, `failed` has no `ok` unit |
| `notices` | list | `{level, code, message}`; `level` is `info` or `warning` |
| `page` | object | `{total?, next_cursor?, truncated}` for collections; `truncated` is true when more results exist, and `next_cursor` then fetches them |
| `computation_version` | integer | the command's computation version (CMP-2.9), where the tool computes |

*Why:* explicit `status` and per-item status let agents retry only the failed
units.

**AGI-4.3** The error document `<tool>-error/1`:

| Field | Meaning |
|---|---|
| `schema` | `<tool>-error/1` |
| `code` | registry code (ERR §2) |
| `title` | registry title in the language of the channel (AGI-9.2) |
| `message` | what happened, in the language of the channel |
| `hint` | one line: how to fix, naming the option or command; same language as `message` |
| `details` | JSON object: `reason` (project-specific sub-code; the shared ones are in DEV §19), `option`, `value`, `allowed`, `path`, `paths`, ... |
| `exit_code` | process exit code from the registry |
| `command` | command name, if known |

*Why:* `reason` keeps project-specific precision under a shared `code`
(ERR-1).

**AGI-4.4** Library functions return typed document objects with `to_dict()`
and `to_json()`; the dictionary is identical to the CLI/MCP/REST result.

**AGI-4.5** Every project with an interface commits its `interface/` snapshot
in format `nogat-interface/1`: `catalog.json`, `cli.json`, `mcp.json`,
`openapi.json`, `routes.json`, `library.json`, `config.json`, `errors.json`
and `calls.json`, wherever that member exists. An unavailable member has its
name and reason in `interface/README.md`; only Nogat validates the assembled
snapshot against `schemas/interface/interface-1.schema.json`, which projects
do not copy.
*Why:* the snapshot exposes interface changes in a commit without coupling
projects to an unpublished schema (ECO-123).

**AGI-4.6** `catalog.json` preserves every unmodified command entry of the
complete `<tool>-commands/1` catalog: enumerate `commands list` and assemble
`commands schema --command "<group> <verb>" --json` when the full answer
exceeds DOC-1.7 or needs a command. `cli.json` separately covers the whole CLI
tree, `routes.json` every route of every ASGI app including pages and private
routes, `library.json` the signatures of `__all__`, `config.json` the default
of each non-secret key and `secret: true` without a default for a credential,
and `calls.json` the cross-project CLI and REST calls of its code and
documented examples, never a deployment's stored ones; generated members carry
`<project>-<kind>/1` while OpenAPI keeps its native format.

**AGI-4.7** Nogat's `uv run scripts/ecosystem.py conformance` reads committed
snapshots at candidate member commits and applies the `NC-*` rules; its own
gate tests the checker on fixtures rather than running it across projects.
Known findings may be baselined only by named Nogat work steps, and the
baselines shrink as the findings are cleared (ECO-123).

---

## 5. MCP server

**AGI-5.1** `<tool> mcp` starts the MCP server over stdio (extra `[mcp]`), with
HTTP transport only for `app` projects that already run a server; where a tool
has the console script `<tool>-mcp`, it starts the same server, and a one-off
start is `uvx --from "nogat-<project>[mcp]" <tool>-mcp` once the package is on
PyPI. The registry's `interfaces.mcp` names the command of each tool. The MCP specification revision
and the SDK version are pinned in `pyproject.toml` and recorded in USAGE.
*Why:* one entry per tool; the protocol changes between revisions
(https://modelcontextprotocol.io/specification/2026-07-28/changelog).

**AGI-5.2** Tool names are the catalog `operation_id`:
`<tool>_<group>_<verb>`, characters `[a-z0-9_]`, at most 48 characters,
deterministic order in `tools/list`.
*Why:* ECO-018; clients prepend `mcp__` and the server name to every tool
name, so short names avoid truncation.

**AGI-5.3** Descriptions come from the catalog (`summary`, `description`,
`rules`): English, key terms first, within the budget of DOC-1.7; each field
of `inputSchema` has its own `description`.
*Why:* Claude Code loads only names and server instructions up front and
searches descriptions, so key terms come first
(https://code.claude.com/docs/en/mcp).

**AGI-5.4** Every tool has the annotations `title`, `readOnlyHint`,
`destructiveHint`, `idempotentHint`, `openWorldHint`, derived from catalog
`effects` and from the server mode (write tools report `readOnlyHint: true`
only when the server runs read-only and they are restricted to `check`).
*Why:* clients use them for approval policies (Codex asks only for
non-read-only tools); directory submission requires them
(https://claude.com/docs/connectors/building/submission).

**AGI-5.5** `inputSchema` is JSON Schema 2020-12 with
`additionalProperties: false`, `required`, `enum`, `default`; `outputSchema`
is the result envelope; results return `structuredContent` and the same JSON
as a text block.

**AGI-5.6** Collections are paginated (`limit`, `cursor`); the default page
and every response stay within the result budgets of DOC-1.7; larger results
are written to files and the envelope returns paths.
*Why:* Claude Code warns above 10,000 tokens and truncates at 25,000
(https://code.claude.com/docs/en/mcp).

**AGI-5.7** Execution errors return a result with `isError: true` whose
content is the error document (AGI-4.3). Protocol errors (unknown tool,
malformed request) stay JSON-RPC errors.
*Why:* the agent sees and repairs execution errors; the hint and allowed
values make one retry sufficient.

**AGI-5.8** `--allow-dir DIR` (repeatable) restricts every option with
`path_role` and the default store root (DEV-19.3); outside paths raise
`forbidden`. `--allow-writes` enables writing tools; without it they run in
`check` mode or are hidden. `--tools <families>` limits exposed tools.

**AGI-5.9** Each server exposes the catalog as the tools `<tool>_commands_list`
(catalog summary) and `<tool>_commands_schema` (one command's schema), the
`operation_id`s of `<tool> commands list` and `<tool> commands schema`
(AGI-5.2), and MAY expose AGENTS.md and the catalog as resources and typical
flows as prompts. One or two entry tools MAY set
`_meta["anthropic/alwaysLoad"] = true`.
*Why:* tools are model-controlled and always reachable; resources and prompts
depend on client support.

**AGI-5.10** Server instructions are English and stay within the budget of
DOC-1.7; they state the relations between tools, the required order (discover →
check → run → read), limits and licences, and neither duplicate tool
descriptions nor market.
*Why:* instructions raise correct workflow use
(https://blog.modelcontextprotocol.io/posts/2025-11-03-using-server-instructions/);
Claude Code truncates them at 4,096 characters.

**AGI-5.11** Cold start and `tools/list` take under 5 seconds: heavy imports
(GDAL, rasterio, pyarrow, pandas) are lazy. Long operations send progress
notifications when the client provides a progress token. Network concurrency
is bounded per server.
*Why:* client connection timeouts are around 5–10 seconds.

**AGI-5.12** Each server defines a `core` family of at most 10 tools covering
the main tasks, selectable with `--tools core`.
*Why:* local models have no tool search and degrade with large tool lists.

**AGI-5.13** The gate starts the server with an MCP SDK client and checks:
tool names (AGI-5.2), annotations, schemas and `outputSchema`; descriptions,
instructions and the default page against DOC-1.7; the cold start of
AGI-5.11; one read-only call; one validation error (`isError: true`, registry
code, hint).

---

## 6. REST API (projects with a server)

**AGI-6.1** Where the project has a command catalog, its operations are
exposed at `/api/v1/<group>/<verb>`, each command's route being the `rest` of
its catalog entry (`{method, path, key}`, `null` for a command the server
does not serve); `GET` for read-only, `POST` for writing and for a read-only
command whose inputs a URL cannot carry (an object such as a geometry or a
network, a long array such as a series), which stays read-only and needs no
key; a route released as `GET` keeps its method (REL-1.1), and such an input
comes with a new command. `?check=true` for plans; the response body is the
result envelope. `server`, `jobs` and `docs` are reserved and never a catalog
group.
A server's map tiles are OGC API – Tiles under `/ogcapi/` (AGI-6.9), never a
group or a route of `/api/v1`.
An option with `path_role` is local: a server refuses it with `forbidden` and
takes the option's inline form.
*Why:* a geometry or a series does not fit a query string; a proxy reads each
route and its access from the catalog, not from a list of its own (ECO-095).

**AGI-6.2** OpenAPI 3.1 at `/api/v1/openapi.json` (also at `/openapi.json`
where a release served it there). Its `servers` URL is relative and resolves,
from the address the document is served at, to `/api/v1` (`../v1` at
`/api/v1/openapi.json`), and its paths are relative to that base, never
repeating `/api/v1`, so that it reads right behind a prefix. Every operation
that needs a credential names it in `security`, with its scheme under
`securitySchemes`: `X-API-Key` and `X-Admin-Key` each an `apiKey` in `header`,
a client's key (AGI-6.13) HTTP `bearer`, a session cookie an `apiKey` in
`cookie` with the CSRF header its writes need; each mechanism is a scheme of
its own, and none is replaced by another for the document's sake. Where the
project has a command catalog, `operationId` equals the catalog `operation_id`;
every operation has `summary`, `description` (with when/when-not), parameter
descriptions, examples and documented error responses. FastAPI uses
`generate_unique_id_function` to emit catalog ids. A path or a path parameter
renamed in the document while the served URL stays is no breaking change
(REL-1.1); the CHANGELOG names it for generated clients.
*Why:* FastAPI's default ids (`read_items_items__get`) are meaningless to
agents and generators; a base that repeats `/api/v1` sends a generated client
to a path no server has (ECO-120).

**AGI-6.3** Errors are `application/problem+json` (RFC 9457) with `type`
(URL of the registry entry), `title`, `status`, `detail`, `instance`, plus
`code`, `hint`, `details`, and `errors[]` with JSON Pointers for validation.
HTTP status from the registry.

**AGI-6.4** Human text in responses follows `Accept-Language` (English when
the header is absent, AGI-9.2); `Content-Language` in responses; machine
fields unaffected.

**AGI-6.5** Pagination by opaque cursor; a run that changes something on the
server requires authentication (AGI-6.8); rate limits return `rate_limited`
(429).

**AGI-6.6** A contract test validates the OpenAPI 3.1 document and checks that
it agrees with the catalog.

**AGI-6.7** Every server answers `GET /api/v1/server` with `nogat-server/1`
(`schemas/exchange/server-1.schema.json`), one entry for itself: its tool,
version, API majors with their bases (`{"1": "../v1"}`, relative to the
document, so that it reads right behind any prefix), capabilities in its own
words and, where it has them, its OGC API, instance and lines. A server with a
command catalog serves its `commands list` at `/api/v1/commands/list`, each
entry with its `rest` as served. A front answers the same document on every
host it serves, from its last refresh: one entry per service of the deployment,
the host's own first with references relative to the document and the others
absolute, each with the tool's fields and the front's `gui`, `terms` and
`state`; on an address of its own, which serves no GUI, every entry is
absolute. A second computation that a GUI's page calls is served at
`/<tool>/api/v1/` of the GUI's host, its entry's `api` naming that base. A
tool's own server names no `gui` and no `terms`. The document describes a
server; whether it is alive is `/health` (AGI-6.11), which a monitor checks
instead.
*Why:* one request at one address finds every service, whether the address is a
tool's own server or a front (ECO-094, ECO-095, ECO-120).

**AGI-6.8** The catalog decides the access and caching of each command as
the server serves it, in the tool's server and again in a proxy:

| Command as served | Access | A proxy caches |
|---|---|---|
| read-only, no `network` | public | by the tool's `Cache-Control`, `ETag` and `Vary`, `public` answers only |
| read-only, `network` | public only through the tool's own cache of the provider, a snapshot or a cache per key of bounded age; never one provider request per client request | at most for the cache's remaining life |
| a plan, `POST …?check=true` of a command that is its own `check` | public where the tool serves plans, under its limits | no |
| a run whose `rest.key` is true | the tool's key in `X-API-Key`, compared in constant time, `401 unauthorized` without it, the key read from `<config>/nogat/keys/<tool>-api.key` first, then from the file `<TOOL>_API_KEY_FILE` names, never from an environment value (DEV-13.1, DEV-18.4); a tool MAY refuse such a run whatever the key | no |
| `destructive` | the key and the command's own `force` | no |

`rest.key` is true when a run changes something on the server (its store, its
files) or the tool keeps a read-only command for its operator (a heavy one);
absent, it follows `effects.read_only`. A command whose only writes go to
options with `path_role` is read-only on a server and answers inline or as an
attachment (DEV-19.21). A front keeps no tool's key and passes none: a run
whose `rest.key` is true answers `403 forbidden`, reason `public_read_only`, at
the front and at a tool serving a front (AGI-6.13), which answers a `network`
command from its cache of the provider only (the table's second row).

A tool declares for each source how long its server keeps an answer, counted
from the request to the provider. The provider's written terms decide where
they set a time or forbid a copy. Where they were read and say nothing, current
data are asked for again after 10 minutes and served for at most an hour, with
the time they were fetched, an answer read per station for 10 minutes, and
lists of stations, indexes and capabilities for a day. A `Cache-Control` of the
provider is no term, but terms that point to it make it one. A source whose
terms nobody has read, or that are shown only to an account's holder, is not
kept and no public server serves it. The declaration permits no serving: that
stays the operator's setting per source (DEV-20.8).
*Why:* a public server must neither spend a provider's quota per visitor nor
let a visitor write; the catalog already knows which command does which
(ECO-095); silence of the terms forbids no copy, and asking a provider once per
visitor is what providers forbid; an hour bridges an outage without passing old
data off as current (ECO-128).

**AGI-6.9** A server listens on 127.0.0.1, or on its compose network in a
container, and takes the client's address and scheme only from
`X-Forwarded-For` and `X-Forwarded-Proto` sent by a trusted proxy, set by one
setting, `127.0.0.1` by default; of `X-Forwarded-For` it takes the right-most
address that is no trusted proxy. It writes relative `Location` headers and
links (a job's `Location: jobs/<id>`), so that its documents read right behind
any prefix, but the links of OGC API, which are absolute: it builds them from
the request's `Host`, its scheme and the prefix a trusted proxy sends in
`X-Forwarded-Prefix`, read only where a setting says that the proxy sets it,
empty without it, never from `X-Forwarded-Host`, so that they name the address
its client used. A server serves its OGC API under `/ogcapi/` of its own host,
its map tiles as OGC API – Tiles (AGI-6.1), and keeps it there for work on one
computer. Each collection's id is unique in the ecosystem and registered in
`ecosystem.yaml` (`interfaces.ogcapi`), so that a front may serve the
collections of several servers at one address: it composes the landing page,
`conformance`, the union of their classes, and `collections`, the union of
their lists, from the servers' own, their links naming that address; it passes
`/ogcapi/collections/<id>` and every path below it unchanged to the server that
owns `<id>`, drops the collections of a server that does not answer, and
rewrites no answer. It limits each client to `request_limit` requests in
`request_window` seconds (300 in 60 by default; `429 rate_limited` with
`Retry-After` above), a client being an IPv4 address or an IPv6 /64 network,
and keeps its own logs (DEV §12) and an empty CORS. A deployment's proxy sets
or clears `X-Forwarded-For`, `X-Forwarded-Proto` and `X-Forwarded-Prefix`
itself, since most pass on what their client sent. A server serving a front
(AGI-6.13) takes no client address: it counts each client key as one client
under its `request_limit` and `request_window`, which the deployment sizes for
the front's whole traffic, ignores `X-Forwarded-For`, and takes
`X-Forwarded-Proto` and `X-Forwarded-Prefix` from an authenticated request
only.

Without a key file it answers only for the hosts it knows, whatever the port:
`localhost`, the loopback addresses and those its settings name, such as the
addresses of its own pages; a request for another `Host` answers
`403 forbidden`, reason `invalid_host`. It takes no write from a page of
another site: a method other than `GET`, `HEAD` and `OPTIONS`, or a WebSocket,
answers `403 forbidden`, reason `cross_site`, when it carries
`Sec-Fetch-Site: cross-site` or, where that header is absent or `same-site`, an
`Origin` that is none of those hosts. A program that sends no `Host`, `Origin`
or `Sec-Fetch-Site` passes, and `/health` answers for any name (AGI-6.11). A
request with a client's key (AGI-6.13) is checked for neither, since no page
holds the key: the front checks both for its visitors.

With a key file and without, the body of a `POST` is `application/json` or of
another type the server names, else `400 validation_error`, reason
`content_type`, and a path with a control character answers `404 not_found`,
reason `unknown_route`, before any key or run is checked. A WebSocket the
server refuses is closed before it is accepted.
*Why:* a client's limit counts per client only when the address comes from the
one proxy in front; a proxy that rewrites no body needs relative links, while
QGIS follows an OGC API `href` as it comes, so a server builds it from the
address its client used, at its own host and at a front's alike (ECO-095,
ECO-120); a page of any site can make a person's browser read a server on their
computer or network under a name of its own, or write to it, one IPv6
subscriber holds a whole /64, and a router may take `run%0A` for `run`
(ECO-127).

**AGI-6.10** A command whose run can outlast a request carries `long: true`
in its catalog and is served as a job, `nogat-job/1`
(`schemas/exchange/job-1.schema.json`):

- `POST /api/v1/jobs` with `{"command": "<group> <verb>", "options": {…}}`,
  access as AGI-6.8 gives that command, answers `202`, `Location:
  jobs/<id>` and the job's document;
- `GET /api/v1/jobs/<id>`, whose path parameter is `job_id` in OpenAPI
  (`/jobs/{job_id}`), answers it: `id`, `tool`, `command`, `state`
  (`queued`, `running`, `succeeded`, `partial`, `failed`, `interrupted`,
  `cancelled`), `progress` (`done`, `total`), `created_at`, `started_at`,
  `finished_at`;
- `GET /api/v1/jobs/<id>/result` answers, once the job has ended, what the
  command's synchronous route would, and before that `409 conflict`, reason
  `job_running`;
- `POST /api/v1/jobs/<id>/cancel` answers `202`; `GET
  /api/v1/jobs/<id>/events`, server-sent events resumed after
  `Last-Event-ID`, MAY be served.

The id holds 128 random bits and is the only way to a job; an ended job stays
at least an hour, then answers `404 not_found`, reason `job_expired`; a result
of a person's choices is held in memory only (ECO-059); a restart ends a
running job `interrupted`; each client has at most `job_limit` active jobs on a
server, 2 by default, a setting of the server that holds for each client key on
its own (AGI-6.13); a front, one client, keeps each person to 2, and the
deployment sizes the server's `job_limit` for the front's whole traffic. A
route released with an answer within the request keeps it (REL-1.1); a route
first released after ECO-095 MAY serve a command only as a job, its synchronous
form answering `409 conflict`, reason `run_as_job`.
*Why:* a run longer than a proxy waits ends in a `504` (Hydrograf's 150 s
hydrograph behind nginx's 120 s); one contract on Archiwista's model lets every
client and Latarnik follow a job alike (ECO-095).

**AGI-6.11** Every HTTP server of the ecosystem, a tool's REST server and a
GUI's server alike (DEV-15.21), answers `GET` and `HEAD` `/health` at the root
it serves (under a mount prefix, `<prefix>/health`) without authentication,
with `Cache-Control: no-store` and a JSON object naming at least `status` and
the server's `version`; `status` is `ok` or `failed`:

- `200` with `status: "ok"`, as `{"status": "ok", "app": "<tool>",
  "version": "<version>"}`;
- `503` with `status: "failed"` and a `reason`, a snake_case code naming what
  failed (ERR-1), as `{"status": "failed", "app": "<tool>", "version":
  "<version>", "reason": "<reason>"}`; never an exception's text, which goes
  to the application log (DEV-12.4).

`failed` is only for a dependency the server owns and cannot answer without,
its database or its store, which it MAY check; it reads none of the tool's data
and calls no provider and no other tool. Another tool or a provider being down
is no failure of the server: `/health` stays `ok`, and a request that needs it
answers `source_unavailable` (AGI-6.3). A front such as Latarnik, which routes
the tools' servers, uses the same words: `ok`, `failed` with a `reason` for a
dependency it owns, and `source_unavailable` on a request for a tool behind it
that does not answer. A front answers `/health` on each GUI's host it serves
for that GUI, from its last check of the GUI's computations, reading and
calling nothing at the time: `200` with `status: "ok"` while each is reachable
and of a version, API major and commands its page supports, else `503` with
`Retry-After`, `status: "failed"` and a `reason`, `unreachable` or
`unsupported`. The computations a GUI's page needs are dependencies the front
owns for that host, since it cannot answer the page without them; a tool such a
computation calls is not, since its absence keeps that computation's `/health`
`ok` and answers `source_unavailable` on the request. On an address of its own,
which serves no GUI, a front answers its own state. `/health` is not rate
limited and is logged as any other request (DEV-12.4). An uptime monitor checks
this path, never `/api/v1/server` (AGI-6.7), a page or a command's route; a
server's richer state, if it has one, lives at another path.
*Why:* each server was checked at a different address (a page, `/api/session`,
`/api/terms`, `/health`), and the address of discovery is cached and heavier
than a liveness check; one path lets a monitor treat every service alike. A
server that answered `failed` because a tool it calls was down would take down
with it every page in front of it that works without that tool (ECO-118).

**AGI-6.12** Every REST server shows its OpenAPI document (AGI-6.2) to a
person in one page, the kit's
([design/](../design/README.md#api-page-of-a-rest-server)): Nogat's
`design/kit/nogat-api-docs.html` with `nogat-api-docs.js` and
`nogat-api-docs.css`, copied byte for byte (DEV-15.6; a tool on Szkarpawa
serves Szkarpawa's copy) and answered as they are:

| Request | Answer |
|---|---|
| `GET /api/v1/docs/` | `200`, `nogat-api-docs.html`, `text/html; charset=utf-8` |
| `GET /api/v1/docs/nogat-api-docs.js` | `200`, the file, `text/javascript; charset=utf-8` |
| `GET /api/v1/docs/nogat-api-docs.css` | `200`, the file, `text/css; charset=utf-8` |
| `GET /api/v1/docs` | `308`, `Location: docs/` |
| a documentation page a release served (`/docs`, `/redoc`, `/api/docs`) | `308`, a relative `Location` that resolves to `/api/v1/docs/` |

The page finds its two files and `../openapi.json` by relative addresses,
so it reads right under any prefix (AGI-6.9). The three files are answered
with `Cache-Control: no-cache` and a `Content-Security-Policy` that names
no other origin (`default-src 'self'` suffices), need no authentication and
are no operation of the document; the page reads the document with its
origin's cookies, so the document keeps its own access. The page loads
nothing from another server and calls no operation, and the server serves
no other documentation page (Swagger UI, ReDoc).
*Why:* a person met another page on each server, or only JSON, and
Obserwator's Swagger UI and ReDoc came from a CDN, so its server sent no
CSP; one small page of the kit draws every document alike, under the CSP
`'self'` and behind any proxy (ECO-119).

**AGI-6.13** A server that serves a front, such as Latarnik (ECO-120), or a
tool that calls it serves each of them over an authenticated link only, as a
client with a key of its own. Its clients' keys are one key file, read from
`<config>/nogat/keys/<tool>-front.key` first, then from the file
`<TOOL>_FRONT_KEY_FILE` names, never from an environment value (DEV-13.1,
DEV-18.4): one line per key, the client's name, a space and the key, the name
the front's (`latarnik`) or the calling tool's, in lower case, and a client on
two lines while its new key replaces the old. With that file, every request but
`/health` carries `Authorization: Bearer <key>`, compared in constant time with
each key of the file; without it, or with a key the file does not hold, the
server answers `401 unauthorized`, reason `front_key_missing` or
`front_key_invalid`, with `WWW-Authenticate: Bearer`, and no log holds a key. A
deployment's network edge that forwards requests to such a server, an
operator's included, is one more client of its key file, with a key of its own.
A key is 32 random bytes written as 64 hexadecimal characters, one per client,
server and deployment, in a file of mode `0600`; a client reads its key the
same way, from the file of the same name and form in its own configuration, and
sends the key of the last line that names it. Each key is one client of the
server (AGI-6.9, AGI-6.10); it grants what the public may do (AGI-6.8) and
never a run whose `rest.key` is true. The link runs over loopback, a private
network the deployment controls such as a WireGuard tunnel, or TLS, never plain
HTTP across a network the deployment does not control, and with a key file the
server listens on the link's address only. A Python server does this with
Tuga's layer, which works in any ASGI server, and a front or a calling tool
sends its key with Tuga's client (ECO-120); a server with a key file runs
Tuga's conformance suite against itself. Without a key file a server serves as
before, on 127.0.0.1.
*Why:* a computation may run on another host or network than its front; the key
proves the one claim a tool needs, that a request is the front's or a named
tool's, while a person's identity ends at the front; a tool calling another is
a client with its own key and limits, so that the front's traffic and a
caller's never queue behind each other (ECO-120).

---

## 7. Python library

**AGI-7.1** The public API is exactly `__all__` of the top-level package and of
each module the project names public: its `library.json` lists that module with
its names (AGI-4.5) and USAGE says what it is for. A module is named public
only where the top level cannot hold its names without loading what most
callers do not need (test helpers, the hooks of a server, a client with its own
extra), and importing the top level loads none of them. Everything else is
private and changes without notice. A contract test imports every name of each
`__all__` and type-checks a consumer snippet with mypy.
*Why:* one top level holding every helper would load them for everyone
(ECO-126).

**AGI-7.2** One public function per catalog command, keyword-only arguments
named as catalog options, typed, returning document objects (AGI-4.4), raising
`<Project>Error` subclasses with registry codes.

**AGI-7.3** Importing the package performs no network access, no file writes
and no heavy imports.

**AGI-7.4** Async variants, when provided, use the same name with an `a`
prefix or an `aio` submodule, consistently within a project.

---

## 8. AGENTS.md and llms.txt generation

**AGI-8.1** Both files are rendered by `<tool> commands guide` from templates
in `src/<package>/_data/agents/` (English) with blocks filled from the
catalog, error registry and typical flows (DOC §4, DOC §5).

**AGI-8.2** `<tool> commands guide --format agents-md-block` prints a compact
block (budget DOC-1.7) for consumer repositories, delimited by
`<!-- BEGIN <tool> -->` and `<!-- END <tool> -->`; `--inject PATH` replaces
the block in a consumer's AGENTS.md idempotently.
*Why:* an agent working in another repository never loads this repository's
AGENTS.md; injection is the delivery channel
(https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals).

**AGI-8.3** Nogat's AGENTS.md links each tool's AGENTS.md from its routing
table (HUB-4.3); the blocks of AGI-8.2 are for consumer repositories.

---

## 9. Languages

**AGI-9.1** Catalog texts are authored in English; Polish translations are
stored next to them (`i18n.pl`) and used for human-readable output.

**AGI-9.2** Machine output is English: `--json` output, the error document
on the last stderr line, MCP results, descriptions and instructions, REST
responses without `Accept-Language` (AGI-6.4), AGENTS.md, llms.txt and
OpenAPI. Human-readable output (CLI without `--json`, UI) follows the key
`lang` of DEV-18.1 (default `pl`) and the option `--lang`.
*Why:* end users are Polish (ECO-005); agents read English and must get the
same text whatever the user's setting (ECO-042).

**AGI-9.3** Inputs with Polish names (stations, municipalities, rivers) are
matched case- and diacritic-insensitively; on no match the error lists close
candidates.
*Why:* agents often drop diacritics.

---

## 10. Discoverability metadata

**AGI-10.1** `pyproject.toml` has a `description` (the 200-character form of
DOC-2.3, budget DOC-1.7), at least 5 `keywords`, classifiers including
`Typing :: Typed` and, where relevant, `Topic :: Scientific/Engineering :: GIS`
or `Hydrology`, and `[project.urls]` with `Homepage`, `Source`,
`Documentation`, `Changelog`, `Issues`; the built distribution passes
`twine check`.
*Why:* PyPI metadata is indexed by package search and agents
(https://packaging.python.org/en/latest/specifications/well-known-project-urls/).