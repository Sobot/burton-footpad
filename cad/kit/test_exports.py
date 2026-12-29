"""Check v0.4 exports directly from disk. Run with python -m unittest test_exports."""
import math
import struct
import unittest
from collections import Counter
from pathlib import Path

import cadquery as cq

ROOT = Path(__file__).resolve().parent


class TestExports(unittest.TestCase):
    def test_reference(self):
        model = cq.importers.importStep(str(ROOT / "03-reference-only.step")).val()
        self.assertTrue(model.isValid())
        self.assertEqual(len(model.Solids()), 1)
        self.assertAlmostEqual(model.BoundingBox().ylen, 210, places=3)
        for x, y, degrees, side in [(-48.5, 175, 28, 1), (-7, 182, 0, 1),
                                    (34.5, 175, -28, 1), (-19.5, 142, 0, -1),
                                    (5.5, 142, 0, -1)]:
            a = math.radians(degrees)

            def solid(u, v, depth):
                return model.isInside((x + u*math.cos(a) - side*v*math.sin(a),
                                       y + u*math.sin(a) + side*v*math.cos(a), depth), 1e-5)

            # Probe immediately inside and outside each wall, including the bevel.
            for u in (-6.69, 0, 6.69):
                for depth, low, high in [(0.4, -2.5, 2.1), (1.59, -2.5, 1.7),
                                         (1.7, -2.6, 2.5), (5.99, -2.7, 2.5)]:
                    for v, expected in [(low-.01, True), (low+.01, False),
                                        (high-.01, False), (high+.01, True)]:
                        self.assertEqual(solid(u, v, depth), expected, (x, y, u, v, depth))
                self.assertTrue(solid(u, 0, 6.01))
            for u in (-6.71, 6.71):
                self.assertTrue(solid(u, 0, 3))

    def test_prints(self):
        for marks, throat in enumerate((4.0, 4.2, 4.4), 1):
            path = ROOT / "test-prints" / f"{marks}-throat-{throat:.1f}mm.stl"
            raw = path.read_bytes()
            self.assertEqual(len(raw), 84 + 50 * struct.unpack_from("<I", raw, 80)[0])
            edges, vertices, volume = Counter(), set(), 0
            for row in struct.iter_unpack("<12fH", raw[84:]):
                a, b, c = row[3:6], row[6:9], row[9:12]
                vertices.update((a, b, c))
                edges.update(((a, b), (b, c), (c, a)))
                volume += cq.Vector(a).dot(cq.Vector(b).cross(cq.Vector(c))) / 6
            self.assertGreater(volume, 0)
            for (a, b), n in edges.items():
                self.assertNotEqual(a, b)
                self.assertEqual((n, edges[b, a]), (1, 1))
            self.assertEqual([(min(d), max(d)) for d in zip(*vertices)],
                             [(-10.5, 10.5), (-5.5, 5.5), (0, 8.5)])
            # Printed orientation reverses the depth and catch axis.
            pts = {(round(x, 3), round(-y, 3), round(8.5-z, 3)) for x,y,z in vertices}
            self.assertEqual(sum(y == 4.6 and z == 0 for x,y,z in pts), marks)
            for x in (-6.7, 6.7):
                self.assertIn((x, 1.7, 0.8), pts)
                self.assertIn((x, 1.7, 1.6), pts)
                self.assertIn((x, 2.5, 1.6), pts)
                self.assertIn((x, 2.5, 6), pts)
                self.assertIn((x, -2.7, 6), pts)
                self.assertIn((x, round(1.7-throat, 3), 0), pts)
                if throat < 4.4:
                    self.assertIn((x, round(1.7-throat, 3), 1.6), pts)
