-- Life per second from regeneration, for plan_search/engine.lua and trade.lua.
-- With Igniferis on, Path of Building reports none, because its regeneration "is not applied". The amulet gives it back
-- doubled instead: 4 life every 4 seconds for every 0.5 regeneration. PoB doesn't know its Warmth aura either.
local WARMTH=26  -- Life per second from Warmth 13, the level on RF's Igniferis.
return function(o)
  local applied,made=o.LifeRegenRecovery or 0,o.LifeRegen or 0
  if applied~=0 or made==0 then return applied end
  return 2*(made+WARMTH*(1+(o.LifeRegenInc or 0)/100))
end
