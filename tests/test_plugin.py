"""Runs the real Lua files against a pretend Lightroom (needs: pip install lupa). Run: python tests/test_plugin.py"""
import os
import random
import sys
import tempfile

import lupa.lua51 as lupa

import test_engine as E
from test_engine import main, measure

PLUGIN = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'WeddingAutoExposure.lrplugin')

LIGHTROOM = r'''
local env = ...
WIN_ENV = true
_PLUGIN = { path = env.plugin }
messages, choose = {}, {}
local prefs = { language = env.language }
local function photo(path, format)
  local p = { ds = { Exposure2012 = 0, WhiteBalance = 'As Shot', Temperature = 5000, Tint = 3, Contrast2012 = 9 }, plug = {}, snaps = 0 }
  function p:getRawMetadata(k) if k == 'path' then return path elseif k == 'fileFormat' then return format end end
  function p:getDevelopSettings() local c = {}; for k, v in pairs(self.ds) do c[k] = v end; return c end
  function p:applyDevelopSettings(s) assert(writing, 'write access'); for k, v in pairs(s) do self.ds[k] = v end end
  function p:getPropertyForPlugin(_, k) assert(k == 'before' or k == 'applied'); return self.plug[k] end
  function p:setPropertyForPlugin(_, k, v) assert(writing, 'write access'); self.plug[k] = v end
  function p:createDevelopSnapshot() assert(writing, 'write access'); self.snaps = self.snaps + 1 end
  return p
end
newPhoto = photo
selected = {}
local view = setmetatable({}, { __index = function() return function(_, t) return t or 0 end end })
local sdk = {
  LrApplication = { activeCatalog = function() return {
    getTargetPhotos = function() return selected end,
    withWriteAccessDo = function(_, _, f) writing = true; f(); writing = false end } end },
  LrBinding = { makePropertyTable = function() return {} end },
  LrDialogs = {
    message = function(_, text, kind) messages[#messages + 1] = kind .. ': ' .. text end,
    showBezel = function(text) messages[#messages + 1] = text end,
    confirm = function() return 'ok' end,
    presentModalDialog = function(d) for k, v in pairs(choose) do d.contents.bind_to_object[k] = v end; return 'ok' end },
  LrFileUtils = { exists = env.exists, delete = env.delete, readFile = env.read },
  LrFunctionContext = { callWithContext = function(_, f) f({}) end },
  LrPathUtils = { child = function(a, b) return a .. '/' .. b end, getStandardFilePath = function() return env.tmp end },
  LrPrefs = { prefsForPlugin = function() return prefs end },
  LrProgressScope = function() return { isCanceled = function() return false end, setCaption = function() end,
    setPortionComplete = function() end, done = function() end } end,
  LrTasks = { startAsyncTask = function(f) f() end, sleep = function() end, execute = env.execute },
  LrView = { osFactory = function() return view end, bind = function(k) return k end },
}
function import(name) return assert(sdk[name], name) end
package.path = env.plugin .. '/?.lua'
'''


def lightroom(tmp, language):
    lua = lupa.LuaRuntime(encoding='utf-8')

    def read(p):
        with open(p, encoding='utf-8') as f:
            return f.read()

    def execute(command):
        parts = command.strip('"').split('"')
        words = [w for w in parts if w.strip()]
        name = 'learn' if ' learn ' in command else 'apply'
        main.main(name, *[w for w in words if w.startswith(tmp.replace('\\', '/'))][-4:])

    env = lua.table_from({'plugin': PLUGIN.replace('\\', '/'), 'tmp': tmp.replace('\\', '/'), 'language': language,
                          'exists': os.path.exists, 'delete': os.remove, 'read': read, 'execute': execute})
    lua.execute(LIGHTROOM, env)
    return lua


def run(lua, file):
    lua.execute('dofile(_PLUGIN.path .. "/%s.lua")' % file)
    return list(lua.globals().messages.values())[-1]


