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

import ast
import hashlib
import json
import re
import shlex
import subprocess
import tomllib
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path, PurePosixPath
from typing import Any, Protocol
from urllib.parse import urljoin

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

    def grep(self, pattern: str, glob: str = "*.py") -> list[str]:
        """Return the files at the ref whose text matches an extended regex."""
        done = subprocess.run(
            [
                "git",
                "-C",
                str(self.directory),
                "grep",
                "-l",
                "-E",
                pattern,
                self.ref,
                "--",
                glob,
            ],
            capture_output=True,
            check=False,
        )
        if done.returncode not in (0, 1):
            raise ConformanceError(
                "not_found",
                f"{self.directory}: git grep at {self.ref} failed",
                "git_failed",
            )
        prefix = f"{self.ref}:"
        return sorted(
            line.removeprefix(prefix)
            for line in done.stdout.decode("utf-8").splitlines()
        )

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


def has_interface(project: Mapping[str, Any]) -> bool:
    """Whether the registry names an interface of a project; a port is none."""
    interfaces = project.get("interfaces") or {}
    return any(value for key, value in interfaces.items() if key != "ports")


SCHEMAS = Path(__file__).resolve().parent.parent / "schemas"
_ABSENT_LINE = re.compile(r"^- `(?P<name>[a-z]+\.json)`: (?P<reason>.+\S)\s*$")


def _finding(
    target: Target,
    rule: str,
    stable: str,
    code: str,
    place: str,
    standard: str,
    message: str,
) -> Finding:
    return Finding(target.name, rule, stable, code, place, standard, message)


def _snapshot_validator(schemas: Path) -> Any:
    import jsonschema
    from referencing import Registry, Resource

    schema = json.loads((schemas / "interface/interface-1.schema.json").read_text())
    agent = [
        json.loads((schemas / "agent" / name).read_text(encoding="utf-8"))
        for name in ("commands-1.schema.json", "error-1.schema.json")
    ]
    registry = Registry().with_resources(
        (contents["$id"], Resource.from_contents(contents)) for contents in agent
    )
    return jsonschema.Draft202012Validator(schema, registry=registry)


class Schema:
    """NC-SCHEMA: a committed snapshot exists and is valid (AGI-4.1, AGI-4.5).

    A ref without `interface/` is `no_snapshot` where the registry names an
    interface of the project, which AGI-4.5 asks; a member that is not JSON or
    not valid against `schemas/interface/` is `invalid_snapshot`; a member
    absent without its reason in `interface/README.md` is `unexplained_absence`.
    """

    id = "NC-SCHEMA"

    def __init__(self, schemas: Path = SCHEMAS) -> None:
        self.schemas = schemas
        self._validator: Any = None

    def check(self, target: Target, context: Context) -> list[Finding]:
        """Return the snapshot's own findings."""
        tree, ref = target.tree, target.tree.ref
        if not tree.has_snapshot():
            if not has_interface(target.project):
                return []
            return [
                _finding(
                    target,
                    self.id,
                    "interface",
                    "no_snapshot",
                    f"{ref}:{INTERFACE}/",
                    "AGI-4.5",
                    "no committed interface/ snapshot at this ref",
                )
            ]
        readme = (tree.read(f"{INTERFACE}/README.md") or b"").decode("utf-8")
        reasons = {
            m["name"]: m["reason"]
            for line in readme.splitlines()
            if (m := _ABSENT_LINE.match(line))
        }
        findings, members = [], {}
        for name in MEMBERS:
            place = f"{ref}:{INTERFACE}/{name}"
            data = tree.read(f"{INTERFACE}/{name}")
            if data is None:
                if name not in reasons:
                    findings.append(
                        _finding(
                            target,
                            self.id,
                            name,
                            "unexplained_absence",
                            place,
                            "AGI-4.5",
                            f"{name} is absent and interface/README.md gives no reason",
                        )
                    )
                members[name] = {"absent": reasons.get(name, "unexplained")}
                continue
            try:
                members[name] = json.loads(data)
            except ValueError as e:
                findings.append(
                    _finding(
                        target,
                        self.id,
                        name,
                        "invalid_snapshot",
                        place,
                        "AGI-4.1",
                        f"{name} is not JSON: {e}",
                    )
                )
                members[name] = {"absent": "not JSON"}
        if self._validator is None:
            self._validator = _snapshot_validator(self.schemas)
        document = {"schema": "nogat-interface/1", "members": members}
        invalid: dict[str, str] = {}
        for error in self._validator.iter_errors(document):
            path = list(error.absolute_path)
            name = str(path[1]) if len(path) > 1 else "interface"
            invalid.setdefault(name, error.message)
        for name, message in sorted(invalid.items()):
            findings.append(
                _finding(
                    target,
                    self.id,
                    name,
                    "invalid_snapshot",
                    f"{ref}:{INTERFACE}/{name}",
                    "AGI-4.1",
                    f"{name} is not valid against nogat-interface/1: {message}",
                )
            )
        return findings


class ErrorCodes:
    """NC-ERR: the codes a project exposes are the shared registry's (ERR §2).

    The cross-project fact only: each code of `errors.json` is in Nogat's
    `error_registry.json`, with its registered exit code and HTTP status. A
    project's own contract tests cover the rest (AGI-5.13, AGI-6.6, AGI-7.1).
    """

    id = "NC-ERR"

    def __init__(self, registry_path: Path | None = None) -> None:
        path = registry_path or SCHEMAS.parent / "standards" / "error_registry.json"
        entries = json.loads(path.read_text(encoding="utf-8"))["errors"]
        self.codes = {e["code"]: e for e in entries}

    def check(self, target: Target, context: Context) -> list[Finding]:
        """Return unregistered codes and codes with other exit or HTTP codes."""
        errors = target.tree.member("errors.json")
        if not isinstance(errors, dict):
            return []
        place = f"{target.tree.ref}:{INTERFACE}/errors.json"
        findings = []
        for item in errors.get("errors", []):
            code = item.get("code")
            entry = self.codes.get(code)
            if entry is None:
                findings.append(
                    _finding(
                        target,
                        self.id,
                        f"code:{code}",
                        "unregistered_code",
                        place,
                        "ERR-1",
                        f"{code} is not in the error registry",
                    )
                )
                continue
            for key in ("exit_code", "http_status"):
                if key in item and item[key] != entry[key]:
                    findings.append(
                        _finding(
                            target,
                            self.id,
                            f"{key}:{code}",
                            f"wrong_{key}",
                            place,
                            "ERR-4",
                            f"{code} has {key} {item[key]}, registered {entry[key]}",
                        )
                    )
        return findings


_MEMBER_OF_INTERFACE = {
    "cli": "cli.json",
    "mcp": "mcp.json",
    "rest": "openapi.json",
    "python": "library.json",
}


def _is_front(project: Mapping[str, Any]) -> bool:
    """Whether the registry gives the project a front's server (HUB-2.10)."""
    return "front" in ((project.get("interfaces") or {}).get("ports") or {})


class Parity:
    """NC-PARITY where a project's own tests do not reach (AGI-1.1, AGI-1.2).

    Across projects: each interface the registry names for a project has its
    member in the snapshot (`interface_missing`), but a front's REST interface,
    whose document is its computations' (ECO-120). Without a business catalog,
    whose parity the project's contract tests cover, each MCP tool
    `<project>_<words>` has the CLI command of those words (`mcp_without_cli`).
    """

    id = "NC-PARITY"

    def check(self, target: Target, context: Context) -> list[Finding]:
        """Return interfaces without members and MCP tools without commands."""
        tree, ref = target.tree, target.tree.ref
        findings = []
        interfaces = target.project.get("interfaces") or {}
        for interface, member in sorted(_MEMBER_OF_INTERFACE.items()):
            # `null` in the registry says the project has no such interface.
            declared = interfaces.get(interface) is not None and not (
                interface == "rest" and _is_front(target.project)
            )
            if declared and tree.read(f"{INTERFACE}/{member}") is None:
                findings.append(
                    _finding(
                        target,
                        self.id,
                        f"interface:{interface}",
                        "interface_missing",
                        f"{ref}:{INTERFACE}/{member}",
                        "AGI-1.1",
                        f"the registry names its {interface} "
                        f"interface, but the snapshot has no {member}",
                    )
                )
        mcp, cli = tree.member("mcp.json"), tree.member("cli.json")
        if tree.member("catalog.json") is not None or not mcp or not cli:
            return findings
        prefix = str(target.project["name"]).lower() + "_"
        commands = {
            command["name"].replace(" ", "_").replace("-", "_")
            for program in cli.get("programs", [])
            for command in program.get("commands", [])
        }
        for tool in mcp.get("tools", []):
            words = tool["name"].removeprefix(prefix)
            if words not in commands:
                findings.append(
                    _finding(
                        target,
                        self.id,
                        f"mcp:{tool['name']}",
                        "mcp_without_cli",
                        f"{ref}:{INTERFACE}/mcp.json",
                        "AGI-1.2",
                        f"MCP tool {tool['name']} has no CLI command "
                        f"{words.replace('_', ' ')!r}",
                    )
                )
        return findings


