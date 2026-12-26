"""Registry commands against a throwaway workspace of checkouts."""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
from pathlib import Path
from typing import Any

import ecosystem
import guide
import pytest


def _project(name: str, **fields: Any) -> dict[str, Any]:
    entry: dict[str, Any] = {
        "name": name,
        "summary": f"{name} test project.",
        "profiles": ["tool"],
        "status": "active",
        "repo": f"https://github.com/Daldek/{name}",
        "visibility": "public",
        "distribution": {"pypi": None, "import_name": name.lower()},
        "interfaces": {"cli": None, "mcp": None, "rest": None, "python": None},
        "data_sources": [],
        "provides": [],
        "depends_on": [],
    }
    entry.update(fields)
    return entry


def _dep(project: str) -> dict[str, Any]:
    return {
        "project": project,
        "kind": "runtime",
        "status": "active",
        "via": ["library"],
        "exchange": [],
    }


@pytest.fixture
def workspace(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setenv("NOGAT_WORKSPACE", str(tmp_path))
    return tmp_path


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def test_drift_reports_each_consumer_state(
    workspace: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    _write(
        workspace / "App" / "pyproject.toml",
        "[project]\ndependencies = ["
        '"producer @ git+https://github.com/Daldek/Producer.git@release/0.8"]\n',
    )
    _write(
        workspace / "Web" / "backend" / "pyproject.toml",
        '[project]\ndependencies = ["producer>=0.8.0.dev0,<0.9"]\n'
        "[tool.uv.sources]\nproducer = { git = "
        '"https://github.com/Daldek/Producer.git", '
        'rev = "26ee45924b719b4f357ab02c88cda58aa806843f" }\n',
    )
    _write(workspace / "Broken" / "pyproject.toml", "[project\n")
    (workspace / "Bare").mkdir()
    (workspace / "Producer").mkdir()
    registry = {
        "projects": [
            _project("Producer"),
            _project(
                "App",
                python_manifests=["pyproject.toml"],
                depends_on=[_dep("Producer")],
            ),
            _project(
                "Web",
                python_manifests=["backend/pyproject.toml"],
                depends_on=[_dep("Producer")],
            ),
            _project(
                "Broken",
                python_manifests=["pyproject.toml"],
                depends_on=[_dep("Producer")],
            ),
            _project("Bare", depends_on=[_dep("Producer")]),
            _project("Absent", depends_on=[_dep("Producer")]),
        ]
    }
    assert ecosystem.report_drift(registry) == 0
    pins, copies = capsys.readouterr().out.split("\n\n")
    rows = {line.split()[0]: line for line in pins.splitlines()[1:]}
    assert "branch release/0.8" in rows["App"]
    assert "branch pin" in rows["App"]
    assert "commit 26ee459 (backend/pyproject.toml, tool.uv.sources)" in rows["Web"]
    assert rows["Web"].endswith("commit pin")
    assert "unreadable" in rows["Broken"]
    assert "not valid TOML" in rows["Broken"]
    assert rows["Bare"].endswith("no manifest")
    assert rows["Absent"].endswith("no checkout")
    # None of the checkouts is a git repository: reference modules without
    # a consumer copy are shown separately, not misattributed to a project.
    assert copies.split()[:4] == ["project", "copy", "source", "state"]
    project_rows = [
        line for line in copies.splitlines()[1:] if not line.endswith("not copied")
    ]
    assert [line.split()[0] for line in project_rows] == [
        "Producer",
        "App",
        "Web",
        "Broken",
        "Bare",
        "Absent",
    ]
    assert all(line.endswith("no checkout") for line in project_rows)


def test_renamed_project_is_read_from_its_repository_directory(
    workspace: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    # The registry name changed, the repository and its checkout did not
    # (ECO-057); the consumer still requires the old distribution name.
    _write(
        workspace / "OldTools" / "pyproject.toml",
        '[project]\ndependencies = ["pandas>=2"]\n',
    )
    _write(
        workspace / "App" / "pyproject.toml",
        '[project]\ndependencies = ["oldtools>=3.0.0.dev0,<4", "pandas>=2.1"]\n'
        "[tool.uv.sources]\noldtools = { git = "
        '"https://github.com/Daldek/OldTools.git", '
        'rev = "71bae778a6573019a0b8da6498b4429f0e03ddfb" }\n',
    )
    registry = {
        "projects": [
            _project(
                "Renamed",
                repo="https://github.com/Daldek/OldTools",
                distribution={"pypi": "renamed", "import_name": "renamed"},
                python_manifests=["pyproject.toml"],
            ),
            _project(
                "App",
                python_manifests=["pyproject.toml"],
                depends_on=[_dep("Renamed")],
            ),
        ]
    }
    assert ecosystem.report_drift(registry) == 0
    pins = capsys.readouterr().out.split("\n\n")[0]
    rows = {line.split()[0]: line for line in pins.splitlines()[1:]}
    assert rows["App"].split()[1] == "Renamed"
    assert "commit 71bae77 (pyproject.toml, tool.uv.sources)" in rows["App"]

    specs, notes = ecosystem.declared(registry)
    assert notes == []
    assert set(specs) == {"pandas"}
    assert set(specs["pandas"]) == {"Renamed", "App"}


def test_deps_flags_only_real_conflicts(
    workspace: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    _write(
        workspace / "A" / "pyproject.toml",
        '[project]\ndependencies = ["numpy<3", "shapely<2"]\n',
    )
    _write(workspace / "B" / "requirements.txt", "numpy>2.5\nshapely>=2.0.2\n")
    registry = {
        "projects": [
            _project("A", python_manifests=["pyproject.toml"]),
            _project("B", python_manifests=["requirements.txt"]),
        ]
    }
    with pytest.raises(ecosystem.Failure) as raised:
        ecosystem.report_deps(registry, with_installed=False)
    assert raised.value.code == "conflict"
    assert raised.value.details["packages"] == ["shapely"]
    out = capsys.readouterr().out
    numpy = next(line for line in out.splitlines() if "numpy" in line)
    shapely = next(line for line in out.splitlines() if "shapely" in line)
    assert "CONFLICT" not in numpy
    assert "CONFLICT" in shapely


def test_deps_notes_unreadable_manifest(
    workspace: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    _write(workspace / "A" / "pyproject.toml", "[project\n")
    registry = {"projects": [_project("A", python_manifests=["pyproject.toml"])]}
    assert ecosystem.report_deps(registry, with_installed=False) == 0
    assert "not valid TOML" in capsys.readouterr().err


def _error(err: str) -> dict[str, Any]:
    document: dict[str, Any] = json.loads(err.strip().splitlines()[-1])
    assert document["schema"] == "nogat-error/1"
    return document


@pytest.mark.parametrize(
    ("content", "message", "code", "exit_code"),
    [
        (None, "ecosystem.yaml: cannot read", "not_found", 3),
        ("projects: [\n", "ecosystem.yaml: not valid YAML", "data_error", 7),
        ("- a\n", "ecosystem.yaml: top level must be a mapping", "data_error", 7),
        ("schema: nogat-ecosystem/1\n", "ecosystem.yaml has", "data_error", 7),
    ],
)
def test_main_bad_registry_error_document(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    content: str | None,
    message: str,
    code: str,
    exit_code: int,
) -> None:
    registry = tmp_path / "ecosystem.yaml"
    if content is not None:
        registry.write_text(content, encoding="utf-8")
    monkeypatch.setattr(ecosystem, "REGISTRY", registry)
    assert ecosystem.main(["validate"]) == exit_code
    err = capsys.readouterr().err
    assert "Traceback" not in err
    document = _error(err)
    assert document["code"] == code
    assert document["exit_code"] == exit_code
    assert document["command"] == "ecosystem validate"
    assert message in document["message"]


def test_main_usage_error_is_validation_error(
    capsys: pytest.CaptureFixture[str],
) -> None:
    assert ecosystem.main(["map", "--chek"]) == 2
    document = _error(capsys.readouterr().err)
    assert document["code"] == "validation_error"
    assert document["hint"] == "run: uv run scripts/ecosystem.py --help"


def test_main_defect_is_internal_error(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def broken(registry: dict[str, Any]) -> list[str]:
        raise KeyError("projects")

    monkeypatch.setattr(ecosystem, "validate", broken)
    assert ecosystem.main(["validate"]) == 1
    assert _error(capsys.readouterr().err)["code"] == "internal_error"


def test_validate_missing_topic_header_reported(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    standards = tmp_path / "standards"
    standards.mkdir()
    for path in ecosystem.STANDARDS.glob("*.md"):
        (standards / path.name).write_text(path.read_text(encoding="utf-8"))
    (standards / "error_registry.json").write_text(
        (ecosystem.STANDARDS / "error_registry.json").read_text(encoding="utf-8")
    )
    topic = standards / "AGENT_INTERFACE.md"
    lines = topic.read_text(encoding="utf-8").splitlines(keepends=True)
    topic.write_text("".join(line for line in lines if "Part of standard" not in line))
    monkeypatch.setattr(ecosystem, "STANDARDS", standards)
    problems = ecosystem.validate(ecosystem.load())
    assert problems == ["standards/AGENT_INTERFACE.md: no 'Part of standard X.Y' line"]


def test_map_check_detects_stale_map(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    stale = tmp_path / "ECOSYSTEM_MAP.md"
    stale.write_text("# old\n", encoding="utf-8")
    monkeypatch.setattr(ecosystem, "MAP", stale)
    monkeypatch.setattr(ecosystem, "ROOT", tmp_path)
    assert ecosystem.main(["map", "--check"]) == 4
    assert _error(capsys.readouterr().err)["details"]["reason"] == (
        "stale_generated_file"
    )
    assert ecosystem.main(["map"]) == 0
    assert ecosystem.main(["map", "--check"]) == 0
    assert "is up to date" in capsys.readouterr().out


@pytest.mark.parametrize("content", [None, "# old\n"])
def test_agents_check_detects_a_missing_or_stale_file(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    content: str | None,
) -> None:
    target = tmp_path / "AGENTS.md"
    if content is not None:
        target.write_text(content, encoding="utf-8")
    monkeypatch.setattr(ecosystem, "AGENTS", target)
    monkeypatch.setattr(ecosystem, "ROOT", tmp_path)
    assert ecosystem.main(["agents", "--check"]) == 4
    document = _error(capsys.readouterr().err)
    assert document["details"]["reason"] == "stale_generated_file"
    assert document["hint"] == "run: uv run scripts/ecosystem.py agents"
    assert ecosystem.main(["agents"]) == 0
    assert ecosystem.main(["agents", "--check"]) == 0
    assert "is up to date" in capsys.readouterr().out
    assert target.read_text(encoding="utf-8") == guide.render(ecosystem.load())


SET = "26ee45924b719b4f357ab02c88cda58aa806843f"
OLD = "8cd6844c493d27e6a8792c29dfc64528d68a2998"
GIT_ENV = {
    **os.environ,
    "GIT_AUTHOR_NAME": "t",
    "GIT_AUTHOR_EMAIL": "t@example.org",
    "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@example.org",
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_NOSYSTEM": "1",
}


def _git(repo: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        text=True,
        env=GIT_ENV,
    )
    return done.stdout.strip()


def _commit(seed: Path, files: dict[str, str], branch: str) -> str:
    """Commit `files` in the seed repository and push them to its origin."""
    for name, text in files.items():
        _write(seed / name, text)
    _git(seed, "add", "-A")
    _git(seed, "commit", "-q", "--allow-empty", "-m", "x")
    _git(seed, "push", "-q", "origin", f"HEAD:{branch}")
    return _git(seed, "rev-parse", "HEAD")


def _published(
    workspace: Path, name: str, files: dict[str, str], branch: str = "develop"
) -> Path:
    """Return the seed of `name`: its files are on origin's `branch`, cloned."""
    origin = workspace / "_origins" / f"{name}.git"
    seed = workspace / "_seeds" / name
    _git(workspace, "init", "-q", "--bare", str(origin))
    _git(workspace, "init", "-q", "-b", branch, str(seed))
    _git(seed, "remote", "add", "origin", str(origin))
    _commit(seed, files, branch)
    _git(workspace, "clone", "-q", "-b", branch, str(origin), name)
    return seed


def _set(tmp_path: Path, commits: dict[str, str]) -> Path:
    directory = tmp_path / "release-sets" / "candidate-1"
    _write(directory / "members.toml", ecosystem.render_members(directory, commits))
    return directory


def _pyproject(*requirements: str, sources: str = "") -> dict[str, str]:
    listed = ", ".join(f'"{r}"' for r in requirements)
    text = f'[project]\nname = "x"\ndependencies = [{listed}]\n'
    if sources:
        text += f"[tool.uv.sources]\n{sources}\n"
    return {"pyproject.toml": text}


def _rows(out: str) -> set[tuple[str, str, str]]:
    """(consumer, producer, state) of each row `set check` printed."""
    cells = [re.split(r"\s{2,}", line) for line in out.splitlines()[2:]]
    return {(c[0], c[1], c[-1]) for c in cells}


def test_set_check_compares_both_pin_forms_at_the_integration_ref(
    workspace: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    url = "https://github.com/Daldek/Producer"
    _published(workspace, "Pep", _pyproject(f"producer @ git+{url}@{SET[:7]}"))
    _published(
        workspace,
        "Uv",
        _pyproject(
            "producer>=0.1",
            sources=f'producer = {{ git = "{url}.git", rev = "{OLD}" }}',
        ),
        branch="feature/x",
    )
    # The working tree differs from what the integration ref holds.
    _write(
        workspace / "Uv" / "pyproject.toml",
        _pyproject(f"producer @ git+{url}@{SET}")["pyproject.toml"],
    )
    _published(workspace, "Ranged", _pyproject("producer>=0.1"))
    _published(workspace, "Silent", _pyproject("numpy>=1.26"))
    _published(workspace, "Later", _pyproject(f"producer @ git+{url}@{OLD}"))
    consumers: dict[str, dict[str, Any]] = {
        "Pep": {},
        "Uv": {"branch": "feature/x"},
        "Ranged": {},
        "Silent": {},
        "Later": {},
    }
    registry = {
        "projects": [
            _project("Producer"),
            *(
                _project(
                    name,
                    python_manifests=["pyproject.toml"],
                    depends_on=[] if name == "Later" else [_dep("Producer")],
                    **fields,
                )
                for name, fields in consumers.items()
            ),
        ]
    }
    directory = _set(workspace, {"Producer": SET})
    with pytest.raises(ecosystem.Failure) as caught:
        ecosystem.check_set(registry, directory)
    assert caught.value.code == "conflict"
    assert caught.value.details["consumers"] == ["Later", "Ranged", "Uv"]
    assert _rows(capsys.readouterr().out) == {
        ("Pep", "Producer", "ok"),
        ("Uv", "Producer", "differs"),
        ("Ranged", "Producer", "not a commit pin"),
        ("Silent", "Producer", "not declared"),
        ("Later", "Producer", "differs"),
    }

    registry["projects"] = [
        p for p in registry["projects"] if p["name"] in ("Producer", "Pep", "Silent")
    ]
    assert ecosystem.check_set(registry, directory) == 0


def test_a_program_call_and_the_files_read_back_ask_for_no_pin(
    workspace: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    # Data runs Compute, which reads Data's files (HUB-2.6): both are members,
    # and neither manifest names the other.
    call = {**_dep("Compute"), "kind": "optional", "via": ["cli", "file"]}
    read = {**_dep("Data"), "kind": "data", "via": ["file"]}
    for name in ("Data", "Compute"):
        _published(workspace, name, _pyproject("numpy>=1.26"))
    registry = {
        "projects": [
            _project("Data", python_manifests=["pyproject.toml"], depends_on=[call]),
            _project("Compute", python_manifests=["pyproject.toml"], depends_on=[read]),
        ]
    }
    directory = _set(workspace, {"Data": SET, "Compute": OLD})
    assert ecosystem.check_set(registry, directory) == 0
    assert _rows(capsys.readouterr().out) == set()
    assert ecosystem.pin_rows(registry) == []


def test_set_check_reports_a_consumer_it_cannot_read(
    workspace: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    _published(workspace, "Pep", _pyproject("numpy"), branch="main")
    registry = {
        "projects": [
            _project("Producer"),
            _project("Pep", python_manifests=["pyproject.toml"]),
            _project("Gone", python_manifests=["pyproject.toml"]),
        ]
    }
    with pytest.raises(ecosystem.Failure) as caught:
        ecosystem.check_set(registry, _set(workspace, {"Producer": SET}))
    assert caught.value.code == "not_found"
    assert caught.value.details["consumers"] == ["Gone", "Pep"]
    assert "origin/develop" in capsys.readouterr().out


def test_set_apply_rewrites_both_forms_and_nothing_else(tmp_path: Path) -> None:
    pyproject = (
        "[project]\n"
        'name = "app"\n'
        "dependencies = [\n"
        '    "producer @ git+https://github.com/Daldek/Producer@v0.1.0",  # tag\n'
        '    "stranger @ git+https://github.com/Daldek/Stranger@1234567",\n'
        '    "numpy>=1.26",\n'
        "]\n"
        "[project.optional-dependencies]\n"
        "store = [\"other[store]>=1 ; python_version >= '3.12'\"]\n"
        "[tool.uv.sources]\n"
        f"other = {{ git = \"https://github.com/Daldek/Other.git\", rev = '{OLD}' }}\n"
    )
    requirements = (
        "producer @ git+https://github.com/Daldek/Producer.git#egg=producer\n"
    )
    _write(tmp_path / "pyproject.toml", pyproject)
    _write(tmp_path / "requirements.txt", requirements)
    other = "fedcba9876543210fedcba9876543210fedcba98"
    registry = {
        "projects": [
            _project("Producer"),
            _project("Other"),
            _project("Stranger"),
            _project("App", python_manifests=["pyproject.toml", "requirements.txt"]),
        ]
    }
    commits = {"Producer": SET, "Other": other}

    changed = ecosystem.apply_set(registry, commits, "App", tmp_path)

    assert changed == [tmp_path / "pyproject.toml", tmp_path / "requirements.txt"]
    assert (tmp_path / "pyproject.toml").read_text(encoding="utf-8") == (
        pyproject.replace("Producer@v0.1.0", f"Producer@{SET}").replace(OLD, other)
    )
    assert (tmp_path / "requirements.txt").read_text(encoding="utf-8") == (
        requirements.replace(".git#", f".git@{SET}#")
    )
    assert ecosystem.apply_set(registry, commits, "App", tmp_path) == []


APP = {"profiles": ["app"], "distribution": {"pypi": None, "import_name": None}}
RUN = "https://github.com/Daldek/Nogat/actions/runs/1"


def _source(name: str, url: str, commit: str) -> str:
    return f'{name} = {{ git = "{url}", rev = "{commit}" }}\n'


def _candidate_pyproject(commit: str) -> str:
    return (
        '[project]\nname = "nogat"\ndependencies = ["producer[extra]"]\n'
        '[dependency-groups]\ndev = ["pytest>=8"]\n'
        "[tool.uv.sources]\n"
        + _source("producer", "https://github.com/Daldek/Producer", commit)
    )


def test_set_bump_moves_the_commit_and_the_rev_and_drops_the_runs(
    workspace: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    seed = _published(workspace, "Producer", {"a.txt": "1\n"})
    first = _git(seed, "rev-parse", "HEAD")
    registry = {
        "projects": [_project("Consumer"), _project("Producer"), _project("App", **APP)]
    }
    directory = workspace / "release-sets" / "candidate-2"
    directory.mkdir(parents=True)
    (workspace / "release-sets" / "candidate-1").mkdir()
    monkeypatch.setattr(ecosystem, "RELEASE_SETS", workspace / "release-sets")
    readme = argparse.Namespace(set_command="readme", check=True)

    assert ecosystem.bump(registry, directory, "Producer", None) == 0
    assert ecosystem.members(registry, directory) == {"Producer": first}
    commits = {"Producer": first, "App": SET}
    _write(
        directory / "members.toml",
        ecosystem.render_members(directory, commits, [RUN]),
    )
    _write(directory / "pyproject.toml", _candidate_pyproject(first))
    _write(directory / "uv.lock", "")
    ecosystem.bump(registry, directory, "Producer", None)
    assert ecosystem.verification_runs(directory) == [RUN]
    assert ecosystem.run_set(registry, readme) == 0
    assert RUN in (directory / "README.md").read_text(encoding="utf-8")

    second = _commit(seed, {"a.txt": "2\n"}, "develop")
    ecosystem.bump(registry, directory, "Producer", None)
    assert ecosystem.members(registry, directory) == {"Producer": second, "App": SET}
    assert ecosystem.verification_runs(directory) == []
    assert (directory / "pyproject.toml").read_text(
        encoding="utf-8"
    ) == _candidate_pyproject(second)
    assert ecosystem.run_set(registry, readme) == 0
    ecosystem.bump(registry, directory, "Producer", first[:7])
    assert ecosystem.members(registry, directory)["Producer"] == first
    assert first in (directory / "README.md").read_text(encoding="utf-8")

    _write(
        directory / "members.toml",
        ecosystem.render_members(directory, {"Producer": second, "App": SET}),
    )
    with pytest.raises(ecosystem.Failure) as caught:
        ecosystem.run_set(registry, readme)
    assert caught.value.code == "conflict"


def _overridden_pyproject(commit: str) -> str:
    return _candidate_pyproject(commit) + (
        "[tool.uv]\noverride-dependencies = [\n"
        "    # the member at the set's commit\n"
        '    "producer[extra] @ git+https://github.com/Daldek/Producer@'
        f'{commit}",\n'
        '    "pytest>=8",\n]\n'
    )


def test_set_bump_moves_the_overrides_of_the_member(
    workspace: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    seed = _published(workspace, "Producer", {"a.txt": "1\n"})
    first = _git(seed, "rev-parse", "HEAD")
    registry = {"projects": [_project("Producer")]}
    directory = workspace / "release-sets" / "candidate-1"
    directory.mkdir(parents=True)
    monkeypatch.setattr(ecosystem, "RELEASE_SETS", workspace / "release-sets")
    _write(
        directory / "members.toml",
        ecosystem.render_members(directory, {"Producer": first}),
    )
    _write(directory / "pyproject.toml", _overridden_pyproject(first))

    second = _commit(seed, {"a.txt": "2\n"}, "develop")
    ecosystem.bump(registry, directory, "Producer", None)

    assert (directory / "pyproject.toml").read_text(
        encoding="utf-8"
    ) == _overridden_pyproject(second)


@pytest.mark.parametrize(
    ("pyproject", "lock", "problems"),
    [
        (_candidate_pyproject(OLD), True, ["Producer is pinned by commit " + OLD]),
        (_pyproject("producer>=1")["pyproject.toml"], True, ["by range >=1"]),
        (
            _candidate_pyproject(SET).replace('"producer[extra]"', '"app"')
            + _source("app", "https://github.com/Daldek/App", SET),
            True,
            ["Producer is pinned by none", "installs App, an app"],
        ),
        (_candidate_pyproject(SET), False, ["uv.lock: missing"]),
        (None, False, ["pyproject.toml: missing", "uv.lock: missing"]),
    ],
)
def test_set_readme_check_fails_when_the_candidate_installs_other_commits(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    pyproject: str | None,
    lock: bool,
    problems: list[str],
) -> None:
    registry = {"projects": [_project("Producer"), _project("App", **APP)]}
    commits = {"Producer": SET, "App": OLD}
    directory = _set(tmp_path, commits)
    monkeypatch.setattr(ecosystem, "RELEASE_SETS", tmp_path / "release-sets")
    _write(
        directory / "README.md",
        ecosystem.render_set_readme(registry, directory, commits),
    )
    if pyproject is not None:
        _write(directory / "pyproject.toml", pyproject)
    if lock:
        _write(directory / "uv.lock", "")

    found = ecosystem.candidate_problems(registry, directory, commits)

    assert len(found) == len(problems)
    assert all(any(p in f for f in found) for p in problems)
    with pytest.raises(ecosystem.Failure) as caught:
        ecosystem.run_set(
            registry, argparse.Namespace(set_command="readme", check=True)
        )
    assert caught.value.details["reason"] == "stale_candidate"


def test_the_candidate_and_nogat_fix_the_same_backend_versions(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    registry = {"projects": [_project("Producer")]}
    directory = _set(tmp_path, {"Producer": SET})
    backends = "[tool.uv]\nbuild-constraint-dependencies = "
    _write(
        directory / "pyproject.toml",
        _candidate_pyproject(SET) + backends + '["hatchling==1.33.0"]\n',
    )
    _write(directory / "uv.lock", "")
    monkeypatch.setattr(ecosystem, "ROOT", tmp_path)

    _write(tmp_path / "pyproject.toml", backends + '["hatchling==1.27.0"]\n')
    (problem,) = ecosystem.candidate_problems(registry, directory, {"Producer": SET})
    assert "hatchling 1.33.0, Nogat's own pyproject.toml 1.27.0" in problem

    _write(tmp_path / "pyproject.toml", backends + '["hatchling==1.33.0"]\n')
    assert ecosystem.candidate_problems(registry, directory, {"Producer": SET}) == []


def test_set_verify_checks_out_each_member_and_reports_failed_suites(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    origins = {}
    (tmp_path / "origins").mkdir()
    for name in ("Producer", "Library", "App"):
        origins[name] = tmp_path / "origins" / name
        _repository(
            origins[name], {"backend/tests/t.py" if name == "App" else "tests/t.py": ""}
        )
        _repository(origins[name], {"later.txt": "1\n"})
    commits = {n: _git(o, "rev-parse", "HEAD~1") for n, o in origins.items()}
    registry = {
        "projects": [
            _project(n, repo=o.as_uri(), **(APP if n == "App" else {}))
            | ({"python_manifests": ["backend/pyproject.toml"]} if n == "App" else {})
            for n, o in origins.items()
        ]
    }
    directory = _set(tmp_path, commits)
    _write(
        directory / "pyproject.toml",
        '[project]\nname = "nogat"\ndependencies = ["producer", "library"]\n'
        "[tool.uv.sources]\n"
        + _source("producer", origins["Producer"].as_uri(), commits["Producer"])
        + _source("library", origins["Library"].as_uri(), commits["Library"]),
    )
    _write(directory / "uv.lock", "")
    ran: list[tuple[str, Path]] = []
    envs: dict[Path, dict[str, str]] = {}

    def suite(
        command: list[str], cwd: Path, extra_env: dict[str, str] | None = None
    ) -> int:
        ran.append((" ".join(command), cwd))
        if extra_env:
            envs[cwd] = extra_env
        return 1 if cwd.name == "Producer" and "pytest" in command else 0

    monkeypatch.setattr(ecosystem, "_run_suite", suite)
    workdir = tmp_path / "work"

    with pytest.raises(ecosystem.Failure) as caught:
        ecosystem.verify(registry, directory, workdir, [], platform="darwin")
    assert caught.value.code == "conflict"
    assert caught.value.details["members"] == ["Producer"]
    assert {cwd.name for _, cwd in ran} == {"candidate-1", "Producer", "Library"}
    suites = [(c, cwd) for c, cwd in ran if " -m pytest " in c]
    assert [f"--cov={cwd.name.lower()}" in c for c, cwd in suites] == [True, True]
    # Each package member's own lock is synced first, into an environment
    # outside its checkout, so its offline install tests find its versions.
    for name in ("Producer", "Library"):
        commands = [c for c, cwd in ran if cwd.name == name]
        assert commands[0].startswith("uv sync --locked --no-install-project")
        assert " -m pytest " in commands[1]
        own = Path(envs[workdir / name]["UV_PROJECT_ENVIRONMENT"])
        assert workdir / name not in own.parents
    for name in ("Producer", "Library"):
        assert _git(workdir / name, "rev-parse", "HEAD") == commits[name]

    ran.clear()
    ecosystem.verify(registry, directory, workdir, ["App"], platform="linux")
    assert [(c.split()[:3], cwd) for c, cwd in ran][1:] == [
        (["uv", "sync", "--locked"], workdir / "App" / "backend"),
        (["uv", "run", "--no-sync"], workdir / "App" / "backend"),
    ]
    with pytest.raises(ecosystem.Failure) as caught:
        ecosystem.verify(registry, directory, workdir, ["Retman"])
    assert caught.value.code == "validation_error"


@pytest.mark.parametrize(
    "text",
    [
        f'[Unknown]\ncommit = "{SET}"\n',
        f'[Producer]\ncommit = "{SET[:7]}"\n',
        f'[Producer]\ncommit = "{SET}"\nbranch = "develop"\n',
    ],
)
def test_members_rejects_anything_but_full_commits_of_projects(
    tmp_path: Path, text: str
) -> None:
    _write(tmp_path / "members.toml", text)
    with pytest.raises(ecosystem.RegistryError) as caught:
        ecosystem.members({"projects": [_project("Producer")]}, tmp_path)
    assert caught.value.code == "data_error"


@pytest.mark.parametrize("runs", ['"https://example.org/1"', f'"{RUN}/jobs/2"', '"x"'])
def test_verification_runs_rejects_anything_but_action_run_urls(
    tmp_path: Path, runs: str
) -> None:
    _write(
        tmp_path / "members.toml", f'runs = [{runs}]\n[Producer]\ncommit = "{SET}"\n'
    )
    assert ecosystem.members({"projects": [_project("Producer")]}, tmp_path)
    with pytest.raises(ecosystem.RegistryError):
        ecosystem.verification_runs(tmp_path)


def _repository(directory: Path, files: dict[str, str]) -> str:
    """Commit `files` in the repository `directory`, made when missing; the commit."""
    if not (directory / ".git").exists():
        _git(directory.parent, "init", "-q", str(directory))
    for name, text in files.items():
        _write(directory / name, text)
    _git(directory, "add", "-A")
    _git(directory, "commit", "-q", "--allow-empty", "-m", "x")
    return _git(directory, "rev-parse", "HEAD")


HANDOFF = "schemas/exchange/handoff-1.schema.json"
TOKENS = ":root { --nogat-ink: #102030; }\n"
HEADER = (
    "/* Copied from Nogat design/tokens.css at commit 29e7e1c (DEV-15.3). "
    "Do not edit here:\n   change Nogat, then copy again. */\n"
)
LOGGING = '"""Logs of a Nogat server."""\n'
FORMULAS = '"""Formulas of a project that computes."""\n'
RECORD = "schemas/log/record-1.schema.json"
CARD = "schemas/formula/card-1.schema.json"


def test_a_reexport_of_szkarpawas_formulas_is_no_copy(workspace: Path) -> None:
    nogat = workspace / "_nogat"
    _repository(nogat, {"standards/reference/nogat_formulas.py": FORMULAS})
    reexport = (
        '"""The formulas under this name."""\n\n'
        "from szkarpawa.nogat_formulas import *  # noqa: F403\n"
        "from szkarpawa.nogat_formulas import __all__ as __all__\n"
    )
    _repository(workspace / "Alpha", {"src/alpha/nogat_formulas.py": reexport})
    more = reexport + "\nTOLERANCE = 0.1\n"
    _repository(workspace / "Beta", {"src/beta/nogat_formulas.py": more})
    projects = [
        _project("Nogat", profiles=["hub"]),
        _project("Alpha"),
        _project("Beta"),
    ]
    assert [
        (row[0], row[3]) for row in ecosystem.copy_rows({"projects": projects}, nogat)
    ] == [("Beta", "modified")]


def test_copies_of_nogat_files_are_current_behind_or_modified(
    workspace: Path,
) -> None:
    nogat = workspace / "_nogat"
    _repository(
        nogat,
        {
            HANDOFF: '{"v": 1}\n',
            "schemas/agent/result-1.schema.json": '{"r": 1}\n',
            "design/tokens.css": TOKENS,
            "standards/reference/nogat_logging.py": LOGGING,
            "standards/reference/nogat_formulas.py": FORMULAS,
            RECORD: '{"l": 1}\n',
            CARD: '{"c": 1}\n',
            "design/README.md": "not copied\n",
        },
    )
    second = _repository(nogat, {HANDOFF: '{"v": 2}\n'})
    restored = _repository(nogat, {HANDOFF: '{"v": 1}\n'})
    _repository(nogat, {HANDOFF: '{"v": 3}\n'})
    _repository(
        workspace / "Alpha",
        {
            "schemas/nogat/handoff-1.schema.json": '{"v": 1}\n',
            "web/tokens.css": HEADER + TOKENS,
            "docs/result-1.schema.json": '{"r": "edited"}\n',
            "schemas/nogat/card-1.schema.json": '{"c": 1}\n',
            "src/alpha/nogat_formulas.py": FORMULAS,
            "src/alpha/nogat_logging.py": LOGGING,
            "README.md": "Alpha\n",
        },
    )
    _write(workspace / "Alpha" / "untracked" / "handoff-1.schema.json", "{}\n")
    _repository(
        workspace / "Beta",
        {
            "a/handoff-1.schema.json": '{"v": 3}\n',
            "b/handoff-1.schema.json": '{"v": 2}\n',
            # A comment that does not name Nogat stays part of the copy.
            "tokens.css": "/* Our tokens. */\n" + TOKENS,
            "backend/core/nogat_logging.py": LOGGING + "# edited\n",
            "schemas/record-1.schema.json": '{"l": 1}\n',
            "src/beta/nogat_formulas.py": FORMULAS + "# edited\n",
        },
    )
    (workspace / "Plain").mkdir()
    registry = {
        "projects": [
            _project("Nogat", profiles=["hub"]),
            _project("Alpha"),
            _project("Beta"),
            _project("Plain"),
            _project("Absent"),
        ]
    }
    assert ecosystem.copy_rows(registry, nogat) == [
        (
            "Alpha",
            "docs/result-1.schema.json",
            "schemas/agent/result-1.schema.json",
            "modified",
        ),
        (
            "Alpha",
            "schemas/nogat/card-1.schema.json",
            CARD,
            "current",
        ),
        (
            "Alpha",
            "schemas/nogat/handoff-1.schema.json",
            HANDOFF,
            f"behind {restored[:7]}",
        ),
        (
            "Alpha",
            "src/alpha/nogat_formulas.py",
            "standards/reference/nogat_formulas.py",
            "current",
        ),
        (
            "Alpha",
            "src/alpha/nogat_logging.py",
            "standards/reference/nogat_logging.py",
            "current",
        ),
        ("Alpha", "web/tokens.css", "design/tokens.css", "current"),
        ("Beta", "a/handoff-1.schema.json", HANDOFF, "current"),
        ("Beta", "b/handoff-1.schema.json", HANDOFF, f"behind {second[:7]}"),
        (
            "Beta",
            "backend/core/nogat_logging.py",
            "standards/reference/nogat_logging.py",
            "modified",
        ),
        ("Beta", "schemas/record-1.schema.json", RECORD, "current"),
        (
            "Beta",
            "src/beta/nogat_formulas.py",
            "standards/reference/nogat_formulas.py",
            "modified",
        ),
        ("Beta", "tokens.css", "design/tokens.css", "modified"),
        ("Plain", "—", "—", "no checkout"),
        ("Absent", "—", "—", "no checkout"),
    ]


def test_a_projects_own_components_are_no_copies_and_its_api_page_is(
    workspace: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    nogat = workspace / "_nogat"
    page = "design/kit/nogat-api-docs.html"
    _repository(
        nogat,
        {
            page: "page\n",
            "design/kit/nogat-kit.json": "manifest 1\n",
            "design/kit/nogat-chart.js": "chart\n",
        },
    )
    _git(nogat, "rm", "-q", "design/kit/nogat-chart.js")
    _repository(nogat, {"design/kit/nogat-kit.json": "manifest 2\n"})
    _repository(
        workspace / "Alpha",
        {
            "api/nogat-api-docs.html": "page\n",
            "web/nogat/nogat-kit.json": "manifest 1\n",
            "web/nogat/nogat-chart.js": "chart, edited\n",
        },
    )
    registry = {"projects": [_project("Alpha", own_components="web/nogat")]}
    monkeypatch.setattr(ecosystem, "ROOT", nogat)
    assert ecosystem.report_drift(registry) == 0
    copies = capsys.readouterr().out.split("\n\n")[1].splitlines()[1:]
    assert [line.split() for line in copies] == [
        ["Alpha", "api/nogat-api-docs.html", page, "current"],
        ["Alpha", "web/nogat", "—", "own", "components"],
    ]


def test_a_social_image_is_compared_with_its_own_projects_only(
    workspace: Path,
) -> None:
    nogat = workspace / "_nogat"
    alpha, beta = "design/social/alpha/og-image.png", "design/social/beta/og-image.png"
    first = _repository(
        nogat,
        {
            alpha: "alpha 1\n",
            beta: "beta 1\n",
            "design/social/alpha/github-social-preview.png": "preview\n",
        },
    )
    _repository(nogat, {alpha: "alpha 2\n"})
    _repository(
        workspace / "Alpha",
        {
            "web/nogat/og-image.png": "alpha 2\n",
            "github-social-preview.png": "preview\n",
        },
    )
    # Beta's copy of Alpha's old image is modified, not behind Alpha's.
    _repository(workspace / "Beta", {"nogat/og-image.png": "alpha 1\n"})
    # Gamma has no image in Nogat: its file of that name is no copy.
    _repository(workspace / "Gamma", {"nogat/og-image.png": "beta 1\n"})
    registry = {
        "projects": [
            _project("Nogat", profiles=["hub"]),
            _project("Alpha"),
            _project("Beta"),
            _project("Gamma"),
        ]
    }
    assert ecosystem.copy_rows(registry, nogat) == [
        ("Alpha", "web/nogat/og-image.png", alpha, "current"),
        ("Beta", "nogat/og-image.png", beta, "modified"),
    ]
    _repository(workspace / "Alpha", {"web/nogat/og-image.png": "alpha 1\n"})
    assert ecosystem.copy_rows(registry, nogat)[0] == (
        "Alpha",
        "web/nogat/og-image.png",
        alpha,
        f"behind {first[:7]}",
    )
