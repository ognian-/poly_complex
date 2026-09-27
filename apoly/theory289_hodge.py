"""Exact finite companion for theory289-hodge.md; no Hodge functors execute.

Checks literal equations, weights, characters, matrix/lattice implications.
Analytic periods, specialization and filtrations require the separate proof.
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
BASELINE = "a67a2ee947b8f68c9070259f4c5ca86d0bc01d62"


def character_checks():
    group = [g for g in product(range(8), repeat=4)
             if (2 * (g[2] + g[3]) - g[0] - g[1]) % 8 == 0]
    modes = ((3, 3, 2, 2), (1, 1, 6, 6))
    assert len(group) == 512
    assert all(all(sum(x*y for x, y in zip(m, g)) % 8 == 0
                   for g in group) for m in modes)
    assert all((2*m[2]) % 8 == 4 for m in modes)
    assert modes[0][2] == 2 and modes[1][2] == 6
    # Differential character is essential: numerator-only exponent 5 is wrong.
    assert (0, 0, 5, 5) not in modes
    wrong_fixed = sum(sum(x*y for x, y in zip((0, 0, 5, 5), g)) % 8 == 0
                      for g in group)
    assert wrong_fixed < len(group)
    return {"group_order": 512, "residue_characters": [list(m) for m in modes],
            "rho_q_eigenvalues": ["i", "-i"], "tau_eigenvalues": [-1, -1],
            "both_e_invariant": True,
            "numerator_only_character_rejected": True,
            "numerator_only_fixed_group_elements": wrong_fixed}


def chart_euler_checks():
    a, b, d, q, h, r, t = sp.symbols("a b d q h R T")
    variables, weights = (a, b, d, q, h), (4, 1, 1, 1, 1)
    H = a*a + (b**4-d**4)**2-q**8-h**8
    F = H+1
    E = lambda f: sum(w*z*sp.diff(f, z) for z, w in zip(variables, weights))
    assert sp.expand(E(H)-8*H) == 0
    original = ((r**4*a-t/2)**2 + 1 + t*(r**4*a-t/2)
                - r**8*q**8 + r**8*b**8 + r**8*d**8
                - t*r**8*b**4*d**4-r**8*h**8)
    local = a*a+b**8+d**8-t*b**4*d**4-q**8-h**8+1
    assert sp.expand(original-r**8*local) == 1-t*t/4-r**8
    modes = [("plus", b*b*d*d*q*h, 6, 4+2+2+1+1),
             ("minus", q**5*h**5, 10, 5+5)]
    rows = []
    for name, P, weight, degree in modes:
        assert degree == 2*8-6
        assert sp.expand(E(P)-weight*P) == 0
        divergence = E(P/F)+8*P/F
        assert sp.factor(divergence-weight*P/F-8*P/F**2) == 0
        reduction = -sp.Rational(weight, 8)
        exponent = weight+8-16
        rows.append({"mode": name, "projective_degree": degree,
                     "pole_order": 2, "filtration_lower_bound": 3,
                     "weighted_numerator_degree": weight,
                     "R_exponent": exponent,
                     "Euler_reduction": str(reduction),
                     "leading_coefficient_times_beta_cubed": str(reduction/4)})
    assert [row["R_exponent"] for row in rows] == [-2, 2]
    # Negative control: weighted degree != projective degree for the plus mode.
    assert rows[0]["weighted_numerator_degree"] != rows[0]["projective_degree"]
    return {"literal_chart_checked": True, "modes": rows,
            "Jacobian_factor": "R^4/(4*x0^3)",
            "period_nonvanishing_authority": "written compact-tube and chamber proof"}


def sector_census():
    # Character convention is numerator exponent plus one, including Omega.
    ann = {tuple((n*v) % 8 for v in (-1, -1, 2, 2)) for n in range(8)}
    modes = sorted(a for a in ann if all(a) and a[2] in (2, 6))
    assert modes == [(1, 1, 6, 6), (3, 3, 2, 2),
                     (5, 5, 6, 6), (7, 7, 2, 2)]
    rows, aggregate = [], Counter()
    for mode in modes:
        counts = Counter()
        pairs = []
        for a0, a1 in product(range(1, 8), repeat=2):
            total = a0+a1+sum(mode)
            if total % 8:
                continue
            kind = (5-total//8, total//8-1)
            counts[kind] += 1
            aggregate[kind] += 1
            pairs.append({"a0_a1": [a0, a1], "type": list(kind)})
        assert len(pairs) == 6
        rows.append({"last_four": list(mode), "last_four_sum": sum(mode),
                     "pairs": pairs, "counts": {str(k): v for k, v in sorted(counts.items())}})
    assert aggregate == {(3, 1): 6, (2, 2): 12, (1, 3): 6}
    # Every possible last-four character already exceeds total degree8.
    assert min(map(sum, modes)) == 10
    assert all(sum(m)+2 > 8 for m in modes)
    return {"rank": sum(aggregate.values()), "hodge_dimensions": {
        str(k): v for k, v in sorted(aggregate.items())}, "mode_rows": rows,
        "no_40_degree_test": True,
        "no_04_uses_rationality_and_conjugation": True,
        "smooth_family_constancy_is_written_argument": True}


def actual_pair_matrix():
    p, m = sp.symbols("p_plus p_minus", nonzero=True)
    x, y = sp.symbols("x y", real=True)
    J = sp.Matrix([[0, -1], [1, 0]])
    E = sp.Matrix([[1, sp.I], [1, -sp.I]])
    D = sp.diag(p, m)*E
    C = sp.Matrix([[x, -y], [y, x]])
    assert J**2 == -sp.eye(2)
    assert E*J == sp.diag(sp.I, -sp.I)*E
    assert D.det() == -2*sp.I*p*m
    assert sp.expand((D*C).det()+2*sp.I*p*m*(x*x+y*y)) == 0
    hostile = sp.Matrix([-sp.I, 1])
    assert (D*hostile)[0] == 0
    assert (D*hostile)[1] == -2*sp.I*m
    assert D.rank() == 2 and D[:1, :].rank() == 1
    coefficient = -2*sp.I * (-sp.Rational(3, 16))*(-sp.Rational(5, 16))
    assert coefficient == -sp.Rational(15, 128)*sp.I
    return {"matrix": [[str(v) for v in D.row(j)] for j in range(2)],
            "actual_basis_change_determinant": "x^2+y^2>0",
            "determinant": str(D.det()),
            "leading_determinant_times_beta_six_over_Pplus_Pminus": str(coefficient),
            "complex_kernel_dimension": 0,
            "old_single_row_kernel": ["-i", "1"],
            "opposite_row_value_on_old_kernel": "-2*i*p_minus",
            "actual_marking_authority": "inherited Theory288 native comparison, not this matrix"}


def filtration_dimensions():
    h = {(3, 1): 6, (2, 2): 12, (1, 3): 6}
    full = {p: sum(v for (a, _), v in h.items() if a >= p) for p in range(1, 5)}
    image = {1: 2, 2: 2, 3: 2, 4: 0}
    kernel = {p: full[p]-image[p] for p in full}
    graded = {p: kernel[p]-kernel[p+1] for p in (1, 2, 3)}
    assert full == {1: 24, 2: 18, 3: 6, 4: 0}
    assert kernel == {1: 22, 2: 16, 3: 4, 4: 0}
    assert graded == {1: 6, 2: 12, 3: 4}
    assert graded[1] != graded[3]
    return {"full_sector_F_dimensions": full, "annihilator_F_dimensions": kernel,
            "annihilator_GrF_dimensions": graded,
            "quotient_F_dimensions": image,
            "actual_W_F_dimensions": {1: 2, 2: 0, 3: 0, 4: 0},
            "not_Hodge_subvariation": True,
            "guard": "conditional algebra on separately proved native periods and filtration ranks"}


def restricted_lattice():
    r = sp.symbols("R", nonzero=True)
    orders = (-2, 2)
    lattice_matrix = sp.diag(*(r**v for v in orders))
    assert lattice_matrix.det() == 1
    intersection = tuple(max(0, v) for v in orders)
    sum_orders = tuple(min(0, v) for v in orders)
    assert intersection == (0, 2) and sum_orders == (-2, 0)
    assert sum(intersection) == -sum(sum_orders) == 2
    logarithmic = lattice_matrix.inv()*lattice_matrix.diff(r)*r
    assert logarithmic == sp.diag(-2, 2)
    normalized = lattice_matrix*sp.diag(r**2, r**-2)
    assert normalized == sp.eye(2)
    return {"relative_orders": list(orders), "determinant_order": 0,
            "intersection_orders": list(intersection), "sum_orders": list(sum_orders),
            "two_defect_lengths": [2, 2], "quotient_connection_residues": [-2, 2],
            "normalized_quotient_residues": [0, 0],
            "unit_period_factors_do_not_change_orders": True,
            "scope": "rank-two evaluation quotient only"}


def hidden_pole_hostile():
    r = sp.symbols("R", nonzero=True)
    full = sp.Matrix([[r**-2, 0], [0, r**2], [r**-5, 0]])
    quotient = sp.Matrix([[1, 0, 0], [0, 1, 0]])
    scale = sp.diag(r**2, r**-2)
    assert quotient*full*scale == sp.eye(2)
    normalized_full = full*scale
    assert normalized_full[2, 0] == r**-3
    assert (quotient*full).det() == 1
    return {"restricted_normalization_regular": True,
            "full_normalization_regular": False, "remaining_kernel_pole_order": 3,
            "unit_quotient_determinant_does_not_control_full_extension": True,
            "octic_realization_claimed": False}


def pin(relative, lines=None, mirror=False):
    path = (MIRROR if mirror else ROOT)/relative
    result = {"path": str(path), "sha256": sha256(path.read_bytes()).hexdigest()}
    if lines:
        raw = path.read_bytes().splitlines(keepends=True)
        result["lines"] = list(lines)
        result["passage_sha256"] = sha256(b"".join(raw[lines[0]-1:lines[1]])).hexdigest()
    return result


def run():
    return {"schema": "Theory289HodgeCompanion-v1", "campaign": "Theory289",
            "lane": "actual-complex-plane-opposite-period", "status": "advisory",
            "baseline": BASELINE, "automatic_promotions": 0,
            "characters": character_checks(), "literal_residues": chart_euler_checks(),
            "sector": sector_census(), "actual_pair": actual_pair_matrix(),
            "filtered_linear_algebra": filtration_dimensions(),
            "restricted_lattice": restricted_lattice(),
            "full_extension_hostile": hidden_pole_hostile(),
            "authority": "exact finite algebra plus separate receiver-local written proof",
            "first_origin": "internal opposite global residue proposal before corpus exposure",
            "source_pins": [pin("2007.13786/source/gauss.tex", (163, 180), mirror=True),
                            pin("2509.03700v2/source/clemens-schmid.tex", (447, 449), mirror=True)],
            "pins": [pin(p) for p in ["theory289-hodge-design.md", "theory289-hodge.md",
                     "apoly/theory289_hodge.py", "apoly/test_theory289_hodge.py",
                     "theory281-hodge.md", "theory287-hodge.md", "theory288-hodge.md",
                     "atlas-deltas/theory288/atlas/manifest.json",
                     "atlas-deltas/theory288/grammar-manifest.json"]],
            "nonclaims": ["full canonical cohomology extension computed",
                          "rank-two global Gauss-Manin subsystem produced",
                          "minimal rational Hodge envelope identified",
                          "limiting-Tate assertion refuted", "Hodge conjecture solved",
                          "native sheaf or Hodge functors executed by Python"],
            "runtime": {"python": sys.version, "sympy": sp.__version__}}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
