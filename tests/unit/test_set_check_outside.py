"""`set check` with outside consumers and pins by tag (HUB-4.9, REL-5.3, REL-6.4)."""

from __future__ import annotations

import os
import re
import subprocess
from pathlib import Path
from typing import Any

import ecosystem
import pytest

GIT_ENV = {
    **os.environ,
    "GIT_AUTHOR_NAME": "t",
    "GIT_AUTHOR_EMAIL": "t@example.org",
    "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@example.org",
    "GIT_CONFIG_GLOBAL": os.devnull,
    "GIT_CONFIG_NOSYSTEM": "1",
}
URL = "https://github.com/Daldek/Producer"


def _git(repo: Path, *args: str) -> str:
    done = subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        text=True,
        env=GIT_ENV,
    )
    return done.stdout.strip()


def _push(seed: Path, files: dict[str, str]) -> str:
    """Commit `files` in the seed, push them to origin's develop; the commit."""
    for name, text in files.items():
        (seed / name).write_text(text, encoding="utf-8")
    _git(seed, "add", "-A")
    _git(seed, "commit", "-q", "--allow-empty", "-m", "x")
    _git(seed, "push", "-q", "origin", "HEAD:develop")
    return _git(seed, "rev-parse", "HEAD")


def _published(workspace: Path, name: str, files: dict[str, str]) -> Path:
    """Return the seed of `name`: its files are on origin's develop, cloned."""
    origin = workspace / "_origins" / f"{name}.git"
    seed = workspace / "_seeds" / name
    _git(workspace, "init", "-q", "--bare", str(origin))
    _git(workspace, "init", "-q", "-b", "develop", str(seed))
    _git(seed, "remote", "add", "origin", str(origin))
    _push(seed, files)
    _git(workspace, "clone", "-q", "-b", "develop", str(origin), name)
    return seed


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


