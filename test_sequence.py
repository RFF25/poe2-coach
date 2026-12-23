"""Hand-calculated checks for the combat model. Path of Building is not involved."""
import sys
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT/'.advisor/python'))
from lupa.luajit21 import LuaRuntime

class SequenceTests(unittest.TestCase):
    def setUp(self):
        self.lua = LuaRuntime()
        self.m = self.lua.execute((ROOT/'sequence.lua').read_text(encoding='utf8'))
        self.lua.globals().M = self.m
        self.lua.execute('''
          function part(hit,time,bleed,shock) return {hit=hit,time=time,bleed=bleed or 0,bleedTime=8,shock=shock or 0,fx={intimidated=1.1,shocked=1.2,rage=1.3}} end
          function skill(id,parts,cost,cd) return {id=id,parts=parts,cost=cost or 0,cooldown=cd or 0,dual=true} end
          kit={mana=100,regen=0,rage=0,delay=0,free=1,parry={duration=3,more=50},skills={
            skill('MeleeSwordSwordPlayer',{part(100,.5),part(200,.5),part(200,.5,50)}),
            skill('ChannelledBloodiedBladePlayer',{part(40,1),part(90,1,20)},10),
            skill('EngagePlayer',{part(60,.5),part(150,.5)},10),
            skill('IntimidatePlayer',{part(0,.5)},0,8),
            skill('ParrySwordPlayer',{part(10,.5)}) }}''')
    def run_plan(self, loop, window, opener='{}', opts='{}'):
        return self.lua.eval(f'M.simulate(kit,{{opener={opener},loop={loop}}},{window},{opts})')

    def test_free_attack_and_unfinished_hit(self):
        r = self.run_plan('{1}', 2)
        self.assertAlmostEqual(r.total, 400)
        self.assertEqual(r.uses[1], 4)
        # 80% of a fifth swing counts as 80% of its damage, but not as a finished use.
        r = self.run_plan('{1}', 2.4)
        self.assertAlmostEqual(r.total, 480)
        self.assertEqual(r.uses[1], 4)

    def test_ready_stance_is_spent_once(self):
        # Two strikes (80), then slash plus shockwave (300), then a plain slash (100).
        self.assertAlmostEqual(self.run_plan('{2,1,1}', 2).total, 480)

    def test_parry_consumed_then_blood_wave(self):
        # 80*1.5 + 90, then slash 100 + wave 200. Bleeds: 20/s for .5s, then the stronger 50/s for .5s.
        r = self.run_plan('{1}', 2, '{2,1}', '{parried=true}')
        self.assertAlmostEqual(r.direct, 120+90+300+100)
        self.assertAlmostEqual(r.bleed, 20*.5+50*.5)

    def test_engage_stores_a_charge_for_blood_stance(self):
        r = self.run_plan('{1}', 2, '{3,2,1}', '{parried=true}')
        self.assertAlmostEqual(r.direct, 60*1.5+150 + 80+90 + 300)

    def test_parry_window_boosts_unconsumed_hits_then_expires(self):
        self.assertAlmostEqual(self.run_plan('{1}', 4, '{}', '{parried=true}').total, 5*150+3*100)

    def test_intimidate_cooldown_and_mana_fallback(self):
        self.assertAlmostEqual(self.run_plan('{4,1}', 2).total, 3*110)
        self.lua.execute('kit.mana=10')
        r = self.run_plan('{3}', 2)
        self.assertEqual(r.uses[3], 1)
        self.assertAlmostEqual(r.total, 60+3*100)

    def test_rage_delay_and_shock(self):
        self.lua.execute('kit.rage=30')
        self.assertAlmostEqual(self.run_plan('{1}', 1).total, 100+130)
        self.lua.execute('kit.rage=0 kit.delay=.25')
        self.assertAlmostEqual(self.run_plan('{1,3}', 1.25).total, 160)
        self.lua.execute('kit.delay=0 kit.skills[1].parts[1].shock=1')
        self.assertAlmostEqual(self.run_plan('{1}', 1).total, 100+120)

    def test_rage_waits_four_seconds_then_drains_once(self):
        # Slash fills Rage at 0.5s, a 5.5s warcry adds none, and the next slash lands at 6.5s: 2 seconds of loss, so 20 left.
        self.lua.execute('kit.rage=30 kit.skills[4].parts[1].time=5.5')
        self.assertAlmostEqual(self.run_plan('{1,4}', 6.5).total, 100+100*1.2*1.1)

    def test_shock_expires_after_eight_seconds(self):
        # Engage shocks half the time at 1s. Slashes landing before 9s gain 10%, later ones nothing.
        self.lua.execute('kit.skills[3].parts[1].shock=.5 kit.skills[3].parts[1].time=1')
        r = self.run_plan('{1}', 11, '{3}')
        self.assertAlmostEqual(r.total, 60+15*110+5*100)

    def test_unaffordable_loop_is_rejected(self):
        self.lua.execute('kit.mana=25')
        found = self.lua.eval('M.loops(kit,20,{must=3})')
        self.assertIsNone(found[1])

    def test_search_finds_the_combo_and_never_loops_parry(self):
        found = self.lua.eval('M.loops(kit,6,{})')
        self.assertEqual(sorted(set(found[1].loop.values()) & {5}), [])
        best = found[1].total
        self.assertGreaterEqual(best, self.run_plan('{1}', 6).total)
        self.lua.execute('kit.skills[1].parts[2].hit=2000')
        top = self.lua.eval('M.loops(kit,6,{})')[1]
        self.assertIn(2, list(top.loop.values()))
        self.lua.globals().top = top
        self.assertGreater(self.lua.eval('M.breakeven(kit,{loop=top.loop},6)'), .5)
        self.lua.execute('kit.skills[1].parts[2].hit=0')
        simple = self.lua.eval('M.pick(M.loops(kit,6,{}),1)')
        self.assertEqual(self.m.distinct(simple.loop), 1)

if __name__ == '__main__':
    unittest.main()
