"""Read-only PoE2 log adapter and local second-screen API."""
import json
import os
from pathlib import Path
import re
import sqlite3
import threading
import time

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import FileResponse, Response
from starlette.middleware.trustedhost import TrustedHostMiddleware
from trials import Trial
import settings
import whatif

ROOT = Path(__file__).resolve().parent
LOG = Path(os.getenv("POE2_LOG", r"C:\Program Files (x86)\Steam\steamapps\common\Path of Exile 2\logs\Client.txt"))
DATA = Path(os.getenv("ADVISOR_DATA", ROOT / ".advisor"))
DOCS = [Path.home() / "OneDrive/Documents", Path.home() / "Documents"]
if os.name == 'nt':
    import winreg
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Explorer\Shell Folders") as key:
        DOCS.insert(0, Path(winreg.QueryValueEx(key, "Personal")[0]))
PLANS = Path(os.getenv("POE2_BUILDS", next((p for d in DOCS if
                (p := d / "My Games/Path of Exile 2/BuildPlanner").exists()), DOCS[0] / "My Games/Path of Exile 2/BuildPlanner")))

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

class Journal:
    """Persist only whitelisted game events and a resumable file cursor."""
    def __init__(self, path, db):
        self.path = path
        self.db = sqlite3.connect(db, check_same_thread=False)
        self.db.row_factory = sqlite3.Row
        self.db.executescript("""
          CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY, stamp TEXT, kind TEXT, player TEXT, detail TEXT, n INTEGER,
            UNIQUE(stamp,kind,player,detail,n));
          CREATE TABLE IF NOT EXISTS cursor (slot INTEGER PRIMARY KEY, source TEXT, offset INTEGER, anchor TEXT);
          CREATE TABLE IF NOT EXISTS profiles (
            player TEXT PRIMARY KEY, revision INTEGER NOT NULL, payload TEXT NOT NULL);
        """)
        self.version = self.db.execute("SELECT count(*) FROM events").fetchone()[0]
        self.cache = {}
        self.modified = 0
        self.error = ''

    def refresh(self):
        import hashlib
        def anchor(f, pos):
            f.seek(max(0, pos-96))
            return hashlib.sha256(f.read(pos-f.tell())).hexdigest()
        try:
            with self.path.open('rb') as f, self.db:
                stat = os.fstat(f.fileno())
                self.modified = stat.st_mtime
                source = f'passives-v1:{self.path}:{stat.st_ino}'
                last = self.db.execute('SELECT * FROM cursor').fetchone()
                self.error = ''
                offset = 0
                if (last and last['source'] == source and last['offset'] <= stat.st_size
                        and anchor(f, last['offset']) == last['anchor']):
                    offset = last['offset']
                    if offset == stat.st_size:
                        return
                f.seek(offset)
                initial = self.db.total_changes
                for raw in f:
                    if not raw.endswith(b'\n'):
                        break
                    offset += len(raw)
                    if event := parse(raw):
                        stamp = raw[:19].decode().replace('/', '-').replace(' ', 'T')
                        self.db.execute("INSERT OR IGNORE INTO events(stamp,kind,player,detail,n) VALUES(?,?,?,?,?)",
                                        (stamp, *event))
                added = self.db.total_changes - initial
                self.db.execute("INSERT OR REPLACE INTO cursor VALUES(1,?,?,?)",
                                (source, offset, anchor(f, offset)))
            if added:
                self.version += added
                self.cache.clear()
        except OSError as exc:
            self.error = f'Cannot read Client.txt ({type(exc).__name__}). Retrying.'

    def snapshot(self, player):
        if player in self.cache:
            return self.cache[player]
        names, sessions = {}, []
        rows = self.db.execute("SELECT * FROM events ORDER BY stamp,id").fetchall()
        for row in rows:
            if row['player']:
                names[row['player']] = row['detail'] or names.get(row['player'], '')
        if player not in names:
            pinned = settings.character()
            player = pinned if pinned in names else next(reversed(names), '')
        level, cls, last_area, last_seen = None, '', {}, None
        fight, peak = None, 0
        current = None
        for row in rows:
            kind, stamp = row['kind'], row['stamp']
            if row['player'] and row['player'] != player:
                continue
            if kind == 'open' or current is None:
                last_area = {}
                current = dict(id=row['id'], start=stamp, end=stamp, closed=False, events=[])
                sessions.append(current)
            current['end'] = stamp
            e = dict(t=stamp, kind=kind)
            if kind == 'area':
                last_area = dict(**location(row['detail']), level=row['n'], t=stamp)
                e.update(last_area)
            elif kind in ('passive','refund'):
                e['node'],e['name']=row['detail'].split('|',1)
                if current['events'] and current['events'][-1].get('node')==e['node'] and current['events'][-1]['kind']==kind:
                    continue
            elif kind in ('level', 'death'):
                last_seen = stamp
                if kind == 'level' and level is not None and row['n'] <= level:
                    fight, peak = None, 0  # The name was reused for a new character.
                # Areas are client-wide. Only a named event proves this character was there.
                if last_area and not re.search('town|hideout|camp(site|$)', last_area['code'], re.I):
                    fight, peak = last_area, max(peak, last_area['level'])
                if kind == 'level':
                    level, cls = row['n'], row['detail']
                    e['level'] = level
            current['events'].append(e)
            if kind == 'close':
                current['closed'] = True
                current = None
        result = dict(player=player, players=names, level=level, cls=cls, seen=last_seen,
                      scene=dict(area=fight['name'], level=fight['level'], act=whatif.act_for(peak)) if fight else None,
                      area=last_area, sessions=list(reversed(sessions)))
        self.cache[player] = result
        return result

    def profile(self, player):
        row = self.db.execute('SELECT revision,payload FROM profiles WHERE player=?', (player,)).fetchone()
        if not row:
            return dict(revision=0, profile=None)
        return dict(revision=row['revision'], profile=json.loads(row['payload']))

    def store_profile(self, player, revision, profile):
        payload = json.dumps(profile, ensure_ascii=False, allow_nan=False, separators=(',', ':'))
        with self.db:
            if revision == 0:
                write = self.db.execute('INSERT OR IGNORE INTO profiles VALUES(?,1,?)', (player,payload))
            else:
                write = self.db.execute('UPDATE profiles SET payload=?,revision=revision+1 WHERE player=? AND revision=?',
                                        (payload,player,revision))
            if not write.rowcount:
                raise HTTPException(409, 'Newer experiments exist. Reload before editing.')
        return revision + 1

