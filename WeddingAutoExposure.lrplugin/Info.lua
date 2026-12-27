local learn = { title = 'Learn from this wedding (selected photos you edited)...', file = 'Learn.lua' }
local apply = { title = 'Apply exposure and white balance to selected photos...', file = 'Apply.lua' }
local undo = { title = 'Undo on selected photos', file = 'Undo.lua' }

return {
  LrSdkVersion = 10.0,
  LrSdkMinimumVersion = 6.0,
  LrToolkitIdentifier = 'io.github.johhhnny-sins.weddingautoexposure',
  LrPluginName = 'Wedding Auto Exposure',
  LrPluginInfoUrl = 'https://github.com/johhhnny-sins/lightroom-wedding-auto-exposure',
  LrPluginInfoProvider = 'PluginInfo.lua',
  LrMetadataProvider = 'Metadata.lua',
  LrLibraryMenuItems = { learn, apply, undo },
  LrExportMenuItems = { learn, apply, undo },      -- File > Plug-in Extras: also reachable from the Develop module
  VERSION = { major = 0, minor = 1, revision = 0 },
}
