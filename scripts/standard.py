"""Checks of the standard itself: IDs, links, budgets and copies of registry data.

`uv run scripts/ecosystem.py standard` runs every check and exits 1 on a
problem; `--write` first regenerates the blocks this module owns (the error
registry tables in standards/ERROR_REGISTRY.md, the tables of AGI-3.4, AGI-3.9,
DEV-8.2, DEV-8.3, DAT-5.2 and DAT-10.1 from standards/vocabulary.json, and
CMP-4.3's from `UNITS`).
"""

from __future__ import annotations

import importlib.util
import json
import re
import sys
import tomllib
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any

import jsonschema

PREFIXES = ("DEV", "DOC", "AGI", "ERR", "REL", "HUB", "CMP", "DAT")
_P = "|".join(PREFIXES)
DEFINITION = re.compile(rf"^\*\*(?P<id>(?:{_P})-\d+(?:\.\d+)?)\*\*", re.MULTILINE)
CITED_ID = re.compile(rf"(?<![\w-])(?P<id>(?:{_P})-\d+(?:\.\d+)?)(?!\w)")
CITED_SECTION = re.compile(rf"(?<![\w-])(?P<prefix>{_P}) §(?P<n>\d+)")
CITED_ECO = re.compile(r"(?<![\w-])(?P<id>ECO-\d{3})(?!\d)")
DOC_PREFIX = re.compile(rf"IDs `(?P<prefix>{_P})-…`")
SECTION = re.compile(r"^## (?P<n>\d+)\. ", re.MULTILINE)
ECO_HEADING = re.compile(r"^## (?P<id>ECO-\d{3}) ", re.MULTILINE)
LINK = re.compile(r"(?<!!)\[[^\]\n]*\]\((?P<target>[^)\s]+)\)")
HEADING = re.compile(r"^#{1,6} (?P<text>.+?)\s*#*\s*$", re.MULTILINE)
FENCE = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)
INLINE_CODE = re.compile(r"`[^`\n]*`")
HTML_ID = re.compile(r'<a id="([^"]+)"></a>')
BUDGET_ROW = re.compile(
    r"^\| `(?P<path>[^`]+)` \| (?P<lines>[\d,]+) lines(?: and (?P<kib>\d+) KiB)? \|",
    re.MULTILINE,
)
DESCRIPTION_ROW = re.compile(
    r"^\| Description ladder: `pyproject` `description` \| (?P<chars>[\d,]+) "
    r"characters \|",
    re.MULTILINE,
)
GENERATED = re.compile(
    r"(?P<open><!-- generated: (?P<name>[\w-]+) .*?-->\n)(?P<body>.*?)"
    r"(?P<close><!-- end generated -->)",
    re.DOTALL,
)
RETIRED = re.compile(r"<!-- retired -->\n(.*?)<!-- end retired -->\n", re.DOTALL)
MARKERS = re.compile(r"The markers are (?P<names>[^;]+);")

# Directories with legacy files kept verbatim until replaced (DOC-11.1).
LEGACY = ("standards/legacy/", "standards/templates/", "standards/configs/")
# History cites a requirement as it was when written; a retired ID may stand
# here and nowhere else.
CITES_RETIRED = ("CHANGELOG.md", "standards/DECISIONS.md", "release-sets/")
CITING_SUFFIXES = {".md", ".py", ".sh", ".yml", ".yaml", ".json", ".toml"}


def _files(root: Path, suffixes: set[str]) -> list[Path]:
    """Return Nogat's own files with the given suffixes.

    Skipped: the legacy directories, hidden directories other than `.github`,
    and uv.lock.
    """
    found = []
    for path in sorted(root.rglob("*")):
        parts = path.relative_to(root).parts
        rel = "/".join(parts)
        if (
            not path.is_file()
            or path.suffix not in suffixes
            or rel.startswith(LEGACY)
            or any(p.startswith(".") and p != ".github" for p in parts)
            or rel == "uv.lock"
        ):
            continue
        found.append(path)
    return found


def _strip_code(text: str) -> str:
    """Blank fenced blocks and inline code so examples are not read as links."""
    text = FENCE.sub(lambda m: "\n" * m.group(0).count("\n"), text)
    return INLINE_CODE.sub("``", text)


