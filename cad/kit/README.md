# Right XL footbed · fit check v0.4

**Start with the three small STLs in [test-prints](test-prints/).** Use the same printer, material and settings for all three. Only use them for unloaded comparison. Avoid forcing the samples onto a working binding. Use a spare or replica tab for snap tests. Do not ride with these parts.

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

Use Python with CadQuery 2.7.0 in this directory. Regeneration overwrites the reference STEP and three trial STLs. The guide and older gauges are static.

```sh
python right_footbed.py
python -m unittest -v test_exports
```

The tests reopen the STEP, check each pocket and inspect the binary STL meshes and notch counts. The expected dimensions describe v0.4. The local X axis follows the slot length. Positive Y points toward the toe before slot rotation. WALLS controls each lip direction. LIP is a separate heel-anchor parameter.
