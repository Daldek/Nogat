"""The social preview images of design/social/, rendered in Chromium.

`ecosystem.py social` renders each project's `og-image.png` for a page's
`og:image` (LinkedIn: 1.91:1, at least 1200 x 627, at most 5 MB) and its
`github-social-preview.png` for a repository's Settings (GitHub: 1280 x 640
recommended, under 1 MB), and refuses a tagline that does not fit.
"""

from __future__ import annotations

import json
import struct
from pathlib import Path

import ecosystem
import pytest
import social


def _png_size(path: Path) -> tuple[int, int]:
    header = path.read_bytes()[:24]
    assert header[:8] == b"\x89PNG\r\n\x1a\n"
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def test_each_file_has_its_platform_size_and_weight(tmp_path: Path) -> None:
    code = ecosystem.main(["social", "--project", "Obserwator", "--out", str(tmp_path)])

    assert code == 0
    folder = tmp_path / "obserwator"
    assert _png_size(folder / "og-image.png") == (1200, 630)
    assert _png_size(folder / "github-social-preview.png") == (1280, 640)
    for file in ("og-image.png", "github-social-preview.png"):
        assert (folder / file).stat().st_size < 1_000_000


def test_a_tagline_longer_than_two_lines_is_refused(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    long = "Hydrologic calculations of every kind, " * 4
    monkeypatch.setitem(social.TAGLINES, "Hydrolog", long)

    code = ecosystem.main(
        ["social", "--project", "Hydrolog", "--out", str(tmp_path), "--no-review"]
    )

    document = json.loads(capsys.readouterr().err.strip().splitlines()[-1])
    assert code == 2
    assert document["code"] == "validation_error"
    assert document["details"] == {"reason": "text_overflow"}
    assert not (tmp_path / "hydrolog" / "og-image.png").exists()


def test_a_project_without_a_tagline_is_refused(
    capsys: pytest.CaptureFixture[str],
) -> None:
    code = ecosystem.main(["social", "--project", "Goniec", "--no-review"])

    document = json.loads(capsys.readouterr().err.strip().splitlines()[-1])
    assert code == 2
    assert document["details"] == {"reason": "unknown_project"}
