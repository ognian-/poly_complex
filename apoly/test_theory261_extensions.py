import unittest
from theory261_extensions import engine
from theory261_lattices import dihedral_packet

class ExtensionTests(unittest.TestCase):
    def test_synthesized_recipes_detached(self):
        from theory261_cm_cycles import construct
        p={'carrier':'E=C/(Z+iZ)','coefficient':'Q','n':1,'codimension':1,'class':[1]}
        first=construct('cm-cycle-synthesis',p)
        first['value']['cycle'][0]['divisor_product'][0]='corrupted'
        first['value']['divisor_recipes']['H1']='corrupted'
        second=construct('cm-cycle-synthesis',p)
        self.assertNotIn('corrupted',str(second))

    def test_lattice_program(self):
        e=engine([{'id':'even','type':'IntegralCharacterPacket','value':dihedral_packet(True)}])
        goal=e.translate('Do the weights of even cut out the target torus?')['goal']
        r=e.search(goal,reviewer='unit-test',evidence='explicit fixture',checker_budget=2)
        self.assertEqual(r['status'],'constructed');self.assertEqual(r['checker_calls'],2)

    def test_actual_cycle_to_stabilizer(self):
        p={'carrier':'E=C/(Z+iZ)','coefficient':'Q','n':2,'codimension':1}
        e=engine([{'id':'E2','type':'CMProduct','value':p}])
        goal=e.translate('Compute the diagonal cycle stabilizer on E2?')['goal']
        r=e.search(goal,reviewer='unit-test',evidence='native CM diagonal',checker_budget=3)
        self.assertEqual(r['status'],'constructed');self.assertTrue(r['result']['common_kernel_equals_target'])

    def test_actual_cycle_synthesis(self):
        p={'carrier':'E=C/(Z+iZ)','coefficient':'Q','n':2,'codimension':1}
        e=engine([{'id':'E2','type':'CMProduct','value':p},
                  {'id':'Delta','type':'CMClass','value':{**p,'class':[1,0,-1,1,0,1]}}])
        goal=e.translate('Construct an algebraic cycle on E2 representing Delta.')['goal']
        r=e.search(goal,reviewer='unit-test',evidence='native CM diagonal',checker_budget=2)
        self.assertEqual(r['status'],'constructed');self.assertTrue(r['result']['reconstruction_exact'])

    def test_wrong_degree(self):
        p={'carrier':'E=C/(Z+iZ)','coefficient':'Q','n':2,'codimension':1}
        q={**p,'codimension':2,'class':[1]}
        e=engine([{'id':'E2','type':'CMProduct','value':p},{'id':'wrong','type':'CMClass','value':q}])
        r=e.search(e.bind('cm-cycle-synthesis',['E2','wrong']),reviewer='test',evidence='hostile',checker_budget=2)
        self.assertIsNone(r['certificate']);self.assertEqual(r['events'][-1]['result']['status'],'rejected')

if __name__=='__main__':unittest.main()
