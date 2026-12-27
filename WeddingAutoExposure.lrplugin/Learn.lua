local LrBinding = import 'LrBinding'
local LrDialogs = import 'LrDialogs'
local LrFunctionContext = import 'LrFunctionContext'
local LrProgressScope = import 'LrProgressScope'
local LrTasks = import 'LrTasks'
local LrView = import 'LrView'
local C = require 'Common'
local T = C.text

local function run(context)
  local photos = C.rawPhotos()
  if #photos == 0 then LrDialogs.message(T.learnTitle, T.noRaw, 'info'); return end

  local edited, untouched, zero = {}, {}, 0
  for _, p in ipairs(photos) do
    local ds = p:getDevelopSettings()
    local line = table.concat({ p:getRawMetadata('path'), string.format('%.2f', C.num(ds.Exposure2012)),
      tostring(ds.WhiteBalance or ''), tostring(ds.Temperature or ''), tostring(ds.Tint or '') }, '\t')
    if p:getPropertyForPlugin(_PLUGIN, 'applied') == C.state(ds) then
      untouched[#untouched + 1] = line            -- learning from itself would only confirm its own mistakes
    else
      edited[#edited + 1] = line
      if C.num(ds.Exposure2012) == 0 and ds.WhiteBalance == 'As Shot' then zero = zero + 1 end
    end
  end

  local props = LrBinding.makePropertyTable(context)
  props.include = false
  local f = LrView.osFactory()
  local view = { bind_to_object = props, spacing = f:control_spacing(), f:static_text { title = string.format(T.learnIntro, #edited) } }
  if zero > 0 then view[#view + 1] = f:static_text { title = string.format(T.learnZero, zero) } end
  if #untouched > 0 then
    view[#view + 1] = f:static_text { title = string.format(T.learnUntouched, #untouched) }
    view[#view + 1] = f:checkbox { title = T.learnInclude, value = LrView.bind('include') }
  end
  if LrDialogs.presentModalDialog { title = T.learnTitle, contents = f:column(view), actionVerb = T.learnButton } ~= 'ok' then return end
  if props.include then for _, line in ipairs(untouched) do edited[#edited + 1] = line end end
  if #edited < 10 then LrDialogs.message(T.learnTitle, string.format(T.learnFew, #edited), 'info'); return end

  local progress = LrProgressScope { title = string.format(T.learnRunning, #edited), functionContext = context }
  local rows, problem = C.engine('learn', edited, progress)
  progress:done()
  if not rows then
    if problem then LrDialogs.message(T.learnTitle, problem, 'critical') end
    return
  end
  local r = {}
  for _, row in ipairs(rows) do r[row[1]] = row[2] end
  local report = { string.format(T.learnDone, C.num(r.learned), C.num(r.this_wedding), C.num(r.white_balance)) }
  if C.num(r.failed) > 0 then report[#report + 1] = string.format(T.learnFailed, C.num(r.failed)) end
  if r.error_after then report[#report + 1] = string.format(T.learnCheck, r.error_after, r.error_before) end
  report[#report + 1] = T.learnNext
  LrDialogs.message(T.learnTitle, table.concat(report, '\n\n'), 'info')
end

LrTasks.startAsyncTask(function() LrFunctionContext.callWithContext('WeddingLearn', run) end)
