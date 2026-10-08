import sys,unittest
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'apoly'))
import theory357_primitive_cm as c

class PrimitiveCMTests(unittest.TestCase):
    def test_actual_cyclotomic_field_and_projectors(self):
        self.assertEqual(c.Z**5,c.ONE)
        self.assertEqual(sum((c.Z**i for i in range(5)),c.k(0)),c.k(0))
        for j in range(1,5):
            self.assertEqual(c.substitute(c.eigen(j),c.action()),c.scale(c.eigen(j),c.Z**j))
        with self.assertRaises(ValueError):c.projector(0)
    def test_complete_relabels_and_actual_top_degree(self):
        r=c.certificate();self.assertEqual(r['physical_old_indices'],(1,4,3,2))
        self.assertEqual(r['physical_output_indices'],[4,1,2,3])
        self.assertEqual(r['top_wedge_coefficient'],['-1/25','0','-2/25','-2/25'])
        self.assertEqual(r['top_wedge_coefficient_square'],['1/125','0','0','0'])
        self.assertEqual(r['rational_component_rank'],4)
        self.assertEqual(r['output_codimension'],2)
        self.assertEqual(r['graph_kernel_hostile_output_codimension'],6)
    def test_projector_sum_and_orthogonality(self):
        total=c.add(*(c.eigen(j) for j in range(1,5)))
        self.assertEqual(total,c.gen(0))
        T=c.action()
        for j in range(1,5):
            vector=c.eigen(j);powers=[vector]
            for _ in range(3):powers.append(c.substitute(powers[-1],T))
            for m in range(1,5):
                projected=c.add(*(c.scale(v,a) for v,a in zip(powers,c.projector(m))))
                self.assertEqual(projected,vector if m==j else {})
    def test_pairing_routes_and_principal_sign(self):
        # Formal exterior coefficients are exact; theta belongs to the
        # actual geometry only when its supplied coefficients/normalization do.
        e={j:c.eigen(j) for j in range(1,5)}
        t=c.product([e[j] for j in [1,4,3,2]])
        theta=c.add(c.scale(c.wedge(e[1],e[4]),2),c.scale(c.wedge(e[2],e[3]),3))
        self.assertEqual(c.scale(c.wedge(theta,theta),F(1,2)),c.scale(t,-6))
        self.assertEqual(c.product([c.eigen(4,0),c.eigen(1,4),c.eigen(2,8),c.eigen(3,12)]),
                         c.wedge(c.wedge(c.eigen(4,0),c.eigen(1,4)),c.wedge(c.eigen(2,8),c.eigen(3,12))))

if __name__=='__main__':unittest.main()
