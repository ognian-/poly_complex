"""Exact recurrence plus bounded numerical checks of one declared Barnes germ."""
from pathlib import Path
import hashlib
import json
import mpmath as mp
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]


def softplus(v):
    return max(v, 0)+mp.log1p(mp.exp(-abs(v)))


def contour(a, b, z):
    c = min(a, b)/2
    L = mp.log(z)
    def integrand(t):
        s = c+1j*t
        return (mp.gamma(s)**2*mp.gamma(a-s)*mp.gamma(b-s)*mp.exp(-s*L)).real
    return mp.quad(integrand, [0, 1, 4, 12, mp.inf])/mp.pi


def convolution(a, b, z):
    L = mp.log(z)
    return mp.gamma(a)*mp.gamma(b)*mp.quad(
        lambda v: mp.exp(-a*softplus(v)-b*softplus(L-v)), [-mp.inf, 0, mp.inf])


def residue(a, b, z, terms=180, winding=0):
    A = mp.mpf(1)
    total = mp.mpc(0)
    for n in range(terms):
        bracket = 2*mp.digamma(n+1)-mp.digamma(a+n)-mp.digamma(b+n)
        total += A*(bracket-mp.log(z)-2j*mp.pi*winding)*z**n
        A *= (a+n)*(b+n)/(n+1)**2
    return total


def main():
    mp.mp.dps = 45
    n, a, b = sp.symbols('n a b', positive=True)
    ratio = (n-1+a)*(n-1+b)/n**2
    db = 2/n-1/(n-1+a)-1/(n-1+b)
    assert sp.factor(n**2*ratio*db-(2*n*ratio-(2*n-2+a+b))) == 0
    k, eta, d = sp.symbols('k eta d')
    M0 = sp.Matrix([[1, 0], [-k, 1]])
    M1 = sp.Matrix([[eta, d], [0, 1]])
    assert M0.det() == 1 and M1.det() == eta
    assert sp.simplify(M0*M1-M1*M0-sp.Matrix([[k*d, 0], [k*(1-eta), -k*d]])) == sp.zeros(2)
    rows = []
    for ai, bi in [(7, 5), (6, 6), (5, 8)]:
        aa, bb = mp.mpf(1)/ai, mp.mpf(1)/bi
        C = mp.gamma(aa)**2*mp.gamma(bb)**2/mp.gamma(aa+bb)
        for z in [mp.mpf(1)/4, mp.mpf(1), mp.mpf(2)]:
            H = C*mp.hyp2f1(aa, bb, aa+bb, 1-z)
            mb, conv = contour(aa, bb, z), convolution(aa, bb, z)
            errors = [abs(mb-H)/abs(H), abs(conv-H)/abs(H)]
            assert max(errors) < mp.mpf('1e-35'), (ai, bi, z, errors)
            rows.append(dict(a=f'1/{ai}', b=f'1/{bi}', z=str(z),
                             value=mp.nstr(H, 38), relative_errors=[mp.nstr(e, 6) for e in errors]))
        z = mp.mpf(1)/4
        G = mp.gamma(aa)*mp.gamma(bb)
        f = mp.hyp2f1(aa, bb, 1, z)
        g = C/G*mp.hyp2f1(aa, bb, aa+bb, 1-z)
        rr = residue(aa, bb, z)
        assert abs(rr-g) < mp.mpf('1e-35')
        assert abs(residue(aa, bb, z, winding=1)-rr+2j*mp.pi*f) < mp.mpf('1e-35')
        A = mp.gamma(1-aa-bb)/(mp.gamma(1-aa)*mp.gamma(1-bb))
        B = mp.gamma(aa+bb-1)/G
        conn = A*mp.hyp2f1(aa, bb, aa+bb, 1-z)+B*(1-z)**(1-aa-bb)*mp.hyp2f1(1-aa, 1-bb, 2-aa-bb, 1-z)
        assert abs(conn-f) < mp.mpf('1e-35')
        ff = lambda zz: mp.hyp2f1(aa, bb, 1, zz)
        gg = lambda zz: C/G*mp.hyp2f1(aa, bb, aa+bb, 1-zz)
        W = f*mp.diff(gg, z)-mp.diff(ff, z)*g
        assert abs(W+1/(z*(1-z)**(aa+bb))) < mp.mpf('1e-35')
        # Hostiles are genuinely different values, not merely boolean labels.
        assert abs(C/G-C) > mp.mpf('1e-4')
        assert abs(2j*mp.pi*f) > 1
        print(json.dumps({'parameter_pair': [ai, bi], 'three_integral_checks': 'pass',
                          'residue_connection_wronskian': 'pass'}), flush=True)
    proof = 'theory284-mellin.md'
    design = 'theory284-mellin-design.md'
    source = '../poly-assist/sources/arxiv/2108.06873v2/source/20220503_MalmendierSchultz.tex'
    out = dict(schema='Theory284MellinComparison-v1', automatic_promotions=0,
               exact_symbolic_checks=['logarithmic coefficient recurrence', 'monodromy matrix determinant and commutator'],
               numerical_dps=45, integral_comparisons=rows,
               residue_connection_wronskian_parameter_pairs=3, hostile_separators=6,
               analytic_authority='written argument and scoped primary-source formulas; not numerical proof',
               pins=[{'path': p, 'sha256': hashlib.sha256((ROOT/p).read_bytes()).hexdigest()}
                     for p in [proof, design, source, 'apoly/theory284_mellin.py']])
    path = ROOT/'theory284-mellin.json'
    if path.exists():
        raise RuntimeError('Preserve old receipt; append another attempt')
    path.write_text(json.dumps(out, indent=2, sort_keys=True)+'\n')


if __name__ == '__main__':
    main()
