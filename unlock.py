"""Which support to add next, and in which skill. The Build tab's "Next unlock" card and the coach both read this.

  python unlock.py          the answer for the newest save
  python unlock.py --json   the same as data

One run takes under a minute at low priority. The answer is kept until the save or the scoring changes.
"""
import hashlib
import json
import math
import re
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT), str(ROOT / 'plan_search')]
import engine
import headless_sync
import profiles
import now
import settings
import whatif

KEPT = engine.DATA / 'next-unlock.json'
SOURCES = ('unlock.py', 'plan_search/engine.lua', 'plan_search/profiles.py', 'sequence.lua', 'healing.lua')
SCRAP = 5      # Seconds of healing that count as extra life. By hand: the engine can't fight back.
LEAST = .005   # Under half a percent is noise.
WORTH = .03   # A new socket costs an orb and a gem, so its support has to add at least this much.
TIE = .05      # Simulated gaps this small don't settle anything, so a swap has to beat it.
SHORTER = {'Concentrated Area'}  # Halves the skill's reach, which the boss fight can't see, so it loses ties.
# What the engine can't score, so these are picked by hand and shown first. The reasons are in coach/build.md, Gems and Mana.
# Each one shows until it's socketed, while the support it replaces is still there. No `out` means it goes in an open socket,
# so it shows while the skill has fewer supports than `sockets`.
HAND = (
    dict(skill='Parry', name='Shattering Parry', tier=1, out=None, sockets=4, gain='up to +18% boss damage',
         why='One parry strips a map boss of its armour, and it takes 25% more physical damage from hits for 15 seconds.'),
    dict(skill='Parry', name='Prolonged Duration II', tier=3, out='Brutality I', gain='More time to land Bloodied Blade after a parry',
         why='Missing that window costs about a quarter of your damage in the first 10 seconds. Check that the Parried time on the tooltip goes up from 2 seconds. If it does not, put Brutality back.'),
    dict(skill='Herald of Blood', name='Bounty', tier=2, out=None, sockets=3, gain='15 flask and charm charges for each explosion kill',
         why='A drink from either flask costs about 10, so one kill a pack keeps life, mana and charms topped up.'),
    dict(skill='War Banner', name='Glorious Carnage', tier=1, out=None, sockets=3, gain='The banner fills about a quarter faster in packs',
         why='Every kill adds 1 Glory. It does nothing on a boss alone.'),
    dict(skill='Intimidate', name='Reprieve', tier=3, out=None, sockets=4, gain='Slows everything near you by 40% for 1 second',
         why='It covers the shout, when you can barely move. Every second shout at most.'),
    dict(skill='Bloodied Blade', name='Open Wound', tier=1, out='Brutality II', gain='about +12% boss damage, same mana',
         why='Bosses take 15% more physical damage from everything while this skill keeps them Bleeding. Level 1 does as much as level 5.'),
    dict(skill='Blade Conduit', name='Deliberation', tier=3, out='Elemental Penetration', gain='+20% hit in packs, less mana',
         why='Elemental Penetration does nothing to ordinary pack enemies. You move slower during the cast.'),
    dict(skill='Bloodied Blade', name='Rage II', tier=4, out='Rage I', gain='Keeps your Rage full now that Wings of Caelyn is off',
         why='Your old helmet made about 40% of your Rage. Rage III takes this socket much later, after Heft and Close Combat II.'),
    dict(skill='Blade Conduit', name='Innervate', tier=1, out='Close Combat I', gain='+22% Charged Slash while it is up',
         why='Suits an occasional opener: Shocking an enemy with Blade Conduit adds lightning damage to your attacks for 5 seconds. If its buff icon rarely shows in big packs, use Deliberation (level 3) instead.'),
)
NOT_BETTER = {'Open Wound II'}  # Only lengthens a bleed that already outlasts the loop.
COLORS = ('Strength', 'Dexterity', 'Intelligence')

def worth(v, life):
    """One number to rank by: boss damage, pack damage and survival count the same."""
    return v['boss'] + v['pack'] + v['regen'] * SCRAP / life - (TIE if v['name'] in SHORTER else 0)

def switch(v, report):
    """RF moves attribute passives between Strength and Dexterity freely, 5 points each. What to move first, in words."""
    spare = [have - need for need, have in zip(v['need'], report['have'])]
    for to, other in ((0, 1), (1, 0)):
        count = math.ceil(-spare[to] / 5)
        if spare[to] < 0 and spare[other] >= 5 * count:
            return to, f"switch {count} attribute passive{'s' if count > 1 else ''} from {COLORS[other]} to {COLORS[to]}"
    return None, ''

