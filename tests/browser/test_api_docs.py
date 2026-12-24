"""The kit's API page in a browser: design/kit/nogat-api-docs.* (AGI-6.12, ECO-119).

The page is tested where it runs: Chromium through Playwright, its three files laid out
in a throwaway directory as a REST server serves them, at `<prefix>/api/v1/docs/` beside
the document `<prefix>/api/v1/openapi.json`, under a CSP that allows the page's own
server for scripts, styles and requests and nothing else. The document is the specimen's
(design/specimen-api-docs.json); a hostile copy carries markup, a `javascript:` link,
odd ids and references to the prototype's names in its strings. A CSP violation, a
console error other than a refused request, or an uncaught exception fails the test.
"""

from __future__ import annotations

import copy
import functools
import http.server
import json
import re
import shutil
import threading
from collections.abc import Callable, Iterator
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from urllib.parse import quote, urlsplit

import pytest
from playwright.sync_api import (
    Browser,
    Locator,
    Page,
    Playwright,
    expect,
    sync_playwright,
)

ROOT = Path(__file__).resolve().parents[2]
KIT = ROOT / "design" / "kit"
SAMPLE: dict[str, Any] = json.loads(
    (ROOT / "design" / "specimen-api-docs.json").read_text(encoding="utf-8")
)
CSP = "default-src 'none'; script-src 'self'; style-src 'self'; connect-src 'self'"
FILES = ("nogat-api-docs.js", "nogat-api-docs.css")
METHODS = ("get", "put", "post", "delete", "options", "head", "patch", "trace")
MARKUP = '<img src=x onerror="window.pwned = 1">'
ODD_ID = '"><img/src=x/onerror=window.pwned=4>'

WATCH_CSP = """window.cspViolations = [];
document.addEventListener("securitypolicyviolation", (event) =>
  window.cspViolations.push(`${event.violatedDirective} ${event.blockedURI}`));
"""


def _operations(doc: dict[str, Any]) -> list[tuple[str, str, str, str, str]]:
    """(tag, METHOD, path, summary, operationId): by the document's tags, then paths."""
    tags = [tag["name"] for tag in doc["tags"]]
    found = [
        (op["tags"][0], method.upper(), path, op["summary"], op["operationId"])
        for path, item in doc["paths"].items()
        for method, op in item.items()
        if method in METHODS
    ]
    return sorted(found, key=lambda each: tags.index(each[0]))


OPERATIONS = _operations(SAMPLE)


def _hostile() -> dict[str, Any]:
    doc = copy.deepcopy(SAMPLE)
    doc["info"]["title"] = f"Specimen {MARKUP}"
    doc["info"]["description"] = (
        "<script>window.pwned = 2</script> <b>bold</b>\n\n"
        "[bad](javascript:window.pwned=3) [good](https://example.org/a_(b)) "
        "data:text/html,<i>x</i> https://example.org/plain."
    )
    doc["tags"].append({"name": "<i>odd</i>", "description": MARKUP})
    doc["paths"]['/odd/{x}"><img src=x>'] = {
        "get": {
            "operationId": ODD_ID,
            "tags": ["<i>odd</i>"],
            "summary": "<svg onload=window.pwned=5>",
            "description": MARKUP,
            "parameters": [
                {
                    "name": "<u>p</u>",
                    "in": "query",
                    "description": "<img src=x>",
                    "schema": {
                        "type": "string",
                        "enum": ["<i>a</i>"],
                        "default": "<u>d</u>",
                    },
                },
                {
                    "name": "proto",
                    "in": "query",
                    "schema": {"$ref": "#/components/schemas/constructor"},
                },
            ],
            "responses": {
                "400": {
                    "description": MARKUP,
                    "content": {
                        "application/problem+json": {
                            "schema": {"$ref": "#/components/schemas/__proto__"},
                            "example": {"code": "<img src=x onerror=window.pwned=6>"},
                        }
                    },
                }
            },
        }
    }
    return doc


class _Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: Any) -> None:
        pass

    def end_headers(self) -> None:
        self.send_header("Content-Security-Policy", CSP)
        super().end_headers()


