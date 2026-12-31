"""Write RF's trimmed loot filter: NeverSink's own file plus a few rules for gear.

Usage: python loot_filter.py            writes "Mithrilborne - Strict trimmed.filter" beside NeverSink's files
Run it again after updating NeverSink's files. NeverSink's own files are only read.

White and blue gear is hidden in front of NeverSink's leveling section, so anything valuable is already shown by then:
currency, gems, uniques and exceptional bases. Those rules stop at area level 64. In maps a second set
goes in front of NeverSink's crafting bases, which show white and blue gear on every good base and all jewellery.
Yellow gear always shows in the campaign. In maps, anything 3 or more squares tall is hidden unless it's a one-hand sword, has 10%
quality, or the game rates its modifiers tier 3 or better. That rule goes in front of NeverSink's list of yellow gear, because below
item level 70 the list shows every yellow. From area level 75 the good tall bases come back. Small yellows always show.
"""
import re, sys
from pathlib import Path

FOLDER = Path.home() / 'OneDrive/Documents/My Games/Path of Exile 2'
SOURCE = "NeverSink's filter 2 - 3-STRICT.filter"
OUT = 'Mithrilborne - Strict trimmed.filter'
# Each section's own heading, not its line in the contents list.
LEVELING = re.compile(r'(?m)^#=+\n# \[\[\d+\]\] Leveling - Salvagable')
MAP_GEAR = re.compile(r'(?m)^#=+\n# \[\[\d+\]\] High Unidentified Mod Tier')
RARE_LIST = re.compile(r'(?m)^#=+\n# \[\[\d+\]\] Endgame - Rare - Jewellery')
RARE_HIDER = re.compile(r'(?m)^#=+\n# \[\[\d+\]\] Hide Layer 2 - Rare Gear')

TALL = 3  # squares. Rings, amulets, belts, helmets, gloves and boots are all 1 or 2 tall.
SWORD_LEVEL = 45  # Cutlass. Lower bases do too little damage to craft on.
WEAPONS = ['Bows', 'Crossbows', 'Daggers', 'One Hand Maces', 'Quarterstaves', 'Spears', 'Talismans', 'Traps',
           'Two Hand Maces', 'Two Hand Swords']
CASTER = ['Foci', 'Sceptres', 'Staves', 'Wands']
SHIELDS = ['Bucklers', 'Crest Shields', 'Targes', 'Tower Shields']
ARMOUR = ['Body Armours', 'Boots', 'Gloves', 'Helmets']
JEWELLERY = ['Amulets', 'Belts', 'Rings']


def rule(why, classes, *conditions, area=('AreaLevel <= 64',)):
    names = ' '.join(f'"{c}"' for c in sorted(classes))
    lines = [f'Hide # Mithrilborne: {why}', *conditions, f'Class == {names}', *area, 'DisableDropSound True']
    return '\n\t'.join(lines) + '\n'


def rules():
    return '\n'.join([
        '# Mithrilborne: RF buys gear, so white and blue gear only shows for swords. In maps, tall yellow gear is hidden.',
        # Anything with 10% quality or more stays: it salvages into about 2 whetstones, scraps or etchers, each worth more than a Regal.
        rule('white and blue weapons', WEAPONS, 'Quality < 10', 'Rarity Normal Magic'),
        rule('white and blue swords too weak to craft on', ['One Hand Swords'], f'DropLevel < {SWORD_LEVEL}', 'Quality < 10',
             'Rarity Normal Magic'),
        rule('white and blue armour, jewellery and caster gear',
             ARMOUR + JEWELLERY + CASTER + SHIELDS + ['Quivers'], 'Quality < 10', 'Rarity Normal Magic'),
    ])


def map_rules():
    # Modifier tier 5 stays, like NeverSink's own optional rules. From item level 82 the bases are worth crafting on, so leave them to NeverSink.
    maps = dict(area=('AreaLevel >= 65', 'ItemLevel <= 81', 'UnidentifiedItemTier <= 4'))
    return '\n'.join([
        '\n\t'.join(['Show # Mithrilborne: anything the game marks as always shown', 'AlwaysShow True', 'Rarity Normal Magic', 'SetFontSize 40',
                     'SetTextColor 0 240 190 255', 'PlayAlertSound 3 300', 'PlayEffect Blue Temp']) + '\n',
        rule('white and blue weapons in maps', WEAPONS, 'Quality < 10', 'Rarity Normal Magic', **maps),
        rule('white and blue armour, jewellery and caster gear in maps', ARMOUR + JEWELLERY + CASTER + SHIELDS + ['Quivers'],
             'Quality < 10', 'Rarity Normal Magic', **maps),
    ])


def tall():
    names = ' '.join(f'"{c}"' for c in sorted(WEAPONS + CASTER + SHIELDS + ARMOUR + JEWELLERY + ['Quivers']))
    return '\n\t'.join(['Hide # Mithrilborne: tall yellow gear, too big to carry for one Regal Shard', f'Height >= {TALL}', 'Quality < 10',
                        'UnidentifiedItemTier <= 2', 'Rarity Rare', f'Class == {names}', 'AreaLevel >= 65', 'AreaLevel <= 74',
                        'DisableDropSound True']) + '\n'


def yellow():
    small = WEAPONS + CASTER + SHIELDS + ARMOUR + JEWELLERY + ['Quivers']
    show = lambda why, classes, *conditions: '\n\t'.join([
        f'Show # Mithrilborne: {why}', *conditions, 'Rarity Rare', 'Class == ' + ' '.join(f'"{c}"' for c in sorted(classes)),
        'AreaLevel >= 65', 'SetFontSize 35', 'SetBackgroundColor 20 20 0 255']) + '\n'
    return show('small yellow gear, for RF to sell or disenchant', small, f'Height < {TALL}') + '\n' + show('yellow swords', ['One Hand Swords'])


def insert(text, mark, new):
    found = [m.start() for m in mark.finditer(text)]
    if len(found) != 1:
        raise SystemExit(f'NeverSink moved a section. Find it and update this pattern: {mark.pattern}')
    return text[:found[0]] + new + '\n' + text[found[0]:]


def trim(text):
    for mark, new in ((LEVELING, rules()), (MAP_GEAR, map_rules()), (RARE_LIST, tall()), (RARE_HIDER, yellow())):
        text = insert(text, mark, new)
    return re.sub(r'(?m)^# TYPE:.*$', lambda m: m[0] + ' + Mithrilborne (loot_filter.py)', text, count=1)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    raw = (FOLDER / SOURCE).read_bytes().decode('utf-8')
    new = trim(raw.replace('\r\n', '\n'))
    (FOLDER / OUT).write_bytes(new.replace('\n', '\r\n' if '\r\n' in raw else '\n').encode('utf-8'))
    print(f'Wrote {FOLDER / OUT}')
