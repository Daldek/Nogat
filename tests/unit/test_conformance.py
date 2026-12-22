"""Contract examples for the snapshot format used by the conformance checker."""

from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path
from typing import Any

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
