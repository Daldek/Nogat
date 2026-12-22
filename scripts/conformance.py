"""The conformance checker of the standard (ECO-123): rules over committed snapshots.

`uv run scripts/ecosystem.py conformance` reads each project's committed
`interface/` (AGI-4.5) and tree at a git ref, never running the project, and
reports findings of the `NC-*` rules as one `nogat-conformance/1` document
inside `nogat-result/1`. It runs at a candidate's member commits, outside
Nogat's gate; the gate runs only the tests of this module, on fixtures.

This module holds the logic: reading a tree at a ref, the rule interface, the
rules, the document, the API and CLI comparison tables (ECO-124) and the copies
a project must hold with the plan of `ecosystem.py sync` (DEV-15.6, CMP-8.1).
`ecosystem.py` resolves the projects, refs and candidates and prints.
"""

from __future__ import annotations

import json
import re
import subprocess
import tomllib
from collections.abc import Callable, Iterable, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Any, Protocol

INTERFACE = "interface"
MEMBERS = (
    "catalog.json",
    "cli.json",
    "mcp.json",
    "openapi.json",
    "routes.json",
    "library.json",
    "config.json",
    "errors.json",
    "calls.json",
)


class ConformanceError(Exception):
    """A tree that cannot be read; `code` is a code of the error registry."""

    def __init__(self, code: str, message: str, reason: str) -> None:
        super().__init__(message)
        self.code, self.message, self.reason = code, message, reason


# --- reading a project at a ref, never running it ----------------------------------


def _git(directory: Path, *args: str) -> bytes:
    done = subprocess.run(
        ["git", "-C", str(directory), *args], capture_output=True, check=False
    )
    if done.returncode:
        why = done.stderr.decode("utf-8", "replace").strip().splitlines()[-1:]
        raise ConformanceError(
            "not_found",
            f"{directory}: git {' '.join(args)}: {why[0] if why else done.returncode}",
            "git_failed",
        )
    return done.stdout


@dataclass
class Tree:
    """A project's files at a git ref, read with git alone (no checkout)."""

    directory: Path
    ref: str
    _paths: list[str] | None = field(default=None, repr=False)

    @property
    def commit(self) -> str:
        """Return the full commit the ref names."""
        return (
            _git(self.directory, "rev-parse", f"{self.ref}^{{commit}}").decode().strip()
        )

    def paths(self) -> list[str]:
        """Every file of the tree at the ref, sorted."""
        if self._paths is None:
            out = _git(self.directory, "ls-tree", "-r", "-z", "--name-only", self.ref)
            self._paths = sorted(p for p in out.decode("utf-8").split("\0") if p)
        return self._paths

    def read(self, path: str) -> bytes | None:
        """Return the bytes of `path` at the ref, or None when the tree lacks it."""
        if path not in self.paths():
            return None
        return _git(self.directory, "show", f"{self.ref}:{path}")

    def has_snapshot(self) -> bool:
        """Return whether the tree holds `interface/`."""
        return any(p.startswith(f"{INTERFACE}/") for p in self.paths())

    def member(self, name: str) -> Any | None:
        """Return a parsed `interface/<name>`, or None when the snapshot lacks it."""
        data = self.read(f"{INTERFACE}/{name}")
        return None if data is None else json.loads(data)


# --- findings, rules and the document ---------------------------------------------


@dataclass(frozen=True, order=True)
class Finding:
    """One finding: rule id, project, stable id, its place and the standard's rule.

    `id` is stable across runs (an operation id, an option, a route, a file
    name), so a baseline can name it; `outside` marks an outside consumer's
    finding against a producer version newer than its pin (ECO-123).
    """

    project: str
    rule: str
    id: str
    code: str
    place: str
    standard: str
    message: str
    outside: bool = False

    def document(self) -> dict[str, Any]:
        """Return the finding as a JSON object."""
        data: dict[str, Any] = {
            "rule": self.rule,
            "project": self.project,
            "id": self.id,
            "code": self.code,
            "place": self.place,
            "standard": self.standard,
            "message": self.message,
        }
        if self.outside:
            data["outside"] = True
        return data


