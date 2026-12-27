"""Wedding Auto Exposure without the plug-in. Works on RAW files with .xmp sidecars, never on the RAW files themselves.

    wae learn FOLDER [--label Red]    learn from the photos you edited (with --label: only those with this colour label)
    wae apply FOLDER [--dry-run]      write exposure and white balance for the other photos
    wae undo  FOLDER                  put back the values from before the first apply

FOLDER can also be one or more RAW files. Subfolders are included.
"""
import argparse
import json
import os
import sys
import xml.etree.ElementTree as ET
from multiprocessing import freeze_support

import main
import measure

RAW = {'.nef', '.nrw', '.cr2', '.cr3', '.arw', '.rw2', '.orf', '.pef', '.srw', '.raf', '.3fr', '.iiq', '.rwl'}
RDF = '{http://www.w3.org/1999/02/22-rdf-syntax-ns#}'
CRS = '{http://ns.adobe.com/camera-raw-settings/1.0/}'
LABEL = '{http://ns.adobe.com/xap/1.0/}Label'
FIELDS = ('Exposure2012', 'WhiteBalance', 'Temperature', 'Tint')
EMPTY = ('<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">'
         '<rdf:Description rdf:about="" xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/" '
         'crs:ProcessVersion="11.0" crs:HasSettings="True"/></rdf:RDF></x:xmpmeta>')


class Sidecar:
    """The settings of one photo. Only the top level is touched: snapshots and looks inside the file keep their own values."""

    def __init__(self, raw):
        self.path = os.path.splitext(raw)[0] + '.xmp'
        self.exists = os.path.exists(self.path)
        if self.exists:
            for _, (prefix, uri) in ET.iterparse(self.path, events=['start-ns']):
                try:
                    ET.register_namespace(prefix, uri)            # keep Adobe's own prefixes when writing
                except ValueError:
                    pass
            self.root = ET.parse(self.path).getroot()
        else:
            self.root = ET.fromstring(EMPTY)
        self.parts = self.root.findall('.//%sRDF/%sDescription' % (RDF, RDF))
        if not self.parts:
            raise ValueError('no settings block')

    def get(self, name):
        for d in self.parts:                                       # Adobe writes attributes, ExifTool writes elements
            value = d.get(name, d.findtext(name))
            if value is not None:
                return value.strip()

    def put(self, values):
        for field, value in values.items():
            name = CRS + field
            for d in self.parts:
                d.attrib.pop(name, None)
                for e in d.findall(name):
                    d.remove(e)
            if value is not None:
                home = next((d for d in self.parts if any(k.startswith(CRS) for k in d.attrib)), self.parts[0])
                home.set(name, value)

    def values(self):
        return {f: self.get(CRS + f) for f in FIELDS}

    def save(self):
        with open(self.path + '.tmp', 'wb') as f:
            f.write(ET.tostring(self.root, encoding='utf-8'))
        os.replace(self.path + '.tmp', self.path)


def same(a, b):
    def plain(v):
        n = main.number(v or '')
        return (v or '') if n is None else round(n, 2)
    def state(v):
        shot = v['WhiteBalance'] in (None, 'As Shot')              # Lightroom fills in the camera's kelvin and tint by itself
        return plain(v['Exposure2012']), 'As Shot' if shot else tuple(plain(v[f]) for f in FIELDS[1:])
    return state(a) == state(b)


def edited(v):
    return v['Exposure2012'] is not None and (main.number(v['Exposure2012']) != 0 or v['WhiteBalance'] not in (None, 'As Shot'))


def find(places):
    raws, dng = [], 0
    for place in places:
        if not os.path.exists(place):
            sys.exit('Not found: ' + place)
        files = [place] if os.path.isfile(place) else [os.path.join(d, f) for d, _, names in os.walk(place) for f in names]
        for f in files:
            kind = os.path.splitext(f)[1].lower()
            dng += kind == '.dng'
            if kind in RAW:
                raws.append(os.path.abspath(f))
    if dng:
        print('%d DNG files skipped: a DNG keeps its settings inside the file. Use the plug-in for those.' % dng)
    if not raws:
        sys.exit('No RAW files with sidecar support here.')
    return sorted(set(raws))


