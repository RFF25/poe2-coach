"""Rank the worn gear by what a fair buy would add, and make trade site links that RF opens.

  python trade.py                    rank every slot, no links
  python trade.py --max 5            rank every slot with a link for each, up to 5 exalted (or the same value)
  python trade.py boots --max 5      one slot
  python trade.py boots --max 1 --currency divine
  python trade.py boots --max 1 --speed 25  boots with at least this much movement speed
  python trade.py boots --max 1 --speed 30 --level 52  shop ahead: what RF can wear at that level
  python trade.py boots --max 5 --aim 0.9   ask for more when a search finds hundreds
  python trade.py belt --max 2            belts, rings and amulets ask for two mods instead of a score
  python trade.py belt --max 1 --need "life regeneration=23" "maximum life=80" "cold resistance|lightning resistance=15"
                                            RF's own must-haves, no score. A word that fits several mods means any one of them

Nothing here contacts the trade site. The whole search is packed into the link, the way Path of Building does it,
and it opens in RF's own browser. GGG's terms forbid bots and data gathering on the site, so keep it that way.
"""
import argparse
import base64
import gzip
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
from urllib.parse import quote
from xml.etree import ElementTree as ET
import headless_sync
import now
import settings
import whatif

ROOT = Path(__file__).resolve().parent
SLOTS = now.SLOTS
MOST = 25     # The site refuses searches that are too complex. Path of Building budgets for about 30 stats.
# The engine assumes a full mana pool, so it likes these. RF runs dry in packs, and they'd drain it faster.
UNWANTED = {'#% of damage is taken from mana before life'}
SMALL = 10    # RF's rule in coach/goals.md: only suggest a buy when damage and survivability together gain this many percent.

def find(text):
    """'boots' -> 'Boots'. A bare 'ring' or 'weapon' means the first one."""
    wanted = ''.join(text.lower().split())
    return next((s for s in SLOTS if ''.join(s.lower().split()).startswith(wanted)), None) if wanted else None

def score(raw, slot):
    """Ask the engine about one slot. Runs below normal priority, because RF may be playing."""
    done = subprocess.run([str(Path(sys.executable).with_name('python.exe')), '-B', str(ROOT / 'pob_worker.py'),
                           '-4', str(SLOTS.index(slot) + 1)], cwd=ROOT, input=raw, capture_output=True, timeout=120,
                          creationflags=subprocess.CREATE_NO_WINDOW | subprocess.BELOW_NORMAL_PRIORITY_CLASS)
    if done.returncode:
        return dict(slot=slot, error=done.stderr.decode('utf-8', 'replace').strip().splitlines()[-1])
    return json.loads(done.stdout.split(b'ADVISOR_RESULT=')[-1].splitlines()[0])

def gain(row):
    """Percent of damage and survivability a fair buy still adds."""
    return row['fair']['damage'] + row['fair']['safe']

def wait(gained):
    """Levels until this slot is worth another look. RF set 3 to 5; the 20% line is a guess."""
    return 3 if gained >= 20 else 4 if gained >= SMALL else 5

def remember(name, rows, items, day, path=None):
    """Save when each scored slot is due again. now.py reads this. Slots that weren't scored keep their old entry."""
    path = path or now.CHECKS
    try:
        saved = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, ValueError):
        saved = {}
    mine = saved.setdefault(name, {})
    for row in rows:
        if 'fair' in row:
            mine[row['slot']] = dict(level=row['level'], date=day, gain=round(gain(row), 1),
                                     next=row['level'] + wait(gain(row)), item=items.get(row['slot'], ''))
    path.write_text(json.dumps(saved, indent=1), encoding='utf-8')

def least(row, aim=.5):
    """The weighted sum a result has to reach: what the worn item is worth, plus a share of what a fair buy adds."""
    worn = -row['blank']['score']
    return worn + max(0, row['fair']['sum'] - worn) * aim

def weights(mods):
    """(id, weight) for every mod, then the same mods from other sources while there is room, best mods first."""
    mods = [m for m in mods if m.get('template') not in UNWANTED]
    found = [(m['id'], m['weight']) for m in mods]
    found += [(i, m['weight']) for m in mods for i in m.get('also', [])]
    return found[:MOST]

