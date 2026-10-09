"""Exact character-kernel products; asymptotic proofs are separate written mathematics."""
from fractions import Fraction
from functools import reduce
from itertools import product
from math import gcd
import unittest
from theory257_adjudication import ROOT, install, json_data, file_sha
from theory278_spectral import matrix_certificate, image_forms, gram_polynomial, convolution, ROOTS

def kernel_packet(matrix,n,weights):
    a,b=matrix;det=a[0]*b[1]-a[1]*b[0]
    if not det or n<2:raise ValueError('nonsingular integral matrix and N>=2')
    forms=image_forms(matrix)
    d1=reduce(gcd,(abs(v) for row in matrix for v in row))
    d2=abs(det)//d1
    k0=gcd(d1,n)*gcd(d2,n)
    kernels=[n*gcd(n,gcd(abs(x),abs(y))) for x,y in forms]
    orders=[n*n//k for k in kernels];relative=[k//k0 for k in kernels]
    parts=[]
    for i in range(3):
        denom=1
        for j in range(3):
            if j!=i:denom*=relative[j]
        value=Fraction(orders[i]**(2*kernels[i]),denom**(2*k0))
        assert value.denominator==1 and value>=1
        parts.append(value.numerator)
    pdet=1
    for v,w in zip(parts,weights):pdet*=v**w
    return {'matrix':[list(r) for r in matrix],'N':n,'weights':list(weights),
      'smith_factors':[d1,d2],'kernel_sizes':kernels,'common_kernel_size':k0,
      'character_orders':orders,'relative_kernel_sizes':relative,
      'factor_products':[str(v) for v in parts],
      'rank':n*n-sum(kernels)+2*k0,'nullity':sum(kernels)-2*k0,
      'pdet':str(pdet),'coefficient':'Z',
      'authority':'exact finite kernel sizes and cyclotomic products; not a proof of an analytic limit',
      'automatic_promotions':0}

def enumerated_kernels(matrix,n):
    forms=image_forms(matrix)
    sets=[{(x,y) for x,y in product(range(n),repeat=2) if (a*x+b*y)%n==0}
      for a,b in forms]
    return sets

def moment(forms,w,p):
    polynomial=gram_polynomial(forms,w);q={(0,0):1}
    for _ in range(p):q=convolution(q,polynomial)
    return q.get((0,0),0)

class CharacterKernelTests(unittest.TestCase):
    def test_smith_kernel_and_intersections(self):
        count=0
        for a,b,c,d in product(range(-2,3),repeat=4):
            if a*d==b*c:continue
            for n in range(2,7):
                matrix=((a,b),(c,d));p=kernel_packet(matrix,n,(1,1,1));sets=enumerated_kernels(matrix,n)
                self.assertEqual(p['kernel_sizes'],[len(s) for s in sets])
                self.assertEqual(p['common_kernel_size'],len(sets[0]&sets[1]))
                self.assertEqual(sets[0]&sets[1],sets[1]&sets[2])
                self.assertEqual(sets[0]&sets[1],sets[0]&sets[2])
                self.assertEqual(p['rank'],n*n-len(set.union(*sets)));count+=1
        self.assertEqual(count,2480)

    def test_actual_gram_products(self):
        for matrix,n,w in [(((1,0),(0,2)),4,(1,2,1)),(((1,1),(1,-1)),4,(2,1,1)),
          (((2,0),(0,2)),4,(1,1,1)),(((1,2),(2,1)),3,(1,1,2)),
          (((1,0),(2,3)),3,(1,1,1)),(((1,0),(2,4)),4,(1,2,1)),
          (((1,-1),(2,1)),4,(2,1,2)),(((1,0),(0,3)),3,(1,1,1))]:
            expected=kernel_packet(matrix,n,w);actual=matrix_certificate(image_forms(matrix),w,n)
            self.assertEqual(expected['rank'],actual['rank'])
            self.assertEqual(expected['pdet'],actual['pdet'])

    def test_diagonal_dynamic_families(self):
        for n in range(2,30):
            p=kernel_packet(((1,0),(0,n)),n,(1,1,1))
            self.assertEqual(p['rank'],0);self.assertEqual(p['pdet'],'1')
        for n in [5,7,11,13,17,19,23]:
            p=kernel_packet(((1,0),(2,n)),n,(1,2,1))
            self.assertEqual(p['character_orders'],[n,n,n])
            self.assertEqual(p['rank'],n*n-n)
            self.assertEqual(int(p['pdet']),n**(8*n))

    def test_factor_product_upper_bound(self):
        for matrix in [((1,0),(2,7)),((3,2),(1,4)),((2,0),(0,6))]:
            for n in range(2,17):
                p=kernel_packet(matrix,n,(1,2,3))
                for v,k,order in zip(p['factor_products'],p['kernel_sizes'],p['character_orders']):
                    self.assertLessEqual(int(v),order**(2*k));self.assertGreaterEqual(int(v),1)

    def test_spectral_law_separator(self):
        circle=((1,0),(2,0),(3,0));w=(1,2,1)
        self.assertNotEqual(moment(ROOTS,w,1),moment(circle,w,1))

    def test_degree_is_not_kernel_packet(self):
        p=kernel_packet(((1,0),(0,2)),4,(1,2,1))
        q=kernel_packet(((1,1),(1,-1)),4,(1,2,1))
        self.assertEqual(p['smith_factors'],q['smith_factors'])
        self.assertNotEqual(p['kernel_sizes'],q['kernel_sizes'])
        self.assertNotEqual(p['pdet'],q['pdet'])

def build():
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(CharacterKernelTests))
    if not result.wasSuccessful():raise SystemExit(1)
    pin=lambda p:{'path':p,'sha256':file_sha(ROOT/p)}
    install('theory279-spectral.json',json_data({'schema':'Theory279CharacterKernelSpectra-v1',
      'proof':pin('theory279-spectral.md'),'code':pin('apoly/theory279_spectral.py'),
      'necessary_parent':pin('theory278-spectral.md'),'tests':result.testsRun,
      'enumerated_kernel_cases':2480,'actual_integer_gram_cases':8,
      'same_smith_different_kernel':[kernel_packet(a,4,(1,2,1)) for a in [((1,0),(0,2)),((1,1),(1,-1))]],
      'dynamic_moment_separator':{'weights':[1,2,1],'A2_moment':moment(ROOTS,(1,2,1),1),
        'circle_moment':moment(((1,0),(2,0),(3,0)),(1,2,1),1)},
      'scope':'finite companions only; written proof and separate skeptical review justify analytic conclusions',
      'automatic_promotions':0,'global_benchmark_discharge':0}))

if __name__=='__main__':
    import sys
    if '--check' in sys.argv:unittest.main(argv=['theory279_spectral'],verbosity=2)
    else:build()
