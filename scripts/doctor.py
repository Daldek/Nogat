"""Report this host's directories and what deviates from DEV-18.7.

Usage:
    uv run scripts/doctor.py           # the table, then deviations and notes
    uv run scripts/doctor.py --json    # nogat-result/1 around nogat-doctor/1

The part of `nogat doctor` (HUB-7.3) that DEV-18.7 part 4 asks for; with the
`nogat` package (HUB §7) it becomes `nogat doctor`. It reads `nogat.toml`,
each installed tool's `<tool> config show --json` (DEV-18.6), the environment
of systemd's service units (`systemctl show -p Environment -p
EnvironmentFiles`, user and system, and the environment files they name) and
`/proc/self/mounts`. It never opens an environment file of credentials
(DEV-18.4: under a `nogat/secrets` directory, or named `*.key` or `*.token`)
and lists it by path only. It writes nothing, into a store or anywhere else.
"""

from __future__ import annotations

import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tomllib
from collections.abc import Callable, Iterable, Mapping
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import platformdirs
from ecosystem import ROOT, Failure, _Parser, error_document, load

COMMAND = "nogat doctor"
MOUNTS = Path("/proc/self/mounts")
BASES = ("data_dir", "cache_dir", "state_dir")
# File systems of an SMB share. Without SMB3 POSIX extensions (the mount
# option `posix`) Linux's CIFS client cannot upgrade a shared byte-range lock
# to an exclusive one, which SQLite needs (plan 2026-12-12, S0).
SMB = frozenset({"cifs", "smb3"})
CONFIG_SHOW_TIMEOUT = 120


@dataclass(frozen=True)
class Store:
    """A store of DEV-18.2's table and how a tool names its root."""

    name: str  # path under data_dir
    tool: str | None
    member: str | None  # member of `<tool> config show --json`
    key: str | None  # key of `[<tool>]` in nogat.toml
    variable: str | None


# DEV-18.2's table of names; `backup` holds `backup/<tool>`.
STORES = (
    Store("kartograf", "kartograf", "store", "root", "KARTOGRAF_ROOT"),
    Store(
        "obserwator-raw", "obserwator", "raw_store", "raw_root", "OBSERWATOR_RAW_ROOT"
    ),
    Store("obserwator", "obserwator", "store", "root", "OBSERWATOR_ROOT"),
    Store("projects", "archiwista", None, None, None),
    Store("koga", "koga", "store", "root", "KOGA_ROOT"),
    Store("models", "hydraulik", "store", "root", "HYDRAULIK_ROOT"),
    Store("backup", None, None, None, None),
)
# DEV-18.7 part 1: the store built from others lives on its building host.
BUILT_ON_HOST = "obserwator"


@dataclass(frozen=True)
class Mount:
    """One line of /proc/self/mounts."""

    point: Path
    fstype: str
    options: frozenset[str]


@dataclass(frozen=True)
class Unit:
    """A systemd service unit, its `Environment=` and `EnvironmentFile=`."""

    scope: str  # "user" or "system"
    name: str
    state: str
    environment: Mapping[str, str]
    problems: tuple[str, ...] = ()  # environment files that could not be read
    skipped: tuple[str, ...] = ()  # environment files of credentials, never opened


class ConfigShowError(Exception):
    """A tool's `config show --json` failed or answered no JSON object."""


@dataclass
class Host:
    """What the doctor reads of a host; tests build one with fakes."""

    environ: Mapping[str, str]
    mounts: str
    units: list[Unit]
    config_show: Callable[[str], dict[str, Any] | None]
    notices: list[dict[str, str]] = field(default_factory=list)


@dataclass
class _Row:
    directory: str
    path: Path
    source: str
    name: str | None
    store: bool
    units: list[Unit] = field(default_factory=list)


def _unescape(text: str) -> str:
    r"""Decode the octal escapes (`\040`) of a field of /proc/self/mounts."""
    raw = re.sub(rb"\\([0-7]{3})", lambda m: bytes([int(m[1], 8)]), text.encode())
    return raw.decode("utf-8", "surrogateescape")


