"""Create a transparent single-colour BIOS logo for a theme. usage: make_logo.py NAME "#dark" """
import sys, numpy as np
from PIL import Image
name, dark = sys.argv[1], sys.argv[2].lstrip("#")
rgb = [int(dark[i:i+2], 16) for i in (0, 2, 4)]
a = np.asarray(Image.open("brand/logo_full.jpg").convert("L")).astype(float)
lo, hi = np.percentile(a, 1), np.percentile(a, 45)
t = np.clip((a - lo) / (hi - lo), 0, 1)
t[int(.70*900):int(.82*900), :] = 1
alpha = ((1 - t) * 255).astype("uint8")
ink = np.dstack([np.full(t.shape, c, "uint8") for c in rgb] + [alpha])
Image.fromarray(ink, "RGBA").crop((90, 150, 810, 640)).save(f"brand/logo_{name}.png")
