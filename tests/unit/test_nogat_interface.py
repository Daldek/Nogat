"""Small interface readers, independent CLI and catalog, and snapshot output."""

from __future__ import annotations

import argparse
import json
from collections.abc import Callable
from pathlib import Path
from types import SimpleNamespace
from typing import Annotated, Any

import jsonschema
import pytest
from nogat_interface import (
    read_argparse,
    read_catalog,
    read_cli,
    read_library,
    read_typer,
    write_interface,
)
from referencing import Registry, Resource

ROOT = Path(__file__).resolve().parents[2]
SCHEMAS = ROOT / "schemas"
SCHEMA = json.loads((SCHEMAS / "interface/interface-1.schema.json").read_text())
REGISTRY = Registry().with_resources(
    (contents["$id"], Resource.from_contents(contents))
    for contents in (
        json.loads((SCHEMAS / "agent" / name).read_text())
        for name in ("commands-1.schema.json", "error-1.schema.json")
    )
)
VALIDATOR = jsonschema.Draft202012Validator(SCHEMA, registry=REGISTRY)


@pytest.fixture
def parser() -> argparse.ArgumentParser:
    root = argparse.ArgumentParser(prog="app")
    root.add_argument("--config", default="local.toml")
    root.add_argument("--version", action="version", version="app 1.0.0")
    groups = root.add_subparsers(dest="group")
    lifecycle = groups.add_parser("lifecycle")
    lifecycle.add_subparsers(dest="verb").add_parser("restart").add_argument(
        "--force", action="store_true"
    )
    admin = groups.add_parser("admin")
    admin.add_subparsers(dest="verb").add_parser("users").add_argument(
        "--limit", type=int, default=25
    )
    producers = groups.add_parser("commands")
    producers.add_subparsers(dest="verb").add_parser("list").add_argument("--producer")
    return root


def test_argparse_reader_includes_lifecycle_admin_and_inherited_options(
    parser: argparse.ArgumentParser,
) -> None:
    cli = read_argparse(parser, "app")
    VALIDATOR.validate({"schema": "nogat-interface/1", "members": _members(cli=cli)})
    commands = {entry["name"]: entry for entry in cli["programs"][0]["commands"]}
    assert {"app", "lifecycle", "lifecycle restart", "admin", "admin users"} <= set(
        commands
    )
    assert commands["lifecycle restart"]["options"] == [
        {
            "name": "--config",
            "type": "string",
            "required": False,
            "default": "local.toml",
        },
        {"name": "--force", "type": "boolean", "required": False, "default": False},
    ]
    assert commands["admin users"]["options"][1]["type"] == "integer"
    assert all(
        option["name"] not in ("--help", "--version")
        for command in commands.values()
        for option in command["options"]
    )


class OptionInfo:
    def __init__(
        self, *, param_decls: tuple[str, ...] = (), is_eager: bool = False
    ) -> None:
        self.param_decls = param_decls
        self.is_eager = is_eager
        self.default = ...


class ArgumentInfo:
    def __init__(self) -> None:
        self.default = ...


def _typer_app() -> SimpleNamespace:
    def verbose(
        verbose: Annotated[bool, OptionInfo()] = False,
        version: Annotated[
            bool, OptionInfo(param_decls=("--version",), is_eager=True)
        ] = False,
    ) -> None:
        pass

    def serve(
        port: Annotated[int, OptionInfo(param_decls=("--listen-port",))] = 9000,
    ) -> None:
        pass

    class Context:
        pass

    def delete(ctx: Context, user: Annotated[str, ArgumentInfo()]) -> None:
        pass

    group = SimpleNamespace(
        registered_callback=None,
        registered_commands=[SimpleNamespace(name="delete", callback=delete)],
        registered_groups=[],
    )
    return SimpleNamespace(
        registered_callback=SimpleNamespace(callback=verbose),
        registered_commands=[SimpleNamespace(name="serve", callback=serve)],
        registered_groups=[SimpleNamespace(name="admin", typer_instance=group)],
    )