class Pins:
    """NC-PINS: `validate`, `deps` and `drift` as findings (HUB §4, DEV-15.6).

    Also bare names of other projects (REL-5.1) and build backends (DEV-6.3).

    `ecosystem.py` gives the provider, which reads the registry and each
    project's tree at the ref it is checked at, not the working tree those
    commands read; each finding goes to its project.
    """

    id = "NC-PINS"

    def __init__(self, provider: Callable[[], list[Finding]]) -> None:
        self.provider = provider
        self._found: list[Finding] | None = None

    def check(self, target: Target, context: Context) -> list[Finding]:
        """Return the provider's findings of this project (computed once)."""
        if self._found is None:
            self._found = self.provider()
        return [f for f in self._found if f.project == target.name]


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
    "nogat_cli.py": "standards/reference/nogat_cli.py",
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

    A `tool` with a CLI, an MCP server or REST (a library has none, DEV §1)
    that is not built on Szkarpawa holds the agent schemas `commands-1`,
    `result-1` and `error-1` with `error_registry.json`, and
    `command-list-1` when it emits `<tool>-command-list/1`; a project with a CLI
    that is not built on Szkarpawa holds `nogat_cli.py` (AGI-3.21); a GUI (an `app`, or
    a `gui` interface) holds `tokens.css` (DEV-15.3). With `computes: true` a
    project holds the generated `docs/FORMULAS.md` (CMP-2.6), never copied,
    and, unless built on Szkarpawa, `nogat_formulas.py` and `card-1.schema.json`
    (CMP-8.1).
    """
    profiles = set(project.get("profiles") or [])
    szkarpawa = _on_szkarpawa(project)
    interfaces = project.get("interfaces") or {}
    library = not any(interfaces.get(kind) for kind in ("cli", "mcp", "rest"))
    names: list[tuple[str, bool]] = []
    if "tool" in profiles and not szkarpawa and not library:
        names += [
            ("commands-1.schema.json", False),
            ("result-1.schema.json", False),
            ("error-1.schema.json", False),
            ("error_registry.json", False),
        ]
        if _emits(project, "command-list"):
            names.append(("command-list-1.schema.json", False))
    if interfaces.get("cli") and not szkarpawa:
        names.append(("nogat_cli.py", False))
    if "app" in profiles or "gui" in interfaces:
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


# --- names and units (NC-NAMES, NC-UNITS) -------------------------------------------


@dataclass(frozen=True)
class Name:
    """A public name of a snapshot: its interface, the name, its unit, its place."""

    interface: str
    kind: str
    name: str
    unit: str | None
    place: str


def _current(entries: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Return the commands or options of `cli.json` that are no old names."""
    return [entry for entry in entries if not entry.get("deprecated")]


def public_names(tree: Tree) -> list[Name]:
    """Return the names of the CLI, the catalog and the MCP tools at the ref.

    A name kept for a time after a renaming (`deprecated`, AGI-3.20) is left out.
    """
    ref, names = tree.ref, []
    cli = tree.member("cli.json") or {}
    for program in cli.get("programs", []):
        for command in _current(program.get("commands", [])):
            place = f"{ref}:{INTERFACE}/cli.json"
            # A program run as a Python module (`python -m scripts.clean`) is
            # named by its module path, not cased as a command.
            module = "." in command["name"] and command["name"] == program["name"]
            kind = "program" if module else "command"
            names.append(Name("cli", kind, command["name"], None, place))
            for option in _current(command.get("options", [])):
                names.append(
                    Name("cli", "option", option["name"], option.get("unit"), place)
                )
    catalog = tree.member("catalog.json") or {}
    for command in catalog.get("commands", []):
        place = f"{ref}:{INTERFACE}/catalog.json"
        names.append(Name("catalog", "command", command["name"], None, place))
        for option in command.get("options", []):
            names.append(
                Name("catalog", "option", option["name"], option.get("unit"), place)
            )
    for tool in (tree.member("mcp.json") or {}).get("tools", []):
        names.append(
            Name("mcp", "tool", tool["name"], None, f"{ref}:{INTERFACE}/mcp.json")
        )
    return names


_CASING = {
    ("cli", "command"): re.compile(r"^[a-z][a-z0-9-]*( [a-z][a-z0-9-]*)*$"),
    ("cli", "program"): re.compile(r"^[a-z_][a-z0-9_]*(\.[a-z_][a-z0-9_]*)+$"),
    # A Typer toggle reads as `--x/--no-x`; a positional is named as its parameter.
    ("cli", "option"): re.compile(
        r"^(--[a-z][a-z0-9-]*(/--no-[a-z][a-z0-9-]*)?|-[a-zA-Z]|[a-z][a-z0-9_-]*)$"
    ),
    ("catalog", "command"): re.compile(r"^[a-z][a-z0-9-]*( [a-z][a-z0-9-]*)*$"),
    ("catalog", "option"): re.compile(r"^[a-z][a-z0-9_]*$"),
    ("mcp", "tool"): re.compile(r"^[a-z][a-z0-9_]*$"),
}


def _vocabulary(path: Path | None = None) -> dict[str, Any]:
    path = path or SCHEMAS.parent / "standards" / "vocabulary.json"
    data: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return data


def _words(name: str) -> str:
    """Return an option's words without dashes, for comparing across interfaces."""
    return name.lstrip("-").replace("_", "-")


class Names:
    """NC-NAMES: English, cased per interface, no near-duplicate, not deprecated.

    The rules are AGI-1.6, AGI-3.4 and DEV-2.1.

    A CLI or catalog option spelling a vocabulary name otherwise (`--outputdir`,
    `--dir-output` beside `--output-dir`) is `near_duplicate`; a name the
    vocabulary lists under `deprecated` is `deprecated_name`.
    """

    id = "NC-NAMES"

    def __init__(self, vocabulary: Mapping[str, Any] | None = None) -> None:
        vocabulary = vocabulary if vocabulary is not None else _vocabulary()
        self.shared = {
            _words(name)
            for entry in vocabulary.get("options", [])
            for name in entry["names"]
            if name.startswith("--")
        }
        self.deprecated = {
            _words(item["name"]): item for item in vocabulary.get("deprecated", [])
        }

    def check(self, target: Target, context: Context) -> list[Finding]:
        """Return the naming findings of the snapshot's public names."""
        findings = []
        for item in public_names(target.tree):
            stable = f"{item.interface}:{item.kind}:{item.name}"
            if not item.name.isascii():
                findings.append(
                    _finding(
                        target,
                        self.id,
                        stable,
                        "not_english",
                        item.place,
                        "DEV-2.1",
                        f"{item.name} is not an English identifier",
                    )
                )
                continue
            pattern = _CASING[(item.interface, item.kind)]
            if not pattern.match(item.name):
                findings.append(
                    _finding(
                        target,
                        self.id,
                        stable,
                        "wrong_casing",
                        item.place,
                        "AGI-1.6",
                        f"{item.name} breaks the casing of a "
                        f"{item.interface} {item.kind}",
                    )
                )
            if item.kind != "option":
                continue
            words = _words(item.name)
            if words in self.deprecated:
                new = self.deprecated[words]["replaced_by"]
                findings.append(
                    _finding(
                        target,
                        self.id,
                        stable,
                        "deprecated_name",
                        item.place,
                        self.deprecated[words].get("rule", "AGI-3.4"),
                        f"{item.name} is deprecated; use {new}",
                    )
                )
            elif words not in self.shared:
                # Only another spelling of a shared name (`--outputdir`,
                # `--dir-output`); `year` beside `years` may mean one year.
                close = [
                    shared
                    for shared in sorted(self.shared)
                    if words.replace("-", "") == shared.replace("-", "")
                    or sorted(words.split("-")) == sorted(shared.split("-"))
                ]
                if close:
                    findings.append(
                        _finding(
                            target,
                            self.id,
                            stable,
                            "near_duplicate",
                            item.place,
                            "AGI-3.4",
                            f"{item.name} is close to the shared name "
                            f"{close[0]!r} without being it",
                        )
                    )
        return findings


_COUNTED = frozenset({"days", "months", "years"})
"""Suffixes that also name a count (`min_year_days`, `last_years`), without a unit."""


