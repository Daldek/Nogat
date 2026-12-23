"""The kit's admin panel, design/kit/nogat-admin.js (ECO-067).

The views ask the routes design/README.md gives the GUIs, the labels and the
headings of the statistics table that the README quotes are the kit's own,
and every attribute the elements observe and every event they fire is
documented.
"""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = (ROOT / "design" / "kit" / "nogat-admin.js").read_text(encoding="utf-8")
README = (ROOT / "design" / "README.md").read_text(encoding="utf-8")


def _block(text: str, start: str, end: str) -> str:
    found = re.search(rf"^{start}.*?(?=^{end})", text, re.MULTILINE | re.DOTALL)
    assert found is not None, f"{start} not found"
    return found.group()


SECTION = _block(README, r"Admin panel \(DEV-15\.13", r"## ")
# Every double-quoted string of the kit's module.
STRINGS = set(re.findall(r'"((?:[^"\\\n]|\\.)*)"', SCRIPT))
ROUTE_ROW = re.compile(
    r"^\| (?P<route>`(?:GET|PATCH|DELETE) [^|]+) \| (?P<answer>.+) \|$", re.MULTILINE
)


def _routes(text: str) -> list[tuple[str, str]]:
    return [(m["route"], m["answer"]) for m in ROUTE_ROW.finditer(text)]


def _const(name: str) -> str:
    found = re.search(
        rf"^export const {name} = (?P<value>.+?);$", SCRIPT, re.MULTILINE | re.DOTALL
    )
    assert found is not None, f"{name} not found"
    return found["value"]


def test_the_views_ask_the_core_routes_from_the_page_at_admin() -> None:
    api = _const("ADMIN_API").strip('"')
    readings = {
        urlsplit(route.split("`")[1].split(" ")[1]).path
        for route, _ in _routes(SECTION)
        if route.startswith("`GET")
    }
    views = re.findall(r'static route = "(\w+)";', SCRIPT)
    assert views == ["feedback", "stats", "status"]
    page = "https://gui.example/admin/"
    assert {urlsplit(urljoin(page, api + view)).path for view in views} == readings


def test_the_readme_quotes_the_headings_of_the_stats_table() -> None:
    columns = re.findall(r'\["(\w+)", "([^"]+)"\]', _const("STATS_COLUMNS"))
    assert columns[0][0] == "date"
    for _, heading in columns:
        assert f"„{heading}”" in SECTION


def test_every_label_the_readme_quotes_is_the_kits() -> None:
    quoted = re.findall(r"„([^”]+)”", SECTION)
    assert quoted
    assert [text for text in quoted if text not in STRINGS] == []


def test_the_readme_documents_every_attribute_and_event() -> None:
    observed = re.findall(r"static observedAttributes = \[(?P<names>[^\]]+)\]", SCRIPT)
    names = {name for found in observed for name in re.findall(r'"([a-z-]+)"', found)}
    assert names == {"endpoint", "auth", "app", "project", "back", "api", "marks"}
    for name in names:
        assert f"| `{name}`" in SECTION
    events = set(re.findall(r'new CustomEvent\("([a-z-]+)"', SCRIPT))
    assert events == {
        "nogat-admin-section",
        "nogat-admin-signout",
        "nogat-admin-unauthorized",
    }
    for event in events:
        assert f"| `{event}` |" in SECTION
