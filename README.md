# PLOT 02 R15  /  A4 CoreXY pen plotter

[Open in FreeCAD](PLOT02_R15.FCStd) · [Full project with engineering report](R15.zip) · [Parts and hardware](COMPONENTS.md) · [CNC simulation replay](Replay.html)

**[Two current STL plates](STL/)** · [Print ZIP](Printables/R15-Print.zip) · [Individual files](Printables/) · [Assembly and tests](Holder.md)

Print both plates once for 23 parts and an estimated 156.07 g of PETG. This revision retains the 3 × 40 mm dowel with a blind H04 socket and two printed H07 tabs. For a retrofit use [H04](Printables/H04.stl) and [H07](Printables/H07.stl) together. Verify both tabs close before inverting the holder. Operate upright.

![Dowel at the upper stop](Checks/retention.png)

## Previous motion and engineering references

The replay, stress report and original source describe the earlier machine. The full ZIP separates them in Baseline. The current CAD and print files are at the archive root and in Print and Replacement.

## Automatic homing and parking


The last command of the A4 job raises the pen and returns the carriage to the rear left. It checks the existing X and Y optical stops in turn, approaches each a second time at low speed, backs away and disables the drives. The initial reference still requires the machine to start near its switches.

![Rear-left parking with both switches clear](Docked.png)

To watch the return, download [Replay.html](Replay.html), open it locally and select **Replay docking at 1×**. For 3D playback extract [R15.zip](R15.zip), follow the setup in Baseline/LiveR15/README.md and open Baseline/LiveR15/Watch-A4.cmd. Press D for docking or R for the full A4 job. The orange vanes are highlighted only in the detail views.