def parse_mounts(text: str) -> list[Mount]:
    """Parse the mounts of /proc/self/mounts."""
    mounts = []
    for line in text.splitlines():
        fields = line.split()
        if len(fields) < 4:
            continue
        mounts.append(
            Mount(
                Path(_unescape(fields[1])), fields[2], frozenset(fields[3].split(","))
            )
        )
    return mounts


def mount_of(path: Path, mounts: Iterable[Mount]) -> Mount | None:
    """Find the mount that holds `path`: the longest mount point above it.

    Of two mounts on one point (autofs, then the share it mounts) the later
    one, on top, holds the files.
    """
    best = None
    for mount in mounts:
        if path.is_relative_to(mount.point) and (
            best is None or len(mount.point.parts) >= len(best.point.parts)
        ):
            best = mount
    return best


def _assignments(value: str) -> dict[str, str]:
    try:
        words = shlex.split(value)
    except ValueError:
        words = value.split()
    pairs = (word.partition("=") for word in words)
    return {key: val for key, sep, val in pairs if sep}


def read_environment_file(path: Path) -> dict[str, str]:
    """Read the assignments of a systemd environment file, one per line.

    Blank lines and comments (`#`, `;`) are skipped. Raises OSError.
    """
    assignments: dict[str, str] = {}
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        line = line.strip()
        if line and not line.startswith(("#", ";")):
            assignments.update(_assignments(line))
    return assignments


_ENVIRONMENT_FILE = re.compile(r"^(?P<path>.+) \(ignore_errors=(?P<ignore>yes|no)\)$")


def holds_credentials(path: Path) -> bool:
    """Tell whether an environment file holds credentials (DEV-18.4).

    Such a file lies in a `nogat/secrets` directory (the user's
    `~/.config/nogat/secrets` or a system one) or is named `*.key` or
    `*.token`; the doctor never opens it.
    """
    parents = [p.name for p in path.parents]
    in_secrets = any(
        a == "secrets" and b == "nogat"
        for a, b in zip(parents, parents[1:], strict=False)
    )
    return in_secrets or path.suffix in {".key", ".token"}


def parse_units(
    text: str,
    scope: str,
    read: Callable[[Path], dict[str, str]] = read_environment_file,
) -> list[Unit]:
    """Parse units of `systemctl show`, reading their environment files.

    The properties are `Id`, `ActiveState`, `Environment` and
    `EnvironmentFiles`; each environment file is read with `read`.

    A file's assignments override `Environment=`, as in systemd. A file of
    credentials (`holds_credentials`) is never opened and is listed as
    skipped. A missing file with `ignore_errors=yes` is passed over; any
    other file that cannot be read becomes one of the unit's problems.
    """
    units = []
    for block in text.split("\n\n"):
        properties: dict[str, str] = {}
        files: list[tuple[Path, bool]] = []
        for line in block.splitlines():
            key, sep, value = line.partition("=")
            if not sep:
                continue
            if key == "EnvironmentFiles":
                if match := _ENVIRONMENT_FILE.match(value):
                    files.append((Path(match["path"]), match["ignore"] == "yes"))
            else:
                properties[key] = value
        if "Id" not in properties:
            continue
        environment = _assignments(properties.get("Environment", ""))
        problems = []
        skipped = []
        for path, ignore in files:
            if holds_credentials(path):
                skipped.append(str(path))
                continue
            try:
                environment.update(read(path))
            except FileNotFoundError:
                if not ignore:
                    problems.append(f"{path}: missing")
            except OSError as e:
                problems.append(f"{path}: {e.strerror or e}")
        units.append(
            Unit(
                scope,
                properties["Id"],
                properties.get("ActiveState", ""),
                environment,
                tuple(problems),
                tuple(skipped),
            )
        )
    return units


