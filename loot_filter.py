"""Write RF's trimmed loot filter: NeverSink's own file plus a few rules for gear.

Usage: python loot_filter.py            writes "Mithrilborne - Strict trimmed.filter" beside NeverSink's files
Run it again after updating NeverSink's files. NeverSink's own files are only read.

White and blue gear is hidden in front of NeverSink's leveling section, so anything valuable is already shown by then:
currency, gems, uniques and exceptional bases. Those rules stop at area level 64, where NeverSink hides it anyway.
Yellow gear always shows. NeverSink only hides it in maps, so one Show rule goes in front of that.
"""
import re, sys
from pathlib import Path

FOLDER = Path.home() / 'OneDrive/Documents/My Games/Path of Exile 2'
SOURCE = "NeverSink's filter 2 - 3-STRICT.filter"
OUT = 'Mithrilborne - Strict trimmed.filter'
# Each section's own heading, not its line in the contents list.
LEVELING = re.compile(r'(?m)^#=+\n# \[\[\d+\]\] Leveling - Salvagable')
RARE_HIDER = re.compile(r'(?m)^#=+\n# \[\[\d+\]\] Hide Layer 2 - Rare Gear')

SWORD_LEVEL = 45  # Cutlass. Lower bases do too little damage to craft on.
WEAPONS = ['Bows', 'Crossbows', 'Daggers', 'One Hand Maces', 'Quarterstaves', 'Spears', 'Talismans', 'Traps',
           'Two Hand Maces', 'Two Hand Swords']
CASTER = ['Foci', 'Sceptres', 'Staves', 'Wands']
SHIELDS = ['Bucklers', 'Crest Shields', 'Targes', 'Tower Shields']
ARMOUR = ['Body Armours', 'Boots', 'Gloves', 'Helmets']
JEWELLERY = ['Amulets', 'Belts', 'Rings']


def rule(why, classes, *conditions):
    names = ' '.join(f'"{c}"' for c in sorted(classes))
    lines = [f'Hide # Mithrilborne: {why}', *conditions, f'Class == {names}', 'AreaLevel <= 64', 'DisableDropSound True']
    return '\n\t'.join(lines) + '\n'


def rules():
    return '\n'.join([
        '# Mithrilborne: RF buys gear, so white and blue gear only shows for swords. All yellow gear shows: RF disenchants it.',
        # Weapons with 10% quality or more stay: they salvage into Blacksmith's Whetstones for RF's swords.
        rule('white and blue weapons', WEAPONS, 'Quality < 10', 'Rarity Normal Magic'),
        rule('white and blue swords too weak to craft on', ['One Hand Swords'], f'DropLevel < {SWORD_LEVEL}', 'Quality < 10',
             'Rarity Normal Magic'),
        rule('white and blue armour, jewellery and caster gear',
             ARMOUR + JEWELLERY + CASTER + SHIELDS + ['Quivers'], 'Rarity Normal Magic'),
    ])


def yellow():
    names = ' '.join(f'"{c}"' for c in sorted(WEAPONS + CASTER + SHIELDS + ARMOUR + JEWELLERY + ['One Hand Swords', 'Quivers']))
    return '\n\t'.join(['Show # Mithrilborne: every yellow item, for RF to disenchant', 'Rarity Rare', f'Class == {names}', 'AreaLevel >= 65',
                        'SetFontSize 35', 'SetBackgroundColor 20 20 0 255']) + '\n'


def insert(text, mark, new):
    found = [m.start() for m in mark.finditer(text)]
    if len(found) != 1:
        raise SystemExit(f'NeverSink moved a section. Find it and update this pattern: {mark.pattern}')
    return text[:found[0]] + new + '\n' + text[found[0]:]


def trim(text):
    text = insert(insert(text, LEVELING, rules()), RARE_HIDER, yellow())
    return re.sub(r'(?m)^# TYPE:.*$', lambda m: m[0] + ' + Mithrilborne (loot_filter.py)', text, count=1)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    raw = (FOLDER / SOURCE).read_bytes().decode('utf-8')
    new = trim(raw.replace('\r\n', '\n'))
    (FOLDER / OUT).write_bytes(new.replace('\n', '\r\n' if '\r\n' in raw else '\n').encode('utf-8'))
    print(f'Wrote {FOLDER / OUT}')
