"""Recolour a flat matplotlib PNG from the blog house palette to the CSAIL talk palette.
Each pixel is treated as a blend of white and one palette colour; the blend weight is kept and the colour swapped."""
import sys
import numpy as np
from PIL import Image

PAIRS = {  # source -> target
    "#2f8f84": "#444444", "#6cbfb4": "#898d8d", "#b9e1db": "#e2e2e2", "#1d5f57": "#222222",
    "#d4614a": "#ba4600", "#ee9479": "#d98a55", "#f6c9ba": "#f2d7c4",
    "#d9d1c7": "#c4c6c6", "#7ea9dc": "#5e6a71", "#b49fd8": "#a9abab", "#e2b45c": "#f0b323",
}
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)
src = np.stack([hx(s) for s in PAIRS]); dst = np.stack([hx(t) for t in PAIRS.values()])
W = np.array([255.0, 255.0, 255.0])

def recolor(inp, out, tol=14.0):
    im = Image.open(inp).convert("RGB")
    p = np.asarray(im, float).reshape(-1, 3)
    d = W - src                                   # (k,3)
    a = np.clip(((W - p) @ d.T) / (d * d).sum(1), 0, 1)   # (n,k)
    fit = W[None, None, :] - a[..., None] * d[None]       # (n,k,3)
    res = np.linalg.norm(fit - p[:, None, :], axis=2)     # (n,k)
    k = res.argmin(1); r = res[np.arange(len(p)), k]; ak = a[np.arange(len(p)), k]
    m = (r < tol) & (ak > 0.04)
    q = p.copy()
    q[m] = W - ak[m, None] * (W - dst[k[m]])
    Image.fromarray(q.reshape(im.size[1], im.size[0], 3).round().astype(np.uint8)).save(out)
    print(out, f"{m.mean():.1%} pixels recoloured")

if __name__ == "__main__":
    recolor(sys.argv[1], sys.argv[2])
