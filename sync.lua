-- Headless character import, run by pob_worker.py for headless_sync.py. No account access here:
-- Python downloads the character and passes its JSON in.
local xml, char, name = ...
package.path='../runtime/lua/?.lua;../runtime/lua/?/init.lua;./?.lua'
package.cpath='../runtime/?.dll'
arg={}
io.read=function() end
print=function() end
dofile('HeadlessWrapper.lua')
local json=require('dkjson')
local parsed, _, err=json.decode(char)
assert(not err and type(parsed)=='table','Character data is not JSON')
char=parsed.character or parsed
assert(char.name==name,'Downloaded the wrong character')
assert(char.passives and char.skills and char.equipment,'Character data is incomplete')
loadBuildFromXML(xml,name)
runCallback('OnFrame')
dofile('../../../pob-ext/AdvisorSync.lua').import(build,char)
-- Let PoB rebuild the tree, items and calcs before saving, as the window does between frames.
runCallback('OnFrame')
-- An unrecognised gem opens a popup in the window. Headless, close it and keep the rest.
main.popups={}
return build:SaveDB(name)
