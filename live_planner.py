"""Launch the portable planner once. Never activate a window from the timer."""
import ctypes
import os
import shutil
import subprocess
import time
from pathlib import Path
from xml.etree import ElementTree as ET
import settings

ROOT = Path(__file__).resolve().parent
PLANNER = ROOT / '.advisor/planner'
EXTENSION = ROOT / 'pob-ext/AdvisorSync.lua'
CHAR = PLANNER / 'advisor-char.json'  # the downloaded character, written by the extension
PULSE = PLANNER / 'advisor-game.txt'
STATUS = PLANNER / 'advisor-status.txt'
GAME = {'pathofexilesteam.exe','pathofexile_x64steam.exe','pathofexile.exe',
        'pathofexile_x64.exe','pathofexileegs.exe','pathofexile_x64egs.exe'}

def processes(names):
    """Full paths of running processes whose executable name is in names (lowercase)."""
    kernel=ctypes.WinDLL('kernel32')
    kernel.CreateToolhelp32Snapshot.restype=kernel.OpenProcess.restype=ctypes.c_void_p
    class Entry(ctypes.Structure):
        _fields_=[('size',ctypes.c_uint32),('ref',ctypes.c_uint32),('pid',ctypes.c_uint32),
                  ('heap',ctypes.c_size_t),('fields',ctypes.c_uint32*5),('name',ctypes.c_wchar*260)]
    item=Entry()
    item.size=ctypes.sizeof(item)
    snap=ctypes.c_void_p(kernel.CreateToolhelp32Snapshot(2,0))
    try:
        more=kernel.Process32FirstW(snap,ctypes.byref(item))
        while more:
            if item.name.lower() in names:
                handle=ctypes.c_void_p(kernel.OpenProcess(0x1000,False,item.pid))
                if handle:
                    try:
                        buf=ctypes.create_unicode_buffer(2048)
                        length=ctypes.c_uint32(len(buf))
                        if kernel.QueryFullProcessImageNameW(handle,0,buf,ctypes.byref(length)):
                            yield Path(buf.value)
                    finally:
                        kernel.CloseHandle(handle)
            more=kernel.Process32NextW(snap,ctypes.byref(item))
    finally:
        kernel.CloseHandle(snap)

def playing():
    # POE1 uses some identical executable names. Match the installed game directory too.
    return any(path.parent.name.lower()=='path of exile 2' for path in processes(GAME))

# Three small hooks in PoB's Modules/Main.lua load pob-ext/AdvisorSync.lua. A PoB update replaces
# Main.lua, so the hooks are reapplied on every launch. Each anchor must appear exactly once.
MARK = 'AdvisorSync'
HOOKS = (
    ('function main:OnFrame()\n', 'before',
     'local AdvisorSync\nlocal advisorStart = os.getenv("ADVISOR_LIVE") == "1"\n'),
    ('function main:OnFrame()\n', 'after',
     '\tif advisorStart then\n\t\tadvisorStart = false\n\t\tAdvisorSync = dofile("AdvisorSync.lua")\n'
     '\t\tself:SetMode("BUILD", self.userPath.."AdvisorLive.xml", "AdvisorLive")\n\tend\n'),
    ('\tself:CallMode("OnFrame", self.inputEvents, self.viewPort)\n', 'after',
     '\tif AdvisorSync then AdvisorSync(self) end\n'),
)

def patch_main(text):
    """Return Main.lua with the hooks in place, keeping its line endings. Raises if PoB changed shape."""
    if MARK in text:
        return text
    crlf = '\r\n' in text
    text = text.replace('\r\n', '\n')
    for anchor, where, hook in HOOKS:
        if text.count(anchor) != 1:
            raise ValueError('Path of Building changed Main.lua. Update HOOKS in live_planner.py.')
        text = text.replace(anchor, hook + anchor if where == 'before' else anchor + hook)
    return text.replace('\n', '\r\n') if crlf else text

