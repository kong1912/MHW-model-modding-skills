# SPDX-License-Identifier: GPL-3.0-only
# The blink maths follow ShapeKeySystem-World 1.1.3 (moon135246, GPL-3.0), so this file is GPL-3.0, not MIT like the rest of the repository.
"""The game's blink, as the ShapeKeySystem-World 1.1.3 plugin sees it. Plain numbers, no Blender.

Game files needed (chunk_combined): pl/common/face_mot/pl_face.lmt, common/face_edit/face_edit_female.fcp,
common/face_edit/face_edit_mot_trans_ctrl.fmtc.
lid height in game = rest + scale[eye shape] * (motion - rest) + offset[eye shape]
plugin close signal = 1 - (upper - lower) / 1.30 (left) or 1.27 (right), then the Blink strength slider.
"""
import struct
import numpy as np
import lmtpy

LIDS = (321, 325, 334, 338)            # upper/lower left, upper/lower right
ROWS = (76, 88, 115, 127)              # the same lids in face_edit_female.fcp
CHEEKS = (363, 368)
REF_EYE = 4                            # female eye shape the plugin converts to when it can
OPEN = (1.30, 1.27)
IDLE = (10, 11, 12, 15, 16, 17, 51, 70, 100, 199)   # long looping faces in pl_face.lmt


def ramp(v, a, b):
    return np.clip((v - a) / (b - a), 0, 1)


def strength(v, percent):
    """Blink strength slider: blinkResponse() in the plugin."""
    g = percent / 100
    return v * g if percent <= 100 else np.where(v <= .2, v, np.minimum(1, .2 + (v - .2) * g))


class Game:
    def __init__(self, lmt, fcp, fmtc):
        self.lmt = lmtpy.LMT(open(lmt, 'rb').read())
        self.fcp = open(fcp, 'rb').read()
        self.fmtc = np.frombuffer(open(fmtc, 'rb').read()[12:], '<f4').reshape(-1, 4)
        self.rest = np.array([self._key(j, 0) for j in range(4)])
        # Same self-checks the plugin does on these tables.
        assert np.allclose(self.rest, [.356329, -.808655] * 2, atol=1e-4), 'fcp layout'
        assert all(abs(self.scale(j, REF_EYE) - 1.2) < 1e-4 for j in range(4)), 'fmtc layout'

    def _key(self, j, k):
        off = struct.unpack_from('<Q', self.fcp, 24 + 32 * ROWS[j])[0]
        return struct.unpack_from('<f', self.fcp, off + 12 * k + 4)[0]

    def scale(self, j, eye):
        return float(self.fmtc[200 * (1 + j % 2) + 100 + eye - 1, 1])

    def offset(self, j, eye):
        return self._key(j, 200 + eye) - self.rest[j]

    def motion(self, entry):
        en = self.lmt.entry(entry)
        tr = {t['bone']: t['keys'] for t in en['tracks'] if t['usage'] == 1 and t['bone'] in LIDS + CHEEKS}
        n = en['frames']
        y = lambda b: np.array([lmtpy.sample(tr[b], f)[1] for f in range(n)])
        return np.array([y(b) for b in LIDS]), np.array([y(b) if b in tr else np.zeros(n) for b in CHEEKS])

    def lids(self, raw, eye):
        return np.array([self.rest[j] + self.scale(j, eye) * (raw[j] - self.rest[j]) + self.offset(j, eye) for j in range(4)])


def close_signal(lids):
    return np.stack([np.clip(1 - (lids[2 * s] - lids[2 * s + 1]) / OPEN[s], 0, 1) for s in (0, 1)])


def eye_keys(lids, cheeks, percent):
    """Weights of the MMD eyelid keys the plugin sends, per frame."""
    b = strength(close_signal(lids), percent)
    gap = np.stack([lids[0] - lids[1], lids[2] - lids[3]])
    calm = (gap >= .96).all(0)                       # frames the plugin accepts as a neutral face
    mid = lambda a: a - np.median(a[calm] if calm.any() else a[:1])
    squint = np.stack([np.minimum(b[s] / .25, ramp(mid(lids[2 * s + 1]), .025, .23) * (1 - b[s])) for s in (0, 1)]).mean(0)
    wide = np.stack([ramp(mid(lids[2 * s]) - mid(lids[2 * s + 1]), .085, .52) for s in (0, 1)]).mean(0)
    cheek = np.stack([ramp(mid(cheeks[s]), .025, .27) for s in (0, 1)]).mean(0)
    rest = 1 - b.mean(0)
    return {'ウィンク２': b[0], 'ｳｨﾝｸ２右': b[1], 'じと目': squint * rest, '下瞼上げ': cheek * rest, 'びっくり': wide}


def blinks(game, raw):
    """Short closings, found on the reference eye shape. -> [(first frame, last frame)]"""
    v = close_signal(game.lids(raw, REF_EYE)).max(0)
    on = np.r_[False, v > .6, False].astype(int)
    a, z = np.where(np.diff(on) == 1)[0], np.where(np.diff(on) == -1)[0]
    return [(max(0, i - 3), min(len(v), j + 3)) for i, j in zip(a, z) if j - i < 40]


def blink_peaks(game, eye, entries=IDLE):
    """How far each idle blink closes at 100% for one hunter eye shape (weaker of the two eyes)."""
    out = []
    for e in entries:
        raw, _ = game.motion(e)
        v = close_signal(game.lids(raw, eye))
        out += [v[:, i:j].max(1).min() for i, j in blinks(game, raw)]
    return np.array(out)


def percent_for(peak, goal=1.0):
    return 100 if peak >= goal else 451 if peak <= .2 + (goal - .2) / 4.5 else int(np.ceil((goal - .2) / (peak - .2) * 100))