def _serve_page(directory: Path, prefix: str, document: str | None) -> None:
    """The kit's page where a server answers it, and the document beside it."""
    docs = directory / prefix / "api" / "v1" / "docs"
    docs.mkdir(parents=True)
    shutil.copy(KIT / "nogat-api-docs.html", docs / "index.html")
    for name in FILES:
        shutil.copy(KIT / name, docs / name)
    if document is not None:
        (docs.parent / "openapi.json").write_text(document, encoding="utf-8")


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Iterator[str]:
    """The page at the root, under prefixes, beside broken documents; the specimen."""
    directory = tmp_path_factory.mktemp("api-docs")
    sample = json.dumps(SAMPLE, ensure_ascii=False)
    _serve_page(directory, "", sample)
    _serve_page(directory, "prefix/deeper", sample)
    _serve_page(directory, "hostile", json.dumps(_hostile(), ensure_ascii=False))
    _serve_page(directory, "missing", None)
    _serve_page(directory, "broken", '{"openapi": "3.1.0", "paths": {')
    _serve_page(directory, "swagger", json.dumps({"swagger": "2.0", "paths": {}}))
    (directory / "kit").mkdir()
    for name in FILES:
        shutil.copy(KIT / name, directory / "kit" / name)
    for name in ("specimen-api-docs.html", "specimen-api-docs.json"):
        shutil.copy(ROOT / "design" / name, directory / name)
    handler = functools.partial(_Handler, directory=str(directory))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"127.0.0.1:{server.server_address[1]}"
    server.shutdown()
    thread.join()


@pytest.fixture(scope="module")
def playwright() -> Iterator[Playwright]:
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="module")
def browser(playwright: Playwright) -> Iterator[Browser]:
    browser = playwright.chromium.launch()
    yield browser
    browser.close()


@dataclass
class Tab:
    page: Page
    requested: list[str]


@pytest.fixture
def tabs(browser: Browser, site: str) -> Iterator[Callable[..., Tab]]:
    """Open a page in a new context, Polish, its requests recorded, its CSP watched."""
    opened: list[Tab] = []
    problems: list[str] = []

    def note(text: str, kind: str) -> None:
        # Chromium reports each refused request (404) as a console error.
        if kind == "error" and not text.startswith("Failed to load resource"):
            problems.append(text)

    def open_tab(path: str, *, scheme: str = "light", width: int = 1280) -> Tab:
        context = browser.new_context(
            viewport={"width": width, "height": 800},
            locale="pl-PL",
            color_scheme=scheme,  # type: ignore[arg-type]
        )
        page = context.new_page()
        page.add_init_script(WATCH_CSP)
        tab = Tab(page, [])
        page.on("request", lambda r: tab.requested.append(r.url))
        page.on("console", lambda m: note(m.text, m.type))
        page.on("pageerror", lambda e: problems.append(str(e)))
        page.goto(f"http://{site}{path}")
        page.locator(".nogat-api-op, .nogat-api-message[role=alert]").first.wait_for()
        opened.append(tab)
        return tab

    yield open_tab
    for tab in opened:
        problems.extend(tab.page.evaluate("window.cspViolations"))
        tab.page.context.close()
    assert problems == []


def _texts(scope: Page | Locator, selector: str) -> list[str]:
    found: list[str] = scope.locator(selector).all_text_contents()
    return found


def _field(scope: Locator, name: str) -> Locator:
    """The field named `name` among those under `scope`, at any depth."""
    head = scope.page.locator(
        ":scope > .nogat-api-field-head > .nogat-api-name",
        has_text=re.compile(f"^{re.escape(name)}$"),
    )
    return scope.locator(".nogat-api-field").filter(has=head)


def _token_themes() -> dict[str, dict[str, str]]:
    """The light and dark values of design/tokens.css, by token name."""
    css = (ROOT / "design" / "tokens.css").read_text("utf-8")
    text = re.sub(r"/\*.*?\*/", "", css, flags=re.DOTALL)
    light: dict[str, str] = {}
    dark: dict[str, str] = {}
    for block in re.finditer(r"(?P<selector>[^{}]+)\{(?P<body>[^{}]*)\}", text):
        tokens = dict(re.findall(r"--([a-z0-9-]+):\s*([^;]+);", block["body"]))
        if ":not(" in block["selector"]:
            dark.update(tokens)
        elif (
            block["selector"].strip().endswith(":root")
            and "data-theme" not in block["selector"]
        ):
            light.update(tokens)
    return {"light": light, "dark": {**light, **dark}}


