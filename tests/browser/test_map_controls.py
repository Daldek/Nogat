"""The kit's map controls in a browser (DEV-15.19, ECO-103).

The base-map control of design/kit/nogat-basemaps.js and the legend of
design/kit/nogat-map-legend.js are tested where they run: Chromium through
Playwright, on a page of a GUI's kind (map_controls/) served from a throwaway
directory under CSP `'self'`, on MapLibre GL JS 6.14.0 vendored in
basemaps/vendor/. The page draws no base map, so it asks nothing of a
provider; the adapters are tested in test_basemaps.py. An uncaught exception,
a console error, an unhandled rejection or a CSP violation fails the test.
"""

from __future__ import annotations

import functools
import http.server
import json
import shutil
import threading
from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal

import pytest
from playwright.sync_api import (
    Browser,
    FloatRect,
    Locator,
    Page,
    Playwright,
    ViewportSize,
    expect,
    sync_playwright,
)

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
FIXTURES = HERE / "map_controls"
MAPLIBRE = HERE / "basemaps" / "vendor" / "maplibre-gl-6.14.0"
PHONE: ViewportSize = {"width": 390, "height": 844}
DESKTOP: ViewportSize = {"width": 1440, "height": 900}
Theme = Literal["light", "dark"]
THEMES: tuple[Theme, ...] = ("light", "dark")
# The tokens --surface and --text in each theme.
SURFACE = {"light": "rgb(255, 255, 255)", "dark": "rgb(22, 27, 34)"}
TEXT = {"light": "rgb(43, 43, 43)", "dark": "rgb(230, 237, 243)"}
# MapLibre's margin around a control in its corner, and the gap the kit keeps.
MARGIN = 10
GAP = 8
CSP = "; ".join(
    [
        "default-src 'self'",
        "script-src 'self'",
        "style-src 'self'",
        "worker-src 'self'",
        "child-src blob:",
        "img-src 'self' data: blob:",
        "connect-src 'self'",
        "font-src 'self'",
        "object-src 'none'",
        "base-uri 'none'",
        "form-action 'self'",
        "frame-ancestors 'none'",
    ]
)


class _Site(http.server.SimpleHTTPRequestHandler):
    """The page, the kit, the tokens and MapLibre, each under the GUI's CSP."""

    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".mjs": "text/javascript",
        ".js": "text/javascript",
    }

    def log_message(self, format: str, *args: Any) -> None:
        pass

    def end_headers(self) -> None:
        self.send_header("Content-Security-Policy", CSP)
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


@pytest.fixture(scope="module")
def site(tmp_path_factory: pytest.TempPathFactory) -> Iterator[str]:
    """The page over HTTP, the kit as a GUI copies it."""
    directory = tmp_path_factory.mktemp("map_controls")
    shutil.copytree(FIXTURES, directory, dirs_exist_ok=True)
    shutil.copytree(ROOT / "design" / "kit", directory / "kit")
    shutil.copy(ROOT / "design" / "tokens.css", directory / "tokens.css")
    shutil.copytree(MAPLIBRE, directory / "vendor" / MAPLIBRE.name)
    handler = functools.partial(_Site, directory=str(directory))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    yield f"http://127.0.0.1:{server.server_address[1]}"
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
    """The page with its map and controls, and what the browser said."""

    page: Page
    url: str
    problems: list[str] = field(default_factory=list)

    def run(self, script: str, arg: Any = None) -> Any:
        """The value of `script`, a function of the page's `mapTest` and `arg`."""
        return self.page.evaluate(f"([arg]) => ({script})(window.mapTest, arg)", [arg])

    def load(self) -> None:
        """Open the page and wait until its map has loaded with the controls."""
        self.page.goto(self.url)
        self.page.wait_for_function(
            "() => window.mapTest && window.mapTest.ready", timeout=15000
        )

    @property
    def button(self) -> Locator:
        """The base-map control's button."""
        return self.page.locator(".nogat-basemap-control-button")

    @property
    def dialog(self) -> Locator:
        """The base-map control's dialog, open or not."""
        return self.page.locator(".nogat-basemap-control-dialog")

    @property
    def legend(self) -> Locator:
        """The legend."""
        return self.page.locator("nogat-map-legend")

    @property
    def fold(self) -> Locator:
        """The legend's fold button."""
        return self.page.get_by_role("button", name="Legenda")

    def box(self, locator: Locator) -> FloatRect:
        """The box of what `locator` finds, which is drawn."""
        box = locator.bounding_box()
        assert box is not None
        return box

    def map_box(self) -> FloatRect:
        return self.box(self.page.locator("#the-map"))

    def colour(self, locator: Locator, name: str) -> str:
        """A computed colour of what `locator` finds."""
        value: str = locator.evaluate(f"e => getComputedStyle(e).{name}")
        return value

    def subheadings(self) -> list[str]:
        """The legend's subheadings, the parts' labels in their order."""
        return self.legend.get_by_role("heading", level=3).all_inner_texts()


