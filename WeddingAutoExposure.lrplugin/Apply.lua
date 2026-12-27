local LrApplication = import 'LrApplication'
local LrBinding = import 'LrBinding'
local LrDialogs = import 'LrDialogs'
local LrFunctionContext = import 'LrFunctionContext'
local LrProgressScope = import 'LrProgressScope'
local LrTasks = import 'LrTasks'
local LrView = import 'LrView'
local C = require 'Common'
local T = C.text
local BATCH = 100

local function run(context)
  local photos = C.rawPhotos()
  if #photos == 0 then LrDialogs.message(T.applyTitle, T.noRaw, 'info'); return end

  local prefs = C.prefs
  local props = LrBinding.makePropertyTable(context)
  for _, k in ipairs { 'exposure', 'whiteBalance', 'skipEdited', 'snapshot' } do props[k] = prefs[k] ~= false end
  local f = LrView.osFactory()
  local function box(key) return f:checkbox { title = T[key], value = LrView.bind(key) } end
  local ok = LrDialogs.presentModalDialog {
    title = T.applyTitle, actionVerb = T.applyButton,
    contents = f:column { bind_to_object = props, spacing = f:control_spacing(),
      f:static_text { title = string.format(T.applyIntro, #photos) },
      box 'exposure', box 'whiteBalance', f:separator { fill_horizontal = 1 }, box 'skipEdited', box 'snapshot' },
  }
  if ok ~= 'ok' then return end
  for _, k in ipairs { 'exposure', 'whiteBalance', 'skipEdited', 'snapshot' } do prefs[k] = props[k] end
  if not (props.exposure or props.whiteBalance) then return end

  local lines, byPath = {}, {}
  for _, p in ipairs(photos) do
    local path = p:getRawMetadata('path')
    local applied = p:getPropertyForPlugin(_PLUGIN, 'applied')
    if not (props.skipEdited and applied and applied ~= C.state(p:getDevelopSettings())) then    -- else: corrected since the last Apply
      lines[#lines + 1] = path .. '\t' .. (props.skipEdited and 'skip' or 'all')
      byPath[path] = p
    end
  end
  local progress = LrProgressScope { title = string.format(T.applyRunning, #lines), functionContext = context }
  local rows, problem = C.engine('apply', lines, progress)
  if not rows then
    progress:done()
    if problem then LrDialogs.message(T.applyTitle, problem, 'critical') end
    return
  end

  local info, todo = {}, {}
  for _, r in ipairs(rows) do
    if string.sub(r[1], 1, 1) == '#' then info[r[1]] = C.num(r[2])
    elseif byPath[r[1]] then todo[#todo + 1] = r end
  end
  local done, newWb = 0, 0
  for first = 1, #todo, BATCH do
    if progress:isCanceled() then break end
    LrApplication.activeCatalog():withWriteAccessDo(T.name, function()
      for i = first, math.min(first + BATCH - 1, #todo) do
        local r = todo[i]
        local p, set = byPath[r[1]], {}
        if props.exposure then set.Exposure2012 = tonumber(r[2]) end
        if props.whiteBalance and r[3] ~= '-' then
          set.WhiteBalance, set.Temperature, set.Tint = 'Custom', tonumber(r[3]), tonumber(r[4])
          newWb = newWb + 1
        end
        if next(set) then
          local now = p:getDevelopSettings()
          -- only on the first run: Undo must always lead back to the photographer's own values
          if not p:getPropertyForPlugin(_PLUGIN, 'before') then
            if props.snapshot then p:createDevelopSnapshot(T.snapshotName, true) end
            p:setPropertyForPlugin(_PLUGIN, 'before', C.state(now))
          end
          p:applyDevelopSettings(set)
          p:setPropertyForPlugin(_PLUGIN, 'applied', C.state {
            Exposure2012 = set.Exposure2012 or now.Exposure2012, WhiteBalance = set.WhiteBalance or now.WhiteBalance,
            Temperature = set.Temperature or now.Temperature, Tint = set.Tint or now.Tint })
          done = done + 1
        end
      end
    end, { timeout = 120 })
    progress:setPortionComplete(math.min(first + BATCH - 1, #todo), #todo)
  end
  progress:done()

  local report = { string.format(T.applyDone, done, newWb) }
  if (info['#failed'] or 0) > 0 then report[#report + 1] = string.format(T.applyFailed, info['#failed']) end
  report[#report + 1] = (info['#this_wedding'] or 0) >= 10 and string.format(T.applyThis, info['#this_wedding']) or T.applyGeneral
  LrDialogs.message(T.applyTitle, table.concat(report, '\n\n'), 'info')
end

LrTasks.startAsyncTask(function() LrFunctionContext.callWithContext('WeddingApply', run) end)
