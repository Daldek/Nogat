"""Social preview images of the ecosystem's projects.

Plan: docs/plans/2026-12-02-social-preview-images.md (ECO-102).

One design, `design/social/social-image.html`, filled per project and rendered
by Playwright's Chromium into two files: `og-image.png` (1200 x 630, a page's
`og:image`, LinkedIn's 1.91:1) and `github-social-preview.png` (1280 x 640,
uploaded by hand in a repository's Settings, GitHub's 2:1). The content stays
in a centred box that survives either ratio's crop, so each file may be
cropped or scaled.

Colours come from `design/tokens.css` (dark theme, the project's
`--tool-<name>`), the marks from `design/marks/` and Lato from
`design/fonts/`, all inlined, so rendering loads nothing and is repeatable.
`review` adds a contact sheet of every image and mocks of their scaled-down
look: LinkedIn's feed card at 552 px and small thumbnails.
"""

from __future__ import annotations

import base64
import html
import math
import re
from collections.abc import Iterable, Mapping, Sequence
from pathlib import Path
from typing import Any, NamedTuple

ROOT = Path(__file__).resolve().parent.parent
DESIGN = ROOT / "design"
TEMPLATE = DESIGN / "social" / "social-image.html"
OUT = DESIGN / "social"
FONTS = DESIGN / "fonts"

# The projects that get images and their one-line English taglines, shortened
# from `summary` in ecosystem.yaml; at most two lines of the image.
TAGLINES: dict[str, str] = {
    "Nogat": "Shared standards, registry and map of the hydrology tools",
    "Kartograf": "Polish and Czech geodata: DEM, imagery, land cover, soil",
    "Obserwator": "Hydro-meteo data of IMGW-PIB and ČHMÚ, with PMAXTP",
    "Hydrolog": "Hydrologic calculations: tc, SCS-CN, hydrographs, routing",
    "Hydrograf": "Watershed delineation and design hydrographs on the web",
    "Archiwista": "Browse and manage Kartograf and Obserwator data stores",
    "Retman": "Polish natural-language commands over the hydrology tools",
    "Hydraulik": "SFINCS flood models from terrain and design rain",
}


class Size(NamedTuple):
    """One output file of a project: its name and pixel size."""

    file: str
    width: int
    height: int


SIZES = (
    Size("og-image.png", 1200, 630),
    Size("github-social-preview.png", 1280, 640),
)

# GitHub takes an image „under 1 MB”, LinkedIn one of at most 5 MB.
MAX_BYTES = 1_000_000

# The public host of each deployed GUI, for the mocks' link cards.
HOSTS: dict[str, str] = {
    "Obserwator": "obserwator-test.debever.pl",
    "Hydrolog": "hydrolog-test.debever.pl",
    "Hydrograf": "hydrograf-test.debever.pl",
    "Archiwista": "archiwista-test.debever.pl",
}
NO_SITE = "(no public site yet)"


class SocialError(Exception):
    """A problem of the images; `code` is a registry error code (ERR §2)."""

    def __init__(self, code: str, message: str, reason: str) -> None:
        super().__init__(message)
        self.code = code
        self.reason = reason


def _fill(template: str, values: Mapping[str, str]) -> str:
    """Replace every `{{field}}` of the template; an unknown field is an error."""

    def value(match: re.Match[str]) -> str:
        field = match.group(1)
        if field not in values:
            raise SocialError(
                "internal_error", f"no value for {{{{{field}}}}}", "template_field"
            )
        return values[field]

    return re.sub(r"\{\{([a-z_]+)\}\}", value, template)


def _data_url(path: Path, media_type: str) -> str:
    encoded = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{media_type};base64,{encoded}"


def fonts_css() -> str:
    """Return `@font-face` rules of the vendored Lato, inlined as data URLs."""
    faces = (("Lato-Regular.ttf", 400), ("Lato-Bold.ttf", 700))
    return "\n".join(
        '@font-face { font-family: "Nogat Lato"; font-style: normal; '
        f"font-weight: {weight}; "
        f'src: url("{_data_url(FONTS / file, "font/ttf")}") format("truetype"); }}'
        for file, weight in faces
    )


