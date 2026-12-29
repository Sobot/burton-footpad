# Burton Step On men's XL right footpad • bench study 0.2

Use only to compare unloaded geometry. Neither STL has locking hooks. Do not ride with either gauge or the reference model. A visual fit does not establish attachment strength, compression, boot engagement or release.

## Print order

1. Print 01-flat-gauge.stl first, flat side down, millimetres, 100% scale. Confirm 210 mm overall length and approximately 129 mm maximum width in the slicer. Do not mirror. The toe points toward +Y. Place over the right frame without force. Check the perimeter and whether the four visible frame tabs line up with four of the five oversized windows. The two heel openings are sight lines for the adjustment rows. The round opening exposes the disc. A stop or interference should be recorded, never forced.
2. If those positions agree, 02-profile-gauge.stl adds a provisional thickness profile. Compare visually without inserting a boot. Skip this print until the toe height is checked if conserving material. Both gauges have a flat underside. The real frame may require reliefs.
3. 03-reference-only.step is a conceptual solid for CAD inspection. Its rectangular blind pockets and simplified heel hooks are speculative. It omits foam, flex hinge, tread and underside detail. It is not a functional replacement.

## Dimensions in mm

- Heel body 8 above the underside. The heel anchors project 8 below it. The STEP model spans 16 from the upper surface to each anchor tip at the heel. The anchor enters the mount, so this span does not indicate installed pad thickness. Only the STEP reference includes anchors. The profile gauge has 8 of material at the heel beside its openings.
- The middle is provisionally 8 based on the apparent flat section. The toe height of 18 is a rough table-to-rim estimate. The toe rise is modeled as a smooth curve. Neither the toe profile nor the middle thickness has been measured directly.
- Heel opening approximately 48 wide by 21 deep. Anchor centers about 68 apart, 13 from the heel edge. Catch geometry, width and strength are unverified.
- The outer toe centers are 83 apart. The inner pair is 25 apart. A 13 by 5 nominal slot becomes a 16 by 8 through-window in the gauges. The fifth position reflects the intact left pad. Its presence does not imply five projecting tabs on the right frame.
- Overall dimensions, angles and positions are estimates from the left underside photograph and the ruler-scaled right KIRI reference. The left underside has the same handedness as the right top view. Four tabs appear in mirrored positions on the two frames. Photos cannot establish condition or correct retention.

## Editing

Use Python with CadQuery 2.7.0. Edit the constants in right_footbed.py and run python right_footbed.py to regenerate both STL files and the STEP in the same folder. This overwrites the three exports. Guide.png describes the original settings only. Check that changes preserve a valid outline and leave enough material above the pockets. Replace the assumed heights with direct measurements before drawing conclusions from the profile.
