// A GUI's map on MapLibre GL JS 6.14.0 with the kit's two map controls: the base-map control
// top-right, its switcher holding the catalogue's entries (`?allowed=` ids, every entry without
// it), and the legend bottom-left with two parts (`?key=` its storage key). The page draws no
// base map: the controls are tested here, the adapters in test_basemaps.py.
import { maplibreBasemapControl } from "./kit/nogat-basemaps.js";
import { maplibreLegendControl } from "./kit/nogat-map-legend.js";

const params = new URLSearchParams(location.search);

/** What the tests read: the switcher's events, the panel's clicks, faults, CSP violations. */
const test = (window.mapTest = {
  changes: [],
  outside: 0,
  problems: [],
  cspViolations: [],
  ready: false,
});

document.addEventListener("securitypolicyviolation", (event) => {
  test.cspViolations.push(`${event.violatedDirective} ${event.blockedURI}`);
});
window.addEventListener("unhandledrejection", (event) => {
  test.problems.push(String(event.reason));
});
document.getElementById("outside").addEventListener("click", () => {
  test.outside += 1;
});

const maplibregl = await import("./vendor/maplibre-gl-6.14.0/maplibre-gl.mjs");
const catalogue = await (await fetch("kit/nogat-basemaps.json")).json();
const ids = params.has("allowed")
  ? params.get("allowed").split(",").filter(Boolean)
  : catalogue.entries.map((entry) => entry.id);

const switcher = document.createElement("nogat-basemaps");
switcher.entries = catalogue.entries.filter((entry) => ids.includes(entry.id));
switcher.addEventListener("change", (event) => test.changes.push(event.detail.id));

/** A row of the legend: a swatch of `shape` in the page's class `colour`, then its text. */
function row(shape, colour, text) {
  const item = document.createElement("li");
  item.className = "nogat-legend-row";
  const swatch = document.createElement("span");
  swatch.className = `nogat-legend-swatch ${colour}`;
  swatch.dataset.shape = shape;
  item.append(swatch, text);
  return item;
}

/** A list of rows. */
function rows(...items) {
  const list = document.createElement("ul");
  list.append(...items);
  return list;
}

/** A part of the legend with its content. */
function part(id, label, ...content) {
  const section = document.createElement("section");
  section.dataset.part = id;
  section.dataset.label = label;
  section.append(...content);
  return section;
}

/** A colour ramp of the page's class `colour` over `ticks`. */
function ramp(colour, ...ticks) {
  const element = document.createElement("div");
  element.className = `nogat-legend-ramp ${colour}`;
  for (const tick of ticks) {
    const span = document.createElement("span");
    span.textContent = tick;
    element.append(span);
  }
  return element;
}

const legend = document.createElement("nogat-map-legend");
if (params.has("key")) legend.setAttribute("storage-key", params.get("key"));
const note = document.createElement("p");
note.className = "nogat-legend-note";
note.textContent = "Kolor stacji hydrologicznej mówi o stanie wody względem stref.";
legend.append(
  part(
    "stations",
    "Stacje",
    rows(row("point", "hydro", "Stacja hydrologiczna"), row("point", "meteo", "Stacja meteorologiczna")),
    note,
  ),
  part("catchment", "Zlewnia", rows(row("fill", "catchment", "Zlewnia stacji"), row("line", "river", "Ciek"))),
);

const map = new maplibregl.Map({
  container: "the-map",
  style: {
    version: 8,
    sources: {},
    layers: [{ id: "background", type: "background", paint: { "background-color": "#c8d0da" } }],
  },
  center: [19.4, 52.1],
  zoom: 5,
  attributionControl: { compact: matchMedia("(max-width: 860px)").matches },
});
map.on("error", (event) => test.problems.push(String(event.error?.message ?? event.error)));
const basemap = maplibreBasemapControl(switcher);
map.addControl(basemap);
map.addControl(new maplibregl.NavigationControl({ showCompass: false }), "bottom-right");
map.addControl(maplibreLegendControl(legend));
await new Promise((resolve) => map.once("load", resolve));
Object.assign(test, { map, switcher, legend, basemap, catalogue, row, rows, part, ramp });
test.ready = true;
