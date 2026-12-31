"""Write RF's trimmed loot filter: NeverSink's own file plus a few rules for gear.

Usage: python loot_filter.py            writes "Mithrilborne - Strict trimmed.filter" beside NeverSink's files
Run it again after updating NeverSink's files. NeverSink's own files are only read.

White and blue gear is hidden in front of NeverSink's leveling section, so anything valuable is already shown by then:
currency, gems, uniques and exceptional bases. Those rules stop at area level 64. In maps a second set
goes in front of NeverSink's crafting bases, which show white and blue gear on every good base and all jewellery.
Yellow gear always shows in the campaign. In maps (RF, 2026-12-31) it only shows if it's worth reading or salvaging:
  teal text    the game rates its modifiers high, so identify it. NeverSink picks these by base; all jewellery of tier 3 and up is added.
  gold border  5% quality or more, any colour, so salvage it unread.
Every other yellow, white and blue is hidden in maps, white and blue swords included.
Uniques: NeverSink gives cheap bases a brown beam. Any base with a unique worth looking up gets a blue beam instead, from the app's own
Uniques list, so a brown beam always means disenchant. Run this again after that list is refreshed.
"""
import re, sys
from pathlib import Path

FOLDER = Path.home() / 'OneDrive/Documents/My Games/Path of Exile 2'
SOURCE = "NeverSink's filter 2 - 3-STRICT.filter"
OUT = 'Mithrilborne - Strict trimmed.filter'
SELLS = Path(__file__).with_name('web') / 'sells.js'
# Each section's own heading, not its line in the contents list.
LEVELING = re.compile(r'(?m)^#=+\n# \[\[\d+\]\] Leveling - Salvagable')
MAP_GEAR = re.compile(r'(?m)^#=+\n# \[\[\d+\]\] High Unidentified Mod Tier')
RARE_LIST = re.compile(r'(?m)^#=+\n# \[\[\d+\]\] Endgame - Rare - Jewellery')
CHEAP_UNIQUES = re.compile(r'(?m)^#-+\n#\s+\[\d+\] Low tier exceptions')

SALVAGE = 5  # percent quality. NeverSink's own notes call 10% or more two orbs, and less one.
SWORD_LEVEL = 45  # Cutlass. Lower bases do too little damage to craft on.
WEAPONS = ['Bows', 'Crossbows', 'Daggers', 'One Hand Maces', 'Quarterstaves', 'Spears', 'Talismans', 'Traps',
           'Two Hand Maces', 'Two Hand Swords']
CASTER = ['Foci', 'Sceptres', 'Staves', 'Wands']
SHIELDS = ['Bucklers', 'Crest Shields', 'Targes', 'Tower Shields']
ARMOUR = ['Body Armours', 'Boots', 'Gloves', 'Helmets']
JEWELLERY = ['Amulets', 'Belts', 'Rings']
GEAR = WEAPONS + ['One Hand Swords', 'Quivers'] + CASTER + SHIELDS + ARMOUR + JEWELLERY
MAPS = 'AreaLevel >= 65'


def rule(why, classes, *conditions, area=('AreaLevel <= 64',)):
    names = ' '.join(f'"{c}"' for c in sorted(classes))
    lines = [f'Hide # Mithrilborne: {why}', *conditions, f'Class == {names}', *area, 'DisableDropSound True']
    return '\n\t'.join(lines) + '\n'


def rules():
    return '\n'.join([
        '# Mithrilborne: RF buys gear, so white and blue gear only shows for swords. In maps, only what is worth reading or salvaging.',
        # Quality gear stays: each 5% salvages into a whetstone, scrap or etcher, worth more than twenty Regal Shards.
        rule('white and blue weapons', WEAPONS, f'Quality < {SALVAGE}', 'Rarity Normal Magic'),
        rule('white and blue swords too weak to craft on', ['One Hand Swords'], f'DropLevel < {SWORD_LEVEL}', f'Quality < {SALVAGE}',
             'Rarity Normal Magic'),
        rule('white and blue armour, jewellery and caster gear',
             ARMOUR + JEWELLERY + CASTER + SHIELDS + ['Quivers'], f'Quality < {SALVAGE}', 'Rarity Normal Magic'),
    ])


def show(why, classes, *lines):
    return '\n\t'.join([f'Show # Mithrilborne: {why}', 'Class == ' + ' '.join(f'"{c}"' for c in sorted(classes)), MAPS, *lines]) + '\n'


def salvage(rarity, *conditions):
    # One look for everything to salvage unread. Valuable exceptional items are already shown by this point.
    return show(f'{rarity.lower()} with quality to salvage', GEAR + ['Life Flasks', 'Mana Flasks', 'Charms'], f'Quality >= {SALVAGE}',
                f'Rarity {rarity}', *conditions, 'SetFontSize 38', 'SetBorderColor 255 200 60 255', 'SetBackgroundColor 70 45 0 255')


