"""Learns exposure and white balance from edited photos and predicts them for the others.

Exposure: a small brightness rule. It starts from the general rule in start.json, is pulled towards the
photographer's earlier weddings, then towards this wedding, and is finally nudged by similar photos nearby in time.
White balance: only from this wedding. Light differs too much between venues for a general rule.
"""
import math

import numpy as np

MIN_THIS_WEDDING = 10       # fewer edited photos than this say too little about a wedding
MIN_EARLIER = 40
PULL = 10.0                 # how strongly a rule holds on to the one before it (measured on 20-50 photos per wedding)
SCENE_SECONDS = 600.0
EV_LIMIT = 3.0
MIN_MIRED = 3.0             # smaller white balance changes are not visible: leave the photo as it is


def features(photos):
    hi = np.array([p['highlights'] for p in photos])
    sub = np.array([p['subject'] for p in photos])
    return np.c_[np.ones(len(photos)), hi, sub, np.maximum(0, hi - sub - 3.5)]      # last one: backlight


def fit(A, y, prior=None, pull=0.0):
    """Robust fit (least absolute error, so a few artistic photos do not bend the rule), pulled towards `prior`."""
    mean, spread = A[:, 1:].mean(0), np.maximum(A[:, 1:].std(0), 0.3)
    Z = np.c_[np.ones(len(A)), (A[:, 1:] - mean) / spread]
    n = Z.shape[1]
    base = np.zeros(n) if prior is None else np.r_[prior[0] + prior[1:] @ mean, prior[1:] * spread]
    P = np.diag([pull * 0.2] + [pull] * (n - 1)) + 1e-6 * np.eye(n)
    b = np.linalg.solve(Z.T @ Z + P, Z.T @ y + P @ base)
    for _ in range(30):
        w = 1 / np.maximum(abs(Z @ b - y), 0.05)
        R = P * (1 + np.median(w))
        b = np.linalg.solve(Z.T @ (Z * w[:, None]) + R, Z.T @ (w * y) + R @ base)
    slope = b[1:] / spread
    return np.r_[b[0] - slope @ mean, slope]


def column(photos, name):
    return np.array([p[name] for p in photos], float)


def nearness(photos, learned):
    """1 = same moment, fading over about ten minutes."""
    return np.exp(-abs(column(photos, 'time')[:, None] - column(learned, 'time')[None]) / SCENE_SECONDS)


def exposure(photos, this_wedding, earlier, start):
    rule = np.array(start, float)
    if len(earlier) >= MIN_EARLIER:
        rule = fit(features(earlier), column(earlier, 'exposure'), rule, PULL)
    A = features(photos)
    if len(this_wedding) < MIN_THIS_WEDDING:
        return np.clip(A @ rule, -EV_LIMIT, EV_LIMIT)
    B, y = features(this_wedding), column(this_wedding, 'exposure')
    rule = fit(B, y, rule, PULL)
    left = y - B @ rule                                           # what the rule does not explain
    mean, spread = B[:, 1:3].mean(0), np.maximum(B[:, 1:3].std(0), 0.3)
    za, zb = (A[:, 1:3] - mean) / spread, (B[:, 1:3] - mean) / spread
    G = nearness(photos, this_wedding) * np.exp(-((za[:, None] - zb[None]) ** 2).sum(2))
    return np.clip(A @ rule + (G @ left) / (G.sum(1) + 1), -EV_LIMIT, EV_LIMIT)


def white_balance(photos, this_wedding):
    """Per photo (kelvin, tint), or None = keep the camera's white balance."""
    out = [None] * len(photos)
    known = [p for p in this_wedding if p.get('kelvin') and p.get('cast') and (p['as_shot'] or p.get('user_kelvin'))]
    idx = [i for i, p in enumerate(photos) if p.get('kelvin') and p.get('cast')]
    if len(known) < MIN_THIS_WEDDING or not idx or all(p['as_shot'] for p in known):
        return out
    ask = [photos[i] for i in idx]
    # the correction in mired: the same step looks equally strong in warm and in cold light
    step = np.array([0.0 if p['as_shot'] else 1e6 / p['user_kelvin'] - 1e6 / p['kelvin'] for p in known])
    changed = np.array([not p['as_shot'] for p in known], float)
    tint = column(known, 'user_tint')
    ca, cb = (np.array([p['cast'] for p in v]) for v in (ask, known))
    ka, kb = 1e6 / column(ask, 'kelvin'), 1e6 / column(known, 'kelvin')
    G = (nearness(ask, known) * np.exp(-((ca[:, None] - cb[None]) ** 2).sum(2) / 50)
         * np.exp(-(ka[:, None] - kb[None]) ** 2 / 800))
    d = (G @ step) / (G.sum(1) + 0.3)
    for row, i in enumerate(idx):
        weight = G[row] * changed
        if abs(d[row]) >= MIN_MIRED and weight.sum() > 0:
            k = 1e6 / (ka[row] + d[row])
            out[i] = (int(round(min(max(k, 2000), 50000) / 10) * 10), int(round(float(weight @ tint / weight.sum()))))
    return out


def split(photos, learned):
    """Learned photos of this wedding / of earlier ones. Same wedding = same folder, or taken within 3 hours of the selection."""
    folders = {p['folder'] for p in photos}
    first = min(p['time'] for p in photos) - 3 * 3600
    last = max(p['time'] for p in photos) + 3 * 3600
    this, earlier = [], []
    for p in learned:
        (this if p['folder'] in folders or first <= p['time'] <= last else earlier).append(p)
    return this, earlier


def groups(photos, n=5):
    """n groups made of neighbouring photos, so that one burst is never both learned from and tested on."""
    order = np.argsort(column(photos, 'time'), kind='stable')
    g = np.zeros(len(photos), int)
    g[order] = np.arange(len(photos)) * n * 2 // len(photos) % n
    return g


def check(this_wedding, earlier, start):
    """Honest error: hide a fifth of the learned photos, predict them, compare. (before, after) in EV, or None."""
    if len(this_wedding) < 2 * MIN_THIS_WEDDING:
        return None
    y, g = column(this_wedding, 'exposure'), groups(this_wedding)
    before, after = np.zeros(len(y)), np.zeros(len(y))
    for k in range(5):
        hidden = [p for p, q in zip(this_wedding, g) if q == k]
        rest = [p for p, q in zip(this_wedding, g) if q != k]
        before[g == k] = exposure(hidden, [], earlier, start)
        after[g == k] = exposure(hidden, rest, earlier, start)
    return float(np.mean(abs(before - y))), float(np.mean(abs(after - y)))


def valid(m):
    return bool(m) and all(math.isfinite(m[k]) for k in ('highlights', 'subject', 'time'))
