"""Independent finite checks for the elementary rational dlog advisory.

No Source initialization, atlas mutation, source download, or general de Rham
equality oracle.  Matrices use the actual p-basis differential.  Prime residues
are computed from actual rational numerators/denominators and derivative units.
"""
import sys
sys.dont_write_bytecode = True
from pathlib import Path
from itertools import combinations
from hashlib import sha256
import json
from sage.all import GF, PolynomialRing, matrix

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BASE = ROOT / 'campaign-code/theory367/orthogonal/native-Milnor-marked-flags-receipt-v1.json'
PROOF = ROOT / 'campaign-code/theory367/orthogonal/native-Milnor-full-integral-adapter-proof-v1.md'
R = PolynomialRing(GF(2), 't')
t = R.gen()
Q = R.fraction_field()

def pin(p):
    b = p.read_bytes()
    return {'path': str(p.relative_to(ROOT)), 'bytes': len(b), 'sha256': sha256(b).hexdigest()}

def bits_poly(bits):
    return R([GF(2)((bits >> i) & 1) for i in range(bits.bit_length())])

def valuation(p, f):
    if f == 0:
        return 1000
    count = 0
    while f % p == 0:
        f //= p
        count += 1
    return count

def residue_oneform(p, f):
    """Residue of f(t) dt at separable prime p, for simple poles/regular forms.

    Value is a literal polynomial in the retained residue field R/(p).  This
    function does not apply a field trace to turn that field into GF(2).
    """
    f = Q(f)
    num, den = f.numerator(), f.denominator()
    value = valuation(p, num) - valuation(p, den)
    if value >= 0:
        return R.zero()
    assert value == -1, (p, f, value)
    assert valuation(p, den) == 1 and valuation(p, num) == 0
    unit_den = den // p
    multiplier = (unit_den * p.derivative()) % p
    assert multiplier.gcd(p) == 1
    return (num * multiplier.inverse_mod(p)) % p

def p_basis_checks():
    # Basis entry (A,I) means t_A dt_I over F^2.  All signs are + in GF(2).
    indices = range(4)
    all_A = [tuple(j for j in indices if mask >> j & 1) for mask in range(16)]
    bases = [[(A, I) for A in all_A for I in combinations(indices, k)] for k in range(5)]
    differentials = []
    for k in range(4):
        lookup = {x: i for i, x in enumerate(bases[k+1])}
        D = matrix(GF(2), len(bases[k+1]), len(bases[k]))
        for c, (A, I) in enumerate(bases[k]):
            for j in set(A) - set(I):
                A2 = tuple(a for a in A if a != j)
                I2 = tuple(sorted((*I, j)))
                D[lookup[(A2, I2)], c] += 1
        differentials.append(D)
    assert all(differentials[k+1] * differentials[k] == 0 for k in range(3))
    dimensions = [len(b) for b in bases]
    ranks = [int(d.rank()) for d in differentials]
    ordinary_H = [dimensions[k] - (ranks[k-1] if k else 0) - (ranks[k] if k < 4 else 0) for k in range(5)]
    truncated_H = [*ordinary_H[:3], dimensions[3]-ranks[2]]
    assert dimensions == [16,64,96,64,16]
    assert ranks == [15,45,45,15]
    assert ordinary_H == [1,4,6,4,1]
    assert truncated_H == [1,4,6,19]
    # Reconstruct cohomology independence of the canonical t_I dt_I classes.
    canonical_checks = []
    for k in range(5):
        rows = {x: i for i,x in enumerate(bases[k])}
        canonical = matrix(GF(2), dimensions[k], len(list(combinations(indices,k))))
        for c,I in enumerate(combinations(indices,k)):
            canonical[rows[(I,I)],c] = 1
        if k < 4:
            assert differentials[k] * canonical == 0
        boundaries = differentials[k-1] if k else matrix(GF(2), dimensions[k], 0)
        assert boundaries.augment(canonical).rank() == boundaries.rank() + canonical.ncols()
        canonical_checks.append({'degree':k,'independent_classes':canonical.ncols()})
    return {'coefficient_field':'F^2=F2(t0^2,t1^2,t2^2,t3^2)',
            'basis':'t_A dt_I, A subset of four variables',
            'chain_dimensions_over_F_squared':dimensions,
            'differential_ranks':ranks,'d_squared_zero':True,
            'untruncated_cohomology_dimensions':ordinary_H,
            'degree_at_least_four_quotient_cohomology_dimensions':truncated_H,
            'canonical_closed_untruncated_class_checks':canonical_checks,
            'truncated_degree3_extra_classes':15}

