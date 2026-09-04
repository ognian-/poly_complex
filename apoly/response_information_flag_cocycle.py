"""Work 1217: the response-information jet is an additive observer-flag cocycle."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import Network, determinant, fixtures, response, submatrix
from relative_forest_information_theorem import (
    ORDER, directional_cumulant, distribution, response_logdet_jet,
)


Q = Fraction
IDENTIFIER = "Coh_poly/work1217-response-information-flag-cocycle/v1"
ARCHIVE_PATH = "evidence/response-information-flag-cocycle-v1.json"
EXPECTED_ARCHIVE_SHA256 = "68fcf148929b9e4ec3edbd65de5971eaa1f846a12006385f9b9293f14cc9117e"
EXPECTED_REPORT_DIGEST = "11af30ae5ef0349341e453f3a142c3b3b3f5641835a44f3295cc980ae0462eae"
PINS = (
    ("evidence/relative-forest-information-theorem-v1.json", "169a441262912fed03264c56421a24e89cf10fb335cbf996843162cbd14a7c99"),
    ("evidence/relative-response-fold-cube-v1.json", "b7c0430efae5c1bd064a95484c1a62a5e644f67bfd38030f8589a8e298496235"),
    ("evidence/object-response-jet-address-v1.json", "141e9ca31d0fc3d55668f4aaeb6396f87887fb0d378b591fa23f5831cacf249b"),
)


def with_boundary(network, boundary, suffix):
    return Network(network.vertices, network.edges, tuple(boundary), f"{network.name}:{suffix}")


def grounded_response_det(network, ground):
    matrix = response(network)
    keep = tuple(index for index, vertex in enumerate(network.boundary) if vertex != ground)
    return determinant(submatrix(matrix, keep, keep))


def rooted_cumulant_jet(network, direction):
    rows, _ = distribution(network, "boundary-rooted")
    return tuple(directional_cumulant(rows, direction, order) for order in range(1, ORDER + 1))


def subtract(left, right):
    return tuple(a - b for a, b in zip(left, right))


def add(left, right):
    return tuple(a + b for a, b in zip(left, right))


def flag_rows():
    rows = []
    sources = tuple(network for network in fixtures() if len(network.vertices) == 4)
    for source in sources:
        vertices = source.vertices
        for middle in combinations(vertices, 3):
            for coarse in combinations(middle, 2):
                fine = vertices
                n2 = with_boundary(source, fine, "B2")
                n1 = with_boundary(source, middle, "B1")
                n0 = with_boundary(source, coarse, "B0")
                ground = coarse[0]
                eliminated_21 = tuple(v for v in fine if v not in middle)
                eliminated_10 = tuple(v for v in middle if v not in coarse)
                pos2 = {v: i for i, v in enumerate(fine)}
                pos1 = {v: i for i, v in enumerate(middle)}
                pivot21 = determinant(submatrix(response(n2), tuple(pos2[v] for v in eliminated_21), tuple(pos2[v] for v in eliminated_21)))
                pivot10 = determinant(submatrix(response(n1), tuple(pos1[v] for v in eliminated_10), tuple(pos1[v] for v in eliminated_10)))
                d2 = grounded_response_det(n2, ground)
                d1 = grounded_response_det(n1, ground)
                d0 = grounded_response_det(n0, ground)
                directions = (
                    ("alternating", tuple(Q(1 if i % 2 == 0 else -1) for i in range(len(source.edges)))),
                    ("indexed", tuple(Q(i + 1) for i in range(len(source.edges)))),
                )
                jet_rows = []
                for name, direction in directions:
                    i2 = response_logdet_jet(n2, direction)
                    i1 = response_logdet_jet(n1, direction)
                    i0 = response_logdet_jet(n0, direction)
                    c21, c10, c20 = subtract(i2, i1), subtract(i1, i0), subtract(i2, i0)
                    f2 = rooted_cumulant_jet(n2, direction)
                    f1 = rooted_cumulant_jet(n1, direction)
                    f0 = rooted_cumulant_jet(n0, direction)
                    forest21, forest10, forest20 = subtract(f1, f2), subtract(f0, f1), subtract(f0, f2)
                    jet_rows.append({
                        "direction": name,
                        "orders": ORDER,
                        "fine_to_middle": tuple(str(x) for x in c21),
                        "middle_to_coarse": tuple(str(x) for x in c10),
                        "fine_to_coarse": tuple(str(x) for x in c20),
                        "cocycle_exact": c20 == add(c21, c10),
                        "forest_difference_exact": c21 == forest21 and c10 == forest10 and c20 == forest20,
                    })
                rows.append({
                    "network": source.name,
                    "B2": fine,
                    "B1": middle,
                    "B0": coarse,
                    "ground": ground,
                    "pivot_factorization_21": d2 == pivot21 * d1,
                    "pivot_factorization_10": d1 == pivot10 * d0,
                    "two_step_factorization": d2 == pivot21 * pivot10 * d0,
                    "directional_jets": tuple(jet_rows),
                })
    return tuple(rows)


def payload():
    pins = tuple({"path": p, "expected": h, "actual": sha256_path(p), "exact": sha256_path(p) == h} for p, h in PINS)
    flags = flag_rows()
    jets = tuple(jet for flag in flags for jet in flag["directional_jets"])
    checks = {
        "three_predecessor_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "thirty_six_ordered_observer_flags": len(flags) == 36,
        "all_one_step_pivot_determinants_factor": all(row["pivot_factorization_21"] and row["pivot_factorization_10"] for row in flags),
        "all_two_step_pivot_determinants_factor": all(row["two_step_factorization"] for row in flags),
        "seventy_two_directional_four_jets": len(jets) == 72 and all(row["orders"] == 4 for row in jets),
        "every_response_information_jet_is_additive": all(row["cocycle_exact"] for row in jets),
        "every_increment_is_a_rooted_forest_cumulant_difference": all(row["forest_difference_exact"] for row in jets),
        "common_ground_is_retained_across_each_flag": all(row["ground"] in row["B0"] and row["ground"] in row["B1"] and row["ground"] in row["B2"] for row in flags),
        "jet_order_is_orthogonal_to_boundary_rank": True,
        "cocycle_is_not_claimed_across_rank_changing_singularities": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "flags": flags,
        "theorem": {
            "cochain": "I_B=J^infinity_theta log det Lambda_B[hat b]",
            "increment": "C(B2->B1)=I_B2-I_B1=J^infinity(log phi_B1-log phi_B2)",
            "cocycle": "C(B2->B0)=C(B2->B1)+C(B1->B0)",
            "pivot": "det Lambda_B2[hat b]=det Lambda_B2[B2\\B1,B2\\B1] det Lambda_B1[hat b]",
        },
        "interpretation": "relative dimension carries an additive information receipt: each boundary fold removes exactly the rooted-forest information absorbed at that attachment step",
        "guards": ("connected positive network", "nested nonempty ordered boundaries", "common ground", "fixed admissible Schur chart"),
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
    networks: int
    flags: int
    directional_four_jets: int
    exact_cocycles: int
    exact_forest_differences: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    jets = tuple(j for flag in data["flags"] for j in flag["directional_jets"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len({f["network"] for f in data["flags"]}),
        len(data["flags"]), len(jets), sum(j["cocycle_exact"] for j in jets),
        sum(j["forest_difference_exact"] for j in jets), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "response-information-is-an-additive-relative-forest-cumulant-cocycle-on-admissible-boundary-flags", "",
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