def readable(gem):
    raw = gem['id'].split('/')[-1]
    raw = re.sub(r'^(?:Unique)?(?:Skill|Support)Gem', '', raw)
    return re.sub(r'(?<=[a-z])(?=[A-Z])', ' ', raw).replace(' Of ', ' of ')

def build(file):
    b = json.loads(file.read_text(encoding='utf-8-sig'))
    targets = []
    for kind, group in [('Skill', 'skills'), ('Gear', 'inventory_slots')]:
        for i, entry in enumerate(b.get(group, [])):
            lo, hi = entry.get('level_interval') or [None, None]
            if lo is not None and not (isinstance(lo, int) and isinstance(hi, int) and 0 <= lo <= hi):
                raise ValueError('Invalid level interval')
            if kind == 'Skill':
                name = readable(entry)
                details = [readable(s) for s in entry.get('support_skills', [])]
            else:
                parts = (entry.get('additional_text') or '').splitlines()
                name = parts[0] if parts else entry.get('inventory_id', 'Equipment')
                details = parts[1:]
            targets.append(dict(kind=kind, name=name, details=details, lo=lo, hi=hi,
                                key=f"{kind}-{entry.get('inventory_id', '')}-{name}-{lo}-{i}"))
    return dict(file=file.name, name=b.get('name', file.stem).removeprefix('Default - '),
                author=b.get('author',''), passives=len(b.get('passives', [])), targets=targets)

def load_plans(folder):
    plans, errors = [], []
    for file in sorted(folder.glob('*.build')):
        try:
            plans.append(build(file))
        except (OSError, ValueError, KeyError, TypeError, AttributeError, IndexError):
            errors.append(file.name)
    return plans, errors

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=['127.0.0.1', 'localhost'])
lock = threading.Lock()
journal = None
last_request = time.monotonic()
last_poll = None
trial_lock = threading.Lock()
trial = None

@app.api_route('/api/memory', methods=['GET','PUT'])
async def memory(request: Request, response: Response, player: str, revision: int = 0):
    if request.headers.get('x-advisor') != 'memory' or not player or len(player)>40:
        raise HTTPException(403)
    response.headers['Cache-Control'] = 'no-store'
    if request.method == 'PUT':
        if request.headers.get('origin') != str(request.base_url).rstrip('/'):
            raise HTTPException(403)
        profile = await request.json()
        if (not isinstance(profile,dict) or not isinstance(profile.get('pair'),list)
                or len(profile['pair'])!=2 or not isinstance(profile.get('trials'),list)
                or not isinstance(profile.get('scenarios'),list)):
            raise HTTPException(422)
    with lock:
        if journal is None:
            raise HTTPException(503)
        if request.method == 'GET':
            return journal.profile(player)
        return dict(revision=journal.store_profile(player,revision,profile))

@app.post('/api/trial/{action}')
def trial_control(action: str, request: Request, response: Response,
                  token: str = '', images: bool = False):
    global trial
    if (request.headers.get('origin') != str(request.base_url).rstrip('/') or
            request.headers.get('x-advisor') != 'trial'):
        raise HTTPException(403)
    response.headers['Cache-Control'] = 'no-store'
    with trial_lock:
        if action == 'arm':
            if trial and not trial.stop.is_set():
                raise HTTPException(409, 'Another trial is armed. Cancel it or wait for expiry.')
            if trial:
                trial.cancel()
            trial = Trial(images)
            trial.start()
            return trial.status()
        if not trial or trial.id != token:
            raise HTTPException(404, 'Trial is no longer available.')
        if action == 'status':
            return trial.status()
        if action == 'finish' and len(trial.times) == 2:
            result = dict(**trial.status(), frames=trial.frames.copy())
        elif action == 'cancel':
            result = {}
        else:
            raise HTTPException(400)
        trial.cancel()
        trial = None
        return result

