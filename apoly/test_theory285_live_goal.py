"""The independently supplied live goal must equal its interface translation."""
import json
from pathlib import Path
import unittest
from theory285_native import engine
ROOT=Path(__file__).resolve().parents[1]

class LiveGoalTests(unittest.TestCase):
    def test_live_and_historical_goal_boundaries(self):
        read=lambda p:json.loads((ROOT/'search-examples'/p).read_text())
        e=engine(read('t285-gamma-inputs.json'))
        translated=e.translate(read('t285-gamma-request.json'))['goal']
        live=read('t285-gamma-goal.json')
        old=read('t285-gamma-goal-direct-v1.json')
        self.assertEqual(translated,live)
        self.assertNotEqual(translated,old)
        self.assertEqual(old['accepted_statuses'],['constructed'])
        plan=e.plan(live)
        result=e.execute(plan,goal=live,reviewer='Theory285 endpoint repair',
                         evidence='literal goal equality, no guard relaxation',checker_budget=1)
        self.assertEqual(result['status'],'constructed')

if __name__=='__main__':unittest.main()
