"""Contract examples for the snapshot format used by the conformance checker."""

from __future__ import annotations

import json
import subprocess
from copy import deepcopy
from pathlib import Path
from typing import Any

import conformance
import ecosystem
import jsonschema
import pytest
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
            )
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


def _nogat_root(tmp_path: Path, members: str) -> tuple[Path, Path]:
    """A Nogat checkout with an origin whose chore/candidate-91 holds members."""
    origin = tmp_path / "origin.git"
    root = tmp_path / "Nogat"
    root.mkdir()
    _git(root, "init", "-q", "-b", "develop")
    _commit(root, {"release-sets/candidate-90/members.toml": members}, "c90")
    subprocess.run(["git", "init", "-q", "--bare", str(origin)], check=True)
    _git(root, "remote", "add", "origin", str(origin))
    _git(root, "checkout", "-q", "-b", "chore/candidate-91")
    _commit(root, {"release-sets/candidate-91/members.toml": members}, "c91")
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
