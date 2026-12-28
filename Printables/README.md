# PLOT 02 R15  /  Print order

[Download all printable files in one ZIP](R15-Print.zip) · [Quantities](PrintList.csv) · [Fit guide](FitSamples/README.md)

**Choose one way to print the machine.** The three grouped files in Plates already contain all 23 pieces. If you need to arrange your own bed, use the 16 individual STL files here and follow [PrintList.csv](PrintList.csv) for quantities. Printing both sets would duplicate the machine. The separate FitSamples plate only tests fits.

**Start with the [3.22 g fit check](FitSamples/README.md).** Use plain PETG and a **0.20 mm nozzle**, 0.12 mm layers and a 0.14 mm first layer. Print one copy of each A, B and C plate after fit checks. The grouped files already contain every copy. The [quantities](PrintList.csv) describe the same parts.

![Three labeled production plates](Layout.png)

| File and settings | Pieces | Walls | Gyroid | Total PETG | Estimated time |
|---|---:|---:|---:|---:|---:|
| [A · Frame](Plates/R15-A-Frame.stl) · [INI](Plates/R15-A-Frame.ini) | 8 | 2 | 12% | 74.47 g | 32 h 11 min |
| [B · Gantry](Plates/R15-B-Gantry.stl) · [INI](Plates/R15-B-Gantry.ini) | 5 | 2 | 13% | 56.00 g | 24 h 06 min |
| [C · Pen and returns](Plates/R15-C-Pen.stl) · [INI](Plates/R15-C-Pen.ini) | 10 | 4 | 30% | 23.18 g | 10 h 02 min |
| **All production plates** | **23** | | | **153.66 g** | **66 h 19 min** |

Production uses an estimated 125.18 g of finished parts, 28.30 g of supports and 0.18 g of brim. The full set with fit checks comes to **156.88 g**, leaving **3.12 g** below 160 g before purges, priming and waste. Totals use unrounded values. This is the printed-plastic budget. The MDF, rails, motors and other hardware are separate.

## Instructions for the print shop

1. Use 1.75 mm plain PETG. One colour works for all three jobs. For the render colours use charcoal for A and B and orange for C. STL carries geometry only.
2. Import each plate in millimetres at 100%. Centre it on a 220 × 220 mm usable bed. Keep orientation and spacing. Confirm clearance from clips, purge areas and bed exclusions on your printer. A needs 73 mm of Z travel, B 67.12 mm and C 51.30 mm. If a plate does not fit, arrange the individual oriented meshes here by quantity and check the resulting mass again.
3. The INI files document PrusaSlicer 2.9.8 dry runs. They have no machine startup or shutdown procedures. Transfer the process settings into a compatible printer and filament profile. Keep the real machine limits, homing, temperatures, fans, extrusion calibration and retraction. Use a real 0.20 mm nozzle. A 0.20 mm layer height on a larger nozzle changes the result.
4. Use 0.21 mm nominal lines, 0.24 mm first-layer lines, three top and three bottom layers and the plate-specific infill above. Keep automatic snug supports including bridges, 0.17 mm contact gaps, 0.30 mm XY separation and one interface layer. A and C have 45° bridge paths. Preserve the different interface and support angles in each INI. Keep the 2 mm removable outer brim on B with 0.06 mm separation.
5. Inspect the first layer, rod sockets, the roofs inside I15, the long G15 arms, bearing seats and the H03 guide in layer preview. Support removal needs particular care around the blind ends, pulley slots and K15 jaw. Leave both S16 split rings intact.
6. **Re-slice before committing.** Confirm the complete total below 160 g including your actual purge allowance. The estimate uses 1.27 g/cm³ and excludes any printer-specific waste, retries and optional extra copies. With a small margin, density and extrusion settings matter. Keep structural walls and support coverage if changing settings.

## Assembly checks

Test one front pulley stack in its I15 mount and one bearing with S15 and S16 before loading the belts. Check that the ring is seated around the outside race and the return spins freely. On the holder, fit the empty H04 slide into H03 from above before installing the servo and spring bridge. Use only the existing single spring. The height wheels set the holder position and H05 clamps the barrel. Check full travel by hand before powering the machine.

## Individual parts

Use this list only if arranging the parts yourself. The ZIP keeps these files together in its STL folder.

| STL | Component | Copies | Plate |
|---|---|---:|---|
| [G15L](G15L.stl) | Portal truck L | 1 | R15-B-Gantry |
| [G15R](G15R.stl) | Portal truck R | 1 | R15-B-Gantry |
| [H02](H02.stl) | Thumbwheel / height | 2 | R15-C-Pen |
| [H03](H03.stl) | Twin height slides, lift guide and servo flange | 1 | R15-C-Pen |
| [H04](H04.stl) | V yoke, captive lift and follower | 1 | R15-C-Pen |
| [H05](H05.stl) | Thumbwheel / pressure | 1 | R15-C-Pen |
| [H06](H06.stl) | Circular pressure pad | 1 | R15-B-Gantry |
| [H07](H07.stl) | Removable pen spring bridge | 1 | R15-B-Gantry |
| [I15](I15.stl) | Side-by-side front returns | 2 | R15-A-Frame |
| [K15](K15.stl) | Twin plane GT2 saddle | 1 | R15-B-Gantry |
| [K16](K16.stl) | Dual belt pressure bar | 1 | R15-C-Pen |
| [M15](M15.stl) | Integral motor arch | 1 | R15-A-Frame |
| [M16](M16.stl) | Integral motor arch | 1 | R15-A-Frame |
| [S15](S15.stl) | 625RS smooth sleeve • Ø19 | 2 | R15-C-Pen |
| [S16](S16.stl) | Split outer-race keeper | 2 | R15-C-Pen |
| [Y15](Y15.stl) | Closed end Y socket | 4 | R15-A-Frame |
