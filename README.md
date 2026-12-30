# Burton Step On XL right footpad

The goal is a functional replacement for the missing right footpad on a Burton Step On Men's XL binding. Use the intact left footpad as the reference for cushioning and fit. Confirm mounting details on the right frame.

**Binding identification:** Burton Step On Men's XL, right binding; order/model reference `17283106_002-R1_XL` (purchased January 2025). XL size: US 14–15, UK 13–14, EU 47–48, CM 32–33. The separate replacement footpad SKU has not been confirmed.

**The v0.5 fit frame and v0.4 footpad are for bench comparison only.** Keep the printed parts off the slopes. Do not load the binding or insert a boot with the prototype installed. Cold compression, retention and release have yet to be verified.

## Print shop package · v0.5

**[Download the print shop ZIP](cad/Burton-XL-v0.5-TPU95A-100pct.zip?raw=true)** with Serbian instructions, two dimensioned drawings and four STL files. Please quote A and B separately. Wait for confirmation before printing either set.

Use **100% infill** for all four parts. Print in millimetres at 100% scale, with the flat back down and the openings and hooks facing up. Keep the supplied orientation and do not mirror the models. The preferred material is [Recreus Filaflex 95A Medium-Flex](https://recreus.com/en/products/filaflex-95a). Confirm any substitute before printing.

| Stage | Parts | When to print |
| --- | --- | --- |
| A · Clip trials | One each of the [4.0, 4.2 and 4.4 mm samples](cad/kit/README.md#identify-the-samples), each 21 × 11 × 8.5 mm | First, after order confirmation |
| B · Fit frame | One [six-point frame](cad/kit/test-prints/04-six-point-frame.stl), 183 × 104.9 × 16 mm | Only after the 4.2 mm sample fits and the frame is approved separately |

The 0.2 mm differences between openings are intentional. Check the 0.8 mm retaining lip and hook overhangs in the slicer. Keep the openings clear and report achievable tolerances. Use the same spool, printer, wall count, top and bottom thickness, and layer height. Save the slicer project as 3MF or record the settings. The STL and STEP files carry geometry only.

## One-piece fit check · v0.5

The frame joins four active clip pockets and both heel hooks at their full-model spacing. The [dimensioned view](cad/kit/Frame.png) shows the print orientation. Follow the [frame instructions](cad/kit/README.md) to compare all six positions together. If the two-notch 4.2 mm sample fails, review the geometry before ordering the frame.

## Full footpad · future prototype

The first full-size bench prototype is planned at **100% infill**, subject to the fit checks. The full pad and compression blocks are outside the current quote. Solid infill alone cannot establish cushioning, cold performance or safe boot engagement and release.

## Optional future experiments

### Compression, snow and frost

To compare cushioning later, print the [40 × 40 × 8 mm block](cad/material-tests/compression-40x40x8mm.stl) flat three times, once each at 30% gyroid, 60% gyroid and 100% solid. Keep all other settings consistent and label each sample.

These are proposed comparisons. No physical results are available yet. Rider mass alone cannot determine infill. Compare how much thickness each sample loses under the same pressure and how well it recovers.

1. **Dry baseline.** Check the [clip dimensions and ledges](cad/kit/README.md). Use only a spare or replica tab for snap tests. Weigh each dry compression sample and record its thickness. At about +20 °C use a flat platen, repeatable force, contact area, hold time and recovery time. Record thickness under load and after recovery. Compare with a similar flat area on the original left pad under the same gentle, non-damaging conditions. Record any differences in support or thickness.
2. **Dry cold.** Condition the loose prints to about −20 °C and repeat the comparison while cold. Record actual sample temperature. Keep the original binding out of the freezer.
3. **Wet freeze–thaw.** Wet the loose prints consistently, let them drain in the installed orientation and check for trapped water. Freeze to the same cold target, inspect for ice, repeat the compression check on the loose blocks, then thaw fully. Repeat for three cycles as an initial screen. After each thaw, blot and weigh the blocks, check recovery and inspect seams and clip lips. Recheck dry mass and dimensions after drying.
4. **Stop and investigate** cracks, separated layers, trapped ice, persistent mass gain, permanent deformation or altered clearances. Record results by infill, temperature and cycle. A small block cannot establish boot engagement, release or durability. Have a qualified binding technician assess those separately before considering use.

### Where water could collect

The [v0.4 STEP](cad/kit/03-reference-only.step) has five blind pockets opening underneath, each 6 mm deep with a 0.8 mm lip. Inspect behind the lips, inside the unused inner pocket and around the heel anchors. A frame tab may obstruct drainage. Check the clip samples with their pockets facing down and a replica tab present. No drain holes have been added because the real clearances and contact areas are unverified.

Solid infill reduces internal void space. [Gaps between printed strands can still admit water](https://www.actamechanica.sk/pdfs/ams/2023/01/07.pdf). [Burton explains how ice on the footbed can affect heel engagement](https://www.burton.com/en-us/blogs/the-burton-blog/burton-step-on-heel-lift). Check the boot contact surface for buildup independently of infill.

### Variable infill for comparison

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
- [v0.5 geometry kit](cad/Step-On-XL-right-fit-check.zip) with CAD sources, reference models and older gauges for design work.

## Background

The [project notes](docs/PROJECT_CONTEXT.md) and fit report document the initial investigation. Original photographs and annotated comparisons are in `images/`. The KIRI scan is in `scans/`. The [first CAD kit](https://github.com/Sobot/burton-footpad/tree/d1b08f6ec1f405ff4c54cf73e82ca6757a0b4924/cad) is preserved in Git history.
