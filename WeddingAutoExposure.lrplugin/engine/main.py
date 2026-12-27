"""Called by the Lightroom plugin:
    engine learn DATA_DIR INPUT.tsv OUTPUT.tsv PROGRESS.txt
    engine apply DATA_DIR INPUT.tsv OUTPUT.tsv PROGRESS.txt
The engine reads RAW files and writes only to DATA_DIR and to the output and progress files. It never opens a network connection.
"""
import json
import os
import sys
import traceback
from multiprocessing import freeze_support

import measure
import style

HERE = os.path.dirname(os.path.abspath(__file__))


def load_learned(path):
    if not os.path.exists(path):
        return {}
    with open(path, encoding='utf-8') as f:       # a damaged file stops here and is never overwritten
        return json.load(f)


def photo_id(path):
    return os.path.normcase(os.path.abspath(path))


def measured(paths, data_dir, progress):
    found = measure.measure_all(paths, os.path.join(data_dir, 'cache.json'), progress)
    return {p: dict(m, folder=photo_id(os.path.dirname(p))) for p, m in found.items() if style.valid(m)}


def number(text):
    try:
        return float(text)
    except ValueError:
        return None


def learn(rows, data_dir, start, progress):
    """rows: path, exposure, white balance name, kelvin, tint"""
    file = os.path.join(data_dir, 'learned.json')
    learned = load_learned(file)
    found = measured([r[0] for r in rows], data_dir, progress)
    if not found:
        return [('learned', 0), ('failed', len(rows))]
    for path, ev, wb, kelvin, tint in rows:
        if path in found and number(ev) is not None:
            learned[photo_id(path)] = dict(found[path], exposure=number(ev), as_shot=wb == 'As Shot',
                                           user_kelvin=number(kelvin), user_tint=number(tint) or 0.0)
    measure.write_json(file, learned)
    this, earlier = style.split(list(found.values()), list(learned.values()))
    out = [('learned', len(found)), ('failed', len(rows) - len(found)), ('this_wedding', len(this)), ('earlier', len(earlier)),
           ('white_balance', sum(not p['as_shot'] for p in this))]
    errors = style.check(this, earlier, start)
    if errors:
        out += [('error_before', '%.2f' % errors[0]), ('error_after', '%.2f' % errors[1])]
    return out


def apply(rows, data_dir, start, progress):
    """rows: path, 'skip' to leave out photos it learned from. Returns path, exposure, kelvin, tint ('-' = keep the camera's)."""
    learned = load_learned(os.path.join(data_dir, 'learned.json'))
    rows = [r for r in rows if not (r[1] == 'skip' and photo_id(r[0]) in learned)]
    found = measured([r[0] for r in rows], data_dir, progress)
    failed = ('#failed', len(rows) - len(found))
    if not found:
        return [failed]
    paths, photos = list(found), list(found.values())
    this, earlier = style.split(photos, list(learned.values()))
    ev = style.exposure(photos, this, earlier, start)
    wb = style.white_balance(photos, this)
    return [failed, ('#this_wedding', len(this))] + [
        (p, '%.2f' % e, *(w or ('-', '-'))) for p, e, w in zip(paths, ev, wb)]


def main(command, data_dir, source, target, progress_file):
    def progress(i, n):
        with open(progress_file, 'w', encoding='utf-8') as f:
            f.write('%d|%d' % (i, n))
        if os.path.exists(progress_file + '.stop'):
            sys.exit(0)

    try:
        with open(source, encoding='utf-8-sig') as f:
            rows = [line.rstrip('\r\n').split('\t') for line in f if line.strip()]
        with open(os.path.join(HERE, 'start.json'), encoding='utf-8') as f:
            start = json.load(f)['exposure']
        result = {'learn': learn, 'apply': apply}[command](rows, data_dir, start, progress)
    except Exception as ex:
        traceback.print_exc()
        result = [('#error', '%s: %s' % (type(ex).__name__, str(ex).replace('\n', ' ').replace('\t', ' ')))]
    with open(target + '.tmp', 'w', encoding='utf-8', newline='\n') as f:
        f.writelines('\t'.join(map(str, r)) + '\n' for r in result)
    os.replace(target + '.tmp', target)            # the plugin waits for this file, so it must appear complete


if __name__ == '__main__':
    freeze_support()
    if len(sys.argv) != 6 or sys.argv[1] not in ('learn', 'apply'):
        sys.exit(__doc__)
    main(*sys.argv[1:])
