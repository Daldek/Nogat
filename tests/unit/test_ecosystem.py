"""Unit tests of scripts/ecosystem.py: parsing, range checks, pins, tags, routes."""

from __future__ import annotations

import copy
import subprocess
from pathlib import Path
from typing import Any

import ecosystem
import pytest
from packaging.requirements import Requirement
from packaging.specifiers import SpecifierSet


@pytest.mark.parametrize(
    "ranges",
    [
        ("<3", ">2.5"),
        (">1.0", "<1.1"),
        ("<2", ">1,!=1.5"),
        (">=2.1,<3", ">=2.0.2"),
        ("==1.4.*", ">1.4.9"),
        ("~=2.2", "<2.3"),
        ("!=1.0", "!=2.0"),
    ],
)
def test_range_conflicts_overlapping_ranges_agree(ranges: tuple[str, str]) -> None:
    specs = {f"P{i}": SpecifierSet(r) for i, r in enumerate(ranges)}
    assert ecosystem.range_conflicts(specs) is None


@pytest.mark.parametrize(
    "ranges",
    [
        ("<2", ">=2"),
        (">=1.5,<2", "<1.5"),
        ("==1.4.*", ">=1.5"),
        ("==2.0", "!=2.0"),
    ],
)
def test_range_conflicts_disjoint_ranges_reported(ranges: tuple[str, str]) -> None:
    specs = {f"P{i}": SpecifierSet(r) for i, r in enumerate(ranges)}
    why = ecosystem.range_conflicts(specs)
    assert why is not None
    assert why.startswith("no version satisfies")


@pytest.mark.parametrize(
    ("line", "expected"),
    [
        (
            "kartograf @ git+https://github.com/Daldek/Kartograf.git@release/0.8",
            ("branch", "release/0.8"),
        ),
        (
            "kartograf @ git+https://github.com/Daldek/Kartograf.git@feature/x#egg=k",
            ("branch", "feature/x"),
        ),
        (
            "kartograf @ git+https://github.com/Daldek/Kartograf.git@v0.7.2",
            ("tag", "v0.7.2"),
        ),
        (
            "kartograf @ git+https://github.com/Daldek/Kartograf.git"
            "@8e9bcbb0123456789abcdef0123456789abcdef0",
            ("commit", "8e9bcbb0123456789abcdef0123456789abcdef0"),
        ),
        (
            "kartograf @ git+ssh://git@github.com/Daldek/Kartograf.git",
            ("none", ""),
        ),
        ("kartograf @ file:///src/kartograf", ("path", "file:///src/kartograf")),
        ("kartograf>=0.8.0,<0.9", ("range", "<0.9,>=0.8.0")),
        ("kartograf", ("none", "")),
    ],
)
def test_pin_classifies_requirement(line: str, expected: tuple[str, str]) -> None:
    assert ecosystem._pin(Requirement(line)) == expected


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        (
            {"git": "https://github.com/Daldek/Kartograf.git", "rev": "26ee4592" * 5},
            ("commit", "26ee4592" * 5),
        ),
        (
            {"git": "https://github.com/Daldek/Kartograf.git", "tag": "v0.8.0"},
            ("tag", "v0.8.0"),
        ),
        (
            {"git": "https://github.com/Daldek/Kartograf.git", "branch": "develop"},
            ("branch", "develop"),
        ),
        ({"git": "https://github.com/Daldek/Kartograf.git"}, ("none", "")),
        ({"path": "../Kartograf", "editable": True}, ("path", "../Kartograf")),
        ({"index": "pytorch"}, None),
        ({"workspace": True}, None),
    ],
)
def test_source_pin_classifies_uv_source(
    source: dict[str, object], expected: tuple[str, str] | None
) -> None:
    assert ecosystem._source_pin(source) == expected


def test_requirement_lines_reads_requirements_like_pip(tmp_path: Path) -> None:
    (tmp_path / "base.txt").write_text("numpy>=1.26  # arrays\n", encoding="utf-8")
    (tmp_path / "requirements.txt").write_text(
        "# runtime\n"
        "-r base.txt\n"
        "--index-url https://example.org/simple\n"
        "-e .\n"
        "fastapi==0.1 \\\n"
        "    --hash=sha256:abc \\\n"
        "    --hash=sha256:def\n"
        "pydantic>=2.5 ; python_version >= '3.12'\n",
        encoding="utf-8",
    )
    lines = ecosystem._requirement_lines(tmp_path / "requirements.txt")
    assert lines == [
        "numpy>=1.26",
        "fastapi==0.1",
        "pydantic>=2.5 ; python_version >= '3.12'",
    ]