class Units:
    """NC-UNITS: units of the table, and names that end in them (CMP-4.3, DEV-8.2).

    An option's `unit` must be a text of `UNITS` (`unknown_unit`), and its name
    ends in that unit's suffix: another unit's is `suffix_mismatch`, none is
    `missing_suffix`. A name that ends in a suffix declares the unit
    (`undeclared_unit`). A name `vocabulary.json` lists under `unsuffixed` needs
    no suffix, and declares only a unit listed there. So a name has one unit in
    every project.
    """

    id = "NC-UNITS"

    def __init__(
        self,
        suffixes: Mapping[str, str | None] | None = None,
        unsuffixed: Mapping[str, Sequence[str]] | None = None,
    ) -> None:
        if suffixes is None:
            import standard

            units = standard.load_units(SCHEMAS.parent)
            suffixes = {unit.text: unit.suffix for unit in units.values()}
        if unsuffixed is None:
            unsuffixed = {
                entry["name"]: entry["units"] for entry in _vocabulary()["unsuffixed"]
            }
        self.suffixes = suffixes
        self.unsuffixed = unsuffixed
        self.longest_first = sorted(filter(None, suffixes.values()), key=len)[::-1]

    def _suffix(self, name: str) -> str | None:
        """Return the longest suffix the name ends in: `m3_per_s`, not `s`."""
        return next((s for s in self.longest_first if name.endswith(f"_{s}")), None)

    def _problem(self, name: str, unit: str | None) -> tuple[str, str] | None:
        """Return the code of what is wrong with a name and its unit, and why."""
        if unit is not None and unit not in self.suffixes:
            return "unknown_unit", f"has unit {unit!r}, not a text of UNITS"
        if name in self.unsuffixed:
            allowed = self.unsuffixed[name]
            if unit is None or unit in allowed:
                return None
            return (
                "missing_suffix",
                f"declares {unit}; without a suffix it may declare "
                f"{' or '.join(allowed) or 'no unit'}",
            )
        found = self._suffix(name)
        # A name may be the suffix alone (`percent`); else its longest one counts:
        # `discharge_m3_per_s` ends in `_s` too.
        whole = name if name in self.suffixes.values() else found
        if unit is None:
            if found is None or found in _COUNTED:
                return None
            return "undeclared_unit", f"ends in {found} but declares no unit"
        suffix = self.suffixes[unit]
        if suffix is not None and whole == suffix:
            return None
        if whole is not None:
            return "suffix_mismatch", f"ends in {whole} but declares {unit}"
        ending = f"does not end in {suffix}" if suffix else "is no listed name"
        return "missing_suffix", f"declares {unit} but {ending}"

    def check(self, target: Target, context: Context) -> list[Finding]:
        """Return the unit findings of the snapshot's options."""
        findings = []
        for item in public_names(target.tree):
            if item.kind != "option":
                continue
            problem = self._problem(_words(item.name).replace("-", "_"), item.unit)
            if problem is not None:
                code, message = problem
                findings.append(
                    _finding(
                        target,
                        self.id,
                        f"{item.interface}:option:{item.name}",
                        code,
                        item.place,
                        "DEV-8.2" if code == "missing_suffix" else "CMP-4.3",
                        f"{item.name} {message}",
                    )
                )
        return findings


# --- the command line (NC-CLI) ------------------------------------------------------

_LIFECYCLE = frozenset({"server", "mcp", "serve", "doctor", "status"})
"""Commands without a group, outside the catalog (AGI-3.19)."""
_RESERVED = frozenset({"server", "jobs", "docs"})
"""Words of a server's own routes, never a group of commands (AGI-6.1)."""
_TYPES = {
    "string": {"string", "array", "object"},  # a list or an inline geometry
    "number": {"number"},
    "integer": {"integer"},
    "boolean": {"boolean"},
}


class CommandLine:
    """NC-CLI: the convention of the command line (AGI §3) in the snapshot.

    It reads `cli.json`, and `catalog.json` where the project has one. One finding
    per check and name says in how many commands the name stands. A name marked
    `deprecated` is in its time (AGI-3.20) until the project's version reaches its
    `removed_in`, and fails no other check. How a program behaves is the matter of the
    reference test module, not of this rule.
    """

    id = "NC-CLI"

    def __init__(self, vocabulary: Mapping[str, Any] | None = None) -> None:
        vocabulary = vocabulary if vocabulary is not None else _vocabulary()
        self.types = {
            _words(name): entry["type"][name]
            for entry in vocabulary["options"]
            for name in entry["names"]
            if name.startswith("--")
        }
        self.short = {
            name: _words(entry["names"][k - 1])
            for entry in vocabulary["options"]
            for k, name in enumerate(entry["names"])
            if not name.startswith("--")
        }

    def check(self, target: Target, context: Context) -> list[Finding]:
        """Return a finding for each check a name of the command line fails."""
        found: dict[tuple[str, str], tuple[str, str, str, list[str]]] = {}
        ref = target.tree.ref

        def add(code: str, name: str, command: str, rule: str, why: str) -> None:
            in_cli = name.startswith("--") or code not in _CATALOG_CODES
            member = "cli.json" if in_cli else "catalog.json"
            place = f"{ref}:{INTERFACE}/{member}"
            found.setdefault((code, name), (place, rule, why, []))[3].append(command)

        cli = target.tree.member("cli.json") or {}
        catalog = target.tree.member("catalog.json")
        operations = {c["name"] for c in (catalog or {}).get("commands", [])}
        for program in cli.get("programs", []):
            self._program(program, add, operations, typed=catalog is None)
        self._windows(cli, _project_version(target.tree, catalog), add)
        if catalog is not None:
            self._catalog(catalog, cli, add)
        self._reserved(target, cli, catalog, add)
        return [
            _finding(
                target,
                self.id,
                f"{code}:{name}",
                code,
                place,
                rule,
                f"{name} {why}"
                + (f" ({_places(commands)})" if commands != [name] else ""),
            )
            for (code, name), (place, rule, why, commands) in found.items()
        ]

    @staticmethod
    def _reserved(
        target: Target,
        cli: Mapping[str, Any],
        catalog: Mapping[str, Any] | None,
        add: Callable[..., None],
    ) -> None:
        """Check that no group has a reserved word; an `app` may have `jobs`."""
        app = "app" in (target.project.get("profiles") or [])
        reserved = _RESERVED - {"jobs"} if app else _RESERVED
        commands = [c for p in cli.get("programs", []) for c in p["commands"]]
        commands += (catalog or {}).get("commands", [])
        names = dict.fromkeys(command["name"] for command in _current(commands))
        for name in names:
            group, _, verb = name.partition(" ")
            if verb and group in reserved:
                add("reserved_group", group, name, "AGI-6.1", "is a reserved group")

    @staticmethod
    def _windows(
        cli: Mapping[str, Any], version: str | None, add: Callable[..., None]
    ) -> None:
        """Check that each old name says when it goes, and is gone by then."""
        for program in cli.get("programs", []):
            for command in program["commands"]:
                old = [e for e in (command, *command["options"]) if e.get("deprecated")]
                if any("removed_in" not in entry for entry in old):
                    why = "has an old name without the release that removes it"
                    add("no_removed_in", "cli.json", command["name"], "AGI-3.20", why)
                for entry in old:
                    end = entry.get("removed_in")
                    if end and version and _release(version) >= _release(end):
                        why = f"is an old name that {end} removes; this is {version}"
                        add(
                            "window_ended",
                            entry["name"],
                            command["name"],
                            "AGI-3.20",
                            why,
                        )

    def _wrong_type(self, name: str, kind: str, *, exact: bool) -> str | None:
        """Return why an option's type is not its shared name's (AGI-3.4).

        A CLI snapshot cannot tell every type (`exact` false): there only a value
        in place of an on-or-off flag counts, or the other way round.
        """
        shared = self.types.get(_words(name))
        if shared is None or kind in _TYPES[shared]:
            return None
        if not exact and "boolean" not in (shared, kind):
            return None
        return f"is {kind}, the shared name is {shared}"

    def _program(
        self,
        program: Mapping[str, Any],
        add: Callable[..., None],
        operations: set[str],
        *,
        typed: bool,
    ) -> None:
        """Check one program; `typed`: no catalog tells the types of its options.

        `operations` are the commands of the catalog, whose area is checked there.
        """
        commands = _current(program["commands"])
        names = {command["name"] for command in commands}
        module = "." in program["name"]
        groups = {name.rsplit(" ", 1)[0] for name in names if " " in name}
        for command in commands:
            name = command["name"]
            if (
                groups
                and " " not in name
                and name not in groups | _LIFECYCLE | {program["name"]}
            ):
                add("no_group", name, name, "AGI-3.1", "is a command without a group")
            if name.split(" ")[-1] == "check" and name not in groups:
                add(
                    "check_command",
                    name,
                    name,
                    "AGI-3.9",
                    "is named check, which is a flag alone",
                )
            options = _current(command["options"])
            flags = {option["name"] for option in options}
            if name not in operations:
                self._place({o["name"]: o for o in options}, name, add, "--")
            for option in options:
                self._option(
                    option, flags, name if not module else program["name"], add, typed
                )

    def _option(
        self,
        option: Mapping[str, Any],
        flags: set[str],
        command: str,
        add: Callable[..., None],
        typed: bool,
    ) -> None:
        name, kind = option["name"], option.get("type", "string")
        if not name.startswith("-"):
            add("positional", name, command, "AGI-3.1", "has no flag")
            return
        short = name if not name.startswith("--") else option.get("short")
        if short and self.short.get(short) != _words(name):
            add("short_flag", short, command, "AGI-3.10", f"is a short flag of {name}")
        if not name.startswith("--"):
            return
        if typed and (why := self._wrong_type(name, kind, exact=False)):
            add("wrong_type", name, command, "AGI-3.4", why)
        if kind != "boolean" or "/" in name or _words(name) in self.types:
            return
        if name.startswith("--no-"):
            if f"--{name[5:]}" not in flags:
                add("no_pair", name, command, "AGI-3.11", f"has no --{name[5:]}")
        elif option.get("negative", "") is None and f"--no-{name[2:]}" not in flags:
            add("no_pair", name, command, "AGI-3.11", f"has no --no-{name[2:]}")

    def _catalog(
        self,
        catalog: Mapping[str, Any],
        cli: Mapping[str, Any],
        add: Callable[..., None],
    ) -> None:
        own = next(
            (p for p in cli.get("programs", []) if p["name"] == catalog.get("tool")),
            None,
        )
        flags = {
            command["name"]: {option["name"] for option in command["options"]}
            for command in (own or {}).get("commands", [])
        }
        operations = {command["name"] for command in catalog["commands"]}
        if own is not None:
            self._parity(_current(own["commands"]), operations, add)
        for command in catalog["commands"]:
            name = command["name"]
            options = {option["name"]: option for option in command["options"]}
            for option in options.values():
                self._catalog_option(option, name, add)
            if (
                command["effects"]["writes"] != "none"
                and "check" not in options
                and "--check" not in flags.get(name, set())
            ):
                add("no_check", name, name, "AGI-3.17", "writes and has no --check")
            self._place(options, name, add)
            if {"root", "output_dir"} <= options.keys() and not _together(
                command, "root", "output_dir"
            ):
                why = "may be given with root: they are no one_of group"
                add("outputs_together", "output_dir", name, "DEV-19.1", why)

    @staticmethod
    def _place(
        options: Mapping[str, Mapping[str, Any]],
        command: str,
        add: Callable[..., None],
        dashes: str = "",
    ) -> None:
        """Check that a box and a point have their CRS (AGI-3.14)."""
        box, x, y = (f"{dashes}{name}" for name in ("bbox", "x", "y"))
        if options.keys() & {f"{dashes}crs", "bbox_crs", "--bbox-crs"}:
            return
        if box in options and options[box].get("unit") != "deg":
            why = f"has no {dashes}crs, nor the unit deg of EPSG:4326"
            add("no_crs", box, command, "AGI-3.14", why)
        if {x, y} <= options.keys():
            add("no_crs", x, command, "AGI-3.14", f"with {y} has no {dashes}crs")

    def _catalog_option(
        self, option: Mapping[str, Any], command: str, add: Callable[..., None]
    ) -> None:
        name = option["name"]
        if why := self._wrong_type(name, option["type"], exact=True):
            add("wrong_option_type", name, command, "AGI-3.4", why)
        if name in ("start", "end") and "format" not in option:
            add("no_format", name, command, "AGI-3.13", "declares no format")
        if (
            option.get("path_role") == "input"
            and name not in ("geometry", "plan", "root")
            and not name.endswith(("_file", "_dir", "_path", "_root"))
        ):
            why = "names a file and ends in none of _file, _dir, _path"
            add("path_name", name, command, "AGI-3.15", why)

    def _parity(
        self,
        commands: Sequence[Mapping[str, Any]],
        operations: set[str],
        add: Callable[..., None],
    ) -> None:
        """Compare the business operations of the CLI with the catalog's."""
        names = {command["name"] for command in commands}
        groups = {name.rsplit(" ", 1)[0] for name in names if " " in name}
        for name in sorted(operations - names):
            add("not_in_cli", name, name, "AGI-3.19", "is in the catalog alone")
        for name in sorted(names - operations - groups):
            if " " in name and name != _PRUNE and not name.startswith("admin "):
                add("not_in_catalog", name, name, "AGI-3.19", "is in the CLI alone")


