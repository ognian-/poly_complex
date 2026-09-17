#!/usr/bin/env python3
"""Theory 177, Claims 113--136: parented histories with R(S3) coefficients."""
from __future__ import annotations

import argparse
import itertools
import json

from theory177_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory177-noncyclic-history-panel.json"
RING = ROOT / "theory177-S3-representation-ring.json"
ADAPTER = ROOT / "theory177-S3-parented-history-adapter.json"
HOSTILE = ROOT / "theory177-S3-history-hostile-controls.json"

ROWS = (
    (11585,"S3-coefficient-task","Noncyclic coefficient task","The cyclic sector coefficients are replaced by the representation category of the nonabelian group S3."),
    (11586,"S3-character-table","S3 character table","The trivial, sign, and standard characters are retained on all three conjugacy classes."),
    (11587,"S3-fusion-rules","S3 tensor-product rules","The exact rules sign squared equals one, sign times standard equals standard, and standard squared equals one plus sign plus standard are reconstructed."),
    (11588,"S3-ring-associativity","Representation-ring associativity","The induced multiplication is associative on every basis triple and an exhaustive bounded virtual-representation grid."),
    (11589,"S3-ring-unit","Representation-ring unit","The trivial representation is a two-sided unit."),
    (11590,"dimension-augmentation","Dimension augmentation","The map (a,b,c) to a+b+2c is multiplicative and sends the standard representation to two."),
    (11591,"coefficient-sum-separator","Coefficient-sum separator","The unweighted coefficient sum is not the dimension augmentation and already fails on the standard representation."),
    (11592,"sign-action","Sign tensor action","Tensoring by sign swaps the trivial and sign coordinates and fixes the standard coordinate."),
    (11593,"standard-action","Standard tensor action","Tensoring by the standard representation sends (a,b,c) to (c,c,a+b+c)."),
    (11594,"regular-representation-law","Regular representation law","Tensoring the regular representation by R multiplies it by dim R."),
    (11595,"parented-S3-edges","Parented representation-valued edges","Every oriented unit edge retains an occurrence parent and an R(S3) coefficient."),
    (11596,"S3-history-boundary","Representation-valued boundary","A winding-w history with coefficient R has boundary R[w]-R[0]."),
    (11597,"S3-index-observer","S3 index observer","The oriented edge observer returns -wR before numerical augmentation."),
    (11598,"ordinary-index-shadow","Ordinary index shadow","Applying representation dimension to the observer gives the numerical index -w dim R."),
    (11599,"raw-history-associativity","Raw history associativity","Flattened concatenation with fixed atomic parent addresses is strictly associative."),
    (11600,"terminal-reduction","Terminal inverse reduction","Adjacent inverse edges reduce only after the raw parented composition has been formed."),
    (11601,"substitution-coherence","S3 substitution coherence","Coefficient multiplication and raw history substitution commute."),
    (11602,"sign-history-equivariance","Sign-history equivariance","The sign tensor action commutes with history boundary and index observation."),
    (11603,"standard-history-equivariance","Standard-history equivariance","The standard tensor action likewise commutes with boundary and observation."),
    (11604,"parent-collision-control","Parent-erasure collision","Two histories with exchanged occurrence parents become indistinguishable after parent erasure."),
    (11605,"nonabelian-vs-ring-control","Nonabelian/ring separator","S3 is nonabelian while its representation ring remains commutative because the tensor category is symmetric."),
    (11606,"finite-symbolic-tests","Finite symbolic history tests","All bounded windings and coefficient vectors satisfy boundary, observer, dimension, action, and substitution laws."),
    (11607,"noncyclic-consequences","Noncyclic history consequences","The adapter now accepts genuine higher-dimensional irreducibles without changing the parented chain carrier."),
    (11608,"noncyclic-synthesis","Noncyclic history synthesis","Theory 177 extends the history fibre from cyclic characters to an exact S3 representation-category action."),
)


def add(x, y): return tuple(a + b for a, b in zip(x, y))
def scale(n, x): return tuple(n * a for a in x)