def test_typer_tree_keeps_group_callback_options_and_positionals() -> None:
    cli = read_typer(_typer_app(), "app", program="app")
    VALIDATOR.validate({"schema": "nogat-interface/1", "members": _members(cli=cli)})
    commands = {entry["name"]: entry for entry in cli["programs"][0]["commands"]}
    assert commands["serve"]["options"] == [
        {
            "name": "--listen-port",
            "type": "integer",
            "required": False,
            "default": 9000,
        },
        {"name": "--verbose", "type": "boolean", "required": False, "default": False},
    ]
    assert commands["admin delete"]["options"] == [
        {"name": "--verbose", "type": "boolean", "required": False, "default": False},
        {"name": "user", "type": "string", "required": True},
    ]


def test_typer_single_command_is_bare_program() -> None:
    def status(quiet: bool = False) -> None:
        pass

    app = SimpleNamespace(
        registered_callback=None,
        registered_commands=[SimpleNamespace(name=None, callback=status)],
        registered_groups=[],
    )
    assert read_typer(app, "app", program="app")["programs"][0]["commands"] == [
        {
            "name": "app",
            "options": [
                {
                    "name": "--quiet",
                    "type": "boolean",
                    "required": False,
                    "default": False,
                }
            ],
        }
    ]


def test_library_exports_functions_classes_constants_and_stable_defaults() -> None:
    def read(point: int, *, ordered: bool = True) -> str:
        return str(point)

    class Client:
        def __init__(self, address: str, *, retries: int = 2) -> None:
            self.address = address

    marker = object()

    def with_marker(value: object = marker) -> object:
        return value

    config_default = {"z": 2, "a": 1}

    def with_config(config: dict[str, int] = config_default) -> None:
        del config

    package = SimpleNamespace(
        __all__=["VERSION", "Client", "read", "with_marker", "with_config"],
        VERSION="1.2.0",
        Client=Client,
        read=read,
        with_marker=with_marker,
        with_config=with_config,
        private="not exported",
    )
    library = read_library(package, "app")
    VALIDATOR.validate(
        {"schema": "nogat-interface/1", "members": _members(library=library)}
    )
    signatures = {entry["name"]: entry["signature"] for entry in library["exports"]}
    assert list(signatures) == sorted(package.__all__)
    assert signatures["VERSION"] == "constant: builtins.str"
    assert signatures["Client"] == "class (address: str, *, retries: int = 2)"
    assert signatures["read"] == "(point: int, *, ordered: bool = True) -> str"
    assert signatures["with_marker"].endswith("= <builtins.object>) -> object")
    assert signatures["with_config"] == (
        "(config: dict[str, int] = {'a': 1, 'z': 2}) -> None"
    )
    assert "private" not in signatures


def _operation(name: str, tool: str = "app") -> dict[str, Any]:
    group, verb = name.split()
    return {
        "name": name,
        "operation_id": f"{tool}_{group}_{verb}",
        "function": f"{tool}.run",
        "summary": "Read data.",
        "description": "Read the data safely.",
        "options": [],
        "result": {"schema": f"{tool}-result/1", "cardinality": "single"},
        "effects": {
            "read_only": True,
            "writes": "none",
            "idempotent": True,
            "network": False,
            "destructive": False,
        },
        "check": None,
        "rules": ["Keep the original rule text."],
        "examples": [{"call": f"{tool} {name} --json", "result": {}}],
        "errors": [],
        "i18n": {"pl": {"summary": "Odczytaj dane."}},
        "custom_extension": {"preserve": [2, 1]},
    }


def _catalog(tool: str, operations: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "schema": f"{tool}-commands/1",
        "tool": tool,
        "version": "1.0.0",
        "commands": operations,
    }