@pytest.fixture
def tabs(browser: Browser, site: str) -> Iterator[Callable[..., Tab]]:
    """Open the page in a new context: `allowed` entries, the legend's `key`."""
    opened: list[Tab] = []

    def open_tab(
        *,
        viewport: ViewportSize = DESKTOP,
        theme: Theme = "light",
        allowed: list[str] | None = None,
        key: str | None = None,
        kept: dict[str, str] | None = None,
        touch: bool = False,
    ) -> Tab:
        query = [f"allowed={','.join(allowed)}"] if allowed is not None else []
        query += [f"key={key}"] if key is not None else []
        url = f"{site}/page.html" + (f"?{'&'.join(query)}" if query else "")
        context = browser.new_context(
            viewport=viewport, color_scheme=theme, has_touch=touch
        )
        for name, value in (kept or {}).items():
            context.add_init_script(
                f"localStorage.setItem({json.dumps(name)}, {json.dumps(value)})"
            )
        page = context.new_page()
        tab = Tab(page, url)

        def note(text: str, kind: str) -> None:
            if kind == "error":
                tab.problems.append(text)

        page.on("console", lambda m: note(m.text, m.type))
        page.on("pageerror", lambda e: tab.problems.append(str(e)))
        opened.append(tab)
        tab.load()
        return tab

    yield open_tab
    problems: list[str] = []
    for tab in opened:
        state = tab.page.evaluate(
            "() => { const t = window.mapTest || {};"
            " return [t.problems || [], t.cspViolations || []]; }"
        )
        problems += [f"page: {p}" for p in state[0]]
        problems += [f"CSP: {v}" for v in state[1]]
        problems += tab.problems
        tab.page.context.close()
    assert problems == []


# The base-map control (K1 of the plan)


@pytest.mark.parametrize("theme", THEMES)
def test_the_control_opens_beside_its_button_and_a_choice_closes_it(
    tabs: Callable[..., Tab], theme: Theme
) -> None:
    tab = tabs(theme=theme)
    button = tab.page.get_by_role("button", name="Podkład mapy")
    expect(button).to_have_attribute("aria-haspopup", "dialog")
    expect(button).to_have_attribute("aria-expanded", "false")
    expect(button).to_have_attribute("title", "Podkład mapy: OpenFreeMap szary")
    own, area = tab.box(button), tab.map_box()
    assert (own["width"], own["height"]) == (36, 36)
    assert area["x"] + area["width"] - (own["x"] + own["width"]) == MARGIN
    assert own["y"] - area["y"] == MARGIN
    assert tab.colour(button, "backgroundColor") == SURFACE[theme]
    assert tab.colour(button, "color") == TEXT[theme]

    button.click()
    dialog = tab.page.get_by_role("dialog", name="Podkład mapy")
    expect(dialog).to_be_visible()
    expect(button).to_have_attribute("aria-expanded", "true")
    box = tab.box(dialog)
    assert box["x"] + box["width"] == pytest.approx(own["x"] - GAP, abs=1)
    assert box["y"] == pytest.approx(own["y"], abs=1)
    assert tab.colour(dialog, "backgroundColor") == SURFACE[theme]
    group = dialog.get_by_role("radiogroup", name="Podkład kartograficzny")
    assert group.get_by_role("radio").count() == 4
    expect(group.get_by_role("radio", name="OpenFreeMap szary")).to_be_focused()
    expect(group.get_by_role("radio", name="OpenFreeMap szary")).to_be_checked()

    dialog.get_by_text("Ortofotomapa GUGiK").click()
    expect(tab.dialog).to_be_hidden()
    expect(button).to_be_focused()
    expect(button).to_have_attribute("aria-expanded", "false")
    expect(button).to_have_attribute("title", "Podkład mapy: Ortofotomapa GUGiK")
    assert tab.run("t => [t.changes, t.switcher.value]") == [
        ["gugik-ortho"],
        "gugik-ortho",
    ]
    assert tab.page.evaluate("() => localStorage.getItem('nogat-basemap')") == (
        "gugik-ortho"
    )