def plain(mods, aim=.5):
    """The best mod, plus any one of the others worth at least half as much. Aim 0.5 asks for three quarters of a fair roll."""
    best, *rest = [m for m in mods if m['id'].startswith('explicit') and m.get('template') not in UNWANTED]
    ask = lambda m: {'id': m['id'], 'value': {'min': int(m['amount'] * (1 + aim) / 2)}}
    rest = [ask(m) for m in rest if m['gain'] >= best['gain'] / 2]
    return [{'type': 'and', 'filters': [ask(best)]}, *([{'type': 'count', 'value': {'min': 1}, 'filters': rest}] if rest else [])]

def insist(mods, needs):
    """Must-haves RF picked: 'maximum life=80'. A word that fits several mods, such as 'resistance=15', means any one of them.
    So does a bar: 'cold|lightning=15'."""
    groups = []
    for need in needs:
        text, _, least = need.rpartition('=')
        fits = [m for m in mods if m['id'].startswith('explicit') and text and any(t in m['template'] for t in text.lower().split('|'))]
        ids = [i for m in fits for i in (m['id'], *m.get('also', []))]
        if not ids or not least.isdigit():
            raise ValueError(f"'{need}' fits no useful mod here. Write it like 'maximum life=80'.")
        groups.append({'type': 'count', 'value': {'min': 1}, 'filters': [{'id': i, 'value': {'min': int(least)}} for i in ids]})
    return groups

def query(row, price, currency=None, aim=.5, rare=False, simple=False, needs=()):
    """The search itself, in the trade site's own format. No currency means exalted orbs or the same value in others."""
    cost = {'max': int(price) if price == int(price) else price}
    if currency:
        cost['option'] = currency
    # Belts, rings and amulets never need attributes. Both belt searches that asked for a limit came back empty.
    wear = {} if row['category'].startswith('accessory') else row['wear']
    filters = {
        'type_filters': {'filters': {'category': {'option': row['category']}}},
        'req_filters': {'filters': {'lvl': {'max': row['level']}, **{k: {'max': v} for k, v in wear.items()}}},
        'trade_filters': {'filters': {'price': cost}},
    }
    if rare:
        filters['type_filters']['filters']['rarity'] = {'option': 'rare'}
    if row.get('physical'):  # any damage type counts, so an elemental sword isn't hidden
        filters['equipment_filters'] = {'filters': {'dps': {'min': round(row['physical'])}}}
    for group in filters.values():
        group['disabled'] = False  # the site still shows them unticked, but RF confirmed they apply
    return {
        'status': {'option': 'securable'},  # instant buyout: no whispering to sellers
        'stats': [
            *(insist(row['mods'], needs) if needs else plain(row['mods'], aim) if simple else [
                {'type': 'weight', 'value': {'min': round(least(row, aim), 1)},
                 'filters': [{'id': i, 'value': {'weight': round(w, 3)}} for i, w in weights(row['mods'])]}]),
            *({'type': 'count', 'value': {'min': 1},
               'filters': [{'id': i, 'value': {'min': m['min']}} for i in [m['id'], *m.get('any', [])]]} for m in row['must']),
        ],
        'filters': filters,
    }

def link(league, search):
    packed = base64.urlsafe_b64encode(gzip.compress(json.dumps(search, separators=(',', ':')).encode(), mtime=0))
    return f"https://www.pathofexile.com/trade2/search/poe2/{quote(league, safe='')}/{packed.decode()}"

def faster(row, speed):
    """Raise the movement speed a pair of boots must have."""
    for m in row.get('must', []):
        if m['text'] == '#% increased movement speed':
            m['min'] = max(m['min'], speed)
    return row