def test_requirement_lines_include_cycle_terminates(tmp_path: Path) -> None:
    (tmp_path / "a.txt").write_text("-r b.txt\nalpha\n", encoding="utf-8")
    (tmp_path / "b.txt").write_text("-r a.txt\nbeta\n", encoding="utf-8")
    assert ecosystem._requirement_lines(tmp_path / "a.txt") == ["beta", "alpha"]


def test_requirement_lines_reads_pyproject_sections(tmp_path: Path) -> None:
    (tmp_path / "pyproject.toml").write_text(
        "[project]\n"
        'dependencies = ["httpx>=0.27"]\n'
        "[project.optional-dependencies]\n"
        'mcp = ["mcp>=1.0"]\n'
        "[dependency-groups]\n"
        'dev = ["pytest>=8", {include-group = "lint"}]\n'
        'lint = ["ruff"]\n',
        encoding="utf-8",
    )
    lines = ecosystem._requirement_lines(tmp_path / "pyproject.toml")
    assert lines == ["httpx>=0.27", "mcp>=1.0", "pytest>=8", "ruff"]


@pytest.mark.parametrize(
    ("name", "text", "fragment"),
    [
        ("pyproject.toml", "[project\n", "not valid TOML"),
        ("requirements.txt", None, "cannot read"),
    ],
)
def test_requirement_lines_bad_manifest_raises_registry_error(
    tmp_path: Path, name: str, text: str | None, fragment: str
) -> None:
    path = tmp_path / name
    if text is not None:
        path.write_text(text, encoding="utf-8")
    with pytest.raises(ecosystem.RegistryError, match=fragment):
        ecosystem._requirement_lines(path)


def _git_repo_with_tags(path: Path, tags: list[str]) -> Path:
    env = {
        "GIT_AUTHOR_NAME": "t",
        "GIT_AUTHOR_EMAIL": "t@example.org",
        "GIT_COMMITTER_NAME": "t",
        "GIT_COMMITTER_EMAIL": "t@example.org",
        "PATH": "/usr/bin:/bin",
    }
    subprocess.run(["git", "init", "-q", str(path)], check=True, env=env)
    subprocess.run(
        ["git", "-C", str(path), "commit", "-q", "--allow-empty", "-m", "x"],
        check=True,
        env=env,
    )
    for tag in tags:
        subprocess.run(["git", "-C", str(path), "tag", tag], check=True, env=env)
    return path


@pytest.mark.parametrize(
    ("tags", "latest"),
    [
        (["v1.0.0", "v1.0.0-rc1", "v0.9.0"], "v1.0.0"),
        (["v1.0.0", "v1.1.0rc1"], "v1.0.0"),
        (["v0.2.0rc1", "v0.1.0rc1"], "v0.2.0rc1"),
        (["v0.10.0", "v0.9.0", "vnext"], "v0.10.0"),
        ([], None),
    ],
)
def test_latest_tag_prefers_newest_final_release(
    tmp_path: Path, tags: list[str], latest: str | None
) -> None:
    assert ecosystem._latest_tag(_git_repo_with_tags(tmp_path / "r", tags)) == latest


def test_latest_tag_outside_git_is_none(tmp_path: Path) -> None:
    assert ecosystem._latest_tag(tmp_path) is None


@pytest.mark.parametrize(
    ("kind", "value", "latest", "state"),
    [
        ("tag", "v0.7.0", "v0.7.2", "behind"),
        ("tag", "v0.7.2", "v0.7.2", "current"),
        ("tag", "v0.8.0", "v0.7.2", "ahead"),
        ("range", ">=0.8.0,<0.9", "v0.7.2", "range excludes latest"),
        ("range", ">=0.7", "v0.7.2", "range ok"),
        ("tag", "vnext", "v0.7.2", "not comparable"),
        ("commit", "8e9bcbb", "v0.7.2", "commit pin"),
    ],
)
def test_state_compares_pin_with_latest(
    kind: str, value: str, latest: str, state: str
) -> None:
    assert ecosystem._state(kind, value, latest) == state