def test_esc_and_a_click_outside_close_it_and_focus_returns_to_the_button(
    tabs: Callable[..., Tab],
) -> None:
    tab = tabs()
    tab.button.click()
    expect(tab.dialog).to_be_visible()
    tab.page.keyboard.press("Escape")
    expect(tab.dialog).to_be_hidden()
    expect(tab.button).to_be_focused()
    expect(tab.button).to_have_attribute("aria-expanded", "false")

    view = tab.run("t => t.map.getCenter().toArray()")
    tab.button.click()
    expect(tab.dialog).to_be_visible()
    area = tab.map_box()
    tab.page.mouse.click(area["x"] + 200, area["y"] + area["height"] / 2)
    expect(tab.dialog).to_be_hidden()
    expect(tab.button).to_be_focused()

    # The first click outside only closes the dialog: the panel's button is not pressed.
    tab.button.click()
    expect(tab.dialog).to_be_visible()
    outside = tab.box(tab.page.locator("#outside"))
    tab.page.mouse.click(
        outside["x"] + outside["width"] / 2, outside["y"] + outside["height"] / 2
    )
    expect(tab.dialog).to_be_hidden()
    expect(tab.button).to_be_focused()
    assert tab.run("t => [t.changes, t.outside]") == [[], 0]
    assert tab.run("t => t.map.getCenter().toArray()") == view


def test_the_arrows_move_between_the_entries_and_keep_it_open(
    tabs: Callable[..., Tab],
) -> None:
    tab = tabs()
    tab.button.focus()
    tab.page.keyboard.press("Enter")
    expect(tab.dialog).to_be_visible()
    radios = tab.dialog.get_by_role("radio")
    expect(radios.nth(0)).to_be_focused()
    tab.page.keyboard.press("ArrowDown")
    tab.page.keyboard.press("ArrowDown")
    expect(radios.nth(2)).to_be_focused()
    expect(radios.nth(2)).to_be_checked()
    expect(tab.dialog).to_be_visible()
    assert tab.run("t => t.changes") == ["gugik-osm", "gugik-ortho"]
    # Tab stays in the dialog: on a wide screen its one stop is the radio.
    tab.page.keyboard.press("Tab")
    expect(radios.nth(2)).to_be_focused()
    tab.page.keyboard.press("Enter")
    expect(tab.dialog).to_be_hidden()
    expect(tab.button).to_be_focused()
    expect(tab.button).to_have_attribute("title", "Podkład mapy: Ortofotomapa GUGiK")
    # Space on the entry shown chooses it again and closes the dialog, with no event.
    tab.page.keyboard.press("Enter")
    expect(radios.nth(2)).to_be_focused()
    tab.page.keyboard.press("Space")
    expect(tab.dialog).to_be_hidden()
    expect(tab.button).to_be_focused()
    assert tab.run("t => t.changes") == ["gugik-osm", "gugik-ortho"]
    # Space on another entry, one the GUI focused, chooses it and closes the dialog.
    tab.page.keyboard.press("Enter")
    radios.nth(3).focus()
    tab.page.keyboard.press("Space")
    expect(tab.dialog).to_be_hidden()
    expect(tab.button).to_be_focused()
    assert tab.run("t => t.changes") == ["gugik-osm", "gugik-ortho", "none"]