# The one command that deletes for good is the operator's alone (AGI-3.19, DAT-8.3).
_PRUNE = "store prune"

_CATALOG_CODES = frozenset(
    {
        "no_check",
        "no_crs",
        "no_format",
        "not_in_cli",
        "outputs_together",
        "path_name",
        "wrong_option_type",
    }
)


def _project_version(tree: Tree, catalog: Mapping[str, Any] | None) -> str | None:
    """Return the project's version: the catalog's, else that of `pyproject.toml`."""
    if catalog is not None and catalog.get("version"):
        return str(catalog["version"])
    text = tree.read("pyproject.toml")
    project = tomllib.loads(text.decode("utf-8")).get("project", {}) if text else {}
    return project.get("version")


def _release(version: str) -> tuple[int, ...]:
    """Return the release of a version, `0.20.0` of `0.20.0.dev0`."""
    numbers = re.match(r"\d+(?:\.\d+)*", version)
    parts = [int(part) for part in numbers[0].split(".")] if numbers else []
    return (*parts, *[0] * (3 - len(parts)))


def _places(commands: Sequence[str]) -> str:
    """Return the first command of a finding and how many more there are."""
    more = f" and {len(commands) - 1} more" if len(commands) > 1 else ""
    return f"{commands[0]}{more}"


def _together(command: Mapping[str, Any], *names: str) -> bool:
    """Whether the catalog says that at most one of the options is given."""
    groups = {o.get("one_of") for o in command["options"] if o["name"] in names}
    if len(groups) == 1 and None not in groups:
        return True
    alternatives = command.get("one_of") or []
    return all([name] in alternatives for name in names)


# --- the names of the data (NC-DATA) ------------------------------------------------

_NOGATS_KINDS = frozenset({"command-list", "commands", "error", "result"})
"""Documents whose schema is Nogat's, in `schemas/agent/` (AGI-4.1)."""
_SZKARPAWAS_KINDS = frozenset({"commands-batch", "config", "guide"})
"""Documents that Szkarpawa makes for each tool built on it."""
_OLD_ENDINGS = ("_m3s", "_m3s_per_mm", "_mm_h", "_kgm3", "_pct")
"""Endings that no unit of the table has and no other word ends in (DAT-4.1)."""
_HEIGHT = re.compile(r"^(elevations?(_[a-z]+)?|gauge_zero)_m$")
_DOCUMENT = re.compile(r"^(?P<tool>[a-z][a-z0-9]*)-(?P<kind>[a-z0-9-]+)/(?P<n>\d+)$")
_KEY = re.compile(r"^([a-z]+)\.([a-z][a-z0-9]*)\.[a-z][a-z0-9_]*$")
_NO_COUNTRY = re.compile(r"^(aa|q[m-z]|x[a-z]|zz)$")  # ISO 3166-1: never assigned


class Data:
    """NC-DATA: the names of the data model (DAT) in a project's documents.

    It reads the schemas the project publishes for its own documents, the
    components of `openapi.json` and the dataset keys of `catalog.json`:

    - `old_name`: a field has a name the vocabulary replaced, without the present
      one beside it. Both together pass: the readers learn before the writers.
    - `closed_schema`: a document named in the registry closes its objects.
    - `no_schema`: the registry or the catalog names a document without a schema.
    - `dataset_key`: a key's scope is no country, `eu` or `global`, or its provider
      is not in the registry.
    - `no_vertical_crs`: a document has a height and no field for its system.

    What the values mean it cannot see: that is for the tests of each tool.
    """

    id = "NC-DATA"

    def __init__(self, vocabulary: Mapping[str, Any] | None = None) -> None:
        vocabulary = vocabulary if vocabulary is not None else _vocabulary()
        self.shared = {
            old: field["name"]
            for field in vocabulary["data_fields"]
            for old in field["old"]
        }
        self.renamed = {
            entry["project"]: entry["fields"]
            for entry in vocabulary.get("renamed_fields", [])
        }

    def check(self, target: Target, context: Context) -> list[Finding]:
        """Return a finding for each check a name of the project's data fails."""
        found: dict[tuple[str, str], tuple[str, str, list[str]]] = {}

        def add(code: str, name: str, where: str, rule: str, why: str) -> None:
            places = found.setdefault((code, name), (rule, why, []))[2]
            if where not in places:
                places.append(where)

        schemas = self._schemas(target)
        for document, (path, schema) in schemas.items():
            objects = list(_objects(schema))
            system = any(_names_system(properties) for properties in objects)
            for properties in objects:
                self._fields(target.name, properties, path, add, system=system)
            if document in _provided(target.project) and _closes(schema):
                why = "closes its objects, so an added field breaks its readers"
                add("closed_schema", document, path, "DAT-6.1", why)
        openapi = target.tree.member("openapi.json") or {}
        components = openapi.get("components", {}).get("schemas", {})
        for name, component in components.items():
            for properties in _objects(component):
                where = f"{INTERFACE}/openapi.json: {name}"
                system = _names_system(properties)
                self._fields(target.name, properties, where, add, system=system)
        catalog = target.tree.member("catalog.json") or {}
        self._published(target, catalog, set(schemas), add)
        self._keys(catalog, context.registry.get("providers"), add)
        return [
            _finding(
                target,
                self.id,
                f"{code}:{name}",
                code,
                f"{target.tree.ref}:{places[0].partition(': ')[0]}",
                rule,
                f"{name} {why} ({_places([p.rpartition('/')[2] for p in places])})",
            )
            for (code, name), (rule, why, places) in found.items()
        ]

    @staticmethod
    def _schemas(target: Target) -> dict[str, tuple[str, Any]]:
        """Return the project's own schemas by document id, copies left out."""
        own = re.compile(
            rf"^({re.escape(target.name.lower())}-[a-z0-9-]+)-(\d+)\.schema\.json$"
        )
        schemas = {}
        for path in target.tree.paths():
            match = own.match(PurePosixPath(path).name)
            if match is None or _ignored(path):
                continue
            data = target.tree.read(path)
            schemas[f"{match[1]}/{match[2]}"] = (path, json.loads(data or b"{}"))
        return schemas

    def _fields(
        self,
        project: str,
        properties: Mapping[str, Any],
        where: str,
        add: Callable[..., None],
        *,
        system: bool,
    ) -> None:
        renamed = self.renamed.get(project, {})
        for name, schema in properties.items():
            if name in renamed:
                if renamed[name] not in properties:
                    why = f"is the old name of {renamed[name]}"
                    add("old_name", name, where, "DAT-10.2", why)
            elif name in self.shared:
                # A station may be a whole object; its code is a text.
                whole = name == "station" and _is_object(schema)
                if self.shared[name] not in properties and not whole:
                    why = f"is the old name of {self.shared[name]}"
                    add("old_name", name, where, "DAT-10.1", why)
            elif name.endswith(_OLD_ENDINGS):
                why = "ends in no unit of the units table"
                add("old_name", name, where, "DAT-4.1", why)
            if _HEIGHT.match(name) and not system:
                why = "is a height, and no field names its system"
                add("no_vertical_crs", name, where, "DAT-5.2", why)

    @staticmethod
    def _published(
        target: Target,
        catalog: Mapping[str, Any],
        schemas: set[str],
        add: Callable[..., None],
    ) -> None:
        tool = target.name.lower()
        elsewhere = _NOGATS_KINDS
        if _on_szkarpawa(target.project):
            elsewhere |= _SZKARPAWAS_KINDS
        places = dict.fromkeys(_provided(target.project), "ecosystem.yaml")
        for command in catalog.get("commands", []):
            document = (command.get("result") or {}).get("schema")
            if isinstance(document, str):
                places.setdefault(document, f"{INTERFACE}/catalog.json")
        for document, where in sorted(places.items()):
            match = _DOCUMENT.match(document)
            if (
                match is not None
                and match["tool"] == tool
                and match["kind"] not in elsewhere
                and document not in schemas
            ):
                add("no_schema", document, where, "AGI-4.1", "has no published schema")

    @staticmethod
    def _keys(
        catalog: Mapping[str, Any],
        providers: Sequence[Mapping[str, Any]] | None,
        add: Callable[..., None],
    ) -> None:
        known = {provider["id"] for provider in providers or []}
        for command in catalog.get("commands", []):
            for option in command["options"]:
                if option["name"] not in ("dataset", "datasets"):
                    continue
                values = option.get("enum") or option.get("items", {}).get("enum") or []
                for value in values:
                    text = value["value"] if isinstance(value, Mapping) else value
                    if (match := _KEY.match(str(text))) is None:
                        continue
                    scope, provider = match.groups()
                    if scope not in ("eu", "global") and (
                        len(scope) != 2 or _NO_COUNTRY.match(scope)
                    ):
                        why = f"begins with {scope}, no area of data"
                    elif known and provider not in known:
                        why = f"names {provider}, no provider of the registry"
                    else:
                        continue
                    name = f"{scope}.{provider}"
                    where = f"{INTERFACE}/catalog.json: {command['name']}"
                    add("dataset_key", name, where, "DAT-2.2", why)