@dataclass
class Target:
    """A project to check: its registry entry and its tree at a ref."""

    project: Mapping[str, Any]
    tree: Tree

    @property
    def name(self) -> str:
        """Return the project's name."""
        return str(self.project["name"])


class Rule(Protocol):
    """A rule of the checker: an `NC-*` id and a check of one target."""

    id: str

    def check(self, target: Target, context: Context) -> list[Finding]:
        """Return the findings of the rule on one target."""


@dataclass
class Context:
    """What every rule may read besides its target: the registry and the targets."""

    registry: Mapping[str, Any]
    targets: Sequence[Target] = ()

    def outside_consumer(self, project: str) -> bool:
        """Whether the registry lists `project` in `outside_consumers` (REL-5.3)."""
        return project in (self.registry.get("outside_consumers") or [])


class NoSnapshot:
    """NC-SCHEMA's first case: a ref without `interface/` (AGI-4.5)."""

    id = "NC-SCHEMA"

    def check(self, target: Target, context: Context) -> list[Finding]:
        """Return `no_snapshot` when the ref has no `interface/`."""
        if target.tree.has_snapshot():
            return []
        return [
            Finding(
                project=target.name,
                rule=self.id,
                id="interface",
                code="no_snapshot",
                place=f"{target.tree.ref}:{INTERFACE}/",
                standard="AGI-4.5",
                message="no committed interface/ snapshot at this ref",
            )
        ]


# --- the copies a project must hold (NC-COPIES, `sync`) ---------------------------


@dataclass(frozen=True)
class Required:
    """A file a project must hold: its name, Nogat's source, how it is made."""

    name: str
    source: str | None  # Nogat's path, None for a generated file never copied
    computes_only: bool = False
    place: str | None = None  # a fixed path in the project, else anywhere by name

    @property
    def copied(self) -> bool:
        """Return whether the file is a copy of Nogat's, not generated."""
        return self.source is not None


SOURCES = {
    "commands-1.schema.json": "schemas/agent/commands-1.schema.json",
    "command-list-1.schema.json": "schemas/agent/command-list-1.schema.json",
    "result-1.schema.json": "schemas/agent/result-1.schema.json",
    "error-1.schema.json": "schemas/agent/error-1.schema.json",
    "error_registry.json": "standards/error_registry.json",
    "card-1.schema.json": "schemas/formula/card-1.schema.json",
    "nogat_formulas.py": "standards/reference/nogat_formulas.py",
    "tokens.css": "design/tokens.css",
}


def _on_szkarpawa(project: Mapping[str, Any]) -> bool:
    """Tell whether a tool is built on Szkarpawa, which carries its copies."""
    return any(
        isinstance(edge, Mapping) and edge.get("project") == "Szkarpawa"
        for edge in project.get("depends_on") or []
    )


def _emits(project: Mapping[str, Any], kind: str) -> bool:
    name = str(project["name"]).lower()
    return any(
        isinstance(item, Mapping) and item.get("id") == f"{name}-{kind}/1"
        for item in project.get("provides") or []
    )