def test_the_title_follows_a_value_and_words_the_gui_sets(
    tabs: Callable[..., Tab],
) -> None:
    tab = tabs()
    tab.run("t => { t.switcher.value = 'gugik-osm'; }")
    tab.button.hover()
    expect(tab.button).to_have_attribute(
        "title", "Podkład mapy: OSM GUGiK szary (tylko Polska)"
    )
    tab.run("t => { t.switcher.value = 'none'; }")
    tab.button.focus()
    expect(tab.button).to_have_attribute("title", "Podkład mapy: bez podkładu")
    tab.run(
        "t => { t.switcher.texts = {control: 'Base map', close: 'Close',"
        " none: 'no base map', labels: {openfreemap: 'OpenFreeMap grey'}}; }"
    )
    english = tab.page.get_by_role("button", name="Base map")
    expect(english).to_have_attribute("title", "Base map: no base map")
    tab.run("t => { t.switcher.value = 'openfreemap'; }")
    english.click()
    expect(tab.page.get_by_role("dialog", name="Base map")).to_be_visible()
    expect(tab.dialog.get_by_role("radio", name="OpenFreeMap grey")).to_be_focused()


def test_without_an_entry_there_is_no_button(tabs: Callable[..., Tab]) -> None:
    tab = tabs(allowed=[])
    expect(tab.page.locator(".nogat-basemap-control")).to_be_hidden()
    assert tab.page.get_by_role("button", name="Podkład mapy").count() == 0
    tab.run("t => { t.switcher.entries = t.catalogue.entries; }")
    expect(tab.button).to_be_visible()
    expect(tab.button).to_have_attribute("title", "Podkład mapy: OpenFreeMap szary")
    tab.button.click()
    expect(tab.dialog).to_be_visible()
    # Entries taken away close the dialog with the button.
    tab.run("t => { t.switcher.entries = []; }")
    expect(tab.dialog).to_be_hidden()
    expect(tab.page.locator(".nogat-basemap-control")).to_be_hidden()


@pytest.mark.parametrize("theme", THEMES)
def test_on_a_phone_the_dialog_is_a_sheet_from_the_bottom(
    tabs: Callable[..., Tab], theme: Theme
) -> None:
    tab = tabs(viewport=PHONE, theme=theme, touch=True)
    tab.button.tap()
    sheet = tab.page.get_by_role("dialog", name="Podkład mapy")
    expect(sheet).to_be_visible()
    box = tab.box(sheet)
    assert (box["x"], box["width"]) == (0, PHONE["width"])
    assert box["y"] + box["height"] == PHONE["height"]
    assert tab.colour(sheet, "backgroundColor") == SURFACE[theme]
    assert sheet.evaluate("d => getComputedStyle(d, '::backdrop').backgroundColor") == (
        "rgba(1, 4, 9, 0.5)"
    )
    close = sheet.get_by_role("button", name="Zamknij")
    expect(close).to_be_visible()
    # Tab moves between „Zamknij” and the radio, inside the sheet.
    expect(sheet.get_by_role("radio", name="OpenFreeMap szary")).to_be_focused()
    tab.page.keyboard.press("Tab")
    expect(close).to_be_focused()
    tab.page.keyboard.press("Tab")
    expect(sheet.get_by_role("radio", name="OpenFreeMap szary")).to_be_focused()
    close.tap()
    expect(tab.dialog).to_be_hidden()
    expect(tab.button).to_be_focused()
    # A tap above the sheet closes it too, a tap on an entry chooses it.
    tab.button.tap()
    tab.page.touchscreen.tap(PHONE["width"] / 2, 200)
    expect(tab.dialog).to_be_hidden()
    tab.button.tap()
    sheet.get_by_text("bez podkładu").tap()
    expect(tab.dialog).to_be_hidden()
    assert tab.run("t => t.changes") == ["none"]
    expect(tab.button).to_have_attribute("title", "Podkład mapy: bez podkładu")


