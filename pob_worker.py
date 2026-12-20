"""One isolated invocation of PoB 2's own Lua runtime. No account access: callers pass any downloaded data in."""
import ctypes as ct
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE / '.advisor/pob'

def run(script,*args):
    """Run a Lua entry point in PoB's runtime. Arguments are bytes (strings) or numbers."""
    os.chdir(ROOT / 'src')
    search = os.add_dll_directory(str(ROOT / 'runtime'))
    lua = ct.CDLL(str(ROOT / 'runtime/lua51.dll'))
    lua.luaL_newstate.restype = ct.c_void_p
    lua.lua_tolstring.restype = ct.c_char_p
    state = ct.c_void_p(lua.luaL_newstate())
    try:
        lua.luaL_openlibs(state)
        if lua.luaL_loadstring(state,(HERE/script).read_bytes()):
            raise ValueError(lua.lua_tolstring(state,-1,None))
        for value in args:
            if isinstance(value,bytes):
                lua.lua_pushlstring(state,value,ct.c_size_t(len(value)))
            else:
                lua.lua_pushnumber(state,ct.c_double(value))
        if lua.lua_pcall(state,len(args),1,0):
            raise ValueError(lua.lua_tolstring(state,-1,None))
        return lua.lua_tolstring(state,-1,None)
    finally:
        lua.lua_close(state)
        search.close()

def evaluate(xml,group=0,slot=0):
    return run('compare.lua',xml,group,slot)

if __name__=='__main__':
    if sys.argv[1:2]==['sync']:
        # stdin: the build XML, a NUL byte, then the character JSON from GGG's API.
        xml,char=sys.stdin.buffer.read().split(b'\0',1)
        result=run('sync.lua',xml,char,sys.argv[2].encode())
    else:
        result=evaluate(sys.stdin.buffer.read(),int(sys.argv[1]),int(sys.argv[2]))
    sys.stdout.buffer.write(b'\nADVISOR_RESULT='+result+b'\n')
