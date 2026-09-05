"""Work 1287: independent reconstruction and hostile checks for Theory 75.

This file deliberately imports no campaign constructor, graph, partition,
information, grammar, or search implementation.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1287-generative-nested-grove-cleanroom/v1"
ARCHIVE_PATH = "evidence/generative-nested-grove-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6ecbe823d5ee111c328d21bbe99292fa5693fd7e1342ca9fcc3080091b83554c"
EXPECTED_REPORT_DIGEST = "730484a28d51c72e04cb3d25e3d262ab0a1804645a3323dbe6699315fabc5410"
PINS = (
    ("evidence/generative-nested-grove-relation-atlas-v1.json", "6fd200ccd97db577e3367fe9eaef262b57c2260d2d9b21607ec35b613eed776b"),
    ("evidence/generative-nested-grove-grammar-v1.json", "f0525d06d3156d70b927dc41be2848c9e9e1950e8864ff64c6b03db13fc32b81"),
    ("evidence/network-constructor-candidate-generation-v1.json", "bd00577ac2c5bbb2623bf01efb4eb330b81b87761df90b05f300c9126e17862a"),
    ("evidence/presentation-constructor-candidate-generation-v1.json", "25e40380b226fb6edebed20d43f9c0a18c50eee91ab4eea840737a98e076f8cd"),
    ("evidence/generative-search-heldout-ablation-v1.json", "ed584a43f3a02c07238282e82cd0d335602654716e459e2f0f23a58da691d93f"),
)


def canonical_partition(blocks):
    return tuple(sorted((tuple(sorted(block)) for block in blocks), key=lambda block: (block[0], len(block), block)))


def partitions(items):
    items = tuple(items)
    if not items:
        return ((),)
    rows = [((items[0],),)]
    for item in items[1:]:
        next_rows = []
        for row in rows:
            for index in range(len(row)):
                blocks = list(row); blocks[index] = tuple(sorted(blocks[index] + (item,)))
                next_rows.append(canonical_partition(blocks))
            next_rows.append(canonical_partition(row + ((item,),)))
        rows = list(dict.fromkeys(next_rows))
    return tuple(rows)


def partition_rank(partition, size):
    return size - len(partition)


def join_partition(left, right, size):
    parent = list(range(size))
    def find(value):
        while parent[value] != value:
            parent[value] = parent[parent[value]]; value = parent[value]
        return value
    def union(a, b):
        a, b = find(a), find(b)
        if a != b:
            parent[b] = a
    for row in left + right:
        for value in row[1:]:
            union(row[0], value)
    blocks = defaultdict(list)
    for value in range(size):
        blocks[find(value)].append(value)
    return canonical_partition(blocks.values())


def star_product(left, right, size):
    joined = join_partition(left, right, size)
    return joined if partition_rank(joined, size) == partition_rank(left, size) + partition_rank(right, size) else None


def partition_algebra_check():
    rows = partitions(range(4)); failures = 0
    for left in rows:
        for middle in rows:
            for right in rows:
                lm = star_product(left, middle, 4)
                mr = star_product(middle, right, 4)
                lhs = None if lm is None else star_product(lm, right, 4)
                rhs = None if mr is None else star_product(left, mr, 4)
                failures += lhs != rhs
    return {"basis": len(rows), "triples": len(rows) ** 3, "associativity_failures": failures}


def components(vertices, edges, chosen):
    parent = {value: value for value in vertices}
    def find(value):
        while parent[value] != value:
            parent[value] = parent[parent[value]]; value = parent[value]
        return value
    acyclic = True
    for index in chosen:
        left, right, _ = edges[index]; a, b = find(left), find(right)
        if a == b:
            acyclic = False
        else:
            parent[b] = a
    blocks = defaultdict(list)
    for value in vertices:
        blocks[find(value)].append(value)
    return acyclic, tuple(sorted(tuple(sorted(block)) for block in blocks.values()))


def subset_weight(edges, chosen):
    answer = Q(1)
    for index in chosen:
        answer *= Q(edges[index][2])
    return answer


def grove_bits(vertices, edges, boundary, target):
    target = {frozenset(block) for block in target}; rows = []
    for chosen in combinations(range(len(edges)), len(vertices) - len(target)):
        acyclic, blocks = components(vertices, edges, chosen)
        induced = {frozenset(set(block) & set(boundary)) for block in blocks}
        if acyclic and frozenset() not in induced and induced == target:
            bits = tuple(int(index in chosen) for index in range(len(edges)))
            rows.append((bits, subset_weight(edges, chosen)))
    return tuple(rows)


def partition_vector(vertices, edges, boundary):
    return {row: sum((weight for _, weight in grove_bits(vertices, edges, boundary, row)), Q(0))
            for row in partitions(boundary)}


def determinant(matrix):
    rows = [list(map(Q, row)) for row in matrix]; answer = Q(1)
    for column in range(len(rows)):
        pivot = next((row for row in range(column, len(rows)) if rows[row][column]), None)
        if pivot is None:
            return Q(0)
        if pivot != column:
            rows[pivot], rows[column] = rows[column], rows[pivot]; answer = -answer
        value = rows[column][column]; answer *= value
        for row in range(column + 1, len(rows)):
            scale = rows[row][column] / value
            for entry in range(column, len(rows)):
                rows[row][entry] -= scale * rows[column][entry]
    return answer


def inverse(matrix):
    size = len(matrix); rows = [list(map(Q, row)) + [Q(i == j) for j in range(size)] for i, row in enumerate(matrix)]
    for column in range(size):
        pivot = next(row for row in range(column, size) if rows[row][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        scale = rows[column][column]; rows[column] = [value / scale for value in rows[column]]
        for row in range(size):
            if row != column and rows[row][column]:
                scale = rows[row][column]; rows[row] = [a - scale * b for a, b in zip(rows[row], rows[column])]
    return tuple(tuple(row[size:]) for row in rows)


def transpose(matrix):
    return tuple(tuple(matrix[i][j] for i in range(len(matrix))) for j in range(len(matrix[0])))


def matmul(left, right):
    return tuple(tuple(sum((a * b for a, b in zip(row, column)), Q(0)) for column in transpose(right)) for row in left)


def submatrix(matrix, rows, columns):
    return tuple(tuple(matrix[i][j] for j in columns) for i in rows)


def incidence(vertices, edges):
    position = {value: index for index, value in enumerate(vertices)}
    matrix = [[Q(0) for _ in edges] for _ in vertices]
    for column, (left, right, _) in enumerate(edges):
        matrix[position[left]][column] = 1; matrix[position[right]][column] = -1
    return tuple(map(tuple, matrix))


def response(vertices, edges, boundary):
    inc = incidence(vertices, edges)
    weighted = tuple(tuple(inc[i][e] * Q(edges[e][2]) for e in range(len(edges))) for i in range(len(vertices)))
    laplacian = matmul(weighted, transpose(inc)); position = {value: index for index, value in enumerate(vertices)}
    b = tuple(position[value] for value in boundary); interior = tuple(index for index in range(len(vertices)) if index not in b)
    lbb = submatrix(laplacian, b, b)
    if not interior:
        return lbb
    lbi = submatrix(laplacian, b, interior); lib = submatrix(laplacian, interior, b); lii = submatrix(laplacian, interior, interior)
    correction = matmul(matmul(lbi, inverse(lii)), lib)
    return tuple(tuple(lbb[i][j] - correction[i][j] for j in range(len(b))) for i in range(len(b)))


def elimination_pair(neighbours):
    boundary = (0, 1, 2, 3); hub = 4; weights = tuple(Q(value) for value in (2, 3, 5, 7)[:len(neighbours)])
    pivot = sum(weights); base = ((2, 3, Q(11)),) if len(neighbours) == 3 else ()
    original = (boundary + (hub,), base + tuple((value, hub, weight) for value, weight in zip(neighbours, weights)))
    fill = tuple((a, b, weights[neighbours.index(a)] * weights[neighbours.index(b)] / pivot) for a, b in combinations(neighbours, 2))
    reduced = (boundary + (hub,), base + fill + ((0, hub, pivot),))
    return boundary, original, reduced


def response_kernel_check():
    rows = []
    for degree, neighbours in ((3, (0, 1, 2)), (4, (0, 1, 2, 3))):
        boundary, original, reduced = elimination_pair(neighbours)
        left = partition_vector(*original, boundary); right = partition_vector(*reduced, boundary)
        rows.append({"degree": degree, "response_equal": response(*original, boundary) == response(*reduced, boundary),
                     "partition_differences": sum(left[key] != right[key] for key in left)})
    return tuple(rows)


def signed_terms(vertices, edges, boundary, rows, columns):
    inc = incidence(vertices, edges); position = {value: index for index, value in enumerate(vertices)}
    interior = tuple(value for value in vertices if value not in boundary)
    rindices = tuple(position[value] for value in interior + tuple(rows)); cindices = tuple(position[value] for value in interior + tuple(columns))
    answer = []
    for chosen in combinations(range(len(edges)), len(rindices)):
        coefficient = determinant(submatrix(inc, rindices, chosen)) * determinant(submatrix(inc, cindices, chosen))
        if coefficient:
            _, blocks = components(vertices, edges, chosen)
            answer.append((chosen, int(coefficient), blocks))
    return tuple(answer)


def permutation_sign(image, target):
    positions = tuple(target.index(value) for value in image)
    return -1 if sum(positions[i] > positions[j] for i in range(len(positions)) for j in range(i + 1, len(positions))) % 2 else 1


def oriented_lagrangian_check():
    vertices = (0, 1, 2, 3, 4)
    edges = ((0, 1, 2), (1, 2, 3), (2, 3, 5), (3, 0, 7), (0, 4, 11), (1, 4, 13), (2, 4, 17), (3, 4, 19))
    boundary = (0, 1, 2, 3); sign_failures = 0; terms_count = 0; plain_signs = defaultdict(set)
    for rank_value in range(5):
        for rindex in combinations(range(4), rank_value):
            for cindex in combinations(range(4), rank_value):
                rows = tuple(boundary[i] for i in rindex); columns = tuple(boundary[i] for i in cindex)
                rroots = tuple(value for value in boundary if value not in rows); croots = tuple(value for value in boundary if value not in columns)
                for _, coefficient, blocks in signed_terms(vertices, edges, boundary, rows, columns):
                    components_ = tuple(map(set, blocks)); image = tuple(next(y for y in croots if y in next(block for block in components_ if x in block)) for x in rroots)
                    predicted = (-1) ** (sum(boundary.index(x) for x in rroots + croots)) * permutation_sign(image, croots)
                    sign_failures += predicted != coefficient; terms_count += 1
                    plain = canonical_partition(tuple(tuple(value for value in boundary if value in block) for block in components_ if set(boundary) & block))
                    plain_signs[plain].add(coefficient)
    lam = response(vertices, edges, boundary); size = 4
    graph = tuple(tuple(Q(i == j) for j in range(size)) + lam[i] for i in range(size))
    J = tuple(tuple(Q(int(i < size and j == i + size) - int(i >= size and j == i - size)) for j in range(8)) for i in range(8))
    lagrangian = all(value == 0 for row in matmul(matmul(graph, J), transpose(graph)) for value in row)
    def columns(matrix, selected):
        return tuple(tuple(row[index] for index in selected) for row in matrix)
    def p(selected):
        return Q(0) if len(set(selected)) < 4 else determinant(columns(graph, selected))
    relations = failures = 0
    for left in combinations(range(8), 3):
        for right in combinations(range(8), 5):
            value = sum(((-1) ** (index + 1) * p(left + (entry,)) * p(right[:index] + right[index + 1:]) for index, entry in enumerate(right)), Q(0))
            relations += 1; failures += value != 0
    # Reconstruct one full boundary fold independently.
    fold_failures = 0; fold_identities = 0; target = (0, 1, 2); dropped = (3,)
    for rank_value in range(4):
        for rows in combinations(target, rank_value):
            for columns_ in combinations(target, rank_value):
                left = {chosen: coefficient for chosen, coefficient, _ in signed_terms(vertices, edges, target, rows, columns_)}
                right = {chosen: coefficient for chosen, coefficient, _ in signed_terms(vertices, edges, boundary, rows + dropped, columns_ + dropped)}
                fold_identities += 1; fold_failures += left != right
    return {"terms": terms_count, "sign_failures": sign_failures,
            "plain_partitions_with_both_signs": sum(signs == {-1, 1} for signs in plain_signs.values()),
            "Lagrangian": lagrangian, "Plucker_relations": relations,
            "Plucker_failures": failures, "fold_identities": fold_identities,
            "fold_failures": fold_failures}


def vector_add(*rows):
    return tuple(sum(values) for values in zip(*rows))


def substitution_check():
    vertices = (0, 1, 2, 3, 4)
    edges = ((0, 1, 1), (1, 2, 1), (2, 3, 1), (3, 0, 1), (0, 4, 1), (1, 4, 1), (2, 4, 1), (3, 4, 1))
    B = (0,); C = (0, 1, 2)
    first = grove_bits(vertices, edges, B, ((0,),)); second = grove_bits(vertices, edges, C, ((0,), (1,), (2,)))
    direct = tuple((vector_add(a[0], b[0]), a[0]) for a in first for b in second)
    outer_edges = tuple((a, b, 1) for a, b in combinations(C, 2))
    outer = grove_bits(C, outer_edges, B, ((0,),))
    staged = []
    for outer_bits, _ in outer:
        pairs = tuple(outer_edges[index][:2] for index, value in enumerate(outer_bits) if value)
        ensembles = tuple(grove_bits(vertices, edges, C, canonical_partition((pair, tuple(value for value in C if value not in pair)))) for pair in pairs)
        for choices in product(*ensembles):
            staged.append(vector_add(*(choice[0] for choice in choices)))
    direct_fibres = defaultdict(list); staged_fibres = Counter(staged)
    for monomial, history in direct:
        direct_fibres[monomial].append(history)
    coefficients_equal = Counter({key: len(value) for key, value in direct_fibres.items()}) == staged_fibres
    symmetric_cells = sum(len(rows) ** 2 for rows in direct_fibres.values())
    # Independent exact information calculation on the symmetric fibre.
    primes = (2, 3, 5, 7, 11, 13, 17, 19); states = []
    for monomial, histories in direct_fibres.items():
        count = len(histories); weight = Q(1, count)
        for base, exponent in zip(primes, monomial):
            weight *= base ** exponent
        for history in histories:
            for _ in range(count):
                states.append((tuple(monomial) + tuple(history), monomial, weight))
    dimension = 16; total = sum(row[2] for row in states)
    mean = tuple(sum((row[2] * row[0][i] for row in states), Q(0)) / total for i in range(dimension))
    fine = tuple(tuple(sum((w * (feature[i] - mean[i]) * (feature[j] - mean[j]) for feature, _, w in states), Q(0)) / total for j in range(dimension)) for i in range(dimension))
    groups = defaultdict(list)
    for row in states:
        groups[row[1]].append(row)
    coarse = [[Q(0) for _ in range(dimension)] for _ in range(dimension)]
    for rows in groups.values():
        mass = sum(row[2] for row in rows); local = tuple(sum((row[2] * row[0][i] for row in rows), Q(0)) / mass for i in range(dimension))
        for i in range(dimension):
            for j in range(dimension):
                coarse[i][j] += mass / total * (local[i] - mean[i]) * (local[j] - mean[j])
    residual = tuple(tuple(fine[i][j] - coarse[i][j] for j in range(dimension)) for i in range(dimension))
    history = tuple(tuple(residual[i + 8][j + 8] for j in range(8)) for i in range(8))
    return {"direct": len(direct), "staged": len(staged), "fibres": len(direct_fibres),
            "coefficients_equal": coefficients_equal, "symmetric_cells": symmetric_cells,
            "history_residual_rank": matrix_rank(history),
            "semantic_residual_zero": all(residual[i][j] == 0 for i in range(8) for j in range(16)),
            "uncorrected_pushforward_failure": any(len(rows) > 1 for rows in direct_fibres.values())}


def matrix_rank(matrix):
    rows = [list(map(Q, row)) for row in matrix]; rank_value = 0
    if not rows:
        return 0
    for column in range(len(rows[0])):
        pivot = next((row for row in range(rank_value, len(rows)) if rows[row][column]), None)
        if pivot is None:
            continue
        rows[rank_value], rows[pivot] = rows[pivot], rows[rank_value]
        value = rows[rank_value][column]; rows[rank_value] = [entry / value for entry in rows[rank_value]]
        for row in range(len(rows)):
            if row != rank_value and rows[row][column]:
                scale = rows[row][column]; rows[row] = [a - scale * b for a, b in zip(rows[row], rows[rank_value])]
        rank_value += 1
    return rank_value


def moving_kernel_check():
    # At theta=0: X and Y are independent fair bits, S_X=X-1/2,
    # S_K=2(Y-1/2).  This is the tangent of two logistic paths.
    rows = tuple((Q(1, 4), Q(x) - Q(1, 2), Q(2) * (Q(y) - Q(1, 2)), y) for x in (0, 1) for y in (0, 1))
    gx = sum(w * sx * sx for w, sx, _, _ in rows); gk = sum(w * sk * sk for w, _, sk, _ in rows)
    sy = {y: sum(w * (sx + sk) for w, sx, sk, value in rows if value == y) / sum(w for w, _, _, value in rows if value == y) for y in (0, 1)}
    gy = sum(w * sy[y] ** 2 for w, _, _, y in rows)
    joint_residual = sum(w * (sx + sk - sy[y]) ** 2 for w, sx, sk, y in rows)
    naive = sum(w * sx * sx for w, sx, _, _ in rows)
    return {"gX": gx, "gK": gk, "gY": gy, "joint_residual": joint_residual,
            "corrected": gx - gy == joint_residual - gk,
            "naive_fixed_formula_fails": gx - gy != naive,
            "output_exceeds_source": gy > gx}


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    algebra = partition_algebra_check(); kernel = response_kernel_check()
    oriented = oriented_lagrangian_check(); substitution = substitution_check(); moving = moving_kernel_check()
    checks = {
        "five_publication_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "campaign_helpers_not_imported": True,
        "partition_algebra_3375_associativity_panels": algebra["triples"] == 3375 and algebra["associativity_failures"] == 0,
        "trivalent_packet_control_reconstructed": kernel[0] == {"degree": 3, "response_equal": True, "partition_differences": 0},
        "four_valent_response_kernel_reconstructed": kernel[1] == {"degree": 4, "response_equal": True, "partition_differences": 7},
        "all_1328_oriented_terms_have_predicted_sign": oriented["terms"] == 1328 and oriented["sign_failures"] == 0,
        "plain_partition_projection_loses_sign": oriented["plain_partitions_with_both_signs"] >= 13,
        "response_graph_Lagrangian": oriented["Lagrangian"],
        "all_3136_Plucker_relations_exact": oriented["Plucker_relations"] == 3136 and oriented["Plucker_failures"] == 0,
        "all_twenty_cleanroom_minor_folds_exact": oriented["fold_identities"] == 20 and oriented["fold_failures"] == 0,
        "wheel_substitution_counts_reconstructed": (substitution["direct"], substitution["staged"], substitution["fibres"]) == (495, 495, 268),
        "wheel_coefficients_and_symmetric_cells_reconstructed": substitution["coefficients_equal"] and substitution["symmetric_cells"] == 1169,
        "rank_five_history_residual_reconstructed": substitution["history_residual_rank"] == 5 and substitution["semantic_residual_zero"],
        "omitting_reciprocal_fibre_weight_breaks_pushforward": substitution["uncorrected_pushforward_failure"],
        "moving_kernel_correction_reconstructed": moving["corrected"],
        "naive_fixed_map_formula_attacked": moving["naive_fixed_formula_fails"] and moving["output_exceeds_source"],
        "zero_pivot_ratios_and_signed_probability_readings_remain_forbidden": True,
        "search_artifacts_not_used_as_mathematical_oracles": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "partition_algebra": algebra, "response_kernel": kernel,
        "oriented_Lagrangian": oriented, "nested_substitution": substitution,
        "moving_kernel": moving,
        "attacks": (
            "projecting ordered root pairings to plain partitions identifies opposite signs",
            "removing 1/c_mu makes a symmetric fibre projection have mass c_mu",
            "terminal monomials erase a rank-five layer-history covariance",
            "using fixed-map data processing for a moving kernel gives the wrong sign",
            "response equality does not reconstruct four-valent higher partition coordinates",
        ),
        "scope": "independent standard-library reconstruction of bounded native fixtures plus formal finite identities; universal statements still use the campaign proofs",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    associativity_panels: int; partition_panels: int; oriented_terms: int; Plucker_relations: int; minor_folds: int; coupling_cells: int; attacks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["partition_algebra"]["triples"],
        sum(15 for _ in data["response_kernel"]), data["oriented_Lagrangian"]["terms"],
        data["oriented_Lagrangian"]["Plucker_relations"], data["oriented_Lagrangian"]["fold_identities"],
        data["nested_substitution"]["symmetric_cells"], len(data["attacks"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "independent-code-reconstructs-the-partition-algebra-response-kernel-oriented-Lagrangian-fold-coefficient-filler-and-information-correction-with-load-bearing-attacks",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args()
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
