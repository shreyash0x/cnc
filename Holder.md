# R15 · Captive dowel

The orange H04 has a 10.50 mm deep blind socket. The black H07 has two printed tabs with flat retaining shoulders. Both guide the same 3 × 40 mm steel pin through a single compression spring. No new screws, clips, glue or other purchased parts are needed for retention.

![Pin at the upper stop with the near half of the bridge removed](Checks/retention.png)

The blue pin rests against the tabs when inverted. The [upright cutaway](Checks/section.png) shows the other stop. The [assembly view](Checks/assembly.png) shows the complete holder.

## Assembly and physical acceptance

1. With power disconnected, measure the dowel and check the spring slides along it, including both end coils. Target spring OD 4 mm, free length 20 mm, wire 0.30 mm, about 12 active turns. Reject bent pins, burrs or a spring that rubs.
2. Remove brim and support before assembly. Look through H07 from below. Clear the breakaway support under the retaining lips through the side slots and bottom opening. Do not cut the lips. Inspect the tab roots for cracks. The relaxed gap should be near 2.16 mm and smaller than the flat end of the pin.
3. Before inserting from above, test the 3.30 mm bores independently from their open ends. The pin should slide without force. Verify the yoke slides freely in H03. Check H07 engages the existing side catches fully. Do not push the bridge vertically through the guide rails.
4. Seat the spring on H04 and compress slightly while sliding H07 into its catches. Align the coils. Support H07 and gently insert the dowel from above through the ramps and spring into H04. Stop if it binds or the bridge moves. Both tabs must spring closed above the dowel. Avoid repeated removal.
5. Without the pen, turn the unpowered holder over a padded tray ten times, then check sideways and gently shake. Some axial movement is expected. Reject any escaping pin, bridge movement, permanent spreading or cracking.
6. With the machine upright, fit the pen and hand-cycle the lift 30 times with the drive disengaged. Check full return, free spring movement and no rubbing or hard stop through normal travel. Check paper clearance at every corner, then perform a slow pen-up traverse, draw a grid and check docking before a full job. Stop for missed returns or drag marks. Recheck after the first 100 lifts.

## What was tested

- FreeCAD reopened 253 component records. The axial test checked both pin extremes at 0, 3.41 and 4.50 mm lift. At rest the pin can move 5.50 mm. Even against the upper stop it remains 5.00 mm inside H04. At maximum lift 1.00 mm of axial play remains. Do not increase the lift.
- The relaxed lips obstruct the pin by 0.42 mm on each side. A geometric test moving each tip outward 0.50 mm cleared the insertion path. This assumes the tabs can flex that far. Material strength, insertion force, wear, shocks, heat, bridge snap fit and fatigue require real parts.
- All 32 combinations of assumed axial extremes left at least 0.35 mm free at full lift and 4.60 mm lower engagement at rest. Assumptions in mm are pin 40 ±0.10, both depths and rest span ±0.15 each, maximum stroke 4.50 ±0.10. Radial clearance is only 0.15 mm nominal, so shrinkage, axis offset or debris can still cause binding.
- Changed-part checks found no unintended overlap above 0.0001 mm³ in 64 page/home samples, 195 parking samples and 31 cam positions. The spring during lift uses an annular envelope. These are discrete CAD samples.
- The 1D return model uses a 24° drive, a compliant cam and assumed sliding friction. The nominal 32.5 g case returned 120/120 times with 3.28 mm settled lift. Slow, heavy and weak cases passed 80/80 combined. Sideways passed 10/10 under the axial model, which ignores side loading. Inversion missed 10/10 returns and a deliberately jammed case missed 5/5. Use the plotter upright. The retention feature is for handling.
- See Checks for raw results. No physical validation or new material stress certification was performed.