def install(planner=PLANNER):
    """Copy the extension in and hook Main.lua. Safe to run on every launch."""
    target = planner / 'AdvisorSync.lua'
    source = EXTENSION.read_bytes()
    if not target.exists() or target.read_bytes() != source:
        target.write_bytes(source)
    main = planner / 'Modules/Main.lua'
    text = main.read_bytes().decode('utf-8')
    patched = patch_main(text)
    if patched != text:
        backup = main.with_name('Main.lua.original')
        backup.write_bytes(text.encode('utf-8'))
        tmp = main.with_suffix('.tmp')
        tmp.write_bytes(patched.encode('utf-8'))
        tmp.replace(main)

def chosen(planner=PLANNER):
    """The configured character, else the newest save in the planner's Builds folder."""
    name = settings.character()
    if name:
        return name
    saves = [p for p in (planner / 'Builds').glob('*.xml') if settings.NAME.fullmatch(p.stem)]
    return max(saves, key=lambda p: p.stat().st_mtime_ns).stem if saves else ''

def write(path,text):
    tmp=path.with_suffix('.tmp')
    tmp.write_text(text,encoding='utf-8')
    tmp.replace(path)

def publish(source,destination):
    root=ET.parse(source).getroot()
    if (root.tag!='PathOfBuilding2' or root.find('Build') is None or
        root.find('.//Item') is None or root.find('.//Gem') is None or root.find('.//Spec') is None):
        raise ValueError('Incomplete snapshot')
    destination.parent.mkdir(exist_ok=True)
    source.replace(destination)

def receive(live,build,name):
    """Import the character the planner downloaded, in our own engine, and publish it as the live save."""
    import headless_sync  # it imports this module
    char=CHAR.read_bytes()
    CHAR.unlink()  # a download that can't be imported is dropped, not retried every pass
    source=max([p for p in (live,build) if p.exists()],key=lambda p:p.stat().st_mtime_ns)
    stage=PLANNER/'advisor-stage.xml'
    stage.write_bytes(headless_sync.imported(source.read_bytes(),char,name))
    publish(stage,live)

def main():
    def fail(text):
        ctypes.windll.user32.MessageBoxW(0,text,'Advisor',16)
    name=chosen()
    if not name:
        fail('Save your character in the live planner as Builds/<name>.xml, or put its name in .advisor/character.txt.')
        return
    build=PLANNER/'Builds'/(name+'.xml')
    live=build.parent/'Live'/(name+'.xml')
    kernel=ctypes.WinDLL('kernel32',use_last_error=True)
    kernel.CreateMutexW.restype=ctypes.c_void_p
    mutex=kernel.CreateMutexW(None,False,'Local\\AdvisorLivePlanner')
    if not mutex or ctypes.get_last_error()==183:
        return
    if not build.exists():
        fail(f'Save {name} in the live planner as Builds/{name}.xml first.')
        return
    try:
        install()
    except (OSError,ValueError,UnicodeDecodeError) as err:
        fail(f'Could not install the PoB sync extension: {err}')
        return
    latest=max([p for p in (live,build) if p.exists()],key=lambda p:p.stat().st_mtime_ns)
    shutil.copyfile(latest,PLANNER/'AdvisorLive.xml')
    write(PULSE,'0')
    write(STATUS,'Waiting for PoE2')
    CHAR.unlink(missing_ok=True)
    child=subprocess.Popen([str(PLANNER/'Path of Building-PoE2.exe')],cwd=PLANNER,
                           env={**os.environ,'ADVISOR_LIVE':'1','ADVISOR_CHARACTER':name})
    saved=False
    try:
        while child.poll() is None:
            try:
                active=playing() and not (PLANNER/'pause-sync.txt').exists()
                write(PULSE,str(int(time.time())) if active else '0')
                if CHAR.exists():
                    receive(live,build,name)
                    write(STATUS,'Saved '+time.strftime('%Y-%m-%d %H:%M:%S'))
                    saved=True
            except Exception as err:  # keep the planner's pulse going whatever one download did
                write(STATUS,'Import failed · '+str(err)[:200])
            time.sleep(3)
    finally:
        write(PULSE,'0')
    if not saved:  # PoB may have updated itself on opening, which removes our hook. The new login is still saved.
        import headless_sync  # it imports this module
        try:
            headless_sync.sync(locked=True)
            write(STATUS,'Saved '+time.strftime('%Y-%m-%d %H:%M:%S'))
        except Exception as err:
            write(STATUS,'Refresh failed · '+str(err)[:200])

if __name__=='__main__':
    main()
