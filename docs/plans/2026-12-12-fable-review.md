# Fable's review of 2026-12-12: the questions of the substance

The author's request of 2026-12-12: Fable checks the substance of what the night's
work produced and points to directions of development. Read-only: Fable changes no
repository, writes its findings to `/home/claude-agent/data/tmp/fable-review-2026-12-12.md`
(one section per task, each finding with its evidence and a concrete change) and stops.
The tasks are in priority order; 1, 2 and 4 come first, 3 and 5 if there is room.

## 1. The Szczecin Lagoon model, variants B and B2

Read: `/data/nmt/engines/models/zalew-b/README.md` (every input real or fictitious),
`dflowfm/HANDOFF.md`, `dflowfm/compare.json` (B) and `dflowfm/compare-b2.json` (B2:
GTSM-ERA5 sea boundary, ERA5 wind and pressure), the prep scripts `prep_*.py`.

- The datum offsets: B's reanalysis + 0.1195 m fitted on September 2023 at Koserow and
  Świnoujście; B2's GTSM + 0.1917 m fitted on 2023-10-03..14. Is either method sound, and
  why was B about +0.1 m high on the lagoon?
- B2's GTSM on the arc: inverse distance squared of the 3 nearest GTSM points. B's
  boundary: daily reanalysis means plus Koserow's sub-daily part along the whole arc.
- ERA5's wind rotated onto the EPSG:2180 axes by the meridian convergence; ERA5 extended
  south of 53.25 N by its last row (fictitious, the Oder south of Gryfino).
- Gryfino and Widuchowa +0.3 and +0.5 m in B: the schematic Oder bed (EMODnet has none
  south of Szczecin)? Dziwnów with r ≈ 0: the station point, the gauge's data or the model?
- A water-level boundary only; a Riemann boundary with the reanalysis's daily currents was
  proposed and set aside by the author. Is it worth it?
- Output: the errors of method and the changes for the next run, in priority order.

## 2. Hydrolog's handbook, chapter 12 (case studies)

Read: Hydrolog `develop`, `docs/podrecznik/12-studia-przypadkow.md`, appendices B and C,
the chapters it cites. Written by agents on 2026-12-12; nobody has read it for substance.

- The SCS-CN sensitivity table (AMC I −80.5 %, AMC III +95.8 %, sg +64.3 %): plausible and
  correctly explained?
- GEV Q1% 184.9 m³/s with a 95 % interval 84.2–371.7: is the width interpreted correctly?
- The claim that IMGW-PIB's half-year maxima are below the daily maxima in 1992, 1993 and
  1995: is the conclusion drawn from it right?
- The gauge Kaczawa — Świerzawa assumed about 0.3 km below the Kamiennik's mouth, not
  checked on a map; the catchment area 136.53 km² from Hydrograf's node J7.
- Output: corrections to the text, each with its reason.

## 3. The national NMT 5 m: filling the gaps from 1 m sheets

Withdrawn on 2026-12-12 by the author's decision („Bez latania w skali kraju, uzupelniamy w projektach.”): no national mosaic is filled. A project fills its gaps in its Archiwista set with 1 m sheets, which Hydrograf takes at the run's resolution (its ADR-087). The 17 sheets Kartograf refused for their cell size count as gaps: 15 that GUGiK publishes as 1 m grids under the 5 m index and two of tile 129 with wrong cell sizes (4.685 m, 0.039 m). The four files that are no grid or have an incomplete header (tiles 015, 029, 043, 106; `part1-problems.tsv`) are downloaded again in January 2027 and reported to GUGiK if still broken. The questions below are no longer asked.

Read: `/home/claude-agent/data/tmp/nmt5-pl/coverage.json`, `gapfill1m.json`, the scripts
beside them. 54,131 sheets of 5 m (PL-1992, EVRF2007) cover 84 % of Poland's land; the
gaps, 49,107 km², have 1 m sheets (2018–2025). The proposal: the mean of each 5 × 5 block
of 1 m cells on the 5 m sheets' grid. The author rejected WCS resampling.

- Does a block mean match how GUGiK makes its 5 m product (interpolated from the point
  cloud?), or will the seam between the two sources show?
- Do the gaps really have no 5 m in any other GUGiK service or index?
- Is the older 1 m XYZ (2018–2020, about 141 GB less) a better trade-off than the newest?
- Output: the recommended method and what to check at the seam.

## 4. Hydraulik's API before its first tag `v0.1.0`

Read: Hydraulik `chore/release-0.1.0`, `DflowfmInputs`, ADR-0016 to ADR-0018,
`docs/USAGE.md` §9, `docs/BOUNDARY.md`. The first tag fixes the interface.

- Are the names and the split of the fields stable (holes, refinement zones, discharge
  edges, initial level, attribution)?
- Would a Riemann boundary fit the boundary model without breaking it?
- Output: the changes to make before the tag, or "none".

## 5. Directions of development

Read: Nogat [`docs/PROGRESS.md`](../PROGRESS.md) (Next 31, 32), [`docs/plans/2026-12-09-koga.md`](2026-12-09-koga.md), the
branches `plan/install-contract`, `plan/obserwator-in-archiwista`,
`plan/public-sector-portfolio`, Retman's `develop` (158 commits, no tag).

- After the lagoon pilot: a Baltic D-Flow FM model, the pilot moved into Koga, a Riemann
  boundary, CORINE Land Cover 2024.
- Which of the three plan branches to resume and which to close.
- Is Retman near a 0.1.0?
- Output: at most five directions, each with its value, cost and first step.
