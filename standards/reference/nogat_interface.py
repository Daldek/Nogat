"""Read and write the committed CLI, library and command-catalog interface.

Copy this reference module byte for byte into a project (DEV-15.6). It uses the
standard library only: projects with argparse need not install Typer, and Typer
projects need not install argparse wrappers. Pass the actual project CLI tree to
``read_argparse`` or ``read_typer``; ``commands list`` is a separate business
catalog and must never stand in for the project's own CLI (AGI-4.6). Projects
without a standalone CLI may omit ``cli.json`` with a reason in the README.

``write_interface`` accepts the nine member names, split between the documents
available and the absent members' nonempty reasons. A later reader can supply
other members without changing the writer. Nogat validates the assembled files
against its schema; the copied module has no dependency on that schema.
"""

from __future__ import annotations

import argparse
import enum
import inspect
import json
import subprocess
from collections.abc import Callable, Mapping, Sequence
from pathlib import Path
from types import NoneType
from typing import Annotated, Any, get_args, get_origin, get_type_hints

__all__ = [
    "FORMAT",
    "read_argparse",
    "read_catalog",
    "read_cli",
    "read_library",
    "read_typer",
    "write_interface",
]

FORMAT = "nogat-interface/1"
"""The version of the assembled snapshot (the individual members use /1)."""

_MEMBERS = frozenset(
    {
        "catalog.json",
        "cli.json",
        "mcp.json",
        "openapi.json",
        "routes.json",
        "library.json",
        "config.json",
        "errors.json",
        "calls.json",
    }
)
DEFAULT_RESULT_CHARS = 20_000  # DOC-1.7: default CLI/MCP result page.


