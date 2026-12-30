"""Turn the live save into the character a plan is judged on: level, gear, gems and fight conditions.

The live save is read and never written. Three profiles:
  now    today's gear at level 47-55, campaign resistance penalty for act 6
  short  level 90, fair gear, elemental resistances about 25 points under the cap
  capped level 90, the same gear with resistances capped
"""
import re
import sys
from xml.etree import ElementTree as ET

import engine
sys.path.insert(0, str(engine.REPO))
import now

# A fair level 90 buy: life on eight pieces, some armour and evasion, a better pair of swords. An assumption, not a wish list.
GEAR = ['+560 to maximum Life', '+800 to Armour', '+800 to Evasion Rating', '+15% to Chaos Resistance',
        'Adds 60 to 110 Physical Damage to Attacks']
PROFILES = {
    'now': dict(level=55, enemy=57, penalty=-50, gem=13, planned=False, mods=[]),
    'short': dict(level=90, enemy=83, penalty=-60, gem=19, planned=True, mods=GEAR + ['+65% to all Elemental Resistances']),
    'capped': dict(level=90, enemy=83, penalty=-60, gem=19, planned=True, mods=GEAR + ['+95% to all Elemental Resistances']),
}
# The planned supports for the skills the search measures (coach/endgame-plan.md).
SUPPORTS = {
    'Sword Slash': ['Brutality II', 'Heft', 'Close Combat II', 'Chaos Attunement', 'Culling Strike II'],
    'Bloodied Blade': ['Brutality II', 'Heft', 'Close Combat II', 'Rage III', 'Open Wound'],
    'Charged Slash': ['Elemental Penetration', 'Lightning Attunement', 'Elemental Armament II', 'Elemental Focus', 'Volt'],
    'Blade Conduit': ['Elemental Penetration', 'Innervate', 'Elemental Armament II', 'Lightning Attunement', 'Deliberation'],
}

def gems():
    """Gem name -> the four ids PoB saves for it."""
    text = (engine.POB / 'src/Data/Gems.lua').read_text(encoding='utf-8')
    out = {}
    for block in re.findall(r'\n\t\["[^"]+"\] = \{(.*?)\n\t\},', text, re.S):
        get = lambda key: (re.search(key + r' = "([^"]*)"', block) or [None, None])[1]
        if get('name'):
            out[get(r'\bname')] = dict(gemId=get('gameId'), variantId=get('variantId'), skillId=get('grantedEffectId'))
    return out

def build(name, raw=None):
    """(xml bytes, node -> set) for one profile. name can also be a profile of your own. gem=None keeps the save's gem levels."""
    p = PROFILES[name] if isinstance(name, str) else name
    root = ET.fromstring(raw or engine.LIVE.read_bytes())
    taken = now.passives(root)
    root.find('Build').set('level', str(p['level']))
    conf = root.find('Config/ConfigSet')
    for key, value in (('enemyIsBoss', 'Boss'),):
        ET.SubElement(conf, 'Input', name=key, string=value)
    for key, value in (('enemyLevel', p['enemy']), ('resistancePenalty', p['penalty'])):
        ET.SubElement(conf, 'Input', name=key, number=str(value))
    ET.SubElement(conf, 'Input', name='conditionEnemyBleeding', boolean='true')
    mods = list(p['mods'])
    # PoB skips the bleeding half of Herald of Blood: 20% at gem level 14.
    if any(g.get('nameSpec') == 'Herald of Blood' for g in root.iter('Gem')):
        mods.append('20% increased Magnitude of Bleeding you inflict')
    conf.find('CustomModifierBlock').text = '\n'.join(mods)
    # The save leaves set 2's slots empty. RF holds the same two swords there.
    slots = {s.get('name'): s for s in root.findall('Items/ItemSet/Slot')}
    for hand in ('Weapon 1', 'Weapon 2'):
        slots[hand + ' Swap'].set('itemId', slots[hand].get('itemId'))
    known = gems()
    for group in root.findall('Skills/SkillSet/Skill'):
        list_ = group.findall('Gem')
        if not list_ or list_[0].get('nameSpec') not in SUPPORTS:
            continue
        if p['gem']:
            list_[0].set('level', str(p['gem']))
        if p['planned']:
            for g in list_[1:]:
                group.remove(g)
            for support in SUPPORTS[list_[0].get('nameSpec')]:
                ET.SubElement(group, 'Gem', known[support], nameSpec=support, level='1', quality='0', count='1',
                              enabled='true', enableGlobal1='true', enableGlobal2='true')
    return ET.tostring(root, encoding='utf-8'), taken
