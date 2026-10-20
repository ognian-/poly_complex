"""Supplied integral fixed vector -> bounded actual orbit-cycle recipe.

Geometry and source-known ambient primitivity are written proof dependencies.
This checker verifies immutable finite certificates and reconstructs each target.
"""
from pathlib import Path
from fractions import Fraction
from math import lcm, prod
import argparse
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
RECEIVER = "signed-Fermat-octic-fourfold:x0^8+x1^8-x2^8+x3^8+x4^8-x5^8"
ACTION = "arithmetic-conjugation-of-actual-plane-ideals"
KEYS = {"schema", "receiver", "partition", "action_kind",
        "include_h_squared", "target_fixed_coordinates"}
PARTITIONS = [[[0, 1], [2, 3], [4, 5]], [[0, 1], [2, 5], [3, 4]]]


def need(ok, message):
    if not ok:
        raise ValueError(message)


def parse(raw):
    def pairs(xs):
        out = {}
        for k, v in xs:
            need(k not in out, "Duplicate JSON key")
            out[k] = v
        return out
    def constant(_):
        raise ValueError("Nonfinite JSON number")
    return json.loads(raw, object_pairs_hook=pairs, parse_constant=constant)


def rowmul(v, M):
    return [sum(a * row[j] for a, row in zip(v, M)) for j in range(len(M[0]))]


def matmul(A, B):
    return [rowmul(r, B) for r in A]


def determinant(M):
    A = [[Fraction(x) for x in r] for r in M]
    d = Fraction(1)
    for j in range(len(A)):
        k = next((i for i in range(j, len(A)) if A[i][j]), None)
        if k is None:
            return Fraction(0)
        if k != j:
            A[j], A[k] = A[k], A[j]
            d = -d
        p = A[j][j]
        d *= p
        for i in range(j + 1, len(A)):
            q = A[i][j] / p
            if q:
                for k in range(j + 1, len(A)):
                    A[i][k] -= q * A[j][k]
                A[i][j] = 0
    return d


def solve_row(v, H):
    # Full-rank row-Hermite matrix is upper triangular.
    n = len(v)
    need(all(H[i][j] == 0 for i in range(n) for j in range(i)), "Nontriangular image basis")
    q = []
    for j in range(n):
        need(H[j][j] != 0, "Singular image basis")
        q.append((Fraction(v[j]) - sum(q[i] * H[i][j] for i in range(j))) / H[j][j])
    need(rowmul(q, H) == v, "Target rational coordinate reconstruction failed")
    return q


def data():
    dep = parse((HERE / "checker-dependencies-v1.json").read_bytes())
    out = {}
    for ref in dep["dependencies"]:
        p = (ROOT / ref["path"]).resolve()
        need(p.is_relative_to(ROOT), "External dependency")
        raw = p.read_bytes()
        need(len(raw) == ref["bytes"] and hashlib.sha256(raw).hexdigest() == ref["sha256"],
             "Changed immutable dependency")
        out[p.name] = parse(raw)
    return out


