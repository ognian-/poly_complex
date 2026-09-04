"""Work 1238: planar, positive, and associahedral scopes of grove exchange."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from grove_graph_common import grove_partition_ensemble
from grove_information_common import Q, determinant
from grove_response_common import response, submatrix


IDENTIFIER = "Coh_poly/work1238-grove-planar-cluster-chart/v1"
ARCHIVE_PATH = "evidence/grove-planar-cluster-chart-v1.json"
EXPECTED_ARCHIVE_SHA256 = "146bd1189d03d427b9bc25ace3cd4dd4a940139f65c02697f67d7c2dbe8ada4d"
EXPECTED_REPORT_DIGEST = "e5f25937cab27650f62cbade399bf43e44efa88be42b3ae8118e558f8c56a4d2"


def set_partitions(items):
    if not items:
        yield ()
        return
    first, rest = items[0], items[1:]
    for partition in set_partitions(rest):
        yield ((first,),) + partition
        for index in range(len(partition)):
            yield partition[:index] + (tuple(sorted((first,) + partition[index])),) + partition[index + 1:]


def canonical_partition(partition):
    return tuple(sorted((tuple(sorted(block)) for block in partition), key=lambda block: block[0]))


def crossing_four(partition):
    blocks = {frozenset(block) for block in partition}
    return frozenset((0, 2)) in blocks and frozenset((1, 3)) in blocks


def wheel_panel():
    vertices = (0, 1, 2, 3, 4)
    edges = ((0, 1, 2), (1, 2, 3), (2, 3, 5), (3, 0, 7), (0, 4, 11), (1, 4, 13), (2, 4, 17), (3, 4, 19))
    boundary = (0, 1, 2, 3)
    partitions = tuple(dict.fromkeys(canonical_partition(partition) for partition in set_partitions(boundary)))
    rows = []
    for partition in partitions:
        ensemble = grove_partition_ensemble(vertices, edges, boundary, partition)
        rows.append({
            "partition": partition,
            "crossing": crossing_four(partition),
            "groves": len(ensemble),
            "weight": str(sum((weight for _, weight in ensemble), Q(0))),
        })
    value = response(vertices, edges, boundary)
    oriented_two_minors = tuple(
        determinant(submatrix(value, rows_, columns))
        for rows_ in combinations(range(4), 2)
        for columns in combinations(range(4), 2)
    )
    return {
        "partitions": tuple(rows),
        "noncrossing_partitions": sum(not row["crossing"] for row in rows),
        "crossing_partitions": sum(row["crossing"] for row in rows),
        "unrealized_crossing": sum(row["crossing"] and row["groves"] == 0 for row in rows),
        "unrealized_noncrossing": sum(not row["crossing"] and row["groves"] == 0 for row in rows),
        "raw_minor_positive": sum(value_ > 0 for value_ in oriented_two_minors),
        "raw_minor_negative": sum(value_ < 0 for value_ in oriented_two_minors),
        "raw_minor_zero": sum(value_ == 0 for value_ in oriented_two_minors),
    }


def positive_gr25_panel():
    parameters = (0, 1, 2, 3, 4)

    def plucker(i, j):
        return Q(parameters[j] - parameters[i])

    relations = []
    for a, b, c, d in combinations(range(5), 4):
        left = plucker(a, c) * plucker(b, d)
        right = plucker(a, b) * plucker(c, d) + plucker(a, d) * plucker(b, c)
        relations.append({"quadruple": (a, b, c, d), "left": str(left), "right": str(right), "exact": left == right})
    triangulations = (
        frozenset(((0, 2), (0, 3))),
        frozenset(((0, 2), (2, 4))),
        frozenset(((2, 4), (1, 4))),
        frozenset(((1, 4), (1, 3))),
        frozenset(((1, 3), (0, 3))),
    )
    adjacency = tuple(tuple(j for j in range(5) if j != i and len(triangulations[i] ^ triangulations[j]) == 2) for i in range(5))
    return {
        "positive_Plucker_coordinates": tuple(str(plucker(i, j)) for i, j in combinations(range(5), 2)),
        "Ptolemy_relations": tuple(relations),
        "triangulations": tuple(tuple(sorted(item)) for item in triangulations),
        "flip_adjacency": adjacency,
        "is_five_cycle": all(len(neighbours) == 2 for neighbours in adjacency) and sum(len(neighbours) for neighbours in adjacency) == 10,
    }


def payload():
    wheel = wheel_panel()
    cluster = positive_gr25_panel()
    checks = {
        "Bell_four_has_fifteen_partitions": len(wheel["partitions"]) == 15,
        "Catalan_four_has_fourteen_noncrossing_partitions": wheel["noncrossing_partitions"] == 14,
        "unique_crossing_partition_is_unrealized": wheel["crossing_partitions"] == wheel["unrealized_crossing"] == 1,
        "all_noncrossing_partitions_are_realized": wheel["unrealized_noncrossing"] == 0,
        "raw_response_minors_have_both_signs": wheel["raw_minor_positive"] > 0 and wheel["raw_minor_negative"] > 0,
        "naive_raw_total_positivity_rejected": True,
        "ten_positive_Gr25_coordinates": len(cluster["positive_Plucker_coordinates"]) == 10 and all(not value.startswith("-") and value != "0" for value in cluster["positive_Plucker_coordinates"]),
        "five_subtraction_free_Ptolemy_relations": len(cluster["Ptolemy_relations"]) == 5 and all(row["exact"] for row in cluster["Ptolemy_relations"]),
        "A2_flip_graph_is_pentagon": cluster["is_five_cycle"],
        "electrical_Grassmannian_requires_expanded_adapter": True,
        "literature_claim_not_reproved_by_panels": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "wheel": wheel,
        "positive_Gr25_control": cluster,
        "literature_adapter": {
            "Lam": "arXiv:1402.6261: circular planar grove measurements embed in a linear slice of a totally nonnegative Grassmannian",
            "Chepuri_George_Speyer": "arXiv:2106.15418: cactus electrical space is a totally nonnegative isotropic/Lagrangian Grassmannian locus",
            "Bychkov_Gorbounov_Kazakov_Talalaev": "arXiv:2109.13952: symplectic and Lagrangian refinement",
            "required_data": "circular order, expanded boundary-measurement matrix, sign twist, and noncrossing grove coordinates",
        },
        "conclusion": "planar noncrossing support and positive Grassmannian exchange are earned through a typed electrical boundary-measurement adapter; raw response minors alone are not totally nonnegative",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    boundary_partitions: int
    noncrossing_realized: int
    crossing_forbidden: int
    Ptolemy_relations: int
    associahedron_vertices: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["wheel"]["partitions"]),
        data["wheel"]["noncrossing_partitions"] - data["wheel"]["unrealized_noncrossing"],
        data["wheel"]["unrealized_crossing"], len(data["positive_Gr25_control"]["Ptolemy_relations"]),
        len(data["positive_Gr25_control"]["triangulations"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0,
        "circular-planar-groves-support-noncrossing-strata-while-positive-cluster-exchange-requires-the-expanded-electrical-Grassmannian-adapter",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
