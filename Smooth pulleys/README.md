# R15 with Flyrobo smooth pulleys

This variant uses the captive pin assembly from commit 7afe287. Open [Flyrobo.FCStd](Flyrobo.FCStd) in FreeCAD. The original assembly and print plates remain in the parent project.

**Prototype fit check required before printing.** The [Flyrobo two-pack](https://www.amazon.in/dp/B0HJMM3PVC) specifies a 3 mm bore and a 6 mm GT2 belt. The model assumes a 14 mm running diameter, 18 mm flange diameter, 7 mm clear track and 8 mm total width. Verify these four dimensions and the bearing face clearance on the actual black pulleys. The wheels are simplified envelopes.

Both G15 trucks have relocated axle holes and flat seats. At the saved position the centres are (-212.014, 227.62, 72) and (212.014, 227.62, 85) mm. Each centre moved 2.5 mm outward and 2.5 mm toward the front to retain both belt tangencies. The belt pitch radius is half the running diameter plus 0.62 mm. If the running diameter differs, revise the axle locations and belt arcs before printing.

Use one smooth pulley per side with an M3 × 16 button screw, nut and a 3.2 × 5 × 0.5 mm inner-race shim between pulley and truck. Check that the head and shim contact only the inner race and the pulley spins freely when tightened. Verify belt tracking by hand throughout travel. Omit both 625RS bearings, both S15 sleeves and both S16 rings. Keep the six toothed returns.

| Plate | Quantity | Changes |
|---|---:|---|
| [Black](Flyrobo-Black.stl) | 13 | Revised G15L and G15R |
| [Orange](Flyrobo-Orange.stl) | 6 | Sleeve and keeper pairs removed |

Use one of each plate at 100% in millimetres on a 220 × 220 mm bed. Follow the [base printing guidance](../STL/README.md) for orientation and material. Slice again and inspect supports. Original time and material estimates do not apply.

## Simulation and slicing results

The [test report](Checks/README.md) covers 259 collision stations, two drawing replays, 17 structural cases, 11 infill sensitivity cases and both print plates. The saved belts include recesses for the rear drive teeth. Run upright with free pen return. Confirm the actual pulley dimensions and test both trucks before committing to a full print.