def _catalog_runner(
    tool: str, operations: list[dict[str, Any]], *, full_allowed: bool
) -> tuple[Callable[[list[str]], str], list[tuple[str, ...]]]:
    calls: list[tuple[str, ...]] = []
    entries = [
        {
            "name": operation["name"],
            "operation_id": operation["operation_id"],
            "summary": operation["summary"],
            "read_only": True,
        }
        for operation in operations
    ]

    def envelope(document: dict[str, Any]) -> str:
        # Real tools print `<tool>-result/1` with the document under `result` (AGI-4.2).
        return json.dumps(
            {"schema": f"{tool}-result/1", "status": "ok", "result": document}
        )

    def run(argv: list[str]) -> str:
        calls.append(tuple(argv))
        if argv[-3:] == ["commands", "list", "--json"]:
            return envelope(
                {
                    "schema": f"{tool}-command-list/1",
                    "tool": tool,
                    "version": "1.0.0",
                    "commands": entries,
                }
            )
        assert argv[-1] == "--json"
        if "--command" in argv:
            operation = next(op for op in operations if op["name"] == argv[-2])
            return envelope(_catalog(tool, [operation]))
        assert full_allowed, "full schema must not be requested"
        return envelope(_catalog(tool, operations))

    return run, calls


def test_catalog_uses_full_answer_if_within_result_budget() -> None:
    ops = [_operation("data read"), _operation("store list")]
    run, calls = _catalog_runner("app", ops, full_allowed=True)
    result = read_catalog(["app"], run=run)
    assert result["commands"] == ops
    assert calls == [
        ("app", "commands", "list", "--json"),
        ("app", "commands", "schema", "--json"),
    ]
    VALIDATOR.validate(
        {"schema": "nogat-interface/1", "members": _members(catalog=result)}
    )


def test_catalog_enumerates_large_full_answer_without_losing_operation_fields() -> None:
    ops = [_operation("data read"), _operation("store list")]
    ops[1]["rules"] = ["large rule " * 150]
    run, calls = _catalog_runner("app", ops, full_allowed=True)
    result = read_catalog(["app"], max_result_chars=200, run=run)
    assert result == _catalog("app", ops)
    assert calls == [
        ("app", "commands", "list", "--json"),
        ("app", "commands", "schema", "--json"),
        ("app", "commands", "schema", "--command", "data read", "--json"),
        ("app", "commands", "schema", "--command", "store list", "--json"),
    ]
    VALIDATOR.validate(
        {"schema": "nogat-interface/1", "members": _members(catalog=result)}
    )


def test_catalog_requiring_command_never_calls_unavailable_full_endpoint() -> None:
    ops = [_operation("data read"), _operation("store list")]
    run, calls = _catalog_runner("app", ops, full_allowed=False)
    assert read_catalog(["app"], requires_command=True, run=run) == _catalog("app", ops)
    assert calls == [
        ("app", "commands", "list", "--json"),
        ("app", "commands", "schema", "--command", "data read", "--json"),
        ("app", "commands", "schema", "--command", "store list", "--json"),
    ]


def test_catalog_refuses_a_missing_operation_in_a_full_response() -> None:
    operations = [_operation("data read"), _operation("store list")]
    run, _ = _catalog_runner("app", operations, full_allowed=True)

    def incomplete(argv: list[str]) -> str:
        if argv[-3:] == ["commands", "schema", "--json"]:
            return json.dumps(_catalog("app", operations[:1]))
        return run(argv)

    with pytest.raises(ValueError, match="does not match commands list"):
        read_catalog(["app"], run=incomplete)


def test_catalog_refuses_wrong_operation_in_a_per_command_response() -> None:
    operations = [_operation("data read"), _operation("store list")]
    run, _ = _catalog_runner("app", operations, full_allowed=False)

    def wrong(argv: list[str]) -> str:
        if argv[-3:] == ["--command", "data read", "--json"]:
            return json.dumps(_catalog("app", [operations[1]]))
        return run(argv)

    with pytest.raises(ValueError, match="exactly the requested operation"):
        read_catalog(["app"], requires_command=True, run=wrong)


