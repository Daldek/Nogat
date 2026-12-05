// Hydrograf mockup: the map's corners with Nogat's kit (DEV-15.19). The base-map control in the
// top-right corner holds the kit's switcher of the catalogue's base maps, and the legend in the
// bottom-left one gets its NMT part with the layer NMT. The map is a drawing, so a stand-in for
// MapLibre's map gives the controls its container.
import { maplibreBasemapControl } from "../../kit/nogat-basemaps.js";
import { maplibreLegendControl } from "../../kit/nogat-map-legend.js";

const mapWrap = document.querySelector(".map-wrap");
const map = { getContainer: () => mapWrap, on() {}, off() {} };
const ATTRIB = {
  openfreemap: "OpenFreeMap © OpenMapTiles, dane © OpenStreetMap · NMT GUGiK",
  "gugik-osm": "© OpenStreetMap, GUGiK · NMT GUGiK",
  "gugik-ortho": "Ortofotomapa © GUGiK · NMT GUGiK",
  none: "NMT GUGiK",
};

const switcher = document.createElement("nogat-basemaps");
function show(id) {
  mapWrap.dataset.basemap = id;
  document.querySelector(".map-attrib").textContent = ATTRIB[id];
}
switcher.addEventListener("change", (event) => show(event.detail.id));
mapWrap.querySelector(".map-corner.top-right").append(maplibreBasemapControl(switcher).onAdd(map));

const legend = mapWrap.querySelector("nogat-map-legend");
mapWrap.querySelector(".map-corner.bottom-left").append(maplibreLegendControl(legend).onAdd(map));

// A part comes and goes with its layer: the NMT ramp, first, with the layer NMT.
const nmt = legend.querySelector('[data-part="nmt"]');
const layer = document.getElementById("ly-nmt");
layer.addEventListener("change", () => {
  if (layer.checked) legend.insertBefore(nmt, legend.querySelector("section[data-part]"));
  else nmt.remove();
});

const catalogue = await (await fetch("../../kit/nogat-basemaps.json")).json();
switcher.entries = catalogue.entries;
show(switcher.value);
