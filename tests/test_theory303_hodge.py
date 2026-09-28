import unittest
from itertools import product
from collections import defaultdict
import sympy as s
from theory303_hodge import projector,expand_projector,character_selected,seed_pair_products,gram,coordinates
from theory301_hodge import unit_orbit,seed_support,seed_equations,reduce_parameter

class Hodge(unittest.TestCase):
    def test_kernel_character_selection(self):
        for a in ((4,4),(2,6),(1,7),(6,1,5,4),(4,4,4,4),(2,6,2,6)):
            p=projector(a);selected={b for b in product(range(8),repeat=len(a)-1) if character_selected(p,b)}
            self.assertEqual(selected,{b[:-1] for b in unit_orbit(a)})
    def test_actual_group_algebra_idempotents(self):
        for a in ((4,4),(2,6),(1,7),(6,1,5,4)):
            p=expand_projector(a);out=defaultdict(lambda:s.Integer(0))
            for x,c in p.items():
                for y,d in p.items():out[tuple((i+j)%8 for i,j in zip(x,y))]+=c*d
            self.assertEqual({x:c for x,c in out.items() if c},p)
            self.assertEqual(sum(p.values()),0)
            self.assertEqual({tuple(-j%8 for j in x):c for x,c in p.items()},p)
    def test_complementary_seed_products(self):self.assertEqual(seed_pair_products(),{'point2':-64,'surface4':131072,'six6':-16777216})
    def test_ramanujan_orthogonality(self):
        z=s.symbols('z')
        for d in (2,4,8):
            r=s.totient(d);phi=s.cyclotomic_poly(d,z)
            for k in range(-int(r)+1,int(r)):
                value=s.rem(sum(z**((u*k)%d) for u in range(d) if s.gcd(u,d)==1),phi,z)
                self.assertEqual(value,r if k==0 else 0)
    def test_gram_values(self):
        for a,q in [((4,4),s.Rational(1,8)),((2,6),s.Rational(1,4)),((1,7),s.Rational(1,2)),((6,1,5,4),-16),((1,1,6,5,5,6),32)]:
            self.assertEqual(gram(a)['diagonal'],q)
    def test_independent_full_CI_self_intersections(self):
        t=s.symbols('t')
        for kind,degrees,N in [('surface4',(2,4),4),('six6',(2,2,4),6)]:
            support=seed_support(kind);_,a,n,v,_,_=seed_equations(kind)
            top=sum(reduce_parameter(c*support[tuple(8-x for x in alpha)],a,n,v) for alpha,c in support.items())
            deg=s.prod(degrees);normal=s.prod(1+d*t for d in degrees)/(1+8*t)
            self_int=deg*s.series(normal,t,0,N//2).removeO().coeff(t,N//2-1)
            self.assertEqual(s.simplify(self_int-deg**2/s.Integer(8)),-top/s.Integer(8)**(N+1))
    def test_coordinate_inverse_and_projector_matrix(self):
        a=(6,1,5,4);c=[s.Rational(1,2),-3,0,7];k=gram(a)['diagonal']
        out=coordinates(a,[k*x for x in c]);self.assertEqual(out['cycle_coefficients'],tuple(c))
        G=gram(a)['matrix'];self.assertEqual(G*(s.eye(4)/k),s.eye(4))
        self.assertFalse(out['arbitrary_period_comparison_constructed'])
    def test_guards(self):
        with self.assertRaises(ValueError):projector((1,1,4,6,6,6))
        with self.assertRaises(ValueError):coordinates((1,7),[1])
        with self.assertRaises(ValueError):coordinates((1,7),[1.,2,3,4])
        with self.assertRaises(ValueError):expand_projector((1,1,6,5,5,6))

if __name__=='__main__':unittest.main()
