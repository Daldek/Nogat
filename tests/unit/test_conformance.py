"""Contract examples for the snapshot format used by the conformance checker."""

from __future__ import annotations

import copy
import json
import subprocess
from copy import deepcopy
from pathlib import Path
from typing import Any

import conformance
import ecosystem
import jsonschema
import pytest
from packaging.version import Version
from referencing import Registry, Resource

SCHEMAS = Path(__file__).resolve().parents[2] / "schemas"
SCHEMA = json.loads(
    (SCHEMAS / "interface/interface-1.schema.json").read_text(encoding="utf-8")
)
AGENT_SCHEMAS = ("commands-1.schema.json", "error-1.schema.json")
REGISTRY = Registry().with_resources(
    (
        contents["$id"],
        Resource.from_contents(contents),
    )
    for contents in (
        json.loads((SCHEMAS / "agent" / name).read_text(encoding="utf-8"))
        for name in AGENT_SCHEMAS
    )
)
VALIDATOR = jsonschema.Draft202012Validator(SCHEMA, registry=REGISTRY)


# A hand-written app with no command catalog or MCP server. The absent markers
# model reasons the checker reads from interface/README.md, not JSON placeholders.
SNAPSHOT: dict[str, Any] = {
    "schema": "nogat-interface/1",
    "members": {
        "catalog.json": {"absent": "This app has no command catalog."},
        "cli.json": {
            "schema": "app-cli/1",
            "programs": [{"name": "app-admin", "commands": []}],
        },
        "mcp.json": {"absent": "This app has no MCP server."},
        "openapi.json": {
            "openapi": "3.1.0",
            "info": {"title": "App", "version": "1.0.0"},
            "paths": {},
        },
        "routes.json": {
            "schema": "app-routes/1",
            "apps": [
                {
                    "name": "app",
                    "routes": [
                        {"kind": "http", "path": "/", "methods": ["GET"]},
                        {"kind": "http", "path": "/api/v1/server", "methods": ["GET"]},
                    ],
                }
            ],
        },
        "library.json": {"absent": "This app has no public Python library."},
        "config.json": {
            "schema": "app-config/1",
            "keys": {
                "server.port": {"secret": False, "default": 8090},
                "server.api_key": {"secret": True},
            },
        },
        "errors.json": {
            "schema": "app-errors/1",
            "errors": [{"code": "not_found", "http_status": 404}],
        },
        "calls.json": {"schema": "app-calls/1", "commands": [], "rest": []},
    },
}


def test_interface_schema_accepts_hand_written_snapshot() -> None:
    jsonschema.Draft202012Validator.check_schema(SCHEMA)
    VALIDATOR.validate(SNAPSHOT)


def test_interface_schema_rejects_missing_member() -> None:
    incomplete = deepcopy(SNAPSHOT)
    del incomplete["members"]["routes.json"]
    with pytest.raises(jsonschema.ValidationError):
        VALIDATOR.validate(incomplete)


def test_interface_schema_rejects_default_on_secret_key() -> None:
    unsafe = deepcopy(SNAPSHOT)
    unsafe["members"]["config.json"]["keys"]["server.api_key"]["default"] = None
    with pytest.raises(jsonschema.ValidationError):
        VALIDATOR.validate(unsafe)


def test_interface_schema_rejects_undocumented_absence() -> None:
    undocumented = deepcopy(SNAPSHOT)
    undocumented["members"]["mcp.json"]["absent"] = ""
    with pytest.raises(jsonschema.ValidationError):
        VALIDATOR.validate(undocumented)


def test_interface_schema_rejects_secret_value() -> None:
    unsafe = deepcopy(SNAPSHOT)
    unsafe["members"]["config.json"]["keys"]["server.api_key"]["value"] = "example"
    with pytest.raises(jsonschema.ValidationError):
        VALIDATOR.validate(unsafe)


def test_interface_schema_rejects_unversioned_member() -> None:
    unversioned = deepcopy(SNAPSHOT)
    del unversioned["members"]["routes.json"]["schema"]
    with pytest.raises(jsonschema.ValidationError):
        VALIDATOR.validate(unversioned)


def test_interface_schema_rejects_missing_nonsecret_default() -> None:
    incomplete = deepcopy(SNAPSHOT)
    del incomplete["members"]["config.json"]["keys"]["server.port"]["default"]
    with pytest.raises(jsonschema.ValidationError):
        VALIDATOR.validate(incomplete)


def test_interface_schema_accepts_complete_catalog() -> None:
    with_catalog = deepcopy(SNAPSHOT)
    with_catalog["members"]["catalog.json"] = {
        "schema": "app-commands/1",
        "tool": "app",
        "version": "1.0.0",
        "commands": [
            {
                "name": "data read",
                "operation_id": "app_data_read",
                "function": "app.read_data",
                "summary": "Read data.",
                "description": "Read the app's data.",
                "options": [],
                "result": {"schema": "app-data/1", "cardinality": "single"},
                "effects": {
                    "read_only": True,
                    "writes": "none",
                    "idempotent": True,
                    "network": False,
                    "destructive": False,
                },
                "check": None,
                "rules": [],
                "examples": [{"call": "app data read --json", "result": {}}],
                "errors": [],
                "i18n": {"pl": {}},
            }
        ],
    }
    VALIDATOR.validate(with_catalog)
    with_catalog["members"]["catalog.json"]["commands"][0].pop("operation_id")
    with pytest.raises(jsonschema.ValidationError):
        VALIDATOR.validate(with_catalog)


# --- the checker's core: reading at a ref, findings, options ----------------------

ENTRY: dict[str, Any] = {
    "name": "Kartograf",
    "profiles": ["tool"],
    "computes": False,
    "provides": [{"id": "kartograf-command-list/1"}],
    "depends_on": [],
    "interfaces": {"cli": "kartograf"},
}
COMPLETE = {
    "schemas/nogat/commands-1.schema.json": "{}",
    "schemas/nogat/command-list-1.schema.json": "{}",
    "schemas/nogat/result-1.schema.json": "{}",
    "schemas/nogat/error-1.schema.json": "{}",
    "schemas/nogat/error_registry.json": "{}",
    "scripts/nogat_cli.py": "",
}


def _git(directory: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(directory), *args],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.strip()


def _commit(directory: Path, files: dict[str, str], message: str) -> str:
    for relative, text in files.items():
        path = directory / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    _git(directory, "add", "-A")
    _git(
        directory,
        "-c",
        "user.name=t",
        "-c",
        "user.email=t@example.org",
        "commit",
        "-q",
        "--allow-empty",
        "-m",
        message,
    )
    return _git(directory, "rev-parse", "HEAD")


ABSENT_README = "# Interface snapshot\n\nUnavailable members:\n\n" + "".join(
    f"- `{name}`: Not exposed by this fixture.\n"
    for name in conformance.MEMBERS
    if name != "cli.json"
)


@pytest.fixture
def project_repo(tmp_path: Path) -> Path:
    """Kartograf's checkout: first without a snapshot, then with one."""
    directory = tmp_path / "workspace" / "Kartograf"
    directory.mkdir(parents=True)
    _git(directory, "init", "-q", "-b", "develop")
    _commit(directory, {"README.md": "x\n", **COMPLETE}, "first")
    _commit(
        directory,
        {
            "interface/cli.json": json.dumps(
                {"schema": "kartograf-cli/1", "programs": []}
            ),
            "interface/README.md": ABSENT_README,
        },
        "snapshot",
    )
    return directory


def test_tree_reads_files_at_a_ref_without_checking_out(project_repo: Path) -> None:
    (project_repo / "interface" / "cli.json").write_text("edited, uncommitted")
    old = conformance.Tree(project_repo, "HEAD~1")
    new = conformance.Tree(project_repo, "HEAD")
    assert not old.has_snapshot() and old.member("cli.json") is None
    assert new.has_snapshot()
    assert new.member("cli.json") == {"schema": "kartograf-cli/1", "programs": []}
    assert new.commit == _git(project_repo, "rev-parse", "HEAD")
    with pytest.raises(conformance.ConformanceError) as error:
        _ = conformance.Tree(project_repo, "no-such-ref").commit
    assert error.value.code == "not_found"


def test_no_snapshot_is_a_finding_with_its_document(project_repo: Path) -> None:
    target = conformance.Target(ENTRY, conformance.Tree(project_repo, "HEAD~1"))
    findings = conformance.check([target], {"projects": [ENTRY]})
    assert [f.document() for f in findings] == [
        {
            "rule": "NC-SCHEMA",
            "project": "Kartograf",
            "id": "interface",
            "code": "no_snapshot",
            "place": "HEAD~1:interface/",
            "standard": "AGI-4.5",
            "message": "no committed interface/ snapshot at this ref",
        }
    ]
    assert (
        conformance.check(
            [conformance.Target(ENTRY, conformance.Tree(project_repo, "HEAD"))],
            {"projects": [ENTRY]},
        )
        == []
    )


@pytest.mark.parametrize(
    ("interfaces", "asked"),
    [
        ({"cli": None, "mcp": None, "rest": None, "python": None}, False),
        ({"cli": None, "ports": {"server": 8080}}, False),
        ({"cli": None, "python": "kartograf"}, True),
    ],
)
def test_only_a_project_with_an_interface_is_asked_for_a_snapshot(
    project_repo: Path, interfaces: dict[str, Any], asked: bool
) -> None:
    entry = {**ENTRY, "interfaces": interfaces}
    target = conformance.Target(entry, conformance.Tree(project_repo, "HEAD~1"))
    findings = conformance.check([target], {"projects": [entry]}, only="NC-SCHEMA")
    assert [f.code for f in findings] == (["no_snapshot"] if asked else [])


class _OutsideRule:
    """A rule that marks an outside consumer's finding, as NC-LIB will."""

    id = "NC-TEST"

    def check(
        self, target: conformance.Target, context: conformance.Context
    ) -> list[conformance.Finding]:
        return [
            conformance.Finding(
                project=target.name,
                rule=self.id,
                id="x",
                code="old_pin",
                place="pyproject.toml",
                standard="AGI-7.1",
                message="m",
                outside=context.outside_consumer(target.name),
            )
        ]


def test_outside_consumer_findings_are_marked_and_do_not_fail(
    project_repo: Path,
) -> None:
    target = conformance.Target(ENTRY, conformance.Tree(project_repo, "HEAD"))
    registry = {"outside_consumers": ["Kartograf"], "projects": [ENTRY]}
    findings = conformance.check([target], registry, rules={"NC-TEST": _OutsideRule()})
    assert findings[0].document()["outside"] is True
    document = conformance.conformance_document([target], findings)
    envelope, code = conformance.result_envelope(
        document, findings, report=False, version="0"
    )
    assert (envelope["status"], code) == ("ok", 0)
    inside = conformance.check(
        [target], {"projects": [ENTRY]}, rules={"NC-TEST": _OutsideRule()}
    )
    assert "outside" not in inside[0].document()
    _, code = conformance.result_envelope(
        conformance.conformance_document([target], inside),
        inside,
        report=False,
        version="0",
    )
    assert code == 11