def test_application_cli_is_not_its_producer_catalog(
    parser: argparse.ArgumentParser,
) -> None:
    cli = read_cli("archiwista", argparse_programs={"archiwista": parser})
    operations = [_operation("store list", tool="kartograf")]
    run, _ = _catalog_runner("kartograf", operations, full_allowed=False)
    catalog = read_catalog(["kartograf"], requires_command=True, run=run)
    own_commands = {c["name"] for c in cli["programs"][0]["commands"]}
    assert own_commands >= {
        "commands list",
        "lifecycle restart",
        "admin users",
    }
    assert [c["name"] for c in catalog["commands"]] == ["store list"]
    assert "store list" not in own_commands
    with pytest.raises(ValueError, match="command-catalog document"):
        read_catalog(
            ["archiwista"],
            run=lambda _: json.dumps(
                {"items": [{"producer": "kartograf", "command": "store list"}]}
            ),
        )
    VALIDATOR.validate({"schema": "nogat-interface/1", "members": _members(cli=cli)})
    VALIDATOR.validate(
        {"schema": "nogat-interface/1", "members": _members(catalog=catalog)}
    )


def _members(
    *,
    cli: dict[str, Any] | None = None,
    library: dict[str, Any] | None = None,
    catalog: dict[str, Any] | None = None,
) -> dict[str, Any]:
    members = {
        f"{name}.json": {"absent": "Not exposed by this fixture."}
        for name in (
            "catalog",
            "cli",
            "mcp",
            "openapi",
            "routes",
            "library",
            "config",
            "errors",
            "calls",
        )
    }
    members.update(
        {
            name: value
            for name, value in (
                ("cli.json", cli),
                ("library.json", library),
                ("catalog.json", catalog),
            )
            if value is not None
        }
    )
    return members


def test_writer_is_byte_identical_and_documents_absent_members(
    tmp_path: Path, parser: argparse.ArgumentParser
) -> None:
    directory = tmp_path / "interface"
    cli = read_argparse(parser, "app")
    members = {"cli.json": cli}
    absent = {
        name: "This project has no such interface."
        for name in _members()
        if name != "cli.json"
    }
    write_interface(directory, members, absent=absent)
    before = {path.name: path.read_bytes() for path in directory.iterdir()}
    VALIDATOR.validate(
        {
            "schema": "nogat-interface/1",
            "members": {
                **{name: {"absent": reason} for name, reason in absent.items()},
                **{
                    name: json.loads((directory / name).read_text()) for name in members
                },
            },
        }
    )
    assert set(before) == {"cli.json", "README.md"}
    assert all(data.endswith(b"\n") for data in before.values())
    assert b"catalog.json" in before["README.md"]
    write_interface(directory, members, absent=absent)
    assert before == {path.name: path.read_bytes() for path in directory.iterdir()}
    write_interface(
        directory,
        {**members, "library.json": read_library(SimpleNamespace(__all__=[]), "app")},
        absent={
            name: reason for name, reason in absent.items() if name != "library.json"
        },
    )
    assert (directory / "library.json").is_file()
    write_interface(directory, members, absent=absent)
    assert not (directory / "library.json").exists()


def test_writer_rejects_unexplained_or_unknown_members(tmp_path: Path) -> None:
    absent = dict.fromkeys(_members(), "Not available.")
    with pytest.raises(ValueError, match="Every interface member"):
        write_interface(
            tmp_path / "interface", {}, absent={"extra.json": "Not available."}
        )
    with pytest.raises(ValueError, match="nonempty reason"):
        write_interface(
            tmp_path / "interface", {}, absent={**absent, "catalog.json": "   "}
        )
    assert not (tmp_path / "interface").exists()
