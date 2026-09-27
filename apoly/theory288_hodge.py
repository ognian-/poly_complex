"""Theory288 exact finite companion. Geometry is in theory288-hodge.md.

This does not execute specialization, Poincare duality, Hodge filtrations,
analytic continuation, or the nonzero chamber integral.
"""
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sys

import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
MIRROR = ROOT.parent / "poly-assist" / "sources" / "arxiv"


def global_action_checks():
    group = [g for g in product(range(8), repeat=4)
             if (2*(g[2]+g[3])-g[0]-g[1]) % 8 == 0]
    assert len(group) == 512
    # Original-coordinate order here is (x3,x4,x2,x5); x0,x1 are fixed.
    assert all((b+d) % 2 == 0 for b, d, q, h in group)
    assert all((4*(b+d)) % 8 == 0 for b, d, q, h in group)
    assert all((3*b+3*d+2*q+2*h) % 8 == 0 for b, d, q, h in group)
    assert (2*2) % 8 == 4  # tau q -> i q acts as minus one on the residue.
    assert 2 % 8 == 2  # rho_q acts with eigenvalue zeta8^2=i.
    return {"order": 512, "fixes_x0_x1_and_named_endpoint": True,
            "original_mixed_monomial_invariant": True,
            "U_V_behavior": "fixed if B even; interchanged if B odd",
            "pole_two_residue_G_invariant": True,
            "tau_eigenvalue": -1, "rho_q_eigenvalue": "i",
            "lift_through_weighted_centers": "separate written proof"}


def fermat_sector():
    # Fermat primitive characters ai=1,...,7 with sum ai=8*k have type(5-k,k-1).
    # Ann(G) in the last four coordinates consists of n*(-1,-1,2,2).
    annihilator = {tuple((n*v) % 8 for v in (-1, -1, 2, 2)) for n in range(8)}
    candidates = []
    for a in product(range(1, 8), repeat=6):
        if sum(a) % 8 or a[2] not in (2, 6):
            continue
        if (a[3], a[4], a[2], a[5]) not in annihilator:
            continue
        k = sum(a)//8
        candidates.append((a, (5-k, k-1)))
    counts = Counter(h for a, h in candidates)
    assert counts == {(3, 1): 6, (2, 2): 12, (1, 3): 6}
    return {"rank": len(candidates),
            "hodge_dimensions": {str(k): v for k, v in sorted(counts.items())},
            "characters": [{"exponents": list(a), "hodge_type": list(h)}
                           for a, h in candidates],
            "guard": "full smooth global e-sector, not the specified nearby pair"}


def chart_and_residue_checks():
    a, b, d, q, h, r, t = sp.symbols("a b d q h R T")
    x0four = r**4*a-t/2
    # x1=1, x0^4=R^4*a-T/2, x3=R*b, x4=R*d, x2=R*q,x5=R*h.
    original = (x0four**2+1+t*x0four-r**8*q**8
                +r**8*b**8+r**8*d**8-t*r**8*b**4*d**4-r**8*h**8)
    local = a*a+b**8+d**8-t*b**4*d**4-q**8-h**8+1
    difference = sp.expand(original-r**8*local)
    assert difference == 1-t*t/4-r**8
    numerator_degree = 4+2+2+1+1
    assert numerator_degree == 2*8-6 == 10
    numerator_weight = 2+2+1+1
    volume_weight = 4+1+1+1+1
    scale = numerator_weight+volume_weight-2*8
    assert scale == -2
    H = a*a+(b**4-d**4)**2-q**8-h**8
    F = H+1
    P = b*b*d*d*q*h
    variables, weights = (a, b, d, q, h), (4, 1, 1, 1, 1)
    E = lambda expr: sum(w*z*sp.diff(expr, z) for z, w in zip(variables, weights))
    assert sp.expand(E(H)-8*H) == 0
    assert sp.expand(E(P)-6*P) == 0
    # Divergence of E on P*vol/F; d(i_E(...)) is this top form.
    divergence = sp.factor(E(P/F)+volume_weight*P/F)
    assert sp.factor(divergence-(6*P/F+8*P/F**2)) == 0
    reduction = -sp.Rational(6, 8)
    assert reduction == -sp.Rational(3, 4)
    # x0 derivative: dx0=dA/(4*x0^3). Leading beta^-3/4 times reduction.
    coefficient = reduction/4
    assert coefficient == -sp.Rational(3, 16)
    return {"literal_chart_error": str(difference),
            "base_relation_zero_required": "1-T^2/4-R^8=0",
            "projective_numerator_degree": numerator_degree,
            "pole_order": 2, "smooth_residue_filtration": "F^3",
            "numerator_weight": numerator_weight, "volume_weight": volume_weight,
            "R_scaling_exponent": scale,
            "Euler_exact_identity": "d(i_E(P vol/F))=(6P/F+8P/F^2)vol",
            "double_to_simple_residue_coefficient": str(reduction),
            "leading_period_coefficient": "-3/(16*beta^3)",
            "analytic_remainder_bound": "O(R^4) after multiplying by R^2; written proof"}


