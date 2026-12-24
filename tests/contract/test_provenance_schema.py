"""`PROVENANCE.json`, `nogat-provenance/1` (schemas/exchange/provenance-1.schema.json).

The file stands beside a CSV or in a plain directory and says of each file who made
it and from what (DAT-7.1). These tests pin what a reader relies on: a block for a
file of this directory, its producer, and inputs that say more than a path.
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any

import jsonschema
import pytest

SCHEMA_PATH = (
    Path(__file__).resolve().parents[2]
    / "schemas"
    / "exchange"
    / "provenance-1.schema.json"
)
SCHEMA: dict[str, Any] = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
VALIDATOR = jsonschema.Draft202012Validator(
    SCHEMA, format_checker=jsonschema.Draft202012Validator.FORMAT_CHECKER
)
COMPUTED: dict[str, Any] = SCHEMA["examples"][0]["files"]["msl.csv"]


def _errors(name: str = "msl.csv", **changes: Any) -> list[str]:
    block = {
        k: v for k, v in (copy.deepcopy(COMPUTED) | changes).items() if v is not None
    }
    document = {"schema": "nogat-provenance/1", "files": {name: block}}
    return [error.message for error in VALIDATOR.iter_errors(document)]


def test_schema_is_valid_draft_2020_12() -> None:
    jsonschema.Draft202012Validator.check_schema(SCHEMA)


@pytest.mark.parametrize("index", range(len(SCHEMA["examples"])))
def test_examples_validate(index: int) -> None:
    assert [e.message for e in VALIDATOR.iter_errors(SCHEMA["examples"][index])] == []


@pytest.mark.parametrize(
    "changes",
    [
        {"producer": None},
        {"producer": {"tool": "oceanolog"}},
        {"inputs": None},
        {"inputs": [{"path": "/home/anna/level.csv"}]},
        {"inputs": [{"option": "input_file"}]},
        {"inputs": [{"sha256": "3B76"}]},
        {"inputs": [{"provider": "cmems"}]},
        {"inputs": [{"dataset": "eu.cmems.x", "downloaded_at": "2026-12-24T10:15:00"}]},
        {"computation": {"command": "sealevel datum"}},
        {"attribution": "one line; another line"},
    ],
    ids=[
        "no-producer",
        "no-version",
        "no-inputs",
        "only-a-path",
        "only-an-option",
        "bad-sha256",
        "provider-in-lower-case",
        "time-without-zone",
        "no-computation-version",
        "joined-lines",
    ],
)
def test_a_block_that_tells_too_little_is_refused(changes: dict[str, Any]) -> None:
    assert _errors(**changes)


@pytest.mark.parametrize("name", ["data/msl.csv", "data\\msl.csv", "PROVENANCE.json"])
def test_an_entry_names_another_file_of_the_directory(name: str) -> None:
    assert _errors(name)


@pytest.mark.parametrize(
    "changes",
    [{"computation": None}, {"inputs": []}, {"grid": "0.25"}],
    ids=["not-computed", "typed-by-a-person", "unknown-field"],
)
def test_what_a_program_may_leave_out_or_add(changes: dict[str, Any]) -> None:
    assert _errors(**changes) == []


def test_a_file_without_entries_or_of_another_version_is_refused() -> None:
    for document in (
        {"schema": "nogat-provenance/1", "files": {}},
        {"schema": "nogat-provenance/2", "files": {"msl.csv": COMPUTED}},
    ):
        assert list(VALIDATOR.iter_errors(document))
