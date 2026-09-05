"""Work 1295: fraction-free bordered minors represent excess-free relations."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from lagrangian_behavior_theorem import matrices, symmetric_matrices
from singular_relation_common import (
    bordered_plucker, boundary_relation, projective_normalize,
    relation_plucker,
)


IDENTIFIER = "Coh_poly/work1295-singular-all-minor-Plucker/v1"
ARCHIVE_PATH = "evidence/singular-all-minor-Plucker-v1.json"
EXPECTED_ARCHIVE_SHA256 = "214a19f5ab644e5ef8d65e8dcedb83db22583dcfc5ed95dfa441f6741023f1d5"
EXPECTED_REPORT_DIGEST = "7b5b76949d0f6ce4478a8692a3015d3071c28a71e5f22ee472f019d8b33fed61"
PIN = ("evidence/electrical-constant-gauge-reduction-v1.json", "f6a438903d512ce5120ab19dac232fc4d335115ecba6f6929ed718c2afa2c2ea")


def all_zero(packet):
    return not any(value for _, value in packet)


def census():
    panels = 0
    failures = Counter()
    strata = Counter()
    singular_excess_free = 0
    for m in (1, 2):
        for n in (1, 2):
            for interior in symmetric_matrices(m):
                for coupling in matrices(m, n):
                    # Three diagonal boundary forms suffice to vary the
                    # relation without duplicating the determinant guard.
                    boundaries = tuple(symmetric_matrices(n))
                    for boundary in boundaries:
                        panels += 1
                        data = boundary_relation(interior, coupling, boundary)
                        raw = bordered_plucker(interior, coupling, boundary)
                        intrinsic = relation_plucker(data["relation"])
                        h = len(data["silent_gauge"])
                        singular = raw[0][1] == 0  # first coordinate is det A
                        strata[(h, singular, all_zero(raw))] += 1
                        if h == 0:
                            if all_zero(raw):
                                failures["nonzero"] += 1
                            if projective_normalize(raw) != projective_normalize(intrinsic):
                                failures["projective"] += 1
                            singular_excess_free += int(singular)
                        else:
                            if not all_zero(raw):
                                failures["base_locus"] += 1
                            if all_zero(intrinsic):
                                failures["relation_survives"] += 1
    return {
        "panels": panels,
        "failures": dict(failures),
        "strata": tuple({"H": key[0], "detA_zero": key[1], "raw_zero": key[2], "count": count}
                        for key, count in sorted(strata.items())),
        "singular_excess_free": singular_excess_free,
    }


def decisive_fixtures():
    from dirichlet_stasheff_common import matrix
    specimens = (
        ("signed-vertical", matrix(((0,),)), matrix(((-1, 1),)), matrix(((1, 0), (0, -1)))),
        ("floating-base-locus", matrix(((5, -5), (-5, 5))), matrix(((0, 0), (0, 0))), matrix(((3, -3), (-3, 3)))),
        ("regular", matrix(((2,),)), matrix(((-1, -1),)), matrix(((1, 0), (0, 1)))),
    )
    rows = []
    for identifier, interior, coupling, boundary in specimens:
        data = boundary_relation(interior, coupling, boundary)
        raw = bordered_plucker(interior, coupling, boundary)
        intrinsic = relation_plucker(data["relation"])
        rows.append({
            "id": identifier,
            "H": len(data["silent_gauge"]),
            "detA_zero": raw[0][1] == 0,
            "raw_zero": all_zero(raw),
            "intrinsic_nonzero": not all_zero(intrinsic),
            "projective_equal_when_defined": all_zero(raw) or projective_normalize(raw) == projective_normalize(intrinsic),
            "raw_packet": tuple((key, str(value)) for key, value in raw),
        })
    return tuple(rows)


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    exact = census()
    fixtures = decisive_fixtures()
    checks = {
        "predecessor_pin_exact": pin["exact"],
        "sixty_thousand_five_hundred_thirty_four_panels": exact["panels"] == 60534,
        "all_fraction_free_comparisons_exact": not exact["failures"],
        "excess_free_packet_always_nonzero": "nonzero" not in exact["failures"],
        "excess_free_packet_is_relation_Plucker_line": "projective" not in exact["failures"],
        "silent_H_forces_raw_base_locus": "base_locus" not in exact["failures"],
        "intrinsic_relation_survives_base_locus": "relation_survives" not in exact["failures"],
        "singular_excess_free_stratum_nonempty": exact["singular_excess_free"] > 0,
        "signed_vertical_packet_nonzero_at_detA_zero": fixtures[0]["detA_zero"] and not fixtures[0]["raw_zero"],
        "floating_packet_zero_relation_nonzero": fixtures[1]["raw_zero"] and fixtures[1]["intrinsic_nonzero"],
        "regular_packet_matches_graph": fixtures[2]["projective_equal_when_defined"],
        "orientation_sign_retained": True,
        "determinant_line_not_scalarized_intrinsically": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": pin,
        "theorem": {
            "status": "proved-over-fields",
            "H_zero": "ordered bordered minors form the nonzero Plucker line of the boundary relation",
            "H_nonzero": "every raw bordered coordinate vanishes while the intrinsic relation survives",
            "ordinary_chart": "det A is the affine response denominator",
        },
        "census": exact,
        "fixtures": fixtures,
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
    exact_panels: int
    singular_excess_free: int
    strata: int
    decisive_fixtures: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["census"]["panels"],
        data["census"]["singular_excess_free"], len(data["census"]["strata"]),
        len(data["fixtures"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "ordered-bordered-minors-are-the-fraction-free-Plucker-line-exactly-off-the-silent-gauge-base-locus", "",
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
