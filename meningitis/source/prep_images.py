#!/usr/bin/env python3
"""Crop the pictures in assets/ to the frames the deck uses (frames.json, written by build.js).

assets/img1..img5 (.jpg/.jpeg/.png/.webp):
  img1  Meningitis is not a new disease        img4  Kernig and Brudzinski signs
  img2  Social media trend                      img5  Lumbar puncture
  img3  Six baby signs (3 x 2 grid) -> split into baby-1..baby-6
Output goes to .prep/, which build.js reads.
"""
import json
import os
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS, PREP = os.path.join(HERE, "assets"), os.path.join(HERE, ".prep")
PPI = 220  # cap on output pixels per inch of frame
FOCUS = {"img2.jpg": (0.5, 0.42), "img5.jpg": (0.5, 0.5)}  # (x, y) of the crop window, 0..1

frames = json.load(open(os.path.join(HERE, "frames.json")))
os.makedirs(PREP, exist_ok=True)


def find(stem):
    for ext in ("jpg", "jpeg", "png", "webp", "JPG", "PNG"):
        p = os.path.join(ASSETS, f"{stem}.{ext}")
        if os.path.exists(p):
            return p
    return None


def crop_to(im, aspect, fx=0.5, fy=0.5):
    w, h = im.size
    if w / h > aspect:
        nw = round(h * aspect)
        x0 = round((w - nw) * fx)
        return im.crop((x0, 0, x0 + nw, h))
    nh = round(w / aspect)
    y0 = round((h - nh) * fy)
    return im.crop((0, y0, w, y0 + nh))


def save(im, name):
    fw, fh = frames[name]["w"], frames[name]["h"]
    im = crop_to(im.convert("RGB"), fw / fh, *FOCUS.get(name, (0.5, 0.5)))
    maxw = round(fw * PPI)
    if im.width > maxw:
        im = im.resize((maxw, round(maxw * im.height / im.width)), Image.LANCZOS)
    im.save(os.path.join(PREP, name), quality=90)
    print(f"  {name}: {im.width}x{im.height}")


def runs(profile, thresh, min_len):
    out, start = [], None
    for i, v in enumerate(profile + [0]):
        if v > thresh and start is None:
            start = i
        elif v <= thresh and start is not None:
            if i - start >= min_len:
                out.append((start, i))
            start = None
    return out


def split_grid(im, cols=3, rows=2):
    """Find the panels of a grid drawn on a white page; fall back to an even split."""
    g = im.convert("L")
    w, h = g.size
    px = g.load()
    col = [sum(px[x, y] < 245 for y in range(0, h, 2)) / (h / 2) for x in range(w)]
    row = [sum(px[x, y] < 245 for x in range(0, w, 2)) / (w / 2) for y in range(h)]
    cr, rr = runs(col, 0.25, w // 10), runs(row, 0.25, h // 10)
    if len(cr) != cols or len(rr) != rows:
        print(f"  grid detection found {len(cr)} x {len(rr)}; using an even split")
        cr = [(round(i * w / cols), round((i + 1) * w / cols)) for i in range(cols)]
        rr = [(round(j * h / rows), round((j + 1) * h / rows)) for j in range(rows)]
    boxes = []
    for (y0, y1) in rr:
        for (x0, x1) in cr:
            ix, iy = round((x1 - x0) * 0.035), round((y1 - y0) * 0.035)  # drop the rounded border
            boxes.append((x0 + ix, y0 + iy, x1 - ix, y1 - iy))
    return boxes


def main():
    done = 0
    for stem in ("img1", "img2", "img4", "img5"):
        p = find(stem)
        if p:
            save(Image.open(p), f"{stem}.jpg")
            done += 1
    p = find("img3")
    if p:
        im = Image.open(p).convert("RGB")
        for i, box in enumerate(split_grid(im), 1):
            save(im.crop(box), f"baby-{i}.jpg")
        done += 1
    print(f"prepared {done} of 5 source images")
    return 0


if __name__ == "__main__":
    sys.exit(main())
