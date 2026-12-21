"""Score passive trees in one long-lived Path of Building session. Uses the app's own engine; nothing to install."""
import ctypes as ct
import json
import os
from pathlib import Path
import sys

REPO = Path(__file__).resolve().parents[1]

def data():
    """The gitignored .advisor folder. A git worktree has none, so use the main checkout's copy."""
    here = os.environ.get('ADVISOR_DATA')
    if here:
        return Path(here)
    for base in (REPO, *REPO.parents):
        if (base / '.advisor/pob/src').is_dir():
            return base / '.advisor'
    raise SystemExit('No .advisor folder found. Set ADVISOR_DATA to it.')

DATA = data()
POB = DATA / 'pob'
# The live save changes while RF plays. Copy it and point ADVISOR_SAVE at the copy, so one search sees one character.
LIVE = Path(os.environ.get('ADVISOR_SAVE') or DATA / 'planner/Builds/Live/Mithrilborne.xml')

def polite():
    """RF is usually playing on this PC. Never compete with the game."""
    if os.name == 'nt':
        k = ct.windll.kernel32
        k.GetCurrentProcess.restype = ct.c_void_p
        k.SetPriorityClass(ct.c_void_p(k.GetCurrentProcess()), 0x4000)  # below normal

class Engine:
    def __init__(self, xml):
        polite()
        os.chdir(POB / 'src')
        self._dll = os.add_dll_directory(str(POB / 'runtime'))
        lua = self.lua = ct.CDLL(str(POB / 'runtime/lua51.dll'))
        lua.luaL_newstate.restype = ct.c_void_p
        lua.lua_tolstring.restype = ct.c_char_p
        self.state = ct.c_void_p(lua.luaL_newstate())
        lua.luaL_openlibs(self.state)
        if lua.luaL_loadstring(self.state, (REPO / 'plan_search/engine.lua').read_bytes()):
            raise RuntimeError(self._text())
        self._push(xml)
        self._push(REPO.as_posix().encode())
        self._finish(2)
        self.cache = {}

    def _push(self, value):
        self.lua.lua_pushlstring(self.state, value, ct.c_size_t(len(value)))

    def _text(self):
        return (self.lua.lua_tolstring(self.state, -1, None) or b'?').decode('utf-8', 'replace')

    def _finish(self, args):
        failed = self.lua.lua_pcall(self.state, args, 1, 0)
        out = self._text()
        self.lua.lua_settop(self.state, 0)
        if failed:
            raise RuntimeError(out)
        return out

    def call(self, name, *args):
        self.lua.lua_getfield(self.state, -10002, name.encode())
        for a in args:
            self._push(a.encode())
        return json.loads(self._finish(len(args)))

    def score(self, tree, attrs=None, only=0, detail=False, extra=None):
        """tree: node id -> weapon set (0 is global). only: 1 or 2 for one set's numbers. extra: PoB settings to switch on."""
        key = (frozenset(tree.items()), frozenset((attrs or {}).items()), only, detail,
               frozenset((extra or {}).items()))
        if key not in self.cache:
            r = self._ask('SCORE', tree, attrs, only, extra, detail=detail)
            self.cache[key] = r
        return self.cache[key]

    def _ask(self, name, tree, attrs, only, extra, **more):
        q = dict(tree=[[int(n), s] for n, s in tree.items()], attrs={str(k): v for k, v in (attrs or {}).items()}, **more)
        if only:
            q['only'] = only
        if extra:
            q['set'] = extra
        r = self.call(name, json.dumps(q))
        if isinstance(r, dict) and 'error' in r:
            raise RuntimeError(r['error'])
        return r

    def values(self, tree, tries, attrs=None, only=0, extra=None, tough_only=False):
        """Each group of nodes alone on top of the tree, whether or not it connects."""
        return self._ask('VALUES', tree, attrs, only, extra, toughOnly=tough_only,
                         tries=[list(map(int, t)) for t in tries])
