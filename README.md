# PLOT 02 R15  /  A4 CoreXY pen plotter

[Open in FreeCAD](PLOT02_R15.FCStd) · [Full project with engineering report](R15.zip) · [Parts and hardware](COMPONENTS.md) · [CNC simulation replay](Replay.html)

**[Black and orange STLs](STL/)** · Print each colour once for all 23 parts. The two plates use an estimated **155.87 g of PETG** including supports and brim.

[Three-plate alternative and individual files](Printables/) · [Three-plate print ZIP](Printables/R15-Print.zip) · [Check the fits first](Printables/FitSamples/README.md)

![Revised R15 with the simulated drawing](Overview.png)

The existing R15 uses one return spring and the original hardware. This revision stiffens the pen follower, optical switch support and motor brackets. Chamfers guide the bearings into the carriage and trucks. The front return towers have a flat print face and rounded access openings.

## Three-plate print sequence

Skip the production plates below if you use the [two-colour set](STL/). Both sets make the same parts.

Start with the [ten fit tests](Printables/FitSamples/README.md). Verify the H03 channel and H04 tongue, the real pulley with its two washers, and the rod and bearing fits. Print one of each production plate after the samples fit. See the [print guide](Printables/README.md) and [plate layout](Printables/Layout.png).

| Job | Pieces | PETG with support and brim |
|---|---:|---:|
| [Fit tests](Printables/FitSamples/Preflight.stl) | 10 | 3.22 g |
| [A · Frame](Printables/Plates/R15-A-Frame.stl) | 8 | 74.47 g |
| [B · Gantry](Printables/Plates/R15-B-Gantry.stl) | 5 | 56.00 g |
| [C · Pen and returns](Printables/Plates/R15-C-Pen.stl) | 10 | 23.18 g |

The 23 finished parts use about **125.18 g**. Production with supports and brim uses **153.66 g**. Including the fit plate gives **156.88 g** before purge and waste. These estimates use a 0.20 mm nozzle, 0.12 mm layers, 1.75 mm PETG and a 220 × 220 mm bed. One spool works. Re-slice using your own machine profile and check the total. The INI files omit startup and shutdown procedures.

## Automatic homing and parking

The last command of the A4 job raises the pen and returns the carriage to the rear left. It checks the existing X and Y optical stops in turn, approaches each a second time at low speed, backs away and disables the drives. The initial reference still requires the machine to start near its switches. The hardware inventory is unchanged.

![Rear-left parking with both switches clear](Docked.png)

To watch the return, download [Replay.html](Replay.html), open it locally and select **Replay docking at 1×**. For 3D playback extract [R15.zip](R15.zip), follow the setup in LiveR15/README.md and open LiveR15/Watch-A4.cmd. Press D for docking or R for the full A4 job. The orange vanes are highlighted only in the detail views.

## Verification

All 195 sampled parking checks across 194 distinct positions were clear. At the simulated travel extremes each optical vane had 1.15 mm of side clearance. The pen stayed 3.41 mm above the page through the return. These results assume correctly aligned components and functioning hardware.

Open Replay.html locally to inspect the virtual A4 job. The full archive includes the 17 static load cases, 11 infill sensitivity calculations, motion and assembly checks, individual STLs, drill template and source. Extract it and open PLOT02_R15/README.md. The actual plotter has not been physically tested. Confirm free travel, pen return, idler spin, retention, wiring and switch locations before powered use. The board firmware starts locked.
