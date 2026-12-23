"""Write Nogat's own interface snapshot, `interface/` (AGI-4.5).

Usage: uv run scripts/interface.py [--check]

The hub's interface is its operational command line, `scripts/ecosystem.py`,
and the error codes it reports (HUB-4.8). `--check` writes nothing and exits 1
when the committed snapshot is stale; tests/contract/test_interface.py runs it
in the gate.
"""

from __future__ import annotations

import ast
import json
import sys
import tempfile
from pathlib import Path
from typing import Any

import ecosystem

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "standards" / "reference"))

from nogat_interface import read_argparse, write_interface  # noqa: E402

INTERFACE = ROOT / "interface"
PROGRAM = "ecosystem.py"
_SOURCES = ("ecosystem.py", "conformance.py")
_RAISING = {"Failure", "ConformanceError", "_git", "_git_bytes"}
ABSENT = {
    "calls.json": "Nogat stores no calls of other tools",
    "catalog.json": "the hub's command line has no command catalog",
    "config.json": "the hub has no settings but NOGAT_WORKSPACE (HUB-3.2)",
    "library.json": "the hub is no Python package",
    "mcp.json": "the hub has no MCP server",
    "openapi.json": "the hub has no server",
    "routes.json": "the hub has no server",
}


def error_codes() -> set[str]:
    """Return the registry codes the command line's sources raise."""
    codes = set()
    for name in _SOURCES:
        tree = ast.parse((ROOT / "scripts" / name).read_text(encoding="utf-8"))
        for call in ast.walk(tree):
            if not isinstance(call, ast.Call):
                continue
            function = call.func
            called = getattr(function, "id", None) or getattr(function, "attr", None)
            if called not in _RAISING:
                continue
            values = [
                *call.args[:1],
                *(k.value for k in call.keywords if k.arg == "code"),
            ]
            codes |= {
                value.value
                for value in values
                if isinstance(value, ast.Constant) and isinstance(value.value, str)
            }
    return codes


def errors() -> dict[str, Any]:
    """Return `errors.json`: each code with its registered exit code and status."""
    path = ROOT / "standards" / "error_registry.json"
    registry = json.loads(path.read_text(encoding="utf-8"))["errors"]
    raised = error_codes()
    return {
        "schema": "nogat-errors/1",
        "errors": sorted(
            (
                {key: entry[key] for key in ("code", "exit_code", "http_status")}
                for entry in registry
                if entry["code"] in raised
            ),
            key=lambda entry: str(entry["code"]),
        ),
    }


def _portable(value: Any) -> Any:
    """Write a default inside this checkout as `<root>/…`, alike on every machine."""
    if isinstance(value, dict):
        return {key: _portable(item) for key, item in value.items()}
    if isinstance(value, list):
        return [_portable(item) for item in value]
    if isinstance(value, str) and value.startswith(str(ROOT)):
        return "<root>" + value.removeprefix(str(ROOT)).replace("\\", "/")
    return value


def write(directory: Path) -> None:
    """Write the snapshot into `directory`."""
    members = {
        "cli.json": _portable(
            read_argparse(ecosystem._parser(), "nogat", program=PROGRAM)
        ),
        "errors.json": errors(),
    }
    write_interface(directory, members, absent=ABSENT)


def stale(directory: Path = INTERFACE) -> list[str]:
    """Return the names of the files that differ from a fresh snapshot."""

    def files(where: Path) -> dict[str, bytes]:
        return {p.name: p.read_bytes() for p in where.glob("*")}

    with tempfile.TemporaryDirectory() as temporary:
        write(Path(temporary))
        fresh, here = files(Path(temporary)), files(directory)
    return sorted(n for n in fresh | here if fresh.get(n) != here.get(n))


def main() -> int:
    """Write or check the snapshot; return the exit code."""
    if "--check" not in sys.argv[1:]:
        write(INTERFACE)
        return 0
    names = stale()
    if names:
        print(
            f"interface/ is stale: {', '.join(names)}; "
            "run: uv run scripts/interface.py",
            file=sys.stderr,
        )
    return 1 if names else 0


if __name__ == "__main__":
    raise SystemExit(main())