def _rgb(colour: str) -> str:
    red, green, blue = (int(colour[i : i + 2], 16) for i in (1, 3, 5))
    return f"rgb({red}, {green}, {blue})"


# The list: every operation, by tag


def test_every_operation_appears_under_its_tag_with_method_path_and_summary(
    tabs: Callable[..., Tab],
) -> None:
    page = tabs("/api/v1/docs/").page
    shown = page.locator(".nogat-api-op").evaluate_all(
        """ops => ops.map(op => [
          op.closest("section").querySelector("h2").textContent,
          op.querySelector(".nogat-api-method").textContent,
          op.querySelector(".nogat-api-path").textContent,
          op.querySelector(".nogat-api-op-summary").textContent,
          op.id])"""
    )
    assert [tuple(row) for row in shown] == OPERATIONS
    assert page.title() == "Specimen 1.4.0: API"
    expect(page.get_by_role("heading", level=1)).to_have_text("Specimen 1.4.0")
    links = page.locator(".nogat-api-toc ul a").evaluate_all(
        "links => links.map(link => link.getAttribute('href'))"
    )
    assert links == [f"#{op[4]}" for op in OPERATIONS]
    assert page.locator(".nogat-api-op[open]").count() == 0
    assert _texts(page, ".nogat-api-op .nogat-api-deprecated") == ["przestarzałe"]
    keyed = page.locator(".nogat-api-op:has(.nogat-api-flag[title])").evaluate_all(
        "ops => ops.map(op => op.id)"
    )
    assert keyed == ["specimen_jobs_start", "specimen_store_delete"]


def test_an_operation_shows_its_parameters_responses_and_examples_refs_resolved(
    tabs: Callable[..., Tab],
) -> None:
    page = tabs("/api/v1/docs/#specimen_stations_find").page
    op = page.locator("#specimen_stations_find")
    expect(op).to_have_attribute("open", "")
    # limit and cursor are references to components/parameters
    names = _texts(op, ".nogat-api-part:has(h4:text('Parametry')) .nogat-api-name")
    assert names == ["name", "river", "provider", "limit", "cursor"]
    limit = _field(op, "limit")
    expect(limit.locator(".nogat-api-type")).to_have_text("integer")
    expect(limit.locator(".nogat-api-facets")).to_have_text(
        "Domyślnie: 50Zakres: ≥ 1, ≤ 200"
    )
    first = op.locator(".nogat-api-field").first
    expect(first.locator(".nogat-api-required")).to_have_text("wymagane")
    expect(first.locator(".nogat-api-facets")).to_have_text(
        "Długość: ≥ 2Przykład: Wisła"
    )
    # 400 and 429 are references to components/responses, each with its code
    assert _texts(op, ".nogat-api-status") == ["200", "400", "404", "429"]
    assert _texts(op, ".nogat-api-codes code") == [
        "validation_error",
        "not_found",
        "rate_limited",
    ]
    headers = op.locator("dd").last.locator(
        ":scope > .nogat-api-fields .nogat-api-name"
    )
    expect(headers).to_have_text(["Retry-After"])
    example = op.locator(".nogat-api-example[open] pre")
    expect(example).to_have_count(1)
    media = SAMPLE["paths"]["/stations/find"]["get"]["responses"]["200"]["content"]
    assert json.loads(example.inner_text()) == media["application/json"]["example"]
    address = op.locator(".nogat-api-op-meta code").last
    expect(address).to_have_text(
        re.compile(r"^http://127\.0\.0\.1:\d+/api/v1/stations/find$")
    )


