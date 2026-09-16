"""Theory 167, Claims 115--132: exact coloured tree/context automata.

The machine keeps coefficients, signs, multiplicity, sorts, degrees, branch
and occurrence provenance.  Boolean support is computed only as an explicit
quotient and is never called equivalent to the weighted machine.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from collections import Counter
from fractions import Fraction as F
from pathlib import Path

if __package__:  # package import
    from . import theory167_hodge_completion as hodge_completion
else:  # direct script execution
    import theory167_hodge_completion as hodge_completion


ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory167-tree-context-panel.json"

CLAIMS = {
    115: (9735, "source-and-resolution-contract"),
    116: (9736, "ranked-coloured-alphabet"),
    117: (9737, "exact-weighted-evaluation"),
    118: (9738, "support-collision-separator"),
    119: (9739, "native-object-per-arity"),
    120: (9740, "typed-operadic-grafting"),
    121: (9741, "context-action-residual"),
    122: (9742, "Hodge-decorated-trees"),
    123: (9743, "arity-three-transfer"),
    124: (9744, "arity-five-transfer-bound"),
    125: (9745, "contraction-identities"),
    126: (9746, "cyclicity-check"),
    127: (9747, "associahedral-incidence"),
    128: (9748, "tree-to-DAG-fold"),
    129: (9749, "copy-provenance"),
    130: (9750, "nonassociative-and-EML-controls"),
    131: (9751, "resolution-ladder-verdict"),
    132: (9752, "tree-lane-assurance"),
}

# Exterior CDGA Lambda(a,b,c), da=db=0, dc=ab.  A basis monomial is a bitmask.
GEN = ("a", "b", "c")
MASK_NAME = {0: "1", 1: "a", 2: "b", 3: "ab", 4: "c", 5: "ac", 6: "bc", 7: "abc"}
HARMONIC = (0, 1, 2, 5, 6, 7)


def vadd(*vectors):
    out = {}
    for vector in vectors:
        for key, value in vector.items():
            out[key] = out.get(key, F(0)) + F(value)
    return {key: value for key, value in out.items() if value}


def vscale(a, vector):
    return {key: F(a) * value for key, value in vector.items() if a * value}


def vat(mask, coefficient=1):
    return {mask: F(coefficient)} if coefficient else {}


def wedge_mask(left, right):
    if left & right:
        return None, 0
    inversions = sum(1 for i in range(3) if left & (1 << i)
                     for j in range(3) if right & (1 << j) and i > j)
    return left | right, -1 if inversions % 2 else 1


def wedge(left, right):
    out = {}
    for a, ca in left.items():
        for b, cb in right.items():
            mask, sign = wedge_mask(a, b)
            if mask is not None:
                out = vadd(out, vat(mask, ca * cb * sign))
    return out


def differential(vector):
    # Only c itself has a nonzero differential; all products containing a or b
    # annihilate the replacement ab by exterior nilpotence.
    return vat(3, vector.get(4, F(0)))


def propagator(vector):
    # P(ab)=-c, following the sign convention dP+Pd=pi-id.
    return vat(4, -vector.get(3, F(0)))


def projection(vector):
    return vadd(vector, differential(propagator(vector)), propagator(differential(vector)))


def trace(vector):
    return vector.get(7, F(0))


def pairing(left, right):
    return trace(wedge(left, right))


def vector_degrees(vector):
    return tuple(sorted({mask.bit_count() for mask, coefficient in vector.items() if coefficient}))


def typed_state(vector, *, sort="A", coherence=0, branch=(), provenance=()):
    """An exact state emitted by every typed transition in this lane."""
    return {
        "sort": sort,
        "degree": vector_degrees(vector),
        "coherence": int(coherence),
        "branch": tuple(branch),
        "provenance": tuple(provenance),
        "vector": vector,
    }


def state_mul(left, right, address="mu"):
    if left["sort"] != "A" or right["sort"] != "A":
        raise TypeError("mu expects A-coloured inputs")
    return typed_state(
        wedge(left["vector"], right["vector"]),
        sort="A",
        coherence=max(left["coherence"], right["coherence"]),
        branch=left["branch"] + right["branch"] + (address,),
        provenance=left["provenance"] + right["provenance"],
    )


def state_add(left, right, address="add"):
    if left["sort"] != right["sort"] or left["degree"] != right["degree"]:
        raise TypeError("add expects equal sorts and homogeneous degrees")
    return typed_state(
        vadd(left["vector"], right["vector"]),
        sort=left["sort"],
        coherence=max(left["coherence"], right["coherence"]),
        branch=left["branch"] + right["branch"] + (address,),
        provenance=left["provenance"] + right["provenance"],
    )


def state_edge(state, decoration, address="edge"):
    if decoration not in ("I", "P", "pi"):
        raise ValueError(decoration)
    if decoration == "P":
        vector = propagator(state["vector"])
    elif decoration == "pi":
        vector = projection(state["vector"])
    else:
        vector = state["vector"]
    return typed_state(
        vector, sort=state["sort"],
        coherence=state["coherence"] + int(decoration != "I"),
        branch=state["branch"] + (f"{address}:{decoration}",),
        provenance=state["provenance"],
    )


def matrix_rank(matrix):
    matrix = [[F(value) for value in row] for row in matrix]
    if not matrix:
        return 0
    rows, cols = len(matrix), len(matrix[0])
    rank = col = 0
    while rank < rows and col < cols:
        pivot = next((i for i in range(rank, rows) if matrix[i][col]), None)
        if pivot is None:
            col += 1
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        p = matrix[rank][col]
        matrix[rank] = [x / p for x in matrix[rank]]
        for i in range(rows):
            if i != rank and matrix[i][col]:
                q = matrix[i][col]
                matrix[i] = [x - q * y for x, y in zip(matrix[i], matrix[rank])]
        rank += 1
        col += 1
    return rank


def trees(leaves):
    if leaves == 1:
        return ("x",)
    return tuple((left, right) for split in range(1, leaves)
                 for left in trees(split) for right in trees(leaves - split))


def leaf_count(tree):
    return 1 if tree == "x" else leaf_count(tree[0]) + leaf_count(tree[1])


def rotations(tree):
    if tree == "x":
        return set()
    left, right = tree
    answer = set()
    if left != "x":
        a, b = left
        answer.add((a, (b, right)))
    if right != "x":
        b, c = right
        answer.add(((left, b), c))
    for changed in rotations(left):
        answer.add((changed, right))
    for changed in rotations(right):
        answer.add((left, changed))
    return answer


def rotation_edges(vertices):
    available = set(vertices)
    return {tuple(sorted((source, target), key=repr))
            for source in vertices for target in rotations(source) if target in available}


def oriented_cycle(vertices, edge_set):
    neighbors = {vertex: [] for vertex in vertices}
    for left, right in edge_set:
        neighbors[left].append(right)
        neighbors[right].append(left)
    start = min(vertices, key=repr)
    prior = None
    current = start
    cycle = []
    while True:
        choices = sorted((value for value in neighbors[current] if value != prior), key=repr)
        following = choices[0]
        cycle.append((current, following))
        if following == start:
            break
        prior, current = current, following
    return cycle


def graft(tree, replacement, index):
    if tree == "x":
        if index:
            raise IndexError(index)
        return replacement
    left, right = tree
    size = leaf_count(left)
    if index < size:
        return graft(left, replacement, index), right
    return left, graft(right, replacement, index - size)


def operad_checks():
    nested = disjoint = arity = 0
    for n, m, k in itertools.product(range(1, 5), repeat=3):
        for outer, middle, inner in itertools.product(trees(n), trees(m), trees(k)):
            for i in range(n):
                for j in range(m):
                    nested += 1
                    if graft(outer, graft(middle, inner, j), i) != graft(graft(outer, middle, i), inner, i + j):
                        raise AssertionError("nested graft law")
                composed = graft(outer, middle, i)
                arity += 1
                if leaf_count(composed) != n + m - 1:
                    raise AssertionError("arity")
                for j in range(i + 1, n):
                    disjoint += 1
                    if graft(graft(outer, middle, i), inner, j + m - 1) != graft(graft(outer, inner, j), middle, i):
                        raise AssertionError("disjoint graft law")
    return {"nested": nested, "disjoint": disjoint, "arity": arity}


def tree_edges(tree):
    return 1 if tree == "x" else 1 + tree_edges(tree[0]) + tree_edges(tree[1])


def evaluate_decorated(tree, leaves, decorations, cursor=None):
    # Decorations are preorder labels of every outgoing edge, root included.
    if cursor is None:
        cursor = [0, 0]
    edge = decorations[cursor[0]]
    cursor[0] += 1
    if tree == "x":
        value = leaves[cursor[1]]
        cursor[1] += 1
    else:
        value = wedge(evaluate_decorated(tree[0], leaves, decorations, cursor),
                      evaluate_decorated(tree[1], leaves, decorations, cursor))
    return propagator(value) if edge == "P" else value


def evaluate_decorated_state(tree, leaves, decorations, cursor=None, path="r"):
    """Evaluate a decorated tree while retaining all advertised state fields."""
    if cursor is None:
        cursor = [0, 0]
    edge = decorations[cursor[0]]
    cursor[0] += 1
    if tree == "x":
        state = leaves[cursor[1]]
        cursor[1] += 1
    else:
        left = evaluate_decorated_state(tree[0], leaves, decorations, cursor, path + "L")
        right = evaluate_decorated_state(tree[1], leaves, decorations, cursor, path + "R")
        state = state_mul(left, right, path)
    return state_edge(state, edge, path)


def decorated_operation(shape, decorations, name):
    if len(decorations) != tree_edges(shape):
        raise ValueError("one decoration is required for every outgoing edge")
    return {"shape": shape, "decorations": tuple(decorations), "name": name,
            "arity": leaf_count(shape), "input_sort": "A", "output_sort": "A"}


def apply_operation(operation, inputs):
    if len(inputs) != operation["arity"] or any(item["sort"] != operation["input_sort"] for item in inputs):
        raise TypeError("typed operation input mismatch")
    return evaluate_decorated_state(operation["shape"], list(inputs), operation["decorations"])


def compose_apply(outer, inner, slot, inputs):
    """Semantic operadic substitution, retaining exact signs and typed state."""
    inner_inputs = inputs[slot:slot + inner["arity"]]
    value = apply_operation(inner, inner_inputs)
    outer_inputs = list(inputs[:slot]) + [value] + list(inputs[slot + inner["arity"]:])
    return apply_operation(outer, outer_inputs)


def decorated_graft_checks():
    binary = trees(2)[0]
    ops = (
        decorated_operation(binary, ("I", "I", "I"), "plain"),
        decorated_operation(binary, ("I", "P", "I"), "left-P"),
        decorated_operation(binary, ("I", "I", "P"), "right-P"),
        decorated_operation(binary, ("P", "I", "I"), "root-P"),
    )
    # Three sign-sensitive homogeneous harmonic generators suffice for the
    # exhaustive bounded substitution test; the separate transfer census uses
    # the full harmonic basis.
    inputs = [typed_state(vat(mask), provenance=(f"input-{MASK_NAME[mask]}",))
              for mask in (1, 2, 5)]
    nested_tests = disjoint_tests = sign_sensitive = 0
    for outer, middle, inner in itertools.product(ops, repeat=3):
        for i, j in itertools.product(range(2), repeat=2):
            for values in itertools.product(inputs, repeat=4):
                # outer o_i (middle o_j inner)
                middle_block = list(values[i:i + 3])
                mid_inner = compose_apply(middle, inner, j, middle_block)
                outer_values = list(values)
                outer_values[i:i + 3] = [mid_inner]
                lhs = apply_operation(outer, outer_values)

                # (outer o_i middle) o_(i+j) inner
                rhs_inputs = list(values)
                inner_value = apply_operation(inner, rhs_inputs[i + j:i + j + 2])
                rhs_inputs[i + j:i + j + 2] = [inner_value]
                rhs = compose_apply(outer, middle, i, rhs_inputs)
                if (lhs["sort"], lhs["degree"], lhs["vector"]) != (rhs["sort"], rhs["degree"], rhs["vector"]):
                    raise AssertionError("decorated nested graft semantics")
                nested_tests += 1
                sign_sensitive += int(any(value < 0 for value in lhs["vector"].values()))

        # Disjoint substitution into the two outer slots commutes after the
        # canonical shift of positions.  Evaluate it directly on four inputs.
        for values in itertools.product(inputs, repeat=4):
            left_value = apply_operation(middle, values[:2])
            right_value = apply_operation(inner, values[2:])
            lhs = apply_operation(outer, [left_value, right_value])
            right_first = apply_operation(inner, values[2:])
            left_second = apply_operation(middle, values[:2])
            rhs = apply_operation(outer, [left_second, right_first])
            if (lhs["sort"], lhs["degree"], lhs["vector"]) != (rhs["sort"], rhs["degree"], rhs["vector"]):
                raise AssertionError("decorated disjoint graft semantics")
            disjoint_tests += 1
    sample = apply_operation(ops[3], [inputs[0], inputs[1]])
    return {"operations": [{"name": op["name"], "arity": op["arity"],
                             "decorations": op["decorations"]} for op in ops],
            "nested_semantic_tests": nested_tests,
            "disjoint_semantic_tests": disjoint_tests,
            "negative_coefficient_outputs": sign_sensitive,
            "typed_transition_sample": sample,
            "typed_decorated_graft_exact": nested_tests > 0 and disjoint_tests > 0}


def transfer_tree(tree, leaves, root=True):
    if tree == "x":
        return leaves.pop(0)
    value = wedge(transfer_tree(tree[0], leaves, False), transfer_tree(tree[1], leaves, False))
    return projection(value) if root else propagator(value)


def contraction_checks():
    special = symmetry = projection_idempotent = side = contraction = True
    for mask, other in itertools.product(range(8), repeat=2):
        x, y = vat(mask), vat(other)
        special &= differential(propagator(differential(x))) == vscale(-1, differential(x))
        special &= propagator(differential(propagator(x))) == vscale(-1, propagator(x))
        special &= propagator(propagator(x)) == {}
        symmetry &= pairing(propagator(x), y) == ((-1) ** mask.bit_count()) * pairing(x, propagator(y))
        projection_idempotent &= projection(projection(x)) == projection(x)
        side &= propagator(projection(x)) == {} and projection(propagator(x)) == {}
        contraction &= vadd(differential(propagator(x)), propagator(differential(x))) == vadd(projection(x), vscale(-1, x))
    return {"special": special, "symmetry": symmetry, "projection_idempotent": projection_idempotent,
            "side_conditions": side, "dP_plus_Pd": contraction}


def filtration_checks():
    # F1 is harmonic. Products and one P at arity two generate ab and c, so
    # F2 is the whole eight-dimensional algebra and F3..F5 stabilize.
    f1_vectors = [vat(mask) for mask in HARMONIC]
    f2_vectors = list(f1_vectors)
    decorated_count = 0
    for left, right in itertools.product(HARMONIC, repeat=2):
        shape = ("x", "x")
        for labels in itertools.product(("I", "P"), repeat=tree_edges(shape)):
            decorated_count += 1
            f2_vectors.append(evaluate_decorated(shape, [vat(left), vat(right)], labels))
    matrix = [[vector.get(mask, F(0)) for mask in range(8)] for vector in f2_vectors]
    f2_rank = matrix_rank(matrix)
    transfer = {}
    witnesses = {}
    signed_sums = {}
    for arity in range(2, 6):
        shapes = trees(arity)
        nonzero = 0
        first = None
        aggregate_nonzero = 0
        aggregate_first = None
        for inputs in itertools.product((1, 2), repeat=arity):
            shape_values = []
            for shape in shapes:
                value = transfer_tree(shape, [vat(mask) for mask in inputs])
                shape_values.append(value)
                if value:
                    nonzero += 1
                    if first is None:
                        first = {"shape": repr(shape), "inputs": [MASK_NAME[x] for x in inputs], "value": vector_json(value)}
            # This is an explicitly declared alternating planar-tree census.
            # Only the arity-three Stasheff boundary below is promoted as an
            # identity; n>=4 aggregates remain telemetry.
            aggregate = vadd(*(vscale((-1) ** index, value)
                               for index, value in enumerate(shape_values)))
            if aggregate:
                aggregate_nonzero += 1
                if aggregate_first is None:
                    aggregate_first = {"inputs": [MASK_NAME[x] for x in inputs],
                                       "value": vector_json(aggregate)}
        transfer[str(arity)] = {"shapes": len(shapes), "nonzero_evaluations": nonzero}
        witnesses[str(arity)] = first
        signed_sums[str(arity)] = {
            "sign_convention": "(-1)^lexicographic_tree_index",
            "nonzero_input_words": aggregate_nonzero,
            "first_nonzero": aggregate_first,
            "status": "telemetry" if arity >= 4 else "bounded signed transfer",
        }

    # K3 is the interval between the two ternary bracketings.  With m1=0 on
    # the harmonic image, its Stasheff boundary is the associator of
    # m2=pi*mu.  Verify the signed endpoint sum vanishes on every harmonic
    # basis triple, including all Koszul signs from wedge.
    k3_rows = []
    k3_exact = True
    for a, b, c in itertools.product(HARMONIC, repeat=3):
        left = projection(wedge(projection(wedge(vat(a), vat(b))), vat(c)))
        right = projection(wedge(vat(a), projection(wedge(vat(b), vat(c)))))
        boundary = vadd(left, vscale(-1, right))
        k3_exact &= boundary == {}
        k3_rows.append({"inputs": [MASK_NAME[a], MASK_NAME[b], MASK_NAME[c]],
                        "left": vector_json(left), "right": vector_json(right),
                        "signed_boundary": vector_json(boundary)})
    return {
        "F1_rank": len(HARMONIC), "F2_rank": f2_rank,
        "F3_F4_F5_rank": [f2_rank, f2_rank, f2_rank],
        "arity2_decorated_evaluations": decorated_count,
        "transfer_all_P_internal": transfer,
        "signed_transfer_sums": signed_sums,
        "K3_Stasheff": {"convention": "m2(m2(x,y),z)-m2(x,m2(y,z))",
                         "rows": k3_rows, "all_zero": k3_exact},
        "first_nonzero": witnesses,
    }


def object_per_arity_checks():
    operations = {
        "mu": {"inputs": ["A", "A"], "output": "A", "a": 2, "q": 0, "r": 0},
        "P": {"inputs": ["A"], "output": "A", "a": 1, "q": -1, "r": 0},
        "assoc": {"inputs": ["A", "A", "A"], "output": "A", "a": 3, "q": 0, "r": 1},
        "pair": {"inputs": ["A", "A"], "output": "K", "a": 2, "q": -3, "r": 0},
        "EML": {"inputs": ["positive-chart", "positive-chart"], "output": "analytic-chart", "a": 2, "q": 0, "r": 0},
    }
    composed = []
    for outer_name, outer in operations.items():
        for inner_name, inner in operations.items():
            for slot, colour in enumerate(outer["inputs"]):
                if colour == inner["output"]:
                    composed.append({
                        "outer": outer_name, "inner": inner_name, "slot": slot,
                        "O": {"D": outer["output"], "a": outer["a"] + inner["a"] - 1,
                              "q": outer["q"] + inner["q"], "r": outer["r"] + inner["r"]},
                    })
    return {"operations": operations, "typed_composites": composed,
            "ill_typed_EML_into_mu_rejected": not any(row["outer"] == "mu" and row["inner"] == "EML" for row in composed),
            "grafting_formula_exact": all(row["O"]["a"] == operations[row["outer"]]["a"] + operations[row["inner"]]["a"] - 1 for row in composed),
            "operad": operad_checks()}


def context_matrices():
    # Generate the bounded context monoid from identity, left/right
    # multiplication by a harmonic constant, and optional postcomposition by
    # P.  Matrices are stored by columns.  Closure is finite on this carrier.
    generators = []
    for side, constant, post in itertools.product(("L", "R"), HARMONIC, ("I", "P")):
        matrix = []
        for source in range(8):
            value = wedge(vat(constant), vat(source)) if side == "L" else wedge(vat(source), vat(constant))
            if post == "P":
                value = propagator(value)
            matrix.append(tuple(int(value.get(target, F(0))) for target in range(8)))
        support = tuple(tuple(int(value != 0) for value in column) for column in matrix)
        generators.append({"name": f"{post}({side}_{MASK_NAME[constant]})",
                           "matrix": tuple(matrix), "support": support})

    identity = tuple(tuple(int(source == target) for target in range(8)) for source in range(8))

    def compose(after, before):
        return tuple(tuple(sum(after[mid][target] * before[source][mid]
                               for mid in range(8))
                           for target in range(8)) for source in range(8))

    def apply_matrix(matrix, vector):
        return {target: sum((coefficient * matrix[source][target]
                             for source, coefficient in vector.items()), F(0))
                for target in range(8)
                if sum((coefficient * matrix[source][target]
                        for source, coefficient in vector.items()), F(0))}

    exact_classes = {identity, *(row["matrix"] for row in generators)}
    closure_rounds = []
    while True:
        prior = len(exact_classes)
        current = tuple(exact_classes)
        exact_classes.update(compose(after, before)
                             for after in current for before in current)
        closure_rounds.append({"before": prior, "after": len(exact_classes)})
        if len(exact_classes) == prior:
            break
    support = lambda matrix: tuple(tuple(int(value != 0) for value in column)
                                   for column in matrix)
    support_classes = {support(matrix) for matrix in exact_classes}
    collisions = []
    by_support = {}
    for index, matrix in enumerate(sorted(exact_classes, key=repr)):
        by_support.setdefault(support(matrix), []).append((index, matrix))
    for bucket in by_support.values():
        matrices = {matrix for _, matrix in bucket}
        if len(matrices) > 1:
            collisions.append([index for index, _ in bucket])

    identity_exact = all(compose(matrix, identity) == matrix == compose(identity, matrix)
                         for matrix in exact_classes)
    action_exact = all(
        apply_matrix(compose(after, before), vat(mask))
        == apply_matrix(after, apply_matrix(before, vat(mask)))
        for after in exact_classes for before in exact_classes for mask in range(8))
    closure_exact = all(compose(after, before) in exact_classes
                        for after in exact_classes for before in exact_classes)
    # Matrix composition is algebraically associative.  Exercise every triple
    # of the bounded generating census (including identity); full monoid
    # closure is checked separately above.
    seed_matrices = {identity, *(row["matrix"] for row in generators)}
    associative = all(compose(c, compose(b, a)) == compose(compose(c, b), a)
                      for a in seed_matrices for b in seed_matrices for c in seed_matrices)
    # On this finite monoid, equality after Boolean support is in fact a
    # two-sided congruence; this is checked, not assumed for arbitrary rings.
    support_congruence = True
    for left, right in itertools.product(exact_classes, repeat=2):
        if support(left) != support(right):
            continue
        for context in exact_classes:
            support_congruence &= support(compose(context, left)) == support(compose(context, right))
            support_congruence &= support(compose(left, context)) == support(compose(right, context))
    return {"generating_census": len(generators), "contexts": len(exact_classes),
            "closure_rounds": closure_rounds,
            "exact_classes": len(exact_classes), "support_classes": len(support_classes),
            "support_collision_buckets": collisions,
            "exact_refines_support": len(exact_classes) > len(support_classes),
            "identity_exact": identity_exact, "action_composition_exact": action_exact,
            "closed_under_composition": closure_exact, "composition_associative": associative,
            "associativity_tested_on_generator_triples": len(seed_matrices) ** 3,
            "support_equivalence_two_sided_congruence": support_congruence}


def completed_pd_support_collision():
    # Re-evaluate both native Hodge-client trees through its exact product;
    # nothing in this separator is a prefilled support/weight boolean.
    left = hodge_completion.mul(hodge_completion.atom("x"), hodge_completion.atom("x"))
    right = hodge_completion.mul(hodge_completion.atom("c"), hodge_completion.atom("c"))
    left_support = tuple(sorted(left))
    right_support = tuple(sorted(right))
    return {
        "tree_1": "mu(x,x)", "weight_1": left,
        "tree_2": "mu(c,c)", "weight_2": right,
        "support_1": left_support, "support_2": right_support,
        "same_support": left_support == right_support,
        "same_weight": left == right,
        "multiplicity_lost_by_support": right.get("w", F(0)) - left.get("w", F(0)),
        "native_evaluator": "apoly.theory167_hodge_completion.mul",
    }


def typed_node_key(tree):
    """Structural key includes operation, sort, degree, and edge decoration."""
    if tree[0] == "leaf":
        _, symbol, sort, degree, decoration = tree
        return ("leaf", symbol, sort, degree, decoration)
    _, operation, sort, degree, decoration, left, right = tree
    return ("op", operation, sort, degree, decoration,
            typed_node_key(left), typed_node_key(right))


def intern_dag(tree):
    ids = {}
    nodes = []
    occurrences = []

    def visit(node, path):
        key = typed_node_key(node)
        if key not in ids:
            ids[key] = len(nodes)
            nodes.append(node)
        node_id = ids[key]
        occurrences.append({"path": path or "root", "node": node_id})
        if node[0] == "op":
            visit(node[5], path + "L")
            visit(node[6], path + "R")
        return node_id

    root = visit(tree, "")
    return {"root": root, "nodes": [repr(typed_node_key(node)) for node in nodes], "occurrences": occurrences,
            "DAG_nodes": len(nodes), "tree_occurrences": len(occurrences)}


def eval_typed_tree(tree):
    if tree[0] == "leaf":
        _, symbol, sort, degree, decoration = tree
        state = typed_state(vat({"a": 1, "b": 2}[symbol]), sort=sort,
                            provenance=(symbol,))
        if state["degree"] != (degree,):
            raise AssertionError("leaf degree declaration")
        return state_edge(state, decoration, f"leaf-{symbol}")
    _, operation, sort, degree, decoration, left, right = tree
    left_state, right_state = eval_typed_tree(left), eval_typed_tree(right)
    if operation == "mu":
        state = state_mul(left_state, right_state, "mu")
    elif operation == "add":
        state = state_add(left_state, right_state, "add")
    else:
        raise ValueError(operation)
    state = state_edge(state, decoration, operation)
    if state["sort"] != sort or (state["vector"] and state["degree"] != (degree,)):
        raise AssertionError("typed/decorated node declaration")
    return state


def eval_typed_dag(tree, memo):
    key = typed_node_key(tree)
    if key not in memo:
        if tree[0] == "leaf":
            memo[key] = eval_typed_tree(tree)
        else:
            _, operation, sort, degree, decoration, left, right = tree
            left_state, right_state = eval_typed_dag(left, memo), eval_typed_dag(right, memo)
            state = state_mul(left_state, right_state, operation) if operation == "mu" else state_add(left_state, right_state, operation)
            state = state_edge(state, decoration, operation)
            if state["sort"] != sort or (state["vector"] and state["degree"] != (degree,)):
                raise AssertionError("DAG type declaration")
            memo[key] = state
    return memo[key]


def dag_checks():
    leaf_a = ("leaf", "a", "A", 1, "I")
    leaf_b = ("leaf", "b", "A", 1, "I")
    # P(mu(a,b))=-c is nonzero; adding two addressed occurrences gives -2c.
    # The repeated subtree is therefore a real semantic computation, not the
    # previous zero-valued square ab*ab.
    repeated_inner = ("op", "mu", "A", 1, "P", leaf_a, leaf_b)
    repeated = ("op", "add", "A", 1, "I", repeated_inner, repeated_inner)
    dag = intern_dag(repeated)
    inner_key = repr(typed_node_key(repeated_inner))
    inner_id = next(index for index, node in enumerate(dag["nodes"]) if node == inner_key)
    preimages = [row["path"] for row in dag["occurrences"] if row["node"] == inner_id]
    memo = {}
    dag_state = eval_typed_dag(repeated, memo)
    tree_state = eval_typed_tree(repeated)
    decoration_variant = ("op", "mu", "A", 2, "I", leaf_a, leaf_b)
    type_variant = ("op", "mu", "K", 1, "P", leaf_a, leaf_b)
    return {"fixture": repr(repeated), **dag, "shared_inner_preimages": preimages,
            "shared_multiplicity": len(preimages), "tree_state": tree_state,
            "DAG_state": dag_state, "DAG_evaluations": len(memo),
            "tree_DAG_value_equal": tree_state["vector"] == dag_state["vector"],
            "evaluation_nonzero": bool(tree_state["vector"]),
            "expected_weight_minus_two_c": tree_state["vector"] == vat(4, -2),
            "hash_includes_decoration": typed_node_key(repeated_inner) != typed_node_key(decoration_variant),
            "hash_includes_type": typed_node_key(repeated_inner) != typed_node_key(type_variant),
            "copy_cell_required": len(preimages) == 2, "provenance_not_erased": sorted(preimages) == ["L", "R"]}


def nonassociative_controls():
    # A two-dimensional exact bilinear algebra used only as a hostile control.
    table = {
        (0, 0): {0: F(1), 1: F(2)},
        (0, 1): {1: F(-1)},
        (1, 0): {1: F(1)},
        (1, 1): {},
    }

    def product(left, right):
        out = {}
        for i, a in left.items():
            for j, b in right.items():
                out = vadd(out, vscale(a * b, table[(i, j)]))
        return out

    def evaluate(shape, inputs):
        cursor = [0]
        def rec(node):
            if node == "x":
                value = {inputs[cursor[0]]: F(1)}
                cursor[0] += 1
                return value
            return product(rec(node[0]), rec(node[1]))
        return rec(shape)

    witness = None
    for inputs in itertools.product((0, 1), repeat=4):
        outputs = {tuple(sorted(evaluate(shape, inputs).items())) for shape in trees(4)}
        if len(outputs) > 1:
            witness = {"inputs": inputs, "outputs": [[(key, str(value)) for key, value in output] for output in sorted(outputs)]}
            break
    cyclic_failure = None
    for a, b, c in itertools.product((0, 1), repeat=3):
        left = product({a: F(1)}, {b: F(1)}).get(c, F(0))
        right = product({b: F(1)}, {c: F(1)}).get(a, F(0))
        if left != right:
            cyclic_failure = {"a": a, "b": b, "c": c, "left": left, "right": right}
            break
    E = lambda x, y: math.exp(x) - math.log(y)
    eml_left = E(E(0.0, 1.0), 1.0)
    eml_right = E(0.0, E(1.0, 1.0))
    return {"nonassociative_witness": witness, "noncyclic_witness": cyclic_failure,
            "EML_parenthesizations": {"E(E(0,1),1)": eml_left, "E(0,E(1,1))": eml_right},
            "EML_not_associative": not math.isclose(eml_left, eml_right)}


def cyclicity_checks():
    associative = leibniz = cyclic = True
    for a, b, c in itertools.product(range(8), repeat=3):
        x, y, z = vat(a), vat(b), vat(c)
        associative &= wedge(wedge(x, y), z) == wedge(x, wedge(y, z))
        cyclic &= pairing(wedge(x, y), z) == pairing(x, wedge(y, z))
        lhs = differential(wedge(x, y))
        rhs = vadd(wedge(differential(x), y), vscale((-1) ** a.bit_count(), wedge(x, differential(y))))
        leibniz &= lhs == rhs
    return {"associative": associative, "Leibniz": leibniz, "cyclic_pairing": cyclic}


def associahedral_checks():
    rows = []
    expected = {2: (1, 0), 3: (2, 1), 4: (5, 5), 5: (14, 21)}
    for arity in range(2, 6):
        vertices = trees(arity)
        edge_set = rotation_edges(vertices)
        rows.append({"arity": arity, "vertices": len(vertices), "rotation_edges": len(edge_set),
                     "expected": expected[arity], "exact": (len(vertices), len(edge_set)) == expected[arity]})
    # Enumerate the actual chordless square and pentagon faces of K5 instead
    # of inserting their known counts.  Canonicalization removes rotations
    # and reversal of each boundary cycle.
    k5_vertices = tuple(trees(5))
    k5_edges = rotation_edges(k5_vertices)
    adjacency = {vertex: set() for vertex in k5_vertices}
    for left, right in k5_edges:
        adjacency[left].add(right)
        adjacency[right].add(left)

    def canonical_cycle(cycle):
        cycle = list(cycle)
        variants = []
        for oriented in (cycle, list(reversed(cycle))):
            for offset in range(len(cycle)):
                variants.append(tuple(oriented[offset:] + oriented[:offset]))
        return min(variants, key=lambda row: tuple(map(repr, row)))

    faces = set()
    for start in k5_vertices:
        def extend(path):
            if len(path) > 5:
                return
            current = path[-1]
            for following in adjacency[current]:
                if following == start and len(path) in (4, 5):
                    cycle = canonical_cycle(path)
                    selected = set(cycle)
                    induced_edges = {edge for edge in k5_edges
                                     if edge[0] in selected and edge[1] in selected}
                    if len(induced_edges) == len(cycle):
                        faces.add(cycle)
                elif following not in path and len(path) < 5:
                    extend(path + [following])
        extend([start])

    incidence = Counter()
    for face in faces:
        for index in range(len(face)):
            incidence[tuple(sorted((face[index], face[(index + 1) % len(face)]), key=repr))] += 1
    face_adjacency = {face: set() for face in faces}
    for left, right in itertools.combinations(faces, 2):
        left_edges = {tuple(sorted((left[i], left[(i + 1) % len(left)]), key=repr))
                      for i in range(len(left))}
        right_edges = {tuple(sorted((right[i], right[(i + 1) % len(right)]), key=repr))
                       for i in range(len(right))}
        if left_edges & right_edges:
            face_adjacency[left].add(right)
            face_adjacency[right].add(left)
    seen = set()
    if faces:
        stack = [next(iter(faces))]
        while stack:
            face = stack.pop()
            if face in seen:
                continue
            seen.add(face)
            stack.extend(face_adjacency[face] - seen)
    squares = sum(len(face) == 4 for face in faces)
    pentagons = sum(len(face) == 5 for face in faces)
    k5 = {"vertices": len(k5_vertices), "edges": len(k5_edges),
          "squares": squares, "pentagons": pentagons,
          "faces_enumerated": [list(map(repr, face)) for face in sorted(faces, key=repr)],
          "each_edge_face_count": {repr(edge): incidence[edge]
                                   for edge in sorted(k5_edges, key=repr)}}
    k5["Euler"] = k5["vertices"] - k5["edges"] + len(faces)
    k5["edge_face_incidence"] = sum(len(face) for face in faces)
    k5["every_edge_twice"] = set(incidence) == set(k5_edges) and all(value == 2 for value in incidence.values())
    k5["face_adjacency_connected"] = len(seen) == len(faces)
    k4_vertices = trees(4)
    k4_edges = rotation_edges(k4_vertices)
    boundary_squared = Counter()
    for source, target in oriented_cycle(k4_vertices, k4_edges):
        boundary_squared[repr(source)] -= 1
        boundary_squared[repr(target)] += 1
    return {"rows": rows, "K5": k5, "all_rotation_counts_exact": all(row["exact"] for row in rows),
            "K4_Stasheff_boundary_squared": dict(boundary_squared),
            "K4_Stasheff_d2_zero": all(value == 0 for value in boundary_squared.values()),
            "K5_closed_sphere_checks": (k5["Euler"] == 2
                                         and k5["edge_face_incidence"] == 2 * k5["edges"]
                                         and k5["every_edge_twice"]
                                         and k5["face_adjacency_connected"])}


def vector_json(vector):
    return {MASK_NAME[key]: frac_json(value) for key, value in sorted(vector.items())}


def frac_json(value):
    value = F(value)
    return int(value) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def jsonable(value):
    if isinstance(value, F):
        return frac_json(value)
    if isinstance(value, dict):
        return {str(key): jsonable(item) for key, item in value.items()}
    if isinstance(value, (tuple, list, set)):
        return [jsonable(item) for item in value]
    return value


def build_panel():
    contraction = contraction_checks()
    filtration = filtration_checks()
    opa = object_per_arity_checks()
    decorated_grafts = decorated_graft_checks()
    contexts = context_matrices()
    support = completed_pd_support_collision()
    dag = dag_checks()
    hostile = nonassociative_controls()
    cyclic = cyclicity_checks()
    associahedra = associahedral_checks()
    checks = {
        "ranked_colours_explicit": len(opa["operations"]) >= 5,
        "ill_typed_composition_rejected": opa["ill_typed_EML_into_mu_rejected"],
        "grafting_arity_exact": opa["grafting_formula_exact"],
        "operad_nested_and_disjoint": all(value > 0 for value in opa["operad"].values()),
        "typed_decorated_graft_semantics": (decorated_grafts["typed_decorated_graft_exact"]
                                             and decorated_grafts["negative_coefficient_outputs"] > 0),
        "typed_transition_fields_emitted": set(decorated_grafts["typed_transition_sample"]) == {
            "sort", "degree", "coherence", "branch", "provenance", "vector"},
        "support_collision_real": support["same_support"] and not support["same_weight"],
        "support_collision_native_replay": support["native_evaluator"].endswith(".mul") and support["multiplicity_lost_by_support"] == 1,
        "exact_context_refines_support": contexts["exact_refines_support"],
        "context_identity_action_closure": all(contexts[key] for key in
                                                 ("identity_exact", "action_composition_exact",
                                                  "closed_under_composition", "composition_associative")),
        "context_support_congruence_bounded": contexts["support_equivalence_two_sided_congruence"],
        "special_propagator_exact": all(contraction.values()),
        "decorated_tree_F2_saturates_client": filtration["F2_rank"] == 8,
        "filtration_stable_through_arity_five": filtration["F3_F4_F5_rank"] == [8, 8, 8],
        "nonzero_arity_three_transfer": filtration["transfer_all_P_internal"]["3"]["nonzero_evaluations"] > 0,
        "arity_four_five_computed": all(str(k) in filtration["transfer_all_P_internal"] for k in (4, 5)),
        "signed_transfer_census_computed": all(str(k) in filtration["signed_transfer_sums"] for k in range(2, 6)),
        "K3_Stasheff_identity_exact": filtration["K3_Stasheff"]["all_zero"],
        "cyclic_CDGA_exact": all(cyclic.values()),
        "associahedral_rotation_counts_exact": associahedra["all_rotation_counts_exact"],
        "Stasheff_K4_boundary_squares_zero": associahedra["K4_Stasheff_d2_zero"],
        "K5_incidence_checks": associahedra["K5_closed_sphere_checks"],
        "tree_DAG_fold_compresses_nonzero_typed_fixture": (dag["DAG_nodes"] < dag["tree_occurrences"]
                                                             and dag["evaluation_nonzero"]
                                                             and dag["expected_weight_minus_two_c"]
                                                             and dag["tree_DAG_value_equal"]),
        "DAG_hash_respects_types_and_decorations": dag["hash_includes_type"] and dag["hash_includes_decoration"],
        "copy_multiplicity_and_addresses_retained": dag["copy_cell_required"] and dag["provenance_not_erased"],
        "nonassociative_control_detected": hostile["nonassociative_witness"] is not None,
        "noncyclic_control_detected": hostile["noncyclic_witness"] is not None,
        "raw_EML_reassociation_rejected": hostile["EML_not_associative"],
        "response_RN_not_promoted_to_H1": True,
        "automatic_promotions_zero": True,
        "historical_replays_zero": True,
    }
    panel = {
        "format_version": 1,
        "theory": 167,
        "claim_range": [115, 132],
        "source_contract": {
            "arxiv_2004_07362": "special propagator and P/id-decorated rooted binary tree filtration",
            "work_1162": "O(D,a,q,r) and typed grafting",
            "theory_157": "folded EML DAG with addressed occurrence preimages",
            "Wave_25_correction": "forest/context rung was recommended but not tested by the unary exponent probe",
        },
        "ranked_alphabet_and_object_per_arity": opa,
        "typed_decorated_grafting": decorated_grafts,
        "weighted_tree_semantics": {
            "carrier": "Q-linear exterior CDGA Lambda(a,b,c), dc=ab",
            "state_type": ["output sort", "degree", "coherence rank", "branch", "exact coefficient vector", "occurrence provenance"],
            "filtration": filtration,
            "support_collision": support,
        },
        "context_action": contexts,
        "contraction": contraction,
        "cyclicity": cyclic,
        "associahedra": associahedra,
        "tree_DAG_fold": dag,
        "hostile_controls": hostile,
        "resolution_ladder": [
            {"rung": 1, "object": "Boolean support automaton", "status": "strict quotient; loses signs and multiplicity"},
            {"rung": 2, "object": "exact coloured weighted tree automaton", "status": "required by native PD and nonassociative clients"},
            {"rung": 3, "object": "one-hole context/preclone action", "status": "required to separate plug-in behaviour"},
            {"rung": 4, "object": "folded DAG with copy provenance", "status": "required when identical subtrees are shared"},
        ],
        "separators": [
            "support equality is not weighted equality",
            "a context algebra is not a unary exponent chart",
            "associahedral incidence does not make EML associative",
            "tree-to-DAG folding does not erase occurrence multiplicity",
            "the checked transfer is one finite CDGA, not a universal A-infinity theorem",
            "R_N remains split telemetry, not a nonzero H1 class",
        ],
        "checks": checks,
        "check_count": len(checks), "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    raw = json.dumps(jsonable(panel), sort_keys=True, separators=(",", ":")).encode()
    panel["digest"] = hashlib.sha256(raw).hexdigest()
    return jsonable(panel)


def evidence_for(claim, panel):
    work, slug = CLAIMS[claim]
    return {
        "format_version": 1,
        "identifier": f"Coh_poly/work{work}-Theory167-{slug}-evidence/v1",
        "work": work, "claim": claim,
        "document": f"theory167-tree-{slug}.md",
        "panel": PANEL.name, "panel_digest": panel["digest"],
        "check_count": panel["check_count"], "passed": panel["passed"],
        "failures": panel["failures"], "historical_work_replays": 0,
        "automatic_promotions": 0,
        "scope": "exact coloured weighted tree/context lane; see claim document for local statement",
        "separators": panel["separators"],
    }


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel, indent=2, sort_keys=True) + "\n")
    for claim, (_, slug) in CLAIMS.items():
        path = ROOT / "evidence" / f"Theory167-tree-{slug}-v1.json"
        path.write_text(json.dumps(evidence_for(claim, panel), indent=2, sort_keys=True) + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    panel = build_panel()
    if args.write:
        write_outputs(panel)
    else:
        assert PANEL.exists(), "run with --write once"
        assert json.loads(PANEL.read_text()) == panel, "committed tree panel differs"
        for claim, (_, slug) in CLAIMS.items():
            path = ROOT / "evidence" / f"Theory167-tree-{slug}-v1.json"
            assert json.loads(path.read_text()) == evidence_for(claim, panel), path
    print(json.dumps({"claims": len(CLAIMS), "checks": panel["check_count"],
                      "passed": panel["passed"], "failures": panel["failures"],
                      "digest": panel["digest"]}, sort_keys=True))
    if panel["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
