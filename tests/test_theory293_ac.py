import unittest
import theory293_ac as a
class ACTests(unittest.TestCase):
    def test_zero_budget(self):
        for arm in ('length','cyclic'):
            r=a.run(((1,),(2,)),0,arm);self.assertEqual(r['total_modeled_work'],0)
    def test_paid_target(self):
        for arm in ('length','cyclic'):
            r=a.run(((1,),(2,)),2048,arm);self.assertEqual(r['status'],'found');a.p.independent_replay(r['certificate'])
    def test_arm(self):
        with self.assertRaises(ValueError):a.run(((1,),(2,)),2048,'unknown')
if __name__=='__main__':unittest.main()
