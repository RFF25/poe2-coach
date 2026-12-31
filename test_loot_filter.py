import re, unittest
import loot_filter as L

SOURCE = L.FOLDER / L.SOURCE


def blocks(text):
    out = []
    for line in text.splitlines():
        line = line.split('#')[0].strip()
        if line in ('Show', 'Hide'):
            out.append((line, []))
        elif line and out:
            out[-1][1].append(line)
    return out


OPS = {'<': lambda a, b: a < b, '<=': lambda a, b: a <= b, '>': lambda a, b: a > b, '>=': lambda a, b: a >= b,
       '=': lambda a, b: a == b, '==': lambda a, b: a == b}
STYLE = re.compile(r'Set|Play|Minimap|Disable|Enable|Custom')


def matches(line, item):
    key, _, rest = line.partition(' ')
    if key in ('Class', 'BaseType'):
        names = re.findall(r'"([^"]+)"', rest)
        value = item.get(key, '')
        return value in names if '==' in rest else any(n in value for n in names)
    if key == 'Rarity':
        order = ['Normal', 'Magic', 'Rare', 'Unique']
        op = re.match(r'(<=|>=|<|>|==?)', rest)
        if op and op[1] not in ('=', '=='):
            return OPS[op[1]](order.index(item['Rarity']), order.index(rest[len(op[1]):].strip()))
        return item['Rarity'] in rest.split()
    if key in item:
        m = re.match(r'(<=|>=|<|>|==?)?\s*(-?\d+|True|False)$', rest)
        want = {'True': 1, 'False': 0}.get(m[2], m[2])
        return OPS[m[1] or '='](item[key], int(want))
    return False  # The test items have none of the special properties.


def shown(filter_blocks, item):
    for kind, lines in filter_blocks:
        if all(matches(x, item) for x in lines if x != 'Continue' and not STYLE.match(x)) and 'Continue' not in lines:
            return kind == 'Show'
    return True


def item(cls, rarity, **more):
    base = dict(Class=cls, Rarity=rarity, BaseType='Plain Thing', AreaLevel=60, ItemLevel=60, DropLevel=50, Quality=0, Sockets=0, Width=2,
                Height=2, UnidentifiedItemTier=0, BaseArmour=0, BaseEvasion=0, BaseEnergyShield=0, StackSize=1,
                Mirrored=0, Corrupted=0)
    base.update(more)
    return base


