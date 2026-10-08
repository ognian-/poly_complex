"""Exact dihedral receiver; analytic claims live in the reviewed proof."""
from math import comb
from fractions import Fraction
import unittest
import sympy as sp
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory280_spectral import relation_moment,finite_moment

def validate(n,a,p):
    if type(n) is not int or not 3<=n<=32:raise ValueError('literal quotient order n=3..32')
    if type(a) is not int or not 1<=a<=4:raise ValueError('literal boundary exponent a=1..4')
    if type(p) is not int or not 0<=p<=4:raise ValueError('literal moment p=0..4')

def receiver(n,a,p):
    validate(n,a,p)
    k=a*p
    finite=Fraction(1) if p==0 else Fraction(4**p*sum((-1 if j%2 else 1)*comb(2*k,k+j) for j in range(-k,k+1) if j%n==0),2)
    limit=Fraction(1) if p==0 else Fraction(4**p*comb(2*k,k),2)
    return {'group':'D_(2n)','n':n,'a':a,'moment_order':p,'dimension':2*n,
      'rank':n-1,'zero_mass':[n+1,2*n],'pseudodeterminant':4**(n-1)*n**(2*a),
      'finite_moment':[finite.numerator,finite.denominator],
      'infinite_moment':[limit.numerator,limit.denominator],
      'no_alias_guard':n>a*p,'analytic_limit_executed':False,'source_record_binding':False,
      'automatic_promotions':0}

def matrix(n,a):
    # Independent literal regular representation: r^i s^e, left action.
    elts=[(i,e) for e in range(2) for i in range(n)];ix={g:k for k,g in enumerate(elts)}
    r=sp.zeros(2*n);s=sp.zeros(2*n)
    for j,(i,e) in enumerate(elts):
        r[ix[((i+1)%n,e)],j]=1;s[ix[((-i)%n,1-e)],j]=1
    ident=sp.eye(2*n);b=(ident-r)**a*(ident-s)
    return b.T*b,r,s

class SpectralTests(unittest.TestCase):
    def test_regular_matrices(self):
        for n in range(3,10):
            for a in range(1,4):
                d,r,s=matrix(n,a);I=sp.eye(2*n)
                self.assertEqual(s*r*s,r.T)
                self.assertEqual(d,2*(2*I-r-r.T)**a*(I-s))
                self.assertEqual(d.rank(),n-1)
                cp=d.charpoly().all_coeffs();nonzero=[c for c in cp if c]
                self.assertEqual(abs(int(nonzero[-1])),4**(n-1)*n**(2*a))
                for p in range(4):
                    q=receiver(n,a,p)['finite_moment']
                    self.assertEqual(sp.trace(d**p)/ (2*n),sp.Rational(*q))
    def test_aliasing(self):
        self.assertNotEqual(receiver(3,3,1)['finite_moment'],receiver(3,3,1)['infinite_moment'])
        for a in range(1,5):
            for p in range(5):
                q=receiver(a*p+3,a,p);self.assertEqual(q['finite_moment'],q['infinite_moment'])
    def test_multicomponents(self):
        for d in range(2,7):
            for p in range(1,4):
                n=d*(4*p+3)
                for w in ([1,1,1],[1,2,1]):
                    x=relation_moment([[0,d]],w,p)
                    self.assertEqual(x['component_count'],d)
                    self.assertEqual(finite_moment(((1,0),(0,n//d)),n,w,p),x['moment'])
    def test_guards(self):
        for args in [(True,1,1),(2,1,1),(33,1,1),(3,False,1),(3,0,1),(3,1,True),(3,1,5)]:
            with self.assertRaises(ValueError):receiver(*args)

def build():
    r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(SpectralTests))
    if not r.wasSuccessful():raise SystemExit(1)
    pin=lambda p:{'path':p,'sha256':file_sha(ROOT/p)}
    install('theory281-spectral.json',json_data({'schema':'Theory281Dihedral-v1','proof':pin('theory281-spectral.md'),
      'code':pin('apoly/theory281_spectral.py'),'test_groups':r.testsRun,'regular_matrix_cases':21,
      'finite_cases':[receiver(n,a,2) for n in [3,5,11] for a in [1,2,3]],
      'multicomponents':[relation_moment([[0,d]],[1,1,1],2) for d in range(2,7)],
      'analytic_authority':'written proof, not finite tests','automatic_promotions':0}))

if __name__=='__main__':build()
