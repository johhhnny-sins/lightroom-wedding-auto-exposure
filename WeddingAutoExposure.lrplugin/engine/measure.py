"""Measures a RAW file: how bright it is, what colour the light has, when it was taken. Reads only."""
import calendar
import json
import math
import os
import time
from concurrent.futures import ProcessPoolExecutor

CACHE_VERSION = 1


def log2(x):
    return math.log2(max(float(x), 1e-5))


def exif(path):
    """Capture time in seconds (camera clock) and whether the flash fired."""
    import exifread
    taken, flash = os.path.getmtime(path), 0
    try:
        with open(path, 'rb') as f:
            tags = exifread.process_file(f, details=False)
        if 'EXIF DateTimeOriginal' in tags:
            taken = calendar.timegm(time.strptime(str(tags['EXIF DateTimeOriginal']), '%Y:%m:%d %H:%M:%S'))
        if 'EXIF Flash' in tags:
            flash = int(tags['EXIF Flash'].values[0]) & 1
    except Exception:
        pass                      # no readable EXIF: the file time is good enough for grouping
    return taken, flash


def kelvin(neutral_xyz):
    """Approximate colour temperature and tint of a white point. Only differences are used, so a constant error cancels out."""
    import numpy as np
    X, Y, Z = neutral_xyz
    d = X + 15 * Y + 3 * Z
    u, v = 4 * X / d, 6 * Y / d
    T = 1e6 / np.arange(20, 501, 0.5)
    x = np.where(T < 4000, -.2661239e9 / T**3 - .2343589e6 / T**2 + .8776956e3 / T + .17991,
                 -3.0258469e9 / T**3 + 2.1070379e6 / T**2 + .2226347e3 / T + .24039)
    y = np.where(T < 2222, -1.1063814 * x**3 - 1.3481102 * x**2 + 2.18555832 * x - .20219683,
                 np.where(T < 4000, -.9549476 * x**3 - 1.37418593 * x**2 + 2.09137015 * x - .16748867,
                          3.081758 * x**3 - 5.8733867 * x**2 + 3.75112997 * x - .37001483))
    q = -2 * x + 12 * y + 3
    dist = np.hypot(4 * x / q - u, 6 * y / q - v)
    i = dist.argmin()
    return float(T[i]), float(-3000 * dist[i] * np.sign(v - 6 * y[i] / q[i]))


def colour_cast(rgb, cam_to_xyz):
    """Mean Lab a*, b* of the mid tones with the camera's own white balance: how green/magenta and blue/yellow the photo looks.
    Taken from the RAW data, not from the embedded preview: in a DNG the preview already contains the edit."""
    import numpy as np
    xyz = rgb.reshape(-1, 3) @ cam_to_xyz.T
    xyz = xyz / max(float(np.percentile(xyz[:, 1], 98)), 1e-6)
    f = np.where(xyz > 0.008856, np.cbrt(np.maximum(xyz, 0)), 7.787 * xyz + 16 / 116)
    L, a, b = 116 * f[:, 1] - 16, 500 * (f[:, 0] - f[:, 1]), 200 * (f[:, 1] - f[:, 2])
    m = (L > 25) & (L < 85)
    if m.sum() < 100:
        return 0.0, 0.0
    return float(a[m].mean()), float(b[m].mean())


