"""Exact native companions for root-incidence spectral formulas.

Finite computations check the receiver; the infinite Dyson integral and
analytic asymptotics are mathematical/source-scoped, never proved by sampling.
"""
import argparse
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import factorial, comb
import unittest
import sympy as sp
from theory257_adjudication import ROOT, install, json_data, file_sha


def roots(k):
    e = [(0,) * (k-1)] + [tuple(int(i == j) for i in range(k-1))
                                 for j in range(k-1)]
    return [tuple(b-a for a,b in zip(e[i],e[j]))
            for i in range(k) for j in range(i+1,k)]


def multiply(p, q):
    out = defaultdict(int)
    for x,a in p.items():
        for y,b in q.items():
            out[tuple(i+j for i,j in zip(x,y))] += a*b
    return {x:a for x,a in out.items() if a}


def laplacian_power(k, m):
    zero = (0,)*(k-1)
    p = {zero:1}
    for _ in range(m):
        for r in roots(k):
            p = multiply(p, {zero:2, r:-1, tuple(-v for v in r):-1})
    return p


def finite_boundary(k, n):
    points = list(product(range(n), repeat=k-1))
    positions = {x:i for i,x in enumerate(points)}
    size = len(points)
    d = sp.eye(size)
    for r in roots(k):
        shift = sp.zeros(size)
        for j,x in enumerate(points):
            shift[positions[tuple((a+b)%n for a,b in zip(x,r))],j] = 1
        d = d * (sp.eye(size)-shift)
    return d


def falling(n,r):
    if n<r:
        return 0
    return factorial(n)//factorial(n-r)


def expected_rank(k,n):
    return falling(n-1,k-1)


def expected_pdet(k,n):
    return 1 if n<k else (n*n)**(comb(k,2)*falling(n-2,k-2))


def matrix_receipt(k,n):
    d = finite_boundary(k,n)
    gram = d.T*d
    rank = d.rank()
    # Product of positive eigenvalues from exact characteristic polynomial.
    nullity = gram.rows-rank
    coefficient = gram.charpoly().all_coeffs()[rank]
    pdet = abs(int(coefficient))
    assert rank == expected_rank(k,n)
    assert pdet == expected_pdet(k,n)
    assert gram.det() == 0
    return {'k':k,'N':n,'size':gram.rows,'rank':rank,'nullity':nullity,
            'pseudodeterminant':str(pdet),'determinant':0,
            'method':'integer boundary matrix, Gram characteristic polynomial'}


def beta_moment(k,m):
    result = Fraction(k**(k*m))
    for j in range(1,k):
        for v in range(m):
            result *= (Fraction(j,k)+v)/(v+1)
    return result


class RootSpectralTests(unittest.TestCase):
    def test_exact_laurent_moments(self):
        for k, cap in [(2,8),(3,6),(4,3),(5,2)]:
            for m in range(cap+1):
                self.assertEqual(laplacian_power(k,m).get((0,)*(k-1),0),
                                 factorial(k*m)//factorial(m)**k)

    def test_beta_moments(self):
        for k in range(2,10):
            for m in range(7):
                self.assertEqual(beta_moment(k,m),
                                 Fraction(factorial(k*m),factorial(m)**k))

    def test_nonalias_bound(self):
        for k in range(2,5):
            for m in range(1,4):
                n = m*(k-1)+1
                p = laplacian_power(k,m)
                finite = sum(a for x,a in p.items() if all(v%n==0 for v in x))
                self.assertEqual(finite,p[(0,)*(k-1)])

    def test_actual_integer_matrices(self):
        for k,n in [(2,2),(2,5),(3,2),(3,3),(3,4),(3,5),(4,3),(4,4)]:
            row=matrix_receipt(k,n)
            self.assertGreater(row['nullity'],0)

    def test_dependent_not_independent(self):
        self.assertEqual(laplacian_power(3,1)[(0,0)],6)
        self.assertNotEqual(6,2**3)
        self.assertEqual(laplacian_power(3,2)[(0,0)],90)
        self.assertNotEqual(90,comb(4,2)**3)

    def test_finite_collisions_are_not_infinite_betti(self):
        for n in range(2,20):
            count=sum(len({0,*x})==3 for x in product(range(n),repeat=2))
            self.assertEqual(count,(n-1)*(n-2))
            self.assertEqual(n*n-count,3*n-2)

    def test_alias_hostile(self):
        p=laplacian_power(3,2)
        self.assertNotEqual(sum(a for x,a in p.items() if all(v%2==0 for v in x)),p[(0,0)])


def build():
    suite=unittest.defaultTestLoader.loadTestsFromTestCase(RootSpectralTests)
    result=unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
    rows=[matrix_receipt(k,n) for k,n in
          [(2,2),(2,5),(3,2),(3,3),(3,4),(3,5),(4,3),(4,4)]]
    packet={
        'schema':'Theory276RootIncidenceSpectral-v2', 'automatic_promotions':0,
        'review_correction':{'initial_receipt':'theory276-spectral-initial.json',
                            'initial_argument_snapshot':'theory276-spectral-initial-draft.md',
                            'change':'joint dependence, not pairwise dependence; every pair independent',
                            'formulas_changed':False},
        'authority':{'analytic':'proved derivation from source-scoped classical Dyson integral',
                     'finite':'exact integer computations','formal':'not claimed here'},
        'source':{'url':'https://arxiv.org/pdf/0710.3981v1',
                  'equations':['1.10','1.12','1.13','1.17','1.18'],
                  'read_scope':'displayed formulas, domain, and local derivation context'},
        'carrier':'two-term integral Z[Z^(k-1)] complex, d=product positive A_(k-1) roots',
        'guards':['k>=2 fixed in cover limit','positive Haar group trace',
                  'not the full torus cellular complex','pdet excludes finite kernels',
                  'Mellin strip 0<Re(s)<1/k','real positive heat time'],
        'mellin':'Gamma(s)*Gamma(1-k*s)/Gamma(1-s)^k',
        'law':'k^k * product independent Beta(j/k,1-j/k), j=1..k-1',
        'coordinates':{'chain_degrees':[1,0], 'module_trace_ranks':[1,1],
                       'reduced_betti':[0,0], 'FK_determinant':1,
                       'spectral_exponent':'1/k','NS_convention':'2/k',
                       'leading_Mellin_pole_order':1,'leading_log_power':0},
        'finite_matrix_checks':rows,'test_cases':result.testsRun,
        'proof_path': 'theory276-spectral.md',
        'proof_sha256':file_sha(ROOT/'theory276-spectral.md'),
        'code_sha256':file_sha(ROOT/'apoly/theory276_spectral.py'),
        'nonclaims':['new Dyson theorem','arbitrary group approximation',
                     'native building map','subfactor identification','Hodge cycle'],
    }
    install('theory276-spectral.json',json_data(packet))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true')
    a=p.parse_args()
    if a.check:
        unittest.main(argv=['theory276_spectral'],verbosity=2)
    else:
        build()