def required_copies(project: Mapping[str, Any]) -> list[Required]:
    """Return the copies DEV-15.6 and CMP-8.1 require of a project, by its entry.

    A `tool` not built on Szkarpawa holds the agent schemas `commands-1`,
    `result-1` and `error-1` with `error_registry.json`, and
    `command-list-1` when it emits `<tool>-command-list/1`; a GUI (an `app`, or
    a `gui` interface) holds `tokens.css` (DEV-15.3). With `computes: true` a
    project holds the generated `docs/FORMULAS.md` (CMP-2.6), never copied,
    and, unless built on Szkarpawa, `nogat_formulas.py` and `card-1.schema.json`
    (CMP-8.1).
    """
    profiles = set(project.get("profiles") or [])
    szkarpawa = _on_szkarpawa(project)
    names: list[tuple[str, bool]] = []
    if "tool" in profiles and not szkarpawa:
        names += [
            ("commands-1.schema.json", False),
            ("result-1.schema.json", False),
            ("error-1.schema.json", False),
            ("error_registry.json", False),
        ]
        if _emits(project, "command-list"):
            names.append(("command-list-1.schema.json", False))
    if "app" in profiles or "gui" in (project.get("interfaces") or {}):
        names.append(("tokens.css", False))
    required = [Required(n, SOURCES[n], computes_only=c) for n, c in names]
    if project.get("computes"):
        if not szkarpawa:
            required += [
                Required("nogat_formulas.py", SOURCES["nogat_formulas.py"], True),
                Required("card-1.schema.json", SOURCES["card-1.schema.json"], True),
            ]
        required.append(Required("FORMULAS.md", None, True, place="docs/FORMULAS.md"))
    return sorted(required, key=lambda r: r.name)


def _ignored(path: str) -> bool:
    parts = PurePosixPath(path).parts
    return bool(parts) and parts[0] in {"tests", "test", ".venv", "node_modules"}


def holding(tree_paths: Iterable[str], required: Required) -> list[str]:
    """Return the paths of a tree holding a required file (by name or place)."""
    if required.place is not None:
        return [p for p in tree_paths if p == required.place]
    return [
        p
        for p in tree_paths
        if PurePosixPath(p).name == required.name and not _ignored(p)
    ]


class Copies:
    """NC-COPIES: each reference copy the project's entry requires is in its tree.

    It reads the whole tree at the ref, so a copy that was never added is found
    missing (`missing_copy`); a copy that is behind or modified stays a finding
    of `drift`.
    """

    id = "NC-COPIES"

    def check(self, target: Target, context: Context) -> list[Finding]:
        """Return `missing_copy` for each required file the tree lacks."""
        paths = target.tree.paths()
        findings = []
        for required in required_copies(target.project):
            if holding(paths, required):
                continue
            how = "generated (CMP-2.6)" if not required.copied else "copied (DEV-15.6)"
            findings.append(
                Finding(
                    project=target.name,
                    rule=self.id,
                    id=required.name,
                    code="missing_copy",
                    place=f"{target.tree.ref}:{required.place or required.name}",
                    standard="CMP-8.1" if required.computes_only else "DEV-15.6",
                    message=f"{required.name} is required and {how}, but absent",
                )
            )
        return findings


RULES: dict[str, Rule] = {rule.id: rule for rule in (NoSnapshot(), Copies())}


def check(
    targets: Sequence[Target],
    registry: Mapping[str, Any],
    *,
    rules: Mapping[str, Rule] | None = None,
    only: str | None = None,
) -> list[Finding]:
    """Run the rules (or the one `only` names) on every target; sorted findings.

    A target without `interface/` gets `no_snapshot` and only the rules that
    read its tree, not its snapshot (NC-COPIES).
    """
    rules = dict(rules or RULES)
    if only is not None:
        if only not in rules:
            raise ConformanceError(
                "validation_error", f"unknown rule {only}", "unknown_rule"
            )
        rules = {only: rules[only]}
    context = Context(registry=registry, targets=targets)
    findings: list[Finding] = []
    for target in targets:
        snapshot = target.tree.has_snapshot()
        for rule in rules.values():
            if not snapshot and rule.id not in ("NC-SCHEMA", "NC-COPIES"):
                continue
            findings += rule.check(target, context)
    return sorted(set(findings))


# --- baselines: known findings that may only shrink (ECO-123) --------------------

BASELINES = "conformance/baseline"


