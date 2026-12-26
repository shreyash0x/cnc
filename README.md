# PLOT-02 R15 CoreXY pen plotter

A4 CoreXY plotter with a servo pen lift and rear-right Y optical endstop.

![PLOT-02 R15 assembly](Overview.png)

- [FreeCAD assembly](PLOT02_R15.FCStd)
- [Complete R15 project archive](R15.zip) with the individual parts, drilling template, build notes, firmware and verification report
- [Component list](COMPONENTS.md) and [print quantities](Print/PrintList.csv)

| Plate | Pieces | Model envelope | Bed used for slicing |
|---|---:|---|---|
| [Black PETG](Print/R15-Black.stl) | 13 | 260.6 × 250.6 × 73 mm | 280 × 280 mm |
| [Orange PETG](Print/R15-Orange.stl) | 10 | 123 × 127.5 × 51.3 mm | 150 × 150 mm |

Import each STL in millimetres and assign the named filament color in your slicer. The parts have separate shells with their original build faces on the bed. For a smaller printer, use the individual STLs in the archive or split the plate into objects and arrange them across multiple jobs. Check the print with your machine profile, including space for brims and supports.

R15 is a fit prototype. Use the samples in the archive to verify bearing, rod and pulley fits before printing the assembly. Verify physical switch operation before powered homing. The supplied ESP32 firmware image starts locked.
