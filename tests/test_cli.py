"""Command line tests on made-up photos and sidecars. Run: python tests/test_cli.py"""
import os
import random
import tempfile

from test_engine import START, edited, photo          # also puts the engine folder on the path
import cli
import main
import measure

ADOBE = '''<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
<rdf:Description rdf:about="" xmlns:xmp="http://ns.adobe.com/xap/1.0/" xmlns:crs="http://ns.adobe.com/camera-raw-settings/1.0/"
 xmp:Rating="3" xmp:Label="%s" crs:Exposure2012="%+.2f" crs:WhiteBalance="As Shot" crs:Temperature="5000" crs:Tint="0" crs:Contrast2012="+7">
<crs:Look><rdf:Description crs:Name="Mine"><crs:Parameters><rdf:Description crs:Exposure2012="+9.00"/></crs:Parameters></rdf:Description></crs:Look>
</rdf:Description></rdf:RDF></x:xmpmeta>'''
EXIFTOOL = '''<?xpacket begin='' id='W5M0MpCehiHzreSzNTczkc9d'?><x:xmpmeta xmlns:x='adobe:ns:meta/'><rdf:RDF xmlns:rdf='http://www.w3.org/1999/02/22-rdf-syntax-ns#'>
<rdf:Description rdf:about='' xmlns:crs='http://ns.adobe.com/camera-raw-settings/1.0/'><crs:Exposure2012>+0.50</crs:Exposure2012></rdf:Description>
</rdf:RDF></x:xmpmeta><?xpacket end='w'?>'''


def write(raw, text):
    with open(os.path.splitext(raw)[0] + '.xmp', 'w', encoding='utf-8') as f:
        f.write(text)


def test_sidecar_formats():
    with tempfile.TemporaryDirectory() as tmp:
        raw = os.path.join(tmp, 'a.NEF')
        for text in (ADOBE % ('Red', 0.5), EXIFTOOL):
            write(raw, text)
            s = cli.Sidecar(raw)
            assert s.values()['Exposure2012'] == '+0.50'
            s.put({'Exposure2012': '-0.25'})
            s.save()
            assert cli.Sidecar(raw).values()['Exposure2012'] == '-0.25'
            with open(s.path, encoding='utf-8') as f:
                saved = f.read()
            assert 'crs:' in saved and 'ns0:' not in saved
            if text != EXIFTOOL:
                assert '+9.00' in saved and 'crs:Contrast2012="+7"' in saved and 'xmp:Rating="3"' in saved


def test_kelvin_filled_in_by_lightroom_is_not_a_correction():
    applied = {'Exposure2012': '+0.50', 'WhiteBalance': None, 'Temperature': None, 'Tint': None}
    saved = dict(applied, WhiteBalance='As Shot', Temperature='5000', Tint='3')
    assert cli.same(saved, applied)
    assert not cli.same(dict(saved, WhiteBalance='Custom'), applied) and not cli.same(dict(saved, Exposure2012='+0.60'), applied)


def test_learn_apply_undo():
    r = random.Random(8)
    with tempfile.TemporaryDirectory() as tmp:
        shoot, data = os.path.join(tmp, 'shoot'), os.path.join(tmp, 'data')
        os.makedirs(shoot)
        raws = [os.path.join(shoot, 'ă & %02d.NEF' % i) for i in range(60)]
        world = {p: photo(r, i * 60) for i, p in enumerate(raws)}
        for i, p in enumerate(raws):
            open(p, 'wb').close()
            if i < 50:                                     # 30 edited, 20 with only an import preset, 10 without a sidecar
                write(p, ADOBE % (('Red', edited(world[p], 0.5)['exposure']) if i < 30 else ('', 0.19)))
        real = measure.measure_all
        measure.measure_all = lambda paths, *_: {p: world[p] for p in paths}
        try:
            cli.run(['learn', shoot, '--label', 'Red'], data)
            learned = main.load_learned(os.path.join(data, 'learned.json'))
            assert len(learned) == 30, len(learned)
            before = [cli.Sidecar(p).values() for p in raws]
            cli.run(['apply', shoot, '--dry-run'], data)
            assert [cli.Sidecar(p).values() for p in raws] == before and not os.path.exists(raws[-1][:-4] + '.xmp')
            for _ in range(2):                             # a second apply must not overwrite what Undo goes back to
                cli.run(['apply', shoot], data)
            after = [cli.Sidecar(p).values() for p in raws]
            assert after[:30] == before[:30], 'edited photos stay as they are'
            assert sum(a != b for a, b in zip(after[30:], before[30:])) >= 28       # one may land on the preset by chance
            cli.run(['learn', shoot], data)                # its own values are not learned
            assert len(main.load_learned(os.path.join(data, 'learned.json'))) == 30
            fixed = cli.Sidecar(raws[40])                  # corrected by hand after Apply: the next Apply leaves it alone
            fixed.put({'Exposure2012': '+1.23'})
            fixed.save()
            cli.run(['apply', shoot], data)
            assert cli.Sidecar(raws[40]).values()['Exposure2012'] == '+1.23', 'a correction was overwritten'
            assert cli.Sidecar(raws[41]).values() == after[41]
            cli.run(['undo', shoot], data)
            assert [cli.Sidecar(p).values() for p in raws] == before
        finally:
            measure.measure_all = real


if __name__ == '__main__':
    for name, test in list(globals().items()):
        if name.startswith('test_'):
            test()
            print('ok', name)