@dataclass(frozen=True, order=True)
class BaselineEntry:
    """A known finding: rule, project and stable id, and what removes it."""

    project: str
    rule: str
    id: str
    code: str
    remove_with: str

    @property
    def key(self) -> tuple[str, str, str]:
        """Return what a finding must share to match the entry."""
        return (self.project, self.rule, self.id)

    def document(self) -> dict[str, str]:
        """Return the entry as a JSON object, as a baseline file holds it."""
        return {
            "rule": self.rule,
            "id": self.id,
            "code": self.code,
            "remove_with": self.remove_with,
        }


def read_baseline(project: str, text: str | None) -> list[BaselineEntry]:
    """Return the entries of `conformance/baseline/<project>.json` (none if absent)."""
    if text is None:
        return []
    data = json.loads(text)
    if (
        data.get("schema") != "nogat-conformance-baseline/1"
        or data.get("project") != project
    ):
        raise ConformanceError(
            "data_error",
            f"{BASELINES}/{project}.json: not a baseline of {project}",
            "invalid_baseline",
        )
    entries = []
    for item in data.get("entries", []):
        if not str(item.get("remove_with", "")).strip():
            raise ConformanceError(
                "data_error",
                f"{BASELINES}/{project}.json: {item.get('rule')} {item.get('id')} "
                "names nothing that removes it",
                "invalid_baseline",
            )
        entries.append(
            BaselineEntry(
                project, item["rule"], item["id"], item["code"], item["remove_with"]
            )
        )
    return sorted(entries)


def baseline_text(project: str, entries: Iterable[BaselineEntry]) -> str:
    """Return a baseline file: sorted entries, stable bytes."""
    document = {
        "schema": "nogat-conformance-baseline/1",
        "project": project,
        "entries": [e.document() for e in sorted(set(entries))],
    }
    return json.dumps(document, ensure_ascii=False, indent=2) + "\n"


@dataclass
class Outcome:
    """Findings against the baselines: new, known, outside, and stale entries."""

    new: list[Finding]
    known: list[Finding]
    outside: list[Finding]
    stale: list[BaselineEntry]


def compare(
    findings: Sequence[Finding],
    baselines: Mapping[str, Sequence[BaselineEntry]],
    checked: Iterable[str],
) -> Outcome:
    """Sort findings by the baselines of the projects `checked`.

    An outside consumer's `outside` finding is listed apart and never matched
    or kept; a baseline entry no finding matches is stale (`to_remove`).
    """
    entries = {e.key: e for project in checked for e in baselines.get(project, [])}
    new, known, outside = [], [], []
    matched = set()
    for finding in findings:
        key = (finding.project, finding.rule, finding.id)
        if finding.outside:
            outside.append(finding)
        elif key in entries:
            known.append(finding)
            matched.add(key)
        else:
            new.append(finding)
    stale = sorted(e for k, e in entries.items() if k not in matched)
    return Outcome(new=new, known=known, outside=outside, stale=stale)


def conformance_document(
    targets: Sequence[Target],
    findings: Sequence[Finding],
    outcome: Outcome | None = None,
) -> dict[str, Any]:
    """Return the `nogat-conformance/1` document: the refs checked and every finding.

    A finding a baseline knows carries `known: true`; a stale baseline entry
    is listed under `to_remove`.
    """
    outcome = outcome or compare(findings, {}, ())
    known = set(outcome.known)
    return {
        "schema": "nogat-conformance/1",
        "projects": [
            {"name": t.name, "ref": t.tree.ref, "commit": t.tree.commit}
            for t in sorted(targets, key=lambda t: t.name)
        ],
        "findings": [
            {**f.document(), **({"known": True} if f in known else {})}
            for f in findings
        ],
        "to_remove": [{"project": e.project, **e.document()} for e in outcome.stale],
    }


