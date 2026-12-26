"""Nogat's committed interface snapshot is fresh (AGI-4.5, DEV-11.4)."""

from __future__ import annotations

import json
from pathlib import Path

import interface

REGISTRY = json.loads(
    (interface.ROOT / "standards" / "error_registry.json").read_text(encoding="utf-8")
)


def test_the_committed_snapshot_is_fresh() -> None:
    assert interface.stale() == []


def test_the_snapshot_names_no_directory_of_this_machine() -> None:
    texts = [p.read_text(encoding="utf-8") for p in interface.INTERFACE.iterdir()]
    assert not [text for text in texts if str(interface.ROOT) in text]
    assert any("<root>/design/social" in text for text in texts)


def test_a_changed_or_left_over_file_is_named(tmp_path: Path) -> None:
    interface.write(tmp_path)
    (tmp_path / "cli.json").write_text("{}\n", encoding="utf-8")
    (tmp_path / "mcp.json").write_text("{}\n", encoding="utf-8")
    assert interface.stale(tmp_path) == ["cli.json", "mcp.json"]


def test_every_code_raised_is_the_registrys() -> None:
    assert interface.error_codes() <= {entry["code"] for entry in REGISTRY["errors"]}