def map_rules():
    # From item level 82 white and blue bases are worth crafting on, so leave them to NeverSink.
    teal = ['SetTextColor 0 240 190 255', 'PlayAlertSound 3 300']
    return '\n'.join([
        show('anything the game marks as always shown', GEAR, 'AlwaysShow True', 'Rarity Normal Magic Rare', 'SetFontSize 40', *teal, 'PlayEffect Blue Temp'),
        salvage('Normal Magic', 'ItemLevel <= 81'),
        rule('white and blue gear in maps', GEAR, f'Quality < {SALVAGE}', 'Rarity Normal Magic', area=(MAPS, 'ItemLevel <= 81')),
        show('yellow jewellery worth reading', JEWELLERY, 'UnidentifiedItemTier >= 3', 'Rarity Rare', 'SetFontSize 40', *teal, 'PlayEffect Blue',
             'MinimapIcon 1 Blue Diamond'),
        salvage('Rare', 'UnidentifiedItemTier <= 2'),
        rule('plain yellow gear in maps', GEAR, f'Quality < {SALVAGE}', 'UnidentifiedItemTier <= 2', 'Rarity Rare', area=(MAPS,)),
    ])


def leftover_yellows():
    """After NeverSink's teal rules: what it didn't colour isn't worth reading."""
    return salvage('Rare') + '\n' + rule('the other yellow gear in maps', GEAR, f'Quality < {SALVAGE}', 'Rarity Rare', area=(MAPS,))


def lookup_bases(text):
    """Bases with a unique that sells for a Chaos or more, or is worth keeping for the anvil."""
    js = SELLS.read_text(encoding='utf-8')
    chaos = int(re.search(r'chaos:(\d+)', js)[1])
    word = r"'((?:[^'\\]|\\.)*)'"
    part = js[js.index('const uniques='):]
    sold = [b for _, b, each in re.findall(rf'\[{word},{word},([\d.]+)\]', part) if float(each) >= chaos]
    kept = [b for _, b in re.findall(rf'\[{word},{word}\]', part)]
    bases = {b.replace("\\'", "'") for b in sold + kept}
    known = set(re.findall(r'"([^"]+)"', text))  # A base the game doesn't know makes it reject the whole filter.
    if bases - known:
        print("Not in NeverSink's file, so these keep its pink beam: " + ', '.join(sorted(bases - known)))
    return sorted(bases & known)


def uniques(text):
    return '\n\t'.join(['Show # Mithrilborne: uniques worth looking up', 'Rarity Unique', 'BaseType == ' + ' '.join(f'"{b}"' for b in lookup_bases(text)),
                        'SetFontSize 42', 'SetTextColor 0 0 0 255', 'SetBorderColor 0 0 0 255', 'SetBackgroundColor 188 96 37 255',
                        'PlayAlertSound 3 300', 'PlayEffect Blue', 'MinimapIcon 1 Blue Star']) + '\n'


def insert(text, mark, new):
    found = [m.start() for m in mark.finditer(text)]
    if len(found) != 1:
        raise SystemExit(f'NeverSink moved a section. Find it and update this pattern: {mark.pattern}')
    return text[:found[0]] + new + '\n' + text[found[0]:]


def teal_only(text):
    """NeverSink's modifier tier section also shows weaker yellows in plain text. Drop those rules, so teal is the only thing to read."""
    start = MAP_GEAR.search(text).start()
    end = re.compile(r'(?m)^#=+\n# \[\[').search(text, start + 200).start()
    keep = lambda m: m[0] if 'Rarity Rare' not in m[0] or 'SetTextColor 0 240 190' in m[0] else ''
    return text[:start] + re.sub(r'(?m)^Show\b.*\n(?:\t.*\n)*', keep, text[start:end]) + text[end:]


def trim(text):
    text = teal_only(text)
    for mark, new in ((LEVELING, rules()), (MAP_GEAR, map_rules()), (RARE_LIST, leftover_yellows()), (CHEAP_UNIQUES, uniques(text))):
        text = insert(text, mark, new)
    return re.sub(r'(?m)^# TYPE:.*$', lambda m: m[0] + ' + Mithrilborne (loot_filter.py)', text, count=1)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    raw = (FOLDER / SOURCE).read_bytes().decode('utf-8')
    new = trim(raw.replace('\r\n', '\n'))
    (FOLDER / OUT).write_bytes(new.replace('\n', '\r\n' if '\r\n' in raw else '\n').encode('utf-8'))
    print(f'Wrote {FOLDER / OUT}')