def result_envelope(
    document: dict[str, Any],
    findings: Sequence[Finding],
    *,
    report: bool,
    version: str,
    outcome: Outcome | None = None,
    every: bool = False,
) -> tuple[dict[str, Any], int]:
    """Return `nogat-result/1` around the document, and the exit code (ERR §2).

    Each project is a unit: `failed` (code `data_error`, reason
    `nonconformant`) with a new finding, or, in the run on every project
    (`every`), with a stale baseline entry; a known or `outside` finding never
    fails. `report` lists the same and always exits 0.
    """
    outcome = outcome or compare(findings, {}, ())
    counts: dict[str, int] = {}
    for finding in outcome.new:
        counts[finding.project] = counts.get(finding.project, 0) + 1
    if every:
        for entry in outcome.stale:
            counts[entry.project] = counts.get(entry.project, 0) + 1
    items = []
    for project in document["projects"]:
        name = project["name"]
        if name in counts:
            items.append(
                {
                    "id": name,
                    "status": "failed",
                    "code": "data_error",
                    "reason": "nonconformant",
                    "message": f"{counts[name]} new finding(s) or stale entries",
                }
            )
        else:
            items.append({"id": name, "status": "ok"})
    if not counts:
        status, code = "ok", 0
    elif len(counts) < len(items):
        status, code = "partial", 10
    else:
        status, code = "failed", 11
    envelope = {
        "schema": "nogat-result/1",
        "tool": "nogat",
        "version": version,
        "command": "ecosystem conformance",
        "check": False,
        "status": status,
        "result": document,
        "items": items,
    }
    return envelope, 0 if report else code


def write_baseline_entries(
    project: str,
    current: Sequence[BaselineEntry],
    findings: Sequence[Finding],
    names: Sequence[tuple[str, str]],
    remove_with: str,
) -> list[BaselineEntry]:
    """Return the project's baseline with exactly the named findings added.

    `names` lists `(rule, id)` pairs; each must be a current finding of the
    project not marked `outside`. Nothing else enters the baseline.
    """
    if not remove_with.strip():
        raise ConformanceError(
            "validation_error",
            "--remove-with must name what removes the entries",
            "missing_option",
        )
    found = {
        (f.rule, f.id): f for f in findings if f.project == project and not f.outside
    }
    added = []
    for rule, stable in names:
        finding = found.get((rule, stable))
        if finding is None:
            raise ConformanceError(
                "not_found",
                f"{project}: no current finding {rule} {stable} to keep",
                "no_such_finding",
            )
        added.append(BaselineEntry(project, rule, stable, finding.code, remove_with))
    keep = {e.key: e for e in current}
    keep.update({e.key: e for e in added})
    return sorted(keep.values())


# --- members of a candidate --------------------------------------------------------


def candidate_members(text: str) -> dict[str, str]:
    """Return the commit of each member in a candidate's `members.toml` (REL-6.4)."""
    data = tomllib.loads(text)
    data.pop("runs", None)
    return {name: str(table["commit"]) for name, table in data.items()}


# --- the comparison tables (ECO-124) -----------------------------------------------


def _cell(text: object) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def _refs_table(targets: Sequence[Target]) -> list[str]:
    lines = ["| Project | Ref | Commit |", "|---|---|---|"]
    lines += [
        f"| {t.name} | `{t.tree.ref}` | `{t.tree.commit[:12]}` |"
        for t in sorted(targets, key=lambda t: t.name)
    ]
    return lines