def scenario(language):
    r = random.Random(9)
    with tempfile.TemporaryDirectory() as tmp:
        lua = lightroom(tmp, language)
        G = lua.globals()
        paths = ['%s/ă DSC_%d.NEF' % (tmp.replace('\\', '/'), i) for i in range(60)]
        world = {p: E.photo(r, i * 60, cast=(3, 20), kelvin=3200) for i, p in enumerate(paths)}
        old, measure.measure_all = measure.measure_all, lambda ps, *_: {p: world.get(p) for p in ps}
        try:
            photos = [G.newPhoto(p, 'DNG' if i % 2 else 'RAW') for i, p in enumerate(paths)]
            for p, path in zip(photos[:30], paths):
                want = E.edited(world[path], 0.5, warm=40)
                p.ds.Exposure2012, p.ds.WhiteBalance, p.ds.Temperature, p.ds.Tint = want['exposure'], 'Custom', want['user_kelvin'], 7
            G.selected = lua.table_from(photos[:5])
            assert '5' in run(lua, 'Learn'), 'too few photos'
            G.selected = lua.table_from(photos[:30])
            text = run(lua, 'Learn')
            assert text.startswith('info: ') and '30' in text and 'EV' in text, text
            G.selected = lua.table_from(photos + [G.newPhoto('x.jpg', 'JPG')])
            mine = photos[0].ds.Exposure2012
            text = run(lua, 'Apply')
            assert text.startswith('info: 30 '), text
            assert photos[0].ds.Exposure2012 == mine and photos[0].snaps == 0, 'photos it learned from stay as they are'
            p = photos[40]
            assert p.snaps == 1 and p.ds.WhiteBalance == 'Custom' and p.ds.Temperature > 3400 and p.ds.Contrast2012 == 9
            first = p.plug.before
            run(lua, 'Apply')
            assert p.snaps == 1 and p.plug.before == first == '0.00;As Shot;5000;3', 'second run keeps the first values'
            G.selected = lua.table_from(photos[30:])
            assert run(lua, 'Learn').startswith('info: ') and len(E.main.load_learned(tmp + '/WeddingAutoExposure/learned.json')) == 30, \
                'untouched results are not learned'
            photos[31].ds.Temperature = 4100                          # only the white balance was corrected
            G.selected = lua.table_from([photos[31]] + photos[:10])
            run(lua, 'Learn')
            assert len(E.main.load_learned(tmp + '/WeddingAutoExposure/learned.json')) == 31
            q = photos[45]
            q.ds.Exposure2012 = 1.23                                  # corrected by hand after Apply
            G.selected = lua.table_from([q])
            run(lua, 'Apply')
            assert q.ds.Exposure2012 == 1.23, 'a correction was overwritten'
            G.choose.skipEdited = False
            run(lua, 'Apply')
            assert q.ds.Exposure2012 != 1.23, 'without the tick every selected photo is set'
            G.selected = lua.table_from(photos)
            run(lua, 'Undo')
            assert (p.ds.Exposure2012, p.ds.WhiteBalance, p.ds.Temperature, p.ds.Tint) == (0, 'As Shot', 5000, 3)
            assert p.plug.before is None and photos[0].ds.Exposure2012 == mine
        finally:
            measure.measure_all = old


def test_whole_flow_english():
    scenario('en')


def test_whole_flow_romanian():
    scenario('ro')


def test_languages_have_the_same_texts():
    lua = lupa.LuaRuntime()
    en, ro = (lua.eval('dofile(%r)' % os.path.join(PLUGIN, n).replace('\\', '/')) for n in ('Text_en.lua', 'Text_ro.lua'))
    assert set(en) == set(ro)
    for k in en:
        assert en[k].count('%d') == ro[k].count('%d') and en[k].count('%s') == ro[k].count('%s'), k


if __name__ == '__main__':
    for name, test in list(globals().items()):
        if name.startswith('test_'):
            test()
            print('ok', name)
