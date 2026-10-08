"""Exact finite character/Gram companions; real analytic theorems live in the proof."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd
import argparse
import unittest
import sympy as sp
from theory257_adjudication import ROOT, install, json_data, file_sha

ROOTS=((1,0),(0,1),(1,1))

def convolution(p,q):
    out=defaultdict(int)
    for (i,j),v in p.items():
        for (k,l),w in q.items():out[i+k,j+l]+=v*w
    return {k:v for k,v in out.items() if v}

def boundary(forms,weights):
    p={(0,0):1}
    for v,n in zip(forms,weights):
        for _ in range(n):p=convolution(p,{(0,0):1,tuple(v):-1})
    return p

def gram_polynomial(forms,weights):
    p=boundary(forms,weights)
    return convolution(p,{(-i,-j):v for (i,j),v in p.items()})

def image_forms(matrix):
    r,s=matrix
    return (tuple(r),tuple(s),(r[0]+s[0],r[1]+s[1]))

def matrix_certificate(forms,weights,n):
    p=boundary(forms,weights);d=sp.zeros(n*n)
    for x,y in product(range(n),repeat=2):
        for (i,j),v in p.items():d[((x+i)%n)*n+(y+j)%n,x*n+y]+=v
    gram=d.T*d;rank=gram.rank();char=[int(v) for v in gram.charpoly().all_coeffs()]
    poly=gram_polynomial(forms,weights)
    finite_trace=F(int(sp.trace(gram)),n*n)
    congruence=sum(v for (i,j),v in poly.items() if i%n==0 and j%n==0)
    assert finite_trace==congruence
    energy=sum(v*v for v in p.values())
    assert poly[0,0]==energy
    return {'forms':[list(v) for v in forms],'weights':list(weights),'N':n,
      'rank':rank,'nullity':n*n-rank,'characteristic_polynomial':char,
      'pdet':str(abs(char[rank])),'ordinary_determinant':int(gram.det()),
      'finite_normalized_trace':str(finite_trace),'group_first_trace':energy,
      'boundary':[list(map(int,d.row(i))) for i in range(n*n)]}

def diagonal_formula(weights,n,d):
    a,b,c=weights;g=gcd(n,d);m=n//g
    value=F(n)**(2*(a+c)*(n-g))*F(m)**(2*g*(b*(n-2)-a-c))
    return (n-g)*(n-2),value

def response(weights):
    w=[F(x) for x in weights]
    if len(w)<3 or min(w)<=0:raise ValueError('positive weights and at least three directions')
    total=sum(w);maximum=max(w);den=max(total,2*maximum)
    return {'weights':[str(x) for x in w],'alpha':str(1/den),
      'leading_log_power':int(total==2*maximum),'NS_convention':str(2/den)}

def lattice_index(forms):
    minors=[abs(a*d-b*c) for i,(a,b) in enumerate(forms) for c,d in forms[i+1:]]
    value=0
    for m in minors:value=gcd(value,m)
    return value

def critical_constant_ratio(forms,weights):
    """Geometric factor relative to Gamma(alpha)/(8pi²M²); exact algebraic for rational weights."""
    w=[F(x) for x in weights];h=w.index(max(w));m=w[h]
    if sum(w)!=2*m:raise ValueError('critical wall required')
    x,y=forms[h];factor=sp.Integer(lattice_index(forms))
    for j,(a,b) in enumerate(forms):
        if j!=h:
            det=abs(x*b-y*a)
            if not det:raise ValueError('parallel directions forbidden')
            exponent=w[j]/m
            factor*=sp.Integer(det)**(-sp.Rational(exponent.numerator,exponent.denominator))
    return sp.simplify(factor)

class RealFoldSpectralTests(unittest.TestCase):
    def test_real_rational_scaling_threshold(self):
        for w in [(F(1,2),F(1,3),F(1,6)),(F(3,2),F(1,2),F(1,3)),(F(2,3),)*3]:
            q=1
            for v in w:q=sp.ilcm(q,v.denominator)
            ints=[int(v*q) for v in w]
            r=response(w);ri=response(ints)
            self.assertEqual(F(r['alpha']),q*F(ri['alpha']))
            self.assertEqual(r['leading_log_power'],ri['leading_log_power'])

    def test_character_pullback_constant_coefficient(self):
        for matrix in [((1,0),(0,3)),((1,1),(1,-1)),((2,1),(1,2)),((1,-1),(0,1))]:
            for w in product(range(1,3),repeat=3):
                old=gram_polynomial(ROOTS,w);new=gram_polynomial(image_forms(matrix),w)
                self.assertEqual(old[0,0],new[0,0])

    def test_diagonal_actual_integer_grams(self):
        for w,n,d in [((1,1,1),3,3),((1,2,1),3,2),((2,1,1),4,2),
                      ((1,1,2),4,3),((2,1,2),2,2),((1,2,1),3,1),((1,1,1),4,4)]:
            row=matrix_certificate(image_forms(((1,0),(0,d))),w,n)
            rank,pdet=diagonal_formula(w,n,d)
            self.assertEqual(row['rank'],rank);self.assertEqual(F(row['pdet']),pdet)
            self.assertEqual(row['ordinary_determinant'],0)

    def test_coprime_full_spectrum(self):
        for matrix,n in [(((1,0),(0,2)),3),(((1,1),(1,-1)),3),(((2,1),(1,2)),4)]:
            old=matrix_certificate(ROOTS,(1,1,1),n)
            new=matrix_certificate(image_forms(matrix),(1,1,1),n)
            self.assertEqual(old['characteristic_polynomial'],new['characteristic_polynomial'])

    def test_non_A2_law_and_metric_separator(self):
        other=((1,0),(0,1),(2,1));w=(1,2,1)
        self.assertEqual(gram_polynomial(ROOTS,w)[0,0],16)
        self.assertEqual(gram_polynomial(other,w)[0,0],24)
        self.assertEqual(critical_constant_ratio(ROOTS,w),1)
        self.assertEqual(critical_constant_ratio(other,w),sp.sqrt(2)/2)
        self.assertEqual(response(w)['alpha'],'1/4')

    def test_primitive_pullback_geometry(self):
        # Three primitive pulled rows: determinant3, minors3, no repeated direction.
        forms=image_forms(((1,1),(1,-2)))
        self.assertEqual(lattice_index(forms),3)
        self.assertEqual(critical_constant_ratio(forms,(2,1,1)),1)

    def test_hostiles(self):
        with self.assertRaises(ValueError):response((0,1,1))
        with self.assertRaises(ValueError):critical_constant_ratio(((1,0),(2,0),(0,1)),(2,1,1))
        raw=matrix_certificate(ROOTS,(1,1,1),3)
        folded=matrix_certificate(image_forms(((1,0),(0,3))),(1,1,1),3)
        self.assertEqual(raw['rank'],2);self.assertEqual(folded['rank'],0)
        self.assertNotEqual(raw['pdet'],folded['pdet'])
        self.assertEqual(raw['group_first_trace'],folded['group_first_trace'])

def build():
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(RealFoldSpectralTests))
    if not result.wasSuccessful():raise SystemExit(1)
    def pin(path):return {'path':path,'sha256':file_sha(ROOT/path)}
    install('theory278-spectral.json',json_data({'schema':'Theory278RealSpectralFold-v1',
      'proof':pin('theory278-spectral.md'),'code':pin('apoly/theory278_spectral.py'),
      'parent_law':pin('theory277-spectral.md'),'parent_review':pin('theory277-spectral-review.json'),
      'test_cases':result.testsRun,'analytic_authority':'written proof requiring independent review; tests are finite companions',
      'real_examples':[response(w) for w in [(F(1,2),F(1,3),F(1,6)),(F(3,2),F(1,2),F(1,3)),(F(2,3),)*3]],
      'same_incidence_metric_separator':{'first_moments':[16,24],'coefficient_ratios':['1','1/sqrt(2)'],
        'alpha':'1/4','log_power':1,'same_common_zero_count':1},
      'diagonal_fold_examples':[matrix_certificate(image_forms(((1,0),(0,d))),(1,1,1),n) for n,d in [(3,1),(3,3),(4,2)]],
      'global_benchmark_discharge':0,'automatic_promotions':0}))

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args()
    if args.check:unittest.main(argv=['theory278_spectral'],verbosity=2)
    else:build()
