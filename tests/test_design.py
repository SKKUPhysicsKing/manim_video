"""Keep the two contrast themes usable without a hue cue."""
import unittest
from manim import config
from style import NIGHT, PAPER, PHASE, HEIGHT


def channel(color):
    def linear(v):
        return v/12.92 if v <= 0.04045 else ((v+0.055)/1.055)**2.4
    return [linear(int(color[i:i+2], 16)/255) for i in (1, 3, 5)]


def contrast(a, b):
    def lum(c):
        return sum(w*x for w, x in zip((.2126, .7152, .0722), channel(c)))
    lo, hi = sorted([lum(a), lum(b)])
    return (hi+.05)/(lo+.05)


class DesignTests(unittest.TestCase):
    def test_default_matches_config(self):
        self.assertEqual(config.background_color.to_hex().upper(), NIGHT.ground)
        self.assertEqual((PHASE, HEIGHT), (NIGHT.muted, NIGHT.ink))

    def test_neutral_and_ordered(self):
        for p in NIGHT, PAPER:
            roles = [p.ground, p.grid, p.axis, p.muted, p.ink]
            for role in roles:
                self.assertEqual(len(set(channel(role))), 1)
            ratios = [contrast(p.ground, role) for role in roles]
            self.assertEqual(ratios, sorted(set(ratios)))

    def test_contrast_on_both_backgrounds(self):
        for p in NIGHT, PAPER:
            for value in [p.ink, p.muted, p.accent]:
                self.assertGreaterEqual(contrast(p.ground, value), 4.5)
            self.assertGreaterEqual(contrast(p.ground, p.axis), 3.0)