def _provided(project: Mapping[str, Any]) -> list[str]:
    """Return the ids of the documents a project gives to others (HUB-2.5)."""
    return [
        entry["id"]
        for entry in project.get("provides") or []
        if _DOCUMENT.match(entry["id"])
    ]


def _objects(schema: Any) -> Iterator[Mapping[str, Any]]:
    """Yield the `properties` of every object of a JSON Schema."""
    if isinstance(schema, Mapping):
        properties = schema.get("properties")
        if isinstance(properties, Mapping):
            yield properties
        for value in schema.values():
            yield from _objects(value)
    elif isinstance(schema, list):
        for value in schema:
            yield from _objects(value)


def _closes(schema: Any) -> bool:
    """Whether a JSON Schema refuses an unknown field in any object."""
    if isinstance(schema, Mapping):
        return schema.get("additionalProperties") is False or any(
            _closes(value) for value in schema.values()
        )
    return isinstance(schema, list) and any(_closes(value) for value in schema)


def _is_object(schema: Any) -> bool:
    """Whether a property's value is an object, by its type or by a reference."""
    return isinstance(schema, Mapping) and (
        "$ref" in schema or schema.get("type") == "object"
    )


def _names_system(properties: Mapping[str, Any]) -> bool:
    """Whether an object has a field for the system of its heights (DAT-5.2)."""
    return any("vertical_crs" in name or "datum" in name for name in properties)


# --- consumers against producers at their pins (NC-LIB, NC-CALLS) -------------------


@dataclass
class Pin:
    """A consumer's pin of a producer: its kind, its value, the producer's tree."""

    kind: str
    value: str
    tree: Tree


Resolver = Callable[[Target, Mapping[str, Any]], "Pin | None"]


def _producers(context: Context, consumer: str) -> dict[str, Mapping[str, Any]]:
    """Return the ecosystem's import packages and their projects, but the consumer's."""
    return {
        str(entry["interfaces"]["python"]): entry
        for entry in context.registry.get("projects", [])
        if isinstance(entry.get("interfaces"), Mapping)
        and entry["interfaces"].get("python")
        and entry["name"] != consumer
    }


@dataclass(frozen=True)
class Use:
    """One use of a producer's package: a name, a submodule or an attribute."""

    package: str
    kind: str  # "package", "name", "module" or "attribute"
    name: str
    path: str
    line: int
    member: str = ""  # what is taken from the submodule `name`, where it is named


def imports_of(source: str, path: str, packages: Iterable[str]) -> list[Use]:
    """Return the uses of the given top-level packages in one module's source."""
    wanted = set(packages)
    tree = ast.parse(source, filename=path)
    uses: list[Use] = []
    aliases: dict[str, str] = {}
    modules: dict[str, tuple[str, str]] = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                top, _, rest = alias.name.partition(".")
                if top not in wanted:
                    continue
                if rest:
                    uses.append(Use(top, "module", rest, path, node.lineno))
                    if alias.asname:
                        modules[alias.asname] = (top, rest)
                else:
                    uses.append(Use(top, "package", "", path, node.lineno))
                    aliases[alias.asname or top] = top
        elif isinstance(node, ast.ImportFrom) and node.module and not node.level:
            top, _, rest = node.module.partition(".")
            if top not in wanted:
                continue
            for alias in node.names:
                if rest:
                    use = Use(top, "module", rest, path, node.lineno, alias.name)
                else:
                    use = Use(top, "name", alias.name, path, node.lineno)
                uses.append(use)
    for node in ast.walk(tree):
        if not isinstance(node, ast.Attribute) or not isinstance(node.value, ast.Name):
            continue
        name = node.value.id
        if name in aliases:
            uses.append(Use(aliases[name], "attribute", node.attr, path, node.lineno))
        elif name in modules:
            top, rest = modules[name]
            uses.append(Use(top, "module", rest, path, node.lineno, node.attr))
    return uses


class Library:
    """NC-LIB: a consumer imports only the producer's public API at its pin (AGI-7.1).

    The API is the top level's `__all__` and that of each module `library.json`
    names public. Read by AST from every module of the consumer's tree outside
    its tests: a name or attribute outside it is `missing_name`, any other
    submodule `private_module`; a producer whose tree at the pin has no
    snapshot is `old_pin`; an ecosystem package the consumer imports without
    declaring it is `undeclared_import`. For an outside consumer `old_pin` is
    marked `outside` (its pin predates the snapshot); a name missing at the
    version it pins fails as for any project.
    """

    id = "NC-LIB"

    def __init__(self, resolve: Resolver) -> None:
        self.resolve = resolve

    def check(self, target: Target, context: Context) -> list[Finding]:
        """Return the consumer's import findings against its producers."""
        producers = _producers(context, target.name)
        if not producers:
            return []
        pattern = (
            r"^\s*(import|from)\s+(" + "|".join(map(re.escape, producers)) + r")\b"
        )
        uses: list[Use] = []
        for path in target.tree.grep(pattern):
            if _ignored(path):
                continue
            data = target.tree.read(path)
            if data is None:
                continue
            try:
                uses += imports_of(data.decode("utf-8"), path, producers)
            except SyntaxError:
                continue
        findings: list[Finding] = []
        outside = context.outside_consumer(target.name)
        for package in sorted({u.package for u in uses}):
            producer = producers[package]
            first = min(
                (u for u in uses if u.package == package),
                key=lambda u: (u.path, u.line),
            )
            pin = self.resolve(target, producer)
            if pin is None:
                findings.append(
                    _finding(
                        target,
                        self.id,
                        f"{package}:undeclared",
                        "undeclared_import",
                        f"{first.path}:{first.line}",
                        "AGI-7.1",
                        f"imports {package} without declaring {producer['name']}",
                    )
                )
                continue
            library = pin.tree.member("library.json")
            if library is None:
                findings.append(
                    Finding(
                        target.name,
                        self.id,
                        f"{package}:old_pin",
                        "old_pin",
                        f"{first.path}:{first.line}",
                        "AGI-7.1",
                        f"its pin of {producer['name']} ({pin.kind} {pin.value}) "
                        "predates the interface snapshot",
                        outside,
                    )
                )
                continue
            exports = {e["name"] for e in library.get("exports", [])}
            public = {
                m["name"].partition(".")[2]: {e["name"] for e in m["exports"]}
                for m in library.get("modules", [])
            }
            for use in sorted(
                {
                    (u.kind, u.name, u.member if u.name in public else ""): u
                    for u in uses
                    if u.package == package and u.kind != "package"
                }.values(),
                key=lambda u: (u.kind, u.name, u.member),
            ):
                place = f"{use.path}:{use.line}"
                if use.kind != "module" and use.name in public:
                    continue
                if use.kind == "module" and use.name in public:
                    inner = f"{use.name}.{use.member}"
                    # `__all__` lists the public names: a re-export passes it on.
                    taken = {"", "*", "__all__"} | public[use.name]
                    if use.member in taken or inner in public:
                        continue
                    findings.append(
                        _finding(
                            target,
                            self.id,
                            f"{package}.{inner}",
                            "missing_name",
                            place,
                            "AGI-7.1",
                            f"{package}.{inner} is not in the __all__ of that public "
                            f"module at {pin.kind} {pin.value}",
                        )
                    )
                elif use.kind == "module":
                    findings.append(
                        _finding(
                            target,
                            self.id,
                            f"{package}.{use.name}",
                            "private_module",
                            place,
                            "AGI-7.1",
                            f"imports the submodule {package}.{use.name}, "
                            "outside the public API",
                        )
                    )
                elif use.name not in exports:
                    findings.append(
                        _finding(
                            target,
                            self.id,
                            f"{package}.{use.name}",
                            "missing_name",
                            place,
                            "AGI-7.1",
                            f"{package}.{use.name} is not in {producer['name']}'s "
                            f"__all__ at {pin.kind} {pin.value}",
                        )
                    )
        return findings


