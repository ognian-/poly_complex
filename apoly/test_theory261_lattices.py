import unittest
from copy import deepcopy
from theory261_lattices import construct, cm_diagonal_packet, dihedral_packet
from theory261_cm_cycles import build, construct as cm_construct

class CharacterTests(unittest.TestCase):
    def test_raw_even_separation(self):
        raw=construct('lattice-stabilizer',dihedral_packet(False))['value']
        even=construct('lattice-stabilizer',dihedral_packet(True))['value']
        self.assertEqual(raw['quotient_torsion'],[2])
        self.assertEqual(even['quotient_torsion'],[])
        self.assertTrue(even['common_kernel_equals_target'])

    def test_nonprimitive_character(self):
        self.assertEqual(construct('stabilizer-equality',cm_diagonal_packet(2))['status'],'obstructed')
        self.assertEqual(construct('stabilizer-equality',cm_diagonal_packet())['status'],'constructed')

    def test_invalid_kernel(self):
        p=cm_diagonal_packet();p['kernel_basis']=[[2],[-2]]
        self.assertEqual(construct('lattice-stabilizer',p)['status'],'rejected')

    def test_wrong_ambient(self):
        p=cm_diagonal_packet();p['ambient_basis']=[[2,0],[0,2]]
        self.assertEqual(construct('lattice-stabilizer',p)['status'],'rejected')

    def test_positive_dimensional_residual(self):
        p=cm_diagonal_packet();p['raw_weights']=[[],[]]
        out=construct('lattice-stabilizer',p)['value']
        self.assertEqual(out['quotient_free_rank'],1)
        self.assertFalse(out['common_kernel_equals_target'])

    def test_forged_shortcut(self):
        self.assertEqual(construct('stabilizer-equality',{'common_kernel_equals_target':True})['status'],'rejected')

    def test_characteristic_and_numeric_guards(self):
        for key,value in [('characteristic',2),('characteristic',False),('object_id','')]:
            p=cm_diagonal_packet();p[key]=value
            self.assertEqual(construct('lattice-stabilizer',p)['status'],'rejected')
        p=cm_diagonal_packet();p['raw_weights'][0][0]=1.0
        self.assertEqual(construct('lattice-stabilizer',p)['status'],'rejected')

    def test_zero_kernel(self):
        p={'object_id':'zero-kernel','characteristic':0,'ambient_basis':[[1]],
           'restriction':[[1]],'kernel_basis':[[]],'raw_weights':[[0]]}
        self.assertTrue(construct('lattice-stabilizer',p)['value']['common_kernel_equals_target'])

class CMCycleTests(unittest.TestCase):
    def packet(self,n=2,p=1):
        return {'carrier':'E=C/(Z+iZ)','coefficient':'Q','n':n,'codimension':p}

    def test_dimensions(self):
        for n,p,expected in [(1,1,1),(2,1,4),(2,2,1),(3,1,9),(3,2,9),(4,2,36),(4,3,16),(4,4,1)]:
            self.assertEqual(build(n,p)['rational_hodge_dimension'],expected)

    def test_native_diagonal(self):
        p=self.packet();p['class']=[1,0,-1,1,0,1]
        out=cm_construct('cm-cycle-synthesis',p)
        self.assertEqual(out['status'],'constructed')
        self.assertTrue(out['value']['reconstruction_exact'])

    def test_hostile_nonhodge(self):
        p=self.packet();p['class']=[0,1,0,0,0,0]
        self.assertEqual(cm_construct('cm-cycle-synthesis',p)['status'],'obstructed')

    def test_wrong_carrier_and_float(self):
        p=self.packet();p['carrier']='Fermat octic'
        self.assertEqual(cm_construct('cm-cycle-basis',p)['status'],'rejected')
        p=self.packet();p['class']=[0.0]*6
        self.assertEqual(cm_construct('cm-cycle-synthesis',p)['status'],'rejected')

    def test_cached_output_detached(self):
        p=self.packet();out=cm_construct('cm-cycle-basis',p)
        out['value']['cycle_matrix'][0][0]=77
        self.assertNotEqual(cm_construct('cm-cycle-basis',p)['value']['cycle_matrix'][0][0],77)

if __name__=='__main__':unittest.main()