def main():
    out = HERE / 'exact-receipt-v1.json'
    assert not out.exists(), 'append-only receipt: use a new version for a changed run'
    inherited = json.loads(BASE.read_text())
    marked = inherited['marked_extra_cohomology_generators']
    assert len(marked) == 80
    polys = [bits_poly(row['polynomial_bits']) for row in marked]
    assert len(set(polys)) == 80
    scalar_residues = []
    details = []
    exact_primitives = []
    degree_counts = {}
    for row,p in zip(marked,polys):
        assert p.is_monic() and p.is_irreducible() and p(0) == 1
        derivative = p.derivative()
        assert derivative != 0 and derivative.gcd(p) == 1
        A = R([p[i] if i % 2 == 0 else 0 for i in range(p.degree()+1)])
        B = R([p[i+1] if i % 2 == 0 and i+1 <= p.degree() else 0 for i in range(p.degree()+1)])
        assert p == A + t*B and derivative == B
        assert A.derivative() == B.derivative() == 0
        alpha = Q(t*A*B)/Q(p*p)
        coeff = Q(derivative)/Q(p)
        cartier_inverse_coeff = t * coeff**2
        assert coeff == alpha.derivative() + cartier_inverse_coeff
        assert (Q(p)**2).derivative() == 0
        assert residue_oneform(t, coeff) == 0
        details.append({'label':row['cohomology_label'],'bits':row['polynomial_bits'],
                        'degree':int(p.degree()),'prime_separable':True,
                        'derivative_bits':sum(int(derivative[i]) << i for i in range(derivative.degree()+1)),
                        'dlog_cartier_difference_exact':True,
                        't0_zero_residue':0})
        exact_primitives.append({'label':row['cohomology_label'],
            'alpha_numerator':str(alpha.numerator()),'alpha_denominator':str(alpha.denominator()),
            'identity':'Pprime/P = d(alpha)/dt + t*(Pprime/P)^2'})
        degree_counts[str(p.degree())] = degree_counts.get(str(p.degree()),0) + 1
    for p in polys:
        residues = [residue_oneform(p,Q(q.derivative())/Q(q)) for q in polys]
        assert all(r == int(p == q) for r,q in zip(residues,polys))
        assert residue_oneform(p,Q(1)/Q(t)) == 0
        scalar_residues.append([int(r) for r in residues])
    assert matrix(GF(2),scalar_residues).rank() == 80
    assert residue_oneform(t,Q(1)/Q(t)) == 1
    assert Q(1)/Q(t) == t*(Q(1)/Q(t))**2
    assert Q(t*t).derivative() == 0
    # Literal trace counterexample: the first degree-two irreducible is actual
    # retained P_0(t)=t^2+t+1; field trace(1)=0, while its dlog residue is 1.
    p_even = next(p for p in polys if p.degree() == 2)
    E = GF(4,'u',modulus=p_even)
    assert E.one().trace() == 0
    p_odd = next(p for p in polys if p.degree() == 3)
    E_odd = GF(8,'v',modulus=p_odd)
    assert E_odd.one().trace() == 1
    receipt = {'schema':'Theory367ElementaryRationalDlogAdvisory-v1','status':'PASS',
        'authority':'independent exact finite checks plus written elementary residue/de Rham proof; advisory only',
        'inputs':[pin(BASE),pin(PROOF),pin(Path(__file__))],
        'source':'Actual inherited H*(X;F2) cohomology algebra with zero differential, not singular cochains',
        'source_ranks':[1,4,6,84],'target':'rational de Rham DGA of F2(t0,t1,t2,t3), quotient degrees>=4',
        'marked_extra_polynomials':details,'prime_degree_counts':degree_counts,
        'literal_80_by_80_dlog_prime_residue_matrix':scalar_residues,
        'matrix_GF2_rank':80,'rational_residue_pairs_checked':6400,
        'coordinate_prime_dlog_residue_pairs_checked':80,
        'coordinate_t0_residue':1,'extra_t0_zero_residues_checked':80,
        'exact_cartier_difference_primitives':exact_primitives,
        'p_basis_complex':p_basis_checks(),
        'field_trace_hostile':{'actual_even_prime':str(p_even),'residue_of_its_dlog':1,'trace_one':0,
                              'actual_odd_prime':str(p_odd),'odd_trace_one':1,'trace_is_not_residue_detector':True},
        'ordinary_frobenius':{'d_t_squared':0,'all_80_d_P_squared':0,
                             'positive_degree_log_pullback_zero':True,
                             'cartier_is_not_ordinary_frobenius_pullback':True},
        'written_conclusions':{'all_95_GF2_form_classes_independent':True,
                               'all_95_GF2_deRham_classes_independent':True,
                               'residues_annihilate_exact_forms':'written Laurent coefficient proof',
                               'closed_untruncated_Cartier_fixed_log_sector':True,
                               'integral_Z_injectivity':False,'F_linear_independence':False,
                               'singular_cochain_map_or_formality':False,'native_or_geometric_promotion':False},
        'bounds':['80 inherited actual polynomials only; no newly generated source primes',
                  'full de Rham independence needs written iterated-residue derivation, not just GF2 rank',
                  'canonical Cartier description is for untruncated cohomology; truncated H3 rank is 19 over F^2',
                  'no Kato/Bloch-Kato, prismatic comparison, solid limit bridge, Chow realization, or analytic carrier'],
        'automatic_promotions':0,'Source_initialized':False,'global_files_mutated':False}
    out.write_text(json.dumps(receipt,indent=2)+'\n')
    print('PASS: 6400 literal rational prime residues, 80 exact logarithm/Cartier primitives, p-basis ranks 15/45/45/15; advisory only')

if __name__ == '__main__':
    main()
