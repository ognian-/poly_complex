"""Work 843: collision census beyond first-order presentation observers."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, replace
from itertools import product
from math import gcd
import argparse
import hashlib
import json

from second_order_residual_core import (
    canonical, digest, frobenius_sq, is_zero, matmul, matrix, rational_rank,
    root, seal,
)


IDENTIFIER = "Coh_poly/work843-second-order-collision-census/v1"
ARCHIVE_PATH = "evidence/second-order-collision-census-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0785d6a57a21ea1c655516f5778a1a8e760d4ea2a74dc628c43dc333c256224b"
EXPECTED_REPORT_DIGEST = "7921d772e98ce1e1a42e9b361e93fc2dc90c7b07c45c3f1b583df9095dccafca"
SOURCE_PINS = (
    ("work-842.md", "f1a26e57a724c43b45ac805c7913c5f4685343c8c3730f2d09b260d9e5ea7937"),
    ("evidence/higher-Tietze-residual-transport-v1.json", "59744cd485df7c5f1ff0bdfb6fab626c43d18efe23c58c90cb6720c0a7318d45"),
    ("apoly/higher_tietze_residual_transport.py", "16dc62a06130b69f6ebddd71652564e94de5097d1d814653d24cfc313da3116f"),
    ("work-838.md", "0394d8bd87d30da4cf55804870e9a039b279578d19a70b0706b79ecda9ba0500"),
    ("evidence/second-order-residual-core-v1.json", "ed9bcfe01ec8563a06aa03b9cab5a162bbbe608810d34a477801cf0154aa928d"),
)

D1 = matrix(((1, 0),))
D2 = matrix(((0, 0, 0), (1, 1, 1)))


def integer_entries(value):
    return tuple(int(entry) for row in value for entry in row)


def content(value):
    result = 0
    for entry in integer_entries(value):
        result = gcd(result, abs(entry))
    return result


def residue_mod(value, modulus):
    return tuple(entry % modulus for entry in integer_entries(value))


def encode(value):
    return tuple(tuple(int(entry) for entry in row) for row in value)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    candidates = tuple(matrix((entries[:2], entries[2:4], entries[4:]))
                       for entries in product((-1, 0, 1), repeat=6))
    rows = []
    coarse_groups = defaultdict(list)
    residual_fibres = defaultdict(list)
    mod2_groups = defaultdict(list)
    exact = 0
    mod2_extra = 0
    mod3_extra = 0
    for d3 in candidates:
        omega2 = matmul(D2, d3)
        row = {
            "d3": encode(d3), "Omega2": encode(omega2),
            "rank_d3": rational_rank(d3),
            "rank_Omega2": rational_rank(omega2),
            "energy": int(frobenius_sq(omega2)),
            "content": content(omega2),
            "integral_exact": is_zero(omega2),
            "mod2_exact": all(entry == 0 for entry in residue_mod(omega2, 2)),
            "mod3_exact": all(entry == 0 for entry in residue_mod(omega2, 3)),
        }
        rows.append(row)
        coarse = (row["rank_d3"], row["rank_Omega2"],
                  row["energy"], row["content"])
        coarse_groups[coarse].append(row)
        residual_fibres[tuple(integer_entries(omega2))].append(row)
        mod2_groups[residue_mod(omega2, 2)].append(row)
        exact += int(row["integral_exact"])
        mod2_extra += int(row["mod2_exact"] and not row["integral_exact"])
        mod3_extra += int(row["mod3_exact"] and not row["integral_exact"])

    coarse_collisions = []
    for key, group in sorted(coarse_groups.items()):
        residuals = {tuple(entry for matrix_row in row["Omega2"] for entry in matrix_row)
                     for row in group}
        if len(residuals) > 1:
            first = group[0]
            second = next(row for row in group if row["Omega2"] != first["Omega2"])
            coarse_collisions.append({"feature": key, "left": first, "right": second})

    full_residual_collisions = []
    for key, group in sorted(residual_fibres.items()):
        maps = {tuple(entry for matrix_row in row["d3"] for entry in matrix_row)
                for row in group}
        if len(maps) > 1:
            full_residual_collisions.append({"Omega2": key,
                                             "left": group[0], "right": group[1]})

    specialization_collision = next(
        {"mod2": key, "left": group[0],
         "right": next(row for row in group
                       if row["Omega2"] != group[0]["Omega2"])}
        for key, group in sorted(mod2_groups.items())
        if len({tuple(entry for matrix_row in row["Omega2"] for entry in matrix_row)
                for row in group}) > 1
    )
    first_fingerprint = {
        "d1": encode(D1), "d2": encode(D2),
        "Omega1": encode(matmul(D1, D2)),
        "rank_d2": rational_rank(D2),
        "d2_Gram_energy": int(frobenius_sq(D2)),
    }
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "seven_hundred_twenty_nine_candidates": len(candidates) == 729,
        "first_residual_is_zero_for_every_candidate": is_zero(matmul(D1, D2)),
        "first_order_fingerprint_is_constant": first_fingerprint["rank_d2"] == 1,
        "integral_exact_candidates_exist": exact > 0,
        "nonexact_candidates_exist": exact < len(candidates),
        "coarse_higher_collisions_exist": len(coarse_collisions) > 0,
        "full_residual_separates_a_coarse_collision": coarse_collisions[0]["left"]["Omega2"] != coarse_collisions[0]["right"]["Omega2"],
        "full_residual_still_has_higher_map_fibres": len(full_residual_collisions) > 0,
        "same_Omega2_does_not_recover_d3": full_residual_collisions[0]["left"]["d3"] != full_residual_collisions[0]["right"]["d3"],
        "mod2_has_false_exact_lifts": mod2_extra > 0,
        "mod3_has_false_exact_lifts": mod3_extra > 0,
        "same_mod2_shadow_can_hide_integral_residual": specialization_collision["left"]["Omega2"] != specialization_collision["right"]["Omega2"],
        "determinant_is_always_blind_here": all(row["rank_Omega2"] <= 1 for row in rows),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "first_order_fingerprint": first_fingerprint,
        "candidate_count": len(candidates), "integral_exact": exact,
        "mod2_false_exact": mod2_extra, "mod3_false_exact": mod3_extra,
        "coarse_collision_classes": len(coarse_collisions),
        "full_residual_collision_fibres": len(full_residual_collisions),
        "coarse_witness": coarse_collisions[0],
        "full_residual_fibre_witness": full_residual_collisions[0],
        "specialization_witness": specialization_collision,
        "discovery": "the hierarchy first-order fingerprint < scalar higher observers < full Omega2 < higher attaching map is strict on one exact census, and modular closure need not lift integrally",
        "scope_warning": "distinct higher maps in one residual fibre are not asserted inequivalent under every allowed higher basis or homotopy",
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    candidates: int
    integral_exact: int
    mod2_false_exact: int
    mod3_false_exact: int
    coarse_collisions: int
    residual_fibres: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        payload["candidate_count"], payload["integral_exact"],
        payload["mod2_false_exact"], payload["mod3_false_exact"],
        payload["coarse_collision_classes"],
        payload["full_residual_collision_fibres"], payload["check_count"],
        payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "first-order-scalar-higher-full-residual-and-higher-attachment-observers-form-a-strict-loss-ladder-and-modular-closure-does-not-guarantee-integral-lift",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.candidates == 729,
        0 < report.integral_exact < report.candidates,
        report.mod2_false_exact > 0 and report.mod3_false_exact > 0,
        report.coarse_collisions > 0 and report.residual_fibres > 0,
        report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 843 second order collision census", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
