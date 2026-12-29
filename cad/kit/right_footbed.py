"""Right Step On XL, bench study v0.4, mm. For unloaded bench comparison only.
Run with Python and cadquery 2.7.0. Writes exports beside this script. Run in a new directory.
Top view, toe toward +Y. Left underside photo already has right top handedness.
Do not mirror again. Heel edge y=0. Contact plane z=0. Hook tips point down.
"""
from pathlib import Path
import cadquery as cq
OUT = Path(__file__).resolve().parent
# Approximate dimensions from photos. Use physical measurements when available.
LENGTH = 210.0
TOE_WIDTH = 129.0
HEEL_WIDTH = 103.0
NOTCH_WIDTH, NOTCH_DEPTH = 48.0, 21.0
HEEL_CENTERS, HEEL_Y = 68.0, 13.0
TOE_X, TOE_Y = -7.0, 182.0
OUTER_CENTERS, ANGLE = 83.0, 28.0
INNER_CENTERS, ROW_GAP = 25.0, 40.0
SLOT_LENGTH, CAVITY_WIDTH = 13.4, 5.2
# Keep the catch wall fixed relative to each slot centre. Put clearance on
# the opposite wall. Gauge windows retain their original 16 x 8 dimensions.
CATCH_WALL = 2.5
THROAT = 4.2
TRIALS = (4.0, THROAT, 4.4)
GAUGE_WINDOW = (16.0, 8.0)
# Pocket depth, hook profile, thickness transition and planar underside assumed.
POCKET_DEPTH = 6.0
# Nominal geometry for unloaded comparison only. Dimensions are estimates in mm.
# Ledge projects into the cavity. The bevel runs from the mouth to the throat.
LEDGE, BEVEL_DEPTH, SHOULDER_DEPTH = 0.8, 0.8, 1.6
# Sign of local Y wall carrying the ledge. Order left to right within each row,
# viewed from above, toe up. Front row +, rear row - (assume away from bridge).
WALLS = (1,1,1,-1,-1)
SAMPLE_LENGTH, SAMPLE_WIDTH, SAMPLE_HEIGHT = 21.0, 11.0, 8.5
# Heel body above z=0 and anchor projection below z=0 are independent.
HOOK_HEIGHT, HOOK_WIDTH, STEM, LIP = 8.0, 9.0, 2.0, 0.9
HEEL_HEIGHT, MIDDLE_HEIGHT, TOE_HEIGHT = 8.0, 8.0, 18.0
GAUGE_HEIGHT = 2.4

def slots():
    return [(TOE_X-OUTER_CENTERS/2,TOE_Y-7,ANGLE),(TOE_X,TOE_Y,0),
            (TOE_X+OUTER_CENTERS/2,TOE_Y-7,-ANGLE),
            (TOE_X-INNER_CENTERS/2,TOE_Y-ROW_GAP,0),
            (TOE_X+INNER_CENTERS/2,TOE_Y-ROW_GAP,0)]
def outline():
    n=NOTCH_WIDTH/2
    h=HEEL_WIDTH/2
    a,b=TOE_X-TOE_WIDTH/2,TOE_X+TOE_WIDTH/2
    z=NOTCH_DEPTH
    # Rounded ends of both heel legs, then the toe arc and left side.
    return (cq.Workplane('XY').moveTo(-h+3,0).lineTo(-n-2,0)
        .radiusArc((-n,2),-2).lineTo(-n,z-3).radiusArc((-n+3,z),3)
        .lineTo(n-3,z).radiusArc((n,z-3),3).lineTo(n,2).radiusArc((n+2,0),-2)
        .lineTo(h-3,0).radiusArc((h,3),-3)
        .spline([(h,57),(h+1,93),(b-2,130),(b,171)],includeCurrent=True)
        .threePointArc((b-0.35,174),(b-2,176.5))
        .threePointArc((TOE_X,LENGTH),(a+2,176.5))
        .threePointArc((a+.35,174),(a,171))
        .spline([(a+5,136),(-56,66),(-h-1,30),(-h,3)],includeCurrent=True)
        .radiusArc((-h+3,0),-3).close())
def block():
    # Smooth top envelope. The midsection has no measured section.
    high=max(HEEL_HEIGHT,MIDDLE_HEIGHT,TOE_HEIGHT)+5
    section=(cq.Workplane("YZ",origin=(-105,0,0)).moveTo(-3,-2)
        .lineTo(LENGTH+3,-2).lineTo(LENGTH+3,TOE_HEIGHT)
        .lineTo(LENGTH-1,TOE_HEIGHT)
        .bezier([(LENGTH-26,TOE_HEIGHT),(156,MIDDLE_HEIGHT),
                 (124,MIDDLE_HEIGHT)],includeCurrent=True)
        .lineTo(96,MIDDLE_HEIGHT))
    if HEEL_HEIGHT != MIDDLE_HEIGHT:
        section=section.bezier([(76,MIDDLE_HEIGHT),(54,HEEL_HEIGHT),
                 (34,HEEL_HEIGHT)],includeCurrent=True)
    section=section.lineTo(-3,HEEL_HEIGHT).close().extrude(210)
    return outline().extrude(high).intersect(section)
