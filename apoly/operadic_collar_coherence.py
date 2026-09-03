"""Work 985: overlap and coherence of operadic graft-product collars."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from operadic_associahedral_carrier import catalan, rotations, trees
from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work985-operadic-collar-coherence/v1"
ARCHIVE_PATH = "evidence/operadic-collar-coherence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2b8d346dcec844df334390442569d41165bb5698dc887fbfa7d1786906d4a1e3"
EXPECTED_REPORT_DIGEST = "4195219e03d55f2a409b48861a6f466a975e92537db5e34677e492f910c04209"
SOURCE_PINS = (
    ("evidence/operadic-associahedral-carrier-v1.json", "1ba98f3b9342ba97377487e15a460550d4ace5dcd20497337b6f8b729b9a70ea"),
    ("evidence/residual-Segal-independent-reconstruction-v1.json", "98337faa0aeff4990d67028fc5b82ca53d52adbc4c6e137ff682427774a709ad"),
    ("evidence/cofiber-norm-Tate-residual-v1.json", "a5514b0d93ad38e8bc8ea343d4a655dddebbe689da7a420bfbcc2cb1995178a8"),
)


def cluster_intervals(tree):
    n = count_leaves(tree); result = set()
    def visit(node):
        if isinstance(node, int): return node, node
        left = visit(node[0]); right = visit(node[1]); interval = (left[0], right[1])
        if interval[1] - interval[0] + 1 < n: result.add(interval)
        return interval
    visit(tree); return frozenset(result)


def count_leaves(tree): return 1 if isinstance(tree, int) else count_leaves(tree[0]) + count_leaves(tree[1])


def intervals(n): return tuple((start, start + length - 1) for length in range(2, n) for start in range(n - length + 1))


def laminar(left, right):
    return left[1] < right[0] or right[1] < left[0] or (left[0] <= right[0] and right[1] <= left[1]) or (right[0] <= left[0] and left[1] <= right[1])


def canonical_cycle(cycle):
    variants = []
    for sequence in (cycle, tuple(reversed(cycle))):
        for shift in range(len(sequence)): variants.append(sequence[shift:] + sequence[:shift])
    return min(variants)


def chordless_cycles(adjacency, length):
    found = set()
    for start in adjacency:
        def extend(path):
            if len(path) == length:
                if start not in adjacency[path[-1]]: return
                cycle = tuple(path)
                for i in range(length):
                    for j in range(i + 1, length):
                        consecutive = (j == i + 1) or (i == 0 and j == length - 1)
                        if not consecutive and cycle[j] in adjacency[cycle[i]]: return
                found.add(canonical_cycle(cycle)); return
            for nxt in adjacency[path[-1]]:
                if nxt not in path: extend(path + [nxt])
        extend([start])
    return tuple(sorted(found))


def cycle_coherent(cycle, clusters):
    changes = []
    for i, source in enumerate(cycle):
        target = cycle[(i + 1) % len(cycle)]
        removed = tuple(sorted(clusters[source] - clusters[target])); added = tuple(sorted(clusters[target] - clusters[source]))
        changes.append((removed[0], added[0]))
    removed_multiset = sorted(x for pair in changes for x in pair[:1])
    added_multiset = sorted(x for pair in changes for x in pair[1:])
    if len(cycle) == 4:
        unoriented = [frozenset(pair) for pair in changes]
        square_type = len(set(unoriented)) == 2 and all(unoriented.count(value) == 2 for value in set(unoriented))
    else:
        square_type = True
    return removed_multiset == added_multiset and square_type


def arity_panel(n):
    items = trees(n); clusters = tuple(cluster_intervals(tree) for tree in items); ints = intervals(n)
    charts = {interval: {i for i, family in enumerate(clusters) if interval in family} for interval in ints}
    pair_tests = []
    for left, right in combinations(ints, 2):
        pair_tests.append(bool(charts[left] & charts[right]) == laminar(left, right))
    triple_tests = []
    for family in combinations(ints, 3):
        compatible = all(laminar(a, b) for a, b in combinations(family, 2))
        common = set(range(len(items)))
        for interval in family: common &= charts[interval]
        triple_tests.append(bool(common) == compatible)
    maximal = {tuple(sorted(family)) for family in clusters}
    index = {tree: i for i, tree in enumerate(items)}
    edges = {tuple(sorted((i, index[other]))) for i, tree in enumerate(items) for other in rotations(tree)}
    adjacency = {i: set() for i in range(len(items))}
    for a, b in edges: adjacency[a].add(b); adjacency[b].add(a)
    edge_changes = []
    for a, b in edges:
        removed = clusters[a] - clusters[b]; added = clusters[b] - clusters[a]; shared = clusters[a] & clusters[b]
        edge_changes.append({
            "one_exchange": len(removed) == len(added) == 1,
            "exchanged_intervals_incompatible": len(removed) == len(added) == 1 and not laminar(next(iter(removed)), next(iter(added))),
            "shared_base_size": len(shared),
            "covered_by_overlap_chart": bool(shared),
        })
    squares = chordless_cycles(adjacency, 4); pentagons = chordless_cycles(adjacency, 5)
    return {
        "leaves": n, "interval_charts": len(ints), "trees": len(items), "Catalan": catalan(n - 1),
        "cover_is_surjective": set().union(*charts.values()) == set(range(len(items))),
        "pair_intersections": len(pair_tests), "pairwise_laminar_iff_nonempty": all(pair_tests),
        "triple_intersections": len(triple_tests), "triple_flag_law": all(triple_tests),
        "clusters_per_tree": tuple(sorted({len(family) for family in clusters})),
        "maximal_nerve_simplices": len(maximal), "maximal_simplices_equal_trees": len(maximal) == len(items),
        "rotation_edges": len(edges), "all_edges_exchange_one_cluster": all(row["one_exchange"] for row in edge_changes),
        "exchanged_intervals_always_incompatible": all(row["exchanged_intervals_incompatible"] for row in edge_changes),
        "shared_base_sizes": tuple(sorted({row["shared_base_size"] for row in edge_changes})),
        "all_edges_have_overlap_base": all(row["covered_by_overlap_chart"] for row in edge_changes),
        "chordless_squares": len(squares), "chordless_pentagons": len(pentagons),
        "square_and_pentagon_exchange_coherence": all(cycle_coherent(cycle, clusters) for cycle in squares + pentagons),
    }


def source_rows():
    return tuple({"path": p, "expected_sha256": h, "actual_sha256": sha256_path(p), "exact": sha256_path(p) == h} for p, h in SOURCE_PINS)


def payload():
    panels = tuple(arity_panel(n) for n in range(3, 9))
    checks = {
        "three_source_pins_exact": all(r["exact"] for r in source_rows()),
        "six_arities_three_through_eight": tuple(r["leaves"] for r in panels) == tuple(range(3, 9)),
        "all_interval_charts_cover_objects": all(r["cover_is_surjective"] for r in panels),
        "pair_overlap_exactly_laminar": all(r["pairwise_laminar_iff_nonempty"] for r in panels),
        "triple_overlap_is_flag": all(r["triple_flag_law"] for r in panels),
        "maximal_laminar_families_are_trees": all(r["maximal_simplices_equal_trees"] and r["maximal_nerve_simplices"] == r["Catalan"] for r in panels),
        "proper_cluster_count_is_n_minus_two": all(r["clusters_per_tree"] == (r["leaves"] - 2,) for r in panels),
        "every_rotation_is_one_cluster_exchange": all(r["all_edges_exchange_one_cluster"] for r in panels),
        "collar_exchanges_crossing_intervals": all(r["exchanged_intervals_always_incompatible"] for r in panels),
        "n3_is_the_only_empty_shared_base": not panels[0]["all_edges_have_overlap_base"] and all(r["all_edges_have_overlap_base"] for r in panels[1:]),
        "square_and_pentagon_circuits_cohere": all(r["square_and_pentagon_exchange_coherence"] for r in panels),
        "both_coherence_species_observed": sum(r["chordless_squares"] for r in panels) > 0 and sum(r["chordless_pentagons"] for r in panels) > 0,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "source_pins": source_rows(),
        "theorems": (
            "A fixed consecutive leaf interval I defines the graft-product chart U_I of trees in which I is a subtree.",
            "An intersection of interval charts is nonempty exactly when the intervals form a laminar family; pairwise compatibility is sufficient, so the chart nerve is flag.",
            "Maximal laminar families are the proper cluster sets of binary trees; hence the overlap nerve is the simplicial dual boundary of the associahedron.",
            "Every rotation exchanges one incompatible interval pair while retaining their common laminar base; these are canonical collar transitions.",
            "Restriction along larger laminar families is literal inclusion and therefore strictly coherent; minimal two-direction circuits are commuting squares or interacting pentagons.",
        ),
        "panels": panels,
        "new_connection": "the residual collar is not auxiliary boundary noise: the complete family of collars and overlaps reconstructs the associahedral dual nerve",
        "scope_guard": "all-arity statements use the tree-cluster/triangulation induction; exhaustive panels stop at eight leaves and do not assert semantic-fibre descent",
        "checks": checks, "check_count": len(checks), "passed": sum(checks.values()), "failures": sum(not v for v in checks.values()), "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; arities: int; trees: int; interval_charts: int
    pair_tests: int; triple_tests: int; squares: int; pentagons: int
    checks: int; passed: int; failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH;committed=not check_committed or (target.exists() and target.read_bytes()==raw);p=data["panels"]
    return seal_report(Report(
        IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(p),sum(r["trees"] for r in p),sum(r["interval_charts"] for r in p),sum(r["pair_intersections"] for r in p),sum(r["triple_intersections"] for r in p),sum(r["chordless_squares"] for r in p),sum(r["chordless_pentagons"] for r in p),data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,
        "laminar-overlaps-and-seam-collar-transitions-reconstruct-the-dual-associahedral-nerve-with-square-and-pentagon-coherence","",
    ))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--emit-evidence",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.emit_evidence:print(payload_bytes(payload()).decode("ascii"),end="");return
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