def api_table(targets: Sequence[Target], label: str) -> str:
    """Markdown comparing every member's routes and OpenAPI paths, page routes too."""
    rows: list[tuple[str, str, str, str, str, str]] = []
    issues: list[str] = []
    for target in sorted(targets, key=lambda t: t.name):
        routes = target.tree.member("routes.json")
        openapi = target.tree.member("openapi.json") or {"paths": {}}
        documented = set(openapi.get("paths", {}))
        if routes is None:
            issues.append(f"{target.name}: no `routes.json` in its snapshot")
            continue
        http_paths = set()
        for app in routes.get("apps", []):
            for route in app.get("routes", []):
                path, kind = route["path"], route["kind"]
                methods = ",".join(route.get("methods", [])) or "–"
                in_api = "yes" if path in documented else "no"
                rows.append((target.name, app["name"], kind, methods, path, in_api))
                if kind == "http":
                    http_paths.add(path)
                if (
                    kind == "http"
                    and path.startswith("/api/")
                    and path not in documented
                ):
                    issues.append(
                        f"{target.name}: `{path}` serves the API but is absent "
                        "from its OpenAPI"
                    )
        for path in sorted(documented - http_paths):
            issues.append(f"{target.name}: OpenAPI path `{path}` has no route")
        if "/health" not in http_paths:
            issues.append(f"{target.name}: no `/health` route (AGI-6.11)")
    lines = [
        "# API comparison",
        "",
        (
            f"Generated by `uv run scripts/ecosystem.py conformance {label} --tables` "
            "from the members' committed `interface/` snapshots; do not edit."
        ),
        "",
        *_refs_table(targets),
        "",
        "| Project | App | Kind | Methods | Path | In OpenAPI |",
        "|---|---|---|---|---|---|",
    ]
    for project, app, kind, methods, path, in_api in sorted(rows):
        lines.append(
            f"| {project} | {app} | {kind} | {methods} | `{_cell(path)}` | {in_api} |"
        )
    lines += ["", "## Inconsistencies", ""]
    lines += [f"- {issue}" for issue in sorted(set(issues))] or ["None."]
    return "\n".join(lines) + "\n"


def cli_table(
    targets: Sequence[Target], label: str, vocabulary: Mapping[str, Any] | None = None
) -> str:
    """Markdown comparing every member's catalog operations and CLI commands."""
    shared = {
        name: entry["type"][name]
        for entry in (vocabulary or {}).get("options", [])
        for name in entry["names"]
    }
    rows: list[tuple[str, str, str, str]] = []
    issues: list[str] = []
    option_types: dict[str, set[tuple[str, str]]] = {}
    for target in sorted(targets, key=lambda t: t.name):
        cli = target.tree.member("cli.json")
        catalog = target.tree.member("catalog.json")
        commands: set[str] = set()
        for program in (cli or {}).get("programs", []):
            for command in program.get("commands", []):
                name = command["name"]
                full = name if name == program["name"] else f"{program['name']} {name}"
                commands.add(name)
                options = sorted(o["name"] for o in command.get("options", []))
                rows.append((target.name, "cli", full, " ".join(options) or "–"))
                for option in command.get("options", []):
                    option_types.setdefault(option["name"], set()).add(
                        (target.name, option["type"])
                    )
        for operation in (catalog or {}).get("commands", []):
            rows.append((target.name, "catalog", operation["name"], "–"))
            if cli is not None and operation["name"] not in commands:
                issues.append(
                    f"{target.name}: catalog operation `{operation['name']}` "
                    "has no CLI command of that name"
                )
        if cli is None:
            issues.append(f"{target.name}: no `cli.json` in its snapshot")
    for option, uses in sorted(option_types.items()):
        types = {kind for _, kind in uses}
        if len(types) > 1:
            listed = ", ".join(f"{p} {k}" for p, k in sorted(uses))
            issues.append(f"`{option}` has different types across tools: {listed}")
        if option in shared and any(kind != shared[option] for kind in types):
            issues.append(
                f"`{option}` is a shared option of type {shared[option]} (AGI-3.4), "
                f"used as {', '.join(sorted(types))}"
            )
    lines = [
        "# CLI comparison",
        "",
        (
            f"Generated by `uv run scripts/ecosystem.py conformance {label} --tables` "
            "from the members' committed `interface/` snapshots; do not edit."
        ),
        "",
        *_refs_table(targets),
        "",
        "| Project | Source | Command | Options |",
        "|---|---|---|---|",
    ]
    lines += [
        f"| {p} | {s} | `{_cell(c)}` | {_cell(o)} |" for p, s, c, o in sorted(rows)
    ]
    lines += ["", "## Inconsistencies", ""]
    lines += [f"- {issue}" for issue in sorted(set(issues))] or ["None."]
    return "\n".join(lines) + "\n"


