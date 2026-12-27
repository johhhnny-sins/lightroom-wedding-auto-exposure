local LrView = import 'LrView'
local LrPrefs = import 'LrPrefs'
local C = require 'Common'
local T = C.text

return {
  sectionsForTopOfDialog = function(f)
    return { {
      title = 'Wedding Auto Exposure',
      bind_to_object = LrPrefs.prefsForPlugin(),
      f:row {
        f:static_text { title = T.language },
        f:popup_menu { value = LrView.bind { key = 'language', transform = function(v) return v or 'en' end },
                       items = { { title = 'English', value = 'en' }, { title = 'Română', value = 'ro' } } },
      },
      f:row {
        f:static_text { title = T.python },
        f:edit_field { value = LrView.bind('python'), width_in_chars = 30 },
      },
      f:static_text { title = T.pythonHelp },
      f:static_text { title = T.dataFolder .. ' ' .. C.dataDir() },
    } }
  end,
}