def lacks(v, report):
    """What stops RF using it today, in words."""
    covered = switch(v, report)[0]
    short = [f'{need - have:.0f} more {name}' for i, (need, have, name) in enumerate(zip(v['need'], report['have'], COLORS)) if need > have and i != covered]
    if v['spirit'] < 0:
        short.append(f"{-v['spirit']:.0f} more Spirit")
    return ' and '.join(short)

def best(rows, kind, report, count, least=LEAST):
    """The best pick for each skill, best skill first. Healing auras don't stack, so each support is suggested once."""
    options = [dict(v, skill=r['name'], free=bool(r.get('weapon')), slot=len(r['supports']) + 1, shorter=v['name'] in SHORTER, lacks=lacks(v, report), first=switch(v, report)[1],
                    worth=worth(v, report['life'])) for r in rows for v in r[kind]]
    # Healing isn't a simulated gap, so the margin of error doesn't apply to it.
    options = [v for v in options if v['worth'] > (LEAST if v['regen'] else least)]
    options.sort(key=lambda v: (-v['worth'], v['skill'], v['name']))
    picked, blocked = [], None
    for v in options:
        if v['lacks']:
            blocked = blocked or v
        elif len(picked) < count and all(v['skill'] != p['skill'] and not (v['regen'] and v['name'] == p['name']) for p in picked):
            picked.append(v)
    for p in picked:
        # RF may not have a high enough uncut gem, so name the best lower one that still does half the job.
        lower = (v for v in options if v['skill'] == p['skill'] and v['tier'] < p['tier'] and not v['lacks'] and v['worth'] >= p['worth'] / 2
                 and not v['regen'])
        p['cheaper'] = next((dict(v) for v in lower), None)
    picked.sort(key=lambda p: p['free'])  # The skill to spend the orb on comes first; a slot that opens by itself comes last.
    # Something better that only needs an attribute is worth knowing about.
    if blocked and picked and blocked['worth'] <= max(p['worth'] for p in picked):
        blocked = None
    return dict(picks=picked, blocked=blocked)

def by_hand(rows):
    """The hand picks RF hasn't done yet."""
    held = {r['name']: r['supports'] for r in rows}
    def due(h, has):
        return h['name'] not in has and (h['out'] in has if h['out'] else len(has) < h['sockets'])
    return [h for h in HAND if h['skill'] in held and due(h, held[h['skill']])]

def next_version(name):
    """Heft I to Heft II, and so on. Supports without a number are left alone."""
    found = re.fullmatch(r'(.+) (I|II)', name)
    return f"{found[1]} {found[2]}I" if found else None

def support_data():
    """Each support's uncut level and Spirit cost, from the planner's game data."""
    tiers, spirit = {}, {}
    text = (headless_sync.PLANNER / 'Data/Gems.lua').read_text(encoding='utf-8')
    for block in re.split(r'\n\t\["', text):
        name, tier = re.search(r'\bname = "([^"]+)"', block), re.search(r'\bTier = (\d+)', block)
        if name and tier:
            tiers[name[1]] = int(tier[1])
    for file in (headless_sync.PLANNER / 'Data/Skills').glob('sup_*.lua'):
        for block in re.split(r'\nskills\["', file.read_text(encoding='utf-8')):
            name, cost = re.search(r'\bname = "([^"]+)"', block), re.search(r'spiritReservationFlat = (\d+)', block)
            if name and cost:
                spirit[name[1]] = int(cost[1])
    return tiers, spirit

def socketed(raw):
    """Every skill in the save with its supports. A granted skill is listed twice, once empty, so the full one is kept."""
    held = {}
    for skill in whatif.checked(raw).iter('Skill'):
        gems = [g.get('nameSpec') for g in skill.findall('Gem')]
        if gems and len(gems) > len(held.get(gems[0], [])):
            held[gems[0]] = gems[1:]
    return [dict(name=name, supports=supports) for name, supports in held.items()]

def upgrades(raw, spare, data):
    """Every socketed support with a higher version, on every skill. The engine skips some skills, so this reads the save itself."""
    tiers, spirit = data
    out = []
    for skill in whatif.checked(raw).iter('Skill'):
        gems = [g.get('nameSpec') for g in skill.findall('Gem')]
        for name in gems[1:]:
            better = next_version(name)
            if better in tiers and better not in NOT_BETTER and spirit.get(better, 0) - spirit.get(name, 0) <= spare:
                out.append(dict(skill=gems[0], name=better, tier=tiers[better], out=name, gain='The same support, one version higher',
                                why='A small upgrade in the same socket.'))
    return out