def _kartograf_with_route(route: dict[str, Any]) -> tuple[dict[str, Any], str]:
    """Return the registry with `route` added to Kartograf, and the route's path."""
    registry = copy.deepcopy(ecosystem.load())
    position = next(
        i for i, p in enumerate(registry["projects"]) if p["name"] == "Kartograf"
    )
    routes = registry["projects"][position]["routes"]
    routes.append(route)
    return registry, f"projects/{position}/routes/{len(routes) - 1}"


@pytest.mark.parametrize(
    "route",
    [
        {"task": "Look up a sheet"},
        {"command": "kartograf sheet find"},
        {"task": "", "command": "kartograf sheet find"},
        {"task": "t" * 101, "command": "kartograf sheet find"},
        {"task": "Pipe in the command", "command": "kartograf sheet find | wc"},
        {"task": "Backtick in the command", "command": "kartograf `sheet find`"},
        {"task": "Unknown key", "command": "kartograf sheet find", "note": "no"},
    ],
)
def test_validate_rejects_a_malformed_route(route: dict[str, Any]) -> None:
    registry, path = _kartograf_with_route(route)
    problems = ecosystem.validate(registry)
    assert problems
    assert all(problem.startswith(path) for problem in problems)


def test_validate_reports_a_route_its_project_cannot_run() -> None:
    registry, _ = _kartograf_with_route(
        {"task": "Look up a sheet", "command": "obserwator sheet find"}
    )
    problems = ecosystem.validate(registry)
    assert any("Kartograf: route 'obserwator sheet find'" in p for p in problems)


@pytest.mark.parametrize("gui", [None, "", 8070])
def test_validate_rejects_a_gui_interface_that_names_no_command(gui: object) -> None:
    registry = copy.deepcopy(ecosystem.load())
    position = next(
        i for i, p in enumerate(registry["projects"]) if p["name"] == "Kartograf"
    )
    registry["projects"][position]["interfaces"]["gui"] = gui
    problems = ecosystem.validate(registry)
    assert problems
    assert all(p.startswith(f"projects/{position}/interfaces/gui") for p in problems)


def _registry_with(name: str) -> tuple[dict[str, Any], dict[str, Any]]:
    registry = copy.deepcopy(ecosystem.load())
    return registry, next(p for p in registry["projects"] if p["name"] == name)


def test_validate_refuses_a_qgis_folder_outside_a_plugin() -> None:
    registry, kartograf = _registry_with("Kartograf")
    kartograf["distribution"]["qgis"] = "kartograf"
    problems = ecosystem.validate(registry)
    assert problems == [
        "Kartograf: distribution.qgis is given by a plugin and only by one (DEV §1)"
    ]


def test_validate_refuses_a_plugin_without_its_qgis_folder() -> None:
    registry, goniec = _registry_with("Goniec")
    del goniec["distribution"]["qgis"]
    problems = ecosystem.validate(registry)
    assert problems == [
        "Goniec: distribution.qgis is given by a plugin and only by one (DEV §1)"
    ]


def test_validate_refuses_a_collection_id_two_projects_list() -> None:
    registry, hydrograf = _registry_with("Hydrograf")
    hydrograf["interfaces"]["ogcapi"] = ["hydrograf-streams", "stations-imgw"]
    assert ecosystem.validate(registry) == [
        "Hydrograf: OGC API collection 'stations-imgw' already served by "
        "Obserwator (AGI-6.9)"
    ]


def test_validate_asks_each_source_for_a_provider_and_each_provider_for_a_source() -> (
    None
):
    registry = copy.deepcopy(ecosystem.load())
    soil = next(s for s in registry["data_sources"] if s["id"] == "soilgrids")
    soil["provider"] = "soilgrids"
    registry["providers"].append(registry["providers"][0])
    assert ecosystem.validate(registry) == [
        "providers: 'gugik' is listed twice",
        "data source 'soilgrids': unknown provider 'soilgrids' (HUB-2.7)",
        "provider 'isric' has no data source (HUB-2.7)",
    ]


def test_validate_refuses_two_servers_on_one_port() -> None:
    registry, statystyk = _registry_with("Statystyk")
    statystyk["interfaces"]["ports"] = {"server": 8070}
    assert ecosystem.validate(registry) == [
        "Statystyk (server): port 8070 is already registered by "
        "Hydrolog (server) (HUB-2.10)"
    ]
    statystyk["interfaces"]["ports"] = {"server": 8071, "gui": 8071}
    assert ecosystem.validate(registry) == [
        "Statystyk (gui): port 8071 is already registered by "
        "Statystyk (server) (HUB-2.10)"
    ]


