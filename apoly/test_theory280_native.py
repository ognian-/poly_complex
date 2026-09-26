import unittest
from theory258_constructors import GuardError
from theory280_native import lattice_moment,engine

class NativeTests(unittest.TestCase):
    def base(self):return {'relation_basis':[[0,2]],'weights':[1,2,1],'moment_order':2,'coefficient':'Z'}
    def test_disconnected(self):
        r=lattice_moment([self.base()])['value']
        self.assertEqual((r['moment'],r['zero_mass'],r['component_count']),(768,[1,2],2))
        self.assertFalse(r['convergence_of_unspecified_sequence_certified'])
    def test_identity_component(self):
        p=self.base();p['relation_basis']=[[0,1]]
        self.assertEqual(lattice_moment([p])['value']['moment'],0)
    def test_hostiles(self):
        for patch in [{'relation_basis':[[0,2],[0,4]]},{'relation_basis':[[0,0]]},
          {'relation_basis':[[False,2]]},{'relation_basis':[[0,33]]},{'moment_order':True},
          {'moment_order':5},{'weights':[1,1.5,1]},{'coefficient':'R'},{'extra':1}]:
            p=self.base();p.update(patch)
            with self.assertRaises(GuardError):lattice_moment([p])
    def test_inherited(self):
        e=engine([]);self.assertEqual((len(e._rules),len(e._interfaces)),(83,89))
        self.assertIn('character-kernel-exact',e._rules)
if __name__=='__main__':unittest.main()
