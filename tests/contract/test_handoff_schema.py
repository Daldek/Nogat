"""The hand-off envelope `nogat-handoff/1` (schemas/exchange/handoff-1.schema.json).

Projects copy the schema like schemas/agent/ (ECO-050); these tests pin what
the envelope requires and what it leaves to the payload's owner, and that
the schema's own examples validate: a complete envelope around a network of
Hydrolog and a network with the origin of each node.
"""

from __future__ import annotations

import copy
import json
from pathlib import Path
from typing import Any

import jsonschema
import pytest

SCHEMAS = Path(__file__).resolve().parents[2] / "schemas" / "exchange"
SCHEMA_PATH = SCHEMAS / "handoff-1.schema.json"
SCHEMA: dict[str, Any] = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
VALIDATOR = jsonschema.Draft202012Validator(SCHEMA)
EXAMPLE: dict[str, Any] = SCHEMA["examples"][0]


def _errors(document: Any) -> list[str]:
    return [e.message for e in VALIDATOR.iter_errors(document)]


def _with(**changes: Any) -> dict[str, Any]:
    document = copy.deepcopy(EXAMPLE)
    document.update(changes)
    return document


def _without(*keys: str) -> dict[str, Any]:
    return {k: v for k, v in copy.deepcopy(EXAMPLE).items() if k not in keys}


def test_schema_is_valid_draft_2020_12() -> None:
    jsonschema.Draft202012Validator.check_schema(SCHEMA)


@pytest.mark.parametrize("index", range(len(SCHEMA["examples"])))
def test_examples_validate(index: int) -> None:
    assert _errors(SCHEMA["examples"][index]) == []


@pytest.mark.parametrize("index", range(len(SCHEMA["examples"])))
def test_example_node_provenance_names_nodes(index: int) -> None:
    example = SCHEMA["examples"][index]
    ids = {node["id"] for node in example["payload"].get("nodes", [])}
    assert set(example.get("node_provenance", {})) <= ids


@pytest.mark.parametrize(
    "document",
    [
        _without("result"),
        _with(producer={"tool": "hydrograf", "version": "0.9.0"}),
        _with(provenance={}),
        _with(created_at="2026-11-02T11:15:00.123+01:00"),
        _with(payload={"schema": "obserwator-pmaxtp/1", "depth_mm": 105.0}),
        _with(
            result={
                "command": "POST /api/generate-hydrograph",
                "computed_with": {"tool": "hydrolog", "version": "0.6.3"},
                "peak_discharge_m3s": 58.9,
            }
        ),
        _with(origin_page_title="unknown fields are allowed (AGI-4.1)"),
        _with(node_provenance={"OUT": {"node": {"source": "hydrograf"}}}),
        _with(
            node_provenance={
                "Z1": {
                    "rainfall": {"source": "user"},
                    "watershed": {"source": "hydrograf"},
                }
            }
        ),
        _with(node_provenance={"Dopływ_1.a-2": {"watershed": {"source": "user"}}}),
        _without("attribution"),
        _without("terms_notice"),
        _with(result={"peak_discharge_m3_per_s": 58.9}),
        _with(result={"peak_discharge_m3_per_s": 58.9, "peak_discharge_m3s": 58.9}),
        _with(result={"computation_version": 3, "formula_versions": {"tc_faa": 1}}),
        _with(provenance={"series": {"source": "imgw", "station": "149180010"}}),
        _with(
            provenance={
                "series": {
                    "source": "pl.imgw.hydro_daily",
                    "provider": "IMGW",
                    "station_code": "149180010",
                    "series_version": "series/versions/x/2026-12-20_1a2b3c4d",
                    "sha256": "0" * 64,
                }
            }
        ),
    ],
    ids=[
        "no-result",
        "no-page",
        "empty-provenance",
        "offset-and-fraction",
        "other-payload-kind",
        "result-by-another-engine",
        "unknown-field",
        "node-origin-only",
        "node-inputs-beside-provenance",
        "node-id-of-the-payload-owner",
        "no-attribution",
        "no-terms-notice",
        "new-name-of-the-peak",
        "both-names-of-the-peak",
        "versions-of-the-computation",
        "origin-in-the-old-names",
        "origin-in-the-new-names",
    ],
)
def test_handoff_valid(document: dict[str, Any]) -> None:
    assert _errors(document) == []


