"""Small interface readers, independent CLI and catalog, and snapshot output."""

from __future__ import annotations

import argparse
import json
import types
from collections.abc import Callable
from pathlib import Path
from types import SimpleNamespace
from typing import Annotated, Any, Literal, Optional, Union

import jsonschema
import pytest
from nogat_interface import (
    read_argparse,
    read_calls,
    read_catalog,
    read_cli,
    read_config,
    read_library,
    read_mcp,
    read_openapi,
    read_routes,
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
        {
            "name": "--force",
            "negative": None,
            "type": "boolean",
            "required": False,
            "default": False,
        },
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


def _options(cli: dict[str, Any], command: str) -> dict[str, dict[str, Any]]:
    commands = {entry["name"]: entry for entry in cli["programs"][0]["commands"]}
    return {option["name"]: option for option in commands[command]["options"]}


def test_an_option_has_its_short_flag_its_pair_and_its_old_names() -> None:
    root = argparse.ArgumentParser(prog="app")
    download = root.add_subparsers().add_parser("data").add_subparsers()
    command = download.add_parser("download")
    command.add_argument("-o", "--output-dir")
    command.add_argument("--hierarchy", action=argparse.BooleanOptionalAction)
    old = command.add_argument("--bbox-crs", help=argparse.SUPPRESS)
    old.old_names = {"--bbox-crs": "--crs"}  # type: ignore[attr-defined]
    pair = command.add_argument("--tree", action=argparse.BooleanOptionalAction)
    pair.old_names = {"--tree": "--hierarchy"}  # type: ignore[attr-defined]
    both = command.add_argument("--resolution", "-r")
    both.old_names = {"-r": "--resolution"}  # type: ignore[attr-defined]
    cli = read_argparse(
        root, "app", old_commands={"data get": "data download"}, removed_in="0.3.0"
    )
    VALIDATOR.validate({"schema": "nogat-interface/1", "members": _members(cli=cli)})

    options = _options(cli, "data download")
    assert options["--output-dir"]["short"] == "-o"
    assert options["--hierarchy"]["negative"] == "--no-hierarchy"
    replaced = {n: o["replaced_by"] for n, o in options.items() if o.get("deprecated")}
    assert replaced == {
        "--bbox-crs": "--crs",
        "--tree": "--hierarchy",
        "-r": "--resolution",
    }
    assert "short" not in options["--resolution"]
    assert {
        "name": "data get",
        "options": [],
        "deprecated": True,
        "replaced_by": "data download",
        "removed_in": "0.3.0",
    } in cli["programs"][0]["commands"]
    ends = {n for n, o in options.items() if o.get("removed_in") == "0.3.0"}
    assert ends == set(replaced)


def test_a_typer_toggle_is_a_pair_and_its_alias_an_old_name() -> None:
    info: Any = OptionInfo(param_decls=("--latitude", "--lat"))
    info.old_names = {"--lat": "--latitude"}

    def find(
        series: Annotated[bool, OptionInfo(param_decls=("--series/--no-series",))],
        latitude: float = info,
        main_only: Annotated[bool, OptionInfo(param_decls=("--main-only",))] = False,
    ) -> None:
        pass

    app = SimpleNamespace(
        registered_callback=None,
        registered_commands=[SimpleNamespace(name="find", callback=find)],
        registered_groups=[],
    )
    options = _options(read_typer(app, "app", program="app"), "app")
    assert options["--series"]["negative"] == "--no-series"
    assert options["--main-only"]["negative"] is None
    assert options["--lat"]["replaced_by"] == "--latitude"
    assert set(options) == {"--series", "--main-only", "--latitude", "--lat"}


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
        {
            "name": "--verbose",
            "negative": "--no-verbose",
            "type": "boolean",
            "required": False,
            "default": False,
        },
    ]
    assert commands["admin delete"]["options"] == [
        {
            "name": "--verbose",
            "negative": "--no-verbose",
            "type": "boolean",
            "required": False,
            "default": False,
        },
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
                    "negative": "--no-quiet",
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


type _Name = str
type _Pairs[T] = dict[T, T]


def test_library_lists_the_modules_named_public() -> None:
    def call() -> None: ...

    package = SimpleNamespace(__name__="app", __all__=["VERSION"], VERSION="1")
    client = SimpleNamespace(__name__="app.client", __all__=["call"], call=call)
    library = read_library(package, "app", modules=[client])
    assert library["modules"] == [
        {"name": "app.client", "exports": [{"name": "call", "signature": "() -> None"}]}
    ]
    members = {**_members(), "library.json": library}
    VALIDATOR.validate({"schema": "nogat-interface/1", "members": members})
    assert "modules" not in read_library(package, "app")
    foreign = SimpleNamespace(__name__="other.client", __all__=[])
    with pytest.raises(ValueError, match="no submodule of app"):
        read_library(package, "app", modules=[foreign])


def test_library_signatures_have_one_form_on_every_python() -> None:
    def fetch(
        mode: Optional[Literal["a", "b"]] = None,  # noqa: UP045
        rows: dict[str, Optional[Any]] = {},  # noqa: B006, UP045
        then: Callable[[int, Union[str, None]], None] | None = None,  # noqa: UP007
        root: Union[str, Path] = "x",  # noqa: UP007
        many: tuple[int, ...] = (),
        note: Annotated[Optional[int], "m"] = None,  # noqa: UP045
        alias: _Pairs[int] | _Name = "",
    ) -> Optional[list[Any]]:  # noqa: UP045
        raise NotImplementedError

    path = "pathlib.Path"
    library = read_library(SimpleNamespace(__all__=["fetch"], fetch=fetch), "app")
    assert library["exports"][0]["signature"] == (
        "(mode: Literal['a', 'b'] | None = None, rows: dict[str, Any | None] = {}, "
        "then: collections.abc.Callable[[int, str | None], None] | None = None, "
        f"root: str | {path} = 'x', many: tuple[int, ...] = (), "
        "note: Annotated[int | None, 'm'] = None, alias: _Pairs[int] | _Name = '') "
        "-> list[Any] | None"
    )
    unions = SimpleNamespace(__all__=["A", "B"], A=int | str, B=Union[int, str])  # noqa: UP007
    assert {e["signature"] for e in read_library(unions, "app")["exports"]} == {
        "constant: typing.Union"
    }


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


def test_catalog_reads_each_operation_when_the_full_answer_is_one_page() -> None:
    ops = [_operation("data read"), _operation("store list")]
    run, calls = _catalog_runner("app", ops, full_allowed=True)

    def paged(argv: list[str]) -> str:
        document = json.loads(run(argv))
        page: dict[str, Any] = {"total": 2, "truncated": False}
        if argv[-3:] == ["commands", "schema", "--json"]:
            body = document.get("result", document)
            body["commands"] = body["commands"][:1]
            page = {"total": 2, "truncated": True, "next_cursor": "MQ=="}
        document.get("result", document)["page"] = page
        return json.dumps(document)

    assert read_catalog(["app"], run=paged) == _catalog("app", ops)
    assert calls[-1] == (
        *("app", "commands", "schema"),
        *("--command", "store list", "--json"),
    )


def test_an_option_a_child_parser_defines_again_is_listed_once() -> None:
    parser = argparse.ArgumentParser(prog="app")
    parser.add_argument("--lang", default="en")
    child = parser.add_subparsers().add_parser("read")
    child.add_argument("--lang", default="pl")
    child.add_argument("--year", type=int)
    commands = read_argparse(parser, "app")["programs"][0]["commands"]
    options = next(c["options"] for c in commands if c["name"] == "read")
    assert [(o["name"], o["default"]) for o in options] == [
        ("--lang", "pl"),
        ("--year", None),
    ]


def test_a_path_is_written_alike_where_pathlib_is_a_package() -> None:
    """Python 3.13 keeps the classes of pathlib in `pathlib._local`."""
    local = type("Path", (), {"__module__": "pathlib._local"})

    def read(path: Any, default: Any = local) -> None: ...

    read.__annotations__ = {"path": local, "default": Any, "return": None}
    package = types.SimpleNamespace(__all__=["read"], read=read)
    (export,) = read_library(package, "app")["exports"]
    assert export["signature"] == (
        "(path: pathlib.Path, default: Any = pathlib.Path) -> None"
    )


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


# --- HTTP, MCP, configuration and calls readers -----------------------------------
# Starlette's route classes, by name: the reader duck-types them, as projects pass
# their real FastAPI or Starlette apps.


class Route:
    def __init__(self, path: str, methods: set[str], name: str = "") -> None:
        self.path, self.methods, self.name = path, methods, name


class WebSocketRoute:
    def __init__(self, path: str, name: str = "") -> None:
        self.path, self.name = path, name


class Mount:
    def __init__(
        self, path: str, routes: list[Any] | None = None, name: str = ""
    ) -> None:
        self.path, self.routes, self.name = path, routes or [], name


class _App:
    """A FastAPI-like app: a router and an OpenAPI that omits the GUI page."""

    def __init__(self) -> None:
        self.router = SimpleNamespace(
            routes=[
                Route("/api/v1/stations", {"GET", "HEAD"}, "stations"),
                Route("/", {"GET"}, "page_index"),  # include_in_schema=False
                Mount("/static", name="static"),  # StaticFiles: no routes
                Mount("/admin", [Route("/users", {"POST"}, "users")]),
                WebSocketRoute("/ws/jobs", "jobs"),
            ]
        )

    def openapi(self) -> dict[str, Any]:
        return {
            "openapi": "3.1.0",
            "info": {"title": "app", "version": "1.0.0"},
            "paths": {"/api/v1/stations": {"get": {"operationId": "stations"}}},
        }


def test_page_route_is_in_routes_and_not_in_openapi() -> None:
    app = _App()
    routes = read_routes({"api": app}, "app")
    openapi = read_openapi(app)
    VALIDATOR.validate(
        {
            "schema": "nogat-interface/1",
            "members": {**_members(), "routes.json": routes, "openapi.json": openapi},
        }
    )
    paths = {(entry["path"], entry["kind"]) for entry in routes["apps"][0]["routes"]}
    assert ("/", "http") in paths and "/" not in openapi["paths"]
    assert {
        ("/static", "mount"),
        ("/admin", "mount"),
        ("/admin/users", "http"),
    } <= paths
    assert ("/ws/jobs", "websocket") in paths
    stations = next(
        e for e in routes["apps"][0]["routes"] if e["path"] == "/api/v1/stations"
    )
    assert stations["methods"] == ["GET", "HEAD"]
    assert openapi == app.openapi() and openapi is not app.openapi()


def test_openapi_refuses_a_document_without_paths() -> None:
    with pytest.raises(ValueError, match="paths"):
        read_openapi({"openapi": "3.1.0", "info": {}})


class _Tool:
    """An MCP SDK ``Tool``: a pydantic model with ``model_dump``."""

    def __init__(self, **data: Any) -> None:
        self.data = data

    def model_dump(self, **_: Any) -> dict[str, Any]:
        return {key: value for key, value in self.data.items() if value is not None}


def test_mcp_tools_sorted_with_schemas_and_validated() -> None:
    tools = [
        _Tool(name="app_store_list", inputSchema={"type": "object"}, title=None),
        _Tool(
            name="app_data_read",
            description="Read data.",
            inputSchema={"type": "object", "properties": {"id": {"type": "string"}}},
            outputSchema={"type": "object"},
            annotations={"readOnlyHint": True},
            meta={"ignored": True},
        ),
    ]
    mcp = read_mcp(tools, "app")
    VALIDATOR.validate(
        {"schema": "nogat-interface/1", "members": {**_members(), "mcp.json": mcp}}
    )
    assert [tool["name"] for tool in mcp["tools"]] == [
        "app_data_read",
        "app_store_list",
    ]
    assert set(mcp["tools"][0]) == {
        "name",
        "description",
        "inputSchema",
        "outputSchema",
        "annotations",
    }
    with pytest.raises(ValueError, match="Duplicate"):
        read_mcp([tools[0], tools[0]], "app")
    with pytest.raises(ValueError, match="inputSchema"):
        read_mcp([{"name": "x"}], "app")


def _config_show(**keys: dict[str, Any]) -> str:
    return json.dumps(
        {
            "schema": "app-result/1",
            "status": "ok",
            "result": {
                "schema": "app-config/1",
                "keys": keys,
                "credentials": {"APP_TOKEN": "present", "APP_PASSWORD": "missing"},
            },
        }
    )


def test_config_keeps_defaults_marks_credentials_and_never_their_value() -> None:
    stdout = _config_show(
        root={"value": "/tmp/iso/data/app", "source": "default"},
        timeout={"value": 30, "source": "default"},
        mirrors={"value": ["/tmp/iso/cache/a"], "source": "default"},
    )
    config = read_config(
        stdout,
        "app",
        placeholders={"<home>": "/tmp/iso", "<data_dir>": "/tmp/iso/data"},
    )
    VALIDATOR.validate(
        {
            "schema": "nogat-interface/1",
            "members": {**_members(), "config.json": config},
        }
    )
    assert config["keys"] == {
        "APP_PASSWORD": {"secret": True},
        "APP_TOKEN": {"secret": True},
        "mirrors": {"secret": False, "default": ["<home>/cache/a"]},
        "root": {"secret": False, "default": "<data_dir>/app"},
        "timeout": {"secret": False, "default": 30},
    }
    assert "present" not in json.dumps(config)


def test_config_reads_settings_and_credentials_as_lists() -> None:
    files = ["keys/app-api.key", "APP_API_KEY_FILE"]
    document = {
        "schema": "app-config/1",
        "settings": [{"key": "lang", "value": "pl", "source": "default", "name": None}],
        "credentials": [{"name": "APP_API_KEY", "state": "missing", "files": files}],
    }
    assert read_config(document, "app")["keys"] == {
        "APP_API_KEY": {"secret": True, "files": files},
        "lang": {"secret": False, "default": "pl"},
    }


def test_config_keeps_the_files_of_a_credential_and_not_its_state() -> None:
    files = ["keys/app-api.key", "APP_API_KEY_FILE"]
    entry = {"state": "present", "files": files, "source": files[0], "hidden": False}
    document = {"keys": {}, "credentials": {"APP_API_KEY": entry}}
    config = read_config(document, "app")
    assert config["keys"] == {"APP_API_KEY": {"secret": True, "files": files}}
    members = {**_members(), "config.json": config}
    VALIDATOR.validate({"schema": "nogat-interface/1", "members": members})


def test_config_directories_that_are_one_path_keep_their_own_placeholders() -> None:
    """macOS has one directory for data and state (platformdirs)."""
    one = "/Users/x/Library/Application Support/nogat"
    stdout = _config_show(
        data_dir={"value": one, "source": "default"},
        state_dir={"value": one, "source": "default"},
        root={"value": one + "/app", "source": "default"},
        beside={"value": one + "-other", "source": "default"},
    )
    placeholders = {"<data_dir>": one, "<state_dir>": one}
    keys = read_config(stdout, "app", placeholders=placeholders)["keys"]
    assert {name: keys[name].get("default") for name in keys if name.islower()} == {
        "beside": one + "-other",
        "data_dir": "<data_dir>",
        "root": "<data_dir>/app",
        "state_dir": "<state_dir>",
    }


def test_config_paths_of_windows_are_written_as_everywhere() -> None:
    data = "C:\\Users\\x\\AppData\\Local\\nogat"
    stdout = _config_show(
        cache_dir={"value": data + "\\Cache", "source": "default"},
        root={"value": data + "\\app\\keys.json", "source": "default"},
    )
    placeholders = {"<data_dir>": data, "<cache_dir>": data + "\\Cache"}
    keys = read_config(stdout, "app", placeholders=placeholders)["keys"]
    assert keys["cache_dir"]["default"] == "<cache_dir>"
    assert keys["root"]["default"] == "<data_dir>/app/keys.json"


def test_config_refuses_a_key_not_at_its_default() -> None:
    stdout = _config_show(root={"value": "/srv/app", "source": "NOGAT_CONFIG"})
    with pytest.raises(ValueError, match="not its default"):
        read_config(stdout, "app")


def test_calls_sorted_deduplicated_and_validated() -> None:
    def hook() -> dict[str, Any]:
        return {
            "commands": [
                {"producer": "hydrolog", "line": "hydrolog stats mann-kendall --json"},
                {
                    "producer": "hydrolog",
                    "line": "hydrolog stats characteristic --json",
                },
                {"producer": "hydrolog", "line": "hydrolog stats mann-kendall --json"},
            ],
            "rest": [
                {"producer": "obserwator", "method": "get", "path": "/api/v1/series"}
            ],
        }

    calls = read_calls(hook, "app")
    VALIDATOR.validate(
        {"schema": "nogat-interface/1", "members": {**_members(), "calls.json": calls}}
    )
    assert [c["line"] for c in calls["commands"]] == [
        "hydrolog stats characteristic --json",
        "hydrolog stats mann-kendall --json",
    ]
    assert calls["rest"] == [
        {"producer": "obserwator", "method": "GET", "path": "/api/v1/series"}
    ]
    with pytest.raises(ValueError, match="start with /"):
        read_calls(
            lambda: {"rest": [{"producer": "x", "method": "GET", "path": "api"}]}, "app"
        )


def test_http_and_config_readers_write_byte_identical_snapshots(tmp_path: Path) -> None:
    app = _App()

    def members() -> dict[str, Any]:
        return {
            "openapi.json": read_openapi(app),
            "routes.json": read_routes({"gui": app, "api": app}, "app"),
            "config.json": read_config(
                _config_show(root={"value": "/x", "source": "default"}), "app"
            ),
            "calls.json": read_calls(lambda: {"commands": [], "rest": []}, "app"),
        }

    absent = dict.fromkeys(
        ("catalog.json", "cli.json", "mcp.json", "library.json", "errors.json"),
        "Not exposed by this fixture.",
    )
    outputs = []
    for run in ("one", "two"):
        directory = tmp_path / run
        write_interface(directory, members(), absent=absent)
        outputs.append(
            {path.name: path.read_bytes() for path in sorted(directory.iterdir())}
        )
    assert outputs[0] == outputs[1]
    routes = json.loads(outputs[0]["routes.json"])
    assert [entry["name"] for entry in routes["apps"]] == ["api", "gui"]


class _IncludedRouter:
    """FastAPI's lazy ``include_router()`` entry: a router and its prefix."""

    def __init__(self, prefix: str, routes: list[Any]) -> None:
        self.original_router = SimpleNamespace(routes=routes)
        self.include_context = SimpleNamespace(prefix=prefix)


def test_routes_of_a_lazily_included_router_carry_its_prefix() -> None:
    nested = _IncludedRouter("/series", [Route("/{station}", {"GET"}, "series")])
    router = SimpleNamespace(
        routes=[_IncludedRouter("/api/v1", [nested, Route("/health", {"GET"})])]
    )
    routes = read_routes({"api": router}, "app")["apps"][0]["routes"]
    assert [(entry["path"], entry["methods"]) for entry in routes] == [
        ("/api/v1/health", ["GET"]),
        ("/api/v1/series/{station}", ["GET"]),
    ]