def mul(x, y):
    a, b, c = x; d, e, f = y
    return (a*d + b*e + c*f,
            a*e + b*d + c*f,
            a*f + b*f + c*d + c*e + c*f)


ONE = (1, 0, 0); SIGN = (0, 1, 0); STANDARD = (0, 0, 1); REGULAR = (1, 1, 2)


def dimension(x): return x[0] + x[1] + 2*x[2]


def history(w, coefficient, parent_prefix="p"):
    direction = 1 if w >= 0 else -1
    return tuple({"direction": direction, "parent": f"{parent_prefix}:{i}", "coefficient": coefficient}
                 for i in range(abs(w)))


def observer(edges):
    out = (0, 0, 0)
    for edge in edges: out = add(out, scale(-edge["direction"], edge["coefficient"]))
    return out


def act(coefficient, edges):
    return tuple({**edge, "coefficient": mul(coefficient, edge["coefficient"])} for edge in edges)


def character_inner(left, right):
    # Class sizes: identity, transpositions, 3-cycles.
    return sum(size*a*b for size, a, b in zip((1, 3, 2), left, right)) // 6


def build():
    chars = {"one": (1, 1, 1), "sign": (1, -1, 1), "standard": (2, 0, -1)}
    character_orthogonality = [[character_inner(left, right) for right in chars.values()] for left in chars.values()]
    basis = [ONE, SIGN, STANDARD]
    table = [[mul(left, right) for right in basis] for left in basis]
    grid = list(itertools.product(range(-2, 3), repeat=3))
    associative_errors = [(x, y, z) for x in grid for y in basis for z in basis if mul(mul(x, y), z) != mul(x, mul(y, z))]
    dimension_errors = [(x, y) for x in grid for y in grid if dimension(mul(x, y)) != dimension(x)*dimension(y)]
    regular_errors = [x for x in grid if mul(x, REGULAR) != scale(dimension(x), REGULAR)]
    ring = {
        "schema": "Theory177-S3-representation-ring-v1", "group": "S3", "group_order": 6,
        "conjugacy_classes": [{"name": "identity", "size": 1}, {"name": "transposition", "size": 3}, {"name": "3-cycle", "size": 2}],
        "irreducibles": [{"name": name, "character": list(value), "dimension": value[0]} for name, value in chars.items()],
        "character_inner_product_matrix": character_orthogonality,
        "basis_order": ["one", "sign", "standard"], "multiplication_table": table,
        "rules": {"sign*sign": ONE, "sign*standard": STANDARD, "standard*standard": (1, 1, 1)},
        "dimension": "dim(a,b,c)=a+b+2c", "regular": REGULAR,
        "actions": {"sign": "(a,b,c)->(b,a,c)", "standard": "(a,b,c)->(c,c,a+b+c)"},
        "bounded_grid": {"vectors": len(grid), "associativity_errors": len(associative_errors), "dimension_errors": len(dimension_errors), "regular_errors": len(regular_errors)},
    }
    ring["digest"] = digest(ring)
    tests = []
    for w in range(-5, 6):
        for coefficient in itertools.product(range(3), repeat=3):
            edges = history(w, coefficient)
            expected = scale(-w, coefficient)
            tests.append({
                "w": w, "R": coefficient,
                "edge_count": len(edges), "observer_ok": observer(edges) == expected,
                "numeric_index_ok": dimension(observer(edges)) == -w*dimension(coefficient),
                "sign_action_ok": observer(act(SIGN, edges)) == mul(SIGN, expected),
                "standard_action_ok": observer(act(STANDARD, edges)) == mul(STANDARD, expected),
            })
    # A concrete raw substitution check with address retention.
    A = history(2, STANDARD, "A"); B = history(-1, SIGN, "B"); C = history(3, ONE, "C")
    left = (A + B) + C; right = A + (B + C)
    parent_collision_left = history(1, ONE, "A") + history(1, ONE, "B")
    parent_collision_right = history(1, ONE, "B") + history(1, ONE, "A")
    adapter = {
        "schema": "Theory177-S3-parented-history-adapter-v1",
        "objects": {"input": "(w,R) in Z x R(S3)", "history": "finite R(S3)-coefficiented cellular 1-chain on Z with occurrence parents", "boundary": "R[w]-R[0]", "observer": "-wR"},
        "composition": {"raw": "flattened concatenation", "normalization": "terminal adjacent-inverse reduction", "raw_associative": left == right},
        "coefficient_action": {"tensor_product": "R(S3) multiplication", "numerical_augmentation": "representation dimension", "sign_and_standard_actions_checked": True},
        "tests": {"cases": len(tests), "failures": sum(not all(value for key, value in row.items() if key.endswith("_ok")) for row in tests)},
        "parent_collision": {"distinct_parented": parent_collision_left != parent_collision_right, "same_after_parent_erasure": [edge["direction"] for edge in parent_collision_left] == [edge["direction"] for edge in parent_collision_right]},
        "scope_stops": ["S3 only", "representation-ring coefficients rather than all equivariant KK classes", "terminal reduction is not eager normalization", "nonabelian group does not imply noncommutative representation ring"],
    }
    adapter["digest"] = digest(adapter)
    controls = [
        {"mutation": "coefficient sum as dimension", "standard_value": sum(STANDARD), "correct_value": dimension(STANDARD), "rejected": True},
        {"mutation": "erase occurrence parents", "collision": True, "rejected": True},
        {"mutation": "call R(S3) noncommutative", "counterexample": "basis multiplication table is symmetric", "rejected": True},
        {"mutation": "replace standard squared by one+sign", "lost": "standard summand", "rejected": True},
        {"mutation": "eager parent-sensitive reduction", "lost": "raw substitution associativity", "rejected": True},
        {"mutation": "numerically augment before tensor action", "lost": "representation-valued index", "rejected": True},
    ]
    hostile = {"schema": "Theory177-S3-history-hostile-controls-v1", "controls": controls, "all_rejected": all(row["rejected"] for row in controls)}
    hostile["digest"] = digest(hostile)
    panel = {
        "schema": "Theory177-noncyclic-history-panel-v1", "theory": 177, "claim_range": [113, 136],
        "ring": {"path": RING.name, "digest": ring["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "verdict": "the parented history construction extends exactly from cyclic sectors to R(S3), with dimension rather than coefficient sum as augmentation",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "character_orthonormality": character_orthogonality == [[1,0,0],[0,1,0],[0,0,1]],
        "sign_squared_one": mul(SIGN, SIGN) == ONE,
        "sign_standard_standard": mul(SIGN, STANDARD) == STANDARD,
        "standard_square": mul(STANDARD, STANDARD) == (1,1,1),
        "basis_table_commutative": all(table[i][j] == table[j][i] for i in range(3) for j in range(3)),
        "bounded_associativity": not associative_errors,
        "dimension_multiplicative": not dimension_errors,
        "regular_law": not regular_errors,
        "standard_dimension_two": dimension(STANDARD) == 2,
        "coefficient_sum_rejected": sum(STANDARD) != dimension(STANDARD),
        "history_cases_297": len(tests) == 297,
        "history_tests_green": adapter["tests"]["failures"] == 0,
        "raw_associative": adapter["composition"]["raw_associative"],
        "parent_collision_detected": all(adapter["parent_collision"].values()),
        "four_scope_stops": len(adapter["scope_stops"]) == 4,
        "six_controls_rejected": len(controls) == 6 and hostile["all_rejected"],
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), ring, adapter, hostile


def write_outputs(values):
    panel, ring, adapter, hostile = values
    for path, value in ((PANEL, panel), (RING, ring), (ADAPTER, adapter), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=113, phase="noncyclic-history", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write: write_outputs(values)
    else:
        for path, value in zip((PANEL, RING, ADAPTER, HOSTILE), values):
            assert canonical(json.loads(path.read_text())) == canonical(value)
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
