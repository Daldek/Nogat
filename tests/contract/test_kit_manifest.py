"""The kit's manifest, design/kit/nogat-kit.json (DEV-15.6, AGI-6.12).

A REST server copies the kit byte for byte; the manifest's hashes are what a
copy is compared with, so they must describe the files Nogat ships. The version
moves only with the author's consent (REL-1.4, ECO-081). The GUI components and
the regulamin are not Nogat's since 2.0.0 (ECO-120).
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
KIT = ROOT / "design" / "kit"
MANIFEST = json.loads((KIT / "nogat-kit.json").read_text(encoding="utf-8"))


def test_manifest_lists_every_kit_file_with_its_hash() -> None:
    shipped = {
        p.name: hashlib.sha256(p.read_bytes()).hexdigest()
        for p in KIT.iterdir()
        if p.is_file() and p.name != "nogat-kit.json"
    }
    assert MANIFEST["files"] == shipped, (
        "design/kit/nogat-kit.json is stale: update the hashes, not the version"
    )


def test_the_kit_is_the_api_page_alone() -> None:
    assert MANIFEST["version"] == "2.0.0"
    assert set(MANIFEST["files"]) == {
        "nogat-api-docs.css",
        "nogat-api-docs.html",
        "nogat-api-docs.js",
    }


@pytest.mark.parametrize(
    "path",
    [
        "scripts/terms.py",
        "tests/unit/test_terms.py",
        "tests/contract/test_terms_template.py",
    ],
)
def test_the_regulamins_tooling_is_not_in_nogat(path: str) -> None:
    assert not (ROOT / path).exists()
