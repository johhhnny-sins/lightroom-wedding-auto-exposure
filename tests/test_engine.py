"""Engine tests with made-up photos. Run: python tests/test_engine.py"""
import json
import os
import random
import sys
import tempfile

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'WeddingAutoExposure.lrplugin', 'engine'))
import main
import measure
import style

START = [-2.0, -0.3, -0.3, 0.0]


def photo(rnd, t, folder='w', cast=(0, 0), kelvin=5000):
    sub = rnd.uniform(-6, -2)
    return {'highlights': sub + rnd.uniform(1, 3), 'subject': sub, 'time': t, 'folder': folder, 'cast': list(cast), 'kelvin': kelvin}


def edited(p, a=0.0, warm=0):
    """A photographer whose style is `a` EV brighter than the general rule and who cools warm rooms by `warm` mired."""
    fix = warm and p['cast'][1] > 10
    return dict(p, exposure=START[0] + START[1] * p['highlights'] + START[2] * p['subject'] + a, as_shot=not fix,
                user_kelvin=1e6 / (1e6 / p['kelvin'] - warm) if fix else p['kelvin'], user_tint=7.0 if fix else 0.0)


def test_nothing_learned_uses_the_general_rule():
    r = random.Random(1)
    ph = [photo(r, i) for i in range(5)]
    ev = style.exposure(ph, [], [], START)
    assert all(abs(e - edited(p)['exposure']) < 1e-6 for e, p in zip(ev, ph))
    assert style.white_balance(ph, []) == [None] * 5


def test_learns_this_wedding():
    r = random.Random(2)
    learned = [edited(photo(r, i * 300), 0.6) for i in range(50)]
    ask = [photo(r, i * 170) for i in range(80)]
    ev = style.exposure(ask, learned, [], START)
    error = sum(abs(e - edited(p, 0.6)['exposure']) for e, p in zip(ev, ask)) / 80
    assert error < 0.1, error
    before, after = style.check(learned, [], START)
    assert abs(before - 0.6) < 0.01 and after < 0.15, (before, after)


def test_white_balance_only_in_the_corrected_light():
    r = random.Random(3)
    learned = [edited(photo(r, i * 60, cast=(3, 20), kelvin=3200), warm=40) for i in range(15)]
    learned += [edited(photo(r, 20000 + i * 60, cast=(0, 0), kelvin=5500), warm=40) for i in range(15)]
    warm, day = style.white_balance([photo(r, 400, cast=(3, 19), kelvin=3200), photo(r, 20400, kelvin=5500)], learned)
    assert day is None, day
    assert warm[0] > 3400 and warm[1] == 7, warm


def test_as_shot_photographer_is_left_alone():
    r = random.Random(4)
    learned = [edited(photo(r, i * 60)) for i in range(30)]
    assert style.white_balance([photo(r, 90)], learned) == [None]


def test_as_shot_counts_without_a_temperature():
    r = random.Random(9)                                  # sidecars leave the temperature out when it is As Shot
    learned = [dict(edited(photo(r, i * 60)), user_kelvin=None) for i in range(20)]
    learned += [dict(edited(photo(r, i * 60)), as_shot=False, user_kelvin=4000) for i in range(2)]
    wb = style.white_balance([photo(r, i * 60) for i in range(20)], learned)
    assert all(w is None or w[0] > 4500 for w in wb), wb


def test_weddings_are_kept_apart():
    r = random.Random(5)
    day = 86400
    learned = [edited(photo(r, 100, 'a')), edited(photo(r, 7 * day, 'b')), edited(photo(r, 7 * day, 'a'))]
    this, earlier = style.split([photo(r, 200, 'a')], learned)
    assert len(this) == 2 and len(earlier) == 1
    this, earlier = style.split([photo(r, 200, 'second card')], learned)
    assert len(this) == 1, 'same evening, other folder'


def test_exposure_stays_within_limits():
    r = random.Random(6)
    ph = [dict(photo(r, 0), highlights=-16, subject=-16), dict(photo(r, 0), highlights=0, subject=0)]
    assert all(abs(e) <= style.EV_LIMIT for e in style.exposure(ph, [], [], [5, -3, -3, 1]))


def run(command, rows, tmp):
    src, out, prog = (os.path.join(tmp, n) for n in ('in.tsv', 'out.tsv', 'p.txt'))
    with open(src, 'w', encoding='utf-8') as f:
        f.writelines('\t'.join(r) + '\n' for r in rows)
    main.main(command, os.path.join(tmp, 'data'), src, out, prog)
    with open(out, encoding='utf-8') as f:
        return [line.rstrip('\n').split('\t') for line in f]


def test_learn_then_apply_through_files():
    r = random.Random(7)
    with tempfile.TemporaryDirectory() as tmp:
        world = {os.path.join(tmp, 'nuntă', 'DSC_%d.NEF' % i): photo(r, i * 60) for i in range(60)}
        old, measure.measure_all = measure.measure_all, lambda paths, *_: {p: world.get(p) for p in paths}
        try:
            paths = list(world)
            rows = [[p, '%.2f' % edited(dict(world[p]), 0.5)['exposure'], 'As Shot', '5000', '0'] for p in paths[:30]]
            info = dict(run('learn', rows + [[os.path.join(tmp, 'gone.NEF'), '0', 'As Shot', '', '']], tmp))
            assert info['learned'] == '30' and info['failed'] == '1' and info['this_wedding'] == '30', info
            out = run('apply', [[p, 'skip'] for p in paths], tmp)
            assert out[:2] == [['#failed', '0'], ['#this_wedding', '30']], out[:2]
            assert {x[0] for x in out[2:]} == set(paths[30:]), 'learned photos are skipped'
            assert all(x[2:] == ['-', '-'] for x in out[2:])
            assert len(run('apply', [[p, 'all'] for p in paths], tmp)) == 62
        finally:
            measure.measure_all = old


def test_damaged_memory_is_reported_and_kept():
    with tempfile.TemporaryDirectory() as tmp:
        os.makedirs(os.path.join(tmp, 'data'))
        file = os.path.join(tmp, 'data', 'learned.json')
        with open(file, 'w') as f:
            f.write('{"half": ')
        out = run('learn', [['x.NEF', '0', 'As Shot', '', '']], tmp)
        assert out[0][0] == '#error', out
        with open(file) as f:
            assert f.read() == '{"half": '


def test_unreadable_photo_does_not_stop_the_others():
    with tempfile.TemporaryDirectory() as tmp:
        bad = os.path.join(tmp, 'a.NEF')
        with open(bad, 'wb') as f:
            f.write(b'not a photo')
        assert measure.measure_all([bad], os.path.join(tmp, 'cache.json'), workers=1) == {bad: None}


if __name__ == '__main__':
    for name, test in list(globals().items()):
        if name.startswith('test_'):
            test()
            print('ok', name)
