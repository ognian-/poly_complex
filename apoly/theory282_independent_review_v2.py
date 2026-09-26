"""Independent spectral/Mellin review: imports no author campaign module."""
import argparse
from collections import Counter
from fractions import Fraction
import hashlib
import itertools
import json
from pathlib import Path
import traceback

import mpmath as mp
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def design(kind):
    names = [f"theory282-{kind}.md", f"theory282-{kind}.json",
             f"apoly/theory282_{kind}.py", "apoly/theory282_independent_review_v2.py"]
    return {"schema": "Theory282IndependentReviewDesign-v1", "kind": kind,
            "pins": {name: sha(ROOT/name) for name in names},
            "author_module_imports": 0, "automatic_promotions": 0,
            "method": "independent exact algebra and explicitly diagnostic quadrature"}


def spectral():
    # Raw word enumeration, no radial recurrence or author reduction kernel.
    returns = []
    for n in range(9):
        count = 0
        for word in itertools.product((-2, -1, 1, 2), repeat=n):
            stack = []
            for a in word:
                if stack and stack[-1] == -a:
                    stack.pop()
                else:
                    stack.append(a)
            count += not stack
        returns.append(count)
    assert returns[:5] == [1, 0, 4, 0, 28]
    x, c, u, lam, h = sp.symbols("x c u lam h")
    trace = 2*u*u+c*c
    power_traces = [sp.Integer(2), trace]
    for n in range(2, 5):
        power_traces.append(sp.expand(trace*power_traces[-1]-u**4*power_traces[-2]))
    rows = []
    author = json.loads((ROOT/"theory282-spectral.json").read_text())
    expected = {(r["c"], r["p"]): Fraction(r["moment"]) for r in author["exact_moments"]}
    for ci in (1, 2, 3, 4):
        for p, polynomial in enumerate(power_traces):
            poly = sp.Poly(polynomial.subs({c: ci, u: 4-x})/2, x)
            answer = sum(Fraction(int(v.p), int(v.q))*returns[m[0]] for m, v in poly.terms())
            if (ci, p) in expected:
                assert answer == expected[ci, p]
            rows.append({"c": ci, "p": p, "moment": str(answer)})
    assert sp.expand((u*u-lam)*(u*u+c*c-lam)-c*c*u*u
                     -(lam*lam-trace*lam+u**4)) == 0
    assert sp.simplify(sp.diff(-sp.log(h)-sp.log(1-h*h), h)
                       -h/(1-h*h)*sp.diff(1/h+3*h, h)) == 0
    # Two unrelated finite graph realizations, including the bipartite hostile case.
    finite = []
    for name, adjacency in (("K5", sp.ones(5)-sp.eye(5)),
                            ("K4,4", sp.zeros(4).row_join(sp.ones(4)).col_join(
                                sp.ones(4).row_join(sp.zeros(4))))):
        n = adjacency.rows
        lap = 4*sp.eye(n)-adjacency
        trees = lap[:n-1, :n-1].det()
        for ci in (1, 2):
            B = lap.row_join(ci*sp.eye(n)).col_join(sp.zeros(n).row_join(lap))
            delta = B.T*B
            coeff = delta.charpoly(lam).all_coeffs()[-2]
            pdet = -coeff  # Matrix dimension 2n, exactly one zero eigenvalue.
            assert delta.rank() == 2*n-1
            assert pdet == ci*ci*(n*trees)**4
            finite.append({"graph": name, "vertices": n, "c": ci,
                           "tree_count": str(trees), "pdet": str(pdet)})
    mp.mp.dps = 45
    a = 2*mp.sqrt(3); g = 4-a
    density = lambda x: 2*mp.sqrt(max(mp.mpf(0), 12-x*x))/(mp.pi*(16-x*x))
    mass = mp.quad(density, [-a, 0, a])
    log_lap = mp.quad(lambda x: density(x)*mp.log(4-x), [-a, 0, a])
    assert abs(mass-1) < mp.mpf("1e-38")
    assert abs(log_lap-mp.log(mp.mpf(27)/8)) < mp.mpf("1e-38")
    heats = []
    for ci in (mp.mpf(1), mp.mpf(2)):
        plus = lambda u: u*u+ci*ci/2+ci*mp.sqrt(4*u*u+ci*ci)/2
        minus = lambda u: u**4/plus(u)
        ell = minus(g)
        k = 2*g-2*ci*g/mp.sqrt(4*g*g+ci*ci)
        constant = mp.sqrt(2*a)/(2*mp.pi)*mp.gamma(mp.mpf("1.5"))/(2*k**mp.mpf("1.5"))
        t = mp.mpf(20000)
        # Exponential rescaling avoids treating underflow as a heat estimate.
        scaled = t**mp.mpf("1.5")/2*mp.quad(
            lambda y: density(a-y)*(mp.exp(-t*(minus(g+y)-ell))
                                  +mp.exp(-t*(plus(g+y)-ell))), [0, mp.mpf(".02"), 1, 2*a])
        ratio = scaled/constant
        assert abs(ratio-1) < mp.mpf(".03")
        heats.append({"c": str(ci), "t": str(t), "scaled_prefactor_ratio": str(ratio)})
    return {"exact_moments": rows, "raw_word_return_counts": returns,
            "raw_words_enumerated": sum(4**n for n in range(9)),
            "finite_graph_checks": finite,
            "exact_symbolic_checks": ["matrix characteristic polynomial", "resolvent log primitive"],
            "diagnostics": {"mass_error": str(abs(mass-1)),
                            "log_laplacian_error": str(abs(log_lap-mp.log(mp.mpf(27)/8))),
                            "heat_ratios": heats, "authority": "numerical diagnostic only"},
            "primary_source": {"url": "https://rdlyons.pages.iu.edu/pdf/trent-published.pdf",
                "theorem": "2.1", "page": 305,
                "checked_hypotheses": ["finite connected graphs", "bounded average degree",
                                       "random weak limit on infinite rooted graphs"],
                "application": "supplied four-regular girth-diverging graphs; no tower constructed"}}


