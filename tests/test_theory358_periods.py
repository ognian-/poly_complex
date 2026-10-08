from fractions import Fraction as F
from itertools import combinations,product
import unittest
import theory358_periods as p
try:
    from sage.all import ZZ,QQbar,matrix,NumberField,PolynomialRing
except ImportError:
    matrix=None


class MarkedBoundaryTori(unittest.TestCase):
    def test_all_thirty_integral_native_cycles_and_incidence(self):
        cycles={(I,k):p.native_torus(I,k) for I in p.TRIPLES for k in range(3)}
        norms={I:p.native.add(*[(cycles[I,k],1) for k in range(3)]) for I in p.TRIPLES}
        for S in combinations(range(5),2):
            relation=p.native.add(*[(norms[I],(-1)**I.index(next(r for r in I if r not in S)))
                                   for I in p.TRIPLES if set(S).issubset(I)])
            self.assertEqual(relation,{})
        self.assertEqual(sorted(len(c) for c in cycles.values()),[27]*12+[54]*18)

    def test_deck_marking_on_every_actual_sheet_family(self):
        for I in p.TRIPLES:
            j,ell=p.stratum_guard(I,0)
            for k in range(3):
                chain=p.native_torus(I,k)
                for deck in product(range(3),repeat=4):
                    moved={}
                    for address,c in chain.items():
                        vertex,axes=p.native.decode_cell(3,address)
                        target=tuple((v+d)%3 for v,d in zip(vertex,deck))
                        moved[p.native.cell_address(target,axes)]=c
                    sheet=(k+deck[ell-1]-(0 if j==0 else deck[j-1]))%3
                    self.assertEqual(moved,p.native_torus(I,sheet))

    @unittest.skipIf(matrix is None,'installed Sage interpreter supplies exact lattices')
    def test_rank_saturation_and_period_rank(self):
        labels=p.native.top_labels()
        columns=[p.top_coordinates(I,k) for I in p.TRIPLES for k in range(3)]
        A=matrix(ZZ,84,30,lambda i,j:columns[j].get(labels[i],0))
        S=A.smith_form()[0]
        self.assertEqual(A.rank(),24)
        self.assertEqual([S[i,i] for i in range(24)],[1]*24)
        ring=PolynomialRing(ZZ,'e');e=ring.gen();K=NumberField(e**2-e+1,'eta');eta=K.gen()
        forms=[(I,0) for I in p.TRIPLES if 0 not in I]+[(I,a) for I in p.TRIPLES for a in (1,2)]
        cycles=[(I,k) for I in p.TRIPLES for k in range(3)]
        B=matrix(K,24,30,lambda i,j:sum(x*eta**r for r,x in enumerate(p.normalized_period(*forms[i],*cycles[j]))))
        self.assertEqual(B.rank(),24)

    @unittest.skipIf(matrix is None,'installed Sage interpreter supplies exact points')
    def test_literal_points_on_all_thirty_tori(self):
        for I in p.TRIPLES:
            for k in range(3):
                a=p.actual_point(I,k,F(1,4),(F(0),F(1,3),F(2,3)))
                self.assertEqual(a['equation_residual'],0)
                self.assertTrue(a['all_coordinates_nonzero'])
        for radius in (F(0),F(-1,4),F(1)):
            with self.assertRaises(ValueError):
                p.actual_point((0,1,2),0,radius,(F(0),F(0),F(0)))

    @unittest.skipIf(matrix is None,'installed Sage interpreter supplies exact points')
    def test_actual_phase_endpoints_with_changed_chart(self):
        import theory358_phase as phase
        radius=F(1,4)
        for I in p.TRIPLES:
            j,ell=p.stratum_guard(I,0)
            for k in range(3):
                for turns in ((F(0),F(1,3),F(2,3)),(F(1,6),F(1,3),F(2,3))):
                    phases={j:F(0),ell:F(1,6)+F(k,3)}
                    phases.update(dict(zip(I,turns)))
                    s=1+radius**3*sum((-1)**int(6*t) for t in turns)
                    moduli={j:F(1),ell:s,**{i:radius**3 for i in I}}
                    affine_phases=tuple(phase.modulo(phases[i]-phases[0]) for i in range(1,5))
                    affine_moduli=tuple(moduli[i]/moduli[0] for i in range(1,5))
                    phase.actual_affine_point(affine_phases,affine_moduli)
                    endpoint,_=phase.phase_retract(affine_phases)
                    self.assertEqual(endpoint,affine_phases)

    def test_algebraic_character_periods_and_cross_strata(self):
        for I in p.TRIPLES:
            for J in p.TRIPLES:
                for k in range(3):
                    for a in (1,2):
                        if I!=J:
                            self.assertEqual(p.normalized_period(I,a,J,k),(0,0))
        for I in p.TRIPLES:
            for a in (1,2):
                coefficients=[p.normalized_period(I,a,I,k) for k in range(3)]
                self.assertEqual(tuple(sum(c[r] for c in coefficients) for r in range(2)),(0,0))
                self.assertTrue(all(c!=(0,0) for c in coefficients))

    @unittest.skipIf(matrix is None,'installed Sage interpreter supplies exact points')
    def test_literal_receiver_guards_and_serialization(self):
        import json
        result=p.receive_packet(p.fixture());json.dumps(result)
        self.assertEqual(result['input_sort'],p.INPUT_SORT)
        self.assertTrue(result['analysis']['actual_equation_exact_zero'])
        self.assertFalse(result['analysis']['all84_period_basis'])
        self.assertFalse(result['analysis']['standard_Pham_chain_cast_into_X'])
        for key,value in [('automatic_promotions',False),('source_card_cast',True),
                          ('sheet',True),('stratum',[0,0,1]),('radius','1'),('radius','0.25')]:
            packet=p.fixture();packet[key]=value
            with self.assertRaises(ValueError):p.receive_packet(packet)


if __name__=='__main__':unittest.main()