def test_validate_asks_a_server_for_its_port() -> None:
    registry, statystyk = _registry_with("Statystyk")
    del statystyk["interfaces"]["ports"]
    assert ecosystem.validate(registry) == [
        "Statystyk: its server has no registered port (HUB-2.10)"
    ]


def test_validate_refuses_a_public_project_on_a_private_one() -> None:
    registry, goniec = _registry_with("Goniec")
    latarnik = next(p for p in registry["projects"] if p["name"] == "Latarnik")
    latarnik["provides"] = [{"id": "front", "kind": "service", "summary": "A front."}]
    goniec["depends_on"].append(
        {
            "project": "Latarnik",
            "kind": "runtime",
            "status": "planned",
            "via": ["rest"],
            "exchange": ["front"],
        }
    )
    assert ecosystem.validate(registry) == [
        "Goniec: a public project depends on the private Latarnik (DEV §1)"
    ]


def test_validate_refuses_a_circle_of_packages_only() -> None:
    # Obserwator runs Hydrolog, which reads Obserwator's files: no circle.
    registry, obserwator = _registry_with("Obserwator")
    assert ecosystem.validate(registry) == []
    hydrolog = next(p for p in registry["projects"] if p["name"] == "Hydrolog")
    for project, producer in ((obserwator, "Hydrolog"), (hydrolog, "Obserwator")):
        edge = next(d for d in project["depends_on"] if d["project"] == producer)
        edge["via"] = ["library"]
    (problem,) = ecosystem.validate(registry)
    assert problem.startswith("package dependencies form a circle: ")


def test_validate_refuses_routes_of_a_private_project() -> None:
    registry, latarnik = _registry_with("Latarnik")
    latarnik["routes"] = [{"task": "Ask the front", "command": "GET /api/v1/server"}]
    assert ecosystem.validate(registry) == [
        "Latarnik: a private project has no routes (HUB-2.9)"
    ]


def test_a_release_set_refuses_a_private_member(tmp_path: Path) -> None:
    registry = ecosystem.load()
    with pytest.raises(ecosystem.Failure, match="Latarnik is private"):
        ecosystem.bump(registry, tmp_path, "Latarnik", None)
    (tmp_path / "members.toml").write_text(
        f'[Latarnik]\ncommit = "{"a" * 40}"\n', encoding="utf-8"
    )
    with pytest.raises(ecosystem.RegistryError, match="Latarnik: a private project"):
        ecosystem.members(registry, tmp_path)


@pytest.mark.parametrize(
    ("name", "problem"),
    [
        ("Hydrolab", "outside_consumers: unknown project 'Hydrolab'"),
        ("Goniec", "outside_consumers: Goniec has no python_manifests (HUB-4.9)"),
    ],
)
def test_validate_refuses_an_outside_consumer_set_check_cannot_read(
    name: str, problem: str
) -> None:
    registry = copy.deepcopy(ecosystem.load())
    registry["outside_consumers"].append(name)
    assert ecosystem.validate(registry) == [problem]


@pytest.mark.parametrize(
    ("data", "kept"),
    [
        (b"/* Copied from Nogat x.\n   y. */\n:root {}\n", b":root {}\n"),
        (b"/* Copied from Nogat x. */\r\n:root {}\r\n", b":root {}\r\n"),
        (b"/* Copied from Nogat x. */:root {}", b":root {}"),
        # Only a leading comment naming Nogat is the copy's header.
        (b"/* Our tokens. */\n:root {}\n", b"/* Our tokens. */\n:root {}\n"),
        (b"\n/* Copied from Nogat x. */\n", b"\n/* Copied from Nogat x. */\n"),
        (b"/* a */ /* Copied from Nogat */\n", b"/* a */ /* Copied from Nogat */\n"),
        (
            b"/* Copied from Nogat, never closed\n",
            b"/* Copied from Nogat, never closed\n",
        ),
    ],
)
def test_without_copy_header_drops_only_the_leading_nogat_comment(
    data: bytes, kept: bytes
) -> None:
    assert ecosystem.without_copy_header(data) == kept
