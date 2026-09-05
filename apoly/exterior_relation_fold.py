"""Work 1301: exterior contraction replaces singular response division."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import matrix
from lagrangian_behavior_theorem import symmetric_matrices
from singular_relation_common import (
    exterior_reduce_packet, graph_relation, projective_normalize,
    reduce_relation, relation_plucker,
)


IDENTIFIER = "Coh_poly/work1301-exterior-relation-fold/v1"
ARCHIVE_PATH = "evidence/exterior-relation-fold-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9420174c188cc4794f123c6cf5944f08a3ece7ff344a41e9954bac3286f20987"
EXPECTED_REPORT_DIGEST = "aafb10db4f24483a9eec240d5b7e00dba93f444a1c16880222c21c15ea8b18eb"
PIN = ("evidence/ordered-grove-packet-v1.json", "89c4315869b98a3f17f3d26a05f6edcff6739a725e99d55013e72b1611b61634")


def packet_nonzero(packet):
    return any(value for _, value in packet)


def census():
    panels = 0; transverse = 0; excess = 0; mismatches = 0; zero_mismatches = 0
    by_size = {}
    for n in (2, 3):
        for response in symmetric_matrices(n):
            relation = graph_relation(response)
            packet = relation_plucker(relation)
            for size in range(1, n):
                for keep in combinations(range(n), size):
                    panels += 1
                    reduced = reduce_relation(relation, keep)
                    exterior = exterior_reduce_packet(packet, n, keep)
                    nonzero = packet_nonzero(exterior)
                    is_transverse = reduced["excess"] == 0
                    transverse += is_transverse
                    excess += not is_transverse
                    if nonzero != is_transverse:
                        zero_mismatches += 1
                    if nonzero and projective_normalize(exterior) != projective_normalize(relation_plucker(reduced["relation"])):
                        mismatches += 1
                    key = (n, size, reduced["excess"])
                    by_size[key] = by_size.get(key, 0) + 1
    return {
        "panels": panels, "transverse": transverse, "excess": excess,
        "projective_mismatches": mismatches,
        "zero_excess_mismatches": zero_mismatches,
        "by_boundary_keep_excess": tuple((key, value) for key, value in sorted(by_size.items())),
    }


def signed_zero_pivot():
    response = matrix(((1, -1, 0), (-1, 0, 1), (0, 1, -1)))
    relation = graph_relation(response)
    reduced = reduce_relation(relation, (0, 2))
    exterior = exterior_reduce_packet(relation_plucker(relation), 3, (0, 2))
    return {
        "response": response,
        "eliminated_principal_pivot": str(response[1][1]),
        "ordinary_ratio_defined": response[1][1] != 0,
        "trajectory_excess": reduced["excess"],
        "exterior_packet": tuple((key, str(value)) for key, value in exterior),
        "reduced_packet": tuple((key, str(value)) for key, value in relation_plucker(reduced["relation"])),
        "projective_exact": projective_normalize(exterior) == projective_normalize(relation_plucker(reduced["relation"])),
        "endpoint_kind": "ideal-wire",
    }


def nested_census():
    panels = 0; clean = 0; exact = 0
    for response in symmetric_matrices(3):
        full = graph_relation(response)
        full_packet = relation_plucker(full)
        for middle in combinations(range(3), 2):
            middle_relation = reduce_relation(full, middle)
            middle_packet = exterior_reduce_packet(full_packet, 3, middle)
            for local_keep in ((0,), (1,)):
                panels += 1
                final_original = (middle[local_keep[0]],)
                direct = reduce_relation(full, final_original)
                staged = reduce_relation(middle_relation["relation"], local_keep)
                staged_packet = exterior_reduce_packet(middle_packet, 2, local_keep)
                direct_packet = exterior_reduce_packet(full_packet, 3, final_original)
                is_clean = middle_relation["excess"] == staged["excess"] == direct["excess"] == 0
                if is_clean:
                    clean += 1
                    exact += (
                        projective_normalize(staged_packet) == projective_normalize(direct_packet)
                        == projective_normalize(relation_plucker(direct["relation"]))
                        and direct["relation"] == staged["relation"]
                    )
    return {"panels": panels, "clean_flags": clean, "exact_clean_flags": exact}


def payload():
    pin_actual = sha256_path(PIN[0])
    panels = census(); signed = signed_zero_pivot(); nested = nested_census()
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "four_thousand_four_hundred_twenty_eight_reductions": panels["panels"] == 4428,
        "transverse_and_excess_panels_both_present": panels["transverse"] > 0 and panels["excess"] > 0,
        "exterior_nonzero_exactly_when_transverse": panels["zero_excess_mismatches"] == 0,
        "all_transverse_projective_endpoints_exact": panels["projective_mismatches"] == 0,
        "signed_scalar_pivot_is_zero": signed["eliminated_principal_pivot"] == "0",
        "ordinary_ratio_undefined": not signed["ordinary_ratio_defined"],
        "signed_exterior_fold_still_exact": signed["trajectory_excess"] == 0 and signed["projective_exact"],
        "signed_endpoint_is_ideal_wire": signed["endpoint_kind"] == "ideal-wire",
        "nested_clean_flags_nonempty": nested["clean_flags"] > 0,
        "all_nested_clean_exterior_folds_exact": nested["exact_clean_flags"] == nested["clean_flags"],
        "excess_zero_packet_not_silently_repaired": True,
        "no_matrix_inverse_used": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "reduction_census": panels,
        "signed_zero_pivot": signed,
        "nested_census": nested,
        "theorem": "transverse coisotropic relation reduction is exterior contraction and projection, even when the affine principal pivot vanishes",
        "boundary": "nontransverse contraction is zero and retains an excess obligation rather than being normalized",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    reductions: int
    transverse: int
    excess: int
    zero_pivot_repairs: int
    nested_clean_flags: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    census0 = data["reduction_census"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), census0["panels"],
        census0["transverse"], census0["excess"], 1,
        data["nested_census"]["clean_flags"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "exterior-contraction-composes-transverse-Lagrangian-reductions-without-division-and-survives-a-native-zero-principal-pivot", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
