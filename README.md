# Burton Step On XL right footpad

This private workspace documents a replacement footpad study for the Burton Step On Men's XL right binding.

**Unloaded bench checks only.** The printed geometry has no riding approval. Physical engagement, cold performance, boot fit and release remain unverified.

## Current model · v0.4

- [Three single-clip test prints](cad/kit/test-prints/) with 4.0, 4.2 and 4.4 mm openings at the narrowest point.
- [Dimensions and print instructions](cad/kit/README.md) and [section drawing](cad/kit/Guide.png).
- [Full reference STEP](cad/kit/03-reference-only.step) and [editable CadQuery model](cad/kit/right_footbed.py).
- [Download the complete kit](cad/Step-On-XL-right-fit-check.zip).

## Proposed material and infill

Use [Recreus Filaflex 95A Medium-Flex](https://recreus.com/en/products/filaflex-95a) TPU for a one-piece bench prototype. Confirm the exact filament with the print shop. The 95A hardness alone does not establish performance in wet or freezing conditions. The finished part has not been tested for cold compression, clip retention or release.

**First print the three clip samples** at 100% scale in millimetres, with the pockets facing up. Use 100% infill in all three to match the proposed solid pocket regions. Keep all other settings identical and follow the [sample inspection instructions](cad/kit/README.md).

For a later full-size bench comparison, try these starting settings. The full STEP remains a geometry reference.

| Region | Proposed slicer setting |
| --- | --- |
| Main cushioning area | 25–35% gyroid |
| Toe ramp outside the reinforced areas | 40–50% gyroid |
| Material around clip pockets and heel anchors | 100% solid |
| Outer rim | Solid walls or a local 100% infill band |

Set the main infill globally and use [local slicer modifiers](https://help.prusa3d.com/article/modifiers_1767) for the other regions. Keep the pocket openings clear. Check the layer preview for solid material around the catches and anchors, including where they overlap the toe ramp. The rim width and modifier boundaries still need to be chosen.

The STEP and STL files contain geometry only. Save the modifiers and print settings in the chosen slicer’s 3MF project so the shop can reproduce the trial. The downloadable CAD kit does not include a slicer profile.

## Background

The [project notes](docs/PROJECT_CONTEXT.md) and fit report document the initial investigation. Original photographs and annotated comparisons are in `images/`. The KIRI scan is in `scans/`. The [first CAD kit](https://github.com/Sobot/burton-footpad/tree/d1b08f6ec1f405ff4c54cf73e82ca6757a0b4924/cad) is preserved in Git history.