def test_unknown_rule_is_a_validation_error(project_repo: Path) -> None:
    target = conformance.Target(ENTRY, conformance.Tree(project_repo, "HEAD"))
    with pytest.raises(conformance.ConformanceError) as error:
        conformance.check([target], {"projects": [ENTRY]}, only="NC-NOPE")
    assert error.value.code == "validation_error"


def _main(
    argv: list[str], capsys: pytest.CaptureFixture[str]
) -> tuple[int, dict[str, Any]]:
    code = ecosystem.main(argv)
    out = capsys.readouterr().out
    return code, json.loads(out) if out else {}


def test_main_report_exits_zero_and_lists_findings(
    project_repo: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    monkeypatch.setenv("NOGAT_WORKSPACE", str(project_repo.parent))
    argv = ["conformance", "--project", "Kartograf", "--ref", "HEAD~1"]
    code, envelope = _main([*argv, "--report"], capsys)
    assert code == 0
    assert envelope["schema"] == "nogat-result/1"
    assert envelope["result"]["schema"] == "nogat-conformance/1"
    assert {f["code"] for f in envelope["result"]["findings"]} >= {"no_snapshot"}
    assert envelope["items"][0]["status"] == "failed"
    code, _ = _main(argv, capsys)
    assert code == 11


def _candidate_files(number: int, members: str) -> dict[str, str]:
    directory = f"release-sets/candidate-{number}"
    return {f"{directory}/members.toml": members, f"{directory}/pyproject.toml": ""}


def _nogat_root(tmp_path: Path, members: str) -> tuple[Path, Path]:
    """A Nogat checkout with an origin whose chore/candidate-91 holds members."""
    origin = tmp_path / "origin.git"
    root = tmp_path / "Nogat"
    root.mkdir()
    _git(root, "init", "-q", "-b", "develop")
    _commit(root, _candidate_files(90, members), "c90")
    subprocess.run(["git", "init", "-q", "--bare", str(origin)], check=True)
    _git(root, "remote", "add", "origin", str(origin))
    _git(root, "checkout", "-q", "-b", "chore/candidate-91")
    _commit(root, _candidate_files(91, members), "c91")
    _git(root, "push", "-q", "origin", "chore/candidate-91")
    _git(root, "checkout", "-q", "develop")
    return root, origin


@pytest.mark.parametrize("number", [90, 91])
def test_candidate_takes_member_commits_from_tree_or_branch(
    number: int,
    project_repo: Path,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    first = _git(project_repo, "rev-parse", "HEAD~1")
    root, _ = _nogat_root(tmp_path, f'[Kartograf]\ncommit = "{first}"\n')
    monkeypatch.setenv("NOGAT_WORKSPACE", str(project_repo.parent))
    monkeypatch.setattr(ecosystem, "ROOT", root)
    monkeypatch.setattr(ecosystem, "_nogat_version", lambda: "0")
    assert (root / f"release-sets/candidate-{number}").exists() is (number == 90)
    argv = ["conformance", "--candidate", str(number), "--project", "Kartograf"]
    code, envelope = _main([*argv, "--report"], capsys)
    assert code == 0
    assert envelope["result"]["projects"] == [
        {"name": "Kartograf", "ref": first, "commit": first}
    ]


def test_candidate_run_reads_the_others_at_the_named_branch(
    project_repo: Path, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Koga is no member and has the plan branch; Goniec has nothing to read."""
    first = _git(project_repo, "rev-parse", "HEAD~1")
    root, _ = _nogat_root(tmp_path, f'[Kartograf]\ncommit = "{first}"\n')
    monkeypatch.setenv("NOGAT_WORKSPACE", str(project_repo.parent))
    monkeypatch.setattr(ecosystem, "ROOT", root)
    koga, retman = (
        _snapshot_repo(project_repo.parent, name, {}) for name in ("Koga", "Retman")
    )
    for repo in (koga, retman):
        _git(repo, "update-ref", "refs/remotes/origin/develop", "HEAD")
    _git(koga, "branch", "plan/stage-9")
    base = "https://github.com/Daldek/"
    others = [
        {"name": n, "profiles": ["tool"], "repo": base + n, "interfaces": {"cli": n}}
        for n in ("Koga", "Retman")
    ]
    goniec = {**others[0], "name": "Goniec", "repo": base + "Goniec"}
    registry = {
        "projects": [
            {**ENTRY, "repo": base + "Kartograf"},
            *others,
            {**goniec, "interfaces": {"cli": None}},
        ]
    }

    def refs(registry: dict[str, Any], ref: str | None) -> dict[str, str]:
        found = ecosystem.conformance_targets(
            registry, project=None, ref=ref, candidate=90
        )
        return {t.name: t.tree.ref for t in found}

    assert refs(registry, "plan/stage-9") == {
        "Kartograf": first,
        "Koga": "plan/stage-9",
        "Retman": "origin/develop",
    }
    assert refs(registry, None)["Koga"] == "origin/develop"
    registry["projects"][-1] = goniec  # a missing checkout of an interface fails
    with pytest.raises(ecosystem.Failure, match="no checkout"):
        refs(registry, None)


# --- the comparison tables (ECO-124) -----------------------------------------------


def _snapshot_repo(tmp_path: Path, name: str, members: dict[str, Any]) -> Path:
    directory = tmp_path / name
    directory.mkdir()
    _git(directory, "init", "-q", "-b", "develop")
    _commit(
        directory,
        {f"interface/{k}": json.dumps(v, sort_keys=True) for k, v in members.items()},
        "snapshot",
    )
    return directory


def test_comparison_tables_are_byte_identical_and_name_inconsistencies(
    tmp_path: Path,
) -> None:
    alpha = _snapshot_repo(
        tmp_path,
        "alpha",
        {
            "routes.json": {
                "schema": "alpha-routes/1",
                "apps": [
                    {
                        "name": "api",
                        "routes": [
                            {"path": "/", "kind": "http", "methods": ["GET"]},
                            {"path": "/api/v1/x", "kind": "http", "methods": ["GET"]},
                            {
                                "path": "/api/v1/hidden",
                                "kind": "http",
                                "methods": ["GET"],
                            },
                        ],
                    }
                ],
            },
            "openapi.json": {
                "openapi": "3.1.0",
                "info": {},
                "paths": {"/api/v1/x": {}},
            },
            "cli.json": {
                "schema": "alpha-cli/1",
                "programs": [
                    {
                        "name": "alpha",
                        "commands": [
                            {
                                "name": "data read",
                                "options": [
                                    {
                                        "name": "--limit",
                                        "type": "string",
                                        "required": False,
                                    }
                                ],
                            }
                        ],
                    }
                ],
            },
            "catalog.json": {
                "commands": [{"name": "data read"}, {"name": "store list"}]
            },
        },
    )
    beta = _snapshot_repo(
        tmp_path,
        "beta",
        {
            "routes.json": {
                "schema": "beta-routes/1",
                "apps": [
                    {
                        "name": "api",
                        "routes": [
                            {"path": "/health", "kind": "http", "methods": ["GET"]}
                        ],
                    }
                ],
            },
            "cli.json": {
                "schema": "beta-cli/1",
                "programs": [
                    {
                        "name": "beta",
                        "commands": [
                            {
                                "name": "beta",
                                "options": [
                                    {
                                        "name": "--limit",
                                        "type": "integer",
                                        "required": False,
                                    }
                                ],
                            }
                        ],
                    }
                ],
            },
        },
    )
    targets = [
        conformance.Target({"name": "Beta"}, conformance.Tree(beta, "HEAD")),
        conformance.Target({"name": "Alpha"}, conformance.Tree(alpha, "HEAD")),
    ]
    vocabulary = {"options": [{"names": ["--limit"], "type": {"--limit": "integer"}}]}
    first = conformance.comparison_tables(targets, "--candidate 9", vocabulary)
    second = conformance.comparison_tables(targets[::-1], "--candidate 9", vocabulary)
    assert first == second
    api, cli = first["docs/API_COMPARISON.md"], first["docs/CLI_COMPARISON.md"]
    commit = _git(alpha, "rev-parse", "HEAD")[:12]
    assert f"| Alpha | `HEAD` | `{commit}` |" in api
    assert "| Alpha | api | http | GET | `/` | no |" in api  # a page route
    assert (
        "- Alpha: `/api/v1/hidden` serves the API but is absent from its OpenAPI" in api
    )
    assert "- Alpha: no `/health` route (AGI-6.11)" in api
    assert "| Alpha | cli | `alpha data read` | --limit |" in cli
    assert (
        "- Alpha: catalog operation `store list` has no CLI command of that name" in cli
    )
    assert (
        "- `--limit` has different types across tools: Alpha string, Beta integer"
        in cli
    )
    assert "- `--limit` is a shared option of type integer (AGI-3.4)" in cli


# --- baselines (ECO-123): known findings only shrink ------------------------------


def _finding(
    project: str, stable: str, *, outside: bool = False
) -> conformance.Finding:
    return conformance.Finding(
        project=project,
        rule="NC-COPIES",
        id=stable,
        code="missing_copy",
        place=f"HEAD:{stable}",
        standard="DEV-15.6",
        message="m",
        outside=outside,
    )


def _entry(project: str, stable: str) -> conformance.BaselineEntry:
    return conformance.BaselineEntry(
        project, "NC-COPIES", stable, "missing_copy", "the step that adds the copy"
    )


def _envelope(
    findings: list[conformance.Finding],
    baselines: dict[str, list[conformance.BaselineEntry]],
    projects: list[str],
    *,
    every: bool,
) -> tuple[dict[str, Any], int]:
    outcome = conformance.compare(findings, baselines, projects)
    document = {
        "schema": "nogat-conformance/1",
        "projects": [{"name": p} for p in projects],
        "findings": [],
    }
    return conformance.result_envelope(
        document, findings, report=False, version="0", outcome=outcome, every=every
    )


def test_a_new_finding_fails_a_known_one_does_not() -> None:
    baselines = {"Alpha": [_entry("Alpha", "tokens.css")]}
    known = [_finding("Alpha", "tokens.css")]
    assert _envelope(known, baselines, ["Alpha"], every=False)[1] == 0
    assert _envelope(known, baselines, ["Alpha"], every=True)[1] == 0
    new = [*known, _finding("Alpha", "error-1.schema.json")]
    envelope, code = _envelope(new, baselines, ["Alpha"], every=False)
    assert code == 11 and envelope["items"][0]["status"] == "failed"


def test_a_stale_entry_is_to_remove_and_fails_only_the_run_on_every_project() -> None:
    baselines = {"Alpha": [_entry("Alpha", "tokens.css")]}
    outcome = conformance.compare([], baselines, ["Alpha"])
    assert outcome.stale == baselines["Alpha"]
    assert _envelope([], baselines, ["Alpha"], every=False)[1] == 0
    envelope, code = _envelope([], baselines, ["Alpha", "Beta"], every=True)
    assert code == 10 and envelope["status"] == "partial"
    # A project not checked never makes its entries stale.
    assert conformance.compare([], baselines, ["Beta"]).stale == []


def test_outside_findings_are_listed_never_fail_nor_match_a_baseline() -> None:
    baselines = {"Retman": [_entry("Retman", "x")]}
    outside = [_finding("Retman", "x", outside=True)]
    outcome = conformance.compare(outside, baselines, ["Retman"])
    assert outcome.outside == outside and outcome.known == []
    assert outcome.stale == baselines["Retman"]
    inside = [_finding("Retman", "y")]
    assert _envelope(inside, {}, ["Retman"], every=True)[1] == 11
    assert _envelope(outside, {}, ["Retman"], every=True)[1] == 0


def test_baseline_file_round_trip_and_refusals() -> None:
    entries = [_entry("Alpha", "b"), _entry("Alpha", "a")]
    text = conformance.baseline_text("Alpha", entries)
    assert text == conformance.baseline_text("Alpha", entries[::-1])
    assert conformance.read_baseline("Alpha", text) == sorted(entries)
    assert conformance.read_baseline("Alpha", None) == []
    with pytest.raises(conformance.ConformanceError, match="not a baseline of Beta"):
        conformance.read_baseline("Beta", text)
    nameless = text.replace("the step that adds the copy", " ")
    with pytest.raises(conformance.ConformanceError, match="names nothing"):
        conformance.read_baseline("Alpha", nameless)


def test_write_baseline_adds_only_the_named_current_findings() -> None:
    findings = [_finding("Alpha", "a"), _finding("Alpha", "b"), _finding("Beta", "a")]
    entries = conformance.write_baseline_entries(
        "Alpha", [], findings, [("NC-COPIES", "a")], "the copy's step"
    )
    assert [(e.project, e.id, e.remove_with) for e in entries] == [
        ("Alpha", "a", "the copy's step")
    ]
    with pytest.raises(conformance.ConformanceError) as error:
        conformance.write_baseline_entries(
            "Alpha", [], findings, [("NC-COPIES", "zzz")], "x"
        )
    assert error.value.code == "not_found"
    with pytest.raises(conformance.ConformanceError):
        conformance.write_baseline_entries("Alpha", [], findings, [], " ")


def test_main_one_project_run_writes_baseline_then_reports_stale(
    project_repo: Path,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    root = tmp_path / "Nogat"
    root.mkdir()
    (root / "pyproject.toml").write_text('[project]\nversion = "0"\n')
    monkeypatch.setenv("NOGAT_WORKSPACE", str(project_repo.parent))
    monkeypatch.setattr(ecosystem, "ROOT", root)
    # Kartograf's registry entry has other findings (copies); one rule keeps
    # the test on the baseline.
    base = ["conformance", "--project", "Kartograf", "--ref", "HEAD~1"]
    base += ["--rule", "NC-SCHEMA"]
    code, _ = _main(
        [
            *base,
            "--write-baseline",
            "--entry",
            "NC-SCHEMA:interface",
            "--remove-with",
            "the Kartograf snapshot step",
        ],
        capsys,
    )
    assert code == 0
    stored = json.loads((root / "conformance/baseline/Kartograf.json").read_text())
    assert stored["entries"] == [
        {
            "rule": "NC-SCHEMA",
            "id": "interface",
            "code": "no_snapshot",
            "remove_with": "the Kartograf snapshot step",
        }
    ]
    # At the snapshot commit the finding is gone: its entry is stale, the run passes.
    code, envelope = _main(
        [
            "conformance",
            "--project",
            "Kartograf",
            "--ref",
            "HEAD",
            "--rule",
            "NC-SCHEMA",
        ],
        capsys,
    )
    assert code == 0
    assert envelope["result"]["to_remove"][0]["id"] == "interface"
    # A run of another rule does not call the NC-SCHEMA entry stale.
    code, envelope = _main(
        [
            "conformance",
            "--project",
            "Kartograf",
            "--ref",
            "HEAD",
            "--rule",
            "NC-COPIES",
        ],
        capsys,
    )
    assert envelope["result"]["to_remove"] == []


def test_run_on_every_project_skips_a_private_project(
    project_repo: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setenv("NOGAT_WORKSPACE", str(project_repo.parent))
    _git(project_repo, "update-ref", "refs/remotes/origin/develop", "HEAD")
    registry = {
        "projects": [
            {"name": "Nogat", "profiles": ["hub"], "repo": "https://x/Nogat"},
            {**ENTRY, "repo": "https://github.com/Daldek/Kartograf"},
            {
                "name": "Latarnik",
                "profiles": ["app"],
                "visibility": "private",
                "repo": "https://github.com/Daldek/Latarnik",
            },
        ]
    }
    targets = ecosystem.conformance_targets(
        registry, project=None, ref=None, candidate=None
    )
    assert [t.name for t in targets] == ["Kartograf"]


# --- NC-SCHEMA, NC-ERR, NC-PARITY and NC-PINS: one violation, one rule -------------

CLEAN_ENTRY: dict[str, Any] = {
    "name": "Gamma",
    "profiles": [],
    "interfaces": {"cli": "gamma", "mcp": "gamma mcp"},
}
CLEAN_MEMBERS: dict[str, Any] = {
    "cli.json": {
        "schema": "gamma-cli/1",
        "programs": [
            {
                "name": "gamma",
                "commands": [{"name": "data read", "options": []}],
            }
        ],
    },
    "mcp.json": {
        "schema": "gamma-mcp/1",
        "tools": [{"name": "gamma_data_read", "inputSchema": {"type": "object"}}],
    },
    "errors.json": {
        "schema": "gamma-errors/1",
        "errors": [
            {"code": "not_found", "exit_code": 3, "http_status": 404},
            {"code": "validation_error"},
        ],
    },
}


def _gamma(
    tmp_path: Path,
    members: dict[str, Any] | None = None,
    *,
    unexplained: str | None = None,
) -> conformance.Tree:
    members = CLEAN_MEMBERS if members is None else members
    readme = "# Interface snapshot\n\nUnavailable members:\n\n" + "".join(
        f"- `{name}`: Not exposed by this fixture.\n"
        for name in conformance.MEMBERS
        if name not in members and name != unexplained
    )
    directory = tmp_path / "Gamma"
    directory.mkdir(parents=True)
    _git(directory, "init", "-q", "-b", "develop")
    files = {f"interface/{k}": json.dumps(v) for k, v in members.items()}
    files |= {"interface/README.md": readme, "scripts/nogat_cli.py": ""}
    _commit(directory, files, "snapshot")
    return conformance.Tree(directory, "HEAD")


def _rules_hit(
    tree: conformance.Tree,
    entry: dict[str, Any] = CLEAN_ENTRY,
    pins: list[conformance.Finding] | None = None,
) -> dict[str, set[str]]:
    rules = {**conformance.RULES, "NC-PINS": conformance.Pins(lambda: pins or [])}
    findings = conformance.check(
        [conformance.Target(entry, tree)], {"projects": [entry]}, rules=rules
    )
    hit: dict[str, set[str]] = {}
    for f in findings:
        hit.setdefault(f.rule, set()).add(f.code)
    return hit


def test_clean_fixture_passes_every_rule(tmp_path: Path) -> None:
    assert _rules_hit(_gamma(tmp_path)) == {}


def test_nc_schema_fails_alone(tmp_path: Path) -> None:
    assert _rules_hit(_gamma(tmp_path / "a", unexplained="routes.json")) == {
        "NC-SCHEMA": {"unexplained_absence"}
    }
    invalid = {**CLEAN_MEMBERS, "config.json": {"schema": "gamma-config/1"}}
    assert _rules_hit(_gamma(tmp_path / "b", invalid)) == {
        "NC-SCHEMA": {"invalid_snapshot"}
    }


def test_nc_err_fails_alone(tmp_path: Path) -> None:
    errors = {
        "schema": "gamma-errors/1",
        "errors": [
            {"code": "made_up"},
            {"code": "not_found", "exit_code": 4, "http_status": 404},
        ],
    }
    hit = _rules_hit(_gamma(tmp_path, {**CLEAN_MEMBERS, "errors.json": errors}))
    assert hit == {"NC-ERR": {"unregistered_code", "wrong_exit_code"}}


def test_nc_parity_fails_alone(tmp_path: Path) -> None:
    entry = {**CLEAN_ENTRY, "interfaces": {**CLEAN_ENTRY["interfaces"], "rest": "x"}}
    assert _rules_hit(_gamma(tmp_path / "a"), entry) == {
        "NC-PARITY": {"interface_missing"}
    }
    none = {**CLEAN_ENTRY, "interfaces": {**CLEAN_ENTRY["interfaces"], "rest": None}}
    assert _rules_hit(_gamma(tmp_path / "none"), none) == {}
    mcp = {
        "schema": "gamma-mcp/1",
        "tools": [
            {"name": "gamma_data_read", "inputSchema": {"type": "object"}},
            {"name": "gamma_store_wipe", "inputSchema": {"type": "object"}},
        ],
    }
    assert _rules_hit(_gamma(tmp_path / "b", {**CLEAN_MEMBERS, "mcp.json": mcp})) == {
        "NC-PARITY": {"mcp_without_cli"}
    }


def test_nc_parity_leaves_a_catalogued_project_to_its_own_tests(tmp_path: Path) -> None:
    mcp = {
        "schema": "gamma-mcp/1",
        "tools": [{"name": "gamma_store_wipe", "inputSchema": {"type": "object"}}],
    }
    catalog = {
        "schema": "gamma-commands/1",
        "tool": "gamma",
        "version": "1.0.0",
        "commands": [],
    }
    members = {**CLEAN_MEMBERS, "mcp.json": mcp, "catalog.json": catalog}
    assert "NC-PARITY" not in _rules_hit(_gamma(tmp_path, members))


def test_nc_pins_fails_alone(tmp_path: Path) -> None:
    pin = conformance.Finding(
        "Gamma",
        "NC-PINS",
        "pin:Kartograf",
        "path_pin",
        "pyproject.toml",
        "REL-5.1",
        "m",
    )
    other = conformance.Finding(
        "Delta",
        "NC-PINS",
        "pin:Kartograf",
        "path_pin",
        "pyproject.toml",
        "REL-5.1",
        "m",
    )
    assert _rules_hit(_gamma(tmp_path), pins=[pin, other]) == {"NC-PINS": {"path_pin"}}


def test_pins_findings_map_validate_deps_and_drift(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    from packaging.specifiers import SpecifierSet

    monkeypatch.setattr(ecosystem, "validate", lambda registry: ["bad entry"])
    monkeypatch.setattr(
        ecosystem,
        "declared",
        lambda registry, trees: (
            {
                "affine": {"Alpha": SpecifierSet("<3"), "Beta": SpecifierSet(">=3")},
                "numpy": {"Alpha": SpecifierSet(">=1"), "Beta": SpecifierSet(">=1")},
            },
            [],
        ),
    )
    monkeypatch.setattr(
        ecosystem,
        "copy_rows",
        lambda registry, root, trees: [
            ("Alpha", "schemas/nogat/a.json", "schemas/agent/a.json", "behind abc1234"),
            ("Alpha", "schemas/nogat/b.json", "schemas/agent/b.json", "current"),
        ],
    )
    monkeypatch.setattr(
        ecosystem,
        "pin_rows",
        lambda registry, trees: [
            ("Alpha", "Kartograf", "tag v1 (pyproject.toml)", "v2", "behind"),
            ("Retman", "Kartograf", "tag v1 (pyproject.toml)", "v2", "behind"),
            ("Beta", "Kartograf", "path (pyproject.toml)", "v2", "path"),
            ("Beta", "Obserwator", "commit abc (pyproject.toml)", "v2", "commit pin"),
        ],
    )
    registry: dict[str, Any] = {"outside_consumers": ["Retman"], "projects": []}
    found = ecosystem.pins_findings(registry, [])
    assert sorted((f.project, f.id, f.code, f.outside) for f in found) == [
        ("Alpha", "copy:schemas/nogat/a.json", "stale_copy", False),
        ("Alpha", "deps:affine", "range_conflict", False),
        ("Alpha", "pin:Kartograf", "behind_pin", False),
        ("Beta", "deps:affine", "range_conflict", False),
        ("Beta", "pin:Kartograf", "path_pin", False),
        ("Nogat", "validate:bad entry", "invalid_registry", False),
        ("Retman", "pin:Kartograf", "behind_pin", True),
    ]


def test_pins_findings_read_the_ref_not_the_working_tree(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The checkout sits on an old branch: the copy and the pin of the ref count."""
    root = tmp_path / "_nogat"
    schema = "schemas/agent/result-1.schema.json"
    for directory in (root, tmp_path / "Alpha", tmp_path / "Producer"):
        directory.mkdir()
        _git(directory, "init", "-q", "-b", "develop")
    _commit(root, {schema: "1\n"}, "old")
    _commit(root, {schema: "2\n"}, "new")
    _commit(tmp_path / "Producer", {"README.md": "x"}, "release")
    _git(tmp_path / "Producer", "tag", "v2.0.0")

    def files(copy: str, pin: str) -> dict[str, str]:
        source = f"producer @ git+https://github.com/Daldek/Producer.git@{pin}"
        return {
            "schemas/nogat/result-1.schema.json": copy,
            "pyproject.toml": f'[project]\ndependencies = ["{source}"]\n',
        }

    alpha = tmp_path / "Alpha"
    _commit(alpha, files("1\n", "v1.0.0"), "old")
    _git(alpha, "switch", "-q", "-c", "plan/stage-9")
    _commit(alpha, files("2\n", "v2.0.0"), "new")
    _git(alpha, "switch", "-q", "develop")
    monkeypatch.setenv("NOGAT_WORKSPACE", str(tmp_path))
    monkeypatch.setattr(ecosystem, "ROOT", root)
    monkeypatch.setattr(ecosystem, "validate", lambda registry: [])
    entry: dict[str, Any] = {
        "name": "Alpha",
        "profiles": ["tool"],
        "repo": "https://github.com/Daldek/Alpha",
        "distribution": {"pypi": None, "import_name": "alpha"},
        "python_manifests": ["pyproject.toml"],
        "depends_on": [
            {
                "project": "Producer",
                "kind": "runtime",
                "status": "active",
                "via": ["library"],
            }
        ],
    }
    producer = {
        "name": "Producer",
        "profiles": ["tool"],
        "repo": "https://github.com/Daldek/Producer",
        "distribution": {"pypi": None, "import_name": "producer"},
        "depends_on": [],
    }

    def found(ref: str) -> list[tuple[str, str]]:
        target = conformance.Target(entry, conformance.Tree(alpha, ref))
        registry = {"projects": [entry, producer]}
        return [(f.id, f.code) for f in ecosystem.pins_findings(registry, [target])]

    assert found("plan/stage-9") == []
    assert found("develop") == [
        ("copy:schemas/nogat/result-1.schema.json", "stale_copy"),
        ("pin:Producer", "behind_pin"),
    ]


ALPHA_AT = "alpha @ git+https://github.com/Daldek/Alpha@v1.0.0"
BUILT = '[build-system]\nrequires = ["hatchling>=1.27"]\n'
SOURCES = '[tool.uv.sources]\nalpha = { git = "https://github.com/Daldek/Alpha" }\n'


def _registered(name: str, **fields: Any) -> dict[str, Any]:
    return {
        "name": name,
        "profiles": ["tool"],
        "repo": f"https://github.com/Daldek/{name}",
        "distribution": {"pypi": None, "import_name": name.lower()},
        "python_manifests": ["pyproject.toml"],
        "depends_on": [],
        **fields,
    }


def _pins_of(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    files: dict[str, str],
    *,
    alpha: dict[str, Any] | None = None,
    outside: bool = False,
    set_backends: dict[str, str] | None = None,
) -> list[conformance.Finding]:
    """NC-PINS on Beta, holding `files`, beside Alpha, built by setuptools."""
    for name, held in (
        (
            "Alpha",
            {"pyproject.toml": '[build-system]\nrequires = ["setuptools>=77"]\n'},
        ),
        ("Beta", files),
    ):
        (tmp_path / name).mkdir()
        _git(tmp_path / name, "init", "-q", "-b", "develop")
        _commit(tmp_path / name, held, "x")
        _git(tmp_path / name, "update-ref", "refs/remotes/origin/develop", "HEAD")
    monkeypatch.setenv("NOGAT_WORKSPACE", str(tmp_path))
    monkeypatch.setattr(ecosystem, "validate", lambda registry: [])
    monkeypatch.setattr(ecosystem, "copy_rows", lambda registry, root, trees: [])
    beta = _registered("Beta")
    registry = {
        "projects": [_registered("Alpha", **(alpha or {})), beta],
        "outside_consumers": ["Beta"] if outside else [],
    }
    target = conformance.Target(beta, conformance.Tree(tmp_path / "Beta", "develop"))
    named = {name: Version(v) for name, v in (set_backends or {}).items()}
    return ecosystem.pins_findings(registry, [target], named)


@pytest.mark.parametrize(
    ("manifest", "places"),
    [
        (
            '[project]\ndependencies = ["alpha>=1,<2"]\n' + BUILT + SOURCES,
            "dependencies",
        ),
        (
            "[project.optional-dependencies]\n"
            f'maps = ["{ALPHA_AT}"]\nall = ["alpha[x]"]\nrain = ["nogat-alpha"]\n'
            + BUILT,
            "extra all, extra rain",
        ),
        (f'[project]\ndependencies = ["{ALPHA_AT}"]\n' + BUILT, None),
        # No package, so no metadata: the sources give the address.
        ('[project]\ndependencies = ["alpha>=1,<2"]\n' + SOURCES, None),
        (
            '[project]\ndependencies = ["alpha>=1"]\n'
            + BUILT
            + "[tool.uv]\npackage = false\n",
            None,
        ),
        ('[dependency-groups]\ndev = ["alpha"]\n' + BUILT + SOURCES, None),
        # Its own extras, and a package that is no project.
        (
            '[project.optional-dependencies]\nall = ["beta[x]", "alphabet"]\n' + BUILT,
            None,
        ),
    ],
)
def test_a_package_that_names_a_project_without_its_address_is_a_bare_sibling(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, manifest: str, places: str | None
) -> None:
    found = _pins_of(tmp_path, monkeypatch, {"pyproject.toml": manifest})

    assert [(f.id, f.code, f.standard) for f in found] == (
        [("bare:Alpha", "bare_sibling", "REL-5.1")] if places else []
    )
    assert all(f.message.startswith(f"{places}: ") for f in found)


def test_a_project_on_pypi_is_named_by_its_name_there_only(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    manifest = '[project]\ndependencies = ["nogat-alpha>=1,<2"]\n' + BUILT
    on_pypi = {"distribution": {"pypi": "nogat-alpha", "import_name": "alpha"}}
    (tmp_path / "a").mkdir()
    (tmp_path / "b").mkdir()

    named = {"pyproject.toml": manifest}
    assert _pins_of(tmp_path / "a", monkeypatch, named, alpha=on_pypi) == []
    named = {"pyproject.toml": manifest.replace("nogat-alpha", "alpha")}
    found = _pins_of(tmp_path / "b", monkeypatch, named, alpha=on_pypi)
    assert [f.code for f in found] == ["bare_sibling"]


@pytest.mark.parametrize(
    ("constraints", "found"),
    [
        (None, [("backends", "unconstrained_backend")]),
        # Alpha's backend counts too: Beta's lock may build Alpha.
        ('"hatchling==1.33.0"', [("backends", "unconstrained_backend")]),
        (
            '"hatchling==1.33.0", "setuptools>=84"',
            [("backends", "unconstrained_backend")],
        ),
        (
            '"hatchling==1.33.*", "setuptools==84.2.1"',
            [("backends", "unconstrained_backend")],
        ),
        (
            '"hatchling==1.33.0; python_version < \'3.13\'", "setuptools==84.2.1"',
            [("backends", "unconstrained_backend")],
        ),
        ('"hatchling==1.33", "setuptools==84.2.1"', []),
        (
            '"hatchling==1.33.0", "setuptools==80.9.0"',
            [("backend:setuptools", "other_backend")],
        ),
    ],
)
def test_a_locked_project_fixes_the_backends_the_candidate_names(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    constraints: str | None,
    found: list[tuple[str, str]],
) -> None:
    line = (
        f"[tool.uv]\nbuild-constraint-dependencies = [{constraints}]\n"
        if constraints
        else ""
    )
    files = {"pyproject.toml": BUILT + line, "uv.lock": ""}
    named = {"hatchling": "1.33.0", "setuptools": "84.2.1"}

    findings = _pins_of(tmp_path, monkeypatch, files, set_backends=named)

    assert [(f.id, f.code) for f in findings] == found


def test_an_outside_consumer_may_fix_another_backend_version(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    line = '[tool.uv]\nbuild-constraint-dependencies = ["setuptools==80.9.0"]\n'
    findings = _pins_of(
        tmp_path,
        monkeypatch,
        {"pyproject.toml": line, "uv.lock": ""},
        outside=True,
        set_backends={"setuptools": "84.2.1"},
    )
    assert [(f.code, f.outside) for f in findings] == [("other_backend", True)]


def test_a_project_without_a_lock_fixes_no_backend(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    assert _pins_of(tmp_path, monkeypatch, {"pyproject.toml": BUILT}) == []


# --- NC-HTTP and NC-DEPLOY ---------------------------------------------------------


def _http(path: str, *methods: str) -> dict[str, Any]:
    return {"kind": "http", "path": path, "methods": list(methods or ("GET",))}


def _served() -> dict[str, Any]:
    """The snapshot of a server that a tool calls: every rule of AGI §6 kept."""
    problem = {"content": {"application/problem+json": {}}, "description": "No."}
    ok = {"description": "Fine."}
    routes = [
        _http("/health", "GET", "HEAD"),
        _http("/docs"),
        _http("/ogcapi/collections/{id}/map/tiles/{set}"),
        _http("/api/v1/openapi.json"),
        _http("/api/v1/docs/"),
        _http("/api/v1/{rest:path}"),
        _http("/api/v1/data/read"),
        _http("/api/v1/data/write", "POST"),
        _http("/api/v1/jobs/{id}"),
    ]
    gui = [_http("/"), routes[0], _http("/api/admin/stats"), *routes[3:]]
    return {
        **CLEAN_MEMBERS,
        "routes.json": {
            "schema": "gamma-routes/1",
            "apps": [{"name": "api", "routes": routes}, {"name": "gui", "routes": gui}],
        },
        "openapi.json": {
            "openapi": "3.1.0",
            "info": {"title": "Gamma", "version": "1.0.0"},
            "servers": [{"url": "../v1"}],
            "paths": {
                "/data/read": {"get": {"responses": {"200": ok, "400": problem}}},
                "/data/write": {
                    "post": {
                        "security": [
                            {"Client": [], "Key": []},
                            {"Cookie": [], "C": []},
                        ],
                        "responses": {"200": ok, "401": problem},
                    }
                },
                "/jobs/{job_id}": {"get": {"responses": {"200": ok}}},
            },
            "components": {
                "securitySchemes": {
                    "Client": {"type": "http", "scheme": "bearer"},
                    "Key": {"type": "apiKey", "in": "header", "name": "X-API-Key"},
                    "Cookie": {"type": "apiKey", "in": "cookie", "name": "session"},
                    "C": {"type": "apiKey", "in": "header", "name": "X-CSRF"},
                }
            },
        },
        "config.json": {
            "schema": "gamma-config/1",
            "keys": {
                "port": {"secret": False, "default": 8123},
                "gui_port": {"secret": False, "default": 8124},
                "services": {
                    "secret": False,
                    "default": {
                        "delta": {"tool": "delta", "url": "https://delta.example.org"}
                    },
                },
                "GAMMA_API_KEY": {
                    "secret": True,
                    "files": ["keys/gamma-api.key", "GAMMA_API_KEY_FILE"],
                },
            },
        },
    }


SERVED_ENTRY: dict[str, Any] = {
    "name": "Gamma",
    "profiles": ["tool"],
    "interfaces": {"rest": "x", "ports": {"server": 8123, "gui": 8124}},
    "depends_on": [],
}
_SECRET: dict[str, Any] = {"secret": True}
# A server's required copies (NC-COPIES) have tests of their own.
SERVED_RULES = {k: v for k, v in conformance.RULES.items() if k != "NC-COPIES"}
CALLER: dict[str, Any] = {
    "name": "Delta",
    "profiles": ["tool"],
    "depends_on": [{"project": "Gamma", "via": ["rest"]}],
}


def _served_hits(tmp_path: Path, members: dict[str, Any]) -> dict[str, set[str]]:
    findings = conformance.check(
        [conformance.Target(SERVED_ENTRY, _gamma(tmp_path, members))],
        {"projects": [SERVED_ENTRY, CALLER]},
        rules=SERVED_RULES,
    )
    hit: dict[str, set[str]] = {}
    for f in findings:
        hit.setdefault(f.rule, set()).add(f.code)
    return hit


def test_a_conformant_server_passes_every_rule(tmp_path: Path) -> None:
    assert _served_hits(tmp_path, _served()) == {}


def _drop(app: dict[str, Any], path: str) -> list[dict[str, Any]]:
    app["routes"] = [r for r in app["routes"] if r["path"] != path]
    return list(app["routes"])


def _add(app: dict[str, Any], path: str) -> None:
    app["routes"].append(_http(path))


@pytest.mark.parametrize(
    ("code", "change"),
    [
        ("no_health", lambda a, o: _drop(a[1], "/health")),
        ("no_health", lambda a, o: a[0]["routes"][0].update(methods=["GET"])),
        (
            "no_openapi_route",
            lambda a, o: [_drop(x, "/api/v1/openapi.json") for x in a],
        ),
        ("foreign_prefix", lambda a, o: _add(a[0], "/internal/state")),
        ("foreign_prefix", lambda a, o: _add(a[0], "/api/feedback")),
        ("tiles_outside_ogcapi", lambda a, o: _add(a[1], "/api/tiles/{z}/{x}/{y}")),
        ("gui_route_in_api", lambda a, o: _add(a[1], "/api/v1/admin/stats")),
        ("undocumented_route", lambda a, o: _add(a[0], "/api/v1/data/secret")),
        ("servers_url", lambda a, o: o.pop("servers")),
        (
            "servers_url",
            lambda a, o: o.update(servers=[{"url": "/api/v1"}, {"url": "/"}]),
        ),
        # Right at the root, wrong behind a prefix.
        ("servers_url", lambda a, o: o.update(servers=[{"url": "/api/v1"}])),
        (
            "servers_url",
            lambda a, o: o.update(servers=[{"url": "https://x.org/api/v1"}]),
        ),
        (
            "repeated_prefix",
            lambda a, o: o["paths"].update(
                {"/api/v1/data/read": o["paths"].pop("/data/read")}
            ),
        ),
        ("unserved_path", lambda a, o: o["paths"].update({"/data/gone": {}})),
        (
            "method_differs",
            lambda a, o: o["paths"].update(
                {"/data/read": {"put": o["paths"]["/data/read"]["get"]}}
            ),
        ),
        # A served write that the document of the same path leaves out.
        (
            "method_differs",
            lambda a, o: a[0]["routes"].append(_http("/api/v1/data/read", "POST")),
        ),
        (
            "job_parameter",
            lambda a, o: o["paths"].update(
                {"/jobs/{id}": o["paths"].pop("/jobs/{job_id}")}
            ),
        ),
        (
            "undeclared_security",
            lambda a, o: o["paths"]["/data/write"]["post"].pop("security"),
        ),
        # Open by its own words, on a server whose every request needs the key.
        (
            "undeclared_security",
            lambda a, o: o["paths"]["/data/write"]["post"].update(security=[]),
        ),
        (
            "undeclared_security",
            lambda a, o: o["paths"]["/data/write"]["post"].update(security=[{}]),
        ),
        ("unknown_scheme", lambda a, o: o["components"]["securitySchemes"].pop("Key")),
        (
            "missing_csrf",
            lambda a, o: o["paths"]["/data/write"]["post"].update(
                security=[{"Cookie": []}]
            ),
        ),
        # The run key's header is no CSRF header.
        (
            "missing_csrf",
            lambda a, o: o["paths"]["/data/write"]["post"].update(
                security=[{"Cookie": [], "Key": []}]
            ),
        ),
        (
            "not_problem_json",
            lambda a, o: o["paths"]["/data/read"]["get"]["responses"].update(
                {"404": {"description": "No.", "content": {"application/json": {}}}}
            ),
        ),
        (
            "no_client_key",
            lambda a, o: o["components"]["securitySchemes"]["Client"].update(
                scheme="basic"
            ),
        ),
    ],
)
def test_nc_http_fails_alone(tmp_path: Path, code: str, change: Any) -> None:
    members = copy.deepcopy(_served())
    change(members["routes.json"]["apps"], members["openapi.json"])
    assert _served_hits(tmp_path, members) == {"NC-HTTP": {code}}


def test_a_server_nobody_calls_needs_no_client_key(tmp_path: Path) -> None:
    members = _served()
    del members["openapi.json"]["components"]["securitySchemes"]["Client"]
    security = members["openapi.json"]["paths"]["/data/write"]["post"]["security"]
    del security[0]["Client"]
    target = conformance.Target(SERVED_ENTRY, _gamma(tmp_path, members))
    registry = {"projects": [SERVED_ENTRY]}
    assert conformance.check([target], registry, rules=SERVED_RULES) == []


def test_an_open_sign_in_answers_401_without_a_scheme(tmp_path: Path) -> None:
    members = _served()
    document = members["openapi.json"]
    del document["components"]["securitySchemes"]["Client"]
    write = document["paths"]["/data/write"]["post"]
    write["security"] = []
    target = conformance.Target(SERVED_ENTRY, _gamma(tmp_path, members))
    registry = {"projects": [SERVED_ENTRY]}
    assert conformance.check([target], registry, rules=SERVED_RULES) == []


def test_a_route_that_lists_no_methods_answers_any(tmp_path: Path) -> None:
    members = _served()
    for app in members["routes.json"]["apps"]:
        for route in app["routes"]:
            route["methods"] = []
    assert _served_hits(tmp_path, members) == {}


def test_a_front_passes_on_the_document_of_its_computations(tmp_path: Path) -> None:
    routes = [_http("/health", "GET", "HEAD"), _http("/api/v1/server")]
    passing = _http("/api/v1/{path:path}")

    def hit(case: str, ports: dict[str, int], *paths: dict[str, Any]) -> Any:
        interfaces = {**CLEAN_ENTRY["interfaces"], "rest": "/api/v1", "ports": ports}
        app = {"name": "site", "routes": [*routes, *paths]}
        document = {"schema": "gamma-routes/1", "apps": [app]}
        members = {**CLEAN_MEMBERS, "routes.json": document}
        entry = {**CLEAN_ENTRY, "interfaces": interfaces}
        return _rules_hit(_gamma(tmp_path / case, members), entry)

    assert hit("front", {"front": 8100}, passing) == {}
    assert hit("alone", {"front": 8100}) == {"NC-HTTP": {"no_openapi_route"}}
    # A tool's catch-all answers 404 and passes nothing on.
    assert hit("tool", {"server": 8101}, passing) == {
        "NC-HTTP": {"no_openapi_route"},
        "NC-PARITY": {"interface_missing"},
    }


def test_a_deprecated_alias_stands_in_the_document(tmp_path: Path) -> None:
    members = _served()
    _add(members["routes.json"]["apps"][0], "/api/v1/data/former")
    assert _served_hits(tmp_path / "silent", members) == {
        "NC-HTTP": {"undocumented_route"}
    }
    members["openapi.json"]["paths"]["/data/former"] = {
        "get": {"deprecated": True, "responses": {"200": {"description": "Fine."}}}
    }
    assert _served_hits(tmp_path / "declared", members) == {}


@pytest.mark.parametrize(
    ("name", "files"),
    [
        ("GAMMA_FRONT_KEY", ["keys/gamma-front.key", "GAMMA_FRONT_KEY_FILE"]),
        # A provider's variable has no name of the tool; a `_KEY` may stay.
        ("ATLAS_KEY", ["keys/gamma-atlas-key.key", "ATLAS_KEY_FILE"]),
        ("ATLAS_KEY", ["keys/gamma-atlas.key", "GAMMA_ATLAS_KEY_FILE"]),
        ("ATLAS_LOGIN", ["keys/gamma-atlas-login.key", "ATLAS_LOGIN_FILE"]),
        # A setting's name, whose variable is <TOOL>_<KEY>.
        ("admin_api_key", ["keys/gamma-admin-api.key", "GAMMA_ADMIN_API_KEY_FILE"]),
        ("admin_api_key", ["keys/gamma-admin.key", "GAMMA_ADMIN_API_KEY_FILE"]),
    ],
)
def test_a_credential_names_its_own_two_files(
    tmp_path: Path, name: str, files: list[str]
) -> None:
    members = _served()
    members["config.json"]["keys"][name] = {"secret": True, "files": files}
    assert _served_hits(tmp_path, members) == {}


@pytest.mark.parametrize(
    ("code", "change"),
    [
        ("port_not_declared", lambda k: k.pop("gui_port")),
        ("port_differs", lambda k: k["port"].update(default=8070)),
        # One right name of the port hides no wrong one.
        (
            "port_differs",
            lambda k: (
                k.update(server_port=dict(k["port"])) or k["port"].update(default=8070)
            ),
        ),
        # A reader of the environment's value, alone or beside the file it names.
        ("credential_from_environment", lambda k: k["GAMMA_API_KEY"].pop("files")),
        # A reader of the named file only, without the fixed key file.
        (
            "no_fixed_key_file",
            lambda k: k.update(GAMMA_API_KEY_FILE=k.pop("GAMMA_API_KEY") and _SECRET),
        ),
        (
            "no_fixed_key_file",
            lambda k: k["GAMMA_API_KEY"]["files"].reverse(),
        ),
        # Another credential's file, first or second.
        (
            "no_fixed_key_file",
            lambda k: k["GAMMA_API_KEY"].update(
                files=["keys/gamma-front.key", "GAMMA_API_KEY_FILE"]
            ),
        ),
        (
            "no_fixed_key_file",
            lambda k: k["GAMMA_API_KEY"].update(
                files=["keys/gamma-api.key", "GAMMA_FRONT_KEY_FILE"]
            ),
        ),
        (
            "no_fixed_key_file",
            lambda k: k["GAMMA_API_KEY"].update(
                files=["keys/gamma-api-key.key", "GAMMA_API_KEY_FILE"]
            ),
        ),
        # The admin key's short name is no other credential's.
        (
            "no_fixed_key_file",
            lambda k: k["GAMMA_API_KEY"].update(
                files=["keys/gamma-admin.key", "GAMMA_API_KEY_FILE"]
            ),
        ),
        (
            "own_address",
            lambda k: k.update(delta_url={"secret": False, "default": "https://d.org"}),
        ),
        (
            "malformed_services",
            lambda k: k["services"]["default"]["delta"].pop("tool"),
        ),
        (
            "malformed_services",
            lambda k: k["services"]["default"]["delta"].update(tool=None),
        ),
        (
            "malformed_services",
            lambda k: k["services"]["default"]["delta"].update(url="https://u:p@d.org"),
        ),
    ],
)
def test_nc_deploy_fails_alone(tmp_path: Path, code: str, change: Any) -> None:
    members = copy.deepcopy(_served())
    change(members["config.json"]["keys"])
    assert _served_hits(tmp_path, members) == {"NC-DEPLOY": {code}}


# --- NC-NAMES and NC-UNITS ---------------------------------------------------------


def _with_options(*options: dict[str, Any]) -> dict[str, Any]:
    cli = {
        "schema": "gamma-cli/1",
        "programs": [
            {
                "name": "gamma",
                "commands": [{"name": "data read", "options": list(options)}],
            }
        ],
    }
    return {**CLEAN_MEMBERS, "cli.json": cli}


def _option(name: str, unit: str | None = None) -> dict[str, Any]:
    option: dict[str, Any] = {"name": name, "type": "string", "required": False}
    if unit is not None:
        option["unit"] = unit
    return option


def _program(name: str, *options: dict[str, Any]) -> dict[str, Any]:
    command = {"name": name, "options": list(options)}
    cli = {
        "schema": "gamma-cli/1",
        "programs": [{"name": "scripts.clean_up", "commands": [command]}],
    }
    return {**CLEAN_MEMBERS, "cli.json": cli}


def test_a_module_program_and_a_positional_keep_their_python_names(
    tmp_path: Path,
) -> None:
    members = _program("scripts.clean_up", _option("area_id"))
    assert _rules_hit(_gamma(tmp_path / "a", members)).get("NC-NAMES") is None
    other = _program("scripts.other_one", _option("--area_id"), _option("Area_Id"))
    findings = conformance.Names().check(
        conformance.Target(CLEAN_ENTRY, _gamma(tmp_path / "b", other)),
        conformance.Context({"projects": [CLEAN_ENTRY]}),
    )
    assert {f.id for f in findings} == {
        "cli:command:scripts.other_one",
        "cli:option:--area_id",
        "cli:option:Area_Id",
    }


def test_clean_names_and_units_pass(tmp_path: Path) -> None:
    members = _with_options(
        _option("--output-dir"),
        _option("--area-km2", "km2"),
        _option("--depth-mm", "mm"),
        _option("--latitude", "deg"),
        _option("--manning-n", "s/m^(1/3)"),
        _option("--flow-m3-per-s", "m3/s"),
        _option("--exceedance-percent", "%"),
        _option("--max-gap-days", "d"),
        _option("--last-years"),  # a count
        _option("--threshold"),  # in the unit of its series
        _option("--year"),  # beside the shared `--years`: another meaning
        _option("--series/--no-series"),
    )
    assert _rules_hit(_gamma(tmp_path, members)) == {}


@pytest.mark.parametrize(
    ("name", "code"),
    [
        ("--głębokość", "not_english"),
        ("--Output_Dir", "wrong_casing"),
        ("--outputdir", "near_duplicate"),
        ("--dir-output", "near_duplicate"),
    ],
)
def test_nc_names_fails_alone(tmp_path: Path, name: str, code: str) -> None:
    hit = _rules_hit(_gamma(tmp_path, _with_options(_option(name))))
    assert hit == {"NC-NAMES": {code}}


def test_nc_names_flags_a_deprecated_name(tmp_path: Path) -> None:
    vocabulary = {
        "options": [],
        "deprecated": [
            {
                "name": "--hietogram-type",
                "replaced_by": "--hyetograph-type",
                "rule": "AGI-1.6",
            }
        ],
    }
    tree = _gamma(tmp_path, _with_options(_option("--hietogram-type")))
    findings = conformance.Names(vocabulary).check(
        conformance.Target(CLEAN_ENTRY, tree), conformance.Context({})
    )
    assert [(f.code, f.standard) for f in findings] == [("deprecated_name", "AGI-1.6")]


@pytest.mark.parametrize(
    ("option", "code"),
    [
        (_option("--depth-furlong", "furlong"), "unknown_unit"),
        (_option("--area-km2"), "undeclared_unit"),
        (_option("--latitude", "°"), "unknown_unit"),
        (_option("--exceedance-percent", "percent"), "unknown_unit"),
        (_option("--direction-deg"), "undeclared_unit"),
        (_option("--storage-m3"), "undeclared_unit"),
        (_option("--exceedance-percent"), "undeclared_unit"),
        (_option("--flow-m3-per-s", "l/s"), "suffix_mismatch"),
        (_option("--gust-ms", "m/s"), "suffix_mismatch"),
        (_option("--flow-m3-per-s", "s"), "suffix_mismatch"),
        (_option("--slope-m-per-m", "m"), "suffix_mismatch"),
        (_option("--depth", "mm"), "missing_suffix"),
        (_option("--flow-m3s", "m3/s"), "missing_suffix"),
        (_option("--threshold", "m/s"), "missing_suffix"),
        (_option("--manning", "s/m^(1/3)"), "missing_suffix"),
    ],
)
def test_nc_units_fails_alone(
    tmp_path: Path, option: dict[str, Any], code: str
) -> None:
    assert _rules_hit(_gamma(tmp_path, _with_options(option))) == {"NC-UNITS": {code}}


# --- NC-CLI: the convention of the command line --------------------------------------


def _cli(*commands: dict[str, Any], program: str = "gamma") -> dict[str, Any]:
    return {
        "schema": "gamma-cli/1",
        "programs": [{"name": program, "commands": list(commands)}],
    }


def _command(name: str, *options: dict[str, Any], **more: Any) -> dict[str, Any]:
    return {"name": name, "options": list(options), **more}


def _switch(name: str, negative: str | None) -> dict[str, Any]:
    return {"name": name, "type": "boolean", "required": False, "negative": negative}


OLD = {"deprecated": True, "removed_in": "9.0.0"}
READ = _command("data read")


def test_nc_cli_passes_the_convention_and_names_in_their_time(tmp_path: Path) -> None:
    cli = _cli(
        _command("gamma"),
        _command("data"),
        _command(
            "data read",
            {**_option("--output-dir"), "short": "-o"},
            _switch("--hierarchy", "--no-hierarchy"),
            _switch("--force", None),
            {**_option("-r"), **OLD, "replaced_by": "--resolution"},
            {**_option("--first-year"), **OLD, "replaced_by": "--years"},
            {**_option("--flow-m3s"), **OLD, "replaced_by": "--flow-m3-per-s"},
        ),
        _command("data-read", _option("area"), **OLD, replaced_by="data read"),
        _command("server"),
        _command("mcp"),
    )
    assert _rules_hit(_gamma(tmp_path, {**CLEAN_MEMBERS, "cli.json": cli})) == {}


@pytest.mark.parametrize(
    ("commands", "code"),
    [
        ([_command("data read", _option("area"))], "positional"),
        (
            [_command("data read", {**_option("--resolution"), "short": "-r"})],
            "short_flag",
        ),
        ([_command("data read", {**_option("--output"), "short": "-o"})], "short_flag"),
        ([_command("data read", _option("--version"))], "wrong_type"),
        ([_command("data read", _switch("--hierarchy", None))], "no_pair"),
        ([_command("data read", _switch("--no-plots", None))], "no_pair"),
        ([READ, _command("data check")], "check_command"),
        ([READ, _command("reindex")], "no_group"),
        ([_command("data read", _option("--bbox"))], "no_crs"),
        ([_command("data read", _option("--x"), _option("--y"))], "no_crs"),
    ],
)
def test_nc_cli_fails_alone(
    tmp_path: Path, commands: list[dict[str, Any]], code: str
) -> None:
    members = {**CLEAN_MEMBERS, "cli.json": _cli(*commands)}
    assert _rules_hit(_gamma(tmp_path, members)) == {"NC-CLI": {code}}


@pytest.mark.parametrize(
    ("version", "removed_in", "codes"),
    [
        ("0.19.4", "0.20.0", set()),
        ("0.20.0", "0.20.0", {"window_ended"}),
        ("0.20.0.dev0", "0.20.0", {"window_ended"}),
        ("1.0", "0.20.0", {"window_ended"}),
        ("0.19.4", None, {"no_removed_in"}),
    ],
)
def test_nc_cli_reports_an_old_name_past_its_release_or_without_one(
    tmp_path: Path, version: str, removed_in: str | None, codes: set[str]
) -> None:
    old = {"deprecated": True, "replaced_by": "--years"}
    if removed_in is not None:
        old["removed_in"] = removed_in
    cli = _cli(_command("data read", {**_option("--first-year"), **old}))
    catalog = {
        "schema": "gamma-commands/1",
        "tool": "gamma",
        "version": version,
        "commands": [_operation()],
    }
    tree = _gamma(tmp_path, {"cli.json": cli, "catalog.json": catalog})
    findings = conformance.CommandLine().check(
        conformance.Target(CLEAN_ENTRY, tree), conformance.Context({})
    )
    assert {finding.code for finding in findings} == codes


@pytest.mark.parametrize(
    ("group", "profile", "code"),
    [
        ("jobs", "tool", {"reserved_group"}),
        ("jobs", "app", set()),
        ("docs", "app", {"reserved_group"}),
        ("server", "app", {"reserved_group"}),
    ],
)
def test_nc_cli_gives_the_group_jobs_to_an_app_alone(
    tmp_path: Path, group: str, profile: str, code: set[str]
) -> None:
    entry = {**CLEAN_ENTRY, "profiles": [profile]}
    in_cli = {"cli.json": _cli(READ, _command(f"{group} list"))}
    in_catalog = {
        "cli.json": _cli(READ, _command(f"{group} list")),
        "catalog.json": {
            "schema": "gamma-commands/1",
            "tool": "gamma",
            "commands": [_operation(), {**_operation(), "name": f"{group} list"}],
        },
    }
    for number, members in enumerate((in_cli, in_catalog)):
        tree = _gamma(tmp_path / str(number), members)
        findings = conformance.CommandLine().check(
            conformance.Target(entry, tree), conformance.Context({})
        )
        assert {finding.code for finding in findings} == code


def test_a_program_without_groups_and_a_module_need_none(tmp_path: Path) -> None:
    for number, cli in enumerate(
        (
            _cli(_command("gamma"), _command("backup"), _command("restore")),
            _cli(_command("scripts.clean"), program="scripts.clean"),
        )
    ):
        tree = _gamma(tmp_path / str(number), {**CLEAN_MEMBERS, "cli.json": cli})
        assert "NC-CLI" not in _rules_hit(tree)


def _operation(
    *options: dict[str, Any], writes: str = "none", **more: Any
) -> dict[str, Any]:
    return {
        "name": "data read",
        "options": [{"type": "string", **option} for option in options],
        "effects": {"writes": writes},
        **more,
    }


def _catalog_codes(tmp_path: Path, *operations: dict[str, Any]) -> set[str]:
    catalog = {
        "schema": "gamma-commands/1",
        "tool": "gamma",
        "commands": list(operations),
    }
    tree = _gamma(tmp_path, {"cli.json": _cli(READ), "catalog.json": catalog})
    findings = conformance.CommandLine().check(
        conformance.Target(CLEAN_ENTRY, tree), conformance.Context({})
    )
    return {finding.code for finding in findings}


def test_nc_cli_passes_a_catalog_that_keeps_the_convention(tmp_path: Path) -> None:
    operation = _operation(
        {"name": "input_file", "path_role": "input"},
        {"name": "geometry", "path_role": "input"},
        {"name": "run_dir", "path_role": "input"},
        {"name": "start", "format": "date"},
        {"name": "bbox", "unit": "deg"},
        {"name": "root", "one_of": "target"},
        {"name": "output_dir", "one_of": "target"},
        {"name": "check", "type": "boolean"},
        writes="add",
    )
    assert _catalog_codes(tmp_path / "a", operation) == set()
    # A computation needs no --check.
    assert _catalog_codes(tmp_path / "b", _operation()) == set()
    # A command that only reads a store names its root like one that writes it.
    root = _operation({"name": "root", "path_role": "input"})
    assert _catalog_codes(tmp_path / "c", root) == set()


@pytest.mark.parametrize(
    ("operation", "code"),
    [
        (_operation({"name": "version"}), "wrong_option_type"),
        (_operation({"name": "layer", "type": "boolean"}), "wrong_option_type"),
        (_operation({"name": "start"}), "no_format"),
        (_operation({"name": "bbox"}), "no_crs"),
        (
            _operation(
                {"name": "x", "type": "number"}, {"name": "y", "type": "number"}
            ),
            "no_crs",
        ),
        (_operation({"name": "dem", "path_role": "input"}), "path_name"),
        (_operation(writes="add"), "no_check"),
        (_operation({"name": "root"}, {"name": "output_dir"}), "outputs_together"),
    ],
)
def test_nc_cli_fails_alone_on_a_catalog(
    tmp_path: Path, operation: dict[str, Any], code: str
) -> None:
    assert _catalog_codes(tmp_path, operation) == {code}


def test_nc_cli_compares_the_operations_of_the_cli_and_the_catalog(
    tmp_path: Path,
) -> None:
    other = {**_operation(), "name": "data export"}
    assert _catalog_codes(tmp_path, other) == {"not_in_cli", "not_in_catalog"}


def test_nc_cli_lets_store_prune_alone_stay_out_of_the_catalog() -> None:
    found: list[str] = []
    cli = [{"name": name} for name in ("store prune", "store scan", "admin keys add")]

    def add(code: str, name: str, *_: str) -> None:
        found.append(f"{code}:{name}")

    conformance.CommandLine()._parity(cli, set(), add)

    assert found == ["not_in_catalog:store scan"]


# --- NC-DATA: the names of the data ---------------------------------------------------

RIVER = "gamma-river/1"
RIVER_ENTRY = {
    **CLEAN_ENTRY,
    "provides": [{"id": RIVER, "kind": "document", "summary": "A river."}],
}
VOCABULARY = {
    "data_fields": [
        {"name": "station_code", "old": ["station"]},
        {"name": "vertical_crs", "old": ["datum"]},
    ],
    "renamed_fields": [
        {"project": "Gamma", "fields": {"peak_c": "peak_degc"}},
        {"project": "Delta", "fields": {"calm_ms": "calm_m_per_s"}},
    ],
}


def _document(*fields: str, **more: Any) -> dict[str, Any]:
    return {"type": "object", "properties": {f: {} for f in fields}, **more}


def _data_findings(
    tmp_path: Path, schema: dict[str, Any] | None, **members: Any
) -> list[str]:
    tree = _gamma(tmp_path, {**CLEAN_MEMBERS, **members})
    files = {"src/delta/schemas/delta-lake-1.schema.json": json.dumps(CLOSED)}
    if schema is not None:
        files["src/gamma/schemas/gamma-river-1.schema.json"] = json.dumps(schema)
    _commit(tree.directory, files, "schemas")
    registry = {"providers": [{"id": "imgw"}, {"id": "cmems"}]}
    findings = conformance.Data(VOCABULARY).check(
        conformance.Target(RIVER_ENTRY, conformance.Tree(tree.directory, "HEAD")),
        conformance.Context(registry),
    )
    return sorted(finding.id for finding in findings)


CLOSED = _document("station", additionalProperties=False)


@pytest.mark.parametrize(
    "schema",
    [
        _document("station_code", "peak_degc", "flow_m3_per_s"),
        _document("station_code", "station", "peak_degc", "peak_c"),
        # Another project's old name, a count and milliseconds are no old names here.
        _document("calm_ms", "missing_hours", "duration_ms"),
        _document("elevation_m", "gauge_zero_m", "vertical_crs"),
        # The system stands once, above the objects with the heights.
        {
            **_document("vertical_crs"),
            "$defs": {"place": _document("elevation_min_m")},
        },
        {"type": "object", "properties": {"station": {"$ref": "#/$defs/station"}}},
    ],
    ids=["new", "both", "not-ours", "height", "system-above", "station-object"],
)
def test_nc_data_passes_the_names_of_the_model(
    tmp_path: Path, schema: dict[str, Any]
) -> None:
    assert _data_findings(tmp_path, schema) == []


@pytest.mark.parametrize(
    ("schema", "stable"),
    [
        (_document("station"), "old_name:station"),
        (_document("peak_c"), "old_name:peak_c"),
        (_document("flow_m3s"), "old_name:flow_m3s"),
        ({"items": [_document("datum")]}, "old_name:datum"),
        (_document("elevation_mean_m"), "no_vertical_crs:elevation_mean_m"),
        (_document(additionalProperties=False), f"closed_schema:{RIVER}"),
        (None, f"no_schema:{RIVER}"),
    ],
)
def test_nc_data_fails_alone(
    tmp_path: Path, schema: dict[str, Any] | None, stable: str
) -> None:
    assert _data_findings(tmp_path, schema) == [stable]


def test_nc_data_reads_the_server_s_documents(tmp_path: Path) -> None:
    components = {
        "Station": _document("station", "elevation_m"),
        "Place": _document("station_code", "vertical_crs"),
    }
    openapi = {"openapi": "3.1.0", "components": {"schemas": components}}
    assert _data_findings(tmp_path, _document(), **{"openapi.json": openapi}) == [
        "no_vertical_crs:elevation_m",
        "old_name:station",
    ]


def test_nc_data_reads_the_dataset_keys_and_result_ids_of_the_catalog(
    tmp_path: Path,
) -> None:
    keys = [
        "pl.imgw.hydro_daily",
        "eu.cmems.tide_gauge_hourly",
        "xx.cmems.latest",
        "xx.cmems.monthly",
        "pl.imgwpib.hydro_daily",
    ]
    operation = _operation(
        {"name": "dataset", "enum": [{"value": key} for key in keys]}
    )
    results = ["gamma-lake/1", "gamma-commands/1", "delta-lake/1"]
    catalog = {
        "schema": "gamma-commands/1",
        "tool": "gamma",
        "commands": [{**operation, "result": {"schema": result}} for result in results],
    }
    assert _data_findings(tmp_path, _document(), **{"catalog.json": catalog}) == [
        "dataset_key:pl.imgwpib",
        "dataset_key:xx.cmems",
        "no_schema:gamma-lake/1",
    ]


# --- NC-LIB and NC-CALLS: consumers against producers at their pins -----------------

KAPPA = {"name": "Kappa", "profiles": [], "interfaces": {"python": "kappa"}}
LAMBDA = {"name": "Lambda", "profiles": [], "interfaces": {}}
PRODUCER_SNAPSHOT = {
    "library.json": {
        "schema": "kappa-library/1",
        "exports": [
            {"name": "read", "signature": "(point: int) -> str"},
            {"name": "Store", "signature": "class Store()"},
        ],
        "modules": [
            {
                "name": "kappa.client",
                "exports": [{"name": "call", "signature": "() -> None"}],
            }
        ],
    },
    "catalog.json": {
        "schema": "kappa-commands/1",
        "tool": "kappa",
        "version": "1.0.0",
        "commands": [
            {
                "name": "stats trend",
                "options": [
                    {
                        "name": "alpha",
                        "type": "number",
                        "required": False,
                        "description": "level",
                    }
                ],
            }
        ],
    },
    "openapi.json": {
        "openapi": "3.1.0",
        "info": {"title": "kappa", "version": "1.0.0"},
        "paths": {"/api/v1/series/{station}": {"get": {}}},
    },
}


@pytest.fixture
def kappa(tmp_path: Path) -> Path:
    """Kappa: v0 before its snapshot, v1 with it."""
    directory = tmp_path / "Kappa"
    directory.mkdir()
    _git(directory, "init", "-q", "-b", "develop")
    _commit(directory, {"README.md": "x\n"}, "before")
    _git(directory, "tag", "v0")
    files = {f"interface/{k}": json.dumps(v) for k, v in PRODUCER_SNAPSHOT.items()}
    _commit(directory, files, "snapshot")
    _git(directory, "tag", "v1")
    return directory


def _consumer(tmp_path: Path, module: str, calls: dict[str, Any] | None = None) -> Path:
    calls = calls or {"schema": "lambda-calls/1", "commands": [], "rest": []}
    readme = "# Interface snapshot\n\nUnavailable members:\n\n" + "".join(
        f"- `{name}`: Not exposed by this fixture.\n"
        for name in conformance.MEMBERS
        if name != "calls.json"
    )
    directory = tmp_path / "Lambda"
    directory.mkdir(parents=True)
    _git(directory, "init", "-q", "-b", "develop")
    _commit(
        directory,
        {
            "src/lambda_/mod.py": module,
            "tests/test_mod.py": "from kappa.testing import fake\n",
            "interface/calls.json": json.dumps(calls),
            "interface/README.md": readme,
        },
        "consumer",
    )
    return directory


def _lib_hit(
    kappa: Path,
    consumer: Path,
    *,
    ref: str | None = "v1",
    program: str | None = None,
    outside: bool = False,
) -> tuple[dict[str, set[str]], list[conformance.Finding]]:
    def resolve(target: conformance.Target, producer: Any) -> conformance.Pin | None:
        if ref is None:
            return None
        return conformance.Pin("tag", ref, conformance.Tree(kappa, ref))

    def run(target: conformance.Target, producer: Any) -> conformance.Pin | None:
        if program is None:
            return None
        return conformance.Pin("release", program, conformance.Tree(kappa, program))

    registry = {
        "projects": [KAPPA, LAMBDA],
        "outside_consumers": ["Lambda"] if outside else [],
    }
    rules = {
        **conformance.RULES,
        "NC-PINS": conformance.Pins(lambda: []),
        "NC-LIB": conformance.Library(resolve),
        "NC-CALLS": conformance.Calls(resolve, run),
    }
    findings = conformance.check(
        [conformance.Target(LAMBDA, conformance.Tree(consumer, "HEAD"))],
        registry,
        rules=rules,
    )
    hit: dict[str, set[str]] = {}
    for f in findings:
        hit.setdefault(f.rule, set()).add(f.code)
    return hit, findings


CLEAN_MODULE = (
    "import kappa\nfrom kappa import read\n\n\ndef go():\n"
    "    return read(1), kappa.Store()\n"
)


def test_clean_consumer_passes_every_rule(kappa: Path, tmp_path: Path) -> None:
    assert _lib_hit(kappa, _consumer(tmp_path, CLEAN_MODULE))[0] == {}


@pytest.mark.parametrize(
    ("module", "code"),
    [
        ("from kappa import secret\n", "missing_name"),
        ("import kappa\nkappa.hidden()\n", "missing_name"),
        ("import kappa.internal\n", "private_module"),
        ("from kappa.store import Store\n", "private_module"),
        ("from kappa.client._http import get\n", "private_module"),
        ("from kappa.client import call, retry\n", "missing_name"),
        ("import kappa.client as c\nc.retry()\n", "missing_name"),
    ],
)
def test_nc_lib_fails_alone(
    kappa: Path, tmp_path: Path, module: str, code: str
) -> None:
    assert _lib_hit(kappa, _consumer(tmp_path, module))[0] == {"NC-LIB": {code}}


@pytest.mark.parametrize(
    "module",
    [
        "from kappa.client import call\n",
        "import kappa.client\n",
        "import kappa.client as c\nc.call()\n",
        "from kappa import client\n",
        "from kappa.client import *\nfrom kappa.client import __all__ as __all__\n",
    ],
)
def test_nc_lib_takes_a_module_the_producer_names_public(
    kappa: Path, tmp_path: Path, module: str
) -> None:
    assert _lib_hit(kappa, _consumer(tmp_path, module))[0] == {}


def test_nc_lib_undeclared_import_and_old_pin(kappa: Path, tmp_path: Path) -> None:
    consumer = _consumer(tmp_path, CLEAN_MODULE)
    assert _lib_hit(kappa, consumer, ref=None)[0] == {"NC-LIB": {"undeclared_import"}}
    assert _lib_hit(kappa, consumer, ref="v0")[0] == {"NC-LIB": {"old_pin"}}


def test_nc_lib_a_bare_import_needs_a_declared_dependency(
    kappa: Path, tmp_path: Path
) -> None:
    consumer = _consumer(tmp_path, "import kappa\n")
    assert _lib_hit(kappa, consumer)[0] == {}
    assert _lib_hit(kappa, consumer, ref=None)[0] == {"NC-LIB": {"undeclared_import"}}


def test_outside_consumer_old_pin_is_listed_and_does_not_fail(
    kappa: Path, tmp_path: Path
) -> None:
    consumer = _consumer(tmp_path / "a", CLEAN_MODULE)
    hit, findings = _lib_hit(kappa, consumer, ref="v0", outside=True)
    assert hit == {"NC-LIB": {"old_pin"}} and findings[0].outside
    _, code = conformance.result_envelope(
        {"projects": [{"name": "Lambda"}]}, findings, report=False, version="0"
    )
    assert code == 0
    missing = _consumer(tmp_path / "b", "from kappa import secret\n")
    hit, findings = _lib_hit(kappa, missing, outside=True)
    assert hit == {"NC-LIB": {"missing_name"}} and not findings[0].outside
    _, code = conformance.result_envelope(
        {"projects": [{"name": "Lambda"}]}, findings, report=False, version="0"
    )
    assert code == 11


def _calls(*commands: str, rest: tuple[str, str] | None = None) -> dict[str, Any]:
    return {
        "schema": "lambda-calls/1",
        "commands": [{"producer": "kappa", "line": line} for line in commands],
        "rest": [{"producer": "kappa", "method": m, "path": p} for m, p in [rest]]
        if rest
        else [],
    }


def test_clean_calls_pass(kappa: Path, tmp_path: Path) -> None:
    calls = _calls(
        "kappa stats trend --alpha 0.05 --json --lang pl",
        rest=("GET", "/api/v1/series/12345"),
    )
    assert _lib_hit(kappa, _consumer(tmp_path, CLEAN_MODULE, calls))[0] == {}


@pytest.mark.parametrize(
    ("calls", "code"),
    [
        (_calls("kappa stats seasonality --json"), "unknown_command"),
        (_calls("kappa stats trend --beta 1"), "unknown_option"),
        (_calls(rest=("POST", "/api/v1/series/1")), "unknown_route"),
        (_calls(rest=("GET", "/api/v1/stations")), "unknown_route"),
    ],
)
def test_nc_calls_fails_alone(
    kappa: Path, tmp_path: Path, calls: dict[str, Any], code: str
) -> None:
    hit, _ = _lib_hit(kappa, _consumer(tmp_path, CLEAN_MODULE, calls))
    assert hit == {"NC-CALLS": {code}}


def test_nc_calls_old_pin_and_unpinned(kappa: Path, tmp_path: Path) -> None:
    calls = _calls("kappa stats trend")
    consumer = _consumer(tmp_path, "x = 1\n", calls)
    assert _lib_hit(kappa, consumer, ref="v0")[0] == {"NC-CALLS": {"old_pin"}}
    assert _lib_hit(kappa, consumer, ref=None)[0] == {"NC-CALLS": {"unpinned_producer"}}


def test_nc_calls_checks_a_program_no_manifest_pins(
    kappa: Path, tmp_path: Path
) -> None:
    known = _consumer(tmp_path / "a", "x = 1\n", _calls("kappa stats trend"))
    assert _lib_hit(kappa, known, ref=None, program="v1")[0] == {}
    wrong = _consumer(tmp_path / "b", "x = 1\n", _calls("kappa stats trend --beta 1"))
    hit, findings = _lib_hit(kappa, wrong, ref=None, program="v1")
    assert hit == {"NC-CALLS": {"unknown_option"}} and not findings[0].outside
    # An outside consumer moves at its own pace: listed, never failing (ECO-123).
    hit, findings = _lib_hit(kappa, wrong, ref=None, program="v1", outside=True)
    assert hit == {"NC-CALLS": {"unknown_option"}} and findings[0].outside
    # At the version it pins, the same call fails.
    assert not _lib_hit(kappa, wrong, outside=True)[1][0].outside


@pytest.mark.parametrize(
    ("consumer", "ref", "via", "expected"),
    [
        ("Lambda", None, ["cli"], ("branch", "origin/develop")),
        ("Lambda", "plan/stage-9", ["cli", "file"], ("branch", "plan/stage-9")),
        ("Outer", "plan/stage-9", ["cli"], ("release", "v1")),
        ("Lambda", None, ["file"], None),
    ],
)
def test_the_version_of_a_program_a_consumer_runs(
    kappa: Path,
    monkeypatch: pytest.MonkeyPatch,
    consumer: str,
    ref: str | None,
    via: list[str],
    expected: tuple[str, str] | None,
) -> None:
    monkeypatch.setenv("NOGAT_WORKSPACE", str(kappa.parent))
    _git(kappa, "branch", "plan/stage-9")
    _git(kappa, "update-ref", "refs/remotes/origin/develop", "HEAD")
    producer = {**KAPPA, "repo": "https://github.com/Daldek/Kappa"}
    edge = {"project": "Kappa", "kind": "optional", "status": "active", "via": via}
    entry = {**LAMBDA, "name": consumer, "depends_on": [edge]}
    registry = {"projects": [producer, entry], "outside_consumers": ["Outer"]}
    resolve = ecosystem.program_resolver(registry, ref=ref, candidate=None)
    found = resolve(
        conformance.Target(entry, conformance.Tree(kappa, "HEAD")), producer
    )
    assert (None if found is None else (found.kind, found.value)) == expected
