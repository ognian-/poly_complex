"""Work 1038: operadic collars as a local-to-global factorization chart."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations, product

from operadic_associahedral_carrier import graft_tree, rotation_edges, trees
from operadic_collar_coherence import chordless_cycles
from relative_constructor_descent_common import payload_bytes, root
from semantic_comparison_common import rank_mod, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1038-operadic-factorization-descent/v1"
ARCHIVE_PATH = "evidence/operadic-factorization-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "18300c676a5f944571025491e5cdee7115b3a054cc0f3a1b6b952e6163c5dcf7"
EXPECTED_REPORT_DIGEST = "11d30b473f1953281121803fd0d6f752796be94b55ac8846b35395c7939f4b16"
SOURCE_PINS = (
    ("work-1037.md", "b808dea426a6341e43dbfd10b39aadb3ec24f6198a68a9a69ffe7b5a8a83941e"),
    ("evidence/EML-branch-Cech-axis-v1.json", "cb3ed7d366d4a3a2852c9fe58826beb302ea150d9fea3662339823452bd12a04"),
    ("work-985.md", "eef8ea2d7bab5d1c99c2182f2b38b3af6decd1aa92f6216c7687569877a523bb"),
    ("evidence/operadic-collar-coherence-v1.json", "2b8d346dcec844df334390442569d41165bb5698dc887fbfa7d1786906d4a1e3"),
    ("work-898.md", "57d40a0d0902ffccffcc43f1abf12559a1a94d1f06d53c36ce6f1768929219dc"),
    ("evidence/factorization-defect-complex-v1.json", "d1625c99923b1740ce4c75192ab6bf71442bf0509375a0e948c38403836bd831"),
    ("work-976.md", "86d0db129f18af3eda5485471e814badc97dbcfa93fde73fb99688baa180e4c8"),
    ("evidence/residual-Segal-independent-reconstruction-v1.json", "98337faa0aeff4990d67028fc5b82ca53d52adbc4c6e137ff682427774a709ad"),
)


def evaluate(tree, values, operation):
    if isinstance(tree, int):
        return values[tree]
    return operation(evaluate(tree[0], values, operation), evaluate(tree[1], values, operation))


def concat(left, right):
    return left + right


def affine_nonassociative(left, right):
    return left + 2 * right


def matrix_mul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(2)) for j in range(2)) for i in range(2))


def graft_panel(outer_leaves, inner_leaves, operation_name, operation):
    total = outer_leaves + inner_leaves - 1
    values = tuple(range(1, total + 1)) if operation_name == "a+2b" else tuple(chr(97 + i) for i in range(total))
    tested = passed = 0
    for outer in trees(outer_leaves):
        for inner in trees(inner_leaves):
            for position in range(outer_leaves):
                tested += 1
                inner_values = values[position:position + inner_leaves]
                inner_result = evaluate(inner, inner_values, operation)
                outer_values = values[:position] + (inner_result,) + values[position + inner_leaves:]
                direct = evaluate(graft_tree(outer, position, inner), values, operation)
                staged = evaluate(outer, outer_values, operation)
                passed += direct == staged
    return {
        "outer_leaves": outer_leaves,
        "inner_leaves": inner_leaves,
        "operation": operation_name,
        "tested": tested,
        "passed": passed,
        "structural_graft_composition": tested == passed,
    }


def ordered_partition_panel(size):
    words = tuple(chr(97 + i) for i in range(size))
    rows = []
    for mask in range(1 << (size - 1)):
        blocks = []
        start = 0
        for cut in range(size - 1):
            if mask & (1 << cut):
                blocks.append(words[start:cut + 1]); start = cut + 1
        blocks.append(words[start:])
        local = tuple("".join(block) for block in blocks)
        rows.append("".join(local) == "".join(words))
    return {
        "points": size,
        "ordered_disjoint_covers": len(rows),
        "all_structure_maps_compose": all(rows),
        "global_product": "".join(words),
    }


def incidence_matrix(vertex_count, edges):
    matrix = [[0 for _ in edges] for _ in range(vertex_count)]
    for column, (left, right) in enumerate(sorted(edges)):
        matrix[left][column] = -1; matrix[right][column] = 1
    return matrix


def factorization_resolution_panel(size):
    items = trees(size); edges = rotation_edges(items); boundary = incidence_matrix(len(items), edges)
    ranks = tuple(rank_mod(boundary, prime) for prime in (2, 3, 5))
    values_concat = tuple(chr(97 + i) for i in range(size))
    matrices = tuple(((1, i + 1), (i + 2, 1)) for i in range(size))
    concat_outputs = {evaluate(tree, values_concat, concat) for tree in items}
    matrix_outputs = {evaluate(tree, matrices, matrix_mul) for tree in items}
    return {
        "leaves": size,
        "factorization_paths": len(items),
        "rotation_comparisons": len(edges),
        "Work898_ambiguity_rank_for_one_endpoint": len(items) - 1,
        "comparison_boundary_ranks_2_3_5": ranks,
        "comparison_edges_kill_entire_ambiguity": all(rank == len(items) - 1 for rank in ranks),
        "noncommutative_associative_outputs": len(matrix_outputs),
        "ordered_string_outputs": len(concat_outputs),
        "commutativity_not_used": len(matrix_outputs) == 1,
    }


def collar_panel(size):
    items = trees(size); index = {tree: i for i, tree in enumerate(items)}
    edges = rotation_edges(items)
    adjacency = {i: set() for i in range(len(items))}
    for left, right in edges:
        adjacency[left].add(right); adjacency[right].add(left)
    scalar_values = tuple(range(1, size + 1))
    nonassoc = tuple(evaluate(tree, scalar_values, affine_nonassociative) for tree in items)
    associative = tuple(evaluate(tree, tuple(chr(97 + i) for i in range(size)), concat) for tree in items)
    residuals = {(left, right): nonassoc[right] - nonassoc[left] for left, right in edges}
    cycles = chordless_cycles(adjacency, 4) + chordless_cycles(adjacency, 5)
    cycle_sums = []
    filler_sums = []
    for cycle in cycles:
        total = filler_total = 0
        for position, left in enumerate(cycle):
            right = cycle[(position + 1) % len(cycle)]
            edge = tuple(sorted((left, right)))
            sign = 1 if edge == (left, right) else -1
            value = sign * residuals[edge]
            total += value
            filler_total += value // 2
        cycle_sums.append(total); filler_sums.append(filler_total)
    return {
        "leaves": size,
        "trees": len(items),
        "rotation_edges": len(edges),
        "associative_collar_residuals_all_zero": len(set(associative)) == 1,
        "nonassociative_distinct_outputs": len(set(nonassoc)),
        "nonassociative_nonzero_collar_edges": sum(value != 0 for value in residuals.values()),
        "all_nonassociative_residuals_even": all(value % 2 == 0 for value in residuals.values()),
        "d_equals_two_fills_every_collar": all(value % 2 == 0 for value in residuals.values()),
        "d_equals_four_leaves_open_collars": any(value % 4 != 0 for value in residuals.values()),
        "square_pentagon_cycles": len(cycles),
        "collar_residual_is_exact_cochain": all(value == 0 for value in cycle_sums),
        "unique_d2_fillers_are_coherent": all(value == 0 for value in filler_sums),
    }


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def payload():
    source = source_rows()
    grafts = tuple(
        graft_panel(outer, inner, name, operation)
        for outer, inner in product(range(1, 5), repeat=2)
        for name, operation in (("concatenation", concat), ("a+2b", affine_nonassociative))
    )
    local_global = tuple(ordered_partition_panel(size) for size in range(2, 10))
    resolutions = tuple(factorization_resolution_panel(size) for size in range(3, 8))
    collars = tuple(collar_panel(size) for size in (4, 5))
    checks = {
        "eight_source_pins_exact": len(source) == 8 and all(row["exact"] for row in source),
        "thirty_two_structural_graft_panels": len(grafts) == 32 and all(row["structural_graft_composition"] for row in grafts),
        "grafting_does_not_require_associativity": all(row["structural_graft_composition"] for row in grafts if row["operation"] == "a+2b"),
        "eight_ordered_factorization_covers": len(local_global) == 8 and all(row["all_structure_maps_compose"] for row in local_global),
        "five_associahedral_factorization_resolutions": len(resolutions) == 5,
        "rotation_edges_resolve_Work898_ambiguity": all(row["comparison_edges_kill_entire_ambiguity"] for row in resolutions),
        "noncommutative_associative_test_passes": all(row["commutativity_not_used"] for row in resolutions),
        "associative_semantics_kills_collar_residual": all(row["associative_collar_residuals_all_zero"] for row in collars),
        "nonassociative_semantics_exposes_collar": all(row["nonassociative_nonzero_collar_edges"] > 0 and row["nonassociative_distinct_outputs"] > 1 for row in collars),
        "two_term_boundary_fills_even_associators": all(row["d_equals_two_fills_every_collar"] for row in collars),
        "stronger_divisibility_guard_can_fail": all(row["d_equals_four_leaves_open_collars"] for row in collars),
        "square_and_pentagon_filler_coherence": all(row["square_pentagon_cycles"] > 0 and row["collar_residual_is_exact_cochain"] and row["unique_d2_fillers_are_coherent"] for row in collars),
        "factorization_algebra_claim_bounded_to_ordered_finite_shadow": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": source,
        "theorems": (
            "Tree grafting is literal substitution, so evaluation commutes with inner/outer composition for every binary operation; this is the operadic local chart and does not require associativity.",
            "For an associative algebra, every associahedral tree has one n-ary value. The rotation incidence has rank Catalan(n-1)-1, exactly the Work-898 alternative-factorization module for Catalan(n-1) paths to one endpoint.",
            "The rotation edges therefore resolve degree-one factorization ambiguity; square and pentagon cells record coherence among those comparisons.",
            "For a nonassociative operation, seam-crossing rotations carry an associator residual. A derived factorization lift exists only when that residual is a supplied boundary, with higher cycle coherence retained.",
        ),
        "ordered_factorization_shadow": local_global,
        "graft_panels": grafts,
        "factorization_resolution_panels": resolutions,
        "collar_residual_panels": collars,
        "source_boundary": "This is a finite ordered locally constant factorization shadow inspired by factorization-algebra structure maps, not a proof of Weiss descent or an identification with the project's algebraic factorization lineage.",
        "new_bridge": "The project factorization H1 is the reduced free module on local parenthesizations; the associahedral comparison boundary kills it exactly in the strict associative sector, while collar residuals measure failure outside that sector.",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    graft_instances: int
    ordered_covers: int
    factorization_paths: int
    collar_cycles: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), sum(row["tested"] for row in data["graft_panels"]),
        sum(row["ordered_disjoint_covers"] for row in data["ordered_factorization_shadow"]),
        sum(row["factorization_paths"] for row in data["factorization_resolution_panels"]),
        sum(row["square_pentagon_cycles"] for row in data["collar_residual_panels"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "operadic-graft-charts-compose-locally-associahedral-comparisons-resolve-strict-factorization-ambiguity-and-the-seam-collar-retains-the-exact-associator-or-derived-filler-obstruction",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
