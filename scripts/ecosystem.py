"""Validate ecosystem.yaml, generate the map and AGENTS.md, compare dependencies.

Usage:
    uv run scripts/ecosystem.py validate
    uv run scripts/ecosystem.py map            # write docs/ECOSYSTEM_MAP.md
    uv run scripts/ecosystem.py map --check    # exit 4 when the map is stale
    uv run scripts/ecosystem.py agents         # write AGENTS.md (HUB-4.3)
    uv run scripts/ecosystem.py agents --check # exit 4 when AGENTS.md is stale
    uv run scripts/ecosystem.py deps           # third-party ranges across checkouts
    uv run scripts/ecosystem.py deps --installed   # also versions in each .venv
    uv run scripts/ecosystem.py drift          # pins against tags; copies of Nogat
    uv run scripts/ecosystem.py standard       # IDs, links, budgets, copies
    uv run scripts/ecosystem.py standard --write   # regenerate blocks, then check
    uv run scripts/ecosystem.py set check [--ref BRANCH]  # pins against the set
    uv run scripts/ecosystem.py set apply --project P [--path DIR]  # pin P to the set
    uv run scripts/ecosystem.py set bump P [--rev REF]  # move P in the set
    uv run scripts/ecosystem.py set readme [--check]    # the set's README.md
    uv run scripts/ecosystem.py set verify --workdir DIR [--member P]  # REL-6.5
    uv run scripts/ecosystem.py social [--project P] [--no-review]  # design/social/
    uv run scripts/ecosystem.py conformance [--project P [--ref R]] [--rule NC-X]
        [--report] [--candidate N [--tables]]   # NC-* rules on interface/ (ECO-123)
        [--write-baseline --entry RULE:ID --remove-with TEXT]   # known findings
    uv run scripts/ecosystem.py sync P [--std X.Y] [--no-computes] [--check]  # copies

Checkouts are resolved as siblings of Nogat or under NOGAT_WORKSPACE (HUB §3).
"""

from __future__ import annotations

import argparse
import ast
import functools
import graphlib
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from collections import Counter
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from typing import Any, NoReturn
from urllib.parse import urlsplit

import conformance
import guide
import jsonschema
import social
import standard
import yaml
from packaging.requirements import InvalidRequirement, Requirement
from packaging.specifiers import SpecifierSet
from packaging.utils import canonicalize_name
from packaging.version import InvalidVersion, Version

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "ecosystem.yaml"
SCHEMA = ROOT / "schemas" / "ecosystem.schema.json"
ERROR_SCHEMA = ROOT / "schemas" / "agent" / "error-1.schema.json"
MAP = ROOT / "docs" / "ECOSYSTEM_MAP.md"
AGENTS = ROOT / "AGENTS.md"
RELEASE_SETS = ROOT / "release-sets"
CANDIDATE = re.compile(r"^candidate-(\d+)$")
FULL_COMMIT = re.compile(r"^[0-9a-f]{40}$")
RUN_URL = re.compile(r"^https://github\.com/[^/\s]+/[^/\s]+/actions/runs/\d+$")

LOCAL_PATH = re.compile(r"(^|\s)(/home/|/Users/|~/|[A-Za-z]:\\)")
COMMIT = re.compile(r"^[0-9a-f]{7,40}$")
STANDARDS = ROOT / "standards"
VOCABULARY = STANDARDS / "vocabulary.json"
VOCABULARY_SCHEMA = ROOT / "schemas" / "vocabulary" / "vocabulary-1.schema.json"
README_VERSION = re.compile(r"^Standard (\d+\.\d+)\b", re.MULTILINE)
TOPIC_VERSION = re.compile(r"^Part of standard (\S+)", re.MULTILINE)
VERSIONLESS = {"README.md", "DECISIONS.md"}
INCLUDE = re.compile(r"^(-r|--requirement)(\s+|=)(?P<path>\S+)")
OPTION = re.compile(r"\s+--?[A-Za-z]")
ERROR_REGISTRY = "standards/error_registry.json"
# What projects copy of Nogat (DEV-15.6): files, and directories filtered by
# `nogat_sources`. Of design/kit/, each REST server copies the API page and not
# the manifest (AGI-6.12); of design/social/, each GUI only its own project's
# og-image.png (ECO-102).
COPIED_PATHS = (
    "schemas/agent",
    "schemas/exchange",
    "schemas/formula",
    "schemas/log",
    ERROR_REGISTRY,
    "standards/vocabulary.json",
    "standards/reference/nogat_formulas.py",
    "standards/reference/nogat_logging.py",
    "standards/reference/nogat_interface.py",
    "standards/reference/nogat_cli.py",
    "standards/reference/nogat_http.py",
    "standards/reference/hydrological_year.json",
    "design/tokens.css",
    "design/marks",
    "design/kit",
    "design/social",
)
COPIED_SCHEMAS = ("schemas/agent", "schemas/exchange", "schemas/formula", "schemas/log")
KIT_MANIFEST = "design/kit/nogat-kit.json"
SOCIAL_IMAGE = "og-image.png"
COPY_HEADER = re.compile(rb"\A/\*.*?\*/(\r?\n)?", re.DOTALL)