def _systemctl_env(environ: Mapping[str, str]) -> dict[str, str]:
    # The user manager listens in /run/user/<uid>, whatever XDG_RUNTIME_DIR a
    # session set (rootless Docker sets its own).
    env = dict(environ)
    runtime = Path(f"/run/user/{os.getuid()}")
    if runtime.is_dir():
        env["XDG_RUNTIME_DIR"] = str(runtime)
    return env


def read_units(scope: str, environ: Mapping[str, str]) -> list[Unit]:
    """List every loaded service unit of a scope with its environment.

    Raises OSError when systemctl cannot be run or answers with an error.
    """
    base = ["systemctl", "--user"] if scope == "user" else ["systemctl"]
    env = _systemctl_env(environ)

    def run(*args: str) -> str:
        try:
            done = subprocess.run(
                [*base, *args],
                env=env,
                capture_output=True,
                text=True,
                check=False,
                timeout=60,
            )
        except subprocess.TimeoutExpired as e:
            raise OSError(f"{' '.join(base)} {args[0]}: no answer in 60 s") from e
        if done.returncode != 0:
            last = (done.stderr.strip().splitlines() or ["no message"])[-1]
            raise OSError(f"{' '.join(base)} {args[0]}: {last}")
        return done.stdout

    listing = run(
        "list-units", "--type=service", "--all", "--no-legend", "--plain", "--full"
    )
    names = [line.split()[0] for line in listing.splitlines() if line.strip()]
    if not names:
        return []
    shown = run(
        "show",
        "-p",
        "Id",
        "-p",
        "ActiveState",
        "-p",
        "Environment",
        "-p",
        "EnvironmentFiles",
        "--",
        *names,
    )
    return parse_units(shown, scope)


def run_config_show(tool: str, environ: Mapping[str, str]) -> dict[str, Any] | None:
    """`<tool> config show --json` of the tool on PATH; None when not installed."""
    program = shutil.which(tool, path=environ.get("PATH"))
    if program is None:
        return None
    try:
        done = subprocess.run(
            [program, "config", "show", "--json"],
            env=dict(environ),
            capture_output=True,
            text=True,
            timeout=CONFIG_SHOW_TIMEOUT,
            check=False,
        )
    except (OSError, subprocess.SubprocessError) as e:
        raise ConfigShowError(f"{tool} config show --json: {e}") from e
    try:
        document = json.loads(done.stdout)
    except json.JSONDecodeError as e:
        raise ConfigShowError(
            f"{tool} config show --json exited {done.returncode} without JSON"
        ) from e
    if not isinstance(document, dict):
        raise ConfigShowError(f"{tool} config show --json: not a JSON object")
    # A tool answers its config document alone or in its result envelope.
    if str(document.get("schema", "")).endswith("-result/1"):
        document = document.get("result") or {}
    return document if isinstance(document, dict) else None


def collect_host() -> Host:
    """Read this host: environment, mounts, units; tools are asked on demand."""
    environ = dict(os.environ)
    notices: list[dict[str, str]] = []
    try:
        mounts = MOUNTS.read_text(encoding="utf-8")
    except OSError as e:
        mounts = ""
        notices.append(_notice("warning", "mounts_unreadable", f"{MOUNTS}: {e}"))
    units: list[Unit] = []
    for scope in ("user", "system"):
        try:
            units += read_units(scope, environ)
        except OSError as e:
            notices.append(
                _notice("warning", "units_unreadable", f"systemd {scope} units: {e}")
            )
    return Host(
        environ, mounts, units, lambda tool: run_config_show(tool, environ), notices
    )


def _notice(level: str, code: str, message: str) -> dict[str, str]:
    return {"level": level, "code": code, "message": message}


def _config(environ: Mapping[str, str]) -> tuple[Path, str, dict[str, Any]]:
    """nogat.toml's path, its source and its content ({} when absent)."""
    if environ.get("NOGAT_CONFIG"):
        path, source = Path(environ["NOGAT_CONFIG"]).expanduser(), "env"
    else:
        path, source = platformdirs.user_config_path("nogat") / "nogat.toml", "default"
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return path, source, {}
    except OSError as e:
        raise Failure("io_error", f"{path}: {e}", details={"path": str(path)}) from e
    try:
        return path, source, tomllib.loads(text)
    except tomllib.TOMLDecodeError as e:
        raise Failure(
            "data_error", f"{path}: not valid TOML: {e}", details={"path": str(path)}
        ) from e


