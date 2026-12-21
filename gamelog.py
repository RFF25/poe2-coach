"""Read events from the game's own log (Client.txt). Chat is never matched. Shared by now.py and the dashboard."""
import os
from pathlib import Path
import re

LOG = Path(os.getenv("POE2_LOG", r"C:\Program Files (x86)\Steam\steamapps\common\Path of Exile 2\logs\Client.txt"))

# Friendly names for known client IDs. Keep the raw ID available to inspect.
AREAS = {
    'G1_town': 'Clearfell Encampment', 'G1_1': 'The Riverbank', 'G1_2': 'Clearfell',
    'G1_3': 'The Mud Burrow', 'G1_4': 'The Grelwood', 'G1_5': 'The Red Vale',
    'G1_14': 'Manor Ramparts', 'G1_15': 'Ogham Manor',
    'G2_town': 'The Ardura Caravan', 'G2_1': 'Vastiri Outskirts',
    'G2_10_1': 'Mawdun Quarry', 'G2_10_2': 'Mawdun Mine',
    'G2_2': "Traitor’s Passage", 'G2_3': 'The Halani Gates',
    'G2_8': 'Deshar', 'G2_9_1': 'Path of Mourning', 'G2_9_2': 'The Spires of Deshar',
    'G3_town': 'Ziggurat Encampment', 'G4_town': 'Kingsmarch',
}
AREA = re.compile(r'Generating level (\d+) area "([\w-]+)"')
LEVEL = re.compile(r': ([^:<>]{1,40}) \(([^:()]{1,40})\) is now level (\d+)\.?')
DEATH = re.compile(r': ([^:<>]{1,40}) has been slain\.')
PASSIVE = re.compile(r'Successfully (un)?allocated passive skill id: ([\w-]+), name: (.{1,140})')
STAMP = re.compile(rb"^\d{4}/\d\d/\d\d \d\d:\d\d:\d\d ")
MARKERS = (b'LOG FILE OPENING', b'] Generating level ', b'] Closing game gracefully',
           b' is now level ', b' has been slain.', b'allocated passive skill id:')

def parse(line):
    if not any(s in line for s in MARKERS) or not STAMP.match(line):
        return
    text = line[20:].decode("utf-8", "replace").strip()
    if text == '***** LOG FILE OPENING *****':
        return 'open', '', '', 0
    _, sep, msg = text.partition('] ')
    if not sep:
        return
    if msg == 'Closing game gracefully':
        return 'close', '', '', 0
    if m := AREA.match(msg):
        return 'area', '', m[2], int(m[1])
    if m := PASSIVE.fullmatch(msg):
        return 'refund' if m[1] else 'passive', '', m[2]+'|'+m[3], 0
    if m := LEVEL.fullmatch(msg):
        return 'level', m[1], m[2], int(m[3])
    if m := DEATH.fullmatch(msg):
        return 'death', m[1], '', 0

def location(code):
    act = re.match(r'^(?:C_)?G(\d+)_', code)
    short = code.removeprefix('Conquerors_')
    name = AREAS.get(code, re.sub(r'(?<=[a-z])(?=[A-Z])',' ',short.replace('_',' ')) if not act else code)
    return dict(code=code, name=name, act=int(act[1]) if act else None)