_RUN_FLAGS = {"--json", "--lang", "--check", "--yes", "--quiet", "--verbose"}


def _template(path: str) -> re.Pattern[str]:
    parts = re.split(r"(\{[^}]+\})", path)
    return re.compile(
        "^"
        + "".join("[^/]+" if p.startswith("{") else re.escape(p) for p in parts)
        + "$"
    )


class Calls:
    """NC-CALLS: stored calls exist in the version the consumer uses (AGI-1.2).

    Each command line of `calls.json` names a command of the producer's
    `catalog.json` at the consumer's pin (`unknown_command`) with options it
    has, besides the shared run flags (`unknown_option`); each REST call a
    path and method of its `openapi.json` (`unknown_route`). Without a pin the
    version is the one `programs` gives, for a producer the consumer runs as a
    program or calls as a server (HUB-2.6). One it neither pins nor declares
    so is `unpinned_producer`, one without a snapshot `old_pin`. For an outside
    consumer `old_pin` and every finding against a version it does not pin are
    marked `outside`.
    """

    id = "NC-CALLS"

    def __init__(self, resolve: Resolver, programs: Resolver) -> None:
        self.resolve = resolve
        self.programs = programs

    def _producer(self, context: Context, name: str) -> Mapping[str, Any] | None:
        for entry in context.registry.get("projects", []):
            if str(entry["name"]).lower() == name.lower():
                found: Mapping[str, Any] = entry
                return found
        return None

    def check(self, target: Target, context: Context) -> list[Finding]:
        """Return the stored calls' findings against their producers."""
        calls = target.tree.member("calls.json")
        if not isinstance(calls, dict):
            return []
        place = f"{target.tree.ref}:{INTERFACE}/calls.json"
        outside = context.outside_consumer(target.name)
        findings: list[Finding] = []
        pins: dict[str, Pin | None] = {}
        unpinned: set[str] = set()

        def used(name: str) -> Pin | None:
            if name not in pins:
                entry = self._producer(context, name)
                pin = None if entry is None else self.resolve(target, entry)
                if pin is None:
                    unpinned.add(name)
                    pin = None if entry is None else self.programs(target, entry)
                pins[name] = pin
            return pins[name]

        def add(name: str, stable: str, code: str, message: str) -> None:
            apart = pins[name] is not None and (code == "old_pin" or name in unpinned)
            findings.append(
                Finding(
                    target.name,
                    self.id,
                    f"{name}:{stable}",
                    code,
                    place,
                    "AGI-1.2",
                    message,
                    outside and apart,
                )
            )

        def member(name: str, member_name: str) -> tuple[Any | None, str]:
            pin = used(name)
            if pin is None:
                add(
                    name,
                    "pin",
                    "unpinned_producer",
                    f"stores calls of {name}, which it neither pins nor declares "
                    "in the registry as a program or server it calls",
                )
                return None, ""
            at = f"{name} at {pin.kind} {pin.value}"
            document = pin.tree.member(member_name)
            if document is None:
                add(name, "old_pin", "old_pin", f"{at} predates the interface snapshot")
            return document, at

        shared = _RUN_FLAGS | {
            name
            for entry in _vocabulary().get("options", [])
            for name in entry["names"]
        }
        for call in calls.get("commands", []):
            catalog, at = member(call["producer"], "catalog.json")
            if catalog is None:
                continue
            words = shlex.split(call["line"])[1:]
            head = []
            for word in words:
                if word.startswith("-"):
                    break
                head.append(word)
            commands = {c["name"]: c for c in catalog.get("commands", [])}
            name = next(
                (
                    " ".join(head[:n])
                    for n in range(len(head), 0, -1)
                    if " ".join(head[:n]) in commands
                ),
                None,
            )
            if name is None:
                add(
                    call["producer"],
                    " ".join(head),
                    "unknown_command",
                    f"{call['line']!r}: no such command in the catalog of {at}",
                )
                continue
            options = {
                "--" + o["name"].replace("_", "-")
                for o in commands[name].get("options", [])
            }
            for word in words:
                flag = word.split("=", 1)[0]
                if flag.startswith("--") and flag not in options | shared:
                    add(
                        call["producer"],
                        f"{name}:{flag}",
                        "unknown_option",
                        f"{call['line']!r}: {name} of {at} has no option {flag}",
                    )
        for call in calls.get("rest", []):
            openapi, at = member(call["producer"], "openapi.json")
            if openapi is None:
                continue
            method = call["method"].lower()
            known = any(
                _template(path).match(call["path"]) and method in operations
                for path, operations in openapi.get("paths", {}).items()
            )
            if not known:
                add(
                    call["producer"],
                    f"{call['method']} {call['path']}",
                    "unknown_route",
                    f"{call['method']} {call['path']} is not in the OpenAPI of {at}",
                )
        return sorted(set(findings))


# What a proxy of a tool's server passes besides the API: documents and redirects.
_PUBLIC_PATHS = {
    "/",
    "/health",
    "/llms.txt",
    "/openapi.json",
    "/docs",
    "/redoc",
    "/api/docs",
}
# A GUI's own routes, which DEV-15.22 keeps under /api/, never under /api/v1/.
_GUI_GROUPS = {"admin", "feedback", "stats", "terms"}
_OPERATIONS = {"get", "put", "post", "delete", "patch"}
_API = "/api/v1"
# The headers AGI-6.2 and AGI-6.13 give to a credential: none is a CSRF header.
_KEY_HEADERS = {"authorization", "x-admin-key", "x-api-key"}
# A route whose methods the snapshot does not list answers any.
_ANY_METHOD = "*"


def _shape(path: str) -> str:
    """Return a path with every parameter as `{}`, for comparing templates."""
    return re.sub(r"\{[^}]+\}", "{}", path)


def _methods(route: Mapping[str, Any]) -> set[str]:
    """Return the methods a route answers, `_ANY_METHOD` when it lists none."""
    return set(route.get("methods") or [_ANY_METHOD])


def _has_client_key(schemes: Mapping[str, Mapping[str, Any]]) -> bool:
    """Whether a document declares its clients' key, HTTP `bearer` (AGI-6.13)."""
    return any(
        s.get("type") == "http" and str(s.get("scheme")).lower() == "bearer"
        for s in schemes.values()
    )


def _serves_a_client(target: Target, registry: Mapping[str, Any]) -> bool:
    """Whether a project of the registry reaches the target's server over REST."""
    return any(
        dep["project"] == target.name and "rest" in dep.get("via", [])
        for entry in registry.get("projects", [])
        if "plugin" not in entry.get("profiles", [])
        for dep in entry.get("depends_on", [])
    )