def _file_path(
    config: Mapping[str, Any], table: str, key: str, path: Path
) -> Path | None:
    section = config.get(table)
    value = section.get(key) if isinstance(section, dict) else None
    if value is None:
        return None
    if not isinstance(value, str) or not value:
        raise Failure(
            "data_error",
            f"{path}: [{table}] {key} must be a path, got {value!r}",
            details={"path": str(path), "option": f"[{table}] {key}"},
        )
    return Path(value).expanduser()


_DEFAULTS: dict[str, Callable[[str], Path]] = {
    "data_dir": platformdirs.user_data_path,
    "cache_dir": platformdirs.user_cache_path,
    "state_dir": platformdirs.user_state_path,
}


def _base(
    key: str, environ: Mapping[str, str], config: dict[str, Any], path: Path
) -> _Row:
    variable = f"NOGAT_{key.upper()}"
    if environ.get(variable):
        return _Row(key, Path(environ[variable]).expanduser(), "env", variable, False)
    if (value := _file_path(config, "nogat", key, path)) is not None:
        return _Row(key, value, "file", f"[nogat] {key}", False)
    return _Row(key, _DEFAULTS[key]("nogat"), "default", None, False)


def _store(
    store: Store,
    environ: Mapping[str, str],
    config: dict[str, Any],
    path: Path,
    data_dir: Path,
    shown: Mapping[str, dict[str, Any] | None],
) -> _Row:
    """Resolve a store's root as its tool reports it, else as DEV-19.2 does."""
    answer = shown.get(store.tool) if store.tool else None
    if answer is not None and store.member:
        entry = answer.get(store.member)
        if isinstance(entry, dict) and isinstance(entry.get("root"), str):
            name = entry.get("name")
            return _Row(
                store.name,
                Path(entry["root"]),
                str(entry.get("source") or "tool"),
                name if isinstance(name, str) else None,
                True,
            )
    if store.variable and environ.get(store.variable):
        root = Path(environ[store.variable]).expanduser()
        return _Row(store.name, root, "env", store.variable, True)
    if store.tool and store.key:
        root_in_file = _file_path(config, store.tool, store.key, path)
        if root_in_file is not None:
            return _Row(
                store.name, root_in_file, "file", f"[{store.tool}] {store.key}", True
            )
    return _Row(store.name, data_dir / store.name, "default", None, True)


def unit_directory(variable: str, tools: frozenset[str]) -> tuple[str, bool] | None:
    """Name the directory a unit's variable sets and whether it is a store.

    A variable `<TOOL>_…_ROOT` or `<TOOL>_…_DIR` of a tool of the registry or
    `NOGAT_…_DIR` names a directory; `NOGAT_CONFIG`, the one variable a unit
    passes (DEV-18.7 part 3), and any other variable name none.
    """
    prefix, sep, rest = variable.partition("_")
    if not sep or prefix not in tools or not variable.endswith(("_ROOT", "_DIR")):
        return None
    for store in STORES:
        if store.variable == variable:
            return store.name, True
    if prefix == "NOGAT" and rest.lower() in BASES:
        return rest.lower(), False
    if rest == "ROOT":
        return prefix.lower(), True  # any other tool's store, DEV-18.2
    return f"{prefix.lower()} {rest.lower()}", False


def _resolved(path: Path) -> Path:
    return Path(os.path.realpath(path))


def _unit_names(units: Iterable[Unit]) -> str:
    by_scope: dict[str, list[str]] = {}
    for unit in units:
        by_scope.setdefault(unit.scope, []).append(unit.name)
    return "; ".join(
        f"{scope}: {', '.join(names)}" for scope, names in by_scope.items()
    )