def _without_changelog(path: Path, text: str) -> str:
    """Drop the changelog of standards/README.md: it lists retired IDs."""
    if path.as_posix().endswith("standards/README.md"):
        return text.split("\n## Changelog", 1)[0]
    return text


def id_problems(root: Path) -> list[str]:
    """Check that IDs are defined once, in their document, and every citation resolves.

    Definitions are `**PREFIX-n.m**` at the start of a line in the topic
    document whose header names the prefix; sections are `## n.` headings of
    that document; decisions are `## ECO-nnn` headings of DECISIONS.md. The
    changelog of standards/README.md is history and is not checked. An ID
    listed between `<!-- retired -->` and `<!-- end retired -->` of a topic
    document may be cited only in the files of CITES_RETIRED, and defined
    nowhere again.
    """
    problems: list[str] = []
    standards = root / "standards"
    defined: Counter[str] = Counter()
    retired: set[str] = set()
    sections: set[tuple[str, str]] = set()
    for path in sorted(standards.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        header = DOC_PREFIX.search("\n".join(text.splitlines()[:5]))
        for block in RETIRED.finditer(text):
            retired |= {m["id"] for m in CITED_ID.finditer(block[1])}
        for m in DEFINITION.finditer(text):
            defined[m["id"]] += 1
            if header is None or not m["id"].startswith(header["prefix"] + "-"):
                problems.append(f"standards/{path.name}: {m['id']} defined here")
        if header is not None:
            sections |= {(header["prefix"], m["n"]) for m in SECTION.finditer(text)}
    problems += [f"{i} defined {n} times" for i, n in sorted(defined.items()) if n > 1]
    problems += [
        f"{i} is retired and defined again" for i in sorted(retired & set(defined))
    ]
    decisions = (standards / "DECISIONS.md").read_text(encoding="utf-8")
    ecos = Counter(m["id"] for m in ECO_HEADING.finditer(decisions))
    problems += [f"{i} defined {n} times" for i, n in sorted(ecos.items()) if n > 1]

    for path in _files(root, CITING_SUFFIXES):
        rel = path.relative_to(root).as_posix()
        if rel.startswith("tests/"):
            continue
        text = _without_changelog(path, path.read_text(encoding="utf-8"))
        text = RETIRED.sub(lambda m: "\n" * m[0].count("\n"), text)
        history = rel.startswith(CITES_RETIRED)
        for number, line in enumerate(text.splitlines(), 1):
            for m in CITED_ID.finditer(line):
                if m["id"] in retired:
                    if not history:
                        problems.append(f"{rel}:{number}: {m['id']} is retired")
                elif m["id"] not in defined:
                    problems.append(f"{rel}:{number}: {m['id']} is not defined")
            for m in CITED_SECTION.finditer(line):
                if (m["prefix"], m["n"]) not in sections:
                    problems.append(
                        f"{rel}:{number}: {m['prefix']} §{m['n']} is not a section"
                    )
            for m in CITED_ECO.finditer(line):
                if m["id"] not in ecos:
                    problems.append(f"{rel}:{number}: {m['id']} is not a decision")
    return problems


def slug(heading: str) -> str:
    """Return GitHub's anchor for a Markdown heading."""
    text = INLINE_CODE.sub(lambda m: m.group(0).strip("`"), heading).lower()
    kept = "".join(c for c in text if c in " -_" or unicodedata.category(c)[0] in "LN")
    return kept.replace(" ", "-")


def anchors(text: str) -> set[str]:
    """Return the anchors of a Markdown text.

    Headings get GitHub's slugs, with duplicates numbered as GitHub numbers
    them; `<a id="…">` elements add their ids.
    """
    seen: Counter[str] = Counter()
    found = set(HTML_ID.findall(text))
    for m in HEADING.finditer(FENCE.sub("", text)):
        base = slug(m["text"])
        found.add(f"{base}-{seen[base]}" if seen[base] else base)
        seen[base] += 1
    return found


def own_files(registry: dict[str, Any]) -> str:
    """Return the address of the hub's files on `main`, which README links."""
    hub = next(p for p in registry["projects"] if "hub" in p["profiles"])
    return f"{hub['repo'].rstrip('/').removesuffix('.git')}/blob/main/"


def link_problems(root: Path, own: str | None = None) -> list[str]:
    """Check that links in Nogat's Markdown reach a file and heading.

    Relative links resolve from their file; a link that starts with `own`, the
    address of Nogat's files on GitHub, resolves from the root. Other absolute
    URLs are not followed. Given `own`, README.md, which PyPI shows, may link
    neither by a relative link nor to Nogat's files on another branch (DOC-1.4).
    """
    repository = own.removesuffix("blob/main/") if own else ""
    other_branch = re.compile(re.escape(repository) + "(blob|tree)/")
    problems = []
    for path in _files(root, {".md"}):
        rel = path.relative_to(root).as_posix()
        readme = rel == "README.md" and bool(own)
        text = path.read_text(encoding="utf-8")
        for number, line in enumerate(_strip_code(text).splitlines(), 1):
            for m in LINK.finditer(line):
                target = m["target"]
                if own and target.startswith(own):
                    file_part, _, anchor = target.removeprefix(own).partition("#")
                    dest = (root / file_part).resolve()
                elif re.match(r"^[a-z][a-z+.-]*:", target):
                    if readme and other_branch.match(target):
                        problems.append(f"{rel}:{number}: {target} is not on main")
                    continue
                elif readme:
                    problems.append(f"{rel}:{number}: {target} is relative (DOC-1.4)")
                    continue
                else:
                    file_part, _, anchor = target.partition("#")
                    dest = (path.parent / file_part).resolve() if file_part else path
                if not dest.exists():
                    problems.append(f"{rel}:{number}: {target} does not exist")
                    continue
                if (
                    anchor
                    and dest.suffix == ".md"
                    and anchor not in anchors(dest.read_text(encoding="utf-8"))
                ):
                    problems.append(f"{rel}:{number}: no heading for #{anchor}")
    return problems


def budget_problems(root: Path) -> list[str]:
    """Check Nogat's own files against the budgets of DOC-1.7.

    Rows of the DOC-1.7 table that name a file with a line budget apply to
    that file in Nogat when it exists; the `pyproject` description row
    applies to pyproject.toml.
    """
    table = (root / "standards" / "DOCUMENTATION_STANDARDS.md").read_text(
        encoding="utf-8"
    )
    problems = []
    for m in BUDGET_ROW.finditer(table):
        path = root / m["path"]
        if not path.is_file():
            continue
        data = path.read_bytes()
        lines = data.count(b"\n")
        limit = int(m["lines"].replace(",", ""))
        if lines > limit:
            problems.append(f"{m['path']}: {lines} lines, budget {limit} (DOC-1.7)")
        if m["kib"] and len(data) > int(m["kib"]) * 1024:
            problems.append(f"{m['path']}: {len(data)} bytes, budget {m['kib']} KiB")
    description = DESCRIPTION_ROW.search(table)
    pyproject = root / "pyproject.toml"
    if description and pyproject.is_file():
        text = tomllib.loads(pyproject.read_text(encoding="utf-8"))
        chars = len(text.get("project", {}).get("description", ""))
        limit = int(description["chars"].replace(",", ""))
        if chars > limit:
            problems.append(
                f"pyproject.toml: description {chars} characters, budget {limit}"
            )
    return problems


def _dash(value: object) -> str:
    return "–" if value is None else str(value)


def error_tables(registry: dict[str, Any]) -> dict[str, str]:
    """Return the Markdown tables generated from error_registry.json, by block name."""
    outcomes = ["| Status | Exit | Meaning |", "|---|---|---|"]
    outcomes += [
        f"| `{o['status']}` | {o['exit_code']} | {o['meaning']} |"
        for o in registry["outcomes"]
    ]
    errors = ["| Code | Exit | HTTP | Meaning |", "|---|---|---|---|"]
    errors += [
        f'| <a id="{e["code"]}"></a>`{e["code"]}` | {_dash(e["exit_code"])} '
        f"| {_dash(e['http_status'])} "
        f"| {e['meaning']} |"
        for e in registry["errors"]
    ]
    return {
        "error-outcomes": "\n".join(outcomes) + "\n",
        "error-codes": "\n".join(errors) + "\n",
    }


def vocabulary_tables(vocabulary: dict[str, Any]) -> dict[str, str]:
    """Return the tables of vocabulary.json by block.

    They are those of AGI-3.4, AGI-3.9, DEV-8.2, DEV-8.3, DAT-5.2 and DAT-10.1.
    """
    options = ["| Option | Meaning |", "|---|---|"]
    options += [f"| {o['label']} | {o['meaning']} |" for o in vocabulary["options"]]
    verbs = ["| Prefix | Meaning |", "|---|---|"]
    verbs += [f"| {v['label']} | {v['meaning']} |" for v in vocabulary["verbs"]]
    unsuffixed = ["| Name | Its unit | What it is |", "|---|---|---|"]
    for entry in vocabulary["unsuffixed"]:
        declared = ", ".join(f"`{unit}`" for unit in entry["units"]) or "none declared"
        unsuffixed.append(f"| `{entry['name']}` | {declared} | {entry['meaning']} |")
    commands = ["| Verb | What it does |", "|---|---|"]
    commands += [
        f"| `{c['verb']}` | {c['meaning']} |" for c in vocabulary["command_verbs"]
    ]
    fields = ["| Name | What it holds | Replaces | Rule |", "|---|---|---|---|"]
    fields += [
        f"| `{f['name']}` | {f['meaning']} | {_codes(f['old'])} | {f['rule']} |"
        for f in vocabulary["data_fields"]
    ]
    heights = ["| Key | System of heights | Replaces |", "|---|---|---|"]
    heights += [
        f"| `{h['key']}` | {h['meaning']} | {_codes(h['old'])} |"
        for h in vocabulary["height_systems"]
    ]
    return {
        "shared-options": "\n".join(options) + "\n",
        "command-verbs": "\n".join(commands) + "\n",
        "names-without-suffix": "\n".join(unsuffixed) + "\n",
        "function-prefixes": "\n".join(verbs) + "\n",
        "data-fields": "\n".join(fields) + "\n",
        "height-systems": "\n".join(heights) + "\n",
    }


def _codes(names: list[str]) -> str:
    """Return names as inline code in a cell of a table, a dash for none."""
    return ", ".join(f"`{name}`" for name in names) or "–"


def load_units(root: Path) -> dict[str, Any]:
    """Return `UNITS` of standards/reference/nogat_formulas.py by key (CMP-4.3).

    It is the only unit table: the table of CMP-4.3 and the checks of names are
    derived from it, never kept by hand.
    """
    path = root / "standards" / "reference" / "nogat_formulas.py"
    spec = importlib.util.spec_from_file_location("_nogat_formulas_units", path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # dataclasses resolve their module by name
    try:
        spec.loader.exec_module(module)
    finally:
        del sys.modules[spec.name]
    return dict(module.UNITS)


def units_table(units: dict[str, Any]) -> str:
    """Return the table of CMP-4.3: each unit's text, suffix, UCUM code, CF name."""
    rows = ["| Unit | Suffix of a name | UCUM | CF |", "|---|---|---|---|"]
    for unit in units.values():
        cells = (unit.text, unit.suffix and f"_{unit.suffix}", unit.ucum, unit.cf)
        rows.append(
            "| " + " | ".join(f"`{cell}`" if cell else "–" for cell in cells) + " |"
        )
    return "\n".join(rows) + "\n"


def vocabulary_problems(
    vocabulary: Any, schema: dict[str, Any], units: dict[str, Any]
) -> list[str]:
    """Check vocabulary.json: its schema, unique names, rules and units.

    An entry without a rule fails the schema; a name used twice, across the
    options, across the prefixes, across the names without a suffix or across the
    present and the old names of the data model or of the systems of heights, a
    unit that is not a text of `UNITS`, and a renamed field without a unit's suffix
    are problems of their own.
    """
    shown = "standards/vocabulary.json"
    errors = sorted(
        jsonschema.Draft202012Validator(schema).iter_errors(vocabulary),
        key=lambda e: list(e.absolute_path),
    )
    if errors:
        return [
            f"{shown}: {'/'.join(map(str, e.absolute_path)) or '(root)'}: {e.message}"
            for e in errors
        ]
    problems = []
    for kind in ("options", "verbs"):
        names = Counter(n for entry in vocabulary[kind] for n in entry["names"])
        problems += [
            f"{shown}: {kind}: {name!r} is defined {count} times"
            for name, count in sorted(names.items())
            if count > 1
        ]
    single = {
        "unsuffixed": [entry["name"] for entry in vocabulary["unsuffixed"]],
        "data_fields": [
            n for f in vocabulary["data_fields"] for n in (f["name"], *f["old"])
        ],
        "height_systems": [
            n for h in vocabulary["height_systems"] for n in (h["key"], *h["old"])
        ],
    }
    problems += [
        f"{shown}: {kind}: {name!r} is defined {count} times"
        for kind, found in single.items()
        for name, count in sorted(Counter(found).items())
        if count > 1
    ]
    suffixes = tuple(f"_{unit.suffix}" for unit in units.values() if unit.suffix)
    problems += [
        f"{shown}: renamed_fields: {entry['project']}: {new!r} ends in no unit"
        for entry in vocabulary.get("renamed_fields", [])
        for new in entry["fields"].values()
        if not new.endswith(suffixes)
    ]
    texts = {unit.text for unit in units.values()}
    problems += [
        f"{shown}: {entry['name']!r} has unit {unit!r}, not in UNITS of "
        "nogat_formulas.py"
        for entry in vocabulary["unsuffixed"]
        for unit in entry["units"]
        if unit not in texts
    ]
    for entry in vocabulary["options"]:
        for name, unit in sorted(entry.get("unit", {}).items()):
            if name not in entry["names"]:
                problems.append(f"{shown}: unit of {name!r}, which the entry lacks")
            if unit not in texts:
                problems.append(
                    f"{shown}: {name!r} has unit {unit!r}, not in UNITS of "
                    "nogat_formulas.py"
                )
        missing = [n for n in entry["names"] if n not in entry["type"]]
        if missing:
            problems.append(f"{shown}: no type for {', '.join(missing)}")
    return problems


def regenerate(text: str, blocks: dict[str, str]) -> str:
    """Return `text` with every known generated block replaced by its content."""

    def replace(m: re.Match[str]) -> str:
        body = blocks.get(m["name"], m["body"])
        return m["open"] + body + m["close"]

    return GENERATED.sub(replace, text)


def generated_problems(path: Path, blocks: dict[str, str], shown: str) -> list[str]:
    """Check that every expected generated block exists in `path` and is fresh."""
    text = path.read_text(encoding="utf-8")
    present = {m["name"] for m in GENERATED.finditer(text)}
    problems = [
        f"{shown}: no generated block {n!r}" for n in blocks if n not in present
    ]
    if regenerate(text, blocks) != text:
        problems.append(
            f"{shown}: generated blocks are stale; "
            "run: uv run scripts/ecosystem.py standard --write"
        )
    return problems


def error_schema(registry: dict[str, Any]) -> str:
    """Return schemas/agent/error-1.schema.json, generated from error_registry.json.

    The codes, and the exit code each one fixes, come from the registry; the
    rest of the document is AGI-4.3.
    """
    codes = [e["code"] for e in registry["errors"]]
    schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "$id": "https://github.com/Daldek/Nogat/schemas/agent/error-1.schema.json",
        "title": "<tool>-error/1",
        "description": (
            "Error document (AGI-4.3, ERR-4). Generated from "
            "standards/error_registry.json by `uv run scripts/ecosystem.py "
            "standard --write`; do not edit. Unknown fields are allowed (AGI-4.1)."
        ),
        "type": "object",
        "required": ["schema", "code", "title", "message", "details", "exit_code"],
        "properties": {
            "schema": {"type": "string", "pattern": "^[a-z][a-z0-9]*-error/1$"},
            "code": {"$ref": "#/$defs/code"},
            "title": {"type": "string", "minLength": 1},
            "message": {"type": "string", "minLength": 1},
            "hint": {"type": "string", "minLength": 1},
            "details": {
                "type": "object",
                "properties": {"reason": {"$ref": "#/$defs/reason"}},
            },
            "exit_code": {"type": ["integer", "null"]},
            "command": {"$ref": "commands-1.schema.json#/$defs/command_name"},
        },
        "allOf": [
            {
                "if": {"properties": {"code": {"const": e["code"]}}},
                "then": {"properties": {"exit_code": {"const": e["exit_code"]}}},
            }
            for e in registry["errors"]
        ],
        "$defs": {
            "code": {"enum": codes},
            "reason": {"type": "string", "pattern": "^[a-z][a-z0-9_]*$"},
        },
    }
    return json.dumps(schema, indent=2, ensure_ascii=False) + "\n"


def file_problems(path: Path, expected: str, shown: str) -> list[str]:
    """Check that a generated file exists and equals its generator's output."""
    if not path.is_file() or path.read_text(encoding="utf-8") != expected:
        return [f"{shown}: stale; run: uv run scripts/ecosystem.py standard --write"]
    return []


def _names(text: str) -> set[str]:
    """Return the names of a prose list: `a, b, c and d`, backticks ignored."""
    parts = re.split(r",|\band\b|\s+", text.replace("`", ""))
    return {p.strip() for p in parts if p.strip()}


def project_list_problems(root: Path, registry: dict[str, Any]) -> list[str]:
    """Check the lists of projects typed in prose against the registry."""
    projects = registry["projects"]
    members = {p["name"] for p in projects if "hub" not in p["profiles"]}
    lower = {n.lower() for n in members}
    # A plugin is no Python distribution: no lock or audit lists it (DEV §1).
    packaged = {
        p["name"].lower()
        for p in projects
        if "hub" not in p["profiles"] and p["profiles"] != ["plugin"]
    }
    clis = {p["interfaces"]["cli"] for p in projects if p["interfaces"]["cli"]}
    checks: list[tuple[str, str, set[str]]] = [
        (
            "standards/README.md",
            r"`<project>`:[^:]*:\s*(?P<names>[a-z,\s]+);",
            lower,
        ),
        (
            "standards/README.md",
            r"`<tool>`:[^:]*:\s*(?P<names>[a-z,\s]+);",
            clis,
        ),
        (
            "standards/README.md",
            r"Shared rules for (?P<names>[^.]+?) and Nogat\.",
            members,
        ),
        (
            "standards/ci/ci.yml",
            r"for p in (?P<names>[a-z ]+); do",
            packaged,
        ),
        (
            "standards/ci/README.md",
            r"distributions \((?P<names>[`a-z,\s]+?) and their",
            packaged,
        ),
    ]
    problems = []
    for rel, pattern, expected in checks:
        text = (root / rel).read_text(encoding="utf-8")
        m = re.search(pattern, text)
        if m is None:
            problems.append(f"{rel}: project list not found ({pattern})")
            continue
        found = _names(m["names"].replace("\n", " "))
        if found != expected:
            problems.append(
                f"{rel}: project list differs from ecosystem.yaml: "
                f"missing {sorted(expected - found)}, extra {sorted(found - expected)}"
            )

    dev = (root / "standards" / "DEVELOPMENT_STANDARDS.md").read_text(encoding="utf-8")
    for profile in ("tool", "app", "hub", "plugin"):
        m = re.search(rf"^\| `{profile}` \| [^|]+\| (?P<names>[^|]+)\|", dev, re.M)
        expected = {p["name"] for p in projects if profile in p["profiles"]}
        found = _names(re.sub(r"\([^)]*\)", "", m["names"])) if m else set()
        if found != expected:
            problems.append(
                f"standards/DEVELOPMENT_STANDARDS.md: DEV §1 `{profile}` lists "
                f"{sorted(found)}, ecosystem.yaml has {sorted(expected)}"
            )
    return problems


def marker_problems(root: Path, registry: dict[str, Any]) -> list[str]:
    """Check the store markers listed in DEV-19.12 against the registry.

    A `store` a project provides is marked by the file named like its id
    without the version: `obserwator-data/1` by `obserwator-data.json`. The
    sentence "The markers are …;" must name exactly those files.
    """
    expected = {
        f"{item['id'].partition('/')[0]}.json"
        for project in registry["projects"]
        for item in project["provides"]
        if item["kind"] == "store"
    }
    rel = "standards/DEVELOPMENT_STANDARDS.md"
    m = MARKERS.search((root / rel).read_text(encoding="utf-8"))
    if m is None:
        return [f"{rel}: marker list not found ({MARKERS.pattern})"]
    found = _names(m["names"])
    if found == expected:
        return []
    return [
        f"{rel}: DEV-19.12 lists markers {sorted(found)}, the registry's "
        f"stores have {sorted(expected)}"
    ]
