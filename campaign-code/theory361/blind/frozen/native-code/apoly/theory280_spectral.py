"""Supplied relation-lattice moments; no inference of infinite persistence."""
from fractions import Fraction
from math import gcd,comb
from itertools import product
import unittest
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory278_spectral import gram_polynomial,convolution,ROOTS
from theory279_spectral import kernel_packet

def validate(basis,weights,p):
    if type(basis) is not list or len(basis)>2:raise ValueError('0..2 independent relation rows')
    for v in basis:
        if type(v) is not list or len(v)!=2 or any(type(x) is not int or abs(x)>32 for x in v):raise ValueError('literal bounded integer row')
        if v==[0,0]:raise ValueError('zero row is not a lattice basis')
    if len(basis)==2 and basis[0][0]*basis[1][1]==basis[0][1]*basis[1][0]:raise ValueError('independent basis required')
    if type(weights) is not list or len(weights)!=3 or any(type(x) is not int or not 1<=x<=4 for x in weights):raise ValueError('three literal positive weights <=4')
    if type(p) is not int or not 0<=p<=4:raise ValueError('literal moment order 0..4')

def coordinates(basis,h):
    if not basis:return [] if h==(0,0) else None
    if len(basis)==1:
        a,b=basis[0];x,y=h
        if a*y!=b*x:return None
        return [Fraction(x,a) if a else Fraction(y,b)]
    (a,b),(c,d)=basis;x,y=h;det=a*d-b*c
    return [Fraction(d*x-c*y,det),Fraction(a*y-b*x,det)]

def contains(basis,h):
    v=coordinates(basis,h)
    return v is not None and all(t.denominator==1 for t in v)

def order(basis,h):
    v=coordinates(basis,h)
    if v is None:return None
    n=1
    for x in v:n=n*x.denominator//gcd(n,x.denominator)
    return n

def relation_moment(basis,weights,p):
    validate(basis,weights,p)
    poly=gram_polynomial(ROOTS,weights);power={(0,0):1}
    for _ in range(p):power=convolution(power,poly)
    kept=[{'frequency':list(h),'coefficient':v} for h,v in sorted(power.items()) if contains(basis,h)]
    r=len(basis)
    components=(1 if r==0 else gcd(*[abs(x) for x in basis[0]]) if r==1 else abs(basis[0][0]*basis[1][1]-basis[0][1]*basis[1][0]))
    orders=[order(basis,h) for h in ROOTS]
    if r<2:
        zero=sum((Fraction(1,n) for n in orders if n is not None),Fraction(0))
    else:
        zero=sum((Fraction(1,n) for n in orders),Fraction(0))-Fraction(2,components)
    return {'relation_basis':basis,'weights':weights,'moment_order':p,
      'moment':sum(t['coefficient'] for t in kept),'dimension':2-r,
      'component_count':components,'character_orders':orders,
      'zero_mass':[zero.numerator,zero.denominator],
      'retained_fourier_terms':kept,'fourier_support_size':len(power),
      'convergence_of_unspecified_sequence_certified':False,
      'authority':'exact supplied lattice and Laurent polynomial only','automatic_promotions':0}

def finite_moment(matrix,n,w,p):
    poly=gram_polynomial(ROOTS,w);power={(0,0):1}
    for _ in range(p):power=convolution(power,poly)
    (a,b),(c,d)=matrix
    return sum(v for (x,y),v in power.items() if (a*x+c*y)%n==0 and (b*x+d*y)%n==0)

class SpectralTests(unittest.TestCase):
    def test_disconnected_moments(self):
        for p in range(1,5):
            r=relation_moment([[0,2]],[1,2,1],p)
            self.assertEqual(r['moment'],16**p*comb(2*p,p)//2)
            self.assertEqual(r['zero_mass'],[1,2]);self.assertEqual(r['component_count'],2)
            self.assertEqual(relation_moment([[0,1]],[1,2,1],p)['moment'],0)
    def test_eventual_exact_moments(self):
        for d,w,p in product(range(2,6),[(1,1,1),(1,2,1)],range(1,4)):
            limit=relation_moment([[0,d]],list(w),p)['moment']
            n=d*(4*p+7)
            self.assertEqual(finite_moment(((1,0),(0,n//d)),n,w,p),limit)
    def test_disconnected_pdet(self):
        for n in range(2,26,2):
            packet=kernel_packet(((1,0),(0,n//2)),n,(1,2,1))
            self.assertEqual(packet['rank'],n*(n-2)//2)
            self.assertEqual(int(packet['pdet']),(16**(n-2)*(n//2)**4)**(n//2))
    def test_lattice_order_membership(self):
        for basis in [[],[[2,3]],[[0,2]],[[2,0],[1,3]],[[1,2],[2,1]]]:
            for h in product(range(-3,4),repeat=2):
                n=order(basis,h)
                if n is not None:
                    self.assertTrue(contains(basis,tuple(n*x for x in h)))
                    self.assertTrue(all(not contains(basis,tuple(k*x for x in h)) for k in range(1,n)))
    def test_finite_limit(self):
        basis=[[3,0],[0,2]]
        for p in range(5):
            self.assertEqual(relation_moment(basis,[1,2,1],p)['moment'],finite_moment(((2,0),(0,3)),6,(1,2,1),p))
    def test_literal_guards(self):
        bad=[([[0,True]],[1,2,1],1),([[0,0]],[1,2,1],1),([[1,1],[2,2]],[1,2,1],1),([[0,2]],[1,0,1],1),([[0,2]],[1,2,1],True),([[0,2]],[1,2,1],5)]
        for args in bad:
            with self.assertRaises(ValueError):relation_moment(*args)

def build():
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(SpectralTests))
    if not result.wasSuccessful():raise SystemExit(1)
    pins=lambda p:{'path':p,'sha256':file_sha(ROOT/p)}
    install('theory280-spectral.json',json_data({'schema':'Theory280PersistentImage-v1',
      'proof':pins('theory280-spectral.md'),'code':pins('apoly/theory280_spectral.py'),
      'tests':result.testsRun,'current_relations':[relation_moment(b,[1,2,1],p) for b in [[],[[0,1]],[[0,2]],[[-2,1]],[[3,0],[0,2]]] for p in [1,2]],
      'disconnected_finite_packets':[kernel_packet(((1,0),(0,n//2)),n,(1,2,1)) for n in [2,4,6,10]],
      'authority':'finite exact checks; analytic assertions have separate proof and independent review',
      'automatic_promotions':0}))

if __name__=='__main__':
    import sys
    if '--check' in sys.argv:unittest.main(argv=['theory280_spectral'],verbosity=2)
    else:build()