def window(x,y,a,w,d,depth):
    return (cq.Workplane('XY',origin=(0,0,-1)).rect(w,d).extrude(depth+1)
        .edges('|Z').fillet(.65).rotate((0,0,0),(0,0,1),a).translate((x,y,0)))
def pocket(side=1, throat=THROAT):
    """Extrude a blind slot along local X. Depth is measured from the underside."""
    assert side in (-1, 1) and 0 < LEDGE < CATCH_WALL
    assert 0 < BEVEL_DEPTH < SHOULDER_DEPTH < POCKET_DEPTH < min(SAMPLE_HEIGHT, MIDDLE_HEIGHT)
    tip = CATCH_WALL - LEDGE
    entry_wall = tip - throat
    deep_wall = CATCH_WALL - CAVITY_WIDTH
    relief = entry_wall - deep_wall
    assert throat > 0 and relief >= -1e-8
    # A short 45 degree transition widens the cavity past the shoulder.
    profile = [(entry_wall, -1), (CATCH_WALL, -1), (CATCH_WALL, 0),
               (tip, BEVEL_DEPTH), (tip, SHOULDER_DEPTH),
               (CATCH_WALL, SHOULDER_DEPTH), (CATCH_WALL, POCKET_DEPTH),
               (deep_wall, POCKET_DEPTH)]
    if relief > 1e-8:
        assert SHOULDER_DEPTH + relief < POCKET_DEPTH
        profile.extend([(deep_wall, SHOULDER_DEPTH + relief),
                        (entry_wall, SHOULDER_DEPTH)])
    return (cq.Workplane("YZ", origin=(-SLOT_LENGTH/2, 0, 0))
            .polyline([(y*side, z) for y,z in profile]).close().extrude(SLOT_LENGTH))


def sample(throat, marks):
    """V notches on the catch side identify the printed trial after slicing."""
    body = cq.Workplane("XY").box(SAMPLE_LENGTH, SAMPLE_WIDTH, SAMPLE_HEIGHT,
                                 centered=(True, True, False))
    part = body.cut(pocket(throat=throat))
    y = SAMPLE_WIDTH / 2
    for i in range(marks):
        x = (i - (marks - 1) / 2) * 3.5
        mark = (cq.Workplane("XY", origin=(x, 0, -1))
                .polyline([(-1,y+.1), (0,y-.9), (1,y+.1)])
                .close().extrude(SAMPLE_HEIGHT+2))
        part = part.cut(mark)
    return part.rotate((0,0,0), (1,0,0), 180).translate((0,0,SAMPLE_HEIGHT))


def hook(x):
    # Simplified envelope for visual comparison only. Catch direction assumed.
    r=STEM/2
    hh=HOOK_HEIGHT
    pts=[(-r,.45),(r,.45),(r,-hh+.27*hh),(r+LIP,-hh+.27*hh),
         (r*.4,-hh),(-r*.7,-hh),(-r,-hh+.24*hh)]
    return cq.Workplane("YZ",origin=(x-HOOK_WIDTH/2,HEEL_Y,0)).polyline(pts).close().extrude(HOOK_WIDTH)
def build(mode):
    assert mode in ['reference','profile','flat']
    ref=mode=='reference'
    body=outline().extrude(GAUGE_HEIGHT) if mode=='flat' else block()
    assert len(WALLS) == len(slots())
    for (x,y,a),side in zip(slots(),WALLS):
        cutter = (pocket(side).rotate((0,0,0),(0,0,1),a).translate((x,y,0)) if ref
                  else window(x,y,a,*GAUGE_WINDOW,50))
        body=body.cut(cutter)
    for x in [-HEEL_CENTERS/2,HEEL_CENTERS/2]:
        body=body.union(hook(x)) if ref else body.cut(window(x,HEEL_Y,0,10,4,50))
    if not ref:
        # Large inspection opening gives access to the disc. No retention.
        body=body.cut(cq.Workplane("XY").center(-3,79).circle(32).extrude(50))
    return body
def output(part,filename):
    assert len(part.solids().vals()) == 1 and part.val().isValid()
    path = str(OUT/filename)
    if filename.endswith(".stl"):
        part.val().exportStl(path,tolerance=.03,angularTolerance=.08,relative=False)
    else:
        cq.exporters.export(part,path)
        check=cq.importers.importStep(path)
        assert len(check.solids().vals()) == 1 and check.val().isValid()
        assert abs(check.val().Volume()-part.val().Volume()) < 0.01
    print(filename, round(part.val().Volume(),3), "mm^3")
if __name__ == "__main__":
    output(build("reference"), "03-reference-only.step")
    (OUT / "test-prints").mkdir(exist_ok=True)
    for marks, throat in enumerate(TRIALS, start=1):
        output(sample(throat, marks), f"test-prints/{marks}-throat-{throat:.1f}mm.stl")
    # The v0.2 alignment STLs are unchanged. To regenerate, use
    # output(build("flat"), "01-flat-gauge.stl") and
    # output(build("profile"), "02-profile-gauge.stl").
