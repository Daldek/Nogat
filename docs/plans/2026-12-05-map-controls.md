# Plan: the base-map switcher out of the legend, and one map legend in every GUI

Status: approved 2026-12-05 by the author's answers to questions 1 to 5, each as recommended.

Requirements: HUB-5.2, DEV-17.4, DEV-17.5 and DEV-3.4, DEV §15 (DEV-15.3 the visual identity, DEV-15.6 the kit copied byte for byte, DEV-15.15 base maps), REL-1.1 and REL-1.4 (the kit's versions), ECO-055, ECO-089 (one set of base maps in the kit). Plans [`2026-11-24-shared-base-maps.md`](2026-11-24-shared-base-maps.md) (B3, the switcher), [`2026-11-24-hydrograf-maplibre.md`](2026-11-24-hydrograf-maplibre.md) (M11, controls kept in their corners), [`2026-11-01-visual-identity.md`](2026-11-01-visual-identity.md) (the mockups).

## The author's request (2026-12-05)

> „nie podoba mi sie, ze wybor podkladu mapowego jest w legendzie. Albo trzeba zmienic forme, zeby zajmowalo to zdecydowanie mniej miejsca, np. lista rozwijana, albo zrobic osobna ikonke z warstwami podkladowymi, cos w stylu google maps.” — in the next minor.
>
> „na kiedy zostalo ujednolicenie wygladu legendy w projektach? Obserwator i Archiwista maja podobny widok, ale Hydrograf wciaz odstaje.”

## Facts (checked 2026-12-05)

The kit is 1.4.2 in Nogat `develop` and in Obserwator 3.5.1. Screens were taken at 1440 × 900 of `obserwator gui serve` (:8060, v3.5.1) and Hydrograf (:8080, v0.8.0). Archiwista's local GUI answers only over HTTPS with sign-in, so its legend was read in code.

- **The switcher.** The kit's `<nogat-basemaps>` (`design/kit/nogat-basemaps.js`, `.css`) is a radio list (`role="radiogroup"`, „Podkład kartograficzny”) of the allowed entries, then „bez podkładu”. It marks a failing entry „Podkład nie odpowiada” and keeps the choice in `localStorage` `nogat-basemap`. It has no compact form and no map control.
- **Placement in Obserwator:** in the map legend (`gui/web/src/map.js:4-6`) under „Podkłady kartograficzne”. The four entries take about a third of the legend's height: about 120 px of a legend of about 400 px in the screen.
- **Placement in Archiwista:** in its legend card, `.legend-basemaps` (`web/src/map/legend.js`).
- **Placement in Hydrograf:** in its left layers panel, group „Podkłady kartograficzne” (`frontend/js/layers.js:713-715`), with the overlay „Mapa zagrożenia powodziowego” in the same group.
- **The legend in Obserwator and Archiwista:** one card in the bottom-left corner with the heading „Legenda”. Archiwista folds it (`legend.js:64-68`, `aria-expanded`); Obserwator lists symbols, notes and the switcher.
- **The legend in Hydrograf:** one MapLibre control per layer, each its own rounded card with a shadow, stacked in the bottom-left corner (`frontend/js/map.js:1013-1099`, `.layer-legend`, `css/app.css` about `:292-307`). With land cover and the DEM on, the screen shows two cards, „Pokrycie terenu” and „Wysokość terenu [m n.p.m.]”, with no common heading and no folding.
- **Rules:** `design/README.md:224` says „Map controls: legend bottom-left, zoom bottom-right … No floating glass cards over the map.” Nogat's mockup of Hydrograf (`design/mockups/hydrograf/index.html:288`, `mockup.css` about `:300-320`) draws one `.map-legend` of 196 px with a heading per part and a colour ramp, the look Obserwator and Archiwista have. No ECO decision, kit element or plan step brings Hydrograf to it: the MapLibre plan's M11 kept its controls „in the same corner”, and the base-maps plan placed only the switcher. **So the legend's unification was never scheduled.**

## Design

### K1. The switcher as a map control (the author's second option)
- The kit gains `maplibreBasemapControl(map, switcher, options)`: a MapLibre `IControl`. It is a 36 px button with a layers icon (two stacked sheets, the kit's icon style) named „Podkład mapy”, in the top-right corner.
- A click opens a popover beside the button holding today's `<nogat-basemaps>`, unchanged: the same list, failure mark, memory and event. Esc, a click outside or a choice closes it, and focus returns to the button.
- On a phone (≤ 860 px) the popover is a sheet from the bottom.
- The button shows the entry in use in its `title`, „Podkład mapy: OpenFreeMap szary”.
- Without allowed entries (`basemaps = []`) there is no button.
- The legend loses its „Podkłady kartograficzne” part.

### K2. One legend: `<nogat-map-legend>`
- The kit gains `nogat-map-legend.js` and `.css`: a frame, not the content.
- The frame is one card in the bottom-left corner, 196 px wide, 280 px on a wide screen when a part needs it. Its heading is „Legenda” with a fold button (`aria-expanded`), and the fold is remembered per GUI in `localStorage`.
- Parts come as children `<section data-part="id" data-label="…">`. Each has a subheading, and the kit's rows are swatch + text, a colour ramp with ticks, or a note.
- It scrolls inside when taller than the map's free height. On a phone it folds by default above the sheet.
- Each GUI fills the parts with its own content (Obserwator's symbols, Archiwista's footprints, Hydrograf's land cover, DEM ramp, streams and MZP classes), as `<nogat-admin>` takes the app's own sections.
- Hydrograf's per-layer controls become parts of one legend: a part appears with its layer and goes with it.

### K3. Releases (producers first)
- Kit 1.5.0 (a minor: two new exports, nothing removed; REL-1.1).
- Then each GUI copies it in its next minor:
  - Obserwator `v3.6.0`, the minor the author named;
  - Archiwista and Hydrograf in their minors of the `v0.8.0` round (Hydrograf `0.9.0`);
  - Kartograf in its GUI step K5 (`2026-11-24-kartograf-gui.md`).

## Steps

| Step | Project, release | Content | Check |
|---|---|---|---|
| N1 | Nogat, kit `1.5.0` on `feat/map-controls` | K1, K2; `nogat-kit.json` hashes; `design/README.md` (the map's corners: legend bottom-left, zoom and attribution bottom-right, base map top-right; the legend's rows), the mockups of Obserwator and Hydrograf; a rule line in DEV §15 and an ECO decision | `tests/browser`: the control opens, chooses, closes by Esc and outside click, keeps focus, the sheet at 390 px; the legend folds, remembers, scrolls, both themes; axe-core |
| O1 | Obserwator `v3.6.0` | the kit 1.5.0 copied; the switcher out of the legend into the control; the legend inside `<nogat-map-legend>` | its e2e tests of the map and legend, screenshots at 1440 × 900 and 390 × 844 |
| A1 | Archiwista, next minor | as O1; its team mode keeps `remember="none"` | its e2e |
| H1 | Hydrograf `0.9.0` | the per-layer controls → parts of one `<nogat-map-legend>`; the group „Podkłady kartograficzne” leaves the layers panel for the control (question 3); MZP moves to the overlays | the MapLibre plan's step-1 tests of the legends still green, with the new layout |
| K5 | Kartograf, its GUI step | takes both from its first version | that plan |

## Open questions

1. **The switcher's form.** *Recommended:* a map control with a layers icon and a popover (K1), as the author's second option: the legend keeps only the legend. *Alternative:* a dropdown `<select>` in the legend, one line instead of a list, the failure mark beside it.
2. **Previews in the popover.** *Recommended:* names only, as the list is today. *Alternative:* a small image per entry, as Google Maps shows: the kit then keeps a static PNG of each entry, and a deployment's own base map (B11) has none.
3. **Hydrograf's base maps.** *Recommended:* the same control as every GUI. Its layers panel keeps the overlays, and MZP moves to them: it is an overlay, today in the base maps' group. *Alternative:* Hydrograf keeps the list in its panel, as a GIS-like tool does.
4. **The legend's frame.** *Recommended:* a kit element `<nogat-map-legend>` with the GUI's parts as children (K2). *Alternative:* a stylesheet and a markup contract only, each GUI keeping its own folding code.
5. **When.** *Recommended:* kit 1.5.0 now, Obserwator `v3.6.0` with it, the others in their next minors. *Alternative:* all GUIs in one round, Obserwator waiting for it.

## Results

- N1 (2026-12-05, Nogat `feat/map-controls`, commit `e42f68a`, not merged): kit `1.5.0`. `maplibreBasemapControl(switcher, options)` in `nogat-basemaps.js`: MapLibre hands the map to `onAdd`, so the control takes the switcher and options, not the map as K1 wrote it; its dialog is modal like the kit's other dialogs, so a click outside only closes it and the focus returns to the button; a choice by the pointer, Enter or Space closes it and the arrows only move. `<nogat-map-legend>` in the new `nogat-map-legend.js` and `.css` keeps the GUI's sections where the GUI put them (a GUI rendering them with Preact still finds them) and the place is `maplibreLegendControl(legend)`, bottom-left, which gives it the map's free height. DEV-15.19, ECO-103, standard 1.8; `design/README.md`, the specimen (a legend shaped like Obserwator's: `design/mockups/` holds no mockup of Obserwator) and the Hydrograf mockup. Tests: `tests/browser/test_map_controls.py` 15, `test_basemaps.py` 32, `tests/contract` 472; no axe-core, which the browser tests do not use.
