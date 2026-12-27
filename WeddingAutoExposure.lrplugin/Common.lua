local LrApplication = import 'LrApplication'
local LrFileUtils = import 'LrFileUtils'
local LrPathUtils = import 'LrPathUtils'
local LrPrefs = import 'LrPrefs'
local LrTasks = import 'LrTasks'

local C = {}

C.prefs = LrPrefs.prefsForPlugin()
C.text = C.prefs.language == 'ro' and require 'Text_ro' or require 'Text_en'

-- Outside the plug-in folder, so an update of the plug-in keeps what it learned.
function C.dataDir()
  return LrPathUtils.child(LrPathUtils.getStandardFilePath('appData'), 'WeddingAutoExposure')
end

function C.rawPhotos()
  local out = {}
  for _, p in ipairs(LrApplication.activeCatalog():getTargetPhotos()) do
    local format = p:getRawMetadata('fileFormat')
    if format == 'RAW' or format == 'DNG' then out[#out + 1] = p end
  end
  return out
end

function C.num(v) return tonumber(v) or 0 end

-- "exposure;white balance;kelvin;tint" as they are now
function C.state(ds)
  return string.format('%.2f;%s;%d;%d', C.num(ds.Exposure2012), tostring(ds.WhiteBalance or ''),
    math.floor(C.num(ds.Temperature) + 0.5), math.floor(C.num(ds.Tint) + 0.5))
end

function C.parseState(s)
  local e, wb, k, t = string.match(s or '', '^([%-%d%.]+);([^;]*);(%-?%d+);(%-?%d+)')
  if e then return { exposure = tonumber(e), wb = wb, kelvin = tonumber(k), tint = tonumber(t) } end
end

local function engineCommand()
  local dir = LrPathUtils.child(_PLUGIN.path, 'engine')
  local exe = LrPathUtils.child(dir, 'engine.exe')
  if WIN_ENV and LrFileUtils.exists(exe) then return '"' .. exe .. '"' end
  local python = C.prefs.python
  if not python or python == '' then python = WIN_ENV and 'py -3' or 'python3' end
  return python .. ' "' .. LrPathUtils.child(dir, 'main.py') .. '"'
end

local function remove(path)
  if LrFileUtils.exists(path) then LrFileUtils.delete(path) end
end

-- Runs the engine in the background. Returns its rows, or nil and a message (no message = cancelled by the user).
function C.engine(command, lines, progress)
  local dir = LrPathUtils.getStandardFilePath('temp')
  local function temp(name) return LrPathUtils.child(dir, 'wedding_auto_exposure_' .. name) end
  local source, target, counter = temp('in.tsv'), temp('out.tsv'), temp('progress.txt')
  remove(target); remove(counter); remove(counter .. '.stop')
  local f = io.open(source, 'wb')
  if not f then return nil, string.format(C.text.cannotWrite, source) end
  f:write(table.concat(lines, '\n') .. '\n'); f:close()

  local line = string.format('%s %s "%s" "%s" "%s" "%s"', engineCommand(), command, C.dataDir(), source, target, counter)
  LrTasks.execute(WIN_ENV and '"start "" /min ' .. line .. '"' or line .. ' &')

  local silent, last = 0, ''
  while not LrFileUtils.exists(target) do
    LrTasks.sleep(0.3)
    if progress:isCanceled() then
      local stop = io.open(counter .. '.stop', 'w')
      if stop then stop:close() end
      return nil
    end
    local now = LrFileUtils.exists(counter) and LrFileUtils.readFile(counter) or ''
    silent = now == last and silent + 0.3 or 0
    last = now
    local i, n = string.match(now, '(%d+)|(%d+)')
    if i then
      progress:setCaption(string.format(C.text.reading, i, n))
      progress:setPortionComplete(tonumber(i), tonumber(n))
    end
    if silent > 180 then return nil, C.text.engineSilent end
  end

  local rows = {}
  for row in string.gmatch(LrFileUtils.readFile(target), '[^\r\n]+') do
    local cells = {}
    for cell in string.gmatch(row, '[^\t]+') do cells[#cells + 1] = cell end
    rows[#rows + 1] = cells
  end
  if rows[1] and rows[1][1] == '#error' then return nil, string.format(C.text.engineError, rows[1][2] or '') end
  return rows
end

return C
