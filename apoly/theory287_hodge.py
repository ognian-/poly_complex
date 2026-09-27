"""Exact finite companions to Theory287's separate geometric proof. Prints only."""
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import json
import sys
import sympy as sp
from theory285_hodge import resolution_fan

ROOT = Path(__file__).resolve().parents[1]
MIRROR = ROOT.parent / "poly-assist" / "sources" / "arxiv"


def pin(path, lines=None):
    result = {"path": str(path), "sha256": sha256(path.read_bytes()).hexdigest()}
    if lines:
        result["lines"] = lines
    return result


def stratum_checks():
    tau, sigma, eta = (0, 0, 2, 0), (2, 2, 2, 2), (2, 2, 0, 0)
    in_group = lambda g: (2*(g[2]+g[3])-g[0]-g[1]) % 8 == 0
    assert in_group(tuple(2*x % 8 for x in tau))
    differences = {name: tuple((a-b) % 8 for a, b in zip(value, tau))
                   for name, value in [("sigma", sigma), ("eta", eta)]}
    assert all(in_group(d) for d in differences.values())
    # Necessary old fan input for the NEW all-intersection argument.
    _, cones, _, _ = resolution_fan()
    inserted = ("v1", "v2", "v3")
    strata = []
    for size in (1, 2, 3):
        for subset in combinations(inserted, size):
            present = any(set(subset).issubset(cone) for cone in cones)
            strata.append({"rays": list(subset), "nonempty": present,
                           "dimension_if_nonempty": 4-size if present else None,
                           "sigma_in_connected_torus": present})
    assert {tuple(s["rays"]) for s in strata if s["nonempty"]} == {
        ("v1",), ("v2",), ("v3",), ("v1", "v2"), ("v2", "v3")}
    return {"tau_square_in_G": True,
            "scalar_coset_differences": {k: list(v) for k, v in differences.items()},
            "purely_toric_strata_at_one_quotient": strata,
            "quotient_points": 8, "boundary_components": 29,
            "proof_not_computed": "all-q cohomological vanishing on three G-stable stratum types"}


def e1_terms(p, q, dimension=4):
    result = []
    for k in range(max(0, -p), q//2+1):
        depth = p+2*k
        if 0 <= depth <= dimension:
            result.append({"intersection_depth": depth, "components": depth+1,
                           "cohomological_degree": q-2*k, "tate_twist": -k,
                           "weight": q})
    return result


def nearby_checks():
    row = {str(p): e1_terms(p, 4) for p in (-1, 0, 1)}
    assert [(v["components"], v["cohomological_degree"]) for v in row["-1"]] == [(2, 2), (4, 0)]
    assert [(v["components"], v["cohomological_degree"]) for v in row["0"]] == [(1, 4), (3, 2), (5, 0)]
    assert [(v["components"], v["cohomological_degree"]) for v in row["1"]] == [(2, 4), (4, 2)]
    matrix = sp.Matrix([[-1, 1], [-1, -1]])
    assert matrix.det() == 2
    assert matrix.inv() == sp.Matrix([[-sp.Rational(1, 2), -sp.Rational(1, 2)],
                                     [sp.Rational(1, 2), -sp.Rational(1, 2)]])
    # Coefficient model CONDITIONAL on written restriction/Gysin vanishing.
    incoming, outgoing = sp.zeros(2, 1), sp.zeros(1, 2)
    assert outgoing*incoming == sp.zeros(1, 1)
    assert 2-incoming.rank()-outgoing.rank() == 2
    # Identical middle rank with a different incoming map can kill everything.
    hostile_incoming = sp.eye(2)
    assert 2-hostile_incoming.rank() == 0
    return {"E1_weight_four_row": row,
            "pairing_matrix": [list(matrix.row(i)) for i in range(2)],
            "inverse_matrix": [[str(x) for x in matrix.inv().row(i)] for i in range(2)],
            "written_geometry_required": ["projected outgoing restriction zero",
                                          "projected incoming Gysin zero",
                                          "compact-support MHS inverse"],
            "rank_only_hostile_middle_dimension": 2,
            "rank_only_hostile_E2_dimension": 0,
            "comparison_on_named_pair": {"kernel_dimension": 0, "image_rank": 2},
            "central_contraction_on_same_pair": {"kernel_dimension": 2, "image_rank": 0}}


def hodge_guard_checks():
    t, tb = sp.symbols("t tb")
    q = sp.diag(1, 1, -1)
    h = sp.Matrix([1+t*t, sp.I*(1-t*t), 2*t])
    hbar = sp.Matrix([1+tb*tb, -sp.I*(1-tb*tb), 2*tb])
    v = sp.Matrix([0, 0, 1])
    isotropic = sp.expand((h.T*q*h)[0])
    hermitian = sp.factor((h.T*q*hbar)[0])
    assert isotropic == 0
    assert hermitian == 2*(t*tb-1)**2
    obstruction = sp.expand((v.T*q*h)[0])
    assert obstruction == -2*t
    assert (v.T*q*h.subs(t, 0))[0] == 0
    assert sp.expand((h.diff(t).T*q*h)[0]) == 0
    return {"isotropic_identity": str(isotropic),
            "positive_norm": str(hermitian), "positivity_domain": "|t|<1, tb=conjugate(t)",
            "rational_vector_pairing": str(obstruction),
            "monodromy_N": 0,
            "central_type": "(1,1), or (2,2) after Q(-1) twist",
            "nearby_same_rational_vector_Hodge": False,
            "scope": "polarized VHS hostile, not a computed octic period"} 


def run():
    nearby = nearby_checks()
    # Convert only the integer matrix entries to JSON numbers.
    nearby["pairing_matrix"] = [[int(x) for x in row] for row in nearby["pairing_matrix"]]
    return {"campaign": "Theory287", "lane": "hodge", "status": "advisory",
            "baseline": "4a719a077e991d952d7a7a534bce4a0eb481b29b",
            "automatic_promotions": 0,
            "authority": "exact finite companion to separate receiver-local proof",
            "strata": stratum_checks(), "nearby": nearby, "hodge_guard": hodge_guard_checks(),
            "runtime": {"python": sys.version, "sympy": sp.__version__},
            "source_pins": [
                pin(MIRROR / "2509.03700v2/source/clemens-schmid.tex",
                    "306-330; 418-450; 462-469"),
                pin(MIRROR / "0810.4896v3/source/main.tex", "359-389; 503-519; 941-945")],
            "pins": [pin(ROOT / p) for p in
                     ["theory287-hodge-design.md", "theory287-hodge.md",
                      "apoly/theory287_hodge.py", "theory285-hodge.md", "theory286-hodge.md"]],
            "residual": ["smooth-fibre F2 persistence", "nearby algebraic cycle lift"],
            "not_computed": ["MHS functors", "cycle cap product", "weight comparison",
                             "nearby octic periods", "Chow specialization preimage"]}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
