# PLOT-02 R15 component list

Quantities are for one plotter. See the hardware guide in the project archive for supplier references and the controller guide for the pinout.

| Assembly | Component | Qty | Specification |
|---|---|---:|---|
| Motion | Stepper motor | 2 | PR42HS40-1504 NEMA 17, 1.5 A per phase, 5 mm D-shaft. Include two motor looms. |
| Motion | Linear shaft | 4 | Ø8 × 400 mm, two per axis |
| Motion | LM8UU linear bearing | 7 | Ø8 × Ø15 × 25 mm, four Y and three X |
| Motion | GT2 drive pulley | 2 | 20 teeth, 5 mm bore, 6 mm belt, with factory grub screws |
| Motion | GT2 toothed idler | 6 | 20 teeth, 3 mm bore, 6 mm belt. Verify the assumed 8 mm width. |
| Motion | 625RS bearing | 2 | Ø5 × Ø16 × 5 mm, fits S15 with S16 keeper |
| Motion | Open GT2 belt | 5 m | 6 mm wide, 2 mm pitch. Start with two 2 m lengths. |
| Pen lift | MG90S servo | 1 | Include horn, lead and factory spline screw |
| Pen lift | Return spring | 1 | Target Ø4 × 20 mm, 0.30 mm wire |
| Pen lift | Pen and compliant grip pad | 1 each | 11 mm nominal pen barrel and Ø8 × 0.5 mm rubber pad |
| Deck | MDF sheet | 4 | 300 × 450 × 5 mm before cutting, bonded into a 600 × 450 × 10 mm deck |
| Deck | MDF-compatible adhesive | As needed | Full-area bond |
| Deck | Adhesive rubber foot | 12 | Ø16 × 12 mm |
| Electronics | ESP32 DevKit | 1 | WROOM-32, 30-pin layout in CAD |
| Electronics | A4988 driver module and heatsink | 2 each | One per motor |
| Electronics | VMOT electrolytic capacitor | 2 | 100 µF, 100 V selected, Ø12.5 × 20 mm, 5 mm lead spacing |
| Electronics | Slot optical endstop and three-wire lead | 2 each | X on left truck, Y at rear right. Verify output levels. |
| Electronics | XY-3606 regulator | 1 | Confirm exact module input/output ratings |
| Electronics | Regulated DC adapter | 1 | 24 V, 3 A design selection. Verify plug and polarity. |
| Electronics | DC pigtail | 1 female, optional male | 5.5 × 2.1 mm, match actual wiring |
| Electronics | Servo extension and USB data cable | 1 each | 600 mm servo extension and USB cable matched to DevKit |
| Electronics | Carrier board or perfboard | 1 | 100 × 70 × 1.6 mm, mounting holes 92 × 62 mm apart |
| Electronics | Socket strips | 2 × 15-pin and 4 × 8-pin | ESP32 and drivers respectively |
| Electronics | Driver microstep links | 6 | Three positions per driver |
| Electronics | Wiring and connectors | As needed | Two four-way motor plugs, two-way power terminal, three three-way headers, signal and power wire, strain relief and protection |
| Electronics | Independent actuator power disconnect and stop switch | 1 each | Match ratings and planned wiring |
| Electronics | Insulating double-sided tape | 2 strips | For the regulator |

## M3 assembly hardware

One documented 600-piece assortment covers the quantities below. The 20 mm screws include the four front idler axles. Factory device hardware is listed with its device.

| Item | Qty used |
|---|---:|
| M3 × 8 mm | 10 |
| M3 × 10 mm | 3 |
| M3 × 12 mm | 2 |
| M3 × 16 mm | 19 |
| M3 × 20 mm | 24 |
| M3 × 25 mm | 4 |
| M3 × 30 mm | 1 |
| M3 nuts | 66 |
| M3 flat washers | 17 |

## Printed parts

Use the three grouped [plates](Printables/README.md) once each. A carries eight frame parts, B carries five gantry parts and C carries ten pen and return parts. Black and orange are suggested colours. One spool of PETG is sufficient. The [print list](Printables/PrintList.csv) gives part names, plate assignments and print orientations.

| Part | Component | Black | Orange |
|---|---|---:|---:|
| Y15 | Closed-end Y socket | 4 | |
| G15L | Left gantry truck | 1 | |
| G15R | Right gantry truck with rear Y flag | 1 | |
| M15 | Left motor arch | 1 | |
| M16 | Right motor arch | 1 | |
| I15 | Front return mount | 2 | |
| K15 | GT2 saddle | 1 | |
| H06 | Circular pressure pad | 1 | |
| H07 | Pen spring bridge | 1 | |
| H02 | Height thumbwheel | | 2 |
| H03 | Lift guide and servo flange | | 1 |
| H04 | Pen yoke and lift follower | | 1 |
| H05 | Pen pressure thumbwheel | | 1 |
| K16 | Belt pressure bar | | 1 |
| S15 | 625RS smooth sleeve | | 2 |
| S16 | Split keeper ring | | 2 |
| | Total | **13** | **10** |
