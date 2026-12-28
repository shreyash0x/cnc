# Flyrobo R15 verification

**Prototype, pending physical fit checks.** The model uses a 14 mm roller, 18 mm flanges, a 7 mm clear track and 8 mm overall width. Confirm those dimensions, the inner race contact area and free spin under clamp load. Verify tracking through travel with the motors off. The simulation cannot measure actual bearing drag, preload, switch position, PETG stiffness or print quality.

## Geometry and kinematics

- [FreeCAD repair log](repair.txt). The original solid belt envelope intersected the rectangular rear drive lands by 4.437 mm³ per side. The two saved belts now include matching recesses at the displayed phase. Both reopened as valid 37-solid compounds with zero overlap against those lands. Only these two shape records changed. This is a static representation of engagement. Rolling tooth contact was not solved.
- [Page](Grid.csv) and [parking](ParkingGrid.csv). FreeCAD solid intersections above 0.0001 mm³ were checked at 63 A4 grid positions plus home and 195 raised return and re-latch positions. Zero unintended hits. The sweep used the full original belt envelopes with drive lands and motor hubs excluded from belt contact checks. The new recesses only remove material. Sampling cannot rule out collisions between stations.
- Both axisymmetric smooth wheels cleared their truck, screw, shim and belt at 0°, 45°, 90°, 180°, 270° and 360° at the nominal pose. This check assumes ideal concentric bores. The [limit sweep](limits.txt) intentionally extends beyond the workspace. The X carriage had 2.84 mm left at X = −106 mm and intersected by −109 mm. The rear Y stop had 3.5 mm left at gantry Y = 352.5 mm. Keep the existing limits.
- [Pitch lengths](PitchLengths.csv) stayed at 1776.0 and 1741.0 mm across 603 solved waypoints. These are geometric estimates including the modelled clamp runs. Allow for actual anchoring and adjustment when cutting. [Drive estimates](Drive.csv) used 4 N nominal tension with a 4.95 N peak tight side in the directional sweep. [Diagonal cases](Diagonal.csv) explore additional drag and reflected inertia.
- [Lift](Lift.csv) cleared 31 angles through 30°, with 4.5 mm maximum travel. [Guide pin](pin.txt) and [32 tolerance combinations](Tolerance.csv) checked capture. [Spring simulation](Return.json) returned in 120 of 120 nominal upright cycles. Inversion and deliberate binding caused missed returns. Keep upright and check the slide for friction.

## Drawing and drive response

[Controller tests](controller.txt) passed seven virtual pin cases. The MuJoCo replay used the existing R15 host pulse trace and lumped mechanics with separate FreeCAD collision checks. The [500 g bridge reference](replay.json) and [457.795 g bridge estimate](FlyroboReplay.json) both parked after 603 waypoints, 58 lifts and 57 lowers. The latter used 1,299,250 steps of 250 µs including settling. It gave 0.0702 mm peak tracking error, 0.0518 mm maximum endpoint error and 3.410 mm minimum raised travel clearance. See [waypoints](FlyroboWaypoints.csv), [optical events](FlyroboOptical.csv) and [mass assumptions](MovingMass.csv). Each smooth idler was estimated at 7 g. Tracking errors exclude frame deformation, backlash and calibration error.

[16 drive cases](dynamics.csv) include 100 reversals. At 300 mm/s and 1000 mm/s², the nominal corner test peaked at 0.082 mm error and the softer loaded case at 0.166 mm. Deliberately reducing effective drive voltage to 12 V produced about 208 mm error. Disabling one motor stalled its driven diagonal. These are fault cases. Stop and re-home after lost steps or power interruption. The controller test does not demonstrate automatic detection of those faults.

## Structural results

[17 CalculiX cases](Loads.csv) used quadratic tetrahedra, isotropic PETG at 1200 MPa modulus, Poisson ratio 0.38 and a 14 MPa comparison stress. The minimum ratio of reference stress to the greater of peak von Mises and tensile stress was 3.58. This is a model comparison only. [11 sensitivity cases](SkinCore.csv) redistributed stiffness using the sliced part masses and infill. Truck loads included 6 N per perpendicular belt span, rail loads and gravity, with the bearing seats restrained.

| Truck | Solid peak displacement | Graded peak displacement | Graded peak von Mises |
|---|---:|---:|---:|
| G15L | 0.100 mm | 0.546 mm | 4.535 MPa |
| G15R | 0.074 mm | 0.405 mm | 5.033 MPa |

Peak displacement is local to the part. It cannot be read as pen error. Check deflection and squareness under real belt tension before accuracy work. No creep, layer separation or life testing was performed.

## Print checks

PrusaSlicer 2.9.8 dry runs used the included evaluation profiles for a 220 mm square bed and 0.20 mm nozzle. Use your machine setup for production. The profiles omit printer startup and shutdown routines.

| Plate | Closed parts | PETG including supports | Estimated time | Smallest projected separation |
|---|---:|---:|---:|---:|
| [Black](Black.json) | 13 | 132.14 g | 57 h 23 min | 7.81 mm |
| [Orange](Orange.json) | 6 | 20.77 g | 9 h 06 min | 10.40 mm |

All pieces showed extrusion from the 0.14 mm first layer to within 0.065 mm of nominal height. Support attribution uses the nearest projected part. Inspect the [black bridges](BlackBridges.csv), especially approximately 7 mm spans on Y15 and 2.46 mm or less on both trucks, and [orange overhangs](OrangeBridges.csv). These estimates sample individual segments for nearby backing within 0.5 mm. They do not predict sag. The exported STLs have descriptive 80-byte headers. Their triangle counts and geometry are byte-identical to the dry-sliced files. Both hashes are recorded in each plate report.
