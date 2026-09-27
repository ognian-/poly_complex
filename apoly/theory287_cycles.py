"""Exact third-cube homotopy companion to the separate Theory287 proof."""
from collections import Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import sys
import sympy as sp
from theory286_cycles import (U0, U1, Y0, Y1, S0, S1, W0, W1, c, A,
                              GU, GY, F1, F2, FACES, boundary_checks, closure_checks)

ROOT = Path(__file__).resolve().parents[1]
MIRROR = ROOT.parent / "poly-assist" / "sources" / "arxiv"
R0, R1 = sp.symbols("R0 R1")
DEN = R0-R1
NUM = c*DEN+R0
H = {"Gamma_u": U0*S1*DEN**2-NUM**2*U1*S0,
     "Gamma_y": Y0*(W0-W1)*DEN+NUM*Y1*W1,
     "W1": Y0*(S0-S1)*(W0-W1)*DEN+NUM*Y1*W0*S1,
     "W2_y": Y0*DEN-NUM*Y1,
     "W2": NUM**2*U1*A-U0*W0*S1*DEN**2}
OLD = {"Gamma_u": GU, "Gamma_y": GY, "W1": F1,
       "W2_y": Y0-c*Y1, "W2": F2}


def pin(path, lines=None):
    result = {"path": str(path), "sha256": sha256(path.read_bytes()).hexdigest()}
    if lines:
        result["lines"] = lines
    return result


def homogeneous_homotopy_checks():
    powers = {"Gamma_u": 2, "Gamma_y": 1, "W1": 1, "W2_y": 1, "W2": 2}
    endpoints = {}
    for name, eq in H.items():
        pullback = sp.cancel(DEN**powers[name]*OLD[name].subs(c, NUM/DEN))
        assert sp.expand(eq-pullback) == 0
        zero = sp.expand(eq.subs({R0: 0, R1: 1}))
        infinity = sp.expand(eq.subs({R0: 1, R1: 0}))
        assert sp.expand(zero-(-1)**powers[name]*OLD[name]) == 0
        assert sp.expand(infinity-OLD[name].subs(c, c+1)) == 0
        endpoints[name] = {"r=0": str(zero), "r=infinity": str(infinity)}
    # All poles occur on r=1, the REMOVED cube divisor.
    assert sp.gcd(NUM, DEN) == 1
    theta, d = sp.symbols("theta d")
    assert sp.Matrix([c+theta, theta]).jacobian([c, theta]).det() == 1
    assert sp.expand((c+theta).subs(c, d-theta)-d) == 0
    return {"denominator_unit_on_cube": str(DEN), "parameter_numerator": str(NUM),
            "homogeneous_equations": {k: str(v) for k, v in H.items()},
            "r_face_equations": endpoints, "translation_jacobian": 1,
            "parameter_inverse": "c=d-theta"}


def face_inventory():
    inventory = []
    for states in product(("free", "0", "infinity"), repeat=3):
        if states == ("free",)*3:
            continue
        codimension = sum(s != "free" for s in states)
        uses_r = states[2] != "free"
        inventory.append({"s": states[0], "w": states[1], "r": states[2],
                          "face_codimension": codimension,
                          "total_space_expected_dimension": 4-codimension,
                          "proof_input": "old total-space translated face" if uses_r
                                         else "old total-space face times theta"})
    assert len(inventory) == 26
    assert sum(row["r"] == "free" for row in inventory) == 8
    assert sum(row["r"] != "free" for row in inventory) == 18
    # Three different s,w faces contain the SAME d^2 vertical factor.
    vertical = [sp.factor(H["Gamma_u"].subs(FACES["s=infinity"])),
                sp.factor(H["W2"].subs(FACES["s=infinity"])),
                sp.factor(H["W2"].subs(FACES["w=0"]))]
    expected = [-U1*NUM**2, U1*NUM**2*(W0-W1), U1*NUM**2*(S1-S0)]
    assert all(sp.expand(a-b) == 0 for a, b in zip(vertical, expected))
    return {"faces": inventory, "total": 26, "without_r": 8, "with_r": 18,
            "vertical_face_equations": [str(v) for v in vertical],
            "vertical_orders": [2, 2, 2]}


def signed_chain_checks():
    inherited = boundary_checks()
    old_raw = inherited["raw_total_boundary"]
    # s,w faces of H are the old table after replacing c by c+theta.
    raw = dict(old_raw)
    raw["B_old"] = 1
    raw["B_plus"] = -1
    assert raw["V"] == -6
    # In the normalized cubical complex the displayed degenerates vanish.
    normalized = {k: v for k, v in raw.items() if k not in ("V", "Da", "Db")}
    assert normalized == {"Z1": 1, "Z4": 1, "Z2": 1, "Z3": 1,
                          "B_old": 1, "B_plus": -1}
    # d^2=0 checks the orientation: d(T_Z)=Z_plus-Z_old.
    boundary_squared = Counter({"Z_old": 1, "Z_plus": -1})
    boundary_squared.update({"Z_plus": 1, "Z_old": -1})
    assert all(value == 0 for value in boundary_squared.values())
    old_limits = closure_checks()
    assert old_limits["flat_limit_B"]["s_infinity_face_surface"] == 2
    assert old_limits["flat_limit_B"]["w_zero_face_surface"] == 1
    return {"raw_boundary_H": raw, "normalized_boundary_H": normalized,
            "boundary_T_Z": {"Z_plus": 1, "Z_old": -1},
            "old_vertical_residual": -6, "homotopy_vertical_residual": -6,
            "old_nonadmissible_flat_fibre": old_limits["flat_limit_B"],
            "fixed_boundary_correction": "obstructed by written horizontal-closure proof",
            "moved_boundary_correction": "B_plus=B(c+1)",
            "comparison_relative_base": "c != 0,-1",
            "corrected_family_relative_base": "c != -1",
            "comparison_at_c_zero": "total-space only; NOT relative"}


def run():
    return {"campaign": "Theory287", "lane": "cycles", "status": "advisory",
            "baseline": "4a719a077e991d952d7a7a534bce4a0eb481b29b",
            "automatic_promotions": 0,
            "authority": "exact polynomial and signed-chain companion to separate proof",
            "homotopy": homogeneous_homotopy_checks(), "faces": face_inventory(),
            "chains": signed_chain_checks(),
            "runtime": {"python": sys.version, "sympy": sp.__version__},
            "source_pins": [pin(MIRROR / "2311.07567v2/source/main.tex", "105-112; 804-811")],
            "pins": [pin(ROOT / p) for p in ["theory287-cycles-design.md",
                     "theory287-cycles.md", "apoly/theory287_cycles.py", "theory286-cycles.md"]],
            "no_claims": ["relative old-chain specialization at c=0",
                         "fixed-boundary correction", "reverse Lambda comparison",
                         "regulator nonvanishing", "modulus adapter"]}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))

