"""An opt-in Win32 hotkey. Never send input or poll the screen."""
import base64
import ctypes as ct
from ctypes import wintypes as wt
from io import BytesIO
import os
import secrets
import threading
import time


def game_window():
    user = ct.WinDLL('user32', use_last_error=True)
    kernel = ct.WinDLL('kernel32', use_last_error=True)
    user.GetForegroundWindow.restype = wt.HWND
    hwnd = user.GetForegroundWindow()
    pid = wt.DWORD()
    user.GetWindowThreadProcessId(wt.HWND(hwnd), ct.byref(pid))
    kernel.OpenProcess.restype = wt.HANDLE
    handle = kernel.OpenProcess(0x1000, False, pid)  # query image name only
    if not handle:
        return None
    try:
        buf = ct.create_unicode_buffer(1024)
        n = wt.DWORD(len(buf))
        if not kernel.QueryFullProcessImageNameW(wt.HANDLE(handle), 0, buf, ct.byref(n)):
            return None
        allowed = {'pathofexile.exe', 'pathofexile_x64.exe','pathofexilesteam.exe',
                   'pathofexile_x64steam.exe','pathofexile_x64egs.exe','pathofexileegs.exe'}
        return hwnd if os.path.basename(buf.value).lower() in allowed else None
    finally:
        kernel.CloseHandle(wt.HANDLE(handle))


def crop(hwnd):
    """Copy just the upper central HUD strip, once. No image goes to disk."""
    from PIL import Image
    u, g = ct.WinDLL('user32'), ct.WinDLL('gdi32')
    u.GetDC.restype = g.CreateCompatibleDC.restype = g.CreateCompatibleBitmap.restype = g.SelectObject.restype = wt.HANDLE
    win = wt.HWND(hwnd)
    rect = wt.RECT()
    if not u.GetClientRect(win, ct.byref(rect)) or rect.right<320 or rect.bottom<240:
        raise OSError('Invalid game window')
    width, height = round(rect.right*.52), round(rect.bottom*.16)
    dc = wt.HDC(u.GetDC(win))
    dest = wt.HDC(g.CreateCompatibleDC(dc))
    bmp = wt.HANDLE(g.CreateCompatibleBitmap(dc,width,height))
    try:
        original = wt.HANDLE(g.SelectObject(dest,bmp))
        try:
            if not original or game_window()!=hwnd:
                raise OSError('Lost game focus')
            if not g.BitBlt(dest,0,0,width,height,dc,(rect.right-width)//2,0,0x00CC0020):
                raise OSError('Cannot read game window')
        finally:
            if original:
                g.SelectObject(dest,original)
        header = (ct.c_uint32*10)(40,width,(-height)&0xffffffff,0x00200001)
        pixels = ct.create_string_buffer(width*height*4)
        if g.GetDIBits(dc,bmp,0,height,pixels,header,0)!=height:
            raise OSError('Cannot read HUD')
        pic = Image.frombytes('RGB',(width,height),pixels.raw,'raw','BGRX')
        if not pic.getbbox():
            raise OSError('Blank HUD')
        stream = BytesIO()
        pic.save(stream,format='PNG',compress_level=2)
        return base64.b64encode(stream.getvalue()).decode('ascii')
    finally:
        g.DeleteObject(bmp)
        g.DeleteDC(dest)
        u.ReleaseDC(win,dc)


class Trial:
    def __init__(self, images=False):
        self.id = secrets.token_hex(16)
        self.images = images
        self.lock = threading.Lock()
        self.stop = threading.Event()
        self.ready = threading.Event()
        self.armed = time.monotonic()
        self.times = []
        self.frames = []
        self.message = ''
        self.error = ''

    def expired(self, now):
        return now-(self.times[0] if self.times else self.armed)>120

    def press(self, hwnd, now):
        if not hwnd or self.expired(now) or self.stop.is_set():
            return
        if self.times and (len(self.times)==2 or now-self.times[0]<.15):
            return
        with self.lock:
            self.times.append(now)
            if self.images:
                try:
                    self.frames.append(crop(hwnd))
                except Exception:
                    self.frames.append(None)
                    self.message = 'HUD image unavailable. Enter the readings manually.'
            if len(self.times)==2:
                self.stop.set()

    def status(self):
        with self.lock:
            elapsed = (self.times[-1] if len(self.times)==2 else time.monotonic()) - self.times[0] if self.times else 0
            return dict(id=self.id, count=len(self.times), seconds=round(elapsed,3),
                        error=self.error, message=self.message)

    def listen(self):
        registered = False
        try:
            if os.name != 'nt':
                raise OSError()
            u = ct.WinDLL('user32')
            u.SetThreadDpiAwarenessContext(ct.c_void_p(-4))
            msg = wt.MSG()
            # MOD_NOREPEAT, F8. Bound only while the user has armed this trial.
            if not u.RegisterHotKey(None,1,0x4000,0x77):
                raise OSError()
            registered = True
            self.ready.set()
            while not self.stop.is_set():
                if self.expired(time.monotonic()):
                    self.error = 'Timer expired. Arm a new trial.'
                    break
                if u.PeekMessageW(ct.byref(msg),None,0x0312,0x0312,1):
                    now = time.monotonic()
                    self.press(game_window(),now)
                else:
                    self.stop.wait(.008)
        except Exception:
            self.error = 'F8 is unavailable. Use manual entry or close other hotkey tools.'
        finally:
            if registered:
                u.UnregisterHotKey(None,1)
            self.stop.set()
            self.ready.set()

    def start(self):
        self.thread = threading.Thread(target=self.listen,daemon=True)
        self.thread.start()
        if not self.ready.wait(1):
            self.stop.set()
            self.error = 'Could not register F8.'

    def cancel(self):
        self.stop.set()
        if hasattr(self,'thread'):
            self.thread.join(1)
        with self.lock:
            self.frames.clear()
