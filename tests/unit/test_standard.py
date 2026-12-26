"""Unit tests of scripts/standard.py on small throwaway trees."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
import standard


def _tree(root: Path, files: dict[str, str]) -> Path:
    for rel, text in files.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    return root


BASE = {
    "standards/README.md": "# Standard\n\n## Changelog\n\n- Deleted IDs: DEV-9.9.\n",
    "standards/DEVELOPMENT_STANDARDS.md": (
        "# Dev\n\nPart of standard 1.0 · IDs `DEV-…`\n\n## 1. Profiles\n\n"
        "**DEV-1.1** Rule.\n\n**DEV-1.2** See DEV-1.1 and DOC §2.\n"
    ),
    "standards/DOCUMENTATION_STANDARDS.md": (
        "# Doc\n\nPart of standard 1.0 · IDs `DOC-…`\n\n## 2. README\n\n"
        "**DOC-2.1** Rule, ECO-001.\n\n"
        "| Text | Budget | Enforced by |\n|---|---|---|\n"
        "| `CLAUDE.md` | 3 lines | review |\n"
        "| `AGENTS.md` | 200 lines and 1 KiB | contract test |\n"
        "| Description ladder: `pyproject` `description` | 10 characters | review |\n"
    ),
    "standards/DECISIONS.md": "# Decisions\n\n## ECO-001 First\n\nText.\n",
}


def test_id_problems_clean_tree_has_none(tmp_path: Path) -> None:
    assert standard.id_problems(_tree(tmp_path, BASE)) == []


@pytest.mark.parametrize(
    ("extra", "problem"),
    [
        ({"docs/plan.md": "Uses DEV-1.3.\n"}, "docs/plan.md:1: DEV-1.3 is not defined"),
        ({"docs/plan.md": "See DEV §4.\n"}, "docs/plan.md:1: DEV §4 is not a section"),
        (
            {"docs/plan.md": "Per ECO-002.\n"},
            "docs/plan.md:1: ECO-002 is not a decision",
        ),
        ({"scripts/x.sh": "# DOC-7.1\n"}, "scripts/x.sh:1: DOC-7.1 is not defined"),
        (
            {"standards/RELEASE.md": "# R\n\nIDs `REL-…`\n\n**DEV-1.1** Copy.\n"},
            "DEV-1.1 defined 2 times",
        ),
        (
            {"standards/RELEASE.md": "# R\n\nIDs `REL-…`\n\n**DEV-5.1** Here.\n"},
            "standards/RELEASE.md: DEV-5.1 defined here",
        ),
    ],
)
def test_id_problems_reports(
    tmp_path: Path, extra: dict[str, str], problem: str
) -> None:
    assert problem in standard.id_problems(_tree(tmp_path, {**BASE, **extra}))


def test_id_problems_ignores_changelog_and_legacy(tmp_path: Path) -> None:
    extra = {"standards/legacy/shared-2026-01/OLD.md": "DEV-42.1\n"}
    assert standard.id_problems(_tree(tmp_path, {**BASE, **extra})) == []


@pytest.mark.parametrize(
    ("heading", "anchor"),
    [
        (
            "ECO-002 Machine-readable registry `ecosystem.yaml`",
            "eco-002-machine-readable-registry-ecosystemyaml",
        ),
        ("2. Registry `ecosystem.yaml`", "2-registry-ecosystemyaml"),
        ("Zen of Nogat", "zen-of-nogat"),
        ("ČÚZK: źródła (PL/CZ)", "čúzk-źródła-plcz"),
    ],
)
def test_slug_matches_github(heading: str, anchor: str) -> None:
    assert standard.slug(heading) == anchor


def test_anchors_number_duplicates() -> None:
    text = "# A\n## Notes\n```\n# not a heading\n```\n## Notes\n"
    assert standard.anchors(text) == {"a", "notes", "notes-1"}


OWN = "https://github.com/Daldek/Nogat/blob/main/"


def test_link_problems(tmp_path: Path) -> None:
    root = _tree(
        tmp_path,
        {
            "a.md": "# Top\n\n## Part two\n",
            "docs/b.md": (
                "[ok](../a.md#part-two) [self](#local) [web](https://x.org/y.md)\n"
                "[gone](../c.md) [bad](../a.md#part-three)\n"
                "`[code](nowhere.md)`\n"
                "```\n[fenced](nowhere.md)\n```\n"
                "## Local\n"
            ),
            "README.md": (
                f"[own]({OWN}docs/b.md#local) [dir]({OWN}docs)\n"
                f"[gone]({OWN}c.md) [bad]({OWN}a.md#part-three)\n"
                "[other](https://github.com/Daldek/Other/blob/main/c.md)\n"
                "[rel](docs/b.md) [top](#top)"
                " [dev](https://github.com/Daldek/Nogat/blob/develop/a.md)\n"
            ),
        },
    )
    assert standard.link_problems(root, OWN) == [
        f"README.md:2: {OWN}c.md does not exist",
        "README.md:2: no heading for #part-three",
        "README.md:4: docs/b.md is relative (DOC-1.4)",
        "README.md:4: #top is relative (DOC-1.4)",
        "README.md:4: https://github.com/Daldek/Nogat/blob/develop/a.md is not on main",
        "docs/b.md:2: ../c.md does not exist",
        "docs/b.md:2: no heading for #part-three",
    ]


def test_budget_problems(tmp_path: Path) -> None:
    root = _tree(
        tmp_path,
        {
            **BASE,
            "CLAUDE.md": "1\n2\n3\n4\n",
            "AGENTS.md": "x" * 2000 + "\n",
            "pyproject.toml": '[project]\ndescription = "eleven char"\n',
        },
    )
    assert standard.budget_problems(root) == [
        "CLAUDE.md: 4 lines, budget 3 (DOC-1.7)",
        "AGENTS.md: 2001 bytes, budget 1 KiB",
        "pyproject.toml: description 11 characters, budget 10",
    ]


REGISTRY = {
    "outcomes": [{"status": "ok", "exit_code": 0, "meaning": "Done."}],
    "errors": [
        {
            "code": "rate_limited",
            "exit_code": None,
            "http_status": 429,
            "meaning": "Slow down.",
        }
    ],
}


def test_generated_blocks_regenerate_and_check(tmp_path: Path) -> None:
    path = tmp_path / "ERR.md"
    path.write_text(
        "Intro\n<!-- generated: error-outcomes from json; do not edit -->\nold\n"
        "<!-- end generated -->\n<!-- generated: error-codes x -->\n"
        "<!-- end generated -->\nOutro\n",
        encoding="utf-8",
    )
    blocks = standard.error_tables(REGISTRY)
    assert standard.generated_problems(path, blocks, "ERR.md") == [
        "ERR.md: generated blocks are stale; "
        "run: uv run scripts/ecosystem.py standard --write"
    ]
    path.write_text(standard.regenerate(path.read_text(), blocks), encoding="utf-8")
    text = path.read_text()
    assert "| `ok` | 0 | Done. |" in text
    assert '| <a id="rate_limited"></a>`rate_limited` | – | 429 | Slow down. |' in text
    assert "rate_limited" in standard.anchors(text)
    assert text.startswith("Intro\n") and text.endswith("Outro\n")
    assert standard.generated_problems(path, blocks, "ERR.md") == []


def test_generated_problems_missing_block(tmp_path: Path) -> None:
    path = tmp_path / "ERR.md"
    path.write_text("no blocks\n", encoding="utf-8")
    problems = standard.generated_problems(path, standard.error_tables(REGISTRY), "E")
    assert problems == [
        "E: no generated block 'error-outcomes'",
        "E: no generated block 'error-codes'",
    ]


def _stores(*ids: str) -> dict[str, Any]:
    """Registry with one project per id, the store it provides, and one other."""
    provided = [(name, "store") for name in ids] + [("other-doc/1", "document")]
    return {
        "projects": [
            {"name": f"P{n}", "provides": [{"id": name, "kind": kind, "summary": "s"}]}
            for n, (name, kind) in enumerate(provided)
        ]
    }


def _marker_tree(root: Path, sentence: str) -> Path:
    text = f"# Dev\n\n**DEV-19.12** A root holds a marker. {sentence} Nothing else.\n"
    return _tree(root, {"standards/DEVELOPMENT_STANDARDS.md": text})


def test_marker_problems_match_the_stores_of_the_registry(tmp_path: Path) -> None:
    root = _marker_tree(
        tmp_path, "The markers are `a-store.json`\nand `a-data.json`; a tool looks."
    )
    assert standard.marker_problems(root, _stores("a-store/1", "a-data/1")) == []


def test_marker_problems_report_a_store_without_its_marker(tmp_path: Path) -> None:
    root = _marker_tree(tmp_path, "The markers are `a-store.json`; a tool looks.")
    assert standard.marker_problems(root, _stores("a-store/1", "b-store/1")) == [
        "standards/DEVELOPMENT_STANDARDS.md: DEV-19.12 lists markers "
        "['a-store.json'], the registry's stores have "
        "['a-store.json', 'b-store.json']"
    ]


def test_marker_problems_report_a_missing_list(tmp_path: Path) -> None:
    root = _marker_tree(tmp_path, "No list here.")
    assert standard.marker_problems(root, _stores("a-store/1")) == [
        "standards/DEVELOPMENT_STANDARDS.md: marker list not found "
        "(The markers are (?P<names>[^;]+);)",
    ]


# --- vocabulary.json: AGI-3.4's and DEV-8.3's names ------------------------------

ROOT = Path(__file__).resolve().parents[2]
VOCABULARY_SCHEMA = json.loads(
    (ROOT / "schemas/vocabulary/vocabulary-1.schema.json").read_text(encoding="utf-8")
)
UNITS = standard.load_units(ROOT)


def _vocabulary() -> dict[str, Any]:
    path = ROOT / "standards/vocabulary.json"
    vocabulary: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return vocabulary


def test_the_table_of_units_shows_a_missing_spelling_as_a_dash() -> None:
    rows = standard.units_table(UNITS).splitlines()
    assert "| `m3/s` | `_m3_per_s` | `m3/s` | `m3 s-1` |" in rows
    assert "| `in` | – | `[in_i]` | `in` |" in rows


def test_committed_vocabulary_is_clean() -> None:
    assert standard.vocabulary_problems(_vocabulary(), VOCABULARY_SCHEMA, UNITS) == []


def test_vocabulary_refuses_a_duplicate_name() -> None:
    vocabulary = _vocabulary()
    json_entry = next(e for e in vocabulary["options"] if e["names"] == ["--json"])
    vocabulary["options"].append({**json_entry, "label": "again"})
    problems = standard.vocabulary_problems(vocabulary, VOCABULARY_SCHEMA, UNITS)
    assert problems == [
        "standards/vocabulary.json: options: '--json' is defined 2 times"
    ]


def test_vocabulary_refuses_an_entry_without_a_rule() -> None:
    vocabulary = _vocabulary()
    del vocabulary["verbs"][0]["rule"]
    problems = standard.vocabulary_problems(vocabulary, VOCABULARY_SCHEMA, UNITS)
    assert len(problems) == 1 and "'rule' is a required property" in problems[0]


def test_vocabulary_refuses_a_unit_outside_units() -> None:
    vocabulary = _vocabulary()
    vocabulary["options"].append(
        {
            "label": "`--area`",
            "names": ["--area"],
            "meaning": "area",
            "type": {"--area": "number"},
            "unit": {"--area": "furlong2"},
            "rule": "AGI-3.4",
        }
    )
    problems = standard.vocabulary_problems(vocabulary, VOCABULARY_SCHEMA, UNITS)
    assert problems == [
        "standards/vocabulary.json: '--area' has unit 'furlong2', not in UNITS of "
        "nogat_formulas.py"
    ]
    vocabulary["options"][-1]["unit"] = {"--area": "km2"}
    assert standard.vocabulary_problems(vocabulary, VOCABULARY_SCHEMA, UNITS) == []


def test_vocabulary_refuses_a_name_without_suffix_twice_or_in_an_unknown_unit() -> None:
    vocabulary = _vocabulary()
    latitude = vocabulary["unsuffixed"][0]
    vocabulary["unsuffixed"].append({**latitude, "units": ["degree"]})
    problems = standard.vocabulary_problems(vocabulary, VOCABULARY_SCHEMA, UNITS)
    assert problems == [
        "standards/vocabulary.json: unsuffixed: 'latitude' is defined 2 times",
        "standards/vocabulary.json: 'latitude' has unit 'degree', not in UNITS of "
        "nogat_formulas.py",
    ]


def test_vocabulary_refuses_an_old_name_of_two_fields_and_a_rename_without_unit() -> (
    None
):
    vocabulary = _vocabulary()
    fields = {f["name"]: f for f in vocabulary["data_fields"]}
    fields["crs"]["old"].append("datum")
    vocabulary["renamed_fields"] = [
        {"project": "Hydrolog", "fields": {"peak_m3s": "peak_m3s"}}
    ]
    problems = standard.vocabulary_problems(vocabulary, VOCABULARY_SCHEMA, UNITS)
    assert problems == [
        "standards/vocabulary.json: data_fields: 'datum' is defined 2 times",
        "standards/vocabulary.json: renamed_fields: Hydrolog: 'peak_m3s' ends in no "
        "unit",
    ]


@pytest.mark.parametrize(
    ("document", "block"),
    [
        ("standards/AGENT_INTERFACE.md", "shared-options"),
        ("standards/AGENT_INTERFACE.md", "command-verbs"),
        ("standards/DEVELOPMENT_STANDARDS.md", "names-without-suffix"),
        ("standards/DEVELOPMENT_STANDARDS.md", "function-prefixes"),
        ("standards/DATA_MODEL.md", "data-fields"),
        ("standards/DATA_MODEL.md", "height-systems"),
    ],
)
def test_generated_tables_are_fresh_and_regenerate_from_vocabulary(
    tmp_path: Path, document: str, block: str
) -> None:
    tables = standard.vocabulary_tables(_vocabulary())
    path = ROOT / document
    assert standard.generated_problems(path, {block: tables[block]}, document) == []
    copy = tmp_path / "doc.md"
    vocabulary = _vocabulary()
    kind = {
        "shared-options": "options",
        "command-verbs": "command_verbs",
        "names-without-suffix": "unsuffixed",
        "function-prefixes": "verbs",
        "data-fields": "data_fields",
        "height-systems": "height_systems",
    }[block]
    vocabulary[kind][0]["meaning"] = "changed meaning"
    changed = standard.vocabulary_tables(vocabulary)[block]
    copy.write_text(path.read_text(encoding="utf-8"), encoding="utf-8")
    assert standard.generated_problems(copy, {block: changed}, "doc")
    copy.write_text(
        standard.regenerate(copy.read_text(encoding="utf-8"), {block: changed}),
        encoding="utf-8",
    )
    assert "changed meaning" in copy.read_text(encoding="utf-8")
    assert standard.generated_problems(copy, {block: changed}, "doc") == []


def test_a_retired_id_is_cited_only_in_history(tmp_path: Path) -> None:
    dev = "standards/DEVELOPMENT_STANDARDS.md"
    block = "\n<!-- retired -->\nRetired: DEV-1.7.\n<!-- end retired -->\n"
    root = _tree(
        tmp_path,
        BASE
        | {
            dev: BASE[dev] + block,
            "CHANGELOG.md": "Added DEV-1.7.\n",
            "docs/plan.md": "Per DEV-1.7.\n",
        },
    )
    assert standard.id_problems(root) == ["docs/plan.md:1: DEV-1.7 is retired"]
    _tree(tmp_path, {dev: BASE[dev] + block + "\n**DEV-1.7** Again.\n"})
    assert "DEV-1.7 is retired and defined again" in standard.id_problems(root)