@pytest.mark.parametrize(
    "required", ["schema", "created_at", "producer", "subject", "provenance", "payload"]
)
def test_required_field(required: str) -> None:
    assert _errors(_without(required)) != []


@pytest.mark.parametrize(
    "document",
    [
        _with(schema="nogat-handoff/2"),
        _with(created_at="2026-11-02T10:15:00"),
        _with(created_at="2026-11-02"),
        _with(producer={"tool": "Hydrolog", "version": "1.0.0"}),
        _with(producer={"tool": "hydrolog"}),
        _with(producer={"tool": "hydrolog", "version": "1.0.0", "page": ""}),
        _with(subject=""),
        _with(provenance={"rainfall": {"probability_percent": 1}}),
        _with(provenance={"Rainfall": {"source": "pmaxtp"}}),
        _with(provenance={"rainfall": "pmaxtp"}),
        _with(payload={"name": "no schema", "nodes": []}),
        _with(payload={"schema": "network"}),
        _with(payload={"schema": "hydrolog-network/0"}),
        _with(result={}),
        _with(result={"peak_discharge_m3s": -1.0}),
        _with(result={"peak_discharge_m3_per_s": -1.0}),
        _with(result={"formula_versions": {"tc_faa": "1"}}),
        _with(
            provenance={"series": {"source": "pl.imgw.x", "station_code": 149180010}}
        ),
        _with(result={"peak_discharge_m3s": "60,2"}),
        _with(result={"computed_with": {"tool": "hydrolog"}}),
        _with(node_provenance={}),
        _with(node_provenance={"Z1": {}}),
        _with(node_provenance={"Z1": {"Watershed": {"source": "hydrograf"}}}),
        _with(node_provenance={"Z1": {"watershed": {"element": "headwater"}}}),
        _with(node_provenance={"Z1": {"watershed": "hydrograf"}}),
        _with(node_provenance={"": {"node": {"source": "user"}}}),
        _with(node_provenance=[{"Z1": {"watershed": {"source": "user"}}}]),
        _with(attribution=[]),
        _with(attribution=[EXAMPLE["attribution"][0], EXAMPLE["attribution"][0]]),
        _with(attribution=[""]),
        _with(attribution=EXAMPLE["attribution"][0]),
        _with(attribution=[{"provider": "IMGW-PIB"}]),
        _with(terms_notice=[]),
        _with(terms_notice=[EXAMPLE["terms_notice"][0], EXAMPLE["terms_notice"][0]]),
        _with(terms_notice=EXAMPLE["terms_notice"][0]),
    ],
    ids=[
        "schema-version",
        "time-without-offset",
        "date-only",
        "tool-not-lowercase",
        "producer-without-version",
        "empty-page",
        "empty-subject",
        "origin-without-source",
        "input-name-not-lowercase",
        "origin-not-object",
        "payload-without-schema",
        "payload-schema-not-a-kind",
        "payload-version-zero",
        "empty-result",
        "negative-peak",
        "negative-peak-in-the-new-name",
        "formula-version-as-text",
        "station-code-as-a-number",
        "peak-as-text",
        "engine-without-version",
        "empty-node-provenance",
        "empty-node-entry",
        "node-input-not-lowercase",
        "node-origin-without-source",
        "node-origin-not-object",
        "empty-node-id",
        "node-provenance-not-object",
        "empty-attribution",
        "duplicate-attribution-line",
        "empty-attribution-line",
        "attribution-not-a-list",
        "attribution-line-not-text",
        "empty-terms-notice",
        "duplicate-terms-notice-line",
        "terms-notice-not-a-list",
    ],
)
def test_handoff_invalid(document: dict[str, Any]) -> None:
    assert _errors(document) != []
