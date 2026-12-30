"""Geometry checks against the saved full-pad STEP and the actual print mesh."""
from collections import Counter
from pathlib import Path
import struct
import unittest

import cadquery as cq

ROOT = Path(__file__).resolve().parent


class TestFrame(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.frame = cq.importers.importStep(str(ROOT / "04-six-point-frame.step")).val()

    def test_six_interfaces(self):
        ref = cq.importers.importStep(str(ROOT / "03-reference-only.step")).val()
        self.assertTrue(self.frame.isValid())
        self.assertEqual(len(self.frame.Solids()), 1)
        self.assertLess(self.frame.Volume(), 0.15 * ref.Volume())
        # Compare actual material in each 3D inspection box, including the
        # entire pocket and lip or the whole heel anchor and its root.
        positions = [(-48.5, 175, 28), (-7, 182, 0), (34.5, 175, -28), (5.5, 142, 0),
                     (-34, 13, 0), (34, 13, 0)]
        for x, y, angle in positions:
            with self.subTest(x=x, y=y):
                heel = y == 13
                dims = (11, 7, 10) if heel else (16, 8, 7)
                box = (cq.Workplane("XY").box(*dims)
                       .rotate((0, 0, 0), (0, 0, 1), angle)
                       .translate((x, y, -4 if heel else 3.5)).val())
                a = self.frame.intersect(box)
                b = ref.intersect(box)
                self.assertGreater(a.Volume(), 100)
                self.assertLess(a.Volume(), box.Volume() - 100)
                self.assertLess(a.cut(b).Volume() + b.cut(a).Volume(), 1e-5)
        for x, y, radius, z in [(-3, 79, 32, 10), (-19.5, 142, 7, 2.99)]:
            clearance = cq.Solid.makeCylinder(radius, z+1, (x,y,-1))
            self.assertLess(self.frame.intersect(clearance).Volume(), 1e-6)

    def test_stl(self):
        raw = (ROOT / "test-prints" / "04-six-point-frame.stl").read_bytes()
        self.assertEqual(len(raw), 84 + 50 * struct.unpack_from("<I", raw, 80)[0])
        edges, vertices, volume = Counter(), set(), 0
        for row in struct.iter_unpack("<12fH", raw[84:]):
            a, b, c = row[3:6], row[6:9], row[9:12]
            vertices.update((a, b, c))
            edges.update(((a,b), (b,c), (c,a)))
            cross = (cq.Vector(b)-cq.Vector(a)).cross(cq.Vector(c)-cq.Vector(a))
            self.assertGreater(cross.Length, 1e-8)
            volume += cq.Vector(a).dot(cross) / 6
        for (a,b), n in edges.items():
            self.assertEqual((n, edges[b,a]), (1,1))
        self.assertAlmostEqual(volume, self.frame.Volume(), delta=5)
        self.assertAlmostEqual(min(v[2] for v in vertices), 0, places=5)
        self.assertAlmostEqual(max(v[2] for v in vertices), 16, places=5)
        # In the print, X is reversed and both heel tips point up.
        for v in self.frame.Vertices():
            target = (-v.X, v.Y, 8-v.Z)
            self.assertTrue(any(all(abs(a-b) < 1e-4 for a,b in zip(target, p))
                                for p in vertices), target)