def measure(path):
    import numpy as np
    import rawpy
    with rawpy.imread(path) as r:
        raw = r.raw_image_visible
        linear = raw.ndim == 3 and raw.shape[2] >= 3              # DNG after AI Denoise or lossy compression: full RGB per pixel
        if not linear and (raw.ndim != 2 or r.raw_pattern is None or r.raw_pattern.shape != (2, 2)):
            raise ValueError('sensor layout not supported')
        names = r.color_desc.decode('ascii', 'ignore')
        black = r.black_level_per_channel
        white = r.camera_white_level_per_channel
        white = list(white) if white is not None and max(white) > 0 else [r.white_level] * 4
        gains = [g if g > 0 else 0 for g in r.camera_whitebalance]
        matrix = np.array(r.rgb_xyz_matrix, float)[:3, :3]
        h, w = raw.shape[0] // 4 * 4, raw.shape[1] // 4 * 4
        planes, gain = {}, {}
        if linear:
            where = [(c, raw[:h:2, :w:2, c]) for c in range(3)]
        else:
            where = [(int(r.raw_pattern[i][j]), raw[i:h:4, j:w:4]) for i in (0, 1) for j in (0, 1)]
        for c, p in where:                                        # every second pixel of a colour: plenty for statistics
            p = np.clip((p.astype(np.float32) - black[c]) / float(white[c] - black[c]), 0, 1)
            planes.setdefault(names[c], []).append(p)
            gain[names[c]] = gains[c] or gain.get(names[c], 1)
    rgb = np.stack([sum(planes[k]) / len(planes[k]) for k in 'RGB'], -1)
    clipped = rgb.max(-1) >= 0.999
    g = np.array([gain[k] for k in 'RGB'], float)
    g /= g[1]
    bal = rgb * g
    luma = bal @ np.array([0.2126, 0.7152, 0.0722])
    hh, ww = luma.shape
    centre = luma[hh // 4:hh * 3 // 4, ww // 4:ww * 3 // 4]
    peak = bal.max(-1)[~clipped] if 0 < clipped.sum() < clipped.size else bal.max(-1).ravel()
    out = {
        'highlights': log2(np.percentile(peak, 99.9)),
        'subject': log2(np.percentile(centre, 90)),
        'middle': log2(np.percentile(centre, 50)),
        'shadows': log2(np.percentile(luma, 10)),
        'clipped': float(clipped.mean()),
        'cast': None, 'kelvin': None, 'tint': None,
    }
    if abs(np.linalg.det(matrix)) > 1e-9:                        # libraw knows this camera's colours
        to_xyz = np.linalg.inv(matrix)
        neutral = to_xyz @ (1 / g)
        out['kelvin'], out['tint'] = kelvin(neutral / neutral[1])
        # after white balance the grey of the photo must land on neutral: scale the matrix so that (1,1,1) is white
        rows = matrix @ np.array([1.0, 1.0, 1.0])
        out['cast'] = colour_cast(bal[::4, ::4], np.linalg.inv(matrix / rows[:, None]))
    out['time'], out['flash'] = exif(path)
    return out


def _job(path):
    try:
        return measure(path), ''
    except Exception as ex:
        return None, str(ex)


def key(path):
    s = os.stat(path)
    return '%s|%d|%d' % (os.path.basename(path).lower(), s.st_size, int(s.st_mtime))


def _low_priority():
    if os.name == 'nt':
        import ctypes
        k = ctypes.windll.kernel32
        k.SetPriorityClass(k.GetCurrentProcess(), 0x00004000)    # below normal: Lightroom stays usable
    else:
        os.nice(10)


def measure_all(paths, cache_file, progress=None, workers=None):
    """{path: measurement or None}. Results are kept in cache_file, so a photo is read only once."""
    try:
        with open(cache_file, encoding='utf-8') as f:
            data = json.load(f)
        cache = data['photos'] if data.get('version') == CACHE_VERSION else {}
    except (OSError, ValueError, KeyError):
        cache = {}
    keys = {p: key(p) for p in paths if os.path.exists(p)}
    missing = [p for p in keys if keys[p] not in cache]

    def save():
        write_json(cache_file, {'version': CACHE_VERSION, 'photos': cache})

    if missing:
        workers = workers or max(1, min(4, (os.cpu_count() or 2) - 1))
        with ProcessPoolExecutor(workers, initializer=_low_priority) as pool:
            try:
                for i, (p, (m, _)) in enumerate(zip(missing, pool.map(_job, missing, chunksize=2)), 1):
                    if m:
                        cache[keys[p]] = m
                    if progress:
                        progress(i, len(missing))
                    if i % 200 == 0:
                        save()
            finally:
                save()
                pool.shutdown(cancel_futures=True)
    return {p: cache.get(keys.get(p)) for p in paths}


def write_json(path, obj):
    """Write to a temporary file first: a power cut never leaves half a file."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path + '.tmp', 'w', encoding='utf-8') as f:
        json.dump(obj, f)
    os.replace(path + '.tmp', path)