def test_a_body_through_requestbodies_and_a_response_through_allof_are_drawn(
    tabs: Callable[..., Tab],
) -> None:
    page = tabs("/api/v1/docs/#specimen_series_read").page
    body = page.locator(
        "#specimen_series_read .nogat-api-part:has(h4:text('Treść żądania'))"
    )
    expect(body.locator("h4 .nogat-api-required")).to_have_text("wymagana")
    fields = body.locator(
        ".nogat-api-schema > .nogat-api-fields > li > .nogat-api-field-head"
    )
    heads = [" ".join(text.split()) for text in fields.all_inner_texts()]
    assert heads == [
        "station string wymagane",
        "parameter string wymagane",
        "period object | string wymagane",
        "aggregation string | object",
        "fill_gaps boolean",
    ]
    assert _texts(body, ".nogat-api-choice > .nogat-api-sub") == [
        "Dokładnie jeden z wariantów:",
        "Co najmniej jeden z wariantów:",
    ]
    examples = SAMPLE["components"]["requestBodies"]["SeriesRequest"]["content"]
    assert _texts(body, ".nogat-api-example > summary") == [
        "Przykład: Flow of November",
        "Przykład: Daily water level of the last 30 days",
    ]
    shown = json.loads(body.locator(".nogat-api-example[open] pre").inner_text())
    assert shown == examples["application/json"]["examples"]["dates"]["value"]
    codes = (
        page.locator("#specimen_series_read .nogat-api-codes").nth(2).locator("code")
    )
    expect(codes).to_have_text(["unsupported", "calculation_error"])

    page.goto(page.url.split("#")[0] + "#specimen_stations_show")
    show = page.locator("#specimen_stations_show")
    show.locator(".nogat-api-schema > summary").first.click()
    result = _field(show, "result")
    expect(result.locator(".nogat-api-type").first).to_have_text("Station (object)")
    nested = _texts(result, ".nogat-api-name")
    assert nested[:5] == ["result", "code", "name", "provider", "river"]
    assert {"location", "lat", "lon", "crs"} <= set(nested)


def test_a_recursive_schema_is_named_once_not_drawn_again(
    tabs: Callable[..., Tab],
) -> None:
    page = tabs("/api/v1/docs/#specimen_network_route").page
    network = page.locator("#specimen_network_route .nogat-api-field").first
    expect(network.locator(".nogat-api-type").first).to_have_text("Reach (object)")
    assert _texts(network, ".nogat-api-name") == [
        "network",
        "id",
        "length_m",
        "k_h",
        "x",
        "upstream",
    ]
    upstream = network.locator(".nogat-api-field").last
    expect(upstream.locator(".nogat-api-type")).to_have_text("array<Reach, jak wyżej>")
    expect(upstream.locator(".nogat-api-fields")).to_have_count(0)


# Safety: the document's strings are text


def test_document_strings_are_text_and_only_http_addresses_are_links(
    tabs: Callable[..., Tab], site: str
) -> None:
    page = tabs("/hostile/api/v1/docs/").page
    page.evaluate("id => { location.hash = '#' + encodeURIComponent(id); }", ODD_ID)
    op = page.locator(".nogat-api-op[open]")
    expect(op).to_have_count(1)
    assert page.evaluate("id => document.getElementById(id).open", ODD_ID) is True
    expect(op.locator(".nogat-api-op-summary")).to_have_text(
        "<svg onload=window.pwned=5>"
    )
    expect(op.locator(".nogat-api-path")).to_have_text('/odd/{x}"><img src=x>')
    expect(op.locator(".nogat-api-op-meta a")).to_have_attribute(
        "href", f"#{quote(ODD_ID, safe='')}"
    )
    expect(op.locator(".nogat-api-codes code")).to_have_text(
        "<img src=x onerror=window.pwned=6>"
    )
    proto = _field(op, "proto")
    expect(proto.locator(".nogat-api-type")).to_have_text(
        "$ref #/components/schemas/constructor"
    )
    expect(op.locator(".nogat-api-facets").first).to_have_text(
        "Dozwolone: <i>a</i>Domyślnie: <u>d</u>"
    )

    tags = "nogat-api-docs :is(img, svg, script, b, i, u)"
    assert page.locator(tags).count() == 0
    assert page.evaluate("window.pwned") is None
    expect(page.get_by_role("heading", level=1)).to_have_text(
        f"Specimen {MARKUP} 1.4.0"
    )
    assert page.title() == f"Specimen {MARKUP} 1.4.0: API"
    description = page.locator(".nogat-api-header > .nogat-api-prose")
    expect(description).to_contain_text("<script>window.pwned = 2</script> <b>bold</b>")
    expect(description).to_contain_text("[bad](javascript:window.pwned=3)")
    links = description.locator("a").evaluate_all(
        "links => links.map(link => [link.textContent, link.getAttribute('href')])"
    )
    assert links == [
        ["good", "https://example.org/a_(b)"],
        ["https://example.org/plain", "https://example.org/plain"],
    ]
    assert page.locator("a[href^='javascript'], a[href^='data']").count() == 0