def shape(report):
    """Turn every measured support into what the card shows."""
    slots = {}
    for row in report['rows']:
        slots.setdefault(len(row['supports']) + 1, []).append(row)
    swap = best(report['rows'], 'swap', report, 2, TIE)
    # Healing that fits in a socket RF already has shouldn't cost an orb, and it uses up Spirit.
    healing = [v for v in swap['picks'] if v['regen']]
    used = sum(report['spirit'] - v['spirit'] for v in healing)
    def opened(slot):
        rows = [dict(r, add=[dict(v, spirit=v['spirit'] - (used if v['spirit'] < report['spirit'] else 0)) for v in r['add'] if not (healing and v['regen'])])
                for r in slots.get(slot, [])]
        return best(rows, 'add', report, 3, WORTH)
    # The engine leaves some skills out of its rows, so hand picks go by the save.
    hand = by_hand(report.get('held', report['rows']))
    replaced = {(h['skill'], h['out']) for h in hand}
    hand += [u for u in report.get('upgrades', []) if (u['skill'], u['out']) not in replaced]
    return dict(level=report['level'], unscored=report['unscored'], hand=hand, third=opened(3), fourth=opened(4), swap=swap)

def measure(raw, loss=None):
    level = int(whatif.checked(raw).find('Build').get('level'))
    today = dict(level=level, enemy=level, penalty=-10 * (whatif.act_for(level) - 1) if loss is None else loss, gem=None, planned=False, mods=[])
    xml, taken = profiles.build(today, raw)
    report = engine.Engine(xml)._ask('SUPPORTS', taken, None, 0, None)
    report['held'] = socketed(raw)
    report['upgrades'] = upgrades(raw, report['spirit'], support_data())
    return shape(report)

def answer(raw):
    loss = now.penalty(now.events(settings.character() or headless_sync.live_planner.chosen()))
    key = hashlib.sha256(str(loss).encode() + raw + b''.join((ROOT / f).read_bytes() for f in SOURCES)).hexdigest()
    try:
        kept = json.loads(KEPT.read_text(encoding='utf-8'))
        if kept['key'] == key:
            return kept['answer']
    except (OSError, ValueError, KeyError):
        pass
    found = measure(raw, loss)
    KEPT.write_text(json.dumps(dict(key=key, answer=found)), encoding='utf-8')
    return found

def gains(v):
    said = [f"{v[k]:+.0%} {name}" for k, name in (('boss', 'boss damage'), ('pack', 'pack damage')) if abs(v[k]) >= .005]
    return ', '.join(said + ([f"{v['regen']:+.0f} life a second"] if v['regen'] else []))

def lines(a):
    def say(v):
        swap = f" in place of {v['out']}" if v.get('out') else ''
        mana = f" Mana {v['manaWas']:.0f} to {v['mana']:.0f}." if v.get('mana') and abs(v['mana'] - v['manaWas']) >= 1 else ''
        free = ' Opens by itself at level 64.' if v['free'] and not swap else ''
        first = f" First {v['first']}." if v.get('first') else ''
        return f"{v['skill']}: {v['name']} (level {v['tier']} uncut support){swap}, {gains(v)}.{mana}{free}{first}"
    if a['hand']:
        yield 'FIRST, BY HAND (the engine can\'t score these)'
    for h in a['hand']:
        yield f"  {h['skill']}: {h['name']} (level {h['tier']} uncut support) {'in place of ' + h['out'] if h['out'] else 'in the open socket'}, {h['gain']}. {h['why']}"
    for title, group in (('THIRD SLOT', a['third']), ('SWAP NOW, NO NEW SLOT', a['swap']), ('FOURTH SLOT', a['fourth'])):
        yield title
        if not group['picks']:
            yield '  nothing big enough to be worth it'
        for v in group['picks']:
            yield '  ' + say(v)
            if v['cheaper']:
                yield '    Or cheaper: ' + say(v['cheaper']) + (' Half the reach.' if v['cheaper']['shorter'] else '')
        if group['blocked']:
            yield f"  {'Better' if group['picks'] else 'Worth it'}, but needs {group['blocked']['lacks']}: {say(group['blocked'])}"
    yield f"Not scored: {', '.join(a['unscored'])}"

def main(args=sys.argv[1:]):
    sys.stdout.reconfigure(encoding='utf-8')
    if '--stdin' in args:
        raw = sys.stdin.buffer.read()
    else:
        name = settings.character() or headless_sync.live_planner.chosen()
        live = headless_sync.PLANNER / 'Builds/Live' / f'{name}.xml'
        if not live.exists():
            print(f'No save for {name}. Run: python now.py --fresh')
            return 1
        raw = live.read_bytes()
    found = answer(raw)
    print(json.dumps(found) if '--json' in args else '\n'.join(lines(found)))
    return 0

if __name__ == '__main__':
    sys.exit(main())
