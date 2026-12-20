#!/usr/bin/env python3
"""Gate on the contrast of the cover type against the plates.

The type colours of the covers are ivory (243, 236, 218) for the title and the
credits and a warm pale (232, 214, 190) for secondary lines.  The scrim drawn in
LaTeX can only darken the ground further, so the measurement on the plates alone
is the worst case.
"""
import pathlib
import sys

import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
ART = ROOT / "art"
IVORY = (243, 236, 218)
WARM = (232, 214, 190)


def lum(rgb):
    c = np.asarray(rgb, dtype=np.float64) / 255.0
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


def ratio(l1, l2):
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def main():
    bad = 0
    for name in ("plate_front.png", "plate_back.png"):
        path = ART / name
        if not path.exists():
            print("%s: missing" % name)
            bad += 1
            continue
        a = np.asarray(Image.open(path), dtype=np.float32)
        L = lum(a)
        # The two covers do not carry type in the same fields.  The front sets
        # its title in the top quarter and its credits in the bottom fifth; the
        # back sets a blurb from the top down to y = 800 (above its first band)
        # and the same credits at the foot.  The slate-blue strip of the front
        # (y = 760..1040) has no counterpart on the back, whose top band is
        # bone/ivory and carries no type; it is checked on the front alone.
        fields = [
            ("title field (top quarter)", 0, 675, IVORY, 4.5),
            ("credit field (bottom fifth)", 2160, 2700, WARM, 4.5),
        ]
        if name == "plate_front.png":
            fields.append(("slate-blue strip", 760, 1040, IVORY, 3.0))
        else:
            fields.append(("blurb field (top to first band)", 0, 800, IVORY, 4.5))
        for label, y0, y1, colour, need in fields:
            band = L[y0:y1, :]
            p95 = float(np.percentile(band, 95))
            r = ratio(float(lum(colour)), p95)
            print("%s / %s: 95th-percentile luminance %.4f, contrast %.2f:1 (need %.1f)"
                  % (name, label, p95, r, need))
            if r < need:
                print("  -> contrast too low")
                bad += 1
    print("check_contrast: %s" % ("ok" if bad == 0 else "%d problem(s)" % bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
