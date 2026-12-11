"""Mask inscriptions on Karen's images before publication (Karen, 11 Dec 2026):
« ne jamais laisser apparaître les mentions, inscriptions ou codes techniques visibles sur les visuels (notamment les
mentions CapCut ou les codes). Il faut les supprimer ou les masquer proprement avant toute publication. »

The original files are never changed: the masks in content/masks.json are applied in memory when a slide or a reel is
rendered (studio.original). Each mask is a box in the original file's pixels; inside it, the pixels brighter than their
surroundings (the lettering) are detected and filled from the neighbouring pixels along the texture: "horizontal" for flat
ceilings and edges, "vertical" for vertical grain, slats and glass mullions. The fill is then softened inside the mask only.
Method "coons" replaces the whole box (a sign on a plain wall, letters and halo together) by the smooth surface that joins
its four edges (a Coons patch); a side on the image border is drawn straight between its neighbours.
"""
import json
import pathlib

import numpy as np

MASKS = pathlib.Path(__file__).resolve().parent.parent / "content/masks.json"


def masks():
    return json.loads(MASKS.read_text()) if MASKS.exists() else {}


def _text_mask(rgb, box, thr, grow, k=41, polarity="bright"):
    """Lettering = pixels brighter (or darker, polarity "dark") than the local background by more than thr."""
    import cv2                       # pip install opencv-python-headless (only needed when an image has masks)
    x0, y0, x1, y1 = box
    g = cv2.cvtColor(np.ascontiguousarray(rgb[y0:y1, x0:x1]), cv2.COLOR_RGB2GRAY)
    bg = cv2.medianBlur(g, k)
    d = g.astype(np.int16) - bg.astype(np.int16)
    m = ((-d if polarity == "dark" else d) > thr).astype(np.uint8) * 255
    m = cv2.dilate(m, np.ones((2 * grow + 1, 2 * grow + 1), np.uint8))
    full = np.zeros(rgb.shape[:2], np.uint8)
    full[y0:y1, x0:x1] = m
    return full


def _fill_columns(rgb, mask, x0, x1):
    """Fill each masked run of a column by linear interpolation between the pixels just above and below it."""
    out = rgb.copy()
    for x in range(x0, x1):
        ys = np.where(mask[:, x] > 0)[0]
        if not len(ys):
            continue
        cuts = np.where(np.diff(ys) > 1)[0]
        for a, b in zip(np.r_[ys[0], ys[cuts + 1]], np.r_[ys[cuts], ys[-1]]):
            top = out[max(a - 3, 0):a, x].astype(float)
            bot = out[b + 1:b + 4, x].astype(float)
            top, bot = (top if len(top) else bot), (bot if len(bot) else top)   # run touching the image edge
            top, bot = top.mean(0), bot.mean(0)
            n = b - a + 1
            t = (np.arange(1, n + 1) / (n + 1))[:, None]
            out[a:b + 1, x] = np.clip(top * (1 - t) + bot * t, 0, 255)
    return out


def _coons(rgb, box):
    """Smooth surface through the four edges of the box, read on a lightly blurred copy so the wall's grain leaves no streaks."""
    import cv2
    x0, y0, x1, y1 = box
    h, w = rgb.shape[:2]
    src = cv2.GaussianBlur(rgb, (0, 0), 2).astype(np.float32)
    side = lambda a: cv2.GaussianBlur(np.ascontiguousarray(a[:, None]), (1, 0), sigmaX=0.1, sigmaY=8)[:, 0]   # along the edge
    has = dict(t=y0 >= 3, b=y1 + 3 <= h, l=x0 >= 3, r=x1 + 3 <= w)
    T = side(src[y0 - 3:y0, x0:x1].mean(0)) if has["t"] else None
    B = side(src[y1:y1 + 3, x0:x1].mean(0)) if has["b"] else None
    L = side(src[y0:y1, x0 - 3:x0].mean(1)) if has["l"] else None
    R = side(src[y0:y1, x1:x1 + 3].mean(1)) if has["r"] else None
    u = ((np.arange(x1 - x0) + 0.5) / (x1 - x0))[None, :, None]
    v = ((np.arange(y1 - y0) + 0.5) / (y1 - y0))[:, None, None]
    # a side on the image border is replaced by the straight line between its two neighbouring sides
    if not has["l"]:
        L = (1 - v[:, 0]) * T[0] + v[:, 0] * B[0]
    if not has["r"]:
        R = (1 - v[:, 0]) * T[-1] + v[:, 0] * B[-1]
    if not has["t"]:
        T = (1 - u[0]) * L[0] + u[0] * R[0]
    if not has["b"]:
        B = (1 - u[0]) * L[-1] + u[0] * R[-1]
    tl, tr, bl, br = (T[0] + L[0]) / 2, (T[-1] + R[0]) / 2, (B[0] + L[-1]) / 2, (B[-1] + R[-1]) / 2
    patch = ((1 - v) * T[None] + v * B[None] + (1 - u) * L[:, None] + u * R[:, None]
             - ((1 - u) * (1 - v) * tl + u * (1 - v) * tr + (1 - u) * v * bl + u * v * br))
    out = rgb.copy()
    out[y0:y1, x0:x1] = np.clip(patch, 0, 255).round().astype(np.uint8)
    return out


def clean(im, specs):
    """PIL RGB image + list of masks → cleaned PIL image (the input is not modified)."""
    import cv2
    from PIL import Image
    rgb = np.asarray(im.convert("RGB")).copy()
    for s in specs:
        x0, y0, x1, y1 = s["box"]
        method = s.get("method", "vertical")
        if method == "coons":
            m = np.zeros(rgb.shape[:2], np.uint8)
            m[y0:y1, x0:x1] = 255
            out = _coons(rgb, s["box"])
        else:
            m = _text_mask(rgb, s["box"], s.get("thr", 10), s.get("grow", 3), s.get("k", 41), s.get("polarity", "bright"))
            if method == "horizontal":
                out = _fill_columns(np.ascontiguousarray(rgb.transpose(1, 0, 2)), np.ascontiguousarray(m.T), y0, y1)
                out = np.ascontiguousarray(out.transpose(1, 0, 2))
            else:
                out = _fill_columns(rgb, m, x0, x1)
        blur = cv2.GaussianBlur(out, (0, 0), 1.6)
        w = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 1.2)
        w[:y0], w[y1:], w[:, :x0], w[:, x1:] = 0, 0, 0, 0
        w = w[..., None]
        rgb = (out * (1 - w) + blur * w).round().astype(np.uint8)
    return Image.fromarray(rgb)
