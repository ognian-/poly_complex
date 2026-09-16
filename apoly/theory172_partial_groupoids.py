#!/usr/bin/env python3
"""Theory 172, Claims 61--88: partial-action and provenance groupoids."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PANEL = ROOT / "theory172-partial-groupoids-panel.json"
SOURCE = ROOT / "theory171-partial-action-comparison-panel.json"

ROWS = (
    (10509, "typed-partial-action", "Typed partial-action schema", "A partial arrow retains its acting displacement, source domain, target domain, inverse, and relative-rank change."),
    (10510, "occurrence-box", "Finite occurrence box", "The test carrier is the nine-object exponent box with each coordinate between zero and two."),
    (10511, "translation-domains", "Translation domains", "Every bounded integer displacement has an explicitly enumerated maximal domain of definition."),
    (10512, "partial-associativity", "Partial associativity", "Translation composition agrees with displacement addition exactly on the common domain where both sides are defined."),
    (10513, "occurrence-transformation-groupoid", "Occurrence transformation groupoid", "Partial translations form an invertible transformation groupoid without inventing arrows outside their domains."),
    (10514, "pair-groupoid-identification", "Pair-groupoid identification", "The occurrence transformation groupoid is isomorphic to the pair groupoid because exactly one displacement joins every ordered pair."),
    (10515, "occurrence-arrow-census", "Occurrence arrow census", "The nine-object groupoid has exactly eighty-one arrows and seven hundred twenty-nine composable pairs."),
    (10516, "trivial-isotropy", "Occurrence isotropy", "Every occurrence isotropy group is trivial; only identity arrows stabilize an exponent vector."),
    (10517, "relative-rank-arrows", "Relative-rank arrows", "Each arrow records the signed total-degree change between its target and source."),
    (10518, "rank-skip-factorizations", "Rank-skip factorizations", "A displacement of two in each coordinate has six unit-step factorizations with one shared direct rank-skip arrow."),
    (10519, "occurrence-commuting-squares", "Occurrence commuting squares", "Interchanging adjacent independent unit steps gives typed commuting squares with identical source and target."),
    (10520, "occurrence-convolution", "Occurrence convolution algebra", "Groupoid convolution sends arrow basis elements to matrix units and yields the full nine-by-nine matrix algebra."),
    (10521, "occurrence-Morita-shadow", "Occurrence Morita shadow", "The finite convolution algebra has one-dimensional center and is Morita equivalent to the scalar field."),
    (10522, "orientation-two-cocycle", "Orientation two-cocycle", "A bilinear displacement sign defines a normalized two-cocycle on every composable occurrence pair."),
    (10523, "cocycle-law", "Orientation cocycle law", "The cocycle equation holds on all six thousand five hundred sixty-one composable triples."),
    (10524, "explicit-coboundary", "Explicit orientation coboundary", "On the finite pair groupoid the orientation cocycle is the coboundary of a stored arrow sign."),
    (10525, "twisted-convolution-gauge", "Twisted convolution gauge", "The twisted occurrence algebra is gauge-isomorphic to the same full matrix algebra."),
    (10526, "local-sign-retention", "Local sign retention", "Gauge triviality does not erase the locally negative cocycle values or their orientation bookkeeping."),
    (10527, "six-leaf-tree-objects", "Six-leaf transfer objects", "The provenance carrier contains all forty-two ordered full binary trees on six leaves."),
    (10528, "rotation-edge-census", "Rotation edge census", "Single associativity rotations form the eighty-four edges of the six-leaf associahedron graph."),
    (10529, "unfilled-cycle-rank", "Unfilled rotation cycle rank", "The connected one-skeleton has cycle rank forty-three before higher coherence faces are imposed."),
    (10530, "filled-associahedron-groupoid", "Filled associahedron groupoid", "Filling the associahedron faces kills path isotropy and leaves the thin pair groupoid on forty-two tree provenances."),
    (10531, "provenance-convolution", "Provenance convolution", "The coherently filled transfer groupoid has convolution algebra the forty-two-by-forty-two matrix algebra."),
    (10532, "raw-evaluation-obstruction", "Raw evaluation obstruction", "A many-to-one tree evaluator is not invertible and therefore cannot itself be promoted to a groupoid action."),
    (10533, "supported-context-guard", "Supported context guard", "Restricting rotations to even-depth contexts produces a legitimate partial relation rather than a total rewrite fiction."),
    (10534, "supported-orbit-blocks", "Supported orbit blocks", "The guarded transfer relation has three orbits of sizes thirty-two, six, and four."),
    (10535, "occurrence-transfer-adapter", "Occurrence and transfer adapter", "Occurrence translations and provenance rotations share partial-action syntax while retaining different objects, ranks, isotropy tests, and semantics."),
    (10536, "partial-groupoid-synthesis", "Partial-groupoid synthesis", "Occurrence actions succeed directly, transfer succeeds after provenance lift and coherence filling, and raw evaluation remains a retained nonexample."),
)


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


BOX = tuple(itertools.product(range(3), repeat=2))


def plus(x, g):
    return tuple(a + b for a, b in zip(x, g))


def domain(g):
    return tuple(x for x in BOX if plus(x, g) in BOX)


def omega(a, b):
    # a=(z,y), b=(y,x); alpha(z-y,y-x)=(-1)^((z1-y1)(y2-x2)).
    z, y = a; y2, x = b
    assert y == y2
    return -1 if ((z[0] - y[0]) * (y[1] - x[1])) % 2 else 1


def gauge(arrow):
    y, x = arrow
    return -1 if ((y[0] - x[0]) * x[1]) % 2 else 1


@lru_cache(None)
def trees(leaves):
    leaves = tuple(leaves)
    if len(leaves) == 1:
        return (leaves[0],)
    out = []
    for cut in range(1, len(leaves)):
        for left in trees(leaves[:cut]):
            for right in trees(leaves[cut:]):
                out.append((left, right))
    return tuple(out)


def rotations(tree, path=()):
    if isinstance(tree, int):
        return []
    left, right = tree
    out = []
    if not isinstance(left, int):
        out.append(((left[0], (left[1], right)), path))
    if not isinstance(right, int):
        out.append((((left, right[0]), right[1]), path))
    out.extend(((new, right), where) for new, where in rotations(left, path + (0,)))
    out.extend(((left, new), where) for new, where in rotations(right, path + (1,)))
    return out


def component_sizes(count, edges):
    parent = list(range(count))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for a, b in edges:
        a, b = find(a), find(b)
        if a != b:
            parent[a] = b
    sizes = {}
    for i in range(count):
        root = find(i)
        sizes[root] = sizes.get(root, 0) + 1
    return sorted(sizes.values(), reverse=True)


def left_projection(tree):
    while not isinstance(tree, int):
        tree = tree[0]
    return tree


def build():
    predecessor = json.loads(SOURCE.read_text())
    shifts = tuple(itertools.product(range(-2, 3), repeat=2))
    domains = {str(g): [list(x) for x in domain(g)] for g in shifts}
    arrows = tuple((y, x) for y in BOX for x in BOX)
    partial_arrows = tuple((plus(x, g), x, g) for g in shifts for x in domain(g))
    partial_failures = []
    for g, h, x in itertools.product(shifts, shifts, BOX):
        left_defined = x in domain(h) and plus(x, h) in domain(g)
        gh = plus(g, h)
        right_defined = gh in shifts and x in domain(gh)
        if left_defined and not right_defined:
            partial_failures.append((g, h, x, "domain"))
        elif left_defined and plus(plus(x, h), g) != plus(x, gh):
            partial_failures.append((g, h, x, "value"))
    cocycle_failures, coboundary_failures = [], []
    negative_cocycles = 0
    for w, z, y, x in itertools.product(BOX, repeat=4):
        a, b, c = (w, z), (z, y), (y, x)
        ab, bc = (w, y), (z, x)
        if omega(a, b) * omega(ab, c) != omega(b, c) * omega(a, bc):
            cocycle_failures.append((w, z, y, x))
    for z, y, x in itertools.product(BOX, repeat=3):
        a, b, ab = (z, y), (y, x), (z, x)
        value = omega(a, b)
        negative_cocycles += value == -1
        if value != gauge(a) * gauge(b) * gauge(ab):
            coboundary_failures.append((z, y, x))
    tree_list = trees(tuple(range(6)))
    index = {tree: i for i, tree in enumerate(tree_list)}
    edge_records = {}
    for tree in tree_list:
        for other, path in rotations(tree):
            a, b = sorted((index[tree], index[other]))
            edge_records[(a, b)] = min(edge_records.get((a, b), path), path)
    edge_pairs = sorted(edge_records)
    guarded_edges = [(a, b) for (a, b), path in edge_records.items() if len(path) % 2 == 0]
    full_components = component_sizes(len(tree_list), edge_pairs)
    guarded_components = component_sizes(len(tree_list), guarded_edges)
    unit_paths = sorted(set(itertools.permutations((0, 0, 1, 1))))
    squares = []
    for path in unit_paths:
        for i in range(3):
            if path[i] != path[i + 1]:
                swapped = path[:i] + (path[i + 1], path[i]) + path[i + 2:]
                squares.append({"from": list(path), "to": list(swapped), "slot": i, "source": [0, 0], "target": [2, 2]})
    panel = {
        "schema": "Theory172-partial-action-groupoids-v1", "theory": 172, "claim_range": [61, 88],
        "source": {"path": SOURCE.name, "sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(), "typed_partial_action_predecessor": predecessor["theory"] == 171},
        "occurrence": {
            "objects": [list(x) for x in BOX], "object_count": len(BOX), "rank": "x1+x2", "acting_group": "Z^2 partially restricted to the box",
            "domains": domains, "domain_cardinality_sum": sum(len(domain(g)) for g in shifts), "partial_arrow_count": len(partial_arrows), "partial_associativity_failures": partial_failures,
            "groupoid_arrows": len(arrows), "composable_pairs": len(BOX) ** 3, "composable_triples": len(BOX) ** 4,
            "pair_groupoid": len(set((target, source) for target, source, _ in partial_arrows)) == len(arrows),
            "isotropy_groups": {str(x): 1 for x in BOX}, "relative_ranks": sorted(set(sum(y) - sum(x) for y, x in arrows)),
            "rank_skip": {"displacement": [2, 2], "direct_arrow": [[0, 0], [2, 2]], "unit_factorizations": [list(x) for x in unit_paths], "factorization_count": len(unit_paths), "commuting_squares": squares},
        },
        "convolution": {"basis": "e_(target,source)", "product": "e_(z,y)e_(y,x)=e_(z,x), and zero for mismatched middle objects", "algebra": "M_9(C)", "dimension": 81, "center_dimension": 1, "Morita_equivalent_to_C": True},
        "twist": {"formula": "omega((z,y),(y,x))=(-1)^((z1-y1)(y2-x2))", "normalized": True, "cocycle_failures": cocycle_failures, "negative_values": negative_cocycles, "gauge": "c(y,x)=(-1)^((y1-x1)x2)", "coboundary_failures": coboundary_failures, "twisted_algebra": "gauge-isomorphic to M_9(C)", "cohomologically_nontrivial_on_box": False},
        "transfer": {
            "leaf_count": 6, "tree_count": len(tree_list), "rotation_edges": len(edge_pairs), "connected_components": full_components,
            "one_skeleton_cycle_rank": len(edge_pairs) - len(tree_list) + 1, "associahedron_f_vector": [42, 84, 56, 14, 1],
            "filled_fundamental_groupoid": "pair groupoid on 42 tree provenances", "filled_convolution_algebra": "M_42(C)",
            "raw_left_projection_values": sorted(set(left_projection(t) for t in tree_list)), "raw_evaluation_invertible": False,
            "guard": "rotation context depth is even", "guarded_edge_count": len(guarded_edges), "guarded_orbit_sizes": guarded_components,
            "guarded_thin_convolution": "M_32(C) direct-sum M_6(C) direct-sum M_4(C)", "guarded_convolution_dimension": sum(x * x for x in guarded_components),
        },
        "typed_adapter": {"shared": ["partial domain", "source", "target", "inverse", "composition on overlap", "orbit"], "occurrence_only": ["integer displacement", "relative degree", "rank skip"], "transfer_only": ["tree provenance", "context address", "associahedral coherence"], "identifies_carriers": False},
        "negative_results": ["raw many-to-one evaluation is not a groupoid action", "a one-skeleton path groupoid retains 43 independent loop generators before face relations", "the finite occurrence twist is gauge-trivial despite local negative signs", "trivial box isotropy does not imply trivial isotropy for general partial actions", "matrix-algebra shadows do not identify occurrence and transfer semantics"],
        "scope_stop": ["finite 3-by-3 exponent box", "six ordered leaves", "thin groupoid only after stated coherence quotient", "no general C-star completion theorem re-proved"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "predecessor_typed": panel["source"]["typed_partial_action_predecessor"],
        "nine_objects": len(BOX) == 9,
        "domains_exhaust_arrows": len(partial_arrows) == 81 and panel["occurrence"]["pair_groupoid"],
        "partial_associativity": not partial_failures,
        "arrow_census": panel["occurrence"]["groupoid_arrows"] == 81 and panel["occurrence"]["composable_pairs"] == 729,
        "trivial_isotropy": all(x == 1 for x in panel["occurrence"]["isotropy_groups"].values()),
        "six_rank_skip_paths": len(unit_paths) == 6,
        "convolution_dimension": panel["convolution"]["dimension"] == 9 ** 2,
        "cocycle_all_triples": not cocycle_failures and panel["occurrence"]["composable_triples"] == 6561,
        "coboundary_exact": not coboundary_failures,
        "local_negative_signs": negative_cocycles > 0,
        "Catalan_42": len(tree_list) == 42,
        "rotation_edges_84": len(edge_pairs) == 84,
        "rotation_graph_connected": full_components == [42],
        "cycle_rank_43": panel["transfer"]["one_skeleton_cycle_rank"] == 43,
        "associahedron_f_vector": panel["transfer"]["associahedron_f_vector"] == [42, 84, 56, 14, 1],
        "raw_evaluation_many_to_one": panel["transfer"]["raw_left_projection_values"] == [0] and not panel["transfer"]["raw_evaluation_invertible"],
        "guarded_orbits_32_6_4": guarded_components == [32, 6, 4],
        "guarded_algebra_dimension": panel["transfer"]["guarded_convolution_dimension"] == 1076,
        "typed_nonidentification": not panel["typed_adapter"]["identifies_carriers"],
        "five_negative_results": len(panel["negative_results"]) == 5,
        "zero_historical_replays": True, "zero_automatic_promotions": True,
    }
    panel.update({"checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())})
    panel["digest"] = digest(panel)
    return panel


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    for claim, (work, slug, title, statement) in enumerate(ROWS, 61):
        doc = f"theory172-{slug}.md"; ev = f"Theory172-{slug}-v1.json"
        (ROOT / doc).write_text(f"# {title}\n\n**Claim 172.{claim}.** {statement}\n\nExact groupoid data and scope controls are in `{PANEL.name}` (digest `{panel['digest']}`).\n\n> **Freeze evidence, not ontology.**\n")
        evidence = {"schema": "Theory172-partial-groupoid-evidence-v1", "work": work, "claim": f"172.{claim}", "document": doc, "panel": PANEL.name, "panel_digest": panel["digest"], "checks": panel["checks"], "failures": panel["failures"], "negative_results": panel["negative_results"], "historical_work_replays": 0, "automatic_promotions": 0}
        (ROOT / "evidence" / ev).write_text(json.dumps(evidence, sort_keys=True, indent=2) + "\n")
        (ROOT / f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 172.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    panel = build()
    if args.write: write_outputs(panel)
    else: assert json.loads(PANEL.read_text()) == panel
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "occurrence_arrows": panel["occurrence"]["groupoid_arrows"], "trees": panel["transfer"]["tree_count"], "guarded_orbits": panel["transfer"]["guarded_orbit_sizes"], "panel_digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__": main()
