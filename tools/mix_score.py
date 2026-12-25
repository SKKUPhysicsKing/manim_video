"""Balance quiet instrumental WAVs under a narration WAV of the same total length.

Example: python tools/mix_score.py voice.wav part1.wav part2.wav -o mix.wav
Inputs are aligned, 48 kHz mono or stereo. Requires NumPy and SciPy.
"""
import argparse
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.ndimage import gaussian_filter1d, maximum_filter1d

SR = 48000
BLOCK = SR // 100     # gain control every 10 ms


def read(path):
    sr, pcm = wavfile.read(path)
    if sr != SR:
        raise ValueError(f"{path} must be 48 kHz")
    if pcm.ndim == 1:
        pcm = pcm[:, None]
    if pcm.shape[1] not in (1, 2):
        raise ValueError(f"{path} must be mono or stereo")
    if pcm.dtype.kind == "i":
        return pcm.astype("f") / np.float32(2**(pcm.dtype.itemsize*8-1))
    if pcm.dtype.kind == "f" and np.isfinite(pcm).all():
        return pcm.astype("f")
    raise ValueError("Expected signed PCM or floating point WAV")


def energy(audio):
    n = len(audio)
    pad = (-n) % BLOCK
    data = np.pad(audio, ((0, pad), (0, 0))) if pad else audio
    return np.mean(np.square(data.reshape(-1, BLOCK*data.shape[1])), axis=1)


def db(power):
    return 10*np.log10(np.maximum(power, 1e-12))


def active_level(v):
    e = energy(v)
    active = e > 10**(-42/10)
    if not active.any():
        raise ValueError("No audible narration")
    return float(db(e[active].mean()))


def score_gain(voice, score, gap=19):
    # Match the quieter classical passages by their typical louder notes.
    # Anticipate speech, hold across short pauses and tame exceptional peaks.
    e = energy(voice)
    playing = maximum_filter1d(e, size=43) > 10**(-38/10)
    duck = gaussian_filter1d(playing.astype(float), 12)
    music = energy(score)
    if music.max() < 1e-10:
        return np.zeros(len(voice), dtype="f")
    ref = db(np.percentile(music, 85))
    peak = db(maximum_filter1d(music, size=51))
    penalty = gaussian_filter1d(np.maximum(peak-ref-3, 0), 8)
    gains_db = np.minimum(active_level(voice)-gap-ref + 4*(1-duck) - penalty, 9)
    points = (np.arange(len(gains_db))+.5)*BLOCK
    return np.interp(np.arange(len(voice)), points, 10**(gains_db/20)).astype("f")


def mix(voice, pieces, gap=19):
    if not 12 <= gap <= 36:
        raise ValueError("Target speech margin must be between 12 and 36 dB")
    if sum(map(len, pieces)) != len(voice):
        raise ValueError("Music duration must match the narration, including pauses")
    bed = np.zeros((len(voice), 2), dtype="f")
    start = 0
    for i, part in enumerate(pieces):
        stop = start + len(part)
        section = voice[start:stop]
        if len(part) == 0:
            raise ValueError("Empty music segment")
        gain = score_gain(section, part, gap)
        attack = min(len(gain)//2, int(SR*(.6 if i == 0 else 1.6)))
        release = min(len(gain)//2, int(SR*(3 if i+1 == len(pieces) else 2.2)))
        if attack:
            gain[:attack] *= np.sin(np.linspace(0, np.pi/2, attack))**2
        if release:
            gain[-release:] *= np.cos(np.linspace(0, np.pi/2, release))**2
        bed[start:stop] = part * gain[:, None]
        start = stop
    # Measure both stems over exactly the same speech-active blocks.
    ve, me = energy(voice), energy(bed)
    mask = ve > 10**(-42/10)
    measured = float(db(ve[mask].mean()) - db(me[mask].mean()))
    if measured < gap:
        bed *= 10**((measured-gap)/20)
    mixdown = voice + bed
    norm = min(10**(1.6/20), .87 / max(float(np.max(np.abs(mixdown))), 1e-6))
    return mixdown * norm, bed * norm, norm


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("voice", type=Path)
    p.add_argument("pieces", nargs="+", type=Path)
    p.add_argument("-o", "--output", required=True, type=Path)
    p.add_argument("--gap", default=19, type=float, help="dB RMS over active speech")
    args = p.parse_args()
    if args.output.exists():
        p.error("Choose a new output path")
    voice = read(args.voice)
    audio, music, scale = mix(voice, [read(s) for s in args.pieces], args.gap)
    ve, me = energy(voice * scale), energy(music)
    active = ve > 10**(-42/10) * scale**2
    delta = db(ve[active].mean()) - db(me[active].mean())
    print(f"Speech over music {delta:.1f} dB RMS while speaking, "
          f"sample peak {db(np.max(np.abs(audio))**2):.1f} dBFS")
    wavfile.write(args.output, SR, np.round(audio * 32767).astype(np.int16))


if __name__ == "__main__":
    main()
