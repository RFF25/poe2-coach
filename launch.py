"""Open one app window on a secondary Windows display, reusing a healthy server."""
import ctypes
from ctypes import wintypes
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import traceback
from urllib.request import build_opener, ProxyHandler
import webbrowser

ROOT = Path(__file__).resolve().parent
DATA = Path(os.getenv('ADVISOR_DATA', ROOT / '.advisor'))
URL = 'http://127.0.0.1:' + os.getenv('ADVISOR_PORT','8765')
local = build_opener(ProxyHandler({}))

def ready():
    try:
        with local.open(URL + '/health', timeout=.45) as response:
            if json.load(response).get('service') != 'exile-advisor-v1':
                raise RuntimeError('Port already used by another application')
            return True
    except OSError:
        return False

def bounds():
    # Chrome uses device-independent pixels for window placement.
    screens = []
    user = ctypes.windll.user32
    callback = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.HANDLE, wintypes.HDC,
                                 ctypes.POINTER(wintypes.RECT), wintypes.LPARAM)
    @callback
    def visit(monitor, dc, rect, param):
        r = rect.contents
        screens.append((r.left, r.top, r.right-r.left, r.bottom-r.top))
        return True
    user.EnumDisplayMonitors(None, None, visit, 0)
    return next((s for s in screens if s[0] or s[1]), screens[0] if screens else (0,0,1280,800))

def launch():
    DATA.mkdir(exist_ok=True,parents=True)
    if not ready():
        with (DATA/'server.log').open('w',encoding='utf-8') as log:
            server = subprocess.Popen([sys.executable, '-B', str(ROOT/'advisor.py')], cwd=ROOT,
                                      stdout=log,stderr=log,stdin=subprocess.DEVNULL,
                                      creationflags=subprocess.CREATE_NO_WINDOW)
            for _ in range(30):
                if ready():
                    break
                if server.poll() is not None:
                    raise RuntimeError('Server failed to start. See .advisor/server.log')
                time.sleep(.2)
            else:
                raise RuntimeError('Dashboard timed out. See .advisor/server.log')
    with local.open(URL+'/api/state', timeout=20) as response:
        snapshot = json.load(response)
    x,y,w,h = bounds()
    page = URL + ('/#whatif' if '--whatif' in sys.argv else '/#insights' if '--insights' in sys.argv else '/')
    browser = next((p for p in (Path(r'C:\Program Files\Google\Chrome\Application\chrome.exe'),
                                 Path(r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe')) if p.is_file()), None)
    if browser:
        subprocess.Popen([str(browser), '--app='+page, '--window-position='+str(x+8)+','+str(y+8),
                          '--window-size='+str(w-16)+','+str(h-60), '--no-first-run',
                          '--no-default-browser-check', '--user-data-dir='+str(DATA/'browser')])
    else:
        webbrowser.open(page)
    return snapshot['status'], snapshot['player'],snapshot['level'],(x,y,w,h)

if __name__=='__main__':
    try:
        result=launch()
        (DATA/'launch.log').write_text(str(result), encoding='utf-8')
        if sys.stdout:
            print(result)
    except Exception as err:
        if DATA.exists():
            (DATA/'launch.log').write_text(traceback.format_exc(), encoding='utf-8')
        ctypes.windll.user32.MessageBoxW(0,str(err),'Exile’s Advisor',16)
        raise
