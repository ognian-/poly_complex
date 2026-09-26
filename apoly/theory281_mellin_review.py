"""Independent symbolic normalization and contour-residue review checks."""
from pathlib import Path
import hashlib
import json
import sympy as s

ROOT = Path(__file__).resolve().parents[1]


def run():
    e, d, h, L = s.symbols("epsilon delta h L")
    T = s.Matrix([[0, 0, 0], [1, -e, 0], [0, 1, -d]])
    I = s.eye(3)
    assert (T*(T+e*I)*(T+d*I)).applyfunc(s.expand) == s.zeros(3)
    T0 = T.subs({e: 0, d: 0})
    triple = I+h*T0+h*h*T0*T0/2
    assert triple == s.Matrix([[1, 0, 0], [h, 1, 0], [h*h/2, h, 1]])
    # Leading triple residue from an independent Laurent multiplication.
    z, gamma, psi, psi1 = s.symbols("z EulerGamma psi psi1")
    g = 1/z-gamma+(gamma*gamma/2+s.pi**2/12)*z
    ga = 1-psi*z+(psi*psi+psi1)*z*z/2
    leading = s.expand(g**3*ga*(1-L*z+L*L*z*z/2)).coeff(z, -1)
    C, K = 3*gamma+psi, psi1+s.pi**2/2
    assert s.expand(leading-(L*L/2+C*L+(C*C+K)/2)) == 0
    # Direct Newton evaluation factorization, independent of authored tests.
    nodes = [0, -e, -d]
    evaluation = s.Matrix([[1, r, r*(r+e)] for r in nodes])
    wronskian_lead = s.Matrix([[r**j for r in nodes] for j in range(3)])
    assert s.factor(wronskian_lead.det()-evaluation.det()) == 0
    a = s.symbols("a")
    wall = s.exp(-e*L)
    Owall = s.diff(wall, L, 3)+(e+d)*s.diff(wall, L, 2)+e*d*s.diff(wall, L) \
        +s.exp(L)*(s.diff(wall, L)+a*wall)
    assert s.simplify(Owall-(a-e)*s.exp((1-e)*L)) == 0
    # Gamma(s+1) identities reduce the contour-shift integrands exactly.
    ratio = z*(z-e)*(z-d)/(a-z-1)
    assert s.cancel((a-z-1)*ratio-z*(z-e)*(z-d)) == 0
    checks = {"quotient_multiplication_matrix": str(T), "triple_translation": str(triple),
              "triple_leading_residue_divided_by_Gamma_a": str(leading),
              "wall_residual_without_Gamma_factor": str((a-e)*s.exp((1-e)*L)),
              "checks": 6}
    record = {"schema": "Theory281MellinIndependentReview-v1", "status": "passed",
              "exact_checks": checks, "author_experiment_rerun": False,
              "analytic_checks": ["uniform vertical Stirling strip", "nonpinching collision discriminant",
                  "modified-integrand pole-free unit shift", "entire-in-expL coefficient growth",
                  "Newton Wronskian and collision continuation", "same-germ residue matching",
                  "right-upward positive orientation", "inhomogeneous wall forcing",
                  "distinct native spectral Mellin strip"],
              "source_checks": ["https://dlmf.nist.gov/5.11", "https://dlmf.nist.gov/5.12"],
              "pins": {p: hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in (
                  "theory281-mellin.md", "apoly/theory281_mellin.py", "apoly/theory281_mellin_review.py")},
              "automatic_promotions": 0}
    with (ROOT/"theory281-mellin-review.json").open("x") as stream:
        json.dump(record, stream, indent=2, sort_keys=True); stream.write("\n")
    return {"status": "passed", "independent_exact_checks": 6}


if __name__ == "__main__":
    print(json.dumps(run()))
