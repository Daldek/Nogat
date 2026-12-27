"""NC-COPIES and `sync`: the copies a project's registry entry requires."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Any

import conformance
import ecosystem
import pytest

TOOL: dict[str, Any] = {
    "name": "Alpha",
    "profiles": ["tool"],
    "computes": False,
    "provides": [{"id": "alpha-command-list/1"}],
    "depends_on": [],
    "interfaces": {"cli": "alpha"},
}
SCHEMAS = [
    "command-list-1.schema.json",
    "commands-1.schema.json",
    "error-1.schema.json",
    "error_registry.json",
    "result-1.schema.json",
]
COPIES = [*(f"schemas/nogat/{name}" for name in SCHEMAS), "scripts/nogat_cli.py"]


def _git(directory: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(directory), *args], check=True, capture_output=True, text=True
    ).stdout.strip()


def _repo(directory: Path, files: dict[str, str]) -> Path:
    directory.mkdir(parents=True)
    _git(directory, "init", "-q", "-b", "develop")
    for relative, text in files.items():
        path = directory / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    _git(directory, "add", "-A")
    _git(
        directory,
        *("-c", "user.name=t", "-c", "user.email=t@example.org"),
        *("commit", "-q", "--allow-empty", "-m", "files"),
    )
    return directory


def _missing(entry: dict[str, Any], files: dict[str, str], tmp_path: Path) -> list[str]:
    target = conformance.Target(
        entry, conformance.Tree(_repo(tmp_path / "p", files), "HEAD")
    )
    findings = conformance.check([target], {"projects": [entry]}, only="NC-COPIES")
    assert {f.code for f in findings} <= {"missing_copy"}
    return [f.id for f in findings]


def test_complete_tool_has_no_finding(tmp_path: Path) -> None:
    files = dict.fromkeys(COPIES, "{}")
    assert _missing(TOOL, files, tmp_path) == []


def test_untracked_required_copy_is_missing(tmp_path: Path) -> None:
    files = dict.fromkeys(COPIES[1:], "{}")
    directory = tmp_path / "p"
    assert _missing(TOOL, files, tmp_path) == ["command-list-1.schema.json"]
    # The case drift misses: a file that is not in git does not count.
    (directory / "schemas/nogat/command-list-1.schema.json").write_text("{}")
    target = conformance.Target(TOOL, conformance.Tree(directory, "HEAD"))
    assert [f.id for f in conformance.check([target], {}, only="NC-COPIES")] == [
        "command-list-1.schema.json"
    ]


def test_copies_under_tests_do_not_count(tmp_path: Path) -> None:
    files = dict.fromkeys(COPIES[1:], "{}")
    files["tests/data/command-list-1.schema.json"] = "{}"
    assert _missing(TOOL, files, tmp_path) == ["command-list-1.schema.json"]


def test_computes_only_files_are_required_only_with_computes(tmp_path: Path) -> None:
    files = dict.fromkeys(COPIES, "{}")
    computing = {**TOOL, "computes": True}
    assert _missing(computing, files, tmp_path) == [
        "FORMULAS.md",
        "card-1.schema.json",
        "nogat_formulas.py",
    ]
    files |= {
        "docs/FORMULAS.md": "x",
        "src/alpha/nogat_formulas.py": "x",
        "schemas/nogat/card-1.schema.json": "{}",
    }
    assert _missing(computing, files, tmp_path / "second") == []


def test_tool_on_szkarpawa_takes_schemas_through_it(tmp_path: Path) -> None:
    entry = {
        **TOOL,
        "computes": True,
        "depends_on": [{"project": "Szkarpawa", "via": ["library"]}],
    }
    assert _missing(entry, {"docs/FORMULAS.md": "x"}, tmp_path) == []


def test_a_library_needs_no_agent_schemas(tmp_path: Path) -> None:
    # No CLI, MCP or REST of its own: no catalog, so nothing to validate (DEV §1).
    entry = {
        "name": "Alpha",
        "profiles": ["tool"],
        "interfaces": {"cli": None, "mcp": None, "rest": None, "python": "alpha"},
    }
    assert _missing(entry, {"README.md": "x"}, tmp_path) == []


def test_a_project_with_a_command_line_holds_its_checks(tmp_path: Path) -> None:
    files = dict.fromkeys(COPIES[:-1], "{}")
    assert _missing(TOOL, files, tmp_path) == ["nogat_cli.py"]


def test_gui_requires_tokens(tmp_path: Path) -> None:
    app = {"name": "Beta", "profiles": ["app"], "computes": False}
    assert _missing(app, {"README.md": "x"}, tmp_path) == ["tokens.css"]


# --- sync ----------------------------------------------------------------------------

NOGAT_FILES = {
    "schemas/agent/commands-1.schema.json": '{"c": 1}\n',
    "schemas/agent/command-list-1.schema.json": '{"l": 1}\n',
    "schemas/agent/result-1.schema.json": '{"r": 1}\n',
    "schemas/agent/error-1.schema.json": '{"e": 1}\n',
    "standards/error_registry.json": '{"codes": []}\n',
    "schemas/formula/card-1.schema.json": '{"card": 1}\n',
    "standards/reference/nogat_formulas.py": "UNITS = {}\n",
    "standards/reference/nogat_cli.py": "CHECKS = {}\n",
    "design/tokens.css": "/* Nogat's own header */\n:root { --x: 1; }\n",
}


@pytest.fixture
def nogat(tmp_path: Path) -> Path:
    root = _repo(tmp_path / "Nogat", NOGAT_FILES)
    _git(root, "tag", "std-1.0")
    (root / "design/tokens.css").write_text("changed after the tag\n")
    return root


def _sync(
    nogat: Path, project: Path, entry: dict[str, Any], *, check: bool, computes: bool
) -> list[str]:
    commit = _git(nogat, "rev-parse", "std-1.0")
    paths = sorted(
        str(p.relative_to(project)) for p in project.rglob("*") if p.is_file()
    )
    writes = conformance.plan_sync(
        entry,
        [p for p in paths if not p.startswith(".git/")],
        lambda source: (
            subprocess.run(
                ["git", "-C", str(nogat), "show", f"std-1.0:{source}"],
                check=True,
                capture_output=True,
            ).stdout
        ),
        ref="std-1.0",
        commit=commit,
        computes=computes,
    )
    return conformance.apply_sync(project, writes, check=check)


def test_sync_check_lists_and_writes_nothing(nogat: Path, tmp_path: Path) -> None:
    project = _repo(tmp_path / "Alpha", {"README.md": "x"})
    lines = _sync(nogat, project, {**TOOL, "computes": True}, check=True, computes=True)
    assert all(line.startswith("would write ") for line in lines)
    assert "would write schemas/nogat/README.md (generated)" in lines
    assert not (project / "schemas").exists() and not (project / "src").exists()


def test_sync_writes_tag_bytes_readme_and_is_idempotent(
    nogat: Path, tmp_path: Path
) -> None:
    entry = {**TOOL, "profiles": ["tool", "app"], "computes": True}
    project = _repo(
        tmp_path / "Alpha", {"src/alpha/gui/web/nogat/tokens.css": "/* old */\nold\n"}
    )
    lines = _sync(nogat, project, entry, check=False, computes=True)
    assert all(line.startswith("wrote ") for line in lines)
    for name, source in (
        (
            "schemas/nogat/commands-1.schema.json",
            "schemas/agent/commands-1.schema.json",
        ),
        ("schemas/nogat/error_registry.json", "standards/error_registry.json"),
        ("schemas/nogat/card-1.schema.json", "schemas/formula/card-1.schema.json"),
        ("src/alpha/nogat_formulas.py", "standards/reference/nogat_formulas.py"),
        ("scripts/nogat_cli.py", "standards/reference/nogat_cli.py"),
    ):
        assert (project / name).read_text() == NOGAT_FILES[source]
    tokens = (project / "src/alpha/gui/web/nogat/tokens.css").read_text()
    assert tokens.startswith("/* Copied from Nogat design/tokens.css at std-1.0 ")
    comment, _, body = tokens.partition("*/\n")
    assert "Do not edit here" in comment
    assert body == NOGAT_FILES["design/tokens.css"]  # the tag's, not the tree's
    readme = (project / "schemas/nogat/README.md").read_text()
    assert "Nogat's `std-1.0`" in readme
    assert (
        "| `src/alpha/nogat_formulas.py` | `standards/reference/nogat_formulas.py` |"
        in readme
    )
    again = _sync(nogat, project, entry, check=False, computes=True)
    assert all(line.startswith("unchanged ") for line in again)


def test_sync_no_computes_writes_no_computes_only_copy(
    nogat: Path, tmp_path: Path
) -> None:
    project = _repo(tmp_path / "Alpha", {"README.md": "x"})
    _sync(nogat, project, {**TOOL, "computes": True}, check=False, computes=False)
    assert not (project / "schemas/nogat/card-1.schema.json").exists()
    assert not (project / "src/alpha/nogat_formulas.py").exists()
    assert (project / "schemas/nogat/result-1.schema.json").exists()
    assert "nogat_formulas" not in (project / "schemas/nogat/README.md").read_text()


def test_sync_command_reads_the_latest_tag(
    nogat: Path,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    workspace = tmp_path / "ws"
    project = _repo(workspace / "Kartograf", {"README.md": "x"})
    monkeypatch.setenv("NOGAT_WORKSPACE", str(workspace))
    monkeypatch.setattr(ecosystem, "ROOT", nogat)
    assert ecosystem.main(["sync", "Kartograf", "--no-computes", "--check"]) == 0
    out = capsys.readouterr().out
    assert "would write schemas/nogat/error_registry.json" in out
    assert not (project / "schemas").exists()
    assert ecosystem.main(["sync", "Kartograf", "--no-computes"]) == 0
    assert (project / "schemas/nogat/error_registry.json").read_text() == (
        NOGAT_FILES["standards/error_registry.json"]
    )


def test_sync_refreshes_every_copy_the_project_holds(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    exchange = "schemas/exchange/server-1.schema.json"
    logging = "standards/reference/nogat_logging.py"
    root = _repo(tmp_path / "Nogat", {**NOGAT_FILES, exchange: "1\n", logging: "a\n"})
    _git(root, "tag", "std-1.0")
    (root / exchange).write_text("2\n")
    (root / logging).write_text("b\n")
    _git(root, "-c", "user.name=t", "-c", "user.email=t@e.org", "commit", "-qam", "2")
    copies = "src/alpha/schemas/nogat"
    project = _repo(
        tmp_path / "ws" / "Kartograf",
        {
            f"{copies}/error_registry.json": "old\n",
            f"{copies}/server-1.schema.json": "1\n",
            "src/alpha/nogat_logging.py": "edited here\n",
        },
    )
    monkeypatch.setenv("NOGAT_WORKSPACE", str(tmp_path / "ws"))
    monkeypatch.setattr(ecosystem, "ROOT", root)
    sync = ["sync", "Kartograf", "--no-computes", "--ref", "develop"]
    assert ecosystem.main([*sync, "--check"]) == 0
    out = capsys.readouterr().out
    assert f"would write {copies}/server-1.schema.json ({exchange})" in out
    assert f"left src/alpha/nogat_logging.py: no version of Nogat's {logging}" in out
    assert (project / copies / "server-1.schema.json").read_text() == "1\n"
    assert ecosystem.main(sync) == 0
    assert (project / copies / "server-1.schema.json").read_text() == "2\n"
    assert (project / "src/alpha/nogat_logging.py").read_text() == "edited here\n"
    readme = (project / copies / "README.md").read_text()
    assert f"| `{copies}/server-1.schema.json` | `{exchange}` | `" in readme
    assert not (project / "schemas/nogat/README.md").exists()
    capsys.readouterr()
    assert ecosystem.main([*sync, "--check"]) == 0
    assert "would write" not in capsys.readouterr().out


def test_a_fresh_sync_leaves_every_kind_of_copy_current(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    held = {
        "schemas/exchange/server-1.schema.json": "server-1.schema.json",
        "schemas/log/record-1.schema.json": "record-1.schema.json",
        "standards/reference/nogat_logging.py": "nogat_logging.py",
        "standards/reference/nogat_interface.py": "nogat_interface.py",
        "design/marks/obserwator.svg": "web/obserwator.svg",
        "design/kit/nogat-api-docs.html": "api/nogat-api-docs.html",
        "design/social/obserwator/og-image.png": "web/og-image.png",
    }
    sources = {**NOGAT_FILES, **dict.fromkeys(held, "/* its own */\n1\n")}
    root = _repo(tmp_path / "Nogat", sources)
    project = _repo(
        tmp_path / "ws" / "Obserwator",
        {**{path: sources[s] for s, path in held.items()}, "tokens.css": "old\n"},
    )
    for source in sources:
        with (root / source).open("a") as file:
            file.write("2\n")
    _git(root, "-c", "user.name=t", "-c", "user.email=t@e.org", "commit", "-qam", "2")
    monkeypatch.setenv("NOGAT_WORKSPACE", str(tmp_path / "ws"))
    monkeypatch.setattr(ecosystem, "ROOT", root)
    assert ecosystem.main(["sync", "Obserwator", "--ref", "develop"]) == 0
    capsys.readouterr()
    _git(project, "add", "-A")
    entry = ecosystem._project(ecosystem.load(), "Obserwator")
    rows = ecosystem.copy_rows({"projects": [entry]}, root)
    assert {source for _, _, source, _ in rows} == set(sources)
    assert {state for *_, state in rows} == {"current"}


@pytest.mark.parametrize(
    ("version", "exit_code", "state"),
    [
        ("1.0", 2, "current (standard 1.0)"),
        ("1.0", 3, "behind"),
        ("1.1", 4, "modified"),
    ],
)
def test_a_registry_copy_of_another_standard_is_stale_only_when_an_error_changed(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    version: str,
    exit_code: int,
    state: str,
) -> None:
    def text(version: str, exit_code: int) -> str:
        errors = [{"code": "validation_error", "exit_code": exit_code}]
        return json.dumps({"standard_version": version, "errors": errors})

    source = "standards/error_registry.json"
    root = _repo(tmp_path / "Nogat", {source: text("1.0", 3)})
    for later in (text("1.0", 2), text("1.1", 2)):
        (root / source).write_text(later)
        _git(
            root, "-c", "user.name=t", "-c", "user.email=t@e.org", "commit", "-qam", "n"
        )
    _repo(
        tmp_path / "ws" / "Obserwator",
        {"schemas/error_registry.json": text(version, exit_code)},
    )
    monkeypatch.setenv("NOGAT_WORKSPACE", str(tmp_path / "ws"))
    entry = ecosystem._project(ecosystem.load(), "Obserwator")
    ((*_, found),) = ecosystem.copy_rows({"projects": [entry]}, root)
    assert found.startswith(state)