def _unit_record(unit: Unit) -> dict[str, str]:
    return {"scope": unit.scope, "name": unit.name, "state": unit.state}


def report(host: Host) -> dict[str, Any]:
    """Build the `nogat-doctor/1` document: directories, deviations, notes."""
    config_path, config_source, config = _config(host.environ)
    rows = [_base(key, host.environ, config, config_path) for key in BASES]
    data_dir = rows[0].path
    shown: dict[str, dict[str, Any] | None] = {}
    for tool in sorted({s.tool for s in STORES if s.tool and s.member}):
        try:
            shown[tool] = host.config_show(tool)
        except ConfigShowError as e:
            shown[tool] = None
            host.notices.append(_notice("warning", "config_show_failed", str(e)))
    rows += [
        _store(s, host.environ, config, config_path, data_dir, shown) for s in STORES
    ]

    tools = frozenset({"NOGAT"} | {p["name"].upper() for p in load()["projects"]})
    for unit in host.units:
        host.notices += [
            _notice(
                "warning",
                "environment_file_unreadable",
                f"{unit.scope} unit {unit.name}: environment file {problem}",
            )
            for problem in unit.problems
        ]
    deviations: list[dict[str, Any]] = []
    by_value: dict[tuple[str, str], list[Unit]] = {}
    labels: dict[str, tuple[str, bool]] = {}
    for unit in host.units:
        for variable, value in sorted(unit.environment.items()):
            named = unit_directory(variable, tools)
            if named is not None and value:
                labels[variable] = named
                by_value.setdefault((variable, value), []).append(unit)
    unit_rows: dict[tuple[str, str], _Row] = {}
    for (variable, value), units in sorted(by_value.items()):
        directory, is_store = labels[variable]
        deviations.append(
            {
                "code": "directory_in_unit",
                "level": "warning",
                "message": (
                    f"{variable}={value} is set in {len(units)} unit(s) "
                    f"({_unit_names(units)}), not in nogat.toml; a unit passes "
                    "only NOGAT_CONFIG (DEV-18.7 part 3)"
                ),
                "variable": variable,
                "value": value,
                "directory": directory,
                "units": [_unit_record(u) for u in units],
            }
        )
        row = unit_rows.setdefault(
            (directory, value),
            _Row(directory, Path(value), "unit", variable, is_store),
        )
        row.units += units
    rows += list(unit_rows.values())

    mounts = parse_mounts(host.mounts)
    base = _resolved(data_dir)
    shares: dict[Path, tuple[Mount, list[_Row]]] = {}
    seen: set[tuple[str, Path]] = set()
    for row in rows:
        resolved = _resolved(row.path)
        if not row.store or (row.directory, resolved) in seen:
            continue
        seen.add((row.directory, resolved))
        if row.directory != BUILT_ON_HOST and not resolved.is_relative_to(base):
            deviations.append(
                {
                    "code": "store_outside_data_dir",
                    "level": "warning",
                    "message": (
                        f"store {row.directory} at {row.path} ({_source(row)}) "
                        f"lies outside data_dir {data_dir} (DEV-18.7 part 1)"
                    ),
                    "store": row.directory,
                    "path": str(row.path),
                    "source": row.source,
                    "data_dir": str(data_dir),
                }
            )
        mount = mount_of(resolved, mounts)
        if mount and mount.fstype in SMB and "posix" not in mount.options:
            shares.setdefault(mount.point, (mount, []))[1].append(row)
    notes = [
        {
            "code": "store_on_share_without_posix",
            "level": "info",
            "message": (
                f"{mount.fstype} mount {mount.point} without the option posix "
                f"holds the store(s) {', '.join(r.directory for r in held)}: "
                "SQLite and GeoPackage files cannot be written there from Linux"
            ),
            "mount": str(mount.point),
            "fstype": mount.fstype,
            "stores": [{"store": r.directory, "path": str(r.path)} for r in held],
        }
        for mount, held in shares.values()
    ]
    return {
        "schema": "nogat-doctor/1",
        "config_file": {
            "path": str(config_path),
            "source": config_source,
            "exists": config_path.is_file(),
        },
        "directories": [_row_record(row) for row in rows],
        "deviations": deviations,
        "notes": notes,
        # Environment files of credentials (DEV-18.4), never opened: path only.
        "skipped_environment_files": [
            {"scope": unit.scope, "unit": unit.name, "path": path}
            for unit in host.units
            for path in unit.skipped
        ],
    }


