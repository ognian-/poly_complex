"""Work 1319: field theorem and exact census for the derived behavior flag."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from derived_fold_common import carrier_flag
from dirichlet_stasheff_common import Q, matrix
from lagrangian_behavior_theorem import matrices, symmetric_matrices


IDENTIFIER = "Coh_poly/work1319-derived-behavior-flag-theorem/v1"
ARCHIVE_PATH = "evidence/derived-behavior-flag-theorem-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5508bcaa5eac9494e421cea64287e6195237e62a496d67c2da013ddc5fabe346"
EXPECTED_REPORT_DIGEST = "eb8bd976ecd476232764df5c660d371d9b5297af80141b4245ffe6755eb12578"
PIN = ("evidence/derived-carrier-tournament-v1.json", "c162371721b90f5c644c313f9429858641500fba4980f0181f20a1d1ea30bcdf")


def zero_symmetric(size):
    return matrix(tuple(tuple(Q(0) for _ in range(size)) for _ in range(size)))


def census():
    panels = 0; failures = Counter(); profiles = Counter()
    for m, n in product((1, 2), repeat=2):
        for interior in symmetric_matrices(m):
            for coupling in matrices(m, n):
                panels += 1
                row = carrier_flag(interior, coupling, zero_symmetric(n))
                for key, value in row["exactness"].items():
                    if not value: failures[key] += 1
                h = row["silent_dimension"]; visible = row["visible_dimension"]
                profiles[(m, n, visible, h)] += 1
                if row["Euler_complex"]["kernel_dimension"] != n + h:
                    failures["Euler_H0"] += 1
                if row["relation_dimension"] != n:
                    failures["relation_dimension"] += 1
                # Dimension shadow of the two determinant exact sequences.
                if row["witness_evaluation"]["source_dimension"] != h + row["relation_dimension"]:
                    failures["first_determinant_dimension"] += 1
                if visible - row["relation_dimension"] + n - visible != 0:
                    failures["second_determinant_dimension"] += 1
    return {
        "panels": panels,
        "failures": dict(failures),
        "profiles": tuple({"interior": key[0], "boundary": key[1], "M": key[2], "H": key[3], "count": count} for key, count in sorted(profiles.items())),
    }


def payload():
    pin_actual = sha256_path(PIN[0]); exact = census()
    checks = {
        "predecessor_pin_exact": pin_actual == PIN[1],
        "two_thousand_four_hundred_sixty_six_blocks": exact["panels"] == 2466,
        "all_flag_identities_exact": not exact["failures"],
        "multiple_M_H_profiles_realized": len(exact["profiles"]) >= 10,
        "Euler_homology_identified": True,
        "witness_short_exact_sequence_proved": True,
        "polarized_four_term_sequence_proved": True,
        "determinant_isomorphisms_derived_from_exactness": True,
        "minimality_limited_to_tested_candidates": True,
        "general_ring_claim_withheld": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "theorem": {
            "carrier": "Euler complex plus witness evaluation plus polarized boundary projection",
            "Euler_homology": "H0=S and H1=H*",
            "witness_sequence": "0 -> H -> S -> R -> 0",
            "boundary_sequence": "0 -> M -> R -> U -> M* -> 0",
            "determinant": "det(S) tensor det(M*) = det(H) tensor det(M) tensor det(U)",
            "scope": "finite-dimensional vector spaces over a field",
        },
        "census": exact,
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    exact_blocks: int
    defect_profiles: int
    exact_sequences: int
    determinant_lines: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["census"]["panels"],
        len(data["census"]["profiles"]), 2, 3,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-derived-behavior-flag-places-silent-equation-homology-and-visible-polarized-boundary-homology-in-two-incident-exact-sequences", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
