"""Launch the portable planner once. Never activate a window from the timer."""
import ctypes
import os
import shutil
import subprocess
import time
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent
PLANNER = ROOT / '.advisor/planner'
BUILD = PLANNER / 'Builds/Mithrilborne.xml'
LIVE = BUILD.parent / 'Live/Mithrilborne.xml'
READY = PLANNER / 'advisor-ready.xml'
PULSE = PLANNER / 'advisor-game.txt'
STATUS = PLANNER / 'advisor-status.txt'
GAME = {'pathofexilesteam.exe','pathofexile_x64steam.exe','pathofexile.exe',
        'pathofexile_x64.exe','pathofexileegs.exe','pathofexile_x64egs.exe'}

def playing():
    # POE1 uses some identical executable names. Match the installed game directory too.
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
            if item.name.lower() in GAME:
                handle=ctypes.c_void_p(kernel.OpenProcess(0x1000,False,item.pid))
                if handle:
                    try:
                        buf=ctypes.create_unicode_buffer(2048)
                        length=ctypes.c_uint32(len(buf))
                        if kernel.QueryFullProcessImageNameW(handle,0,buf,ctypes.byref(length)):
                            if Path(buf.value).parent.name.lower()=='path of exile 2':
                                return True
                    finally:
                        kernel.CloseHandle(handle)
            more=kernel.Process32NextW(snap,ctypes.byref(item))
        return False
    finally:
        kernel.CloseHandle(snap)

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

def main():
    kernel=ctypes.WinDLL('kernel32',use_last_error=True)
    kernel.CreateMutexW.restype=ctypes.c_void_p
    mutex=kernel.CreateMutexW(None,False,'Local\\AdvisorLiveMithrilborne')
    if not mutex or ctypes.get_last_error()==183:
        return
    if not BUILD.exists() or 'AdvisorSync' not in (PLANNER/'Modules/Main.lua').read_text(encoding='utf8'):
        ctypes.windll.user32.MessageBoxW(0,'Check Mithrilborne.xml and the PoB sync extension after updates.','Advisor',16)
        return
    latest=max([p for p in (LIVE,BUILD) if p.exists()],key=lambda p:p.stat().st_mtime_ns)
    shutil.copyfile(latest,PLANNER/'AdvisorLive.xml')
    write(PULSE,'0')
    write(STATUS,'Waiting for PoE2')
    if READY.exists():
        READY.replace(PLANNER/'advisor-previous.xml')
    child=subprocess.Popen([str(PLANNER/'Path of Building-PoE2.exe')],cwd=PLANNER,
                           env={**os.environ,'ADVISOR_LIVE':'1'})
    try:
        while child.poll() is None:
            try:
                active=playing() and not (PLANNER/'pause-sync.txt').exists()
                write(PULSE,str(int(time.time())) if active else '0')
                if READY.exists():
                    if active:
                        publish(READY,LIVE)
                        write(STATUS,'Saved '+time.strftime('%Y-%m-%d %H:%M:%S'))
                    else:
                        READY.replace(PLANNER/'advisor-previous.xml')
            except (OSError,ValueError,ET.ParseError,subprocess.SubprocessError):
                write(PULSE,'0')
                write(STATUS,'Paused · check the live snapshot and planner')
            time.sleep(3)
    finally:
        write(PULSE,'0')

if __name__=='__main__':
    main()