def _json_default(value: Any) -> Any:
    """Keep CLI defaults JSON-safe without silently changing their meaning."""
    if isinstance(value, enum.Enum):
        return _json_default(value.value)
    if isinstance(value, Path):
        return str(value)
    if value is None or type(value) in (str, int, float, bool):
        return value
    if isinstance(value, (tuple, list)):
        return [_json_default(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _json_default(item) for key, item in value.items()}
    raise TypeError(f"No JSON representation of CLI default {type(value).__name__}")


def _option_type(annotation: Any) -> str:
    """Describe a CLI option without importing the project's CLI framework."""
    if get_origin(annotation) is Annotated:
        annotation = get_args(annotation)[0]
    if annotation in (bool, int, float, str):
        return {bool: "boolean", int: "integer", float: "number", str: "string"}[
            annotation
        ]
    if annotation is Path:
        return "string"
    if get_origin(annotation) in (list, tuple, set):
        return "array"
    args = [item for item in get_args(annotation) if item is not NoneType]
    if len(args) == 1:
        return _option_type(args[0])
    if isinstance(annotation, type) and issubclass(annotation, enum.Enum):
        return _option_type(type(next(iter(annotation)).value))
    return "string"


def _argparse_options(parser: argparse.ArgumentParser) -> list[dict[str, Any]]:
    """Options on this parser, not on its child subparsers."""
    options = []
    for action in parser._actions:
        if isinstance(
            action,
            (argparse._HelpAction, argparse._VersionAction, argparse._SubParsersAction),
        ):
            continue
        flags = action.option_strings
        name = next((flag for flag in flags if flag.startswith("--")), None)
        name = name or (flags[0] if flags else action.dest)
        kind = (
            "boolean"
            if isinstance(
                action,
                (
                    argparse._StoreTrueAction,
                    argparse._StoreFalseAction,
                    argparse.BooleanOptionalAction,
                ),
            )
            else "array"
            if action.nargs in ("*", "+") or isinstance(action, argparse._AppendAction)
            else _option_type(action.type)
        )
        option: dict[str, Any] = {
            "name": name,
            "type": kind,
            "required": bool(action.required),
        }
        if action.default is not argparse.SUPPRESS and not action.required:
            option["default"] = _json_default(action.default)
        if action.choices is not None:
            option["choices"] = sorted(
                (_json_default(value) for value in action.choices), key=str
            )
        unit = getattr(action, "unit", None)
        if unit:
            option["unit"] = unit
        options.append(option)
    return options


def read_argparse(
    parser: argparse.ArgumentParser, project: str, *, program: str | None = None
) -> dict[str, Any]:
    """Read every argparse parser node, including root, admin and lifecycle.

    ``program`` overrides ``parser.prog`` when the latter has an unstable path.
    Parent options are included on every executable descendant. Aliases in a
    subparser's choices are each included as an invocable command name.
    """
    executable = program or parser.prog
    commands: list[dict[str, Any]] = []

    def visit(
        current: argparse.ArgumentParser,
        parts: tuple[str, ...],
        inherited: list[dict[str, Any]],
    ) -> None:
        options = inherited + _argparse_options(current)
        commands.append(
            {
                "name": " ".join(parts) if parts else executable,
                "options": sorted(options, key=lambda x: x["name"]),
            }
        )
        for action in current._actions:
            if isinstance(action, argparse._SubParsersAction):
                for name, child in sorted(action.choices.items()):
                    visit(child, (*parts, name), options)

    visit(parser, (), [])
    return {
        "schema": f"{project}-cli/1",
        "programs": [
            {"name": executable, "commands": sorted(commands, key=lambda x: x["name"])}
        ],
    }


def _typer_options(callback: Callable[..., Any] | None) -> list[dict[str, Any]]:
    """Inspect Typer OptionInfo/ArgumentInfo without importing Typer or Click."""
    if callback is None:
        return []
    try:
        annotations = get_type_hints(callback, include_extras=True)
    except (NameError, TypeError):
        annotations = {}
    options: list[dict[str, Any]] = []
    for parameter in inspect.signature(callback).parameters.values():
        if parameter.kind in (parameter.VAR_KEYWORD, parameter.VAR_POSITIONAL):
            continue
        annotation = annotations.get(parameter.name, parameter.annotation)
        metadata = (
            get_args(annotation)[1:] if get_origin(annotation) is Annotated else ()
        )
        annotation = get_args(annotation)[0] if metadata else annotation
        context_name = (
            annotation.__name__ if isinstance(annotation, type) else str(annotation)
        )
        if context_name.rsplit(".", 1)[-1] == "Context":
            # click/typer inject the context; it is not a command-line option.
            continue
        info = next(
            (
                item
                for item in metadata
                if type(item).__name__ in ("OptionInfo", "ArgumentInfo")
            ),
            None,
        )
        if info is None and type(parameter.default).__name__ in (
            "OptionInfo",
            "ArgumentInfo",
        ):
            info = parameter.default
        is_argument = type(info).__name__ == "ArgumentInfo"
        default = parameter.default
        if default is info or default is parameter.empty:
            default = getattr(info, "default", parameter.empty)
        required = default is parameter.empty or default is Ellipsis
        if is_argument or (info is None and required):
            name = parameter.name.replace("_", "-")
        else:
            declarations = getattr(info, "param_decls", ()) or ()
            long_flag = next(
                (decl for decl in declarations if decl.startswith("--")), None
            )
            name = long_flag or f"--{parameter.name.replace('_', '-')}"
            if name == "--version" and getattr(info, "is_eager", False):
                # Like argparse's version action: prints and exits, not an option.
                continue
        option: dict[str, Any] = {
            "name": name,
            "type": _option_type(annotation),
            "required": required,
        }
        if not required:
            option["default"] = _json_default(default)
        unit = getattr(info, "unit", None)
        if unit:
            option["unit"] = unit
        options.append(option)
    return options


def read_typer(app: Any, project: str, *, program: str) -> dict[str, Any]:
    """Read a Typer tree including callbacks, nested groups and all commands.

    A single Typer command without a callback is the bare executable. Typer's
    registration objects provide the callbacks/metadata; no help output is
    parsed, so the reader does not depend on console width or locale.
    """
    commands: list[dict[str, Any]] = []
    single = (
        not app.registered_callback
        and len(app.registered_commands) == 1
        and not app.registered_groups
    )

    def visit(
        current: Any, parts: tuple[str, ...], inherited: list[dict[str, Any]]
    ) -> None:
        callback = getattr(current.registered_callback, "callback", None)
        options = inherited + _typer_options(callback)
        if not (single and not parts):
            commands.append(
                {
                    "name": " ".join(parts) if parts else program,
                    "options": sorted(options, key=lambda x: x["name"]),
                }
            )
        for command in current.registered_commands:
            fn = command.callback
            name = command.name or fn.__name__.replace("_", "-")
            child_parts = parts if single and not parts else (*parts, name)
            commands.append(
                {
                    "name": " ".join(child_parts) if child_parts else program,
                    "options": sorted(
                        options + _typer_options(fn), key=lambda x: x["name"]
                    ),
                }
            )
        for group in current.registered_groups:
            if not group.name:
                raise ValueError("A Typer group must have a CLI name")
            visit(group.typer_instance, (*parts, group.name), options)

    visit(app, (), [])
    return {
        "schema": f"{project}-cli/1",
        "programs": [
            {"name": program, "commands": sorted(commands, key=lambda x: x["name"])}
        ],
    }


def read_cli(
    project: str,
    *,
    argparse_programs: Mapping[str, argparse.ArgumentParser] | None = None,
    typer_programs: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Collect separate executable trees into one project's own ``cli.json``."""
    argparse_programs = argparse_programs or {}
    typer_programs = typer_programs or {}
    overlap = argparse_programs.keys() & typer_programs.keys()
    if overlap:
        raise ValueError(f"CLI program registered twice: {sorted(overlap)}")
    programs = [
        read_argparse(parser, project, program=name)["programs"][0]
        for name, parser in argparse_programs.items()
    ] + [
        read_typer(app, project, program=name)["programs"][0]
        for name, app in typer_programs.items()
    ]
    return {
        "schema": f"{project}-cli/1",
        "programs": sorted(programs, key=lambda x: x["name"]),
    }


class _StableDefault:
    """Render arbitrary defaults by type, not a process-local memory address."""

    def __init__(self, value: Any) -> None:
        self.value = value

    def __repr__(self) -> str:
        value = self.value
        if value is None or type(value) in (str, bool, int, float, bytes):
            return repr(value)
        if isinstance(value, enum.Enum):
            return f"{type(value).__module__}.{type(value).__qualname__}.{value.name}"
        if isinstance(value, type):
            return f"{value.__module__}.{value.__qualname__}"
        if isinstance(value, dict):
            entries = sorted(
                (repr(_StableDefault(key)), repr(_StableDefault(item)))
                for key, item in value.items()
            )
            return "{" + ", ".join(f"{key}: {item}" for key, item in entries) + "}"
        if isinstance(value, (set, frozenset)):
            values = sorted(repr(_StableDefault(item)) for item in value)
            if not values:
                return "set()" if isinstance(value, set) else "frozenset()"
            items = "{" + ", ".join(values) + "}"
            return items if isinstance(value, set) else f"frozenset({items})"
        if isinstance(value, (tuple, list)):
            opening, closing = ("(", ")") if isinstance(value, tuple) else ("[", "]")
            elements = ", ".join(repr(_StableDefault(item)) for item in value)
            if isinstance(value, tuple) and len(value) == 1:
                elements += ","
            return opening + elements + closing
        kind = type(value)
        return f"<{kind.__module__}.{kind.__qualname__}>"


def _signature(value: Any) -> str:
    """Render a stable signature without repr(object) process addresses."""
    try:
        signature = inspect.signature(value, eval_str=True)
    except (NameError, ValueError, TypeError):
        try:
            signature = inspect.signature(value)
        except (ValueError, TypeError):
            return "class" if inspect.isclass(value) else "callable"
    parameters = [
        param.replace(default=_StableDefault(param.default))
        if param.default is not param.empty
        else param
        for param in signature.parameters.values()
    ]
    if inspect.isclass(value):
        signature = signature.replace(return_annotation=inspect.Signature.empty)
    rendered = str(signature.replace(parameters=parameters))
    return f"class {rendered}" if inspect.isclass(value) else rendered


def read_library(package: Any, project: str) -> dict[str, Any]:
    """Snapshot exactly a top-level package's ``__all__`` and its signatures.

    Classes have ``class (constructor signature)``; non-callable constants have
    ``constant: module.Type``. This avoids reading possibly secret constant
    values and distinguishes both from a function's callable signature.
    """
    names = list(package.__all__)
    if len(names) != len(set(names)):
        raise ValueError("Duplicate public name in __all__")
    exports = []
    for name in sorted(names):
        value = getattr(package, name)
        if callable(value):
            signature = _signature(value)
        else:
            kind = type(value)
            signature = f"constant: {kind.__module__}.{kind.__qualname__}"
        exports.append({"name": name, "signature": signature})
    return {"schema": f"{project}-library/1", "exports": exports}


COMMAND_TIMEOUT = 60.0


def _run_command(argv: list[str]) -> str:
    """Run the project's public JSON CLI without a shell or human help text."""
    return subprocess.run(
        argv,
        check=True,
        capture_output=True,
        stdin=subprocess.DEVNULL,
        encoding="utf-8",
        timeout=COMMAND_TIMEOUT,
    ).stdout


def _catalog_document(stdout: str) -> dict[str, Any]:
    document = json.loads(stdout)
    if (
        isinstance(document, dict)
        and str(document.get("schema", "")).endswith("-result/1")
        and isinstance(document.get("result"), dict)
    ):
        document = document["result"]
    if not isinstance(document, dict) or not isinstance(document.get("commands"), list):
        raise ValueError("Expected a command-catalog document with commands")
    return document


def read_catalog(
    executable: Sequence[str],
    *,
    requires_command: bool = False,
    max_result_chars: int = DEFAULT_RESULT_CHARS,
    run: Callable[[list[str]], str] = _run_command,
) -> dict[str, Any]:
    """Assemble complete ``catalog.json`` from a tool's public JSON commands.

    Discover operation names through ``commands list`` first. Try the full
    schema only if the tool supports it; when its stdout exceeds DOC-1.7,
    fetch each operation with ``--command '<group> <verb>'`` instead. Preserve
    every original operation field (including extensions), and reject missing
    or mismatched operations rather than committing a partial catalog.
    ``executable`` may contain interpreter/module arguments (e.g. ``python -m
    package``). ``run`` is injectable for offline tests; the default uses
    ``subprocess.run`` and propagates command failures.
    """
    prefix = list(executable)
    listing = _catalog_document(run([*prefix, "commands", "list", "--json"]))
    names = [entry["name"] for entry in listing["commands"]]
    if len(names) != len(set(names)):
        raise ValueError("Duplicate operation names in commands list")
    catalog: dict[str, Any] | None = None
    if not requires_command:
        stdout = run([*prefix, "commands", "schema", "--json"])
        if len(stdout) <= max_result_chars:
            catalog = _catalog_document(stdout)
    if catalog is None:
        for name in names:
            response = _catalog_document(
                run([*prefix, "commands", "schema", "--command", name, "--json"])
            )
            operations = response["commands"]
            if len(operations) != 1 or operations[0].get("name") != name:
                raise ValueError(f"Expected exactly the requested operation: {name}")
            if catalog is None:
                catalog = {**response, "commands": []}
            elif {
                key: value for key, value in response.items() if key != "commands"
            } != {key: value for key, value in catalog.items() if key != "commands"}:
                raise ValueError("Command catalog metadata differs between operations")
            catalog["commands"].append(operations[0])
    if catalog is None:
        raise ValueError("Empty command list cannot form a full catalog")
    if (catalog.get("tool"), catalog.get("version")) != (
        listing.get("tool"),
        listing.get("version"),
    ):
        raise ValueError("Catalog and command-list tool/version differ")
    if sorted(operation["name"] for operation in catalog["commands"]) != sorted(names):
        raise ValueError("Full catalog does not match commands list")
    catalog["commands"].sort(key=lambda operation: operation["name"])
    return catalog


def write_interface(
    directory: Path,
    members: Mapping[str, Any],
    *,
    absent: Mapping[str, str],
) -> None:
    """Write the nine members of ``interface/`` and the absence README.

    Available members are JSON, unavailable ones are absent files documented
    with nonempty reasons. Never commit JSON absence markers. Repeated writes
    produce byte-identical UTF-8 files with sorted keys and final newlines;
    native catalog operation objects are not modified by the writer.
    """
    if set(members) | set(absent) != _MEMBERS or set(members) & set(absent):
        raise ValueError("Every interface member must be available or absent")
    if any(not reason.strip() for reason in absent.values()):
        raise ValueError("Every unavailable member needs a nonempty reason")
    directory.mkdir(parents=True, exist_ok=True)
    for name in sorted(_MEMBERS):
        path = directory / name
        if name in absent:
            path.unlink(missing_ok=True)
        else:
            path.write_text(
                json.dumps(
                    members[name],
                    ensure_ascii=False,
                    sort_keys=True,
                    indent=2,
                    allow_nan=False,
                )
                + "\n",
                encoding="utf-8",
            )
    lines = [
        "# Interface snapshot",
        "",
        "Generated from the project's public interfaces.",
        "",
    ]
    if absent:
        lines += ["Unavailable members:", ""]
        lines += [f"- `{name}`: {absent[name]}" for name in sorted(absent)]
    else:
        lines.append("All members are available.")
    (directory / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
