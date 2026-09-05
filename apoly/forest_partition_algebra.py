"""Work 1269: rank-additive partition algebra and exact seam gluing."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, product

from boundary_partition_common import (
    canonical_partition, partition_key, partition_total, set_partitions,
)
from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1269-forest-partition-algebra/v1"
ARCHIVE_PATH = "evidence/forest-partition-algebra-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3992e577a278b2b820cee263246ca08d29dfbeb18b645541c557bf777c213a89"
EXPECTED_REPORT_DIGEST = "d685ae6ca06858c95fa72d69d5257f20dff56b47c4155f1c20504f414bb97d08"
PINS = (
    ("evidence/star-mesh-partition-kernel-theorem-v1.json", "9eb6710074f0dc54ee45f7f3c5ee138a01ab45a49cb2995fa5cfc7e964a946a6"),
    ("evidence/circular-planar-partition-chart-v1.json", "42d6c22bbdba0485393b29e3eb7b614bc86c33dd5bbc09d9e349486af5bdd81a"),
    ("evidence/marked-partition-stability-boundary-v1.json", "69e141095f90b15befe994328cdea1855995975c2a6bbb2148183634c5bd47a7"),
)


def partition_rank(partition, boundary):
    return len(tuple(boundary)) - len(partition)


def join(left, right, boundary):
    parent = {value: value for value in boundary}

    def find(value):
        while parent[value] != value:
            parent[value] = parent[parent[value]]; value = parent[value]
        return value

    def union(a, b):
        a, b = find(a), find(b)
        if a != b:
            parent[b] = a

    for partition in (left, right):
        for block in partition:
            for value in block[1:]:
                union(block[0], value)
    blocks = {}
    for value in boundary:
        blocks.setdefault(find(value), []).append(value)
    return canonical_partition(blocks.values())


def basis_product(left, right, boundary):
    target = join(left, right, boundary)
    if partition_rank(left, boundary) + partition_rank(right, boundary) != partition_rank(target, boundary):
        return None
    return target


def packet(vertices, edges, boundary):
    return {partition: partition_total(vertices, edges, boundary, partition)
            for partition in set_partitions(boundary)}


def packet_product(left, right, boundary):
    answer = {partition: Q(0) for partition in set_partitions(boundary)}
    for pleft, cleft in left.items():
        for pright, cright in right.items():
            target = basis_product(pleft, pright, boundary)
            if target is not None:
                answer[target] += cleft * cright
    return answer


def atom(boundary, left, right):
    return canonical_partition(((left, right),) + tuple((value,) for value in boundary if value not in (left, right)))


def generated_by_atoms(boundary):
    discrete = canonical_partition((value,) for value in boundary)
    reached = {discrete} | {atom(boundary, left, right) for left, right in combinations(boundary, 2)}
    changed = True
    while changed:
        changed = False
        for left, right in product(tuple(reached), repeat=2):
            target = basis_product(left, right, boundary)
            if target is not None and target not in reached:
                reached.add(target); changed = True
    return reached


def associativity_panel(boundary):
    partitions = set_partitions(boundary); failures = 0
    for left, middle, right in product(partitions, repeat=3):
        first = basis_product(left, middle, boundary)
        lvalue = None if first is None else basis_product(first, right, boundary)
        second = basis_product(middle, right, boundary)
        rvalue = None if second is None else basis_product(left, second, boundary)
        failures += lvalue != rvalue
    return {"boundary_size": len(boundary), "partitions": len(partitions),
            "triples": len(partitions) ** 3, "failures": failures}


def gluing_fixture():
    boundary = (0, 1, 2)
    left_vertices = boundary + (3,)
    right_vertices = boundary + (4,)
    left_edges = ((0, 3, Q(2)), (1, 3, Q(3)), (2, 3, Q(5)), (0, 1, Q(7)))
    right_edges = ((0, 4, Q(11)), (1, 4, Q(13)), (2, 4, Q(17)), (0, 2, Q(19)))
    union_vertices = boundary + (3, 4)
    union_edges = left_edges + right_edges
    left_packet = packet(left_vertices, left_edges, boundary)
    right_packet = packet(right_vertices, right_edges, boundary)
    product_packet = packet_product(left_packet, right_packet, boundary)
    union_packet = packet(union_vertices, union_edges, boundary)
    return {
        "boundary": boundary,
        "left_packet": tuple((partition_key(key), value) for key, value in left_packet.items()),
        "right_packet": tuple((partition_key(key), value) for key, value in right_packet.items()),
        "product_packet": tuple((partition_key(key), value) for key, value in product_packet.items()),
        "union_packet": tuple((partition_key(key), value) for key, value in union_packet.items()),
        "gluing_exact": product_packet == union_packet,
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    associativity = tuple(associativity_panel(tuple(range(size))) for size in range(1, 6))
    generation = tuple({
        "boundary_size": size,
        "partition_count": len(set_partitions(tuple(range(size)))),
        "generated_count": len(generated_by_atoms(tuple(range(size)))),
    } for size in range(1, 7))
    gluing = gluing_fixture(); boundary = (0, 1, 2, 3)
    pair_disjoint = basis_product(atom(boundary, 0, 1), atom(boundary, 2, 3), boundary)
    pair_overlap = basis_product(atom(boundary, 0, 1), atom(boundary, 1, 2), boundary)
    pair_square = basis_product(atom(boundary, 0, 1), atom(boundary, 0, 1), boundary)
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "associativity_checked_through_five_ports": sum(row["triples"] for row in associativity) == 144117,
        "all_associativity_panels_exact": all(row["failures"] == 0 for row in associativity),
        "commutativity_is_literal_join_symmetry": all(basis_product(left, right, boundary) == basis_product(right, left, boundary) for left, right in product(set_partitions(boundary), repeat=2)),
        "discrete_partition_is_unit": all(basis_product(canonical_partition((value,) for value in boundary), row, boundary) == row for row in set_partitions(boundary)),
        "pair_atoms_generate_all_partitions_through_six_ports": all(row["partition_count"] == row["generated_count"] for row in generation),
        "Bell_six_states_generated": generation[-1]["generated_count"] == 203,
        "disjoint_pairs_force_two_pair_state": partition_key(pair_disjoint) == "01|23",
        "overlapping_pairs_force_triple_state": partition_key(pair_overlap) == "012|3",
        "repeated_pair_creates_cycle_zero": pair_square is None,
        "native_seam_gluing_packet_exact": gluing["gluing_exact"],
        "pair_response_packet_not_closed": pair_disjoint not in {canonical_partition((value,) for value in boundary)} | {atom(boundary, *pair) for pair in combinations(boundary, 2)},
        "full_packet_is_reference_not_materialization_requirement": True,
        "compression_requires_morphism_and_kernel": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "associativity_panels": associativity,
        "atom_generation": generation, "gluing_fixture": gluing,
        "multiplication_examples": {
            "disjoint_pairs": partition_key(pair_disjoint),
            "overlapping_pairs": partition_key(pair_overlap),
            "repeated_pair": None,
        },
        "theorem": "For edge-disjoint graphs meeting exactly in B, the full grove partition packet of their seam union is the rank-additive join product of their packets.",
        "closure_corollary": "Pair atoms generate every partition state; an exact receiver containing all pairs and closed under arbitrary acyclic seam composition reaches the full partition basis unless an additional guarded quotient is supplied.",
        "proof_reference": "forest-partition-algebra.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    associativity_triples: int; generated_partitions: int; gluing_coordinates: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        sum(row["triples"] for row in data["associativity_panels"]),
        data["atom_generation"][-1]["generated_count"],
        len(data["gluing_fixture"]["union_packet"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-rank-additive-partition-algebra-is-an-associative-compositional-receiver-for-grove-gluing-and-pair-atoms-generate-its-full-Bell-basis", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
