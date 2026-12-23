"""Write RF's trimmed loot filter: NeverSink's own file plus a few Hide rules for the campaign.

Usage: python loot_filter.py            writes "Mithrilborne - Strict trimmed.filter" beside NeverSink's files
Run it again after updating NeverSink's files. NeverSink's own files are only read.

The rules go in front of NeverSink's leveling section, so anything valuable is already shown by then: currency, gems,
uniques, exceptional bases and high-tier rares. They stop at area level 64; maps get NeverSink's Strict unchanged.
"""
import re, sys
from pathlib import Path

FOLDER = Path.home() / 'OneDrive/Documents/My Games/Path of Exile 2'
SOURCE = "NeverSink's filter 2 - 3-STRICT.filter"
OUT = 'Mithrilborne - Strict trimmed.filter'
MARK = re.compile(r'(?m)^#=+\n# \[\[\d+\]\] Leveling - Salvagable')  # The section's own heading, not its line in the contents list.

SWORD_LEVEL = 45  # Cutlass. Lower bases do too little damage to craft on.
WEAPONS = ['Bows', 'Crossbows', 'Daggers', 'One Hand Maces', 'Quarterstaves', 'Spears', 'Talismans', 'Traps',
           'Two Hand Maces', 'Two Hand Swords']
CASTER = ['Foci', 'Sceptres', 'Staves', 'Wands']
SHIELDS = ['Bucklers', 'Crest Shields', 'Targes']  # RF's set 3 uses a tower shield.
ARMOUR = ['Body Armours', 'Boots', 'Gloves', 'Helmets']
JEWELLERY = ['Amulets', 'Belts', 'Rings']


def rule(why, classes, *conditions):
    names = ' '.join(f'"{c}"' for c in sorted(classes))
    lines = [f'Hide # Mithrilborne: {why}', *conditions, f'Class == {names}', 'AreaLevel <= 64', 'DisableDropSound True']
    return '\n\t'.join(lines) + '\n'


def rules():
    return '\n'.join([
        '# Mithrilborne: RF buys gear, so white and blue gear only shows for swords, and yellow gear for slots RF can wear.',
        # Weapons with 10% quality or more stay: they salvage into Blacksmith's Whetstones for RF's swords.
        rule('white and blue weapons', WEAPONS, 'Quality < 10', 'Rarity Normal Magic'),
        rule('white and blue swords too weak to craft on', ['One Hand Swords'], f'DropLevel < {SWORD_LEVEL}', 'Quality < 10',
             'Rarity Normal Magic'),
        rule('white and blue armour, jewellery and caster gear',
             ARMOUR + JEWELLERY + CASTER + SHIELDS + ['Quivers', 'Tower Shields'], 'Rarity Normal Magic'),
        rule('yellow weapons and off-hands RF does not use', WEAPONS + CASTER + SHIELDS + ['Quivers'], 'UnidentifiedItemTier <= 2',
             'Rarity Rare'),
        rule('yellow energy shield armour, which needs Intelligence', ARMOUR, 'UnidentifiedItemTier <= 2', 'BaseEnergyShield > 0',
             'Rarity Rare'),
    ])


def trim(text):
    found = [m.start() for m in MARK.finditer(text)]
    if len(found) != 1:
        raise SystemExit('NeverSink moved the leveling section. Find where it starts and update MARK.')
    cut = found[0]
    text = text[:cut] + rules() + '\n' + text[cut:]
    return re.sub(r'(?m)^# TYPE:.*$', lambda m: m[0] + ' + Mithrilborne (loot_filter.py)', text, count=1)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    raw = (FOLDER / SOURCE).read_bytes().decode('utf-8')
    new = trim(raw.replace('\r\n', '\n'))
    (FOLDER / OUT).write_bytes(new.replace('\n', '\r\n' if '\r\n' in raw else '\n').encode('utf-8'))
    print(f'Wrote {FOLDER / OUT}')
