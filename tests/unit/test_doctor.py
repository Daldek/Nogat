"""Unit tests of scripts/doctor.py: the host's directories and DEV-18.7."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import doctor
import jsonschema
import pytest
from referencing import Registry, Resource

SCHEMAS = Path(__file__).resolve().parents[2] / "schemas" / "agent"

SHARE = (
    "//nas/data {point} cifs rw,vers=3.1.1,{options},nounix,serverino,mapposix 0 0\n"
)


def _host(
    tmp_path: Path,
    toml: str = "",
    *,
    environ: dict[str, str] | None = None,
    mounts: str = "",
    units: list[doctor.Unit] | None = None,
    config_show: Callable[[str], dict[str, Any] | None] = lambda tool: None,
) -> doctor.Host:
    config = tmp_path / "nogat.toml"
    config.write_text(toml, encoding="utf-8")
    return doctor.Host(
        {"NOGAT_CONFIG": str(config), **(environ or {})},
        mounts,
        units or [],
        config_show,
    )


def _data_dir(tmp_path: Path) -> str:
    return f'[nogat]\ndata_dir = "{tmp_path / "data"}"\n'


def _unit(name: str, **environment: str) -> doctor.Unit:
    return doctor.Unit("user", name, "active", environment)


def _codes(document: dict[str, Any]) -> list[str]:
    return [d["code"] for d in document["deviations"]]


def _row(document: dict[str, Any], directory: str) -> dict[str, Any]:
    rows: list[dict[str, Any]] = [
        r for r in document["directories"] if r["directory"] == directory
    ]
    assert len(rows) == 1, rows
    return rows[0]


def test_a_host_by_the_rule_has_no_deviation(tmp_path: Path) -> None:
    units = [
        _unit(
            "obserwator-server.service",
            NOGAT_CONFIG="/etc/nogat/nogat.toml",
            TMPDIR="/var/tmp",
            OBSERWATOR="/opt/obserwator/bin/obserwator",
            OBSERWATOR_ADMIN_API_KEY_FILE="/etc/nogat/keys/admin.key",
        )
    ]
    document = doctor.report(_host(tmp_path, _data_dir(tmp_path), units=units))

    assert document["deviations"] == []
    assert document["notes"] == []
    assert _row(document, "kartograf")["path"] == str(tmp_path / "data/kartograf")
    assert _row(document, "kartograf")["source"] == "default"


def test_a_directory_in_units_is_one_deviation_per_value(tmp_path: Path) -> None:
    raw = str(tmp_path / "data" / "obserwator-raw")
    units = [
        _unit("obserwator-build.service", OBSERWATOR_RAW_ROOT=raw),
        _unit("obserwator-server.service", OBSERWATOR_RAW_ROOT=raw),
        _unit("hydrolog-server.service", NOGAT_STATE_DIR="/srv/state"),
    ]
    document = doctor.report(_host(tmp_path, _data_dir(tmp_path), units=units))

    found = {d["variable"]: d for d in document["deviations"]}
    assert _codes(document) == ["directory_in_unit", "directory_in_unit"]
    assert [u["name"] for u in found["OBSERWATOR_RAW_ROOT"]["units"]] == [
        "obserwator-build.service",
        "obserwator-server.service",
    ]
    assert found["OBSERWATOR_RAW_ROOT"]["directory"] == "obserwator-raw"
    assert found["NOGAT_STATE_DIR"]["directory"] == "state_dir"


@pytest.mark.parametrize(
    ("variable", "directory", "store"),
    [
        ("OBSERWATOR_RAW_ROOT", "obserwator-raw", True),
        ("KARTOGRAF_ROOT", "kartograf", True),
        ("HYDROLOG_ROOT", "hydrolog", True),
        ("NOGAT_DATA_DIR", "data_dir", False),
        ("OBSERWATOR_STATE_DIR", "obserwator state_dir", False),
        ("HYDROLOG_CACHE_DIR", "hydrolog cache_dir", False),
        ("OBSERWATOR_REFERENCE_DIR", "obserwator reference_dir", False),
    ],
)
def test_a_tools_root_or_dir_variable_names_a_directory(
    variable: str, directory: str, store: bool
) -> None:
    tools = frozenset({"NOGAT", "OBSERWATOR", "KARTOGRAF", "HYDROLOG"})

    assert doctor.unit_directory(variable, tools) == (directory, store)


@pytest.mark.parametrize(
    "variable",
    ["NOGAT_CONFIG", "TMPDIR", "OBSERWATOR", "OBSERWATOR_PORT", "OTHER_ROOT"],
)
def test_other_variables_name_no_directory(variable: str) -> None:
    assert doctor.unit_directory(variable, frozenset({"NOGAT", "OBSERWATOR"})) is None


def test_a_store_set_in_a_unit_outside_data_dir_is_a_deviation(
    tmp_path: Path,
) -> None:
    units = [_unit("obserwator-build.service", OBSERWATOR_RAW_ROOT="/srv/raw")]
    document = doctor.report(_host(tmp_path, _data_dir(tmp_path), units=units))

    outside = [
        d for d in document["deviations"] if d["code"] == "store_outside_data_dir"
    ]
    assert [(d["store"], d["path"], d["source"]) for d in outside] == [
        ("obserwator-raw", "/srv/raw", "unit")
    ]
    row = [r for r in document["directories"] if r["source"] == "unit"]
    assert [(r["directory"], r["path"], r["name"]) for r in row] == [
        ("obserwator-raw", "/srv/raw", "OBSERWATOR_RAW_ROOT")
    ]


def test_a_root_in_the_file_outside_data_dir_is_listed_and_reported(
    tmp_path: Path,
) -> None:
    toml = _data_dir(tmp_path) + '[kartograf]\nroot = "/srv/kartograf"\n'
    document = doctor.report(_host(tmp_path, toml))

    assert (
        _row(document, "kartograf")["source"],
        _row(document, "kartograf")["name"],
    ) == (
        "file",
        "[kartograf] root",
    )
    assert [(d["code"], d["store"]) for d in document["deviations"]] == [
        ("store_outside_data_dir", "kartograf")
    ]


def test_obserwators_data_root_on_its_building_host_is_no_deviation(
    tmp_path: Path,
) -> None:
    toml = _data_dir(tmp_path) + '[obserwator]\nroot = "/srv/obserwator"\n'
    document = doctor.report(_host(tmp_path, toml))

    assert _row(document, "obserwator")["path"] == "/srv/obserwator"
    assert document["deviations"] == []


def test_a_store_reached_through_a_link_to_data_dir_lies_inside(
    tmp_path: Path,
) -> None:
    (tmp_path / "data" / "kartograf").mkdir(parents=True)
    (tmp_path / "link").symlink_to(tmp_path / "data")
    toml = (
        _data_dir(tmp_path) + f'[kartograf]\nroot = "{tmp_path / "link/kartograf"}"\n'
    )
    document = doctor.report(_host(tmp_path, toml))

    assert document["deviations"] == []


def test_precedence_of_data_dir_env_file_default(tmp_path: Path) -> None:
    from_file = doctor.report(_host(tmp_path, _data_dir(tmp_path)))
    from_env = doctor.report(
        _host(tmp_path, _data_dir(tmp_path), environ={"NOGAT_DATA_DIR": "/env/data"})
    )

    assert (
        _row(from_file, "data_dir")["source"],
        _row(from_file, "data_dir")["path"],
    ) == (
        "file",
        str(tmp_path / "data"),
    )
    assert (
        _row(from_env, "data_dir")["source"],
        _row(from_env, "kartograf")["path"],
    ) == (
        "env",
        "/env/data/kartograf",
    )


def test_a_tools_own_answer_wins_over_the_file(tmp_path: Path) -> None:
    answer = {
        "schema": "obserwator-config/1",
        "store": {"root": "/opt/obs", "source": "env", "name": "OBSERWATOR_ROOT"},
        "raw_store": {
            "root": str(tmp_path / "data/raw"),
            "source": "file",
            "name": None,
        },
    }
    toml = _data_dir(tmp_path) + '[obserwator]\nraw_root = "/elsewhere"\n'
    document = doctor.report(
        _host(
            tmp_path,
            toml,
            config_show=lambda tool: answer if tool == "obserwator" else None,
        )
    )

    assert (
        _row(document, "obserwator")["path"],
        _row(document, "obserwator")["name"],
    ) == (
        "/opt/obs",
        "OBSERWATOR_ROOT",
    )
    assert _row(document, "obserwator-raw")["path"] == str(tmp_path / "data/raw")


@pytest.mark.parametrize(
    "answer",
    [
        {
            "settings": [
                {
                    "key": "root",
                    "value": "/srv/koga",
                    "source": "env",
                    "name": "KOGA_ROOT",
                }
            ],
            "credentials": [{"name": "KOGA_API_KEY", "state": "missing"}],
            "store": {"root": "/srv/koga", "source": "env", "name": "KOGA_ROOT"},
        },
        {
            "settings": [
                {
                    "key": "lang",
                    "value": "pl",
                    "source": "environment",
                    "detail": "LANG",
                }
            ],
            "credentials": [{"name": "KOGA_API_KEY", "present": False}],
            "store": None,
        },
    ],
    ids=["present-form", "form-before-standard-1.13"],
)
def test_both_forms_of_config_show_name_the_root_and_its_variable(
    tmp_path: Path, answer: dict[str, Any]
) -> None:
    host = _host(
        tmp_path,
        _data_dir(tmp_path),
        environ={"KOGA_ROOT": "/srv/koga"},
        config_show=lambda tool: answer if tool == "koga" else None,
    )
    row = _row(doctor.report(host), "koga")
    assert (row["path"], row["source"], row["name"]) == (
        "/srv/koga",
        "env",
        "KOGA_ROOT",
    )


def test_a_failing_config_show_falls_back_with_a_notice(tmp_path: Path) -> None:
    def broken(tool: str) -> dict[str, Any] | None:
        raise doctor.ConfigShowError(f"{tool} config show --json exited 1 without JSON")

    host = _host(tmp_path, _data_dir(tmp_path), config_show=broken)
    document = doctor.report(host)

    assert _row(document, "kartograf")["source"] == "default"
    assert {n["code"] for n in host.notices} == {"config_show_failed"}


@pytest.mark.parametrize(
    ("fstype", "options", "noted"),
    [
        ("cifs", "rw", True),
        ("smb3", "rw", True),
        ("cifs", "rw,posix", False),
        ("nfs4", "rw", False),
    ],
)
def test_a_store_on_a_share_without_posix_is_a_note(
    tmp_path: Path, fstype: str, options: str, noted: bool
) -> None:
    data = tmp_path / "data"
    mounts = f"//nas/data {data} {fstype} {options},mapposix,nounix 0 0\n"
    document = doctor.report(_host(tmp_path, _data_dir(tmp_path), mounts=mounts))

    notes = document["notes"]
    assert bool(notes) is noted
    if noted:
        assert notes[0]["mount"] == str(data)
        assert [s["store"] for s in notes[0]["stores"]] == [
            s.name for s in doctor.STORES
        ]
    assert document["deviations"] == []


def test_the_mount_on_top_of_one_point_holds_the_store(tmp_path: Path) -> None:
    data = tmp_path / "data"
    mounts = (
        f"systemd-1 {data} autofs rw,direct 0 0\n"
        + SHARE.format(point=data, options="soft")
        + f"/dev/sdb1 {data}/kartograf ext4 rw 0 0\n"
    )
    document = doctor.report(_host(tmp_path, _data_dir(tmp_path), mounts=mounts))

    stores = [s["store"] for s in document["notes"][0]["stores"]]
    assert "obserwator" in stores
    assert "kartograf" not in stores


def test_a_mount_point_with_a_space_is_decoded() -> None:
    (mount,) = doctor.parse_mounts(r"//nas/x /mnt/my\040share cifs rw 0 0")

    assert mount.point == Path("/mnt/my share")


def test_units_environment_with_quoted_values() -> None:
    text = (
        "Id=a.service\nActiveState=failed\n"
        'Environment="OBSERWATOR_ROOT=/srv/my data" TMPDIR=/tmp\n\n'
        "Environment=\nId=b.service\nActiveState=inactive\n"
    )
    units = doctor.parse_units(text, "system")

    assert [(u.name, u.state, dict(u.environment)) for u in units] == [
        ("a.service", "failed", {"OBSERWATOR_ROOT": "/srv/my data", "TMPDIR": "/tmp"}),
        ("b.service", "inactive", {}),
    ]


def _show(name: str, *files: str, environment: str = "") -> str:
    lines = [f"Id={name}", "ActiveState=active", f"Environment={environment}"]
    lines += [f"EnvironmentFiles={f}" for f in files]
    return "\n".join(lines) + "\n"


def test_a_directory_set_in_an_environment_file_is_a_deviation(
    tmp_path: Path,
) -> None:
    env = tmp_path / "obserwator.env"
    env.write_text(
        "# build settings\n\n; old\nOBSERWATOR_RAW_ROOT='/srv/raw'\nTMPDIR=/tmp\n",
        encoding="utf-8",
    )
    text = _show(
        "obserwator-build.service",
        f"{env} (ignore_errors=no)",
        environment="OBSERWATOR_RAW_ROOT=/old OBSERWATOR_ROOT=/srv/data",
    )
    units = doctor.parse_units(text, "user")

    assert dict(units[0].environment) == {
        "OBSERWATOR_RAW_ROOT": "/srv/raw",
        "OBSERWATOR_ROOT": "/srv/data",
        "TMPDIR": "/tmp",
    }
    document = doctor.report(_host(tmp_path, _data_dir(tmp_path), units=units))
    in_units = [d for d in document["deviations"] if d["code"] == "directory_in_unit"]
    assert {(d["variable"], d["value"]) for d in in_units} == {
        ("OBSERWATOR_RAW_ROOT", "/srv/raw"),
        ("OBSERWATOR_ROOT", "/srv/data"),
    }


@pytest.mark.parametrize(
    "path",
    [
        "/home/u/.config/nogat/secrets/notify.env",
        "/etc/nogat/secrets/deep/obserwator.env",
        "/etc/obserwator/admin.key",
        "/etc/obserwator/write.token",
    ],
)
def test_an_environment_file_of_credentials_is_never_opened(
    tmp_path: Path, path: str, capsys: pytest.CaptureFixture[str]
) -> None:
    opened: list[Path] = []

    def read(p: Path) -> dict[str, str]:
        opened.append(p)
        return {}

    units = doctor.parse_units(
        _show("notify.service", f"{path} (ignore_errors=no)"), "user", read
    )
    host = _host(tmp_path, _data_dir(tmp_path), units=units)

    assert opened == []
    assert doctor.main(["--json"], host=host) == 0
    result = json.loads(capsys.readouterr().out)["result"]
    assert result["skipped_environment_files"] == [
        {"scope": "user", "unit": "notify.service", "path": path}
    ]


def test_an_ordinary_environment_file_holds_no_credentials() -> None:
    assert not doctor.holds_credentials(Path("/etc/nogat/obserwator.env"))
    assert not doctor.holds_credentials(Path("/home/u/secrets/nogat/x.env"))


def test_environment_files_missing_or_unreadable(tmp_path: Path) -> None:
    absent = tmp_path / "absent.env"
    locked = tmp_path / "locked.env"
    locked.mkdir()  # reading a directory fails as a locked file does
    text = _show(
        "a.service",
        f"{absent} (ignore_errors=yes)",
        f"{absent} (ignore_errors=no)",
        f"{locked} (ignore_errors=yes)",
    )
    (unit,) = doctor.parse_units(text, "system")
    host = _host(tmp_path, _data_dir(tmp_path), units=[unit])
    doctor.report(host)

    assert [n["code"] for n in host.notices] == ["environment_file_unreadable"] * 2
    assert str(absent) in host.notices[0]["message"]
    assert str(locked) in host.notices[1]["message"]


def test_the_doctor_writes_nothing_into_a_store(tmp_path: Path) -> None:
    store = tmp_path / "data" / "kartograf"
    store.mkdir(parents=True)
    (store / "kartograf-store.json").write_text("{}", encoding="utf-8")
    host = _host(tmp_path, _data_dir(tmp_path))
    before = sorted((p, p.stat().st_mtime_ns) for p in tmp_path.rglob("*"))

    doctor.report(host)

    assert sorted((p, p.stat().st_mtime_ns) for p in tmp_path.rglob("*")) == before


def _program(tmp_path: Path, name: str, output: str) -> dict[str, str]:
    program = tmp_path / "bin" / name
    program.parent.mkdir(exist_ok=True)
    program.write_text(f"#!/bin/sh\nprintf '%s\\n' '{output}'\n", encoding="utf-8")
    program.chmod(0o755)
    return {"PATH": str(program.parent)}


@pytest.mark.parametrize(
    "output",
    [
        '{"schema": "kartograf-config/1", "store": {"root": "/k"}}',
        '{"schema": "kartograf-result/1", "result": '
        '{"schema": "kartograf-config/1", "store": {"root": "/k"}}}',
    ],
    ids=["bare", "in its envelope"],
)
def test_config_show_reads_the_document_bare_or_in_its_envelope(
    tmp_path: Path, output: str
) -> None:
    document = doctor.run_config_show(
        "kartograf", _program(tmp_path, "kartograf", output)
    )

    assert document == {"schema": "kartograf-config/1", "store": {"root": "/k"}}


def test_config_show_of_a_tool_not_installed_is_none(tmp_path: Path) -> None:
    assert doctor.run_config_show("koga", {"PATH": str(tmp_path)}) is None


def test_config_show_without_json_is_an_error(tmp_path: Path) -> None:
    with pytest.raises(doctor.ConfigShowError, match="without JSON"):
        doctor.run_config_show("koga", _program(tmp_path, "koga", "usage: koga"))


def _validator(kind: str) -> jsonschema.Draft202012Validator:
    resources = []
    for path in sorted(SCHEMAS.glob("*.schema.json")):
        contents = json.loads(path.read_text(encoding="utf-8"))
        resources.append((contents["$id"], Resource.from_contents(contents)))
    schema = json.loads((SCHEMAS / f"{kind}-1.schema.json").read_text("utf-8"))
    return jsonschema.Draft202012Validator(
        schema, registry=Registry().with_resources(resources)
    )


def test_json_is_a_result_envelope(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    units = [_unit("obserwator-build.service", OBSERWATOR_RAW_ROOT="/srv/raw")]
    host = _host(tmp_path, _data_dir(tmp_path), units=units)

    assert doctor.main(["--json"], host=host) == 0

    envelope = json.loads(capsys.readouterr().out)
    assert list(_validator("result").iter_errors(envelope)) == []
    assert envelope["result"]["schema"] == "nogat-doctor/1"
    assert _codes(envelope["result"]) == ["directory_in_unit", "store_outside_data_dir"]


def test_text_lists_every_directory_then_the_deviations(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    units = [_unit("obserwator-build.service", OBSERWATOR_RAW_ROOT="/srv/raw")]

    assert doctor.main([], host=_host(tmp_path, _data_dir(tmp_path), units=units)) == 0

    out = capsys.readouterr().out
    table = out.split("\n\n")[1].splitlines()
    assert [line.split()[0] for line in table[1:]] == [
        *doctor.BASES,
        *(s.name for s in doctor.STORES),
        "obserwator-raw",
    ]
    assert "Deviations (DEV-18.7):" in out
    assert "OBSERWATOR_RAW_ROOT=/srv/raw is set in 1 unit(s)" in out


@pytest.mark.parametrize(
    "toml",
    ['[nogat\ndata_dir = "x"\n', "[nogat]\ndata_dir = 3\n"],
    ids=["not toml", "not a path"],
)
def test_a_bad_nogat_toml_is_a_data_error(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], toml: str
) -> None:
    assert doctor.main([], host=_host(tmp_path, toml)) == 7

    error = json.loads(capsys.readouterr().err.splitlines()[-1])
    assert list(_validator("error").iter_errors(error)) == []
    assert (error["code"], error["details"]["path"]) == (
        "data_error",
        str(tmp_path / "nogat.toml"),
    )


def test_an_unknown_option_is_a_validation_error(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert doctor.main(["--yaml"], host=_host(tmp_path)) == 2

    error = json.loads(capsys.readouterr().err.splitlines()[-1])
    assert error["code"] == "validation_error"


def test_a_missing_nogat_toml_is_no_error(tmp_path: Path) -> None:
    host = doctor.Host(
        {"NOGAT_CONFIG": str(tmp_path / "absent.toml"), "NOGAT_DATA_DIR": "/d"},
        "",
        [],
        lambda tool: None,
    )
    document = doctor.report(host)

    assert document["config_file"] == {
        "path": str(tmp_path / "absent.toml"),
        "source": "env",
        "exists": False,
    }
    assert _row(document, "projects")["path"] == "/d/projects"