def mark(name: str) -> str:
    """Return the project's mark from design/marks/, without its title."""
    svg = (DESIGN / "marks" / f"{name.lower()}.svg").read_text(encoding="utf-8")
    return re.sub(r"\s*<title>.*?</title>", "", svg).strip()


def contours(width: int, height: int) -> str:
    """Return closed contour lines around a summit near the top right corner."""
    cx, cy = width * 0.86, height * 0.16
    lines = []
    for ring in range(1, 10):
        radius = ring * 50.0
        points = []
        for step in range(96):
            angle = 2 * math.pi * step / 96
            wobble = (
                1
                + 0.09 * math.sin(3 * angle + ring * 0.45)
                + 0.05 * math.cos(5 * angle - ring * 0.7)
            )
            x = cx + radius * wobble * math.cos(angle)
            y = cy + radius * wobble * math.sin(angle) * 0.8
            points.append(f"{x:.1f} {y:.1f}")
        opacity = 1 - (ring - 1) * 0.085
        lines.append(f'<path opacity="{opacity:.2f}" d="M{" L".join(points)} Z"/>')
    return "".join(lines)


def waves(width: int, height: int) -> str:
    """Return three waves across the bottom, as the marks draw water."""
    length, amplitude = 112, 9
    lines = []
    for offset, opacity in ((86, 1.0), (56, 0.55), (26, 0.28)):
        y = height - offset
        d = f"M-{length} {y} q{length / 4} -{amplitude} {length / 2} 0"
        d += f" t{length / 2} 0" * (2 * (width // length) + 6)
        lines.append(f'<path opacity="{opacity}" d="{d}"/>')
    return "".join(lines)


def page(project: Mapping[str, Any], width: int, height: int) -> str:
    """Return the filled page of one project at one size."""
    name = str(project["name"])
    status = str(project.get("status", "active"))
    badge = (
        ""
        if status == "active"
        else f'<span class="status">{html.escape(status.capitalize())}</span>'
    )
    template = TEMPLATE.read_text(encoding="utf-8")
    template = re.sub(r"<!--.*?-->\n", "", template, count=1, flags=re.DOTALL)
    return _fill(
        template,
        {
            "fonts_css": fonts_css(),
            "tokens_css": (DESIGN / "tokens.css").read_text(encoding="utf-8"),
            "project": name.lower(),
            "width": str(width),
            "height": str(height),
            "contours": contours(width, height),
            "waves": waves(width, height),
            "nogat_mark": mark("Nogat"),
            "status": badge,
            "mark": mark(name),
            "name": html.escape(name),
            "tagline": html.escape(TAGLINES[name]),
        },
    )


def projects(registry: Mapping[str, Any], names: Sequence[str]) -> list[dict[str, Any]]:
    """Return the registry entries of the named projects, all of TAGLINES if none."""
    entries = {p["name"]: p for p in registry["projects"]}
    chosen = list(names) or list(TAGLINES)
    for name in chosen:
        if name not in TAGLINES or name not in entries:
            raise SocialError(
                "validation_error",
                f"no social image for {name!r}; one of: {', '.join(TAGLINES)}",
                "unknown_project",
            )
    return [entries[name] for name in chosen]


# Checked in the rendered page: both faces of Lato loaded, the content inside
# its box, the tagline in at most two lines.
_LAYOUT_CHECK = """async () => {
  const faces = await Promise.all([
    document.fonts.load('400 46px "Nogat Lato"'),
    document.fonts.load('700 124px "Nogat Lato"'),
  ]);
  const safe = document.querySelector('.safe');
  const project = document.querySelector('.project');
  const tagline = document.querySelector('.tagline');
  const lineHeight = parseFloat(getComputedStyle(tagline).lineHeight);
  return {
    fonts: faces.every((f) => f.length > 0),
    overflow: safe.scrollHeight > safe.clientHeight
      || project.scrollWidth > safe.clientWidth,
    lines: Math.round(tagline.getBoundingClientRect().height / lineHeight),
  };
}"""


def render(entries: Iterable[Mapping[str, Any]], out: Path = OUT) -> list[Path]:
    """Render both images of every project into `out/<project>/`."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError as e:  # pragma: no cover - the dev group installs it
        raise SocialError(
            "missing_dependency", "playwright is not installed", "playwright"
        ) from e
    written = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            tab = browser.new_page(device_scale_factor=1)
            for project in entries:
                name = str(project["name"])
                for size in SIZES:
                    tab.set_viewport_size({"width": size.width, "height": size.height})
                    tab.set_content(page(project, size.width, size.height))
                    layout = tab.evaluate(_LAYOUT_CHECK)
                    if not layout["fonts"]:
                        raise SocialError(
                            "internal_error", "Lato did not load", "font_not_loaded"
                        )
                    if layout["overflow"] or layout["lines"] > 2:
                        raise SocialError(
                            "validation_error",
                            f"{name}: the text does not fit {size.file}",
                            "text_overflow",
                        )
                    target = out / name.lower() / size.file
                    target.parent.mkdir(parents=True, exist_ok=True)
                    tab.screenshot(path=str(target), type="png", animations="disabled")
                    if target.stat().st_size >= MAX_BYTES:
                        raise SocialError(
                            "validation_error",
                            f"{target.name} of {name} is {target.stat().st_size} "
                            f"bytes, not under {MAX_BYTES}",
                            "image_too_large",
                        )
                    written.append(target)
        finally:
            browser.close()
    return written


def _img(path: Path) -> str:
    return _data_url(path, "image/png")


def _sheet(body: str, css: str) -> str:
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8"><style>'
        f"{fonts_css()}"
        '* { box-sizing: border-box; margin: 0; } body { font-family: "Nogat Lato";'
        " padding: 32px; width: max-content; }"
        f"{css}</style></head><body>{body}</body></html>"
    )


def contact_sheet(entries: Sequence[Mapping[str, Any]], out: Path) -> str:
    """Return the page showing all images at half size, with size and bytes."""
    rows = []
    for project in entries:
        name = str(project["name"])
        cells = []
        for size in SIZES:
            path = out / name.lower() / size.file
            cells.append(
                f'<figure><img src="{_img(path)}" width="{size.width // 2}">'
                f"<figcaption>{name.lower()}/{size.file} · {size.width}×{size.height}"
                f" · {path.stat().st_size:,} B</figcaption></figure>"
            )
        rows.append(f'<div class="row">{"".join(cells)}</div>')
    css = (
        "body { background: #d4cfcf; } h1 { font-size: 28px; margin-bottom: 24px; }"
        ".row { display: flex; gap: 32px; margin-bottom: 28px; align-items: start; }"
        "img { display: block; } figcaption { font-size: 16px; margin-top: 8px; }"
    )
    title = "<h1>Social preview images: og-image.png and github-social-preview.png</h1>"
    return _sheet(title + "".join(rows), css)


def _card(image: Path, title: str, domain: str, width: int, ratio: float) -> str:
    height = round(width / ratio)
    return (
        f'<div class="card" style="width:{width}px">'
        f'<img src="{_img(image)}" style="width:{width}px;height:{height}px">'
        f'<div class="meta"><b>{html.escape(title)}</b>'
        f"<span>{html.escape(domain)}</span></div></div>"
    )


def feed_mock(entries: Sequence[Mapping[str, Any]], out: Path) -> str:
    """Return LinkedIn's feed at 552 px: a site's link card, a repository's."""
    rows = []
    for project in entries:
        name = str(project["name"])
        folder = out / name.lower()
        site = _card(
            folder / "og-image.png",
            f"{name}: {TAGLINES[name]}",
            HOSTS.get(name, NO_SITE),
            552,
            1.91,
        )
        repo = _card(
            folder / "github-social-preview.png",
            f"GitHub - Daldek/{name}: {project.get('summary', '')}",
            "github.com",
            552,
            1.91,
        )
        rows.append(
            f'<div class="row"><div class="post"><i></i>{site}</div>'
            f'<div class="post"><i></i>{repo}</div></div>'
        )
    css = (
        "body { background: #f4f2ee; } .row { display: flex; gap: 32px; }"
        ".post { background: #fff; border-radius: 8px; padding: 16px 0 0;"
        " margin-bottom: 24px; box-shadow: 0 0 0 1px #e0dfdc; }"
        ".post i { display: block; height: 48px; margin: 0 16px 12px;"
        " background: linear-gradient(#e9e5df 0 0) 0 0/40% 14px no-repeat,"
        " linear-gradient(#efebe6 0 0) 0 26px/85% 12px no-repeat; }"
        ".card img { display: block; object-fit: cover; }"
        ".meta { padding: 8px 12px 12px; background: #eef3f8; display: flex;"
        " flex-direction: column; gap: 4px; }"
        ".meta b { font-size: 14px; color: rgba(0,0,0,.9); white-space: nowrap;"
        " overflow: hidden; text-overflow: ellipsis; }"
        ".meta span { font-size: 12px; color: rgba(0,0,0,.6); }"
        "h1 { font-size: 22px; margin-bottom: 16px; }"
    )
    title = (
        "<h1>LinkedIn feed, 552 px: a site's og-image.png (left) and a "
        "repository's github-social-preview.png cropped to 1.91:1 (right)</h1>"
    )
    return _sheet(title + "".join(rows), css)


def thumbnails_mock(entries: Sequence[Mapping[str, Any]], out: Path) -> str:
    """Return the small views: 400 px cards of both files and a 160 px thumbnail."""
    rows = []
    for project in entries:
        name = str(project["name"])
        folder = out / name.lower()
        og, gh = folder / "og-image.png", folder / "github-social-preview.png"
        rows.append(
            '<div class="row">'
            f"{_card(og, name, HOSTS.get(name, NO_SITE), 400, 1200 / 630)}"
            f"{_card(gh, f'Daldek/{name}', 'github.com', 400, 2.0)}"
            f'<div class="small"><img src="{_img(og)}" width="160" height="84">'
            f"<div><b>{html.escape(name)}</b>"
            f"<span>{html.escape(TAGLINES[name])}</span></div></div>"
            "</div>"
        )
    css = (
        "body { background: #ffffff; } .row { display: flex; gap: 28px;"
        " align-items: start; margin-bottom: 24px; }"
        ".card { border: 1px solid #d0d7de; border-radius: 6px; overflow: hidden; }"
        ".card img { display: block; object-fit: cover; }"
        ".meta { padding: 6px 10px; display: flex; flex-direction: column; }"
        ".meta b { font-size: 13px; } .meta span { font-size: 11px; color: #57606a; }"
        ".small { display: flex; gap: 10px; width: 360px; padding: 8px;"
        " border: 1px solid #d0d7de; border-radius: 6px; }"
        ".small img { display: block; border-radius: 4px; }"
        ".small div { display: flex; flex-direction: column; gap: 2px; }"
        ".small b { font-size: 13px; } .small span { font-size: 11px; color: #57606a; }"
        "h1 { font-size: 20px; margin-bottom: 16px; }"
    )
    title = (
        "<h1>Small: og-image.png at 400 px (LinkedIn's thumbnail limit), "
        "github-social-preview.png at 400 px, og-image.png at 160 px</h1>"
    )
    return _sheet(title + "".join(rows), css)


def review(entries: Sequence[Mapping[str, Any]], out: Path = OUT) -> list[Path]:
    """Write the contact sheet and both mocks into `out/review/`."""
    from playwright.sync_api import sync_playwright

    pages = {
        "contact-sheet.png": contact_sheet(entries, out),
        "mock-linkedin-feed.png": feed_mock(entries, out),
        "mock-small-thumbnails.png": thumbnails_mock(entries, out),
    }
    written = []
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            tab = browser.new_page(device_scale_factor=1)
            for file, content in pages.items():
                tab.set_content(content)
                tab.evaluate("document.fonts.ready.then(() => true)")
                target = out / "review" / file
                target.parent.mkdir(parents=True, exist_ok=True)
                tab.screenshot(path=str(target), full_page=True, type="png")
                written.append(target)
        finally:
            browser.close()
    return written
