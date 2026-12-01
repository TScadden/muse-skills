#!/usr/bin/env python3
"""Silhouette-match score between a reference image and a render.

Segments the subject in both images, normalizes both silhouettes to a
common canvas (bounding-box fit, aspect preserved, bottoms aligned),
and reports the Intersection-over-Union (IoU). 1.00 = identical
silhouette. Also writes an overlay PNG (reference = red, render =
cyan, overlap = white) for the QC sheet.

Segmentation modes:
  ref/render --mode alpha : subject = alpha channel > 0.5 (render PNGs)
  ref/render --mode dark  : subject = dark pixels on a light ground (drawings)
  ref/render --mode light : subject = bright pixels on a dark ground (lit renders)

Usage:
  python3 silhouette_score.py REF RENDER [--ref-mode dark] [--render-mode alpha]
                              [--out overlay.png] [--thresh 0.5]

Requires: numpy, Pillow, scipy. No Blender needed.
"""
import argparse
import numpy as np
from PIL import Image
from scipy import ndimage


def clean(mask):
    """Keep the largest connected component and fill its holes.

    Thresholding a textured subject fragments the mask (shadowed folds
    drop out, bright spots punch holes) and stray dark/bright clutter
    (a card edge, a UI frame) adds false subject. A silhouette is one
    filled outline: largest component + hole fill is the honest mask.
    """
    lab, n = ndimage.label(mask)
    if n == 0:
        return mask
    sizes = ndimage.sum_labels(mask, lab, range(1, n + 1))
    biggest = lab == (int(np.argmax(sizes)) + 1)
    return ndimage.binary_fill_holes(biggest)


def load_mask(path, mode, thresh):
    im = Image.open(path)
    if mode == "alpha":
        if im.mode != "RGBA":
            raise SystemExit(f"{path}: --mode alpha needs an RGBA image")
        a = np.asarray(im.split()[3], dtype=np.float32) / 255.0
        return clean(a > 0.5)
    g = np.asarray(im.convert("L"), dtype=np.float32) / 255.0
    if mode == "dark":
        return clean(g < (1.0 - thresh))
    if mode == "light":
        return clean(g > thresh)
    raise SystemExit(f"unknown mode {mode}")


def normalize(mask, size=512):
    ys, xs = np.nonzero(mask)
    if len(ys) == 0:
        raise SystemExit("empty silhouette (segmentation found no subject)")
    m = mask[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    h, w = m.shape
    scale = size / max(h, w)
    nh, nw = max(1, int(h * scale)), max(1, int(w * scale))
    small = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize((nw, nh), Image.BILINEAR)) > 127
    canvas = np.zeros((size, size), dtype=bool)
    y0 = size - nh              # bottoms aligned (subject stands on the ground line)
    x0 = (size - nw) // 2       # horizontally centered
    canvas[y0:y0 + nh, x0:x0 + nw] = small
    return canvas


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ref")
    ap.add_argument("render")
    ap.add_argument("--ref-mode", default="dark", choices=["alpha", "dark", "light"])
    ap.add_argument("--render-mode", default="alpha", choices=["alpha", "dark", "light"])
    ap.add_argument("--thresh", type=float, default=0.5)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    a = normalize(load_mask(args.ref, args.ref_mode, args.thresh))
    b = normalize(load_mask(args.render, args.render_mode, args.thresh))
    inter = np.logical_and(a, b).sum()
    union = np.logical_or(a, b).sum()
    iou = inter / union
    print(f"IoU: {iou:.3f}")
    print(f"ref-only: {np.logical_and(a, ~b).sum() / union:.3f}  render-only: {np.logical_and(b, ~a).sum() / union:.3f}")
    if args.out:
        ov = np.zeros((512, 512, 3), dtype=np.uint8)
        ov[a & ~b] = (255, 60, 40)
        ov[b & ~a] = (40, 200, 255)
        ov[a & b] = (245, 245, 245)
        Image.fromarray(ov).save(args.out)
        print("overlay:", args.out)


if __name__ == "__main__":
    main()
