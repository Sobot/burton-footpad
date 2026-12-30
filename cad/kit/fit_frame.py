"""One-piece v0.5 mounting gauge. Run with CadQuery 2.7.0 in this folder."""
from math import atan2, degrees, hypot

import cadquery as cq
import right_footbed as pad

# Zero-based order from slots(), toe up in the INSTALLED top view.
# The inner clip is on the right in this view. Omit the unused left pocket.
ACTIVE = (0, 1, 2, 4)
HEIGHT = 8.0
GAP = 3.0
RAIL = 8.0
STEM = "04-six-point-frame"


def boss(x, y, length, width, angle=0):
    return (cq.Workplane("XY").rect(length, width).extrude(HEIGHT)
            .edges("|Z").fillet(2).rotate((0, 0, 0), (0, 0, 1), angle)
            .translate((x, y, 0)))


def link(start, end):
    """Round-ended link with a flat back and clearance on the frame side."""
    x, y = start
    dx, dy = end[0] - x, end[1] - y
    angle = degrees(atan2(dy, dx))
    return (cq.Workplane("XY", origin=(x + dx/2, y + dy/2, GAP))
            .slot2D(hypot(dx, dy) + RAIL, RAIL, angle).extrude(HEIGHT - GAP))


def installed():
    slots = pad.slots()
    heel = [(s * pad.HEEL_CENTERS / 2, pad.HEEL_Y) for s in (-1, 1)]
    left, centre, right, inner = [slots[i][:2] for i in ACTIVE]
    # Route around the 64 mm disc window centred at (-3, 79).
    rear = [(-40, 29), (34, 29)]
    front = [(x, inner[1]) for x, _ in rear]
    paths = [[heel[0], rear[0], front[0], left, centre, right, front[1], rear[1], heel[1]],
             rear, [front[0], inner, front[1]]]
    pieces = [link(a, b) for path in paths for a, b in zip(path, path[1:])]
    pieces += [boss(x, y, 16, 16) for x, y in heel]
    for i in ACTIVE:
        x, y, angle = slots[i]
        pieces.append(boss(x, y, 20, 12, angle))
    frame = pieces[0]
    for piece in pieces[1:]:
        frame = frame.union(piece)
    # Use the same cutters and hook solids as the reference, at the same datums.
    for i in ACTIVE:
        x, y, angle = slots[i]
        cutter = pad.pocket(pad.WALLS[i]).rotate((0, 0, 0), (0, 0, 1), angle)
        frame = frame.cut(cutter.translate((x, y, 0)))
    for x, _ in heel:
        frame = frame.union(pad.hook(x))
    return frame


def print_orientation(part):
    # Rigid rotation only. The toe still points toward +Y.
    return part.rotate((0, 0, 0), (0, 1, 0), 180).translate((0, 0, HEIGHT))


if __name__ == "__main__":
    gauge = installed()
    pad.output(gauge, STEM + ".step")
    pad.output(print_orientation(gauge), "test-prints/" + STEM + ".stl")
