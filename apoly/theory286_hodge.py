"""Exact companions to Theory286's actual endpoint comparison.

No Chow/cohomology functor or geometric proof is executed. Prints only.
"""
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
import json
import sys
import sympy as sp
from theory285_hodge import resolution_fan, determinant

ROOT = Path(__file__).resolve().parents[1]
MIRROR = ROOT.parent / "poly-assist" / "sources" / "arxiv"


def pin(path):
    return {"path": str(path), "sha256": sha256(path.read_bytes()).hexdigest()}


def group_guard():
    delta, tau = (6, 6, 6, 6), (0, 0, 2, 0)
    difference = tuple((a-b) % 8 for a, b in zip(delta, tau))
    defect = lambda g: (2*(g[2]+g[3])-g[0]-g[1]) % 8
    assert defect(difference) == 0 and defect(delta) == 4
    assert defect(tuple(2*x % 8 for x in tau)) == 0
    # Genuine order-four anti-projector on all four character eigenvalues.
    eigenvalues = (sp.Integer(1), sp.I, -sp.Integer(1), -sp.I)
    projector = [sp.expand((1-z+z*z-z**3)/4) for z in eigenvalues]
    assert projector == [0, 0, 1, 0]
    short = [sp.expand((1-z)/2) for z in eigenvalues]
    assert any(sp.expand(x*x-x) != 0 for x in short)
    return delta, tau, difference, projector


def coordinate_checks():
    a, z, b, d, q, h, r, s, T = sp.symbols("a z b d q h r s T")
    first = a*a+b**8+d**8-T*b**4*d**4-q**8-h**8+r**8
    weighted = a*a+(b**4-d**4)**2-q**8-h**8+r**8
    assert sp.expand(first.subs(T, 2)-weighted) == 0
    U, V = a+sp.I*z, a-sp.I*z
    assert sp.expand(U*V-(a*a+z*z)) == 0
    transform = sp.Matrix([[1, sp.I], [1, -sp.I]])
    assert transform.det() == -2*sp.I
    transverse = U*V-q**8-h**8+r**8*(1+s**8)
    assert sp.expand(transverse.subs(s, 0)-(a*a+z*z-q**8-h**8+r**8)) == 0
    # Old base retains BOTH factors, even though s=0 defines the endpoint.
    original_base = s*r
    assert original_base.subs(s, 0) == 0
    # The homogeneous deck action r->i*r, after r-chart normalization.
    assert sp.expand(weighted.subs({b: -sp.I*b, d: -sp.I*d,
                                   q: -sp.I*q, h: -sp.I*h})-weighted) == 0
    return {"exceptional_initial_equation": str(weighted),
            "weight_four_change_determinant": str(transform.det()),
            "restricted_transverse_equation": str(transverse.subs(s, 0)),
            "original_base": str(original_base)}


def fan_comparison():
    rays, cones, _, _ = resolution_fan()
    # Independently generate Theory268's all-m formula at m=4.
    old_rays = {f"v{k}": (F(k, 4),)+(F(4-k, 4),)*3 for k in range(1, 4)}
    assert all(old_rays[k] == rays[k] for k in old_rays)
    # The all-m proof's terminal cone and its three side cones for each k.
    old_cones = {frozenset(("v1", "e2", "e3", "e4"))}
    for k in range(1, 4):
        upper = "e1" if k == 3 else f"v{k+1}"
        for omit in ("e2", "e3", "e4"):
            old_cones.add(frozenset([f"v{k}", upper] +
                                   [x for x in ("e2", "e3", "e4") if x != omit]))
    assert old_cones == {frozenset(c) for c in cones}
    indices = [4*abs(determinant([rays[r] for r in c])) for c in cones]
    assert indices == [1]*10
    return {"rays": {k: [str(x) for x in v] for k, v in old_rays.items()},
            "common_maximal_cones": [sorted(c) for c in sorted(old_cones, key=lambda c: sorted(c))],
            "count": len(old_cones), "normalized_indices": [int(x) for x in indices]}


def two_class_maps():
    pairing = sp.Matrix([[-1, 1], [-1, -1]])
    inverse = sp.Rational(1, 2)*sp.Matrix([[-1, -1], [1, -1]])
    contraction = sp.zeros(1, 2)
    assert pairing*inverse == sp.eye(2) == inverse*pairing
    assert pairing.rank() == 2 and contraction.rank() == 0
    assert len(contraction.nullspace()) == 2
    return {"pairing_matrix": pairing.tolist(),
            "inverse": [[str(x) for x in row] for row in inverse.tolist()],
            "inclusion_rank_requires_written_retraction": 2,
            "contraction_matrix_on_supplied_span": contraction.tolist(),
            "contraction_rank": 0, "contraction_kernel_dimension": 2}


def run():
    delta, tau, difference, projector = group_guard()
    return {"campaign": "Theory286", "lane": "hodge", "status": "advisory",
            "baseline": "602b9d734", "automatic_promotions": 0,
            "authority": "exact identities accompanying separate actual-receiver proof",
            "runtime": {"python": sys.version, "executable": sys.executable,
                        "sympy": sp.__version__, "sympy_path": sp.__file__},
            "coordinates": coordinate_checks(), "common_fan": fan_comparison(),
            "delta": delta, "tau": tau, "delta_minus_tau_in_G": difference,
            "anti_projector_eigenvalues": [str(x) for x in projector],
            "maps": two_class_maps(),
            "source_pins": [dict(pin(MIRROR / p), lines=lines) for p, lines in [
                ("2509.03700v2/source/clemens-schmid.tex", "291-314"),
                ("0810.4896v3/source/main.tex", "503-519")]],
            "pins": [pin(ROOT / p) for p in ["theory286-hodge-design.md",
                "theory286-hodge.md", "apoly/theory286_hodge.py", "theory268-hodge.md",
                "theory269-hodge.md", "theory273-hodge.md", "theory282-hodge.md",
                "theory285-hodge.md", "apoly/theory285_hodge.py"]],
            "not_executed": ["algebraic gluing", "Chow functors", "MHS spectral sequence"],
            "residual": "cycle-compatible nearby/weight map on the specified two-class span",
            "no_claims": ["nonzero coarse contraction", "smooth-fibre lift", "global Hodge theorem"]}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True, default=str))
