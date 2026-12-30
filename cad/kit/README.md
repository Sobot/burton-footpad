# Right XL footbed · fit check v0.5

**Start with [the three small clip trials](#identify-the-samples).** Use the same printer, material and settings for all three. Only use them for unloaded comparison. Avoid forcing the samples onto a working binding. Use a spare or replica tab for snap tests. Do not ride with these parts.

## Six-point frame

[Print one frame](test-prints/04-six-point-frame.stl) · [Inspect the STEP](04-six-point-frame.step) · [Edit the source](fit_frame.py)

![Six active mounting points in print orientation](Frame.png)

The v0.5 frame checks the relative positions of all six mounts without printing the whole pad. It uses the same 4.2 mm throat as trial 2. The three front pockets catch toward the toe. The active inner pocket catches toward the heel. The unused fifth position is omitted. Both heel hooks retain the estimated profile from the v0.4 full pad. The hook shape and projection still need a physical check.

- **Print** one copy in Filaflex 95A TPU at 100% scale and 100% infill. Use the same settings as the pocket trials. The STL is already flat on its back. Both hooks and all four openings face up. Inspect the overhangs at each hook and lip in the slicer. Keep the openings clear.
- **Orient** the STEP with toe toward +Y and hooks down. The STL is rotated 180° about Y to print. Turn it over along its length for comparison. Do not mirror it.
- **Measure** the printed frame relaxed on a flat surface. Check that the anchors are 68 mm apart and the outer pockets 83 mm apart across the foot. From the anchor centreline, measure along the foot to the inner pocket (129 mm), angled pair (162 mm) and centre toe pocket (169 mm). These are projected centre distances in the model.
- **Compare** all six positions together on the unloaded right frame without stretching or pressing. Record gaps or interference. Stop if any position needs force. Use only spare or replica mounts for snap tests.

The overall print envelope is 183 × 104.9 × 16 mm. The two rails and crossbars are 8 mm wide and 5 mm thick, recessed 3 mm from the mounting surface. The 8 mm pads carry the pockets and the two 8 mm projecting hooks. There is no separate hinge. The open frame cannot reproduce the full footpad’s stiffness, cushioning or retention under load.

## Full pad and individual clip trials · v0.4

![Toe slot locations and a cross section of the middle trial](Guide.png)

## Identify the samples

Print in millimetres at 100% with the flat back down and pocket up, as supplied. Each sample measures 21 × 11 × 8.5 mm. Count the V notches on the outside of the catch wall. The throat is the narrowest gap below the entrance bevel.

| STL | V notches | Throat (mm) | Entry (mm) |
| --- | ---: | ---: | ---: |
| [1 · Narrow](test-prints/1-throat-4.0mm.stl) | 1 | 4.0 | 4.8 |
| [2 · Matches the STEP](test-prints/2-throat-4.2mm.stl) | 2 | 4.2 | 5.0 |
| [3 · Wide](test-prints/3-throat-4.4mm.stl) | 3 | 4.4 | 5.2 |

Inspect the sliced ledge and check for sag or trapped supports after printing. Record the actual throat, slot length and depth for each sample. Compare the hook position with the lip. The estimated head width of 3–3.5 mm is smaller than all three throats. These trials compare clearance. A tab could pass through without catching if it sits too far from the lip. Check overlap and shoulder height separately.

## Changes from the v0.3 bench model

The slot is 13.4 mm long, adding 0.2 mm at each end. The deep cavity is 5.2 mm wide and 6 mm deep. The extra 0.2 mm is on the wall opposite the catch. A short slope beyond the 1.6 mm shoulder connects that wall to the deeper cavity where needed. This keeps the lip location and 0.8 mm projection fixed across all trials. The entrance bevel is 0.8 × 0.8 mm. These dimensions are design estimates.

The three front clips catch toward the toe. The single active inner clip catches toward the heel. The extra unused inner pocket from the original pad is retained. The whole [STEP model](03-reference-only.step) uses trial 2 at all five positions. The 210 mm outline, 8 mm heel body, 8 mm anchor projection, provisional 18 mm toe height and simplified underside are unchanged. Foam, flex and actual hook strength remain unverified.

The original 01 and 02 STLs are alignment gauges with oversized 16 × 8 mm windows. They have no retention features.

## Rebuild and verify

Use Python with CadQuery 2.7.0 in this directory. Run the first command to rebuild the frame STEP and STL. The second regenerates the full reference STEP and three small trials. These commands replace their exports. The illustrations and older gauges are static.

```sh
python fit_frame.py
python right_footbed.py
python -m unittest -v test_frame test_exports
```

Tests compare solid geometry at each of the six mounts against the full STEP and check the exported STL mesh, orientation, trial features and window clearance. The local X axis follows the slot length. Positive Y points toward the toe before slot rotation. WALLS controls each lip direction. LIP is a separate heel-anchor parameter.
