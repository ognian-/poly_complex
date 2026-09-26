"""Exact finite companions; infinite spectral law is proved in the manuscript."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
import argparse
import unittest
import sympy as sp
from theory257_adjudication import ROOT, install, json_data, file_sha


def convolution(p,q):
    out=defaultdict(int)
    for (i,j),v in p.items():
        for (k,l),w in q.items():out[i+k,j+l]+=v*w
    return {k:v for k,v in out.items() if v}


def laurent(weights,m=1):
    p={(0,0):1}
    for (i,j),n in zip(((1,0),(0,1),(1,1)),weights):
        for _ in range(n*m):p=convolution(p,{(0,0):2,(i,j):-1,(-i,-j):-1})
    return p


def slopes(w):
    a,b,c=w
    if min(w)<1 or any(type(x)!=int for x in w):raise ValueError('positive integer weights')
    return [2*a,2*b,2*c,a+b+c],[a,b,c,a+b,b+c,a+c]


def moments(w,m):
    n,d=slopes(w)
    v=F(1)
    for x in n:v*=factorial(x*m)
    for x in d:v/=factorial(x*m)
    assert v.denominator==1
    return v.numerator


def beta_packet(w):
    n,d=slopes(w)
    u=sorted(F(j,k) for k in n for j in range(1,k+1))
    v=sorted(F(j,k) for k in d for j in range(1,k+1))
    assert len(u)==len(v) and all(x<=y for x,y in zip(u,v))
    scale=F(1)
    for x in n:scale*=x**x
    for x in d:scale/=x**x
    return scale,list(zip(u,v))


def beta_moment(w,m):
    k,ab=beta_packet(w);v=k**m
    for a,b in ab:
        for j in range(m):v*=F(a+j,b+j)
    return v


def finite(w,n):
    size=n*n;d=sp.eye(size)
    for (dx,dy),k in zip(((1,0),(0,1),(1,1)),w):
        s=sp.zeros(size)
        for x,y in product(range(n),repeat=2):s[((x+dx)%n)*n+(y+dy)%n,x*n+y]=1
        d=d*(sp.eye(size)-s)**k
    g=d.T*d;rank=d.rank();pdet=abs(int(g.charpoly().all_coeffs()[rank]))
    return {'weights':list(w),'N':n,'rank':rank,'nullity':size-rank,
            'pdet':str(pdet),'det':int(g.det())}


def response(w):
    n,_=slopes(w);d=max(n)
    return {'weights':list(w),'alpha':str(F(1,d)),
            'leading_log_power':n.count(d)-1,'NS_convention':str(F(2,d))}


class WeightedSpectralTests(unittest.TestCase):
    def test_dixon_against_laurent(self):
        for w in product(range(1,4),repeat=3):
            for m in range(3):self.assertEqual(laurent(w,m)[0,0],moments(w,m))

    def test_finite_binomial_sum(self):
        for a,b,c in product(range(1,7),repeat=3):
            val=sum((-1 if j%2 else 1)*comb(2*a,a+j)*comb(2*b,b+j)*comb(2*c,c+j)
                    for j in range(-min(a,b,c),min(a,b,c)+1))
            self.assertEqual(val,moments((a,b,c),1))

    def test_sorted_beta_moments(self):
        for w in product(range(1,5),repeat=3):
            for m in range(5):self.assertEqual(beta_moment(w,m),moments(w,m))

    def test_fractional_floor_lemma(self):
        for a,b,c in product([F(j,12) for j in range(12)],repeat=3):
            n=sum(x>=F(1,2) for x in (a,b,c))
            d=n+(a+b+c).__floor__()-sum(x+y>=1 for x,y in ((a,b),(b,c),(a,c)))
            self.assertGreaterEqual(d,0)

    def test_exact_gram(self):
        for w,n in [((1,1,1),3),((2,1,1),3),((2,2,2),3),
                    ((3,2,1),3),((4,1,1),3),((2,1,1),4),((3,1,1),2)]:
            row=finite(w,n)
            self.assertEqual(row['rank'],(n-1)*(n-2))
            self.assertEqual(row['nullity'],3*n-2)
            self.assertEqual(int(row['pdet']),n**(2*sum(w)*(n-2)))
            self.assertEqual(row['det'],0)

    def test_same_total_different_response(self):
        self.assertEqual([response(w)['alpha'] for w in [(2,2,2),(3,2,1),(4,1,1)]],
                         ['1/6','1/6','1/8'])
        self.assertEqual([response(w)['leading_log_power'] for w in [(2,2,2),(3,2,1),(4,1,1)]],[0,1,0])

    def test_nonalias_and_hostile(self):
        for w in [(1,1,1),(2,1,1),(3,2,1)]:
            p=laurent(w,2);n=2*max(w[0]+w[2],w[1]+w[2])+1
            self.assertEqual(sum(v for (x,y),v in p.items() if x%n==y%n==0),p[0,0])
        self.assertNotEqual(sum(v for (x,y),v in laurent((2,1,1)).items() if x%2==y%2==0),moments((2,1,1),1))
        with self.assertRaises(ValueError):slopes((0,1,1))


def build():
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(WeightedSpectralTests))
    if not result.wasSuccessful():raise SystemExit(1)
    rows=[finite(w,3) for w in [(2,2,2),(3,2,1),(4,1,1)]]
    install('theory277-spectral.json',json_data({'schema':'Theory277WeightedSpectral-v1',
      'authority':'mathematical derivation from classical terminating Dixon; finite companions exact',
      'proof':{'path':'theory277-spectral.md','sha256':file_sha(ROOT/'theory277-spectral.md')},
      'code':{'path':'apoly/theory277_spectral.py','sha256':file_sha(ROOT/'apoly/theory277_spectral.py')},
      'source':'https://dlmf.nist.gov/16.4#E5','source_scope':'terminating Dixon only; beta coupling and spectral application derived here',
      'test_cases':result.testsRun,'finite_equal_total':rows,
      'spectral_equal_total':[response(w) for w in [(2,2,2),(3,2,1),(4,1,1)]],
      'exact_beta_law':True,'full_mellin_receiver':True,'FK_determinant':1,
      'guards':['positive integer weights','positive group trace','fixed weights in cover limit','not a native operator factorization'],
      'global_benchmark_discharge':0,'automatic_promotions':0}))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args()
    if a.check:unittest.main(argv=['theory277_spectral'],verbosity=2)
    else:build()