# The legend (K2 of the plan)


@pytest.mark.parametrize("theme", THEMES)
def test_the_legend_is_one_card_bottom_left_that_folds(
    tabs: Callable[..., Tab], theme: Theme
) -> None:
    tab = tabs(theme=theme)
    box, area = tab.box(tab.legend), tab.map_box()
    assert box["width"] == 196
    assert box["x"] - area["x"] == MARGIN
    assert area["y"] + area["height"] - (box["y"] + box["height"]) == MARGIN
    assert tab.colour(tab.legend, "backgroundColor") == SURFACE[theme]
    expect(tab.page.get_by_role("heading", name="Legenda", level=2)).to_be_visible()
    assert tab.subheadings() == ["Stacje", "Zlewnia"]
    expect(tab.fold).to_have_attribute("aria-expanded", "true")

    tab.fold.click()
    expect(tab.fold).to_have_attribute("aria-expanded", "false")
    expect(tab.legend.locator("section").first).to_be_hidden()
    folded = tab.box(tab.legend)
    assert folded["width"] < 196
    assert folded["y"] + folded["height"] == pytest.approx(box["y"] + box["height"])
    tab.fold.press("Enter")
    expect(tab.fold).to_have_attribute("aria-expanded", "true")
    expect(tab.legend.locator("section").first).to_be_visible()
    tab.fold.press("Space")
    expect(tab.fold).to_have_attribute("aria-expanded", "false")
    # Nothing is kept without a storage key.
    assert tab.page.evaluate("() => Object.keys(localStorage)") == []
    tab.load()
    expect(tab.fold).to_have_attribute("aria-expanded", "true")


def test_the_fold_is_kept_under_the_guis_storage_key(
    tabs: Callable[..., Tab],
) -> None:
    tab = tabs(key="mapa/legenda")
    tab.fold.click()
    assert tab.page.evaluate("() => localStorage.getItem('mapa/legenda')") == "folded"
    tab.load()
    expect(tab.fold).to_have_attribute("aria-expanded", "false")
    expect(tab.legend).to_have_attribute("folded", "")
    tab.fold.click()
    assert tab.page.evaluate("() => localStorage.getItem('mapa/legenda')") == "open"
    tab.load()
    expect(tab.fold).to_have_attribute("aria-expanded", "true")


def test_on_a_phone_the_legend_opens_folded_unless_a_fold_is_kept(
    tabs: Callable[..., Tab],
) -> None:
    tab = tabs(viewport=PHONE)
    expect(tab.fold).to_have_attribute("aria-expanded", "false")
    expect(tab.legend.locator("section").first).to_be_hidden()
    tab.fold.click()
    assert tab.box(tab.legend)["width"] == 196
    kept = tabs(viewport=PHONE, key="mapa/legenda", kept={"mapa/legenda": "open"})
    expect(kept.fold).to_have_attribute("aria-expanded", "true")


def test_a_tall_legend_scrolls_inside_under_its_heading(
    tabs: Callable[..., Tab],
) -> None:
    tab = tabs()
    tab.run(
        "t => t.legend.append(t.part('many', 'Klasy', t.rows(...Array.from("
        "{length: 60}, (_, i) => t.row('fill', 'catchment', `Klasa ${i + 1}`)))))"
    )
    area = tab.map_box()
    box = tab.box(tab.legend)
    assert box["height"] == pytest.approx(area["height"] - 2 * MARGIN, abs=1)
    assert tab.legend.evaluate("e => e.scrollHeight > e.clientHeight")
    tab.legend.evaluate("e => { e.scrollTop = e.scrollHeight; }")
    heading = tab.box(tab.fold)
    assert heading["y"] == pytest.approx(box["y"] + 1, abs=1)
    expect(tab.legend.get_by_text("Klasa 60")).to_be_in_viewport()
    # A smaller window gives the legend less room.
    tab.page.set_viewport_size({"width": 1200, "height": 600})
    tab.page.wait_for_function(
        "() => document.querySelector('nogat-map-legend')"
        ".getBoundingClientRect().height <= 600 - 20"
    )