class Http:
    """NC-HTTP: the served routes and the OpenAPI document follow AGI §6.

    `routes.json`: each app answers `GET` and `HEAD` `/health` (`no_health`) and
    one of them `/api/v1/openapi.json` (`no_openapi_route`), which a front
    passes on with every path of `/api/v1/` (ECO-120); an app that is a
    tool's API serves nothing beside `/api/v1/`, `/ogcapi/`, `/health` and the
    documents (`foreign_prefix`); map tiles are under `/ogcapi/`
    (`tiles_outside_ogcapi`) and a GUI's own routes outside `/api/v1/`
    (`gui_route_in_api`); every other route of `/api/v1/`, but one that refuses
    a command the catalog does not serve, is in the document
    (`undocumented_route`), a deprecated alias too (REL-1.5): one that a
    decision keeps out of it is an entry of the baseline, since no member of a
    snapshot declares it.
    `openapi.json`: its `servers` URL resolves to `/api/v1` behind any prefix
    (`servers_url`), no path repeats it (`repeated_prefix`), each is served
    (`unserved_path`) by the methods it documents and no other, `HEAD` and
    `OPTIONS` aside (`method_differs`), a job's parameter is `job_id`
    (`job_parameter`), an operation that answers `401` names its security
    (`undeclared_security`) by schemes the document has (`unknown_scheme`), a
    write with a cookie a CSRF header, which is no credential's
    (`missing_csrf`), errors are `application/problem+json`
    (`not_problem_json`), and a server that a front or a tool calls declares
    their key, HTTP `bearer` (`no_client_key`). An empty `security` says that an
    operation is open, which a sign-in answering `401` is; it is a finding where
    the document has the clients' key, which every request but `/health` needs.
    """

    id = "NC-HTTP"

    def check(self, target: Target, context: Context) -> list[Finding]:
        """Return the findings on the snapshot's routes and OpenAPI document."""
        found: dict[str, Finding] = {}
        ref = target.tree.ref

        def add(
            stable: str, code: str, member: str, standard: str, message: str
        ) -> None:
            place = f"{ref}:{INTERFACE}/{member}"
            found.setdefault(
                stable,
                _finding(target, self.id, stable, code, place, standard, message),
            )

        routes = target.tree.member("routes.json")
        openapi = target.tree.member("openapi.json")
        catalog = target.tree.member("catalog.json")
        commands = catalog.get("commands", []) if isinstance(catalog, dict) else []
        if not isinstance(routes, dict) or "apps" not in routes:
            routes = None
        if not isinstance(openapi, dict) or "paths" not in openapi:
            openapi = None
        documented = self._document(openapi, routes, add) if openapi else None
        if routes:
            self._routes(target, routes, documented, commands, add)
        if openapi and _serves_a_client(target, context.registry):
            schemes = openapi.get("components", {}).get("securitySchemes") or {}
            if not _has_client_key(schemes):
                add(
                    "client-key",
                    "no_client_key",
                    "openapi.json",
                    "AGI-6.13",
                    "a front or a tool calls this server, but its document declares "
                    "no client key (HTTP bearer)",
                )
        return sorted(found.values())

    def _routes(
        self,
        target: Target,
        routes: Mapping[str, Any],
        documented: set[str] | None,
        commands: Sequence[Mapping[str, Any]],
        add: Any,
    ) -> None:
        apps = routes["apps"]
        # A command the catalog says is not served keeps a route that refuses it.
        refused = {
            f"{_API}/{c['name'].replace(' ', '/')}"
            for c in commands
            if c.get("rest") is None
        }
        own = _GUI_GROUPS - {c["name"].split(" ")[0] for c in commands}
        for app in apps:
            health = {
                method
                for route in app["routes"]
                if route["path"] == "/health"
                for method in _methods(route)
            }
            missing = set() if _ANY_METHOD in health else {"GET", "HEAD"} - health
            if missing:
                add(
                    f"health:{app['name']}",
                    "no_health",
                    "routes.json",
                    "AGI-6.11",
                    f"the app {app['name']} serves no {' or '.join(sorted(missing))} "
                    "/health",
                )
            for route in app["routes"]:
                path = route["path"]
                parts = path.strip("/").split("/")
                if "tiles" in parts and parts[0] != "ogcapi":
                    at = "/" + "/".join(parts[: parts.index("tiles") + 1])
                    add(
                        at,
                        "tiles_outside_ogcapi",
                        "routes.json",
                        "AGI-6.1",
                        f"map tiles at {at}/, not OGC API - Tiles under /ogcapi/",
                    )
                elif path == _API or path.startswith(f"{_API}/"):
                    if path not in refused:
                        self._api_route(path, parts, route, documented, own, add)
                elif (
                    app["name"] == "api"
                    and path not in _PUBLIC_PATHS
                    and parts[0] != "ogcapi"
                ):
                    add(
                        path,
                        "foreign_prefix",
                        "routes.json",
                        "AGI-6.1",
                        f"the tool's server serves {path} outside /api/v1/, "
                        "/ogcapi/ and /health",
                    )
        documents = {f"{_API}/openapi.json"}
        if _is_front(target.project):
            documents.add(f"{_API}/{{path:path}}")
        if not any(r["path"] in documents for app in apps for r in app["routes"]):
            add(
                "openapi",
                "no_openapi_route",
                "routes.json",
                "AGI-6.2",
                f"no app serves {_API}/openapi.json",
            )

    @staticmethod
    def _api_route(
        path: str,
        parts: Sequence[str],
        route: Mapping[str, Any],
        documented: set[str] | None,
        own: set[str],
        add: Any,
    ) -> None:
        group = parts[2] if len(parts) > 2 else ""
        if group in own:
            add(
                f"{_API}/{group}",
                "gui_route_in_api",
                "routes.json",
                "DEV-15.22",
                f"{_API}/{group} is a GUI's own route: under /api/, not {_API}/",
            )
            return
        if (
            documented is None
            or route["kind"] != "http"
            or group in {"", "docs", "openapi.json"}
            or ":path}" in path
        ):
            return
        if _shape(path) not in documented:
            add(
                path,
                "undocumented_route",
                "routes.json",
                "AGI-6.2",
                f"{path} is served but not in the OpenAPI document",
            )

    def _document(
        self, openapi: Mapping[str, Any], routes: Mapping[str, Any] | None, add: Any
    ) -> set[str]:
        """Check the document; return the served shapes of its paths."""
        member = "openapi.json"
        servers = [str(s.get("url", "")) for s in openapi.get("servers") or []]
        # A base that starts at the root is right only without a prefix.
        prefix = "/prefix"
        bases = {
            urljoin(f"{prefix}{_API}/openapi.json", url).rstrip("/") for url in servers
        }
        if bases != {f"{prefix}{_API}"}:
            add(
                "servers",
                "servers_url",
                member,
                "AGI-6.2",
                f"servers {servers or 'absent'} must be one relative URL that "
                f"resolves to {_API} behind any prefix",
            )
        repeated = [
            p for p in openapi["paths"] if p == _API or p.startswith(f"{_API}/")
        ]
        if repeated and any(base.endswith(_API) for base in bases):
            add(
                "paths",
                "repeated_prefix",
                member,
                "AGI-6.2",
                f"{len(repeated)} path(s) repeat {_API}, which servers already names",
            )
        served: dict[str, set[str]] = {}
        for app in routes["apps"] if routes else []:
            for route in app["routes"]:
                served.setdefault(_shape(route["path"]), set()).update(_methods(route))
        schemes = openapi.get("components", {}).get("securitySchemes") or {}
        documented, plain = set(), 0
        for path, item in openapi["paths"].items():
            # In a document whose paths start at the root, so do its other pages.
            rooted = path in repeated or (repeated and path in _PUBLIC_PATHS)
            full = path if rooted else f"{_API}{path}"
            documented.add(_shape(full))
            answered = served.get(_shape(full), set())
            named = {method.upper() for method in item if method in _OPERATIONS}
            if routes and not answered:
                add(
                    f"path:{path}",
                    "unserved_path",
                    member,
                    "AGI-6.2",
                    f"{full} is in the document but no app serves it",
                )
            elif (
                routes
                and _ANY_METHOD not in answered
                and answered - {"HEAD", "OPTIONS"} != named
            ):
                add(
                    f"methods:{path}",
                    "method_differs",
                    member,
                    "AGI-6.2",
                    f"{full} is documented with {', '.join(sorted(named)) or 'none'}, "
                    f"served with {', '.join(sorted(answered))}",
                )
            job = re.search(r"/jobs/\{([^}]+)\}", path)
            if job and job[1] != "job_id":
                add(
                    f"job:{path}",
                    "job_parameter",
                    member,
                    "AGI-6.10",
                    f"{path} names a job's id {job[1]!r}, not 'job_id'",
                )
            for method, operation in item.items():
                if method not in _OPERATIONS:
                    continue
                label = f"{method.upper()} {path}"
                self._security(label, method, operation, openapi, schemes, add)
                plain += sum(
                    "application/problem+json" not in response.get("content", {})
                    for status, response in operation.get("responses", {}).items()
                    if status[0] in "45" and "$ref" not in response
                )
        if plain:
            add(
                "errors",
                "not_problem_json",
                member,
                "AGI-6.3",
                f"{plain} error response(s) are not application/problem+json",
            )
        return documented

    @staticmethod
    def _security(
        label: str,
        method: str,
        operation: Mapping[str, Any],
        openapi: Mapping[str, Any],
        schemes: Mapping[str, Mapping[str, Any]],
        add: Any,
    ) -> None:
        required = operation.get("security", openapi.get("security"))
        if required is None or (not any(required) and _has_client_key(schemes)):
            if "401" in operation.get("responses", {}):
                add(
                    f"security:{label}",
                    "undeclared_security",
                    "openapi.json",
                    "AGI-6.2",
                    f"{label} answers 401 but names no security",
                )
            return
        for name in sorted({n for option in required for n in option} - set(schemes)):
            add(
                f"scheme:{name}",
                "unknown_scheme",
                "openapi.json",
                "AGI-6.2",
                f"{label} names the security scheme {name}, which the document lacks",
            )
        for option in required:
            used = [schemes.get(name, {}) for name in option]
            csrf = any(
                s.get("in") == "header"
                and str(s.get("name")).lower() not in _KEY_HEADERS
                for s in used
            )
            cookie = any(s.get("in") == "cookie" for s in used)
            if method != "get" and cookie and not csrf:
                add(
                    "csrf",
                    "missing_csrf",
                    "openapi.json",
                    "AGI-6.2",
                    f"{label} writes with a cookie but names no CSRF header with it",
                )


