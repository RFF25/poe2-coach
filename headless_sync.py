"""Refresh the followed character without opening the planner window.

Reuses the GGG login that the live planner's Path of Building saved in Settings.xml, downloads the
character from GGG's API, and imports it with the headless PoB engine (sync.lua). It runs only while
the planner is closed: GGG issues a new refresh token on every refresh, so the two must never both
hold the login. A refreshed token is written back to Settings.xml before anything else happens.
"""
import ctypes
import json
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from xml.etree import ElementTree as ET
import live_planner

ROOT = Path(__file__).resolve().parent
PLANNER = live_planner.PLANNER
SETTINGS = PLANNER / 'Settings.xml'
TOKEN_URL = 'https://www.pathofexile.com/oauth/token'
API = 'https://api.pathofexile.com/character/poe2/'
AGENT = 'Path of Building (Exiles Advisor headless sync)'
MARGIN = 300  # refresh when the access token has under five minutes left

class SyncError(Exception):
    """A reason to stop that the person can act on."""

def load_login(path=SETTINGS):
    try:
        accounts = ET.parse(path).getroot().find('Accounts')
    except (OSError, ET.ParseError) as err:
        raise SyncError(f'Could not read the planner settings: {err}')
    if accounts is None or not accounts.get('lastRefreshToken'):
        raise SyncError('Log in once in the live planner: Import/Export Build > Authorize.')
    try:
        expiry = int(float(accounts.get('tokenExpiry') or 0))
    except ValueError:
        expiry = 0
    return dict(token=accounts.get('lastToken', ''), refresh=accounts.get('lastRefreshToken'), expiry=expiry)

def save_login(login, path=SETTINGS):
    """Write the tokens back where PoB reads them, changing nothing else."""
    tree = ET.parse(path)
    accounts = tree.getroot().find('Accounts')
    accounts.set('lastToken', login['token'])
    accounts.set('lastRefreshToken', login['refresh'])
    accounts.set('tokenExpiry', str(login['expiry']))
    tmp = path.with_suffix('.tmp')
    tree.write(tmp, encoding='UTF-8', xml_declaration=True)
    tmp.replace(path)

def request(url, data=None, headers=None, opener=urllib.request.urlopen):
    req = urllib.request.Request(url, data=data, headers={'User-Agent': AGENT, **(headers or {})})
    try:
        with opener(req, timeout=30) as response:
            return response.read()
    except urllib.error.HTTPError as err:
        if err.code in (400, 401):
            raise SyncError('GGG refused the saved login. Log in again in the live planner.')
        if err.code == 429:
            raise SyncError(f"GGG asked to slow down. Try again in {err.headers.get('Retry-After', 'a few')} seconds.")
        raise SyncError(f'GGG answered {err.code}.')
    except (urllib.error.URLError, TimeoutError) as err:
        raise SyncError(f'Could not reach GGG: {err}')

def fresh(login, now=None, opener=urllib.request.urlopen):
    """Return a login whose access token is still good, refreshing it if needed."""
    now = time.time() if now is None else now
    if login['token'] and login['expiry'] > now + MARGIN:
        return login, False
    body = urllib.parse.urlencode(dict(client_id='pob', grant_type='refresh_token',
                                       refresh_token=login['refresh'])).encode()
    reply = json.loads(request(TOKEN_URL, body, opener=opener))
    return dict(token=reply['access_token'], refresh=reply['refresh_token'],
                expiry=int(now) + int(reply['expires_in'])), True

def download(name, login, opener=urllib.request.urlopen):
    body = request(API + urllib.parse.quote(name), headers={'Authorization': 'Bearer ' + login['token']},
                   opener=opener)
    char = json.loads(body).get('character') or {}
    if char.get('name') != name:
        raise SyncError(f'GGG did not return {name}. Check the name in .advisor/character.txt.')
    return body

def planner_open():
    """True while any Path of Building from the planner folder runs. It rewrites Settings.xml on exit."""
    exe=(PLANNER/'Path of Building-PoE2.exe').resolve()
    return any(path.resolve()==exe for path in live_planner.processes({'path of building-poe2.exe'}))

