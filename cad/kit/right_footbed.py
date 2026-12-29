"""Right Step On XL, survey model v0.2, mm. For unloaded bench comparison only.
Run with Python and cadquery 2.7.0. Creates files beside this script.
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
SLOT_LENGTH, SLOT_WIDTH = 13.0, 5.0
# Pocket depth, hook profile, thickness transition and planar underside assumed.
POCKET_DEPTH = 5.0
# Heel body above z=0 and anchor projection below z=0 are independent.
HOOK_HEIGHT, HOOK_WIDTH, STEM, LIP = 8.0, 9.0, 2.0, 0.9
HEEL_HEIGHT, MIDDLE_HEIGHT, TOE_HEIGHT = 8.0, 8.0, 18.0
GAUGE_HEIGHT = 2.4
# Extra clearance on each edge of the five windows in both gauges.
CLEARANCE = 1.5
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
    margin=0 if ref else CLEARANCE
    for x,y,a in slots():
        body=body.cut(window(x,y,a,SLOT_LENGTH+2*margin,SLOT_WIDTH+2*margin,POCKET_DEPTH if ref else 50))
    for x in [-HEEL_CENTERS/2,HEEL_CENTERS/2]:
        body=body.union(hook(x)) if ref else body.cut(window(x,HEEL_Y,0,10,4,50))
    if not ref:
        # Large inspection opening gives access to the disc. No retention.
        body=body.cut(cq.Workplane("XY").center(-3,79).circle(32).extrude(50))
    return body
if __name__=='__main__':
    for mode,file in [('flat','01-flat-gauge.stl'),('profile','02-profile-gauge.stl'),('reference','03-reference-only.step')]:
        p=build(mode)
        assert len(p.solids().vals())==1 and p.val().isValid(),mode
        bb=p.val().BoundingBox()
        print(file, [round(i,2) for i in [bb.xlen,bb.ylen,bb.zmin,bb.zmax,p.val().Volume()]])
        if file.endswith('.stl'):
            p.val().exportStl(str(OUT/file),tolerance=.03,angularTolerance=.08,relative=False)
        else:
            cq.exporters.export(p,str(OUT/file))
            assert cq.importers.importStep(str(OUT/file)).val().isValid()
