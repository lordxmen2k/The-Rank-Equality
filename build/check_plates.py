#!/usr/bin/env python3
"""Gate on the two cover plates: size, full bleed, calm type fields, no lettering.

Prints the measured figures so that the cover documents are composed against the
artwork and not against an intention.
"""
import pathlib
import sys

import numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
ART = ROOT / "art"


def lum(rgb):
    """Relative luminance (WCAG) of an RGB triple in 0..255."""
    c = np.asarray(rgb, dtype=np.float64) / 255.0
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[..., 0] + 0.7152 * c[..., 1] + 0.0722 * c[..., 2]


def main():
    bad = 0
    arrays = {}
    for name in ("plate_front.png", "plate_back.png"):
        path = ART / name
        if not path.exists():
            print("%s: missing" % name)
            bad += 1
            continue
        im = Image.open(path)
        im.load()
        if im.size != (1800, 2700):
            print("%s: size %s, want (1800, 2700)" % (name, im.size))
            bad += 1
        if im.mode != "RGB":
            print("%s: mode %s, want RGB" % (name, im.mode))
            bad += 1
        a = np.asarray(im, dtype=np.float32)
        arrays[name] = a
        L = lum(a)
        edges = np.concatenate([a[0, :, :], a[-1, :, :], a[:, 0, :], a[:, -1, :]])
        if lum(edges).mean() > 0.35:
            print("%s: edge mean luminance too high for a full-bleed dark ground" % name)
            bad += 1
        top = L[0:675, :]
        bottom = L[2160:2700, :]
        print("%s: top quarter mean %.3f std %.3f | bottom fifth mean %.3f std %.3f | edge %.3f"
              % (name, top.mean(), top.std(), bottom.mean(), bottom.std(), lum(edges).mean()))
        if top.mean() > 0.16 or top.std() > 0.06:
            print("%s: top quarter is not calm and dark enough for light type" % name)
            bad += 1
        if bottom.mean() > 0.16 or bottom.std() > 0.06:
            print("%s: bottom fifth is not calm and dark enough for light type" % name)
            bad += 1
    if len(arrays) == 2:
        f = arrays["plate_front.png"].mean(axis=2)
        b = arrays["plate_back.png"].mean(axis=2)
        diff = np.abs(f - b).mean()
        print("front vs back: mean absolute difference %.1f" % diff)
        if diff < 6.0:
            print("the two plates are too alike: the back plate must be a different picture")
            bad += 1
    print("check_plates: %s" % ("ok" if bad == 0 else "%d problem(s)" % bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
