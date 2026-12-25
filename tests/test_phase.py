"""Run at the repository root with python -m unittest discover -s tests."""
import unittest

import numpy as np
from manim import DEGREES, PI, TAU, ThreeDCamera, config, tempconfig

from phase import CENTER, QUARTERS, RADIUS, circle_point, graph_axes, graph_labels, helix
from style import AXIS, HEIGHT, INK, MUTED, PHASE, label, math


def luminance(color):
    srgb = np.array([int(color[i:i + 2], 16) / 255 for i in (1, 3, 5)])
    rgb = np.where(srgb <= 0.04045, srgb / 12.92, ((srgb + 0.055) / 1.055) ** 2.4)
    return float(rgb @ [0.2126, 0.7152, 0.0722])


class PhaseTests(unittest.TestCase):
    def test_height_and_graph_use_the_same_scale(self):
        axes = graph_axes()
        for t in np.linspace(0, TAU, 65):
            p = circle_point(t)
            self.assertAlmostEqual(np.linalg.norm(p - CENTER), RADIUS)
            self.assertAlmostEqual(p[1], axes.c2p(t, np.sin(t))[1])
        self.assertTrue(np.allclose(circle_point(0), circle_point(TAU)))

    def test_end_and_side_projections(self):
        camera = ThreeDCamera(focal_distance=100000, phi=90 * DEGREES)
        points = np.array([helix(t) for t in QUARTERS])
        for theta, columns in [(0, [1, 2]), (-90 * DEGREES, [0, 2])]:
            camera.set_theta(theta)
            camera.reset_rotation_matrix()
            projected = camera.project_points(points)[:, :2]
            np.testing.assert_allclose(projected, points[:, columns], atol=0.001)
        np.testing.assert_allclose(projected[:, 1] / RADIUS, [0, 1, 0, -1, 0], atol=0.001)

    def test_typography(self):
        with tempconfig({"verbosity": "ERROR"}):
            self.assertGreater(label("위상과 높이").width, 0)
            self.assertGreater(math("sin {{ theta : t }}").select("t").width, 0)
            graph = graph_labels(graph_axes())
            self.assertLess(graph.get_right()[0], 0.46 * config.frame_width)
            self.assertGreater(graph.get_bottom()[1], -2.6)

    def test_palette_on_background(self):
        bg = luminance(config.background_color.to_hex())
        for color in (INK, MUTED, PHASE, HEIGHT, AXIS):
            ratio = (luminance(color) + 0.05) / (bg + 0.05)
            self.assertGreaterEqual(ratio, 3 if color == AXIS else 4.5, color)


if __name__ == "__main__":
    unittest.main()