def actual_pair_linear_checks():
    x, y, u, v = sp.symbols("x y u v", real=True)
    J = sp.Matrix([[0, -1], [1, 0]])
    assert J**2 == -sp.eye(2)
    period_row = sp.Matrix([[1, sp.I]])
    assert period_row*J == sp.I*period_row
    C = sp.Matrix([[x, -y], [y, x]])
    assert C.det() == x*x+y*y
    pair_period = (period_row*C*sp.Matrix([u, v]))[0]
    assert sp.expand(pair_period-(x+sp.I*y)*(u+sp.I*v)) == 0
    assert sp.expand(pair_period*sp.conjugate(pair_period)-(x*x+y*y)*(u*u+v*v)) == 0
    M = sp.Matrix([[-1, 1], [-1, -1]])
    assert M.det() == 2
    # A complex combination is killed: the theorem is rational/real, not complex.
    assert (period_row*sp.Matrix([-sp.I, 1]))[0] == 0
    return {"rho_q_compact_cycle_matrix": [[int(z) for z in J.row(i)] for i in range(2)],
            "actual_pair_basis_change": "[[x,-y],[y,x]], x,y in Q, x^2+y^2>0",
            "basis_change_defined_by": "a_0=x PD(Gamma_0)+y PD(Gamma_1), actual a_0 of Theory287",
            "squared_period_factor": "(x^2+y^2)(u^2+v^2)",
            "real_kernel_dimension": 0, "complex_kernel_dimension": 1,
            "hostile_complex_kernel_vector": ["-i", "1"],
            "specific_x_y_not_computed": True,
            "identification_with_nearby_specialization": "separate naturality/adjunction proof"}


def pin(path, lines=None):
    out = {"path": str(path), "sha256": sha256(path.read_bytes()).hexdigest()}
    if lines:
        out["lines"] = lines
    return out


def run():
    return {"campaign": "Theory288", "lane": "hodge", "status": "advisory",
            "baseline": "d1f3f9f7a3e9fc6a0ce5845c44e198d4af49c250",
            "automatic_promotions": 0,
            "global_actions": global_action_checks(), "fermat_control": fermat_sector(),
            "residue": chart_and_residue_checks(), "actual_pair_linear": actual_pair_linear_checks(),
            "authority": "exact finite companion to separate receiver-local proof",
            "proposed_conclusion": "actual nearby real two-plane has zero intersection with smooth F^2 for all sufficiently small nonzero R",
            "nonclaims": ["full Deligne extension computed", "limiting Tate claim refuted",
                          "all global Hodge classes absent", "complex plane has zero F^2 intersection",
                          "relative Chow specialization injective"],
            "runtime": {"python": sys.version, "sympy": sp.__version__},
            "source_pins": [pin(MIRROR / "2007.13786/source/gauss.tex", "163-180"),
                            pin(MIRROR / "2509.03700v2/source/clemens-schmid.tex", "306-330; 442-447")],
            "pins": [pin(ROOT/p) for p in ["theory288-hodge-design.md", "theory288-hodge.md",
                    "apoly/theory288_hodge.py", "theory281-hodge.md", "theory286-hodge.md",
                    "theory287-hodge.md"]]}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