def _source(row: _Row) -> str:
    if row.units:
        return f"{row.name} in {len(row.units)} unit(s)"
    return f"{row.source} {row.name}" if row.name else row.source


def _row_record(row: _Row) -> dict[str, Any]:
    record: dict[str, Any] = {
        "directory": row.directory,
        "path": str(row.path),
        "source": row.source,
        "name": row.name,
        "store": row.store,
        "exists": row.path.exists(),
    }
    if row.units:
        record["units"] = [_unit_record(u) for u in row.units]
    return record


def render(document: Mapping[str, Any]) -> str:
    """Render the table of directories, then the deviations and notes."""
    config = document["config_file"]
    lines = [
        f"nogat.toml: {config['path']} ({config['source']}"
        f"{'' if config['exists'] else ', missing'})",
        "",
    ]
    table = [("Directory", "Path", "Source", "Exists")]
    for entry in document["directories"]:
        source = entry["source"]
        if entry.get("units"):
            source = f"unit {entry['name']} ({len(entry['units'])} units)"
        elif entry["name"]:
            source = f"{source} {entry['name']}"
        table.append(
            (
                entry["directory"],
                entry["path"],
                source,
                "yes" if entry["exists"] else "no",
            )
        )
    widths = [max(len(row[i]) for row in table) for i in range(3)]
    for row in table:
        cells = [cell.ljust(width) for cell, width in zip(row, widths, strict=False)]
        lines.append("  ".join([*cells, row[3]]).rstrip())
    lines.append("")
    if document["deviations"]:
        lines.append("Deviations (DEV-18.7):")
        lines += [f"- {d['message']}" for d in document["deviations"]]
    else:
        lines.append("No deviation from DEV-18.7.")
    if document["notes"]:
        lines += ["", "Notes:"]
        lines += [f"- {n['message']}" for n in document["notes"]]
    if document["skipped_environment_files"]:
        lines += ["", "Environment files of credentials, not opened (DEV-18.4):"]
        lines += [
            f"- {s['path']} ({s['scope']} unit {s['unit']})"
            for s in document["skipped_environment_files"]
        ]
    return "\n".join(lines)


def _version() -> str:
    with (ROOT / "pyproject.toml").open("rb") as f:
        return str(tomllib.load(f)["project"]["version"])


def main(argv: list[str] | None = None, host: Host | None = None) -> int:
    """Print the report; on an error the last stderr line is its document."""
    parser = _Parser(prog="doctor.py", description=__doc__.splitlines()[0])
    parser.add_argument("--json", action="store_true", help="print nogat-result/1")
    try:
        args = parser.parse_args(argv)
        host = host or collect_host()
        document = report(host)
        if args.json:
            envelope = {
                "schema": "nogat-result/1",
                "tool": "nogat",
                "version": _version(),
                "command": COMMAND,
                "check": False,
                "status": "ok",
                "result": document,
                "notices": host.notices,
            }
            print(json.dumps(envelope, ensure_ascii=False, indent=2))
        else:
            print(render(document))
            for notice in host.notices:
                print(f"{notice['level']}: {notice['message']}", file=sys.stderr)
        return 0
    except Failure as failure:
        error = error_document(failure, COMMAND)
    except Exception as e:  # any defect becomes internal_error (ERR §2)
        error = error_document(
            Failure("internal_error", f"{type(e).__name__}: {e}"), COMMAND
        )
    print(f"doctor: {error['message']}", file=sys.stderr)
    print(json.dumps(error, ensure_ascii=False), file=sys.stderr)
    return int(error["exit_code"])


if __name__ == "__main__":
    sys.exit(main())
