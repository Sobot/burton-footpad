# Burton Step On XL right footpad

The goal is a functional replacement for the missing right footpad on a Burton Step On Men's XL binding. Use the intact left footpad as the reference for cushioning and fit. Confirm mounting details on the right frame.

**The v0.5 fit frame and v0.4 footpad are for bench comparison only.** Keep the printed parts off the slopes. Do not load the binding or insert a boot with the prototype installed. Cold compression, retention and release have yet to be verified.

## What to print first

Use [Recreus Filaflex 95A Medium-Flex](https://recreus.com/en/products/filaflex-95a) TPU for the samples and frame. Confirm the grade with the shop. Use millimetres and 100% scale throughout.

| Samples | Quantity | Slicer settings |
| --- | ---: | --- |
| [Small clip trials 1–3](cad/kit/README.md#identify-the-samples) with 4.0, 4.2 and 4.4 mm throats | One of each | 100% infill, flat back down, pocket up |
| [40 × 40 × 8 mm compression sample](cad/material-tests/compression-40x40x8mm.stl) | Three copies of the same STL | Flat, one each at 30% gyroid, 60% gyroid and 100% solid |

Keep orientation consistent within each set. Use the same spool, printer, wall count, top and bottom thickness, and layer height. Check the sliced layers, including the core. Label the samples separately and save the slicer project as 3MF. The STL and STEP files carry geometry only.

## One-piece fit check · v0.5

Print one [six-point frame STL](cad/kit/test-prints/04-six-point-frame.stl) for the right binding. It joins the four active clip pockets and both heel hooks at their full-model spacing. The [dimensioned view](cad/kit/Frame.png) shows the print orientation. Use 100% scale and solid infill. Keep the flat back down, hooks and pockets up. Check the hook overhangs in the slicer.

Use the [frame instructions](cad/kit/README.md) to compare all six positions together. The frame uses the 4.2 mm throat from the two-notch sample. If that sample fails, review the pocket geometry before printing the frame.

## Snow, frost and compression checks

These are proposed comparisons. No physical results are available yet. Rider mass alone cannot determine infill. Compare how much thickness each sample loses under the same pressure and how well it recovers.

1. **Dry baseline.** Check the [clip dimensions and ledges](cad/kit/README.md). Use only a spare or replica tab for snap tests. Weigh each dry compression sample and record its thickness. At about +20 °C use a flat platen, repeatable force, contact area, hold time and recovery time. Record thickness under load and after recovery. Compare with a similar flat area on the original left pad under the same gentle, non-damaging conditions. Record any differences in support or thickness.
2. **Dry cold.** Condition the loose prints to about −20 °C and repeat the comparison while cold. Record actual sample temperature. Keep the original binding out of the freezer.
3. **Wet freeze–thaw.** Wet the loose prints consistently, let them drain in the installed orientation and check for trapped water. Freeze to the same cold target, inspect for ice, repeat the compression check on the loose blocks, then thaw fully. Repeat for three cycles as an initial screen. After each thaw, blot and weigh the blocks, check recovery and inspect seams and clip lips. Recheck dry mass and dimensions after drying.
4. **Stop and investigate** cracks, separated layers, trapped ice, persistent mass gain, permanent deformation or altered clearances. Record results by infill, temperature and cycle. A small block cannot establish boot engagement, release or durability. Have a qualified binding technician assess those separately before considering use.

### Where water could collect

The [v0.4 STEP](cad/kit/03-reference-only.step) has five blind pockets opening underneath, each 6 mm deep with a 0.8 mm lip. Inspect behind the lips, inside the unused inner pocket and around the heel anchors. A frame tab may obstruct drainage. Check the clip samples with their pockets facing down and a replica tab present. No drain holes have been added because the real clearances and contact areas are unverified.

Solid infill reduces internal void space. [Gaps between printed strands can still admit water](https://www.actamechanica.sk/pdfs/ams/2023/01/07.pdf). [Burton explains how ice on the footbed can affect heel engagement](https://www.burton.com/en-us/blogs/the-burton-blog/burton-step-on-heel-lift). Check the boot contact surface for buildup independently of infill.

## Full-size options after the sample checks

Compare a **100% solid one-piece pad** with a **variable-infill pad** if the sample results warrant it. Both options still need validation. For the variable option, start with the following [slicer modifiers](https://help.prusa3d.com/article/modifiers_1767).

| Region | Proposed slicer setting |
| --- | --- |
| Main cushioning area | 25–35% gyroid |
| Toe ramp outside the reinforced areas | 40–50% gyroid |
| Material around clip pockets and heel anchors | 100% solid |
| Outer rim | Solid walls or a local 100% infill band |

Check in the layer preview that the reinforcement surrounds each pocket without filling the opening. The rim width and modifier boundaries remain open.

## Reference files

- [Section drawing](cad/kit/Guide.png) and [editable CadQuery model](cad/kit/right_footbed.py)
- [v0.5 geometry kit](cad/Step-On-XL-right-fit-check.zip) — download the [compression STL](cad/material-tests/compression-40x40x8mm.stl) separately.

## Background

The [project notes](docs/PROJECT_CONTEXT.md) and fit report document the initial investigation. Original photographs and annotated comparisons are in `images/`. The KIRI scan is in `scans/`. The [first CAD kit](https://github.com/Sobot/burton-footpad/tree/d1b08f6ec1f405ff4c54cf73e82ca6757a0b4924/cad) is preserved in Git history.