def check(q):
    need(type(q) is dict and set(q) == KEYS, "Exact request fields required")
    need(q["schema"] == "Theory441PartitionCycleRequest-v1", "Wrong schema")
    need(q["receiver"] == RECEIVER, "Wrong signed degree-eight receiver")
    need(q["action_kind"] == ACTION, "Wrong action; coefficient action is a different receiver")
    p = q["partition"]
    need(type(p) is list and len(p) == 3 and
         all(type(r) is list and len(r) == 2 and all(type(a) is int for a in r) for r in p) and
         p in PARTITIONS, "Unsupported actual pair partition")
    include_h = q["include_h_squared"]
    need(type(include_h) is bool, "include_h_squared must be Boolean")
    rank = 35 if p == PARTITIONS[0] else 43
    v = q["target_fixed_coordinates"]
    need(type(v) is list and len(v) == rank and
         all(type(a) is int and abs(a) <= 10 ** 6 for a in v), "Wrong rank or noninteger/unbounded target")
    d = data()
    geom = next(x for x in d["partition-arithmetic-output-v1.json"]["cases"] if x["partition"] == p)
    a = next(x for x in d["runtime-data-v1.json"]["cases"]
             if x["partition"] == p and x["include_h_squared"] == include_h)
    F = geom["fixed_basis"]
    V = geom["integral_fixed_coordinate_duals"]
    identity = [[int(i == j) for j in range(rank)] for i in range(rank)]
    need([[sum(x*y for x,y in zip(r,s)) for s in V] for r in F] == identity,
         "Integral saturated-coordinate certificate failed")
    A, H, U = a["generators"], a["image_hnf"], a["image_hnf_lifts"]
    need(A[:64] == geom["orbit_coordinates_in_fixed_basis"],
         "Changed actual orbit generators")
    need(len(A) == 64 + int(include_h), "Changed generator count")
    if include_h:
        need(rowmul(A[64], F) == [0] * 343 + [1], "Wrong hyperplane-square generator")
    need(matmul(U, A) == H, "Actual generator reconstruction failed")
    need(matmul(matmul(a["smith_left"], H), a["smith_right"]) == a["smith_D"],
         "Smith decomposition failed")
    need(abs(determinant(a["smith_left"])) == abs(determinant(a["smith_right"])) == 1,
         "Smith coordinate changes are not unimodular")
    # Converse integral inclusion verifies that H is exactly the image, not a subimage.
    need(all(all(x.denominator == 1 for x in solve_row(row, H)) for row in A),
         "Image equality certificate failed")
    coordinates = solve_row(v, H)
    multiplier = lcm(*(x.denominator for x in coordinates))
    weights = rowmul([int(multiplier*x) for x in coordinates], U)
    need(rowmul(weights, A) == [multiplier*x for x in v], "Actual target-cycle reconstruction failed")
    plane_v = rowmul(v, F)
    degree = sum(plane_v[:-1]) + 8*plane_v[-1]
    need(8 * sum(weights) == multiplier * degree, "Cycle degree reconstruction failed")
    data()
    return {
        "schema": "Theory441PartitionCycleResult-v1", "status": "checked",
        "receiver": RECEIVER, "partition": p, "include_h_squared": include_h,
        "fixed_rank": rank, "image_index": prod(abs(a["smith_D"][i][i]) for i in range(rank)),
        "target_fixed_coordinates": v, "plane_basis_coordinates": plane_v,
        "target_in_displayed_integral_image": multiplier == 1,
        "least_positive_multiplier_in_displayed_image": multiplier,
        "orbit_cycle_coefficients_for_multiple": weights[:64],
        "hyperplane_square_coefficient_for_multiple": weights[64] if include_h else 0,
        "orbit_seed_coordinates": geom["orbit_seeds"],
        "equations": "For each pair (i,j), x_i=eta^(2*t_k+p_k)x_j, p_k=1 for equal signs; arithmetic orbit is g in (Z/16)^units.",
        "cycle_field": "Q", "target_degree": degree,
        "full_Chow_descent_determined": False, "mixed_Aoki_saturation_determined": False,
        "geometric_source_proof_required": True,
        "automatic_promotions": 0, "native_ports": 0, "atlas_mutated": False,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    args = ap.parse_args()
    try:
        raw = Path(args.input).read_bytes()
        need(len(raw) <= 65536, "Request exceeds 65536 bytes")
        print(json.dumps(check(parse(raw)), indent=2, allow_nan=False))
        return 0
    except (ValueError, TypeError, KeyError, OSError, StopIteration, ZeroDivisionError) as ex:
        print(json.dumps({"schema": "Theory441PartitionCycleResult-v1",
                          "status": "guard-rejected", "reason": str(ex),
                          "automatic_promotions": 0, "native_ports": 0}))
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