class Deploy:
    """NC-DEPLOY: `config.json` follows the deployment rules (DEV §13, §18).

    Ports: each server the registry gives a port has its key, `port` or
    `<server>_port`, and every such key that default (`port_not_declared`,
    `port_differs`). Credentials: each lists its `files`, its own fixed key file
    first and its own variable `<NAME>_FILE` second; without them its value
    comes from the environment (`credential_from_environment`), with other
    files, another order or a lone `*_FILE` the fixed file is missing
    (`no_fixed_key_file`). Addresses: a key with another tool's address stands
    outside the shared table (`own_address`), and a `services` key holds `tool`,
    a tool's name, and `url` per service and nothing else
    (`malformed_services`).
    """

    id = "NC-DEPLOY"

    def check(self, target: Target, context: Context) -> list[Finding]:
        """Return the findings on the snapshot's configuration."""
        config = target.tree.member("config.json")
        if not isinstance(config, dict) or "keys" not in config:
            return []
        keys: Mapping[str, Mapping[str, Any]] = config["keys"]
        place = f"{target.tree.ref}:{INTERFACE}/config.json"
        findings: list[Finding] = []

        def add(stable: str, code: str, standard: str, message: str) -> None:
            findings.append(
                _finding(target, self.id, stable, code, place, standard, message)
            )

        ports = (target.project.get("interfaces") or {}).get("ports") or {}
        for server, port in ports.items():
            names = [f"{server}_port"] + (["port"] if server == "server" else [])
            declared = {n: keys[n].get("default") for n in names if n in keys}
            if not declared:
                add(
                    f"port:{server}",
                    "port_not_declared",
                    "HUB-2.10",
                    f"the {server}'s registered port {port} is no key of config show",
                )
            elif wrong := [f"{n} {d}" for n, d in declared.items() if d != port]:
                add(
                    f"port:{server}",
                    "port_differs",
                    "HUB-2.10",
                    f"the {server}'s default is {', '.join(wrong)}, registered {port}",
                )
        self._credentials(target, keys, add)
        self._addresses(target, context, keys, add)
        return sorted(findings)

    @staticmethod
    def _key_files(project: str, name: str) -> tuple[list[str], list[str]]:
        """Return what a credential's two files may be, by its name in `config.json`.

        The variable is the credential's own with `_FILE`, with the project's
        name before a setting's (DEV-13.1, DEV-18.3). The fixed file has the
        same name (DEV-18.6), where a last `_KEY` may be left out: the standard
        writes `<tool>-api.key` and `<tool>-front.key` for `<TOOL>_API_KEY` and
        `<TOOL>_FRONT_KEY`, those two exactly (AGI-6.8, AGI-6.13). The admin key,
        `<PREFIX>ADMIN_API_KEY`, may also be `<project>-admin.key` (ECO-067).
        """
        variable = re.sub(r"[.-]", "_", name).upper()
        own = variable.removeprefix(f"{project.upper()}_")
        stem = own.lower().replace("_", "-")
        stems = [stem.removesuffix("-key")]
        if stem not in {"api-key", "front-key", stems[0]}:
            stems.append(stem)
        if stem == "admin-api-key":
            stems.append("admin")
        variables = dict.fromkeys([variable, f"{project.upper()}_{own}"])
        return (
            [f"keys/{project}-{s}.key" for s in stems],
            [f"{v}_FILE" for v in variables],
        )

    @classmethod
    def _credentials(
        cls, target: Target, keys: Mapping[str, Mapping[str, Any]], add: Any
    ) -> None:
        project = str(target.project["name"]).lower()
        named = {
            f.casefold() for entry in keys.values() for f in entry.get("files", [])
        }
        for name, entry in keys.items():
            if not entry["secret"]:
                continue
            files = entry.get("files")
            fixed, variables = cls._key_files(project, name)
            if files is None and name.casefold().endswith("_file"):
                if name.casefold() not in named:
                    add(
                        name,
                        "no_fixed_key_file",
                        "DEV-13.1",
                        f"{name} names a file, but no credential lists the fixed "
                        "key file before it",
                    )
            elif files is None:
                add(
                    name,
                    "credential_from_environment",
                    "DEV-13.1",
                    f"{name} lists no files: its value comes from the environment",
                )
            elif len(files) != 2 or files[0] not in fixed or files[1] not in variables:
                add(
                    name,
                    "no_fixed_key_file",
                    "DEV-13.1",
                    f"{name} reads {files}, not {' or '.join(fixed)} and then "
                    f"the file of {' or '.join(variables)}",
                )

    @staticmethod
    def _addresses(
        target: Target,
        context: Context,
        keys: Mapping[str, Mapping[str, Any]],
        add: Any,
    ) -> None:
        others = {
            str(entry["name"]).lower()
            for entry in context.registry.get("projects", [])
            if entry["name"] != target.name
        }
        for name in keys:
            words = name.lower().split("_")
            if words[-1] in {"url", "address"} and others & set(words[:-1]):
                add(
                    name,
                    "own_address",
                    "DEV-18.1",
                    f"{name} holds a computation's address outside [nogat.services]",
                )
        services = keys.get("services", {}).get("default")
        if services is None:
            return
        if not isinstance(services, dict) or not all(
            isinstance(entry, dict)
            and set(entry) == {"tool", "url"}
            and re.fullmatch(r"[a-z][a-z0-9-]*", str(entry["tool"] or ""))
            and re.match(r"^https?://[^/@?#]+(/[^?#]*)?$", str(entry["url"]))
            for entry in services.values()
        ):
            add(
                "services",
                "malformed_services",
                "DEV-18.1",
                "services must map each service to exactly its tool's name and url",
            )


RULES: dict[str, Rule] = {
    rule.id: rule
    for rule in (
        Schema(),
        ErrorCodes(),
        Parity(),
        Names(),
        Units(),
        CommandLine(),
        Data(),
        Copies(),
        Http(),
        Deploy(),
    )
}
# Rules that read the tree or the checkouts, not the snapshot, run without one.
WITHOUT_SNAPSHOT = {"NC-SCHEMA", "NC-COPIES", "NC-PINS", "NC-LIB"}


def check(
    targets: Sequence[Target],
    registry: Mapping[str, Any],
    *,
    rules: Mapping[str, Rule] | None = None,
    only: str | None = None,
) -> list[Finding]:
    """Run the rules (or the one `only` names) on every target; sorted findings.

    A target without `interface/` gets only the rules that read its tree, not
    its snapshot (NC-COPIES), and `no_snapshot` where it has an interface.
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
            if not snapshot and rule.id not in WITHOUT_SNAPSHOT:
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
    "/* Copied from Nogat design/tokens.css at {ref} (commit {commit}, DEV-15.3). "
    "Do not edit here:\n   change Nogat, then copy again. */\n"
)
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
    if required.name == "nogat_cli.py":
        return "scripts/nogat_cli.py"
    if required.name == "tokens.css":
        return f"src/{str(project['name']).lower()}/gui/web/nogat/tokens.css"
    return f"schemas/nogat/{required.name}"


def readme_place(project_paths: Iterable[str]) -> str:
    """Where the generated list goes: beside the project's copy of the registry."""
    held = [
        p
        for p in project_paths
        if PurePosixPath(p).name == "error_registry.json" and not _ignored(p)
    ]
    if len(held) != 1:
        return README
    return str(PurePosixPath(held[0]).parent / "README.md")


def plan_sync(
    project: Mapping[str, Any],
    project_paths: Sequence[str],
    read_source: Callable[[str], bytes],
    *,
    ref: str,
    commit: str,
    computes: bool = True,
    held: Mapping[str, str] | None = None,
) -> list[Write]:
    """Return the files `sync` writes into a project's checkout, README included.

    From Nogat's `ref` (a tag of the standard, or a plan branch while its
    version is in preparation), byte for byte: each copy NC-COPIES requires,
    to each path that already holds it or its default place, and every other
    copy the project holds, `held` naming the source of each path;
    `tokens.css` gets DEV-15.3's comment naming the ref before Nogat's bytes;
    `computes=False` leaves the computes-only copies out. The generated README
    beside the project's error registry lists what was copied.
    """
    dropped = set() if computes else {"nogat_formulas.py", "card-1.schema.json"}
    sources = {
        path: source
        for path, source in (held or {}).items()
        if PurePosixPath(source).name not in dropped
    }
    for required in required_copies(project):
        if not required.copied or (required.computes_only and not computes):
            continue
        assert required.source is not None
        for path in holding(project_paths, required) or [
            default_place(project, required)
        ]:
            sources[path] = required.source
    writes: list[Write] = []
    for path, source in sorted(sources.items()):
        data = read_source(source)
        if PurePosixPath(source).name == "tokens.css":
            data = TOKENS_COMMENT.format(ref=ref, commit=commit[:7]).encode() + data
        writes.append(Write(path, data, source))
    lines = [
        "# Copies of Nogat",
        "",
        (
            f"Generated by `uv run scripts/ecosystem.py sync {project['name']}` from "
            f"Nogat's `{ref}` (commit `{commit[:12]}`); do not edit. Each file "
            "is a byte-for-byte copy (DEV-15.6), `tokens.css` apart from its "
            "leading comment (DEV-15.3)."
        ),
        "",
        "| File | Source in Nogat | SHA-256 |",
        "|---|---|---|",
        *[
            f"| `{w.path}` | `{w.source}` | `{hashlib.sha256(w.data).hexdigest()}` |"
            for w in writes
        ],
    ]
    readme = ("\n".join(lines) + "\n").encode()
    writes.append(Write(readme_place(project_paths), readme, "generated"))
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