@pytest.fixture
def producer(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> tuple[Path, str, str]:
    """The producer's seed, the set's commit and an earlier commit.

    `v0.1.0` and the annotated `v0.2.0` name the set's commit, `v0.0.9` the
    earlier one. They reach origin after the workspace cloned the producer,
    so only `set check`'s fetch of the producer brings them.
    """
    monkeypatch.setenv("NOGAT_WORKSPACE", str(tmp_path))
    seed = _published(tmp_path, "Producer", {"README.md": "earlier\n"})
    earlier = _git(seed, "rev-parse", "HEAD")
    commit = _push(seed, {"README.md": "set\n"})
    _git(seed, "tag", "v0.1.0", commit)
    _git(seed, "tag", "-a", "v0.2.0", "-m", "annotated", commit)
    _git(seed, "tag", "v0.0.9", earlier)
    _git(seed, "push", "-q", "origin", "--tags")
    return seed, commit, earlier


def _registry(
    workspace: Path, pins: dict[str, str], outside: list[str]
) -> dict[str, Any]:
    """The producer and one published consumer per pin (a commit or a tag)."""
    projects = [_project("Producer")]
    for name, ref in pins.items():
        requirement = f"producer @ git+{URL}@{ref}"
        pyproject = f'[project]\nname = "x"\ndependencies = ["{requirement}"]\n'
        _published(workspace, name, {"pyproject.toml": pyproject})
        projects.append(
            _project(
                name,
                python_manifests=["pyproject.toml"],
                depends_on=[
                    {
                        "project": "Producer",
                        "kind": "runtime",
                        "status": "active",
                        "via": ["library"],
                        "exchange": [],
                    }
                ],
            )
        )
    return {"projects": projects, "outside_consumers": outside}


def _set(workspace: Path, commit: str) -> Path:
    directory = workspace / "release-sets" / "candidate-1"
    directory.mkdir(parents=True)
    members = ecosystem.render_members(directory, {"Producer": commit})
    (directory / "members.toml").write_text(members, encoding="utf-8")
    return directory


def _rows(out: str) -> set[tuple[str, str, str, str]]:
    """(consumer, producer, pinned, state) of each row `set check` printed."""
    cells = [re.split(r"\s{2,}", line) for line in out.splitlines()[2:]]
    return {(c[0], c[1], c[-2], c[-1]) for c in cells}


def test_an_outside_consumer_is_listed_outside_and_does_not_fail(
    tmp_path: Path,
    producer: tuple[Path, str, str],
    capsys: pytest.CaptureFixture[str],
) -> None:
    _, commit, earlier = producer
    registry = _registry(tmp_path, {"Away": earlier}, outside=["Away"])

    assert ecosystem.check_set(registry, _set(tmp_path, commit)) == 0
    assert _rows(capsys.readouterr().out) == {
        ("Away", "Producer", earlier[:7], "outside")
    }


def test_another_consumer_with_a_pin_at_another_commit_fails(
    tmp_path: Path,
    producer: tuple[Path, str, str],
    capsys: pytest.CaptureFixture[str],
) -> None:
    _, commit, earlier = producer
    registry = _registry(
        tmp_path, {"Away": earlier, "Member": earlier}, outside=["Away"]
    )

    with pytest.raises(ecosystem.Failure) as caught:
        ecosystem.check_set(registry, _set(tmp_path, commit))
    assert caught.value.code == "conflict"
    assert caught.value.details["consumers"] == ["Member"]
    assert _rows(capsys.readouterr().out) == {
        ("Away", "Producer", earlier[:7], "outside"),
        ("Member", "Producer", earlier[:7], "differs"),
    }


def test_a_tag_pin_is_ok_only_when_its_tag_names_the_sets_commit(
    tmp_path: Path,
    producer: tuple[Path, str, str],
    capsys: pytest.CaptureFixture[str],
) -> None:
    _, commit, earlier = producer
    registry = _registry(tmp_path, {"Tagged": "v0.1.0", "Behind": "v0.0.9"}, [])

    with pytest.raises(ecosystem.Failure) as caught:
        ecosystem.check_set(registry, _set(tmp_path, commit))
    assert caught.value.details["consumers"] == ["Behind"]
    assert _rows(capsys.readouterr().out) == {
        ("Tagged", "Producer", f"tag v0.1.0 ({commit[:7]})", "ok"),
        ("Behind", "Producer", f"tag v0.0.9 ({earlier[:7]})", "differs"),
    }


def test_an_annotated_tag_is_peeled_to_its_commit(
    tmp_path: Path,
    producer: tuple[Path, str, str],
    capsys: pytest.CaptureFixture[str],
) -> None:
    seed, commit, _ = producer
    assert _git(seed, "rev-parse", "v0.2.0") != commit
    registry = _registry(tmp_path, {"Annotated": "v0.2.0"}, [])

    assert ecosystem.check_set(registry, _set(tmp_path, commit)) == 0
    assert _rows(capsys.readouterr().out) == {
        ("Annotated", "Producer", f"tag v0.2.0 ({commit[:7]})", "ok")
    }


def test_a_tag_missing_from_the_producers_checkout_makes_the_consumer_unreadable(
    tmp_path: Path,
    producer: tuple[Path, str, str],
    capsys: pytest.CaptureFixture[str],
) -> None:
    _, commit, _ = producer
    registry = _registry(tmp_path, {"Ahead": "v0.3.0"}, [])

    with pytest.raises(ecosystem.Failure) as caught:
        ecosystem.check_set(registry, _set(tmp_path, commit))
    assert caught.value.code == "not_found"
    assert caught.value.details["consumers"] == ["Ahead"]
    ((consumer, _, pinned, state),) = _rows(capsys.readouterr().out)
    assert (consumer, pinned) == ("Ahead", "tag v0.3.0")
    assert state.startswith("unreadable: no tag v0.3.0 in ")


def test_set_check_leaves_members_toml_and_the_release_sets_unchanged(
    tmp_path: Path,
    producer: tuple[Path, str, str],
    capsys: pytest.CaptureFixture[str],
) -> None:
    _, commit, earlier = producer
    registry = _registry(
        tmp_path, {"Away": earlier, "Member": "v0.1.0"}, outside=["Away"]
    )
    directory = _set(tmp_path, commit)
    sets = directory.parent

    def files() -> dict[Path, bytes]:
        return {p: p.read_bytes() for p in sorted(sets.rglob("*")) if p.is_file()}

    before = files()
    assert ecosystem.check_set(registry, directory) == 0
    assert files() == before
    assert list(before) == [directory / "members.toml"]
    assert ("Away", "Producer", earlier[:7], "outside") in _rows(
        capsys.readouterr().out
    )
