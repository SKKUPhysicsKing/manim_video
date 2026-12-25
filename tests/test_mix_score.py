import unittest
import numpy as np
from tools.mix_score import SR, mix, score_gain, energy, db


class MixScoreTests(unittest.TestCase):
    def setUp(self):
        self.voice = np.zeros((4 * SR, 1), dtype="f")
        self.voice[SR:3 * SR] = .1
        self.score = np.full((4 * SR, 2), .45, dtype="f")

    def test_margin_peak_and_length(self):
        for score in (self.score, self.score[:, :1]):
            output, background, scale = mix(self.voice, [score], gap=19)
            self.assertEqual(output.shape, (len(self.voice), 2))
            self.assertLessEqual(np.abs(output).max(), .871)
            v, m = energy(self.voice * scale), energy(background)
            active = v > 1e-5
            self.assertGreaterEqual(db(v[active].mean()) - db(m[active].mean()), 18.99)
            self.assertEqual(background[0, 0], 0)
            self.assertLess(abs(background[-1, 0]), 1e-6)

    def test_duck_anticipates_speech_and_holds_during_breath(self):
        self.voice[2 * SR:2 * SR + SR // 10] = 0
        gain = score_gain(self.voice, self.score)
        self.assertLess(gain[SR - SR // 10], gain[0])
        self.assertAlmostEqual(gain[2 * SR], gain[2 * SR + SR // 20], places=4)
        self.assertGreater(gain[-1], gain[2 * SR])

    def test_silence_and_misalignment(self):
        out, bed, scale = mix(self.voice, [self.score * 0])
        self.assertFalse(np.any(bed))
        np.testing.assert_allclose(out[:, :1], self.voice * scale)
        with self.assertRaises(ValueError):
            mix(self.voice, [self.score[1:]])