@app.get('/api/state')
def state(player: str = '', version: str = ''):
    global journal, last_request, last_poll
    with lock:
        last_request = time.monotonic()
        if version:
            last_poll = last_request
        if journal is None:
            DATA.mkdir(parents=True, exist_ok=True)
            journal = Journal(LOG, DATA/'journal.sqlite')
        journal.refresh()
        data = journal.snapshot(player)
        plans, errors = load_plans(PLANS)
        latest = next(iter(data['sessions']), None)
        status = ('missing' if journal.error else 'waiting' if not latest else
                  'closed' if latest['closed'] else
                  'idle' if time.time() - journal.modified > 180 else 'active')
        token = str(hash((journal.version, data['player'], status, journal.error, str(plans), str(errors))))
        if version == token:
            return Response(status_code=204, headers={'Cache-Control':'no-store'})
        return dict(**data, builds=plans, errors=errors, status=status, version=token,
                    error=journal.error, log=str(LOG), folder=str(PLANS))

ENEMIES = ('boss', 'normal', 'pob')

def scene_for(name):
    """Where this saved character last levelled or died, if the log knows the name."""
    with lock:
        if journal is None:
            return None
        known = next((p for p in journal.snapshot(name)['players'] if p.lower()==name.lower()), None)
        return journal.snapshot(known)['scene'] if known else None

@app.get('/api/snapshots')
def snapshots():
    return sorted((meta for _,_,meta in whatif.saves(DOCS)),key=lambda m:m['stamp'],reverse=True)

@app.get('/api/compare')
def compare(request: Request, uid: str, group: int=0, slot: int=0, enemy: str='boss'):
    if request.headers.get('x-advisor')!='compare' or enemy not in ENEMIES or not -1<=group<=200 or not 0<=slot<=10 or (group==-1 and slot not in (1,2,3,4,5)):
        raise HTTPException(400)
    return whatif.compare(DOCS,uid,group,slot,enemy,scene_for)

@app.get('/api/survival')
def survival(request: Request, player: str, enemy: str='boss'):
    if request.headers.get('x-advisor')!='compare' or enemy not in ENEMIES or not 0<len(player)<=40:
        raise HTTPException(400)
    return whatif.survival(DOCS,player,enemy,scene_for)

@app.get('/api/plan')
def plan(request: Request, player: str, tier: int=2, enemy: str='boss', guide: str=''):
    if request.headers.get('x-advisor')!='compare' or enemy not in ENEMIES or not 0<len(player)<=40 or tier not in (1,2,3,4,5):
        raise HTTPException(400)
    # Match against listed guides only, so the name can never reach another file.
    file = next((f for f in PLANS.glob('*.build') if f.name==guide), None)
    try:
        ids = {p['id'] for p in json.loads(file.read_text(encoding='utf-8-sig')).get('passives', [])} if file else set()
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        ids = set()
    return whatif.plan(DOCS,player,tier,enemy,scene_for,ids)

@app.get('/health')
def health():
    global last_request
    last_request = time.monotonic()
    return {'service':'exile-advisor-v1', 'batch':True, 'lab':True, 'insights':True, 'play':True, 'whatif':True, 'plan':True, 'seconds_since_dashboard_poll':
            round(time.monotonic() - last_poll, 2) if last_poll else None}

@app.get('/')
@app.get('/{asset}')
def files(asset: str='index.html'):
    if asset not in ('index.html','app.js','style.css','dusk.svg','model.js','lab.js','lab.css','learning.js','insights.js','insights.css','play.js','play.css','whatif.js','whatif.css','survival.js','build.js','build.css'):
        raise HTTPException(status_code=404)
    return FileResponse(ROOT/'web'/asset, headers={'Cache-Control':'no-cache',
        'Content-Security-Policy':"default-src 'self'; img-src 'self' data:; object-src 'none'; frame-ancestors 'none'; base-uri 'none'"})

if __name__ == '__main__':
    import uvicorn
    server = uvicorn.Server(uvicorn.Config(app, host='127.0.0.1', port=int(os.getenv('ADVISOR_PORT','8765')),
                                          access_log=False, log_config=None))
    def watch_tabs():
        global trial
        while not server.should_exit:
            time.sleep(10)
            with trial_lock:
                if trial and trial.stop.is_set() and time.monotonic()-(trial.times or [trial.armed])[-1]>30:
                    trial.cancel()
                    trial = None
            if time.monotonic() - last_request > 300:
                server.should_exit = True
    threading.Thread(target=watch_tabs, daemon=True).start()
    server.run()
