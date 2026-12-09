"""Builds index.html: the hero's far ridge is a small time series (history + forecast with a widening band)."""
import math
import random
import sys
from pathlib import Path

HERE = Path(__file__).parent  # tools/: template.html lives next to this script
OUT = Path(sys.argv[1])

rng = random.Random(7)
STEP = 16
XS = list(range(-16, 1440 + 32, STEP))
SPLIT_X = 1008            # "today": history to the left, forecast to the right
BASE = 520                # baseline height of the ridge (y grows downwards)


def seasonal(x):
    return 34 * math.sin(x / 1440 * 2 * math.pi * 3.2 + 0.6) + 14 * math.sin(x / 1440 * 2 * math.pi * 7.5)


def trend(x):
    return -0.035 * x      # slowly rising ridge (negative = up)


walk = 0.0
hist, fc = [], []
for x in XS:
    if x <= SPLIT_X:
        walk = 0.82 * walk + rng.gauss(0, 7.5)
        hist.append((x, BASE + seasonal(x) + trend(x) + walk))
last_resid = hist[-1][1] - (BASE + seasonal(SPLIT_X) + trend(SPLIT_X))
for i, x in enumerate([x for x in XS if x >= SPLIT_X]):
    resid = last_resid * (0.82 ** i)           # AR(1) residual decays toward the mean
    fc.append((x, BASE + seasonal(x) + trend(x) + resid))


def width(x):
    return 6 + 0.11 * (x - SPLIT_X)            # uncertainty grows with the horizon


def path(points):
    return "M" + " L".join(f"{x:.0f},{y:.1f}" for x, y in points)


ridge = hist + fc[1:]
ridge_fill = path(ridge) + " L1472,900 L-16,900 Z"
upper = [(x, y - width(x)) for x, y in fc]
lower = [(x, y + width(x)) for x, y in reversed(fc)]
band = path(upper + lower) + " Z"

today_y = hist[-1][1]
html = (HERE / "template.html").read_text(encoding="utf-8")
for key, val in {
    "{{RIDGE_HIST}}": path(hist),
    "{{RIDGE_FC}}": path(fc),
    "{{RIDGE_FILL}}": ridge_fill,
    "{{BAND}}": band,
    "{{TODAY_X}}": str(SPLIT_X),
    "{{TODAY_Y}}": f"{today_y:.1f}",
    "{{TODAY_Y_TOP}}": f"{today_y - 70:.1f}",
}.items():
    assert key in html, key
    html = html.replace(key, val)
assert "{{" not in html
OUT.write_text(html, encoding="utf-8")
print(f"wrote {OUT} ({len(html):,} bytes); ridge y range {min(y for _, y in ridge):.0f}-{max(y for _, y in ridge):.0f}")