class Failure(Exception):
    """An outcome reported as a registry error (ERR §2, ECO-044)."""

    def __init__(
        self,
        code: str,
        message: str,
        *,
        hint: str | None = None,
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(message)
        self.code = code
        self.message = message
        self.hint = hint
        self.details = details or {}


class RegistryError(Failure):
    """A file the tooling reads is missing or malformed; the message names it."""

    def __init__(self, message: str, code: str = "data_error") -> None:
        super().__init__(code, message)


def _os_code(error: OSError) -> str:
    return "not_found" if isinstance(error, FileNotFoundError) else "io_error"


def _shown(path: Path) -> str:
    """Path for messages, relative to Nogat (siblings appear as `../<Project>`)."""
    return os.path.relpath(path, ROOT)


def _read(path: Path) -> str:
    """Text of a UTF-8 file; RegistryError names the file when it cannot be read."""
    try:
        return path.read_text(encoding="utf-8")
    except OSError as e:
        raise RegistryError(f"{_shown(path)}: cannot read: {e}", _os_code(e)) from e
    except UnicodeDecodeError as e:
        raise RegistryError(f"{_shown(path)}: not UTF-8: {e}") from e


def _read_json(path: Path) -> Any:
    """Parse a JSON file; RegistryError names the file when it is not valid JSON."""
    try:
        return json.loads(_read(path))
    except json.JSONDecodeError as e:
        raise RegistryError(f"{_shown(path)}: not valid JSON: {e}") from e


def load() -> dict[str, Any]:
    """Read ecosystem.yaml; raise RegistryError when it cannot be read as a mapping."""
    try:
        data = yaml.safe_load(_read(REGISTRY))
    except yaml.YAMLError as e:
        raise RegistryError(f"{_shown(REGISTRY)}: not valid YAML: {e}") from e
    if not isinstance(data, dict):
        raise RegistryError(f"{REGISTRY.name}: top level must be a mapping")
    return data


def _strings(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [s for v in value.values() for s in _strings(v)]
    if isinstance(value, list):
        return [s for v in value for s in _strings(v)]
    return []


def standard_version_problems(version: str) -> list[str]:
    """Check that every statement of the standard version agrees (HUB-6.1).

    Every topic document in `standards/` carries a "Part of standard X.Y"
    line near the top; README.md has the "Standard X.Y" line instead and
    DECISIONS.md is a versionless log.
    """
    problems: list[str] = []
    readme = _read(STANDARDS / "README.md")
    found = README_VERSION.search(readme)
    if found is None:
        problems.append("standards/README.md: no 'Standard X.Y' version line")
    elif found.group(1) != version:
        problems.append(
            f"standards/README.md: version {found.group(1)} "
            f"!= standard_version {version}"
        )
    registry = _read_json(STANDARDS / "error_registry.json")
    if registry.get("standard_version") != version:
        problems.append(
            f"standards/error_registry.json: standard_version "
            f"{registry.get('standard_version')!r} != {version}"
        )
    for path in sorted(STANDARDS.glob("*.md")):
        if path.name in VERSIONLESS:
            continue
        head = "\n".join(_read(path).splitlines()[:5])
        header = TOPIC_VERSION.search(head)
        if header is None:
            problems.append(f"standards/{path.name}: no 'Part of standard X.Y' line")
        elif header.group(1) != version:
            problems.append(
                f"standards/{path.name}: "
                f"'Part of standard {header.group(1)}' != {version}"
            )
    return problems


def validate(registry: dict[str, Any]) -> list[str]:
    """Return problems: schema violations first, then cross-reference errors."""
    schema = _read_json(SCHEMA)
    validator = jsonschema.Draft202012Validator(schema)
    problems = [
        f"{'/'.join(map(str, e.absolute_path)) or '<root>'}: {e.message}"
        for e in sorted(
            validator.iter_errors(registry),
            key=lambda e: list(map(str, e.absolute_path)),
        )
    ]
    if problems:
        return problems

    for kind in ("providers", "data_sources"):
        ids = Counter(entry["id"] for entry in registry[kind])
        problems += [f"{kind}: {i!r} is listed twice" for i, n in ids.items() if n > 1]
    providers = {p["id"] for p in registry["providers"]}
    problems += [
        f"data source {s['id']!r}: unknown provider {s['provider']!r} (HUB-2.7)"
        for s in registry["data_sources"]
        if s["provider"] not in providers
    ]
    sourced = {s["provider"] for s in registry["data_sources"]}
    problems += [
        f"provider {p!r} has no data source (HUB-2.7)"
        for p in sorted(providers - sourced)
    ]
    sources = {s["id"] for s in registry["data_sources"]}
    projects = {p["name"]: p for p in registry["projects"]}
    if len(projects) != len(registry["projects"]):
        problems.append("project names are not unique")

    provided: dict[str, str] = {}
    for p in registry["projects"]:
        for item in p["provides"]:
            owner = provided.setdefault(item["id"], p["name"])
            if owner != p["name"]:
                problems.append(
                    f"{p['name']}: provides id {item['id']!r} "
                    f"already provided by {owner}"
                )

    collections: dict[str, str] = {}
    for p in registry["projects"]:
        for collection in p["interfaces"].get("ogcapi", []):
            owner = collections.setdefault(collection, p["name"])
            if owner != p["name"]:
                problems.append(
                    f"{p['name']}: OGC API collection {collection!r} "
                    f"already served by {owner} (AGI-6.9)"
                )

    ports: dict[int, str] = {}
    for p in registry["projects"]:
        interfaces = p["interfaces"]
        if (interfaces["rest"] or interfaces.get("gui")) and "ports" not in interfaces:
            problems.append(
                f"{p['name']}: its server has no registered port (HUB-2.10)"
            )
        for server, port in interfaces.get("ports", {}).items():
            here = f"{p['name']} ({server})"
            holder = ports.setdefault(port, here)
            if holder != here:
                problems.append(
                    f"{here}: port {port} is already registered by {holder} (HUB-2.10)"
                )

    for p in registry["projects"]:
        name = p["name"]
        for source in p["data_sources"]:
            if source not in sources:
                problems.append(f"{name}: unknown data source {source!r}")
        if ("plugin" in p["profiles"]) != ("qgis" in p["distribution"]):
            problems.append(
                f"{name}: distribution.qgis is given by a plugin "
                "and only by one (DEV §1)"
            )
        for dep in p["depends_on"]:
            producer = dep["project"]
            if producer == name:
                problems.append(f"{name}: depends on itself")
                continue
            if producer not in projects:
                problems.append(f"{name}: depends on unknown project {producer!r}")
                continue
            if guide.is_private(projects[producer]) and not guide.is_private(p):
                problems.append(
                    f"{name}: a public project depends on the private {producer} "
                    "(DEV §1)"
                )
            own = {i["id"] for i in projects[producer]["provides"]}
            for fmt in dep["exchange"]:
                if fmt not in own:
                    problems.append(
                        f"{name} -> {producer}: {fmt!r} is not in {producer}.provides"
                    )

    for name in registry.get("outside_consumers") or []:
        if name not in projects:
            problems.append(f"outside_consumers: unknown project {name!r}")
        elif not projects[name].get("python_manifests"):
            problems.append(
                f"outside_consumers: {name} has no python_manifests (HUB-4.9)"
            )

    if (cycle := _package_cycle(registry)) is not None:
        problems.append(
            f"package dependencies form a circle: {', '.join(cycle)} (REL-6.6)"
        )
    problems.extend(guide.route_problems(registry))

    for s in _strings(registry):
        if LOCAL_PATH.search(s):
            problems.append(f"local path in registry (HUB-2.4): {s!r}")
    problems.extend(standard_version_problems(registry["standard_version"]))
    return problems


def _code(items: list[str]) -> str:
    return ", ".join(f"`{i}`" for i in items) if items else "—"


def _node(name: str) -> str:
    return re.sub(r"\W", "_", name)


def render(registry: dict[str, Any]) -> str:
    """Return docs/ECOSYSTEM_MAP.md generated from the registry (HUB-4.5)."""
    projects = registry["projects"]
    sources = {s["id"]: s for s in registry["data_sources"]}
    edges = [(p, d) for p in projects for d in p["depends_on"]]

    out: list[str] = [
        "# Ecosystem map",
        "",
        "<!-- Generated by `uv run scripts/ecosystem.py map` from ecosystem.yaml."
        " Do not edit. -->",
        "",
        "Projects, dependencies and data exchanged between them. Source of truth:",
        "[`ecosystem.yaml`](../ecosystem.yaml) (standard",
        f"{registry['standard_version']}, "
        "[ECOSYSTEM_HUB](../standards/ECOSYSTEM_HUB.md)).",
        "",
        "## Data flow",
        "",
        "Arrows run from producer to consumer and carry the transport. Dotted",
        "arrows are planned dependencies or file and store exchanges without a",
        "package dependency (labelled).",
        "",
        "```mermaid",
        "flowchart LR",
    ]
    for p in projects:
        label = f"{p['name']}<br/>{p['status']}"
        out.append(f'  {_node(p["name"])}["{label}"]')
    out.append("  subgraph external[External data sources]")
    for s in registry["data_sources"]:
        out.append(f'    src_{_node(s["id"])}(["{s["id"]}"])')
    out.append("  end")
    for p in projects:
        for s in p["data_sources"]:
            out.append(f"  src_{_node(s)} --> {_node(p['name'])}")
    for consumer, dep in edges:
        label = "/".join(dep["via"])
        if dep["status"] == "planned":
            arrow = f"-. planned: {label} .->"
        elif dep["kind"] == "data":
            arrow = f"-. {label}, no package .->"
        else:
            arrow = f"-- {label} -->"
        out.append(f"  {_node(dep['project'])} {arrow} {_node(consumer['name'])}")
    out += ["```", ""]

    out += [
        "## Projects",
        "",
        "| Project | Profiles | Status | Summary |",
        "|---|---|---|---|",
    ]
    for p in projects:
        out.append(
            f"| [{p['name']}]({p['repo']}) | {', '.join(p['profiles'])} "
            f"| {p['status']} | {guide.cell(p['summary'])} |"
        )
    out.append("")

    out += [
        "## Dependencies and exchanged data",
        "",
        "| Consumer | Producer | Kind | Status | Via | Exchanged data |",
        "|---|---|---|---|---|---|",
    ]
    for consumer, dep in edges:
        out.append(
            f"| {consumer['name']} | {dep['project']} | {dep['kind']} "
            f"| {dep['status']} | {', '.join(dep['via'])} "
            f"| {_code(dep['exchange'])} |"
        )
    out.append("")

    notes = [(c, d) for c, d in edges if d.get("note") or d.get("uses")]
    if notes:
        out += ["### Details", ""]
        for consumer, dep in notes:
            parts = []
            if dep.get("uses"):
                parts.append(f"uses {_code(dep['uses'])}")
            if dep.get("note"):
                parts.append(dep["note"])
            out.append(
                f"- **{consumer['name']} → {dep['project']}**: " + "; ".join(parts)
            )
        out.append("")

    out += ["## What each project provides", ""]
    for p in projects:
        if not p["provides"]:
            continue
        out += [
            f"### {p['name']}",
            "",
            "| Id | Kind | Consumers | Description |",
            "|---|---|---|---|",
        ]
        for item in p["provides"]:
            consumers = [
                c["name"] + (" (planned)" if d["status"] == "planned" else "")
                for c, d in edges
                if d["project"] == p["name"] and item["id"] in d["exchange"]
            ]
            out.append(
                f"| `{item['id']}` | {item['kind']} | {', '.join(consumers) or '—'} "
                f"| {guide.cell(item['summary'])} |"
            )
        out.append("")

    out += [
        "## External data sources",
        "",
        "Direct access only; data obtained through another project is shown in the",
        "data-flow diagram.",
        "",
        "| Source | Provider | Area | Licence | Accessed directly by |",
        "|---|---|---|---|---|",
    ]
    for sid, s in sources.items():
        users = [p["name"] for p in projects if sid in p["data_sources"]]
        out.append(
            f"| [{s['name']}]({s['url']}) | `{s['provider']}` | {s['country']} "
            f"| {guide.cell(s['licence'])} | {', '.join(users) or '—'} |"
        )
    out.append("")
    return "\n".join(out)


def workspace() -> Path:
    """Directory holding the project checkouts (HUB §3)."""
    return Path(os.environ.get("NOGAT_WORKSPACE") or ROOT.parent)


def checkout(project: dict[str, Any]) -> Path:
    """Return a project's checkout: the workspace directory named like its repository.

    The directory is the last segment of `repo` (HUB-3.1), which may differ
    from the registry `name` while the repository keeps an older name.
    """
    repo: str = project["repo"]
    path = urlsplit(repo).path.strip("/").removesuffix(".git")
    return workspace() / (path.rpartition("/")[2] or project["name"])


# Projects' trees at a git ref, by name; a project without one is read on disk.
Trees = Mapping[str, conformance.Tree]


@dataclass(frozen=True)
class Files:
    """A project's files: its checkout's working tree, or `tree`, a git ref of it."""

    directory: Path
    tree: conformance.Tree | None = None

    def tracked(self) -> list[str]:
        """Return the paths git tracks in the working tree or holds at the ref."""
        if self.tree is not None:
            return self.tree.paths()
        listed = _git(self.directory, "ls-files", "-z").split("\0")
        return sorted(p for p in listed if p)

    def data(self, path: str) -> bytes | None:
        """Return the bytes of a tracked path, None when it cannot be read."""
        if self.tree is not None:
            return self.tree.read(path)
        try:
            return (self.directory / path).read_bytes()
        except OSError:
            return None

    def manifest(self, path: str) -> tuple[Path, Callable[[Path], str]] | None:
        """Return a manifest's path and its reader, None when it is absent."""
        full = self.directory / path
        if self.tree is not None:
            if path not in self.tree.paths():
                return None
            return full, _reader_at(self.directory, self.tree.ref)
        return (full, _read) if full.is_file() else None


def _names_repo(req: Requirement, sources: list[dict[str, Any]], repo: str) -> bool:
    """Whether the requirement's URL or one of its uv sources is the repository."""
    urls = [req.url or "", *(str(s.get("git") or s.get("url") or "") for s in sources)]
    return any(repo.lower() in url.lower() for url in urls)


def _toml(path: Path, read: Callable[[Path], str] = _read) -> dict[str, Any]:
    """Parse a TOML file; RegistryError names the file when it is not valid TOML."""
    try:
        return tomllib.loads(read(path))
    except tomllib.TOMLDecodeError as e:
        raise RegistryError(f"{_shown(path)}: not valid TOML: {e}") from e


def _uv_sources(
    path: Path, read: Callable[[Path], str] = _read
) -> dict[str, list[dict[str, Any]]]:
    """`[tool.uv.sources]` of a pyproject.toml by package name; {} for other files.

    uv installs a dependency named there from its source, whatever the
    requirement says; a name may list several sources chosen by markers.
    Raises RegistryError when the file cannot be read or parsed.
    """
    if path.suffix != ".toml":
        return {}
    sources = _toml(path, read).get("tool", {}).get("uv", {}).get("sources") or {}
    return {
        canonicalize_name(name): entry if isinstance(entry, list) else [entry]
        for name, entry in sources.items()
    }


def _requirement_lines(
    path: Path,
    seen: frozenset[Path] = frozenset(),
    read: Callable[[Path], str] = _read,
) -> list[str]:
    r"""Return the requirement strings of a pyproject.toml or requirements file.

    pyproject.toml contributes dependencies, extras and dependency groups. A
    requirements file is read as pip reads it: `\` continues a line, options
    after a requirement (`--hash=…`) and comments are dropped, `-r` includes
    are followed and other option lines (`-e`, `-c`, `--index-url`) skipped.
    `read` returns a file's text (the disk by default, a git ref in `set check`).
    Raises RegistryError when a file cannot be read or parsed.
    """
    if path.suffix == ".toml":
        data = _toml(path, read)
        project = data.get("project", {})
        lines = list(project.get("dependencies") or [])
        for extra in (project.get("optional-dependencies") or {}).values():
            lines += extra
        for group in (data.get("dependency-groups") or {}).values():
            lines += [item for item in group if isinstance(item, str)]
        return lines
    text = read(path)
    lines = []
    seen = seen | {Path(os.path.normpath(path))}
    for raw in text.replace("\\\n", " ").splitlines():
        line = raw.split(" #")[0].strip()
        if not line or line.startswith("#"):
            continue
        include = INCLUDE.match(line)
        if include:
            target = Path(os.path.normpath(path.parent / include["path"]))
            if target not in seen:
                lines += _requirement_lines(target, seen, read)
            continue
        if line.startswith("-"):
            continue
        lines.append(OPTION.split(line, maxsplit=1)[0].strip())
    return lines


def declared(
    registry: dict[str, Any], trees: Trees | None = None
) -> tuple[dict[str, dict[str, SpecifierSet]], list[str]]:
    """Third-party requirements per package and project, plus notes on skips.

    The manifests are those of the checkouts' working trees, or of `trees`.
    """
    ecosystem = {canonicalize_name(p["name"]) for p in registry["projects"]}
    ecosystem |= {
        canonicalize_name(n)
        for p in registry["projects"]
        for n in p["distribution"].values()
        if n
    }
    result: dict[str, dict[str, SpecifierSet]] = {}
    notes: list[str] = []
    for p in registry["projects"]:
        manifests = p.get("python_manifests") or []
        checkout_dir = checkout(p)
        if manifests and not checkout_dir.is_dir():
            notes.append(f"{p['name']}: no checkout at {checkout_dir}")
            continue
        files = Files(checkout_dir, (trees or {}).get(p["name"]))
        for manifest in manifests:
            found = files.manifest(manifest)
            if found is None:
                notes.append(f"{p['name']}: {manifest} missing")
                continue
            path, read = found
            try:
                lines = _requirement_lines(path, read=read)
                sources = _uv_sources(path, read)
            except Failure as e:
                notes.append(f"{p['name']}: {e}")
                continue
            for line in lines:
                try:
                    req = Requirement(line)
                except InvalidRequirement:
                    notes.append(f"{p['name']}: cannot parse {line!r} in {manifest}")
                    continue
                name = canonicalize_name(req.name)
                if (
                    name in ecosystem
                    or req.url
                    or any(
                        _names_repo(req, sources.get(name, []), q["repo"])
                        for q in registry["projects"]
                    )
                ):
                    continue
                specs = result.setdefault(name, {})
                specs[p["name"]] = specs.get(p["name"], SpecifierSet()) & req.specifier
    return result, notes


def _just_above(version: Version) -> Version:
    """Return a release above `version`, below every release sorting after it."""
    release = (*version.release, *[0] * 8, 1)
    return Version(".".join(map(str, release)))


def range_conflicts(specs: dict[str, SpecifierSet]) -> str | None:
    """Describe why the declared ranges cannot share one version, or None.

    The versions that satisfy every range form intervals bounded by the
    versions the ranges name. Each bound and the release just above it, plus
    version 0, are tried; an empty intersection has no such candidate.
    """
    candidates: set[Version] = {Version("0")}
    for spec in specs.values():
        for s in spec:
            try:
                bound = Version(s.version.removesuffix(".*"))
            except InvalidVersion:
                continue
            candidates |= {bound, _just_above(bound)}
    if any(
        all(spec.contains(v, prereleases=True) for spec in specs.values())
        for v in candidates
    ):
        return None
    return "no version satisfies " + "; ".join(f"{p} {s}" for p, s in specs.items())


def installed(
    registry: dict[str, Any],
) -> tuple[dict[str, tuple[str, dict[str, str]]], list[str]]:
    """Python and package versions of each checkout's .venv, plus notes on skips.

    The environment is the .venv next to the project's first manifest.
    """
    found: dict[str, tuple[str, dict[str, str]]] = {}
    notes: list[str] = []
    for p in registry["projects"]:
        manifests = p.get("python_manifests") or []
        if not manifests:
            continue
        base = (checkout(p) / manifests[0]).parent
        python = next(
            (
                c
                for c in (
                    base / ".venv" / "bin" / "python",
                    base / ".venv" / "Scripts" / "python.exe",
                )
                if c.exists()
            ),
            None,
        )
        if python is None:
            continue
        try:
            listed = subprocess.run(
                ["uv", "pip", "list", "--format", "json", "--python", str(python)],
                capture_output=True,
                text=True,
                check=True,
            )
            version = subprocess.run(
                [str(python), "-V"], capture_output=True, text=True, check=True
            )
            packages = json.loads(listed.stdout)
        except (OSError, subprocess.CalledProcessError, json.JSONDecodeError) as e:
            notes.append(f"{p['name']}: cannot list {python}: {e}")
            continue
        found[p["name"]] = (
            version.stdout.split()[-1],
            {canonicalize_name(x["name"]): x["version"] for x in packages},
        )
    return found, notes


def report_deps(registry: dict[str, Any], with_installed: bool) -> int:
    """Print third-party ranges shared by projects; Failure when some cannot agree."""
    specs, notes = declared(registry)
    shared = {name: s for name, s in sorted(specs.items()) if len(s) > 1}
    conflicts = {name: why for name, s in shared.items() if (why := range_conflicts(s))}
    print(
        f"Declared third-party ranges: {len(specs)} packages, "
        f"{len(shared)} declared by two or more projects"
    )
    print()
    for name, per_project in shared.items():
        flag = f"  CONFLICT: {conflicts[name]}" if name in conflicts else ""
        ranges = "; ".join(f"{p} {s or '*'}" for p, s in per_project.items())
        print(f"  {name}: {ranges}{flag}")
    if with_installed:
        envs, env_notes = installed(registry)
        notes += env_notes
        print()
        print(
            "Installed environments: "
            + ", ".join(f"{p} (Python {v})" for p, (v, _) in envs.items())
        )
        names = sorted({n for _, pkgs in envs.values() for n in pkgs})
        differing = []
        for n in names:
            versions = {p: pkgs[n] for p, (_, pkgs) in envs.items() if n in pkgs}
            if len(set(versions.values())) > 1:
                differing.append((n, versions))
        print(f"Packages with different versions across environments: {len(differing)}")
        for n, versions in differing:
            print(f"  {n}: " + "; ".join(f"{p} {v}" for p, v in versions.items()))
    for note in notes:
        print(f"note: {note}", file=sys.stderr)
    if conflicts:
        raise Failure(
            "conflict",
            f"{len(conflicts)} package(s) have ranges no single version satisfies",
            hint="align the ranges before preparing a release set (REL-6.4)",
            details={"reason": "range_conflict", "packages": sorted(conflicts)},
        )
    return 0


def _latest_tag(checkout: Path) -> str | None:
    """Newest `v*` release tag of a checkout, or None without tags or git.

    Tags are ordered as versions; a pre-release tag is the latest only when
    the checkout has no final release tag.
    """
    try:
        done = subprocess.run(
            ["git", "-C", str(checkout), "tag", "--list", "v*"],
            capture_output=True,
            text=True,
            check=True,
        )
    except (OSError, subprocess.CalledProcessError):
        return None
    versions: list[tuple[bool, Version, str]] = []
    for tag in done.stdout.split():
        try:
            version = Version(tag.removeprefix("v"))
        except InvalidVersion:
            continue
        versions.append((not version.is_prerelease, version, tag))
    return max(versions)[2] if versions else None


def _matches(
    req: Requirement, sources: list[dict[str, Any]], producer: dict[str, Any]
) -> bool:
    """Whether a requirement names the producer.

    A match is the import name, the PyPI name, `nogat-<project>` or the
    producer's repository URL in the requirement or in its uv `sources`.
    """
    if canonicalize_name(req.name) in _package_names(producer):
        return True
    return _names_repo(req, sources, producer["repo"])


def _package_names(project: Mapping[str, Any]) -> set[str]:
    """Names a requirement may give a project's package, canonical."""
    distribution = project["distribution"]
    names = (
        distribution["import_name"],
        distribution["pypi"],
        f"nogat-{project['name']}",
    )
    return {canonicalize_name(n) for n in names if n}


def _requirements(lines: Iterable[str]) -> Iterator[Requirement]:
    """Parse requirement strings; one that is no valid requirement is skipped."""
    for line in lines:
        try:
            yield Requirement(line)
        except InvalidRequirement:
            continue


def _bare_siblings(
    registry: Mapping[str, Any], consumer: str, data: Mapping[str, Any]
) -> dict[str, list[str]]:
    """Other projects a package's metadata names without an address (REL-5.1).

    Each with the places in `[project]` that name it: `dependencies` or an
    extra. A manifest that builds no package, as uv decides it, publishes no
    metadata; a project on PyPI may be named by its `distribution.pypi`
    (REL-5.2).
    """
    if not data.get("tool", {}).get("uv", {}).get("package", "build-system" in data):
        return {}
    siblings: dict[str, str] = {}
    for project in registry["projects"]:
        if project["name"] != consumer:
            names = _package_names(project) | {canonicalize_name(project["name"])}
            names.discard(canonicalize_name(project["distribution"]["pypi"] or ""))
            siblings.update(dict.fromkeys(names, project["name"]))
    metadata = data.get("project", {})
    places = {"dependencies": metadata.get("dependencies") or []}
    for extra, lines in (metadata.get("optional-dependencies") or {}).items():
        places[f"extra {extra}"] = lines
    found: dict[str, list[str]] = {}
    for place, lines in places.items():
        for req in _requirements(lines):
            sibling = siblings.get(canonicalize_name(req.name))
            if sibling is not None and not req.url:
                found.setdefault(sibling, []).append(place)
    return found


def _build_backends(data: Mapping[str, Any]) -> set[str]:
    """Names of the packages a manifest's `[build-system]` requires."""
    lines = data.get("build-system", {}).get("requires") or []
    return {canonicalize_name(req.name) for req in _requirements(lines)}


def _backend_versions(data: Mapping[str, Any]) -> dict[str, Version]:
    """Exact versions of `[tool.uv] build-constraint-dependencies` by name (DEV-6.3).

    A range, a wildcard and a constraint under a marker fix no version.
    """
    uv = data.get("tool", {}).get("uv", {})
    versions: dict[str, Version] = {}
    for req in _requirements(uv.get("build-constraint-dependencies") or []):
        specifiers = list(req.specifier)
        if (
            len(specifiers) == 1
            and specifiers[0].operator == "=="
            and not specifiers[0].version.endswith(".*")
            and req.marker is None
        ):
            versions[canonicalize_name(req.name)] = Version(specifiers[0].version)
    return versions


def _pin(req: Requirement) -> tuple[str, str]:
    """Classify a requirement as (kind, value): tag, commit, branch, range, path, none.

    For a VCS URL the ref is what follows the last `@` of the URL path, so
    refs containing `/` (`release/0.8`) are kept whole; a commit is kept as
    written.
    """
    if req.url:
        if req.url.startswith("file:") or "://" not in req.url:
            return "path", req.url
        path = urlsplit(req.url.removeprefix("git+")).path
        ref = path.rpartition("@")[2] if "@" in path else ""
        if not ref:
            return "none", ""
        if COMMIT.match(ref):
            return "commit", ref
        if re.match(r"^v?\d", ref):
            return "tag", ref
        return "branch", ref
    if req.specifier:
        return "range", str(req.specifier)
    return "none", ""


def _source_pin(source: dict[str, Any]) -> tuple[str, str] | None:
    """Classify a `[tool.uv.sources]` entry as `_pin` does a requirement.

    None for a source that keeps the requirement's own pin (`index`,
    `workspace`).
    """
    if "git" in source:
        if "tag" in source:
            return "tag", source["tag"]
        if "branch" in source:
            return "branch", source["branch"]
        if "rev" not in source:
            return "none", ""
        return _pin(Requirement(f"source @ git+{source['git']}@{source['rev']}"))
    if "path" in source:
        return "path", source["path"]
    if "url" in source:
        return _pin(Requirement(f"source @ {source['url']}"))
    return None


def _state(kind: str, value: str, latest: str | None) -> str:
    """Compare a pin of `kind` and `value` with the producer's latest tag."""
    if kind == "commit":
        return "commit pin"
    if kind == "branch":
        return "branch pin"
    if kind == "path":
        return "path"
    if kind == "none":
        return "not pinned"
    if latest is None:
        return "no tags"
    try:
        newest = Version(latest.lstrip("v"))
        if kind == "tag":
            pinned = Version(value.lstrip("v"))
            return (
                "current"
                if pinned == newest
                else "behind"
                if pinned < newest
                else "ahead"
            )
        return (
            "range ok"
            if SpecifierSet(value).contains(newest, prereleases=True)
            else "range excludes latest"
        )
    except InvalidVersion:
        return "not comparable"


def _declared_pins(
    lines: list[str], sources: dict[str, list[dict[str, Any]]], producer: dict[str, Any]
) -> list[tuple[str, str, str]]:
    """Pins of the producer among a manifest's requirements: (kind, value, form).

    A requirement with `[tool.uv.sources]` entries is pinned by them (form
    `tool.uv.sources`), otherwise by itself (form ""). [] when no requirement
    names the producer.
    """
    pins: list[tuple[str, str, str]] = []
    for line in lines:
        try:
            req = Requirement(line)
        except InvalidRequirement:
            continue
        entries = sources.get(canonicalize_name(req.name), [])
        if not _matches(req, entries, producer):
            continue
        own = [p for e in entries if (p := _source_pin(e)) is not None]
        if own:
            pins += [(kind, value, "tool.uv.sources") for kind, value in own]
        else:
            pins.append((*_pin(req), ""))
    return pins


def nogat_sources(root: Path) -> list[str]:
    """Nogat's files that projects copy, tracked at HEAD of `root` (DEV-15.6).

    Agent, exchange, formula-card and log schemas, the error registry, the
    reference modules for logs, formulas and interface snapshots (DEV-15.6),
    the tokens, the marks, the kit's API page without its manifest and each
    project's social `og-image.png` (ECO-102); paths relative to `root`, sorted.
    """
    listed = _git(
        root, "ls-tree", "-r", "-z", "--name-only", "HEAD", "--", *COPIED_PATHS
    )
    sources = []
    for path in listed.split("\0"):
        pure = PurePosixPath(path)
        parent, suffix = pure.parent.as_posix(), pure.suffix
        if (
            path in COPIED_PATHS
            or (parent == "design/kit" and path != KIT_MANIFEST)
            or (parent in COPIED_SCHEMAS and suffix == ".json")
            or (parent == "design/marks" and suffix == ".svg")
            or _social_owner(path) is not None
        ):
            sources.append(path)
    return sorted(sources)


def _social_owner(source: str) -> str | None:
    """Return the project, in lower case, whose `og-image.png` the source is."""
    pure = PurePosixPath(source)
    if pure.name == SOCIAL_IMAGE and pure.parent.parent.as_posix() == "design/social":
        return pure.parent.name
    return None


def _blob_hashes(root: Path, names: list[str]) -> dict[str, str]:
    """SHA-256 of each `commit:path` blob of `root`; names git lacks are left out.

    One `git cat-file --batch` reads every blob; a blob met again under
    another name is not hashed twice.
    """
    out = _git_bytes(
        root, "cat-file", "--batch", stdin="".join(f"{n}\n" for n in names).encode()
    )
    by_blob: dict[str, str] = {}
    hashes: dict[str, str] = {}
    at = 0
    for name in names:
        end = out.index(b"\n", at)
        header = out[at:end].decode("utf-8").split()
        at = end + 1
        if len(header) != 3:  # `<name> missing`: the path is absent at that commit
            continue
        blob, kind, size = header[0], header[1], int(header[2])
        if kind == "blob":
            if blob not in by_blob:
                by_blob[blob] = hashlib.sha256(out[at : at + size]).hexdigest()
            hashes[name] = by_blob[blob]
        at += size + 1
    return hashes


def source_versions(root: Path, sources: list[str]) -> dict[str, dict[str, str]]:
    """Per source, the newest commit on HEAD's history holding each SHA-256."""
    history = {
        s: _git(root, "log", "--format=%H", "HEAD", "--", s).split() for s in sources
    }
    names = [f"{c}:{s}" for s in sources for c in history[s]]
    hashes = _blob_hashes(root, names)
    versions: dict[str, dict[str, str]] = {}
    for source in sources:
        found = versions.setdefault(source, {})
        for commit in history[source]:  # newest first: the first commit wins
            digest = hashes.get(f"{commit}:{source}")
            if digest is not None:
                found.setdefault(digest, commit)
    return versions


def without_copy_header(data: bytes) -> bytes:
    """Drop a leading `/* ... */` that names Nogat as the origin (DEV-15.3)."""
    match = COPY_HEADER.match(data)
    if match and b"Copied from Nogat" in match[0]:
        return data[match.end() :]
    return data


def _sha256(path: Path) -> str | None:
    try:
        return hashlib.sha256(path.read_bytes()).hexdigest()
    except OSError:
        return None


def _other_standard(source: Path, data: bytes) -> str | None:
    """Return the standard a copy of the error registry names, if all else is equal.

    A version of the standard that changes no error leaves the copies valid
    (DEV-15.6); any other difference, or a text that is no registry, is None.
    """
    try:
        ours, copy = json.loads(source.read_bytes()), json.loads(data)
        ours.pop("standard_version")
        named = copy.pop("standard_version")
    except (OSError, ValueError, KeyError, AttributeError, TypeError):
        return None
    return str(named) if copy == ours else None


def _reexports_formulas(path: str, data: bytes) -> bool:
    """Whether a `nogat_formulas.py` is Szkarpawa's module under another name.

    Exactly a docstring and the star import with its `__all__`: a tool on
    Szkarpawa keeps no copy (ECO-106), and such a file has nothing to go stale.
    """
    if PurePosixPath(path).name != "nogat_formulas.py":
        return False
    try:
        body = ast.parse(data).body
    except SyntaxError:
        return False
    if (
        body
        and isinstance(body[0], ast.Expr)
        and isinstance(body[0].value, ast.Constant)
    ):
        body = body[1:]
    names = [
        [(alias.name, alias.asname) for alias in node.names]
        for node in body
        if isinstance(node, ast.ImportFrom)
        and node.module == "szkarpawa.nogat_formulas"
        and node.level == 0
    ]
    return len(body) == 2 and names == [[("*", None)], [("__all__", "__all__")]]


def copy_rows(
    registry: dict[str, Any], root: Path, trees: Trees | None = None
) -> list[tuple[str, ...]]:
    """(project, copy, source, state) of each project's copy of a Nogat file (HUB-4.1).

    A copy is a file tracked in the project's checkout named like a source, an
    `og-image.png` only like its own project's in design/social/; its bytes in the
    working tree, or in the project's tree of `trees`, without a leading `Copied
    from Nogat` comment, are `current` when they equal Nogat's working tree, `behind
    <commit>` when they equal an older version on Nogat's HEAD, else `modified`. An
    `error_registry.json` that differs in `standard_version` alone is `current
    (standard X.Y)`, with the version it names. A re-export of Szkarpawa's
    `nogat_formulas` is no copy and has no row.
    """
    sources = nogat_sources(root)
    versions = source_versions(root, sources)
    current = {s: _sha256(root / s) for s in sources}
    by_name: dict[str, list[str]] = {}
    for source in sources:
        by_name.setdefault(PurePosixPath(source).name, []).append(source)
    rows: list[tuple[str, ...]] = []
    for project in registry["projects"]:
        if "hub" in project["profiles"]:
            continue
        directory = checkout(project)
        if not (directory / ".git").exists():
            rows.append((project["name"], "—", "—", "no checkout"))
            continue
        files = Files(directory, (trees or {}).get(project["name"]))
        for path in files.tracked():
            if PurePosixPath(path).name not in by_name:
                continue
            held = files.data(path)
            if held is None:
                continue  # tracked but deleted or unreadable in the working tree
            data = without_copy_header(held)
            if _reexports_formulas(path, data):
                continue
            digest = hashlib.sha256(data).hexdigest()
            for source in by_name[PurePosixPath(path).name]:
                owner = _social_owner(source)
                if owner is not None and owner != project["name"].lower():
                    continue  # a GUI copies its own project's image only
                if digest == current[source]:
                    state = "current"
                elif (
                    source == ERROR_REGISTRY
                    and (named := _other_standard(root / source, data)) is not None
                ):
                    state = f"current (standard {named})"
                elif digest in versions[source]:
                    state = f"behind {versions[source][digest][:7]}"
                else:
                    state = "modified"
                rows.append((project["name"], path, source, state))
    return rows


def _names_package(dep: Mapping[str, Any]) -> bool:
    """Whether a dependency is a package a manifest pins: `library` in `via` (HUB-2.6).

    A program the consumer runs, a server it calls or a file it reads is none.
    """
    return "library" in dep["via"]


def _package_cycle(registry: dict[str, Any]) -> list[str] | None:
    """Return projects whose package dependencies form a circle, planned ones too."""
    graph = {
        p["name"]: [d["project"] for d in p["depends_on"] if _names_package(d)]
        for p in registry["projects"]
    }
    try:
        graphlib.TopologicalSorter(graph).prepare()
    except graphlib.CycleError as e:
        cycle: list[str] = e.args[1]
        return cycle
    return None


def pin_rows(
    registry: dict[str, Any], trees: Trees | None = None
) -> list[tuple[str, str, str, str, str]]:
    """(consumer, producer, pin, latest tag, state) of each active runtime pin.

    The manifests are those of the checkouts' working trees, or of `trees`. A
    dependency without a package (HUB-2.6) has a row only where they pin one.
    """
    by_name = {p["name"]: p for p in registry["projects"]}
    rows: list[tuple[str, str, str, str, str]] = []
    for consumer in registry["projects"]:
        consumer_dir = checkout(consumer)
        for dep in consumer["depends_on"]:
            if dep["status"] != "active" or dep["kind"] not in ("runtime", "optional"):
                continue
            producer = by_name[dep["project"]]
            who = (consumer["name"], producer["name"])
            producer_checkout = checkout(producer)
            latest = (
                _latest_tag(producer_checkout) if producer_checkout.is_dir() else None
            )
            if not consumer_dir.is_dir():
                rows.append((*who, "—", latest or "—", "no checkout"))
                continue
            manifests = consumer.get("python_manifests") or []
            if not manifests:
                rows.append((*who, "—", latest or "—", "no manifest"))
                continue
            found = False
            files = Files(consumer_dir, (trees or {}).get(consumer["name"]))
            for manifest in manifests:
                present = files.manifest(manifest)
                if present is None:
                    continue
                path, read = present
                try:
                    lines = _requirement_lines(path, read=read)
                    sources = _uv_sources(path, read)
                except Failure as e:
                    rows.append((*who, "—", latest or "—", f"unreadable: {e}"))
                    found = True
                    continue
                pins = _declared_pins(lines, sources, producer)
                found = found or bool(pins)
                for kind, value, form in pins:
                    where = f"{manifest}, {form}" if form else manifest
                    shown = value[:7] if kind == "commit" else value
                    pin = f"{kind} {shown} ({where})" if value else f"{kind} ({where})"
                    state = _state(kind, value, latest)
                    rows.append((*who, pin, latest or "—", state))
            if not found and _names_package(dep):
                rows.append((*who, "—", latest or "—", "not declared"))
    return rows


def report_drift(registry: dict[str, Any]) -> int:
    """Print active runtime pins and each project's copies of Nogat's files.

    The copy table also names the directory whose GUI components are a
    project's own code (DEV-15.6), and reference modules with no consumer copy
    yet: a newly published module remains visible before the projects adopt it.
    """
    rows = pin_rows(registry)
    _table(("consumer", "producer", "pin", "latest tag", "state"), rows)
    print()
    copies = copy_rows(registry, ROOT)
    copied_sources = {source for _, _, source, _ in copies}
    copies.extend(
        (project["name"], project["own_components"], "—", "own components")
        for project in registry["projects"]
        if "own_components" in project
    )
    copies.extend(
        ("—", "—", source, "not copied")
        for source in nogat_sources(ROOT)
        if source.startswith("standards/reference/") and source not in copied_sources
    )
    _table(("project", "copy", "source", "state"), copies)
    return 0


def _table(header: tuple[str, ...], rows: Sequence[tuple[str, ...]]) -> None:
    """Print rows as columns padded to their widest cell."""
    widths = [max(len(r[i]) for r in [header, *rows]) for i in range(len(header))]
    for row in [header, *rows]:
        print("  ".join(c.ljust(w) for c, w in zip(row, widths, strict=True)).rstrip())


def candidate() -> Path:
    """Directory of the current candidate: `candidate-<N>` with the highest N."""
    numbered = [
        (int(m[1]), path)
        for path in (RELEASE_SETS.iterdir() if RELEASE_SETS.is_dir() else [])
        if path.is_dir() and (m := CANDIDATE.match(path.name))
    ]
    if not numbered:
        raise Failure(
            "not_found",
            f"{_shown(RELEASE_SETS)}: no candidate-<N> directory (REL-6.4)",
            hint="create release-sets/candidate-1/, then run: "
            "uv run scripts/ecosystem.py set bump <Project>",
            details={"reason": "no_candidate"},
        )
    return max(numbered)[1]


def members(registry: dict[str, Any], directory: Path) -> dict[str, str]:
    """Commit of each member in the candidate's members.toml, in registry order.

    Raises RegistryError when the file is missing, names a project the
    registry lacks or gives anything but `commit = "<40 hex>"`. The top-level
    `runs` belongs to `verification_runs`.
    """
    path = directory / "members.toml"
    data = _toml(path)
    data.pop("runs", None)
    order = [p["name"] for p in registry["projects"]]
    private = {p["name"] for p in registry["projects"] if guide.is_private(p)}
    problems = []
    for name, table in data.items():
        if name not in order:
            problems.append(f"{name}: not a project of ecosystem.yaml")
        elif name in private:
            problems.append(f"{name}: a private project is no member (REL-6.1)")
        elif (
            not isinstance(table, dict)
            or set(table) != {"commit"}
            or not FULL_COMMIT.match(str(table["commit"]))
        ):
            problems.append(f'{name}: needs exactly commit = "<40 hex>"')
    if problems:
        raise RegistryError(f"{_shown(path)}: " + "; ".join(problems))
    return {name: data[name]["commit"] for name in order if name in data}


def verification_runs(directory: Path) -> list[str]:
    """URLs of the verify-candidate runs recorded in members.toml (REL-6.5).

    The top-level `runs` is a list of GitHub Actions run URLs; [] when absent.
    Raises RegistryError when it is anything else.
    """
    path = directory / "members.toml"
    runs = _toml(path).get("runs", [])
    if not isinstance(runs, list) or not all(
        isinstance(url, str) and RUN_URL.match(url) for url in runs
    ):
        raise RegistryError(
            f"{_shown(path)}: runs must list URLs "
            "https://github.com/<owner>/<repo>/actions/runs/<id>"
        )
    return runs


def render_members(
    directory: Path, commits: dict[str, str], runs: Sequence[str] = ()
) -> str:
    """Text of a candidate's members.toml."""
    out = [
        f"# Release set {directory.name} (REL-6.4): the commit of each member.",
        "# Moved by `uv run scripts/ecosystem.py set bump <Project>`; README.md is",
        "# generated from this file (`set readme`). `runs` lists the passing runs",
        "# of verify-candidate at these commits (REL-6.5); a bump drops them.",
    ]
    if runs:
        out += ["", "runs = [", *(f'    "{url}",' for url in runs), "]"]
    for name, commit in commits.items():
        out += ["", f"[{name}]", f'commit = "{commit}"']
    return "\n".join(out) + "\n"


def render_set_readme(
    registry: dict[str, Any],
    directory: Path,
    commits: dict[str, str],
    runs: Sequence[str] = (),
) -> str:
    """Text of a candidate's README.md, generated from members.toml."""
    repos = {p["name"]: p["repo"] for p in registry["projects"]}
    out = [
        f"# Release set {directory.name}",
        "",
        "<!-- Generated from members.toml by "
        "`uv run scripts/ecosystem.py set readme`; do not edit. -->",
        "",
        "A candidate, not yet released (REL-6.4): every consumer but the registry's",
        "outside consumers pins each member at the commit below, by the commit or by",
        "a tag that names it. `uv run scripts/ecosystem.py set check` compares the",
        "consumers' pins with it, `set apply --project <P>` writes them into a",
        "consumer and `set bump <P>` moves a member.",
        "",
        "| Member | Commit |",
        "|---|---|",
    ]
    for name, commit in commits.items():
        out.append(f"| {name} | [`{commit}`]({repos[name]}/commit/{commit}) |")
    out += ["", "## Verification", ""]
    if runs:
        out.append("Passing runs of the workflow verify-candidate (REL-6.5):")
        out += ["", *(f"- <{url}>" for url in runs)]
    else:
        out.append(
            "Not verified at these commits: no run of the workflow verify-candidate "
            "(REL-6.5)."
        )
    return "\n".join(out) + "\n"


def candidate_problems(
    registry: dict[str, Any], directory: Path, commits: dict[str, str]
) -> list[str]:
    """Where the candidate's pyproject.toml and uv.lock disagree with members.toml.

    Each member with a package (`distribution.import_name`) is a dependency
    pinned at its commit by `[tool.uv.sources]`; an app is not installed
    (REL-6.1). Lists a missing pyproject.toml or uv.lock (REL-6.4) and each
    build backend the candidate names at another version than Nogat's own
    pyproject.toml (DEV-6.3).
    """
    pyproject = directory / "pyproject.toml"
    problems = [
        f"{_shown(directory / name)}: missing (REL-6.4)"
        for name in ("pyproject.toml", "uv.lock")
        if not (directory / name).is_file()
    ]
    if not pyproject.is_file():
        return problems
    lines = _requirement_lines(pyproject)
    sources = _uv_sources(pyproject)
    for project in registry["projects"]:
        name = project["name"]
        if name not in commits:
            continue
        pins = _declared_pins(lines, sources, project)
        if project["distribution"]["import_name"] is None:
            if pins:
                problems.append(f"{_shown(pyproject)}: installs {name}, an app")
        elif pins != [("commit", commits[name], "tool.uv.sources")]:
            shown = ", ".join(f"{kind} {value}" for kind, value, _ in pins) or "none"
            problems.append(
                f"{_shown(pyproject)}: {name} is pinned by {shown}, "
                f"not by the rev {commits[name]} of [tool.uv.sources]"
            )
    if backends := _backend_versions(_toml(pyproject)):
        own = _backend_versions(_toml(ROOT / "pyproject.toml"))
        problems += [
            f"{_shown(pyproject)}: names {name} {version}, Nogat's own "
            f"pyproject.toml {own.get(name) or 'no exact version'} (DEV-6.3)"
            for name, version in sorted(backends.items())
            if own.get(name) != version
        ]
    return problems


def integration_ref(project: dict[str, Any]) -> str:
    """Remote branch holding a project's code: registry `branch`, else develop."""
    return f"origin/{project.get('branch') or 'develop'}"


def _git_bytes(
    directory: Path, *args: str, code: str = "not_found", stdin: bytes | None = None
) -> bytes:
    """Stdout of `git -C directory args` fed `stdin`; Failure `code` names a failure."""
    try:
        done = subprocess.run(
            ["git", "-C", str(directory), *args],
            input=stdin,
            capture_output=True,
            check=False,
        )
    except OSError as e:
        raise Failure("missing_dependency", f"git: {e.strerror}") from e
    if done.returncode:
        stderr = done.stderr.decode("utf-8", "replace")
        why = stderr.strip().splitlines()[-1:] or [f"exit {done.returncode}"]
        raise Failure(
            code,
            f"{_shown(directory)}: git {' '.join(args)}: {why[0]}",
            details={"reason": "git_failed"},
        )
    return done.stdout


def _git(directory: Path, *args: str, code: str = "not_found") -> str:
    """Stdout of `git -C directory args` as text; Failure `code` names a failure."""
    return _git_bytes(directory, *args, code=code).decode("utf-8")


def _reader_at(directory: Path, ref: str) -> Callable[[Path], str]:
    """Return a `read` for the manifest readers: files of `directory` at `ref`."""

    def read(path: Path) -> str:
        try:
            relative = path.relative_to(directory).as_posix()
        except ValueError as e:
            raise RegistryError(f"{path}: outside {_shown(directory)}") from e
        return _git(directory, "show", f"{ref}:{relative}")

    return read


def _fetch_once(repo: Path, fetched: dict[Path, Failure | None]) -> None:
    """Fetch a checkout from origin unless this run did; raise what that raised.

    `fetched` holds each checkout of the run with the Failure of its fetch.
    """
    if repo not in fetched:
        fetched[repo] = None
        try:
            if not repo.is_dir():
                raise Failure("not_found", f"no checkout at {_shown(repo)}")
            _git(repo, "fetch", "--quiet", "origin", code="source_unavailable")
        except Failure as e:
            fetched[repo] = e
    failure = fetched[repo]
    if failure is not None:
        raise failure


def _tag_commit(repo: Path, tag: str, fetched: dict[Path, Failure | None]) -> str:
    """Return the commit `tag` names in a fetched checkout, an annotated tag peeled.

    Failure `not_found` when the checkout cannot be fetched or lacks the tag
    (REL-5.3).
    """
    _fetch_once(repo, fetched)
    try:
        peeled = _git(
            repo, "rev-parse", "--verify", "--quiet", f"refs/tags/{tag}^{{commit}}"
        )
    except Failure as e:
        raise Failure("not_found", f"no tag {tag} in {_shown(repo)}") from e
    return peeled.strip()


def _set_state(kind: str, value: str, commit: str | None, outside: bool) -> str:
    """Compare a consumer's pin with the set's commit of its producer.

    A pin of an outside consumer (HUB-4.9) that is not `ok` is `outside`.
    """
    if commit is None:
        state = "not in set"
    elif kind != "commit":
        state = "not a commit pin"
    else:
        state = "ok" if commit.startswith(value.lower()) else "differs"
    return "outside" if outside and state != "ok" else state


def _consumer_ref(repo: Path, consumer: dict[str, Any], ref: str | None) -> str:
    """Return the ref `set check` reads a consumer at.

    With `ref`, the consumer's local branch `ref` when it has one, else
    `origin/<ref>`, else its integration ref; without, its integration ref.
    """
    if ref is not None:
        for candidate_ref in (f"refs/heads/{ref}", f"refs/remotes/origin/{ref}"):
            try:
                _git(repo, "rev-parse", "--verify", "--quiet", candidate_ref)
            except Failure:
                continue
            return candidate_ref.removeprefix("refs/heads/").removeprefix(
                "refs/remotes/"
            )
    return integration_ref(consumer)


def check_set(registry: dict[str, Any], directory: Path, ref: str | None = None) -> int:
    """Print every consumer's pin of a producer against the set (HUB-4.9).

    The set is the candidate's members.toml; manifests are read at each
    consumer's integration ref after `git fetch` (with `ref`, at the
    consumer's branch `ref`, local or on origin, when it has one: the
    manifest column names the ref read), and nothing is written. A
    consumer is compared with every member and with the producers of its
    active runtime and optional dependencies; such a dependency on a package
    (HUB-2.6) that the manifests do not declare is listed as `not declared`. A
    tag pin of a
    member is compared as the commit the tag names in the producer's fetched
    checkout, an annotated tag peeled; a tag the checkout lacks makes the
    consumer unreadable (REL-5.3). The pins of a consumer in the registry's
    `outside_consumers` that are not `ok` are `outside` and never fail. Below
    the table, the version the candidate names of each build backend the
    consumers declare (REL-6.4).
    Failure `conflict` when another pin differs from the set, is no commit or
    names a producer outside it, or when the candidate names no exact version
    of a backend; `not_found` when a consumer cannot be read.
    """
    commits = members(registry, directory)
    outside = set(registry.get("outside_consumers") or [])
    print(
        f"{_shown(directory)}: "
        + ", ".join(f"{name} {commit[:7]}" for name, commit in commits.items())
    )
    rows: list[tuple[str, str, str, str, str, str]] = []
    declared_backends: set[str] = set()
    fetched: dict[Path, Failure | None] = {}
    for consumer in registry["projects"]:
        manifests = consumer.get("python_manifests") or []
        if not manifests:
            continue
        name = consumer["name"]
        active = [
            dep
            for dep in consumer["depends_on"]
            if dep["status"] == "active" and dep["kind"] in ("runtime", "optional")
        ]
        edges = {dep["project"] for dep in active}
        packages = {dep["project"] for dep in active if _names_package(dep)}
        repo = checkout(consumer)
        read_at = integration_ref(consumer)
        try:
            _fetch_once(repo, fetched)
            read_at = _consumer_ref(repo, consumer, ref)
            read = functools.cache(_reader_at(repo, read_at))
            parsed = [
                (
                    m,
                    _requirement_lines(repo / m, read=read),
                    _uv_sources(repo / m, read),
                )
                for m in manifests
            ]
            for m in manifests:
                if m.endswith(".toml"):
                    declared_backends |= _build_backends(_toml(repo / m, read))
        except Failure as e:
            rows.append((name, "—", read_at, "—", "—", f"unreadable: {e.message}"))
            continue
        for producer in registry["projects"]:
            if producer["name"] == name or not (
                producer["name"] in edges or producer["name"] in commits
            ):
                continue
            commit = commits.get(producer["name"])
            who = (name, producer["name"])
            found = False
            for manifest, lines, sources in parsed:
                for kind, value, form in _declared_pins(lines, sources, producer):
                    found = True
                    where = f"{read_at}:{manifest}" + (f", {form}" if form else "")
                    pinned = value[:7] if kind == "commit" else f"{kind} {value}"
                    try:
                        if kind == "tag" and commit is not None:
                            value = _tag_commit(checkout(producer), value, fetched)
                            kind, pinned = "commit", f"{pinned} ({value[:7]})"
                        state = _set_state(kind, value, commit, name in outside)
                    except Failure as e:
                        state = f"unreadable: {e.message}"
                    rows.append((*who, where, (commit or "—")[:7], pinned, state))
            if not found and producer["name"] in packages:
                rows.append((*who, read_at, (commit or "—")[:7], "—", "not declared"))
    _table(("consumer", "producer", "manifest", "set", "pinned", "state"), rows)
    pyproject = directory / "pyproject.toml"
    named = _backend_versions(_toml(pyproject)) if pyproject.is_file() else {}
    if declared_backends:
        print(
            "\nbuild backends: "
            + ", ".join(
                f"{name} {named.get(name) or 'not named'}"
                for name in sorted(declared_backends)
            )
        )
    unreadable = sorted({r[0] for r in rows if r[5].startswith("unreadable")})
    passing = ("ok", "not declared", "outside")
    wrong = sorted({r[0] for r in rows if r[5] not in passing} - set(unreadable))
    if wrong:
        raise Failure(
            "conflict",
            f"pins differ from {_shown(directory)} in {', '.join(wrong)}",
            hint="run: uv run scripts/ecosystem.py set apply --project <Consumer>, "
            "then uv lock and the consumer's gate",
            details={"reason": "pin_mismatch", "consumers": wrong},
        )
    if unreadable:
        raise Failure(
            "not_found",
            "cannot read the pins of " + ", ".join(unreadable),
            hint="clone the missing checkouts (HUB §3), fetch their branches "
            "or correct a pinned tag",
            details={"reason": "unreadable_consumer", "consumers": unreadable},
        )
    if unnamed := sorted(declared_backends - named.keys()):
        raise Failure(
            "conflict",
            f"{_shown(pyproject)} names no exact version of the build "
            f"backend {', '.join(unnamed)} (REL-6.4)",
            hint='add "<name>==<version>" to [tool.uv] '
            f"build-constraint-dependencies, then uv lock --project "
            f"{_shown(directory)}",
            details={"reason": "unnamed_backend", "backends": unnamed},
        )
    return 0


def _with_ref(line: str, url: str, commit: str) -> str:
    """Point the VCS URL of a requirement line at `commit`; change nothing else."""
    base, mark, fragment = url.partition("#")
    if "@" in urlsplit(base.removeprefix("git+")).path:
        base = base[: base.rindex("@")]
    return line.replace(url, f"{base}@{commit}{mark}{fragment}", 1)


def _retagged(text: str, git: str, tag: str, commit: str) -> str:
    """Replace the `tag` of the source whose `git` is `git` by `rev = <commit>`.

    The source is an inline table on the line naming `git`, or the table
    (`[tool.uv.sources.<name>]`) holding that line; nothing else changes.
    """
    tag_re = re.compile(rf"\btag(\s*=\s*)([\"']){re.escape(tag)}\2")
    url_re = re.compile(rf"\bgit\s*=\s*([\"']){re.escape(git)}\1")

    def rev(match: re.Match[str]) -> str:
        return f"rev{match[1]}{match[2]}{commit}{match[2]}"

    lines = text.splitlines(keepends=True)
    for i, line in enumerate(lines):
        if url_re.search(line) and tag_re.search(line):
            lines[i] = tag_re.sub(rev, line, count=1)
            return "".join(lines)
    for i, line in enumerate(lines):
        if not url_re.search(line):
            continue
        start = i
        while start > 0 and not lines[start].lstrip().startswith("["):
            start -= 1
        end = i + 1
        while end < len(lines) and not lines[end].lstrip().startswith("["):
            end += 1
        for j in range(start, end):
            if tag_re.search(lines[j]):
                lines[j] = tag_re.sub(rev, lines[j], count=1)
                return "".join(lines)
    return text


def _pinned_text(
    path: Path,
    text: str,
    producers: list[dict[str, Any]],
    commits: dict[str, str],
    tag_commit: Callable[[dict[str, Any], str], str],
) -> str:
    """Return a manifest's text with each pin of a set member at its commit (HUB-4.9).

    A `[tool.uv.sources]` entry has its `rev` replaced, and its `tag` replaced
    by a `rev` when the tag (`tag_commit`) names another commit than the set's;
    a requirement without one has the ref of its `git+` URL replaced or added.
    Branch sources, ranges and paths are left for the author.
    """
    sources = _uv_sources(path)
    for line in _requirement_lines(path):
        try:
            req = Requirement(line)
        except InvalidRequirement:
            continue
        entries = sources.get(canonicalize_name(req.name), [])
        producer = next((p for p in producers if _matches(req, entries, p)), None)
        if producer is None:
            continue
        commit = commits[producer["name"]]
        if entries:
            for entry in entries:
                rev, tag, git = entry.get("rev"), entry.get("tag"), entry.get("git")
                if isinstance(git, str) and isinstance(rev, str):
                    text = re.sub(
                        rf"(\brev\s*=\s*)([\"']){re.escape(rev)}\2",
                        rf"\g<1>\g<2>{commit}\g<2>",
                        text,
                    )
                elif (
                    isinstance(git, str)
                    and isinstance(tag, str)
                    and tag_commit(producer, tag) != commit
                ):
                    text = _retagged(text, git, tag, commit)
        elif req.url and req.url.startswith("git+"):
            text = text.replace(line, _with_ref(line, req.url, commit))
    return text


def _overridden_text(
    path: Path, text: str, project: dict[str, Any], commit: str
) -> str:
    """Return a pyproject's text with the member's `git+` overrides at `commit`.

    Each `[tool.uv] override-dependencies` entry naming the member has the
    ref of its URL replaced or added; extras, markers and layout are kept.
    """
    uv = _toml(path).get("tool", {}).get("uv", {})
    for line in uv.get("override-dependencies") or []:
        try:
            req = Requirement(line)
        except InvalidRequirement:
            continue
        if req.url and req.url.startswith("git+") and _matches(req, [], project):
            text = text.replace(line, _with_ref(line, req.url, commit))
    return text


def apply_set(
    registry: dict[str, Any], commits: dict[str, str], name: str, directory: Path
) -> list[Path]:
    """Rewrite a consumer's pins of the set's members in place; changed files.

    A `tag` source is read in the producer's fetched checkout (REL-5.3): one
    whose tag names the set's commit stays, another becomes a `rev`.
    """
    project = _project(registry, name)
    manifests = project.get("python_manifests") or []
    if not manifests:
        raise Failure(
            "not_found",
            f"{name} has no python_manifests in ecosystem.yaml",
            details={"reason": "no_manifest"},
        )
    producers = [
        p for p in registry["projects"] if p["name"] in commits and p["name"] != name
    ]
    fetched: dict[Path, Failure | None] = {}

    def tag_commit(producer: dict[str, Any], tag: str) -> str:
        return _tag_commit(checkout(producer), tag, fetched)

    changed = []
    for manifest in manifests:
        path = directory / manifest
        text = _read(path)
        pinned = _pinned_text(path, text, producers, commits, tag_commit)
        if pinned != text:
            path.write_text(pinned, encoding="utf-8")
            changed.append(path)
    return changed


def _project(registry: dict[str, Any], name: str) -> dict[str, Any]:
    """Return the registry entry named `name`; `validation_error` when none is."""
    for project in registry["projects"]:
        if project["name"] == name:
            found: dict[str, Any] = project
            return found
    raise Failure(
        "validation_error",
        f"unknown project {name!r}",
        hint="use a project name from ecosystem.yaml",
        details={"reason": "unknown_project"},
    )


def bump(registry: dict[str, Any], directory: Path, name: str, rev: str | None) -> int:
    """Set a member's commit to `rev` from its checkout, then the README (HUB-4.9).

    The checkout is fetched first; `rev` defaults to the project's
    integration ref. members.toml is created when the candidate has none. A
    new commit moves the member's `rev` in the candidate's pyproject.toml and
    drops the verification runs, which name the old commits.
    """
    project = _project(registry, name)
    if guide.is_private(project):
        raise Failure(
            "validation_error",
            f"{name} is private, so it is no member of a release set (REL-6.1)",
            details={"reason": "private_project"},
        )
    repo = checkout(project)
    if not repo.is_dir():
        raise Failure(
            "not_found",
            f"{name}: no checkout at {_shown(repo)}",
            details={"reason": "no_checkout"},
        )
    _git(repo, "fetch", "--quiet", "origin", code="source_unavailable")
    ref = rev or integration_ref(project)
    commit = _git(repo, "rev-parse", "--verify", f"{ref}^{{commit}}").strip()
    path = directory / "members.toml"
    commits = members(registry, directory) if path.exists() else {}
    runs = verification_runs(directory) if path.exists() else []
    old = commits.get(name)
    commits[name] = commit
    commits = {
        p["name"]: commits[p["name"]]
        for p in registry["projects"]
        if p["name"] in commits
    }
    if old != commit:
        if runs:
            print(f"dropped {len(runs)} verification run(s) of the old commits")
        runs = []
    path.write_text(render_members(directory, commits, runs), encoding="utf-8")
    print(f"{name}: {old[:7] if old else '—'} -> {commit} ({ref})")
    pyproject = directory / "pyproject.toml"
    if pyproject.is_file() and project["distribution"]["import_name"]:
        text = _read(pyproject)
        fetched: dict[Path, Failure | None] = {}
        pinned = _pinned_text(
            pyproject,
            text,
            [project],
            commits,
            lambda p, tag: _tag_commit(checkout(p), tag, fetched),
        )
        pinned = _overridden_text(pyproject, pinned, project, commit)
        if pinned != text:
            pyproject.write_text(pinned, encoding="utf-8")
            print(
                f"wrote {_shown(pyproject)}; then run: uv lock --project "
                f"{_shown(directory)}"
            )
    readme = render_set_readme(registry, directory, commits, runs)
    return _generated(directory / "README.md", readme, False, "set readme")


def _member_checkout(project: dict[str, Any], commit: str, workdir: Path) -> Path:
    """Check out a member's repository at `commit` under `workdir`; its path.

    Only that commit is fetched; an existing checkout at it is reused.
    """
    repo: Path = workdir / project["name"]
    if (repo / ".git").exists():
        if _git(repo, "rev-parse", "HEAD").strip() == commit:
            return repo
    else:
        repo.mkdir(parents=True, exist_ok=True)
        _git(repo, "init", "--quiet")
    _git(
        repo,
        "fetch",
        "--quiet",
        "--depth",
        "1",
        project["repo"],
        commit,
        code="source_unavailable",
    )
    _git(repo, "checkout", "--quiet", "--force", "--detach", commit)
    return repo


def _run_suite(
    command: list[str], cwd: Path, extra_env: dict[str, str] | None = None
) -> int:
    """Run a command with output to the terminal; its exit code.

    `VIRTUAL_ENV` of Nogat's own environment is dropped, so uv uses the
    environment of the project it is given.
    """
    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"}
    env.update(extra_env or {})
    print(f"$ {' '.join(command)}  (in {cwd})", flush=True)
    try:
        return subprocess.run(command, cwd=cwd, env=env, check=False).returncode
    except OSError as e:
        raise Failure("missing_dependency", f"{command[0]}: {e.strerror}") from e


def verify(
    registry: dict[str, Any],
    directory: Path,
    workdir: Path,
    names: Sequence[str],
    platform: str = sys.platform,
) -> int:
    """Run each member's offline suite at its commit of the candidate (REL-6.5).

    A member with a package runs from its checkout in the candidate's
    environment (`uv sync --locked`), where every member is a wheel; the
    marker expression and coverage floor are the member's own pytest and
    coverage settings. Before its suite, the core dependencies of its own
    lock are synced into a throwaway environment, so the uv cache holds them
    for its offline install tests, as in its own CI. An app, a member without
    a package, runs on its own lock (`uv sync --locked --all-extras` in the
    directory of its first manifest). A member whose profiles hold no `tool`
    runs on Linux only (DEV-7.7). Failure `conflict` when a suite, the sync
    of a member's own lock or the candidate's sync fails.
    """
    commits = members(registry, directory)
    unknown = [n for n in names if n not in commits]
    if unknown:
        raise Failure(
            "validation_error",
            f"not members of {_shown(directory)}: {', '.join(unknown)}",
            hint=f"use members of {directory.name}: {', '.join(commits)}",
            details={"reason": "not_a_member", "projects": unknown},
        )
    problems = candidate_problems(registry, directory, commits)
    if problems:
        raise Failure(
            "conflict",
            "; ".join(problems),
            hint="run: uv run scripts/ecosystem.py set bump <Project>, "
            f"then uv lock --project {_shown(directory)}",
            details={"reason": "stale_candidate"},
        )
    env = str(directory.resolve())
    if _run_suite(["uv", "sync", "--locked", "--project", env], directory):
        raise Failure(
            "conflict",
            f"uv sync --locked of {_shown(directory)} failed",
            hint=f"run: uv lock --project {_shown(directory)} when the lock is stale",
            details={"reason": "sync_failed"},
        )
    rows: list[tuple[str, str, str, str]] = []
    failed = []
    for name in names or list(commits):
        project = _project(registry, name)
        commit = commits[name]
        package = project["distribution"]["import_name"]
        where = "candidate" if package else "own lock"
        if "tool" not in project["profiles"] and platform != "linux":
            rows.append((name, commit[:7], where, "skipped: an app, Linux only"))
            continue
        repo = _member_checkout(project, commit, workdir)
        print(f"\n== {name} {commit[:7]} ({where})", flush=True)
        report = ["--cov-report=term-missing:skip-covered", "-q"]
        if package:
            # A member's tests may install its wheel offline with the core
            # dependencies of its own lock (a library-install test), from the
            # uv cache that syncing its checkout fills in its own CI; the
            # candidate's sync fills it with the set's versions only.
            own = workdir / f"{name}-own-lock"
            code = _run_suite(
                [
                    "uv",
                    "sync",
                    "--locked",
                    "--no-install-project",
                    "--no-default-groups",
                ],
                repo,
                {"UV_PROJECT_ENVIRONMENT": str(own)},
            )
            shutil.rmtree(own, ignore_errors=True)
            if code:
                rows.append((name, commit[:7], where, f"own lock failed (exit {code})"))
                failed.append(name)
                continue
            code = _run_suite(
                [
                    "uv",
                    "run",
                    "--no-sync",
                    "--project",
                    env,
                    "python",
                    "-m",
                    "pytest",
                    "tests",
                    f"--cov={package}",
                    *report,
                ],
                repo,
            )
        else:
            manifest = (project.get("python_manifests") or ["pyproject.toml"])[0]
            cwd = (repo / manifest).parent
            code = _run_suite(["uv", "sync", "--locked", "--all-extras"], cwd)
            if not code:
                code = _run_suite(
                    ["uv", "run", "--no-sync", "pytest", "tests", "--cov", *report],
                    cwd,
                )
        rows.append(
            (name, commit[:7], where, f"failed (exit {code})" if code else "passed")
        )
        if code:
            failed.append(name)
    print()
    _table(("member", "commit", "environment", "result"), rows)
    if failed:
        raise Failure(
            "conflict",
            f"suites of {_shown(directory)} failed: {', '.join(failed)}",
            hint="fix each failure in its member, then bump it into a new candidate",
            details={"reason": "suite_failed", "members": failed},
        )
    return 0


def check_standard(registry: dict[str, Any], write: bool) -> int:
    """Run the checks of scripts/standard.py; Failure when any finds a problem.

    Generated outputs: the error tables of ERROR_REGISTRY.md and
    schemas/agent/error-1.schema.json, both from error_registry.json; the tables
    of AGI-3.4, AGI-3.9, DEV-8.2, DEV-8.3, DAT-5.2 and DAT-10.1 from
    vocabulary.json; and the table of CMP-4.3 from `UNITS` of nogat_formulas.py.
    """
    errors = _read_json(STANDARDS / "error_registry.json")
    vocabulary = _read_json(VOCABULARY)
    units = standard.load_units(ROOT)
    vocabulary_problems = standard.vocabulary_problems(
        vocabulary, _read_json(VOCABULARY_SCHEMA), units
    )
    documents = {
        STANDARDS / "ERROR_REGISTRY.md": standard.error_tables(errors),
        STANDARDS / "COMPUTATIONS.md": {"units": standard.units_table(units)},
    }
    if not vocabulary_problems:
        tables = standard.vocabulary_tables(vocabulary)
        documents[STANDARDS / "AGENT_INTERFACE.md"] = {
            name: tables[name] for name in ("shared-options", "command-verbs")
        }
        documents[STANDARDS / "DEVELOPMENT_STANDARDS.md"] = {
            name: tables[name] for name in ("names-without-suffix", "function-prefixes")
        }
        documents[STANDARDS / "DATA_MODEL.md"] = {
            name: tables[name] for name in ("data-fields", "height-systems")
        }
    schema = standard.error_schema(errors)
    if write:
        for path, blocks in documents.items():
            text = _read(path)
            fresh = standard.regenerate(text, blocks)
            if fresh != text:
                path.write_text(fresh, encoding="utf-8")
                print(f"wrote {_shown(path)}")
        if not ERROR_SCHEMA.is_file() or _read(ERROR_SCHEMA) != schema:
            ERROR_SCHEMA.write_text(schema, encoding="utf-8")
            print(f"wrote {_shown(ERROR_SCHEMA)}")
    stale = [
        *(
            problem
            for path, blocks in documents.items()
            for problem in standard.generated_problems(path, blocks, _shown(path))
        ),
        *standard.file_problems(ERROR_SCHEMA, schema, _shown(ERROR_SCHEMA)),
    ]
    problems = [
        *standard.id_problems(ROOT),
        *standard.link_problems(ROOT, standard.own_files(registry)),
        *standard.budget_problems(ROOT),
        *standard.project_list_problems(ROOT, registry),
        *standard.marker_problems(ROOT, registry),
        *vocabulary_problems,
    ]
    for problem in [*problems, *stale]:
        print(problem, file=sys.stderr)
    if problems:
        raise Failure(
            "data_error",
            f"the standard has {len(problems + stale)} problem(s)",
            hint="fix the lines listed above",
            details={"reason": "standard_inconsistent", "count": len(problems)},
        )
    if stale:
        raise Failure(
            "conflict",
            "generated outputs of the standard are stale",
            hint="run: uv run scripts/ecosystem.py standard --write",
            details={"reason": "stale_generated_file", "count": len(stale)},
        )
    print("standard: IDs, links, budgets, generated outputs and project lists agree")
    return 0


def _generated(path: Path, text: str, check: bool, command: str) -> int:
    """Write a generated file, or with `check` fail when it is stale (HUB-4.5)."""
    shown = _shown(path)
    if not check:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        print(f"wrote {shown}")
        return 0
    if not path.exists() or path.read_text(encoding="utf-8") != text:
        raise Failure(
            "conflict",
            f"{shown} is stale",
            hint=f"run: uv run scripts/ecosystem.py {command}",
            details={"reason": "stale_generated_file", "path": shown},
        )
    print(f"{shown} is up to date")
    return 0


def check_map(registry: dict[str, Any], check: bool) -> int:
    """Write docs/ECOSYSTEM_MAP.md, or with `check` fail when it is stale."""
    return _generated(MAP, render(registry), check, "map")


def check_agents(registry: dict[str, Any], check: bool) -> int:
    """Write AGENTS.md (HUB-4.3), or with `check` fail when it is stale."""
    return _generated(AGENTS, guide.render(registry), check, "agents")


def _nogat_version() -> str:
    """Nogat's version from its pyproject.toml (the `version` of a result)."""
    return str(_toml(ROOT / "pyproject.toml")["project"]["version"])


def _tree_at(project: dict[str, Any], ref: str) -> conformance.Tree:
    """Return the project's tree at `ref`, fetching once if git lacks the ref."""
    directory = checkout(project)
    if not (directory / ".git").exists():
        raise Failure(
            "not_found",
            f"{project['name']}: no checkout at {_shown(directory)}",
            details={"reason": "no_checkout"},
        )
    tree = conformance.Tree(directory, ref)
    try:
        _ = tree.commit
    except conformance.ConformanceError:
        _git(directory, "fetch", "--quiet", "origin", code="source_unavailable")
        _ = tree.commit
    return tree


def _candidate_text(number: int, name: str) -> str:
    """Return the text of a file of candidate-<N>, from the tree or its branch."""
    relative = f"release-sets/candidate-{number}/{name}"
    path = ROOT / relative
    if path.is_file():
        return _read(path)
    _git(ROOT, "fetch", "--quiet", "origin", code="source_unavailable")
    return _git(ROOT, "show", f"origin/chore/candidate-{number}:{relative}")


def _candidate_commits(number: int) -> dict[str, str]:
    """Return the member commits of candidate-<N>, from the tree or its branch."""
    return conformance.candidate_members(_candidate_text(number, "members.toml"))


def _candidate_backends(number: int | None) -> dict[str, Version]:
    """Return the build backends' versions candidate-<N> or the current one names."""
    if number is None:
        return _backend_versions(_toml(candidate() / "pyproject.toml"))
    text = _candidate_text(number, "pyproject.toml")
    path = RELEASE_SETS / f"candidate-{number}" / "pyproject.toml"
    return _backend_versions(_toml(path, lambda _: text))


def conformance_targets(
    registry: dict[str, Any],
    *,
    project: str | None,
    ref: str | None,
    candidate: int | None,
) -> list[conformance.Target]:
    """Return the projects to check and their refs (ECO-123).

    With `candidate`, each member at its commit in that candidate and every
    other public project at its branch `ref`, local or on origin, where it has
    one (a milestone's plan branches), else at its integration branch; without
    it `project` at `ref` (its integration branch by default), or every public
    project. A project without any interface in the registry and without a
    checkout has nothing to read: a run on every project leaves it out.
    """
    public = [
        p
        for p in registry["projects"]
        if "hub" not in p["profiles"] and not guide.is_private(p)
    ]
    chosen = [_project(registry, project)] if project is not None else public
    commits = _candidate_commits(candidate) if candidate is not None else {}
    if ref is not None and project is None and candidate is None:
        raise Failure(
            "validation_error",
            "--ref needs --project or --candidate",
            details={"reason": "missing_option", "option": "--project"},
        )
    targets = []
    for entry in chosen:
        repo = checkout(entry)
        if (
            project is None
            and not conformance.has_interface(entry)
            and entry["name"] not in commits
            and not (repo / ".git").exists()
        ):
            continue
        if candidate is None:
            at = ref or integration_ref(entry)
        else:
            at = commits.get(entry["name"]) or _consumer_ref(repo, entry, ref)
        targets.append(conformance.Target(entry, _tree_at(entry, at)))
    return targets


def _manifest_tables(
    project: Mapping[str, Any], tree: conformance.Tree
) -> dict[str, dict[str, Any]]:
    """Return a project's pyproject.toml manifests at a ref, parsed, by path.

    One that is no valid TOML is left out: `pin_rows` reports it.
    """
    tables = {}
    for manifest in project.get("python_manifests") or []:
        if not manifest.endswith(".toml") or (raw := tree.read(manifest)) is None:
            continue
        try:
            tables[manifest] = tomllib.loads(raw.decode("utf-8"))
        except ValueError:
            continue
    return tables


def pins_findings(
    registry: dict[str, Any],
    targets: Sequence[conformance.Target],
    set_backends: Mapping[str, Version] | None = None,
) -> list[conformance.Finding]:
    """NC-PINS: what `validate`, `deps` and `drift` report, and what an install takes.

    Registry problems (Nogat's), ranges no version satisfies (each declaring
    project), copies of Nogat behind or modified, and pins that are local
    paths, unreadable, undeclared or behind the producer's latest tag; an
    outside consumer's behind pin is marked `outside` (REL-5.3). Another
    project's bare name in a package's metadata (`bare_sibling`, REL-5.1).
    Beside a `uv.lock`, a build backend of any project without an exact version
    (`unconstrained_backend`) or at another one than `set_backends`, the
    candidate's (`other_backend`, an outside consumer's marked `outside`,
    DEV-6.3). Copies and manifests are read at each target's ref, another
    project's manifests at its integration branch, never in a checkout's
    working tree.
    """
    set_backends = set_backends or {}

    def finding(
        project: str,
        stable: str,
        code: str,
        place: str,
        standard: str,
        message: str,
        outside: bool = False,
    ) -> conformance.Finding:
        return conformance.Finding(
            project, "NC-PINS", stable, code, place, standard, message, outside
        )

    found = [
        finding(
            "Nogat",
            f"validate:{problem}",
            "invalid_registry",
            "ecosystem.yaml",
            "HUB-2.1",
            problem,
        )
        for problem in validate(registry)
    ]
    trees = {t.name: t.tree for t in targets}
    for entry in registry["projects"]:
        if (
            entry["name"] not in trees
            and entry.get("python_manifests")
            and (checkout(entry) / ".git").exists()
        ):
            trees[entry["name"]] = _tree_at(entry, integration_ref(entry))
    specs, _ = declared(registry, trees)
    for name, per_project in sorted(specs.items()):
        if len(per_project) > 1 and (why := range_conflicts(per_project)):
            found += [
                finding(
                    project,
                    f"deps:{name}",
                    "range_conflict",
                    "python manifests",
                    "REL-6.4",
                    f"{name}: {why}",
                )
                for project in per_project
            ]
    checked = {"projects": [dict(t.project) for t in targets]}
    for name, copy, source, state in copy_rows(checked, ROOT, trees):
        if state == "modified" or state.startswith("behind"):
            found.append(
                finding(
                    name,
                    f"copy:{copy}",
                    "stale_copy",
                    copy,
                    "DEV-15.6",
                    f"{copy} is {state} against Nogat's {source}",
                )
            )
    outside = set(registry.get("outside_consumers") or [])
    for consumer, producer, pin, _latest, state in pin_rows(registry, trees):
        code = {
            "path": "path_pin",
            "not declared": "undeclared_pin",
            "behind": "behind_pin",
        }.get(state, "unreadable_pin" if state.startswith("unreadable") else None)
        if code is not None:
            found.append(
                finding(
                    consumer,
                    f"pin:{producer}",
                    code,
                    pin,
                    "REL-5.1",
                    f"its pin of {producer} is {state}",
                    outside=code == "behind_pin" and consumer in outside,
                )
            )
    tables = {
        entry["name"]: _manifest_tables(entry, trees[entry["name"]])
        for entry in registry["projects"]
        if entry["name"] in trees
    }
    backends = {
        name
        for manifests in tables.values()
        for data in manifests.values()
        for name in _build_backends(data)
    }
    for target in targets:
        for manifest, data in tables.get(target.name, {}).items():
            for sibling, places in _bare_siblings(registry, target.name, data).items():
                found.append(
                    finding(
                        target.name,
                        f"bare:{sibling}",
                        "bare_sibling",
                        manifest,
                        "REL-5.1",
                        f"{', '.join(places)}: names {sibling} without its address",
                    )
                )
            lock = PurePosixPath(manifest).with_name("uv.lock").as_posix()
            if lock not in target.tree.paths():
                continue
            versions = _backend_versions(data)
            if missing := sorted(backends - versions.keys()):
                found.append(
                    finding(
                        target.name,
                        "backends",
                        "unconstrained_backend",
                        manifest,
                        "DEV-6.3",
                        "[tool.uv] build-constraint-dependencies names no exact "
                        f"version of {', '.join(missing)}",
                    )
                )
            found += [
                finding(
                    target.name,
                    f"backend:{name}",
                    "other_backend",
                    manifest,
                    "DEV-6.3",
                    f"builds with {name} {versions[name]}, the candidate names "
                    f"{version}",
                    outside=target.name in outside,
                )
                for name, version in sorted(set_backends.items())
                if name in versions and versions[name] != version
            ]
    return found


def pin_resolver(registry: dict[str, Any]) -> conformance.Resolver:
    """Return NC-LIB's and NC-CALLS' resolver: a consumer's pin of a producer.

    The consumer's manifests are read at its ref; a commit or tag pin is the
    producer's tree at that ref, a branch at `origin/<branch>`, a range or an
    unpinned requirement at the producer's integration branch. None when the
    consumer's manifests do not name the producer.
    """
    cache: dict[tuple[str, str], conformance.Pin | None] = {}

    def resolve(
        target: conformance.Target, entry: Mapping[str, Any]
    ) -> conformance.Pin | None:
        producer = dict(entry)
        key = (target.name, str(producer["name"]))
        if key in cache:
            return cache[key]
        directory, ref = target.tree.directory, target.tree.ref
        read = _reader_at(directory, ref)
        pins: list[tuple[str, str, str]] = []
        for manifest in target.project.get("python_manifests") or []:
            if manifest not in target.tree.paths():
                continue
            path = directory / manifest
            pins += _declared_pins(
                _requirement_lines(path, read=read), _uv_sources(path, read), producer
            )
        if not pins:
            cache[key] = None
            return None
        kind, value, _ = pins[0]
        if kind in ("commit", "tag"):
            at = value
        elif kind == "branch":
            at = f"origin/{value}"
        else:
            at = integration_ref(producer)
        cache[key] = conformance.Pin(kind, value, _tree_at(producer, at))
        return cache[key]

    return resolve


def program_resolver(
    registry: dict[str, Any], *, ref: str | None, candidate: int | None
) -> conformance.Resolver:
    """Return NC-CALLS' resolver of a producer the consumer uses without a pin.

    None unless the registry gives the consumer an active dependency on it `via`
    a program or a server (HUB-2.6). An outside consumer meets the producer's
    newest release (None without one); any other the producer's commit in
    `candidate`, else its branch `ref` where it has one, else its integration
    branch.
    """
    outside = set(registry.get("outside_consumers") or [])
    commits = _candidate_commits(candidate) if candidate is not None else {}

    def resolve(
        target: conformance.Target, entry: Mapping[str, Any]
    ) -> conformance.Pin | None:
        producer = dict(entry)
        name = str(producer["name"])
        if not any(
            dep["project"] == name
            and dep["status"] == "active"
            and not {"cli", "mcp", "rest", "service"}.isdisjoint(dep["via"])
            for dep in target.project["depends_on"]
        ):
            return None
        repo = checkout(producer)
        if target.name in outside:
            tag = _latest_tag(repo)
            if tag is None:
                return None
            return conformance.Pin("release", tag, _tree_at(producer, tag))
        if name in commits:
            commit = commits[name]
            return conformance.Pin("commit", commit, _tree_at(producer, commit))
        at = _consumer_ref(repo, producer, ref)
        return conformance.Pin("branch", at, _tree_at(producer, at))

    return resolve


def _baseline_path(project: str) -> Path:
    return ROOT / conformance.BASELINES / f"{project}.json"


def _baselines(projects: Sequence[str]) -> dict[str, list[conformance.BaselineEntry]]:
    """Return the baselines of Nogat's checked-out tree for the projects checked."""
    found = {}
    for project in projects:
        path = _baseline_path(project)
        text = _read(path) if path.is_file() else None
        found[project] = conformance.read_baseline(project, text)
    return found


def _entry_names(entries: Sequence[str]) -> list[tuple[str, str]]:
    names = []
    for entry in entries:
        rule, _, stable = entry.partition(":")
        if not rule or not stable:
            raise Failure(
                "validation_error",
                f"--entry {entry!r}: give RULE:ID, for example NC-COPIES:tokens.css",
                details={"reason": "invalid_value", "option": "--entry"},
            )
        names.append((rule, stable))
    return names


def run_conformance(registry: dict[str, Any], args: argparse.Namespace) -> int:
    """Check projects' committed snapshots and trees; print nogat-result/1.

    Findings the project's baseline knows never fail; a stale entry is
    `to_remove`, and fails only the run on every project (`--candidate`
    without `--project`). `--write-baseline` adds exactly the `--entry`
    findings to one project's baseline, each naming what removes it.
    """
    try:
        targets = conformance_targets(
            registry, project=args.project, ref=args.ref, candidate=args.candidate
        )
        resolver = pin_resolver(registry)
        rules = {
            **conformance.RULES,
            "NC-PINS": conformance.Pins(
                lambda: pins_findings(
                    registry, targets, _candidate_backends(args.candidate)
                )
            ),
            "NC-LIB": conformance.Library(resolver),
            "NC-CALLS": conformance.Calls(
                resolver,
                program_resolver(registry, ref=args.ref, candidate=args.candidate),
            ),
        }
        findings = conformance.check(targets, registry, rules=rules, only=args.rule)
        checked = [t.name for t in targets]
        baselines = _baselines(checked)
        if args.write_baseline:
            if args.project is None or not args.entry:
                raise Failure(
                    "validation_error",
                    "--write-baseline needs --project and at least one --entry",
                    details={"reason": "missing_option", "option": "--entry"},
                )
            entries = conformance.write_baseline_entries(
                args.project,
                baselines[args.project],
                findings,
                _entry_names(args.entry),
                args.remove_with or "",
            )
            path = _baseline_path(args.project)
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(
                conformance.baseline_text(args.project, entries), encoding="utf-8"
            )
            print(f"wrote {_shown(path)}", file=sys.stderr)
            baselines[args.project] = entries
        if args.rule is not None:  # entries of rules not run are not stale
            baselines = {
                p: [e for e in entries if e.rule == args.rule]
                for p, entries in baselines.items()
            }
        outcome = conformance.compare(findings, baselines, checked)
        document = conformance.conformance_document(targets, findings, outcome)
        if args.tables:
            if args.candidate is None:
                raise Failure(
                    "validation_error",
                    "--tables needs --candidate",
                    details={"reason": "missing_option", "option": "--candidate"},
                )
            tables = conformance.comparison_tables(
                targets, f"--candidate {args.candidate}", _read_json(VOCABULARY)
            )
            for relative, text in tables.items():
                path = ROOT / relative
                if not path.is_file() or _read(path) != text:
                    path.write_text(text, encoding="utf-8")
                    print(f"wrote {relative}", file=sys.stderr)
    except conformance.ConformanceError as e:
        raise Failure(e.code, e.message, details={"reason": e.reason}) from e
    envelope, code = conformance.result_envelope(
        document,
        findings,
        report=args.report,
        version=_nogat_version(),
        outcome=outcome,
        every=args.candidate is not None and args.project is None,
    )
    print(json.dumps(envelope, ensure_ascii=False, indent=2))
    return code


def _latest_standard_tag() -> str:
    tags = _git(ROOT, "tag", "--list", "std-*", "--sort=-v:refname").split()
    if not tags:
        raise Failure(
            "not_found",
            "no std-X.Y tag in Nogat's checkout",
            hint="git fetch --tags origin",
            details={"reason": "no_standard_tag"},
        )
    return tags[0]


def run_sync(registry: dict[str, Any], args: argparse.Namespace) -> int:
    """Refresh a project's copies of Nogat in its checkout (DEV-15.6).

    What NC-COPIES requires and every other copy the project holds, from a
    std-X.Y tag or `--ref`. A file named like a source that equals no version
    of it is no copy `sync` may overwrite: it is named and left.
    """
    project = _project(registry, args.project)
    directory = checkout(project)
    if not (directory / ".git").exists():
        raise Failure(
            "not_found",
            f"{project['name']}: no checkout at {_shown(directory)}",
            details={"reason": "no_checkout"},
        )
    ref = args.ref or (f"std-{args.std}" if args.std else _latest_standard_tag())
    commit = _git(ROOT, "rev-parse", f"{ref}^{{commit}}").strip()
    available = set(
        _git(ROOT, "ls-tree", "-r", "-z", "--name-only", commit).split("\0")
    )
    held, left = {}, {}
    for _, path, source, state in copy_rows({"projects": [project]}, ROOT):
        if state == "modified":
            left[path] = f"no version of Nogat's {source}"
        elif source not in available:
            left[path] = f"{source} is not in {ref}"
        else:
            held[path] = source
    listed = _git(
        directory, "ls-files", "-z", "--cached", "--others", "--exclude-standard"
    )
    writes = conformance.plan_sync(
        project,
        sorted(p for p in listed.split("\0") if p),
        lambda source: _git_bytes(ROOT, "show", f"{commit}:{source}"),
        ref=ref,
        commit=commit,
        computes=not args.no_computes,
        held=held,
    )
    for line in conformance.apply_sync(directory, writes, check=args.check):
        print(line)
    for path in sorted(set(left) - {w.path for w in writes}):
        print(f"left {path}: {left[path]}")
    return 0


class _Parser(argparse.ArgumentParser):
    """Argument parser that reports usage errors as `validation_error`."""

    def error(self, message: str) -> NoReturn:
        raise Failure(
            "validation_error",
            message,
            hint=f"run: uv run scripts/{self.prog} --help",
        )


def _parser() -> argparse.ArgumentParser:
    parser = _Parser(prog="ecosystem.py", description=__doc__.splitlines()[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate", help="validate ecosystem.yaml")
    map_cmd = sub.add_parser("map", help="generate docs/ECOSYSTEM_MAP.md")
    map_cmd.add_argument(
        "--check", action="store_true", help="fail when the map is stale"
    )
    agents_cmd = sub.add_parser("agents", help="generate AGENTS.md, the routing table")
    agents_cmd.add_argument(
        "--check", action="store_true", help="fail when AGENTS.md is stale"
    )
    deps_cmd = sub.add_parser(
        "deps", help="compare third-party dependencies across checkouts"
    )
    deps_cmd.add_argument(
        "--installed", action="store_true", help="also compare each checkout's .venv"
    )
    sub.add_parser(
        "drift",
        help="compare consumers' pins with producers' latest tags, and copies of "
        "Nogat's files with Nogat",
    )
    standard_cmd = sub.add_parser(
        "standard", help="check the standard's IDs, links, budgets and copies"
    )
    standard_cmd.add_argument(
        "--write", action="store_true", help="regenerate generated blocks first"
    )
    set_cmd = sub.add_parser(
        "set", help="the release set candidate: pins of every consumer (REL-6.4)"
    )
    set_sub = set_cmd.add_subparsers(dest="set_command", required=True)
    check_cmd = set_sub.add_parser(
        "check", help="compare consumers' pins at their integration refs with the set"
    )
    check_cmd.add_argument(
        "--ref",
        help="read each consumer at this branch, local or on origin, when it has "
        "one (default: its integration ref)",
    )
    apply_cmd = set_sub.add_parser(
        "apply", help="rewrite a consumer's pins to the set's commits"
    )
    apply_cmd.add_argument("--project", required=True, help="consumer to rewrite")
    apply_cmd.add_argument(
        "--path", type=Path, help="its checkout (default: the workspace's)"
    )
    bump_cmd = set_sub.add_parser("bump", help="move a member to another commit")
    bump_cmd.add_argument("project", help="member to move")
    bump_cmd.add_argument(
        "--rev", help="commit, tag or branch (default: its integration ref)"
    )
    readme_cmd = set_sub.add_parser(
        "readme",
        help="generate the candidate's README.md from members.toml; --check also "
        "checks the revs of its pyproject.toml",
    )
    readme_cmd.add_argument(
        "--check",
        action="store_true",
        help="fail when README.md is stale or pyproject.toml pins other commits",
    )
    verify_cmd = set_sub.add_parser(
        "verify", help="run each member's offline suite at the set's commits (REL-6.5)"
    )
    verify_cmd.add_argument(
        "--workdir",
        type=Path,
        required=True,
        help="directory for the members' checkouts",
    )
    verify_cmd.add_argument(
        "--member",
        action="append",
        default=[],
        help="member to verify, repeatable (default: every member)",
    )
    social_cmd = sub.add_parser(
        "social", help="render the social preview images into design/social/"
    )
    social_cmd.add_argument(
        "--project",
        action="append",
        default=[],
        help="project to render, repeatable (default: every project with a tagline)",
    )
    social_cmd.add_argument(
        "--out", type=Path, default=social.OUT, help="output directory"
    )
    social_cmd.add_argument(
        "--no-review",
        action="store_true",
        help="skip the contact sheet and the mocks of design/social/review/",
    )
    conformance_cmd = sub.add_parser(
        "conformance",
        help="check projects' committed interface/ snapshots and trees (NC-* rules)",
    )
    conformance_cmd.add_argument("--project", help="check this project only")
    conformance_cmd.add_argument(
        "--ref",
        help="git ref of --project (default: its integration branch); with "
        "--candidate, the branch to read each project that is no member at, "
        "where it has one",
    )
    conformance_cmd.add_argument("--rule", help="run this NC-* rule only")
    conformance_cmd.add_argument(
        "--report", action="store_true", help="list the findings and never fail"
    )
    conformance_cmd.add_argument(
        "--candidate",
        type=int,
        metavar="N",
        help="check each member at its commit in candidate-N, the others at --ref or "
        "develop",
    )
    conformance_cmd.add_argument(
        "--write-baseline",
        action="store_true",
        help="add the --entry findings to --project's baseline",
    )
    conformance_cmd.add_argument(
        "--entry",
        action="append",
        default=[],
        metavar="RULE:ID",
        help="a current finding to keep in the baseline, repeatable",
    )
    conformance_cmd.add_argument(
        "--remove-with", help="what removes the --entry findings (kept in each entry)"
    )
    conformance_cmd.add_argument(
        "--tables",
        action="store_true",
        help="also write docs/API_COMPARISON.md and docs/CLI_COMPARISON.md",
    )
    sync_cmd = sub.add_parser(
        "sync", help="refresh a project's copies of Nogat from a std-X.Y tag"
    )
    sync_cmd.add_argument("project", help="project whose checkout gets the copies")
    sync_from = sync_cmd.add_mutually_exclusive_group()
    sync_from.add_argument("--std", help="standard version X.Y (default: the latest)")
    sync_from.add_argument(
        "--ref", help="a ref of Nogat instead, for a version still in preparation"
    )
    sync_cmd.add_argument(
        "--no-computes",
        action="store_true",
        help="leave out nogat_formulas.py and card-1.schema.json",
    )
    sync_cmd.add_argument(
        "--check", action="store_true", help="list what would be written, write nothing"
    )
    return parser


def run_set(registry: dict[str, Any], args: argparse.Namespace) -> int:
    """Run a `set` subcommand on the current candidate."""
    directory = candidate()
    if args.set_command == "bump":
        return bump(registry, directory, args.project, args.rev)
    if args.set_command == "apply":
        path = args.path or checkout(_project(registry, args.project))
        commits = members(registry, directory)
        for changed in apply_set(registry, commits, args.project, path):
            print(changed)
        return 0
    if args.set_command == "check":
        return check_set(registry, directory, args.ref)
    if args.set_command == "verify":
        return verify(registry, directory, args.workdir.resolve(), args.member)
    commits = members(registry, directory)
    readme = render_set_readme(
        registry, directory, commits, verification_runs(directory)
    )
    code = _generated(directory / "README.md", readme, args.check, "set readme")
    problems = candidate_problems(registry, directory, commits) if args.check else []
    if problems:
        raise Failure(
            "conflict",
            "; ".join(problems),
            hint="run: uv run scripts/ecosystem.py set bump <Project>, "
            f"then uv lock --project {_shown(directory)}",
            details={"reason": "stale_candidate"},
        )
    return code


def run_social(registry: dict[str, Any], args: argparse.Namespace) -> int:
    """Render the social preview images, then their contact sheet and mocks."""
    try:
        entries = social.projects(registry, args.project)
        written = social.render(entries, args.out)
        if not args.no_review:
            written += social.review(entries, args.out)
    except social.SocialError as e:
        raise Failure(e.code, str(e), details={"reason": e.reason}) from e
    for path in written:
        print(f"{_shown(path)}: {path.stat().st_size} bytes")
    return 0


def run(args: argparse.Namespace) -> int:
    """Run the parsed command; Failure reports an outcome that is an error."""
    registry = load()
    problems = validate(registry)
    if problems:
        for problem in problems:
            print(f"ecosystem.yaml: {problem}", file=sys.stderr)
        raise Failure(
            "data_error",
            f"ecosystem.yaml has {len(problems)} problem(s)",
            hint="fix the lines listed above",
            details={"reason": "invalid_registry", "count": len(problems)},
        )
    if args.command == "validate":
        print(f"ecosystem.yaml: {len(registry['projects'])} projects, valid")
        return 0
    if args.command == "deps":
        return report_deps(registry, args.installed)
    if args.command == "drift":
        return report_drift(registry)
    if args.command == "set":
        return run_set(registry, args)
    if args.command == "standard":
        return check_standard(registry, args.write)
    if args.command == "social":
        return run_social(registry, args)
    if args.command == "conformance":
        return run_conformance(registry, args)
    if args.command == "sync":
        return run_sync(registry, args)
    if args.command == "agents":
        return check_agents(registry, args.check)
    return check_map(registry, args.check)


def error_document(failure: Failure, command: str | None) -> dict[str, Any]:
    """Return the `nogat-error/1` document of a failure (AGI-4.3, ERR-4).

    Title and exit code come from standards/error_registry.json; when that
    file cannot be read, the code stands in for the title and the exit code
    is that of `internal_error`.
    """
    try:
        entries = _read_json(STANDARDS / "error_registry.json")["errors"]
        entry = next(e for e in entries if e["code"] == failure.code)
    except (Failure, KeyError, StopIteration):
        entry = {"title_en": failure.code, "exit_code": 1}
    document: dict[str, Any] = {
        "schema": "nogat-error/1",
        "code": failure.code,
        "title": entry["title_en"],
        "message": failure.message,
        "details": failure.details,
        "exit_code": entry["exit_code"],
    }
    if failure.hint:
        document["hint"] = failure.hint
    if command:
        document["command"] = command
    return document


def main(argv: list[str] | None = None) -> int:
    """Run the command line; on an error the last stderr line is its document."""
    command = None
    try:
        args = _parser().parse_args(argv)
        # `ecosystem <verb>`, the form of `nogat ecosystem <verb>` (HUB-7.3).
        command = " ".join(
            [
                "ecosystem",
                args.command,
                *([args.set_command] if args.command == "set" else []),
            ]
        )
        return run(args)
    except Failure as failure:
        document = error_document(failure, command)
    except Exception as e:  # any defect becomes internal_error (ERR §2)
        document = error_document(
            Failure("internal_error", f"{type(e).__name__}: {e}"), command
        )
    print(f"ecosystem: {document['message']}", file=sys.stderr)
    print(json.dumps(document, ensure_ascii=False), file=sys.stderr)
    return int(document["exit_code"])


if __name__ == "__main__":
    sys.exit(main())
