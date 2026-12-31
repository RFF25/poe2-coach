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

    def test_small_yellows_show_in_maps_and_tall_ones_do_not(self):
        big = L.CASTER + L.SHIELDS + L.WEAPONS + ['Body Armours', 'Quivers']
        for level in (65, 68, 72, 74, 75, 82):
            at = dict(AreaLevel=level, ItemLevel=level)
            for c in L.JEWELLERY + ['Boots', 'Gloves', 'Helmets', 'Bucklers']:
                self.assertTrue(shown(self.new, item(c, 'Rare', **at)), (c, level))
            self.assertTrue(shown(self.new, item('One Hand Swords', 'Rare', Height=3, **at)), level)
            for c in big:
                self.assertFalse(shown(self.new, item(c, 'Rare', Height=3, **at)), (c, level))
        for c in big:
            at = dict(AreaLevel=68, ItemLevel=68, Height=3)
            self.assertTrue(shown(self.old, item(c, 'Rare', **at)), c)
            self.assertTrue(shown(self.new, item(c, 'Unique', **at)), c)
            self.assertTrue(shown(self.new, item(c, 'Rare', UnidentifiedItemTier=3, **at)), c)
        self.assertTrue(shown(self.new, item('Bows', 'Rare', AreaLevel=68, ItemLevel=68, Height=4, Quality=12)))
        great = dict(BaseType='Soldier Cuirass', Height=3)
        self.assertFalse(shown(self.new, item('Body Armours', 'Rare', AreaLevel=68, ItemLevel=68, **great)))
        self.assertTrue(shown(self.new, item('Body Armours', 'Rare', AreaLevel=78, ItemLevel=78, **great)))

    def test_the_rest_is_untouched(self):
        for c in ('Stackable Currency', 'Life Flasks', 'Charms', 'Jewels', 'Support Gems', 'Waystones'):
            for r in ('Normal', 'Magic', 'Rare'):
                self.assertEqual(shown(self.old, item(c, r)), shown(self.new, item(c, r)), c)
        for c in L.JEWELLERY + L.ARMOUR + L.WEAPONS:
            self.check(True, c, 'Unique')
            for r in ('Normal', 'Magic'):
                self.assertEqual(shown(self.old, item(c, r, AreaLevel=70, ItemLevel=70)), shown(self.new, item(c, r, AreaLevel=70, ItemLevel=70)))


if __name__ == '__main__':
    unittest.main()
