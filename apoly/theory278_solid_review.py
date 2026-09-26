"""Independent small rational-lattice and companion checks; no author imports."""
from fractions import Fraction as F
import json
from pathlib import Path
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form


def valuation2(x):
    x = F(x)
    if not x: return 100000
    n, d, v = abs(x.numerator), x.denominator, 0
    while n % 2 == 0: n //= 2; v += 1
    while d % 2 == 0: d //= 2; v -= 1
    return v


def build():
    # In basis (1,omega), omega^2=omega-4 and z=omega/2.
    omega = s.Matrix([[0,-4],[1,1]])
    z = omega / 2
    powers = [s.Matrix([1,0])]
    for _ in range(8): powers.append(z*powers[-1])
    rows = []
    for n in range(1,9):
        scale = 2**n
        generators = [s.Matrix([1,0]),s.Matrix([0,1])] + powers[1:n+1]
        matrix = s.Matrix.hstack(*(scale*g for g in generators))
        assert all(x.q == 1 for x in matrix)
        matrix = s.Matrix(matrix.rows, matrix.cols, [int(x) for x in matrix])
        basis = hermite_normal_form(matrix)
        index = s.Rational(scale**2, abs(basis.det()))
        assert index == 2**n
        order = min(2**k for k in range(n+1)
                    if all((2**k*x).q == 1 for x in powers[n]))
        assert order == 2**n
        action = basis.inv()*omega*basis
        assert all(x.q == 1 for x in action)
        rows.append({'n':n,'lattice_index':int(index),'order_of_z_power':order,
                     'omega_preserves_lattice':True})
    # Independent brute-force Hensel-prefix check, not the author's lift routine.
    roots = []
    for n in range(2,13):
        modulus = 2**n
        even = [a for a in range(0,modulus,2) if (2*a*a-a+2) % modulus == 0]
        assert len(even) == 1 and valuation2(even[0]) == 1
        alpha = even[0]; theta = 1-2*alpha; beta = F(theta,2)
        assert valuation2(beta) == -1
        assert valuation2(theta*theta-theta+4) >= n+1
        assert (2*beta*beta-beta+2) % modulus == 0
        if roots: assert alpha % (2**(n-1)) == roots[-1]['alpha']
        roots.append({'precision':n,'alpha':alpha,'beta_valuation':-1,
                      'omega_relation_modulus':2**(n+1)})
    # Direct two-layer d=2 dual action, reconstructed from epsilon^j z^i.
    L = s.Matrix([[0,1,0,0],[s.Rational(1,2),0,-s.Rational(1,2),0],
                  [0,0,0,1],[0,0,s.Rational(1,2),0]])
    nil = s.eye(4)-2*L**2
    expected = s.Matrix([[0,0,1,0],[0,0,0,1],[0,0,0,0],[0,0,0,0]])
    assert nil == expected and nil**2 == s.zeros(4) and nil != s.zeros(4)
    # A section of last-layer projection has lower block I; nil*S cannot vanish.
    a,b,c,d = s.symbols('a b c d')
    section = s.Matrix([[a,b],[c,d],[1,0],[0,1]])
    assert (nil*section)[:2,:] == s.eye(2)
    assert 2*s.Rational(1,2)**2-s.Rational(1,2)+2 == 2
    return {'schema':'Theory278IndependentSolidChecks-v1',
        'lattice_checks':rows,'independent_root_prefix_checks':roots,
        'repeated_binomial_dual_orientation':True,'equivariant_section_obstruction':True,
        'mixed_original_half_slope_separator':2,
        'author_code_imported':False,'native_category_evaluated':False,
        'infinite_claim_inferred_from_samples':False,'automatic_promotions':0}


if __name__ == '__main__': print(json.dumps(build(),indent=2,sort_keys=True))