# Deep links, the filter and the keyboard


def test_a_deep_link_opens_its_operation_in_view_and_the_list_opens_others(
    tabs: Callable[..., Tab],
) -> None:
    page = tabs("/api/v1/docs/#specimen_jobs_read").page
    op = page.locator("#specimen_jobs_read")
    expect(op).to_have_attribute("open", "")
    expect(op.locator(":scope > summary")).to_be_in_viewport()
    assert page.locator(".nogat-api-op[open]").count() == 1
    page.locator(".nogat-api-toc a[href='#specimen_store_delete']").click()
    other = page.locator("#specimen_store_delete")
    expect(other).to_have_attribute("open", "")
    expect(other.locator(":scope > summary")).to_be_focused()
    expect(other.locator(".nogat-api-op-meta a")).to_have_attribute(
        "href", "#specimen_store_delete"
    )
    expect(other.locator(".nogat-api-access")).to_have_text(
        "Dostęp: klucz w nagłówku X-API-Key"
    )


def test_the_filter_keeps_the_matching_operations_and_their_tags(
    tabs: Callable[..., Tab],
) -> None:
    page = tabs("/api/v1/docs/").page
    field = page.get_by_label("Filtruj operacje")
    count = page.get_by_role("status")
    expect(count).to_have_text(f"Operacje: {len(OPERATIONS)}")
    field.fill("JOBS")
    visible = page.locator(".nogat-api-op:visible")
    expect(visible).to_have_count(2)
    assert visible.evaluate_all("ops => ops.map(op => op.id)") == [
        "specimen_jobs_start",
        "specimen_jobs_read",
    ]
    assert _texts(page, ".nogat-api-group:visible > h2") == ["jobs"]
    expect(count).to_have_text(f"Pasujące: 2 z {len(OPERATIONS)}")
    field.fill("post series")
    expect(visible).to_have_count(2)
    assert visible.evaluate_all("ops => ops.map(op => op.id)") == [
        "specimen_series_read",
        "specimen_series_export",
    ]
    field.fill("nothing matches this")
    expect(visible).to_have_count(0)
    expect(page.get_by_text("Żadna operacja nie pasuje do filtru.")).to_be_visible()
    field.press("Escape")
    expect(visible).to_have_count(len(OPERATIONS))
    expect(count).to_have_text(f"Operacje: {len(OPERATIONS)}")
    # A deep link to an operation the filter hides clears the filter.
    field.fill("jobs")
    page.evaluate("location.hash = '#specimen_server'")
    expect(page.locator("#specimen_server")).to_have_attribute("open", "")
    expect(field).to_have_value("")


def test_the_keyboard_alone_finds_and_opens_an_operation(
    tabs: Callable[..., Tab],
) -> None:
    page = tabs("/api/v1/docs/").page
    page.keyboard.press("Tab")
    expect(page.get_by_role("link", name="Przejdź do operacji")).to_be_focused()
    page.keyboard.press("/")
    expect(page.get_by_label("Filtruj operacje")).to_be_focused()
    page.keyboard.type("network")
    page.keyboard.press("Tab")
    expect(page.get_by_role("link", name="network", exact=True)).to_be_focused()
    page.keyboard.press("Tab")
    page.keyboard.press("Enter")
    op = page.locator("#specimen_network_route")
    expect(op).to_have_attribute("open", "")
    expect(op.locator(":scope > summary")).to_be_focused()
    page.keyboard.press("Enter")
    expect(op).not_to_have_attribute("open", "")


