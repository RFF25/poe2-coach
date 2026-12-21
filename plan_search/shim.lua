package.preload['lua-utf8']=function()
  local u={}
  for k,v in pairs(string) do u[k]=v end
  u.next=function(s,i) i=(i or 0)+1; if i>#s then return nil end; return i, s:byte(i) end
  return u
end
