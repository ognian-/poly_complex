"""Exact small integral C2 controls; no atlas or native service mutation."""
from fractions import Fraction
from functools import reduce
from hashlib import sha256
from math import gcd
from pathlib import Path
import json


def analyze(name, sigma):
    n = len(sigma)
    identity = [[int(i == j) for j in range(n)] for i in range(n)]
    square = [[sum(sigma[i][k] * sigma[k][j] for k in range(n))
               for j in range(n)] for i in range(n)]
    assert square == identity
    relation = [[sigma[i][j] - identity[i][j] for j in range(n)] for i in range(n)]
    # These declared 1x1/2x2 controls have relation rank at most one.
    assert n == 1 or relation[0][0] * relation[1][1] == relation[0][1] * relation[1][0]
    divisor = reduce(gcd, (abs(x) for row in relation for x in row), 0)
    rank = int(divisor != 0)
    projector = [[Fraction(identity[i][j] + sigma[i][j], 2) for j in range(n)] for i in range(n)]
    assert [[sum(projector[i][k] * projector[k][j] for k in range(n))
             for j in range(n)] for i in range(n)] == projector
    return {
        "name": name, "group": "C2", "coefficient_ring": "Z", "sigma": sigma,
        "relation_sigma_minus_identity": relation,
        "coinvariant_free_rank": n - rank,
        "coinvariant_torsion_invariant_factors": [divisor] if divisor > 1 else [],
        "rational_averaging_projector": [[str(x) for x in row] for row in projector],
        "averaging_preserves_integral_lattice": all(x.denominator == 1 for row in projector for x in row),
    }


def main():
    rows = [analyze("sign", [[-1]]), analyze("trivial", [[1]]),
            analyze("swap", [[0, 1], [1, 0]])]
    assert rows[0]["coinvariant_torsion_invariant_factors"] == [2]
    assert rows[0]["rational_averaging_projector"] == [["0"]]
    assert rows[1]["coinvariant_free_rank"] == 1
    assert rows[2]["coinvariant_torsion_invariant_factors"] == []
    assert rows[2]["averaging_preserves_integral_lattice"] is False
    result = {
        "schema": "Theory423BlindCoinvariantProbe-v1", "status": "PASS",
        "authority": "exact arithmetic for three explicitly declared C2 lattices",
        "automatic_promotions": 0, "mathematical_families": 1,
        "rows": rows,
        "derivation": [
            "Coinvariants are coker(sigma-I). The Smith nonzero factor for a rank-one integral matrix is the gcd of its entries.",
            "Sign: sigma-I=-2, so coinvariants are Z/2; over Q this cokernel is zero. Rational averaging is zero and loses the integral torsion information.",
            "Trivial: sigma-I=0, so coinvariants and invariants are both Z.",
            "Swap: image(sigma-I)=Z(-1,1), so coinvariants are Z. Averaging sends (1,0) to (1/2,1/2), outside the integral lattice.",
            "Thus torsion-free coinvariants alone do not make the rational averaging projector integral. The sign and swap controls detect different failures."
        ],
        "source_target_guards": [
            "Finite C2 action on these literal free Z modules, no arbitrary lattice or geometric carrier.",
            "Invariant and coinvariant constructions are distinct; no canonical identification over Z is assumed.",
            "Rationalization forgets torsion. Inverting group order permits averaging but changes coefficients."
        ],
        "falsifier": "An integer matrix with the displayed rational averaging entries, or a primitive image of multiplication by 2, would contradict exact arithmetic; neither exists.",
        "reopening": "Supply a receiver-specific integral splitting, divided norm, or coefficient localization with its comparison map.",
        "nonclaims": "No original benchmark is discharged; this is a hostile control against an unconditional integral averaging schema, not a theorem denying every integral splitting.",
    }
    dest = Path(__file__).with_name("coinvariant-probe-output-v1.json")
    dest.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"path": str(dest), "bytes": dest.stat().st_size,
                      "sha256": sha256(dest.read_bytes()).hexdigest(), "status": "PASS"}))


if __name__ == "__main__":
    main()
