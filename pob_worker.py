"""One isolated invocation of PoB 2's own Lua runtime. No account access."""
import ctypes as ct
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE / '.advisor/pob'

def evaluate(xml,group=0,slot=0):
    os.chdir(ROOT / 'src')
    search = os.add_dll_directory(str(ROOT / 'runtime'))
    lua = ct.CDLL(str(ROOT / 'runtime/lua51.dll'))
    lua.luaL_newstate.restype = ct.c_void_p
    lua.lua_tolstring.restype = ct.c_char_p
    state = ct.c_void_p(lua.luaL_newstate())
    try:
        lua.luaL_openlibs(state)
        if lua.luaL_loadstring(state,(HERE/'compare.lua').read_bytes()):
            raise ValueError(lua.lua_tolstring(state,-1,None))
        lua.lua_pushlstring(state,xml,ct.c_size_t(len(xml)))
        lua.lua_pushnumber(state,ct.c_double(group))
        lua.lua_pushnumber(state,ct.c_double(slot))
        if lua.lua_pcall(state,3,1,0):
            raise ValueError(lua.lua_tolstring(state,-1,None))
        return lua.lua_tolstring(state,-1,None)
    finally:
        lua.lua_close(state)
        search.close()

if __name__=='__main__':
    result=evaluate(sys.stdin.buffer.read(),int(sys.argv[1]),int(sys.argv[2]))
    sys.stdout.buffer.write(b'\nADVISOR_RESULT='+result+b'\n')
