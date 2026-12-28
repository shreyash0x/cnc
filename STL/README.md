# R15 · Black and orange print plates

**Print one copy of each STL** to make all 23 pieces. Load the matching PETG colour for each job. The files contain the same parts and quantities as the [three-plate set](../Printables/), so choose just one set.

| STL | Settings | Parts | Model size in mm (X × Y × Z) | PETG | Estimated time |
|---|---|---:|---|---:|---:|
| [R15-Black.stl](R15-Black.stl) | [Black INI](R15-Black.ini) | 13 | 203.93 × 203.88 × 73.00 | 132.69 g | 57 h 36 min |
| [R15-Orange.stl](R15-Orange.stl) | [Orange INI](R15-Orange.ini) | 10 | 194.28 × 79.28 × 51.30 | 23.18 g | 10 h 02 min |
| **Total** | | **23** | | **155.87 g** | **67 h 37 min** |

![Top view of the two STL layouts on 220 mm square beds](Layout.png)

## Before printing

1. Check the [fit samples](../Printables/FitSamples/README.md) against the actual hardware. The optional 3.22 g test plate brings the estimate to **159.09 g**, leaving just **0.91 g** for extra material under 160 g. The table includes supports and brim. Purging, priming and waste are extra. Check the final total on your printer.
2. Use a **0.20 mm nozzle**, 1.75 mm plain PETG, 0.12 mm layers and a 0.14 mm first layer. Black uses 2 walls, 13% gyroid and a 2 mm brim. Orange uses 4 walls, 30% gyroid and no brim. Both use supports.
3. Open each STL separately in millimetres at 100% scale. Keep each layout together and centred on a 220 × 220 mm usable bed. Preserve the orientation and spacing. The black layout includes a deliberate 0.75° in-plane rotation to clear wall-generation warnings.
4. The INIs record the validation settings and omit machine startup and shutdown. Transfer the process settings to your own printer profile. Check bed clips, purge lines and excluded areas in preview. The closest black extrusion centreline is about 5.37 mm from the bed edge. Inspect the roughly 7 mm bridges over the black Y15 rod sockets at Z 16.58 mm.

## Slice verification

PrusaSlicer 2.9.8 exported both final plates with **0 errors and 0 warnings**. Both meshes are watertight with consistent winding. All 23 pieces match the [parts list](../Printables/PrintList.csv). Each piece has model extrusion from the first layer to within 0.065 mm of its nominal height. Every exported layer contains extrusion moves and the measured extrusion paths fit the test bed.

The [slice report](Slice-check.json) includes file checksums, dimensions, extrusion limits and per-piece heights. These are software checks. Actual adhesion, bridge quality and component fit still need a physical test.
