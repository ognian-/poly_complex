"""Independent read-only audit of the five Theory311 native minimum orbits.

The lower-bound recursion works with integer twice-coordinates, separately
from the production recursion's half-integer coordinates. No output file is
written by this script.
"""
import json
from math import isqrt
from pathlib import Path
from hashlib import sha256

from sage.all import ZZ, QQ, GF, matrix, vector, diagonal_matrix

from theory308_integral import receiver
from theory304_lattice import unpack_matrix
from theory307_integral import rational_ldl, binary_hex


ROOT = Path(__file__).resolve().parents[1]


def independent_lower_check(T, dd, parity, bound):
    n = len(parity)
    z = [ZZ(0)]*n
    counts = {"nodes": 0, "leaves": 0}
    active = [[(j, T[i, j]) for j in range(i+1, n) if T[i, j]] for i in range(n)]

    def visit(i, budget):
        counts["nodes"] += 1
        if i < 0:
            counts["leaves"] += 1
            return
        shift = sum((a*z[j] for j, a in active[i]), QQ(0))
        radius_squared = budget/dd[i]
        # This integer radius is strictly larger than the exact real radius.
        radius = isqrt(int(radius_squared.ceil()))+1
        lo = int((-shift).floor())-radius
        hi = int((-shift).ceil())+radius
        lo += (parity[i]-lo) % 2
        for value in range(lo, hi+1, 2):
            cost = dd[i]*(value+shift)**2
            if cost <= budget:
                z[i] = value
                visit(i-1, budget-cost)

    visit(n-1, QQ(4*bound))
    return counts


def review():
    d = receiver()
    Q, L, B = d["Q"], d["L"], d["B"]
    p = json.loads((ROOT/"theory311-residual.json").read_text())
    old = json.loads((ROOT/"theory310-residual.json").read_text())
    L2 = matrix(GF(2), L)
    assert Q.nrows() == 175 and L2.rank() == 123 and B.rank() == 48
    U = matrix(ZZ, unpack_matrix(old["minimum_six"]["LLL_unimodular_change"]))
    assert U.det() in (-1, 1)
    Ui = matrix(ZZ, U.inverse())
    G = U.transpose()*Q*U
    T, dd = rational_ldl(G)
    assert T.transpose()*diagonal_matrix(dd)*T == G and all(a > 0 for a in dd)
    H = (2*matrix.identity(ZZ, 175)).stack(matrix(ZZ, L[:, 12:].transpose())).row_module().basis_matrix()
    HH = H*Q*H.transpose()/4
    assert H.nrows() == 175 and abs(H.det()) == 2**64
    assert HH.denominator() == 1 and all(a % 2 == 0 for a in HH.diagonal())
    actions = d["actions"]
    I = matrix.identity(ZZ, 175)
    for S, A in zip(actions, d["binary_actions"]):
        assert S.transpose()*Q*S == Q and S*S == I and abs(S.det()) == 1
        assert matrix(GF(2), S)*L2 == L2*A
    assert (actions[0]*actions[1])**3 == I
    assert (actions[1]*actions[2])**3 == I
    assert actions[0]*actions[2] == actions[2]*actions[0]
    seen = {r["full_parity_hex"] for r in old["minimum_six"]["orbit"]}
    rows = []
    for block in p["orbits"]:
        w = vector(ZZ, block["seed_twice_half_vector"])
        norm = QQ(w*Q*w)/4
        assert norm == block["minimum"] and norm in (6, 8)
        parity = [int(a) % 2 for a in Ui*w]
        assert parity == block["transformed_parity"]
        recorded = block["exact_lower_exclusion"]
        assert recorded["complete"] and recorded["negative_answer_certified"]
        assert not recorded["vectors_twice"] and QQ(recorded["bound"]) == norm-2
        independent = independent_lower_check(T, dd, parity, norm-2)
        assert independent["leaves"] == 0
        keys = {r["full_parity_hex"] for r in block["orbit"]}
        assert len(keys) == block["orbit_size"] and not (keys & seen)
        for r in block["orbit"]:
            x = vector(ZZ, r["twice_half_vector"])
            replay = w
            for g in r["generator_word"]:
                replay = actions[g]*replay
            assert replay == x and x*Q*x == 4*norm and x[127:] == 0
            assert binary_hex(x) == r["full_parity_hex"] != "0x0"
            address = L2.solve_right(vector(GF(2), x))
            assert address[:12] == 0 and binary_hex(address) == r["native_123_address_hex"]
            assert B.augment(matrix(GF(2), 175, 1, list(vector(GF(2), x)))).rank() == 49
            for S in actions:
                assert binary_hex(S*x) in keys
        seen.update(keys)
        rows.append({"seed_LLL_row": block["seed_LLL_row"], "minimum": int(norm),
                     "orbit_size": block["orbit_size"], "independent_twice_coordinate_search": independent})
    assert sum(r["orbit_size"] for r in rows if r["minimum"] == 6) == 36
    assert sum(r["orbit_size"] for r in rows if r["minimum"] == 8) == 48
    assert len(seen) == 96
    return {"schema": "Theory311IndependentResidualReview-v1", "accepted_bounded_minima": rows,
            "rank175_even_extension_checked": True, "native_S4_unimodular_isometries_checked": True,
            "all84_full175_vectors_and123_addresses_replayed": True,
            "all84_outside_rank48_frame_image": True, "union_with_old12_size": len(seen),
            "new6": 36, "new8": 48, "authority": "independent exact finite-lattice review",
            "automatic_promotions": 0, "no_global_zero_tail_or_cycle_effectivity_claim": True,
            "pins": [{"path": name, "sha256": sha256((ROOT/name).read_bytes()).hexdigest()}
                     for name in ("theory311-residual.md", "theory311-residual.json",
                                  "apoly/theory311_residual.py", "apoly/theory311_hodge_residual_review.py")]}


if __name__ == "__main__":
    print(json.dumps(review(), indent=2, sort_keys=True))
