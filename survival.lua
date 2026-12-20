-- Report what the saved character can survive and which worn gear adds no protection.
return function(json,enemy)
  local o=build.calcsTab.mainOutput
  local report={level=build.characterLevel,enemy=enemy,life=o.Life or 0,es=o.EnergyShield or 0,
    armour=o.Armour or 0,evasion=o.Evasion or 0,types={},gear={}}
  for _,name in ipairs({'Physical','Fire','Cold','Lightning','Chaos'}) do
    table.insert(report.types,{name=name,hit=o[name..'MaximumHitTaken'],resist=name~='Physical' and o[name..'Resist'] or nil})
  end
  local tab=build.itemsTab
  for _,name in ipairs({'Helmet','Body Armour','Gloves','Boots','Amulet','Ring 1','Ring 2','Belt'}) do
    local slot=tab.slots[name]
    local item=slot and tab.items[slot.selItemId]
    if item then
      local row={slot=name,name=item.title or item.name,rarity=item.rarity,found=item.itemLevel,protects=false,speed=false,empty=0}
      for _,set in ipairs({item.enchantModLines or {},item.runeModLines or {},item.implicitModLines or {},item.explicitModLines or {}}) do
        for _,mod in ipairs(set) do
          local line=mod.line:lower()
          if not line:match('^bonded') then
            if line:match('to maximum life') or line:match('to [%a%s]*resistances?$') then row.protects=true end
            if line:match('increased movement speed') then row.speed=true end
          end
        end
      end
      for i=1,item.itemSocketCount or 0 do
        if (item.runes[i] or 'None')=='None' then row.empty=row.empty+1 end
      end
      table.insert(report.gear,row)
    else table.insert(report.gear,{slot=name,missing=true}) end
  end
  return json.encode(report)
end
