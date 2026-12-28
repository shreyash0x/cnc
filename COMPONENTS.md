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
| Pen lift | Smooth steel dowel | 1 | Ø3 × 40 mm, retained by H04 and H07 |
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

The current R15 assembly uses 17 M3 × 16 button heads and 26 M3 × 20 socket heads. Use two of the 20 mm screws on the rear Y switch. Both X switch screws remain M3 × 8. All 6 mm screws are spares.

Check the assumed Ø5.70 × 1.65 mm button heads and 5.50 mm nut width across flats on delivery. Nut thickness is 2.50 mm. The height wheels have Ø5.88 mm head recesses. The three wheel assemblies sit 0.10 mm farther out. The controller rests on pairs of nuts totalling 5.00 mm per support. Use Ø3.2 × Ø7 × 0.5 mm SS304 washers. Allow 8.4 mm below the deck for the Y switch screws and confirm the feet maintain table clearance.

FreeCAD checks of the affected components found no unintended overlap at 64 drawing and home positions, 195 parking samples and 31 lift angles. The rear switch has 0.15 mm nominal fork clearance and 3.60 mm nominal table clearance. Actual hardware, printed fits and loaded feet need physical checks. The earlier stress results, renders and replay describe the previous hardware. The captive pin revision changes H04 and H07.

| M3 item | Cart | Used | Spare |
|---|---:|---:|---:|
| 6 mm socket | 20 | 0 | 20 |
| 8 mm socket | 20 | 10 | 10 |
| 10 mm socket | 10 | 3 | 7 |
| 12 mm socket | 10 | 2 | 8 |
| 16 mm button | 30 | 17 | 13 |
| 20 mm socket | 30 | 26 | 4 |
| 25 mm socket | 20 | 4 | 16 |
| 30 mm socket | 5 | 1 | 4 |
| Nut | 80 | 66 | 14 |
| Flat washer | 30 | 17 | 13 |

## Printed parts

Print both colour plates once or use the individual parts in the quantities below.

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
| H07 | Split spring bridge | 1 | |
| H02 | Height thumbwheel | | 2 |
| H03 | Lift guide and servo flange | | 1 |
| H04 | Blind socket pen yoke | | 1 |
| H05 | Pen pressure thumbwheel | | 1 |
| K16 | Belt pressure bar | | 1 |
| S15 | 625RS smooth sleeve | | 2 |
| S16 | Split keeper ring | | 2 |
| | Total | **13** | **10** |