TABLES = {"docs/API_COMPARISON.md": "api", "docs/CLI_COMPARISON.md": "cli"}


def comparison_tables(
    targets: Sequence[Target], label: str, vocabulary: Mapping[str, Any] | None = None
) -> dict[str, str]:
    """Both tables by their path in Nogat's `docs/`, from snapshots alone."""
    return {
        "docs/API_COMPARISON.md": api_table(targets, label),
        "docs/CLI_COMPARISON.md": cli_table(targets, label, vocabulary),
    }


# --- sync: the copies from a tag of the standard -----------------------------------

TOKENS_COMMENT = (
    "/* Copied from Nogat design/tokens.css at tag {tag} (commit {commit}, DEV-15.3). "
    "Do not edit here:\n   change Nogat, then copy again. */\n"
)
_LEADING_COMMENT = re.compile(rb"\A/\*.*?\*/\r?\n", re.DOTALL)
README = "schemas/nogat/README.md"


@dataclass(frozen=True)
class Write:
    """One file `sync` writes: the project's path, the bytes and their source."""

    path: str
    data: bytes
    source: str


def default_place(project: Mapping[str, Any], required: Required) -> str:
    """Where a copy goes when the project holds none yet."""
    if required.name == "nogat_formulas.py":
        return f"src/{str(project['name']).lower()}/nogat_formulas.py"
    if required.name == "tokens.css":
        return f"src/{str(project['name']).lower()}/gui/web/nogat/tokens.css"
    return f"schemas/nogat/{required.name}"


def plan_sync(
    project: Mapping[str, Any],
    project_paths: Sequence[str],
    read_source: Callable[[str], bytes],
    *,
    tag: str,
    commit: str,
    computes: bool = True,
) -> list[Write]:
    """Return the files `sync` writes into a project's checkout, README included.

    Each copy NC-COPIES requires, from Nogat's `tag`, byte for byte, to each
    path that already holds it or its default place; `tokens.css` gets
    DEV-15.3's comment naming the tag in place of any leading comment;
    `computes=False` leaves the computes-only copies out. The generated
    `schemas/nogat/README.md` lists what was copied.
    """
    writes: list[Write] = []
    for required in required_copies(project):
        if not required.copied or (required.computes_only and not computes):
            continue
        assert required.source is not None
        data = read_source(required.source)
        if required.name == "tokens.css":
            body = _LEADING_COMMENT.sub(b"", data, count=1)
            data = TOKENS_COMMENT.format(tag=tag, commit=commit[:7]).encode() + body
        for path in holding(project_paths, required) or [
            default_place(project, required)
        ]:
            writes.append(Write(path, data, required.source))
    writes.sort(key=lambda w: w.path)
    lines = [
        "# Copies of Nogat",
        "",
        (
            f"Generated by `uv run scripts/ecosystem.py sync {project['name']}` from "
            f"Nogat's tag `{tag}` (commit `{commit[:12]}`); do not edit. Each file "
            "is a byte-for-byte copy (DEV-15.6), `tokens.css` apart from its "
            "leading comment (DEV-15.3)."
        ),
        "",
        "| File | Source in Nogat |",
        "|---|---|",
        *[f"| `{w.path}` | `{w.source}` |" for w in writes],
    ]
    writes.append(Write(README, ("\n".join(lines) + "\n").encode(), "generated"))
    return writes


def apply_sync(directory: Path, writes: Sequence[Write], *, check: bool) -> list[str]:
    """Write the planned files into `directory`; return one line per file.

    Each line is `unchanged`, `would write` (with `check`) or `wrote`, then
    the path and its source. `check` writes nothing; nothing is committed.
    """
    lines = []
    for write in writes:
        target = directory / write.path
        if target.is_file() and target.read_bytes() == write.data:
            state = "unchanged"
        elif check:
            state = "would write"
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(write.data)
            state = "wrote"
        lines.append(f"{state} {write.path} ({write.source})")
    return lines
