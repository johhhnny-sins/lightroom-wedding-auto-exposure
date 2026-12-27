local LrApplication = import 'LrApplication'
local LrDialogs = import 'LrDialogs'
local LrTasks = import 'LrTasks'
local C = require 'Common'
local T = C.text

LrTasks.startAsyncTask(function()
  local todo = {}
  for _, p in ipairs(C.rawPhotos()) do
    local before = C.parseState(p:getPropertyForPlugin(_PLUGIN, 'before'))
    if before then todo[#todo + 1] = { p, before } end
  end
  if #todo == 0 then LrDialogs.message(T.name, T.undoNone, 'info'); return end
  if LrDialogs.confirm(string.format(T.undoAsk, #todo), T.undoHelp, T.undoButton) ~= 'ok' then return end
  LrApplication.activeCatalog():withWriteAccessDo(T.name .. ': ' .. T.undoButton, function()
    for _, x in ipairs(todo) do
      local p, b = x[1], x[2]
      local set = { Exposure2012 = b.exposure }
      if b.wb ~= '' then
        -- Kelvin and tint go along with "As Shot": Lightroom keeps the old numbers if only the name changes
        set.WhiteBalance, set.Temperature, set.Tint = b.wb, b.kelvin, b.tint
      end
      p:applyDevelopSettings(set)
      p:setPropertyForPlugin(_PLUGIN, 'before', nil)
      p:setPropertyForPlugin(_PLUGIN, 'applied', nil)
    end
  end, { timeout = 120 })
  LrDialogs.showBezel(string.format(T.undoDone, #todo))
end)