def test_parts_come_and_go_with_their_sections(tabs: Callable[..., Tab]) -> None:
    tab = tabs()
    tab.run(
        "t => { const part = t.part('dem', 'Wysokość terenu [m n.p.m.]',"
        " t.ramp('dem', '90', '250', '450', '725')); part.dataset.wide = '';"
        " t.legend.append(part); }"
    )
    expect(tab.legend.get_by_role("heading", level=3)).to_have_count(3)
    assert tab.subheadings() == ["Stacje", "Zlewnia", "Wysokość terenu [m n.p.m.]"]
    expect(tab.legend).to_have_js_property("offsetWidth", 280)
    ticks = tab.legend.locator(".nogat-legend-ramp span").all_inner_texts()
    assert ticks == ["90", "250", "450", "725"]
    tab.run("t => t.legend.querySelector('[data-part=dem]').remove()")
    expect(tab.legend).to_have_js_property("offsetWidth", 196)
    assert tab.subheadings() == ["Stacje", "Zlewnia"]

    # A part relabelled, emptied and filled again, or put first, keeps its subheading.
    tab.run(
        "t => { t.legend.querySelector('[data-part=catchment]').dataset.label"
        " = 'Zlewnia stacji'; }"
    )
    expect(tab.legend.get_by_role("heading", level=3).nth(1)).to_have_text(
        "Zlewnia stacji"
    )
    tab.run(
        "t => t.legend.querySelector('[data-part=catchment]')"
        ".replaceChildren(t.rows(t.row('line', 'river', 'Ciek')))"
    )
    expect(tab.legend.locator("[data-part=catchment] > :first-child")).to_have_text(
        "Zlewnia stacji"
    )
    tab.run("t => t.legend.prepend(t.legend.querySelector('[data-part=catchment]'))")
    expect(tab.legend.locator(":scope > :first-child")).to_have_class(
        "nogat-map-legend-title"
    )
    expect(tab.legend.get_by_role("heading", level=3)).to_have_text(
        ["Zlewnia stacji", "Stacje"]
    )
    # The GUI's own children replaced: the heading „Legenda” comes back first.
    tab.run("t => t.legend.replaceChildren(...t.legend.querySelectorAll('section'))")
    expect(tab.legend.locator(":scope > :first-child")).to_have_class(
        "nogat-map-legend-title"
    )
    expect(tab.fold).to_be_visible()

    # Without a part there is no card, nor its corner's margin; a part brings it back.
    tab.run("t => t.legend.querySelectorAll('section').forEach((s) => s.remove())")
    expect(tab.legend).to_be_hidden()
    expect(tab.page.locator(".nogat-map-legend-control")).to_be_hidden()
    tab.run(
        "t => t.legend.append(t.part('river', 'Cieki',"
        " t.rows(t.row('line', 'river', 'Ciek'))))"
    )
    expect(tab.legend).to_be_visible()
    assert tab.subheadings() == ["Cieki"]


def test_a_label_is_text_never_markup(tabs: Callable[..., Tab]) -> None:
    tab = tabs()
    label = '<img src="x" onerror="window.mapTest.injected = true">Stacje'
    tab.run(
        "(t, label) => { t.legend.querySelector('section').dataset.label = label; }",
        label,
    )
    expect(tab.legend.get_by_role("heading", level=3).first).to_have_text(label)
    assert tab.legend.locator("img").count() == 0
    assert tab.run("t => t.injected === undefined")
