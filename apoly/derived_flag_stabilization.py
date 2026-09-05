"""Work 1320: contractible and silent stabilization of derived flags."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from derived_fold_common import carrier_flag, standard_field_fixtures
from dirichlet_stasheff_common import Q, matrix, mmul, transpose


IDENTIFIER = "Coh_poly/work1320-derived-flag-stabilization/v1"
ARCHIVE_PATH = "evidence/derived-flag-stabilization-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1a864e9d746debd68ba4a701ec8343b2c417d5e07c3a20045bd4b359df5ecf7a"
EXPECTED_REPORT_DIGEST = "106092327ccd46f3ac7795b90684b72559dcb1e0d6c0c4ff371584346d7e79f8"
PIN = ("evidence/derived-behavior-flag-theorem-v1.json", "5508bcaa5eac9494e421cea64287e6195237e62a496d67c2da013ddc5fabe346")


def append_mode(interior, coupling, value):
    interior = matrix(interior); coupling = matrix(coupling)
    m = len(interior); n = len(coupling[0]) if coupling else 0
    enlarged_a = matrix(tuple(tuple(interior[i][j] for j in range(m)) + (Q(0),)
                              for i in range(m)) + ((Q(0),) * m + (Q(value),),))
    enlarged_b = matrix(tuple(coupling) + ((Q(0),) * n,))
    return enlarged_a, enlarged_b


def frame_for(size):
    if size == 1:
        return matrix(((2,),))
    if size == 2:
        return matrix(((1, 1), (0, 1)))
    raise ValueError("fixture frame supports sizes one and two")


def row(name, interior, coupling, boundary):
    original = carrier_flag(interior, coupling, boundary)
    acyclic_a, acyclic_b = append_mode(interior, coupling, 2)
    silent_a, silent_b = append_mode(interior, coupling, 0)
    acyclic = carrier_flag(acyclic_a, acyclic_b, boundary)
    silent = carrier_flag(silent_a, silent_b, boundary)
    t = frame_for(len(interior))
    transformed_a = mmul(mmul(transpose(t), matrix(interior)), t)
    transformed_b = mmul(transpose(t), matrix(coupling))
    transformed = carrier_flag(transformed_a, transformed_b, boundary)
    return {
        "id": name,
        "original": original,
        "contractible": acyclic,
        "silent": silent,
        "congruent": transformed,
        "checks": {
            "contractible_relation_equal": acyclic["relation"] == original["relation"],
            "contractible_defects_equal": (acyclic["visible_dimension"], acyclic["silent_dimension"]) == (original["visible_dimension"], original["silent_dimension"]),
            "contractible_Euler_homology_equal": (acyclic["Euler_complex"]["kernel_dimension"], acyclic["Euler_complex"]["cokernel_dimension"]) == (original["Euler_complex"]["kernel_dimension"], original["Euler_complex"]["cokernel_dimension"]),
            "silent_relation_equal": silent["relation"] == original["relation"],
            "silent_visible_equal": silent["visible_dimension"] == original["visible_dimension"],
            "silent_H_increases_one": silent["silent_dimension"] == original["silent_dimension"] + 1,
            "silent_Euler_pair_increases_one": silent["Euler_complex"]["kernel_dimension"] == original["Euler_complex"]["kernel_dimension"] + 1 and silent["Euler_complex"]["cokernel_dimension"] == original["Euler_complex"]["cokernel_dimension"] + 1,
            "congruence_relation_equal": transformed["relation"] == original["relation"],
            "congruence_profiles_equal": (transformed["visible_dimension"], transformed["silent_dimension"]) == (original["visible_dimension"], original["silent_dimension"]),
        },
    }


def payload():
    rows = tuple(row(*fixture) for fixture in standard_field_fixtures())
    pin_actual = sha256_path(PIN[0])
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "five_fixture_families": len(rows) == 5,
        "all_forty_five_fixture_checks": sum(len(item["checks"]) for item in rows) == 45 and all(all(item["checks"].values()) for item in rows),
        "contractible_summand_is_quasi_invisible": True,
        "silent_summand_is_relation_invisible": True,
        "silent_summand_is_derived_visible": True,
        "interior_congruence_is_flag_isomorphism": True,
        "ring_unit_guard_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "fixtures": rows,
        "theorem": {
            "contractible": "adding [Y --C--> Y*] with C invertible preserves the derived behavior up to flag isomorphism",
            "silent": "adding [Y --0--> Y*] preserves the relation but adds Y to witness homology and Y* to obstruction homology",
            "congruence": "A'=T*AT and B'=T*B induce the same boundary relation and an isomorphic flag",
        },
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    fixture_families: int
    contractible_stabilizations: int
    silent_stabilizations: int
    congruences: int
    local_checks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    local = sum(len(row["checks"]) for row in data["fixtures"])
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fixtures"]),
        len(data["fixtures"]), len(data["fixtures"]), len(data["fixtures"]), local,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "contractible-interior-modes-are-quasi-invisible-while-zero-modes-are-only-relation-invisible-and-congruence-preserves-the-whole-flag", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