def reason(row):
    fair = row['fair']
    heals = f", counting {fair['heal']:+.0f} life a second," if abs(fair.get('heal', 0)) >= 1 else ''
    text = (f"{row['slot']}: replace {row['worn']}. A fair rare is about {fair['damage']:+.0f}% boss damage and "
            f"{fair['safe']:+.0f}% survivability{heals} ({', '.join(fair['lines'])}).")
    if row.get('switch'):
        name = {'Str': 'Strength', 'Dex': 'Dexterity'}
        text += ' First switch {} attribute passive{} from {} to {}.'.format(
            row['switch']['count'], 's' if row['switch']['count'] > 1 else '', name[row['switch']['from']], name[row['switch']['to']])
    if row['must']:
        text += ' Must have ' + ' and '.join(m['text'].replace('#', str(m['min'])).replace(' to ', ' ') for m in row['must']) + '.'
    return text + (' Not worth a trip.' if gain(row) < SMALL else '')

def main(args=None):
    sys.stdout.reconfigure(encoding='utf-8')
    ask = argparse.ArgumentParser(description='Rank gear slots and make trade links.')
    ask.add_argument('slot', nargs='*', help='one slot, such as boots or ring 2. Leave out for all of them.')
    ask.add_argument('--max', type=float, help='price ceiling. Without it there are no links.')
    ask.add_argument('--currency', help='exalted, divine, chaos... Leave out for exalted orbs or the same value.')
    ask.add_argument('--aim', type=float, default=.5, help='how much of a fair buy to demand. 0.5 is half. Raise it when a search finds hundreds.')
    ask.add_argument('--speed', type=int, default=0, help='least movement speed on boots. 30 needs level 52, 35 needs level 65.')
    ask.add_argument('--level', type=int, help='shop ahead for this level. Leave out for the level in the save.')
    ask.add_argument('--simple', action='store_true', help='ask for two mods instead of a score. Belts, rings and amulets always do: scored belt searches came back empty.')
    ask.add_argument('--need', nargs='+', default=[], help="must-haves instead of a score, such as 'maximum life=80'. Needs one slot.")
    ask.add_argument('--rare', action='store_true', help='yellow items only. Leave it off unless RF asks, so uniques show up.')
    got = ask.parse_args(args)
    slot = find(' '.join(got.slot))
    if got.slot and not slot:
        ask.error(f"No slot called {' '.join(got.slot)}. Try: {', '.join(SLOTS)}")
    if got.max is not None and got.max <= 0:
        ask.error('The price ceiling has to be above zero.')
    name = settings.character() or headless_sync.live_planner.chosen()
    live = headless_sync.PLANNER / 'Builds/Live' / f'{name}.xml'
    if not live.exists():
        print(f'No save for {name}. Run: python now.py --fresh')
        return 1
    raw = live.read_bytes()
    root = ET.fromstring(raw)
    league = (root.find('Import').get('lastLeague') if root.find('Import') is not None else '') or ''
    if got.max and not league:
        print('The save does not name a league, so there can be no link. Run: python now.py --fresh')
        return 1
    print(f"{name}, level {root.find('Build').get('level')}, {league}. Save: {datetime.fromtimestamp(live.stat().st_mtime):%Y-%m-%d %H:%M}")
    if got.level:
        root.find('Build').set('level', str(got.level))
        raw = ET.tostring(root, encoding='utf-8')
        print(f'Shopping ahead for level {got.level}.')
    raw = whatif.configure(raw, None, 'boss', now.penalty(now.events(name)))
    with ThreadPoolExecutor(4) as pool:
        rows = list(pool.map(lambda s: score(raw, s), [slot] if slot else SLOTS))
    rows = [faster(row, got.speed) for row in rows]
    if not got.level:  # a search ahead isn't a check at today's level
        remember(name, rows, now.worn(root), f'{datetime.now():%Y-%m-%d}')
    rows.sort(key=lambda r: -r['fair']['score'] if 'fair' in r else 999)
    for n, row in enumerate(rows, 1):
        if 'error' in row:
            print(f"\n{row['slot']}: could not score it. {row['error']}")
            continue
        print(f'\n{n}. {reason(row)}' if not slot else f'\n{reason(row)}')
        if got.max and row['mods']:
            print('   ' + link(league, query(row, got.max, got.currency, got.aim, got.rare,
                                              got.simple or row['category'].startswith('accessory'), got.need)))
    return 0

if __name__ == '__main__':
    sys.exit(main())