# Where it runs: any prefix, its own server only, both themes, failures named


def test_behind_a_prefix_the_page_asks_its_own_server_for_its_files_and_document(
    tabs: Callable[..., Tab], site: str
) -> None:
    tab = tabs("/prefix/deeper/api/v1/docs/")
    page = tab.page
    expect(page.locator(".nogat-api-op")).to_have_count(len(OPERATIONS))
    assert {urlsplit(url).netloc for url in tab.requested} == {site}
    assert sorted({urlsplit(url).path for url in tab.requested}) == [
        "/prefix/deeper/api/v1/docs/",
        "/prefix/deeper/api/v1/docs/nogat-api-docs.css",
        "/prefix/deeper/api/v1/docs/nogat-api-docs.js",
        "/prefix/deeper/api/v1/openapi.json",
    ]
    base = page.locator(".nogat-api-meta dd").first
    expect(base).to_contain_text(f"http://{site}/prefix/deeper/api/v1")
    expect(page.locator(".nogat-api-meta a").first).to_have_attribute(
        "href", f"http://{site}/prefix/deeper/api/v1/openapi.json"
    )


@pytest.mark.parametrize("scheme", ["light", "dark"])
def test_both_themes_take_the_identitys_colours_without_tokens_css(
    tabs: Callable[..., Tab], scheme: str
) -> None:
    page = tabs("/api/v1/docs/", scheme=scheme).page
    colours: dict[str, str] = page.evaluate(
        """() => {
          const style = getComputedStyle(document.documentElement);
          const rules = [...document.styleSheets[0].cssRules];
          const root = rules.find(rule => rule.selectorText === ":root");
          return Object.fromEntries([...root.style].map(name =>
            [name.replace("--nogat-api-", ""), style.getPropertyValue(name).trim()]));
        }"""
    )
    tokens = _token_themes()[scheme]
    assert len(colours) >= 20
    assert colours == {name: tokens[name] for name in colours}
    background = page.evaluate("getComputedStyle(document.body).backgroundColor")
    assert background == _rgb(tokens["bg"])
    text = page.locator("nogat-api-docs").evaluate("e => getComputedStyle(e).color")
    assert text == _rgb(tokens["text"])


@pytest.mark.parametrize(
    ("prefix", "reason"),
    [
        ("missing", "serwer odpowiedział 404"),
        ("broken", "odpowiedź nie jest JSON-em"),
        ("swagger", "to nie jest dokument OpenAPI 3"),
    ],
)
def test_a_document_the_page_cannot_draw_is_named_with_a_link_to_it(
    tabs: Callable[..., Tab], site: str, prefix: str, reason: str
) -> None:
    page = tabs(f"/{prefix}/api/v1/docs/").page
    alert = page.get_by_role("alert")
    expect(alert).to_have_text(
        f"Nie udało się wczytać dokumentu OpenAPI: {reason}. Dokument OpenAPI"
    )
    expect(alert.get_by_role("link")).to_have_attribute(
        "href", f"http://{site}/{prefix}/api/v1/openapi.json"
    )


def test_words_given_over_the_polish_ones_redraw_the_page(
    tabs: Callable[..., Tab],
) -> None:
    page = tabs("/api/v1/docs/").page
    page.evaluate(
        """() => { document.querySelector("nogat-api-docs").texts =
          { filter: "Filter operations", count: "Operations: {total}" }; }"""
    )
    expect(page.get_by_label("Filter operations")).to_be_visible()
    expect(page.get_by_role("status")).to_have_text(f"Operations: {len(OPERATIONS)}")
    expect(page.get_by_role("link", name="Przejdź do operacji")).to_have_count(1)


def test_specimen_draws_the_sample_document(tabs: Callable[..., Tab]) -> None:
    tab = tabs("/specimen-api-docs.html")
    expect(tab.page.locator(".nogat-api-op")).to_have_count(len(OPERATIONS))
    assert sorted({urlsplit(url).path for url in tab.requested}) == [
        "/kit/nogat-api-docs.css",
        "/kit/nogat-api-docs.js",
        "/specimen-api-docs.html",
        "/specimen-api-docs.json",
    ]