@unittest.skipUnless(SOURCE.exists(), "needs NeverSink's filter")
class LootFilter(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        text = SOURCE.read_text(encoding='utf-8')
        cls.old, cls.new = blocks(text), blocks(L.trim(text))

    def check(self, want, *a, **k):
        self.assertTrue(shown(self.old, item(*a, **k)), 'NeverSink already hides this')
        self.assertEqual(shown(self.new, item(*a, **k)), want)

    def test_white_and_blue(self):
        for rarity in ('Normal', 'Magic'):
            self.check(True, 'One Hand Swords', rarity, DropLevel=51)
            self.check(False, 'One Hand Swords', rarity, DropLevel=33)
            for c in L.JEWELLERY + L.CASTER + L.SHIELDS + L.WEAPONS + ['Quivers']:
                self.check(False, c, rarity)
            for c in L.ARMOUR:
                self.check(False, c, rarity, BaseArmour=90)
        self.check(True, 'Spears', 'Normal', Quality=12)

    def test_white_belts_worth_an_orb_of_chance_show(self):
        for base in ('Heavy Belt', 'Utility Belt'):
            self.check(True, 'Belts', 'Normal', BaseType=base)
            self.check(False, 'Belts', 'Magic', BaseType=base)
        self.check(False, 'Belts', 'Normal', BaseType='Wide Belt')

    def test_every_yellow_shows_in_the_campaign(self):
        for c in L.JEWELLERY + L.CASTER + L.SHIELDS + L.WEAPONS + ['One Hand Swords', 'Quivers']:
            self.check(True, c, 'Rare')
        for c in L.ARMOUR:
            for kind in ('BaseArmour', 'BaseEvasion', 'BaseEnergyShield'):
                self.check(True, c, 'Rare', **{kind: 90})
            self.check(True, c, 'Rare', BaseArmour=90, BaseEnergyShield=30)

    def look(self, filter_blocks, drop):
        for kind, lines in filter_blocks:
            if all(matches(x, drop) for x in lines if x != 'Continue' and not STYLE.match(x)) and 'Continue' not in lines:
                return kind, ' '.join(lines)

    def test_maps_only_show_yellows_to_read_or_salvage(self):
        REAL = {'Amulets': ['Gold Amulet', 'Stellar Amulet'], 'Rings': ['Amethyst Ring', 'Prismatic Ring', 'Breach Ring'], 'Belts': ['Heavy Belt', 'Utility Belt'],
                'One Hand Swords': ['Dark Blade', 'Sabre', 'Falchion'], 'Boots': ['Drakeskin Boots', 'Noble Sabatons'], 'Body Armours': ['Soldier Cuirass']}
        TEAL, GOLD = 'SetTextColor 0 240 190', 'SetBorderColor 255 200 60'
        for level in (65, 68, 74, 76, 82):
            for c in L.GEAR:
                for base in ('Plain Thing', *REAL.get(c, ())):
                    for tier in range(6):
                        at = dict(BaseType=base, AreaLevel=level, ItemLevel=level, UnidentifiedItemTier=tier)
                        kind, lines = self.look(self.new, item(c, 'Rare', **at))
                        why = (c, base, level, tier)
                        self.assertTrue(kind == 'Hide' or TEAL in lines, why)
                        if tier <= 2:
                            self.assertEqual(kind, 'Hide', why)
                        if tier >= 3 and c in L.JEWELLERY or tier >= 4 and base == 'Plain Thing' and level == 68:
                            self.assertEqual(kind, 'Show', why)
                        kind, lines = self.look(self.new, item(c, 'Rare', Quality=5, **at))
                        self.assertTrue(kind == 'Show' and (TEAL in lines or GOLD in lines), why)
                self.assertTrue(shown(self.new, item(c, 'Unique', AreaLevel=level, ItemLevel=level)), (c, level))

    def test_the_beam_says_which_uniques_to_look_up(self):
        def beam(filter_blocks, base, cls):
            drop = item(cls, 'Unique', BaseType=base, AreaLevel=68, ItemLevel=68)
            for _, lines in filter_blocks:
                if all(matches(x, drop) for x in lines if x != 'Continue' and not STYLE.match(x)) and 'Continue' not in lines:
                    return next((x.split()[1] for x in lines if x.startswith('PlayEffect')), None)
        for base, cls in (('Wide Belt', 'Belts'), ('Prismatic Ring', 'Rings'), ('Silk Robe', 'Body Armours')):
            self.assertEqual(beam(self.old, base, cls), 'Brown', base)
            self.assertEqual(beam(self.new, base, cls), 'Blue', base)
        self.assertEqual(beam(self.new, 'Winged Dagger', 'Daggers'), 'Pink')  # NeverSink doesn't know it, so it isn't brown either
        self.assertEqual(beam(self.new, 'Shrouded Vest', 'Body Armours'), 'Brown')  # asks 5
        self.assertEqual(beam(self.new, 'Heavy Belt', 'Belts'), 'Blue')

    def test_everything_worth_salvaging_shows(self):
        for level in (60, 68, 76):
            for c in L.WEAPONS + L.CASTER + L.SHIELDS + L.ARMOUR + ['One Hand Swords', 'Life Flasks', 'Mana Flasks', 'Charms']:
                for r in ('Normal', 'Magic', 'Rare'):
                    if r == 'Rare' and c in ('Life Flasks', 'Mana Flasks', 'Charms'):
                        continue  # these are never yellow
                    self.assertTrue(shown(self.new, item(c, r, AreaLevel=level, ItemLevel=level, Height=3, Quality=5)), (c, r, level))
        self.assertFalse(shown(self.new, item('Boots', 'Normal', AreaLevel=68, ItemLevel=68, Quality=4)))

    def test_the_rest_is_untouched(self):
        for c in ('Stackable Currency', 'Life Flasks', 'Charms', 'Jewels', 'Support Gems', 'Waystones'):
            for r in ('Normal', 'Magic', 'Rare'):
                self.assertEqual(shown(self.old, item(c, r)), shown(self.new, item(c, r)), c)
        for c in L.JEWELLERY + L.ARMOUR + L.WEAPONS:
            self.check(True, c, 'Unique')

    def test_white_and_blue_gear_is_hidden_in_maps(self):
        bases = {'Rings': 'Amethyst Ring', 'Amulets': 'Gold Amulet', 'Belts': 'Heavy Belt', 'Body Armours': 'Soldier Cuirass', 'Boots': 'Drakeskin Boots',
                 'Helmets': 'Imperial Greathelm', 'Gloves': 'Blacksteel Gauntlets', 'Wands': 'Galvanic Wand', 'Bows': 'Gemini Bow'}
        for c, base in bases.items():
            at = dict(BaseType=base, AreaLevel=68, ItemLevel=68)
            for r in ('Normal', 'Magic'):
                if (c, r) != ('Belts', 'Normal'):  # the Orb of Chance belts
                    self.assertTrue(shown(self.old, item(c, r, **at)), (c, r))
                    self.assertFalse(shown(self.new, item(c, r, **at)), (c, r))
            self.assertFalse(shown(self.new, item(c, 'Magic', UnidentifiedItemTier=4, **at)), c)
            self.assertFalse(shown(self.new, item(c, 'Magic', UnidentifiedItemTier=5, **at)), c)
            self.assertTrue(shown(self.new, item(c, 'Unique', **at)), c)
            self.assertTrue(shown(self.new, item(c, 'Magic', AlwaysShow=1, **at)), c)
        self.assertTrue(shown(self.new, item('Belts', 'Normal', BaseType='Heavy Belt', AreaLevel=68, ItemLevel=68)))
        for c in ('Bows', 'Boots', 'Body Armours', 'Helmets', 'Wands', 'Tower Shields'):  # salvage
            for r in ('Normal', 'Magic', 'Rare'):
                self.assertTrue(shown(self.new, item(c, r, AreaLevel=68, ItemLevel=68, Height=3, Quality=12)), (c, r))
        self.assertTrue(shown(self.new, item('Boots', 'Normal', AreaLevel=68, ItemLevel=68, Sockets=2)))
        for r in ('Normal', 'Magic'):
            self.assertFalse(shown(self.new, item('One Hand Swords', r, BaseType='Dark Blade', AreaLevel=68, ItemLevel=68)))
            for c in ('Jewels', 'Charms', 'Life Flasks', 'Mana Flasks'):
                self.assertEqual(shown(self.old, item(c, r, AreaLevel=68, ItemLevel=68)), shown(self.new, item(c, r, AreaLevel=68, ItemLevel=68)))


if __name__ == '__main__':
    unittest.main()