def hold():
    """Take the live planner's lock, so it can't start while the login is being refreshed."""
    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    kernel.CreateMutexW.restype = ctypes.c_void_p
    mutex = kernel.CreateMutexW(None, False, 'Local\\AdvisorLivePlanner')
    if not mutex or ctypes.get_last_error() == 183:
        raise SyncError('The live planner is open. It refreshes the character itself.')
    return mutex

def imported(xml, char, name):
    p = subprocess.run([str(Path(sys.executable).with_name('python.exe')), '-B', str(ROOT / 'pob_worker.py'), 'sync', name],
                       cwd=ROOT, input=xml + b'\0' + char, capture_output=True, timeout=180,
                       creationflags=subprocess.CREATE_NO_WINDOW)
    if p.returncode or b'ADVISOR_RESULT=' not in p.stdout:
        raise SyncError('The headless import failed: ' + p.stderr.decode('utf-8', 'replace').strip()[-300:])
    return p.stdout.split(b'ADVISOR_RESULT=', 1)[1].rstrip(b'\r\n')

def sync(locked=False):
    name = live_planner.chosen()
    if not name:
        raise SyncError('No character set. Put its name in .advisor/character.txt.')
    build = PLANNER / 'Builds' / (name + '.xml')
    live = build.parent / 'Live' / (name + '.xml')
    sources = [p for p in (live, build) if p.exists()]
    if not sources:
        raise SyncError(f'Save {name} in the live planner as Builds/{name}.xml first.')
    if not locked:
        hold()  # released when this process exits
    if planner_open():
        raise SyncError('Close Path of Building first. It saves its own copy of the login when it exits.')
    login, changed = fresh(load_login())
    if changed:
        save_login(login)  # GGG has already retired the old refresh token
    char = download(name, login)
    source = max(sources, key=lambda p: p.stat().st_mtime_ns)
    xml = imported(source.read_bytes(), char, name)
    stage = PLANNER / 'advisor-headless.xml'
    stage.write_bytes(xml)
    live_planner.publish(stage, live)
    return live

INTERVAL = 900  # one character download per 15 minutes of play, like the live planner
POLL = 5
ASK = PLANNER / 'refresh-request.txt'  # now.py --fresh writes this to ask for a refresh early
ASK_GAP = 60  # and never gets one within a minute of the last

def status(text):
    live_planner.write(live_planner.STATUS, text)

def tick(due, now):
    """One pass of the watcher. Returns when the next refresh is due."""
    if (PLANNER / 'pause-sync.txt').exists():
        return due
    asked = ASK.exists()
    if now < (due - INTERVAL + ASK_GAP if asked else due):
        return due
    if not asked and not live_planner.playing():
        return due
    if planner_open():
        status('Waiting · Path of Building is open')
        return due
    ASK.unlink(missing_ok=True)
    try:
        sync(locked=True)
        status('Saved ' + time.strftime('%Y-%m-%d %H:%M:%S') + ' (headless)')
    except SyncError as err:
        status('Headless refresh stopped · ' + str(err))
    except (OSError, ValueError, ET.ParseError, subprocess.SubprocessError) as err:
        status('Headless refresh failed · ' + str(err)[:200])
    return now + INTERVAL

def watch():
    """Refresh every 15 minutes while PoE2 runs, or when asked. Holds the live planner's lock the whole time."""
    hold()
    status('Headless refresh waiting for PoE2')
    due = 0
    while True:
        due = tick(due, time.time())
        time.sleep(POLL)

def main(args=sys.argv[1:]):
    try:
        if args == ['--watch']:
            watch()
        live = sync()
    except SyncError as err:
        print(err)
        status('Headless refresh stopped · ' + str(err))
        return 1
    stamp = time.strftime('%Y-%m-%d %H:%M:%S')
    status('Saved ' + stamp + ' (headless)')
    print(f'Saved {live} at {stamp}')
    return 0

if __name__ == '__main__':
    sys.exit(main())