def mellin():
    # Different derivation: right pole s=a isolates Gamma(a)^3 exp(-aL).
    a, t, L, g, z2, P, P1, G = sp.symbols("a t L g z2 P P1 G")
    regular_log_jet = -(L+3*g)*a+3*z2*a*a/2
    jet = sp.series(sp.exp(regular_log_jet), a, 0, 3).removeO()
    expected_jet = 1-(L+3*g)*a+((L+3*g)**2+3*z2)*a*a/2
    assert sp.expand(jet-expected_jet) == 0
    # Coefficient of s^2 in the regularized triple gamma residue.
    left_jet = sp.series(sp.exp(-3*g*t+3*z2*t*t/2), t, 0, 3).removeO()
    right_jet = G*(1-(P+L)*t+((P+L)**2+P1)*t*t/2)
    residue = sp.expand(left_jet*right_jet).coeff(t, 2)
    R = G*((L+P+3*g)**2+P1+3*z2)/2
    assert sp.expand(residue-R) == 0
    O = lambda f: sp.diff(f, L, 3)+sp.exp(L)*(sp.diff(f, L)+a*f)
    force = sp.exp(L)*G*(2*(L+P+3*g)+a*((L+P+3*g)**2+P1+3*z2))/2
    assert sp.simplify(O(R)-force) == 0
    polar = expected_jet/a**3
    assert all(sp.simplify(sp.expand(O(polar)).coeff(a, -k)) == 0 for k in (1, 2, 3))
    mp.mp.dps = 40
    aa = mp.mpf(".17"); ll = mp.mpc("-.3", ".2")
    def contour(line, alpha):
        def value(y):
            s = line+1j*y
            return mp.fprod(mp.gamma(s-b) for b in alpha)*mp.gamma(aa-s)*mp.exp(-s*ll)/(2*mp.pi)
        return mp.quad(value, [-mp.inf, -8, -2, 0, 2, 8, mp.inf])
    diagnostics = []
    for alpha in ((mp.mpf(0),)*3, (mp.mpf(0), mp.mpf(".03"), mp.mpf("-.04"))):
        original = contour(mp.mpf(".1"), alpha)
        right = contour(mp.mpf(".5"), alpha)
        right_residue = mp.exp(-aa*ll)*mp.fprod(mp.gamma(aa-b) for b in alpha)
        error = abs(original-right-right_residue)
        assert error < mp.mpf("1e-30")
        diagnostics.append({"alpha": [str(b) for b in alpha], "a": str(aa), "L": str(ll),
                            "right_contour_identity_error": str(error)})
    return {"exact_checks": ["right-residue complete third-order principal part",
                             "regularized left triple residue", "three polar ODE coefficients",
                             "fixed-left-contour inhomogeneity"],
            "independent_alternate_identity": "H_(a,alpha)=K_(a,alpha)+exp(-aL)*product_i Gamma(a-alpha_i)",
            "right_contour": "Re s=1/2 upward; |a|<1/4, |alpha_i|<1/8, |Im L|<2pi",
            "diagnostics": diagnostics, "diagnostic_authority": "numerical only",
            "primary_sources": ["https://dlmf.nist.gov/5.11#E9", "https://dlmf.nist.gov/5.13#E1"]}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("kind", choices=("spectral", "mellin"))
    parser.add_argument("mode", choices=("design", "run"))
    args = parser.parse_args()
    if args.mode == "design":
        print(json.dumps(design(args.kind), indent=2, sort_keys=True))
    else:
        record = {"schema": "Theory282IndependentReview-v1", "kind": args.kind,
                  "status": "started", "author_module_imports": 0, "automatic_promotions": 0}
        try:
            path = ROOT/f"theory282-{args.kind}-review-design-v2.json"
            frozen = json.loads(path.read_text())
            assert frozen == design(args.kind)
            record["design_sha256"] = sha(path)
            record.update((spectral if args.kind == "spectral" else mellin)())
            record["status"] = "passed"
        except Exception as error:
            record.update(status="failed", error=repr(error), traceback=traceback.format_exc())
        print(json.dumps(record, indent=2, sort_keys=True))