def read(raws):
    out = {}
    for r in raws:
        try:
            out[r] = Sidecar(r)
        except (ET.ParseError, ValueError, OSError) as ex:
            print('Skipped, unreadable sidecar: %s (%s)' % (r, ex))
    return out


def counter(i, n):
    print('\rReading photo %d of %d' % (i, n), end='\n' if i == n else '', flush=True)


def run(argv, data_dir):
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(errors='replace')                       # file names the console cannot show must not stop the work
    parser = argparse.ArgumentParser(prog='wae', description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('command', choices=['learn', 'apply', 'undo'])
    parser.add_argument('places', nargs='+', metavar='FOLDER')
    parser.add_argument('--label', help='learn: only photos with this colour label, written as in Lightroom')
    parser.add_argument('--dry-run', action='store_true', help='apply: show the values, write nothing')
    a = parser.parse_args(argv)
    with open(os.path.join(main.HERE, 'start.json'), encoding='utf-8') as f:
        start = json.load(f)['exposure']
    memory = os.path.join(data_dir, 'sidecars.json')               # per photo: values before the first apply, values applied
    done = main.load_learned(memory)
    cars = read(find(a.places))

    if a.command == 'learn':
        rows = []
        for r, s in cars.items():
            v, mine = s.values(), done.get(main.photo_id(r))
            if s.exists and edited(v) and (not a.label or s.get(LABEL) == a.label) and not (mine and same(v, mine['applied'])):
                rows.append([r, v['Exposure2012'], v['WhiteBalance'] or 'As Shot', v['Temperature'] or '', v['Tint'] or ''])
        if len(rows) < 10:
            sys.exit('Only %d edited photos found, at least 10 are needed. In Lightroom, select them and press Ctrl+S first.' % len(rows))
        info = dict(main.learn(rows, data_dir, start, counter))
        print('Learned from %d photos, %d could not be read.' % (info['learned'], info['failed']))
        if 'error_after' in info:
            print('Average error on hidden photos: %s EV (general rule alone: %s EV).' % (info['error_after'], info['error_before']))

    elif a.command == 'apply':
        corrected = {r for r, s in cars.items() if main.photo_id(r) in done and not same(s.values(), done[main.photo_id(r)]['applied'])}
        result = main.apply([[r, 'skip'] for r in cars if r not in corrected], data_dir, start, counter)
        info = {r[0]: r[1] for r in result if r[0].startswith('#')}
        todo = [r for r in result if not r[0].startswith('#')]
        plan = []
        for path, ev, kelvin, tint in todo:
            new = {'Exposure2012': '%+.2f' % float(ev)}
            if kelvin != '-':
                new.update(WhiteBalance='Custom', Temperature=str(kelvin), Tint='%+d' % tint)
            plan.append((path, new))
            if a.dry_run:
                print(path, ' '.join(new.values()))
        if not a.dry_run:
            for path, new in plan:
                before = done.get(main.photo_id(path), {}).get('before') or cars[path].values()
                done[main.photo_id(path)] = {'before': before, 'applied': dict(cars[path].values(), **new)}
            measure.write_json(memory, done)                       # before the sidecars: Undo must work even after a power cut
            for path, new in plan:
                cars[path].put(new)
                cars[path].save()
        print('%s %d photos, %d with a new white balance. %d could not be read.' % (
            'Would change' if a.dry_run else 'Changed', len(plan), sum(len(n) > 1 for _, n in plan), info['#failed']))
        if corrected:
            print('Left alone: %d photos you corrected after an earlier apply.' % len(corrected))
        if info.get('#this_wedding', 0) < 10:
            print('Nothing learned from this wedding yet, so only the general exposure rule was used.')
        if plan and not a.dry_run:
            print('In Lightroom: select the photos, then Metadata > Read Metadata from Files.')

    else:
        back = [r for r in cars if main.photo_id(r) in done]
        for r in back:
            cars[r].put(done[main.photo_id(r)]['before'])
            cars[r].save()
        for r in back:
            del done[main.photo_id(r)]
        measure.write_json(memory, done)
        print('Restored %d photos.' % len(back))


def data_folder():
    base = os.environ.get('APPDATA') or os.path.expanduser('~/Library/Application Support' if sys.platform == 'darwin' else '~/.local/share')
    return os.path.join(base, 'WeddingAutoExposure')


if __name__ == '__main__':
    freeze_support()
    run(sys.argv[1:], data_folder())
