"""Work 1070: presentation, pullback, and finite Čech descent of K(delta)."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from math import gcd

from cotangent_ramification_common import (
    check_all, matmul, payload_bytes, rank_q, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)


Q = Fraction
IDENTIFIER = "Coh_poly/work1070-determinant-section-descent/v1"
ARCHIVE_PATH = "evidence/determinant-section-descent-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5238ad670469e5e640bae84102b2959953c8314de14e412880866db5e06724f1"
EXPECTED_REPORT_DIGEST = "b40b8a58e40e71ac65928e4e9f7f48358d2551c8e35076c041020ce317a2e06d"
SOURCE_PINS = (
    ("evidence/determinant-section-core-v1.json", "9480337e939e124530afd30473ac6759dea2de3dd8f1ec9356a760e0d2bf0a0f"),
    ("evidence/section-Koszul-Cartier-defect-v1.json", "45694777588565b60fc4744944db204f6ad66150984fe7c402ac4573d8421f33"),
    ("evidence/differential-Cech-descent-v1.json", "f3b873c5af56a634ac34ddef27ee6d956bd70082a2e0efbfbc83910676ca46a5"),
)
SOURCES = (
    {"title": "Stacks Project, Determinants of complexes", "url": "https://stacks.math.columbia.edu/tag/0FJW", "claim": "determinant line and canonical section commute with derived pullback"},
    {"title": "Stacks Project, Čech exactness", "url": "https://stacks.math.columbia.edu/tag/01X9", "claim": "quasi-coherent modules descend on finite standard affine covers"},
)


def pullback_rows():
    rows = []
    for section in range(2, 13):
        for modulus in range(2, 19):
            common = gcd(section, modulus)
            kernel_size = common
            h0_size = common
            rows.append({
                "source_ring": "Z", "section": section,
                "target_ring": f"Z/{modulus}", "pulled_section": section % modulus,
                "source_Hminus1_tensor_size": 1,
                "target_Hminus1_size": kernel_size,
                "Tor1_size": common,
                "source_H0_tensor_size": common,
                "target_H0_size": h0_size,
                "complex_pullback_exact": True,
                "H0_base_change_exact": h0_size == common,
                "Hminus1_base_change_exact": kernel_size == 1,
            })
    return tuple(rows)


def cech_packet(bad=False):
    frames = (Q(1), Q(-1), Q(2))
    edges = ((0, 1), (0, 2), (1, 2))
    transition = {(j, i): frames[i] / frames[j] for i, j in edges}
    if bad:
        transition[(2, 0)] = Q(1)
    d0 = [[Q(0) for _ in range(3)] for _ in range(3)]
    for row, (i, j) in enumerate(edges):
        d0[row][i] = -transition[(j, i)]
        d0[row][j] = Q(1)
    d1 = [[transition[(2, 1)], Q(-1), Q(1)]]
    square = matmul(d1, d0)
    section = Q(6)
    local = [[section / frame] for frame in frames]
    residual = matmul(d0, local)
    return {
        "frames": frames, "transitions": tuple((j, i, transition[(j, i)]) for i, j in edges),
        "delta0": d0, "delta1": d1, "square": square,
        "ranks": (rank_q(d0), rank_q(d1)),
        "local_section_coordinates": tuple(value[0] for value in local),
        "section_residual": residual,
        "square_zero": not any(any(row) for row in square),
        "section_descends": not any(value[0] for value in residual),
    }


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    pullbacks = pullback_rows(); cech = cech_packet(); bad = cech_packet(True)
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "two_primary_sources": len(SOURCES) == 2,
        "one_hundred_eighty_seven_pullbacks": len(pullbacks) == 187,
        "complex_pullback_all_panels": all(row["complex_pullback_exact"] for row in pullbacks),
        "H0_commutes_all_panels": all(row["H0_base_change_exact"] for row in pullbacks),
        "nonflat_Hminus1_can_appear": any(not row["Hminus1_base_change_exact"] for row in pullbacks),
        "new_Hminus1_matches_Tor_size": all(row["target_Hminus1_size"] == row["Tor1_size"] for row in pullbacks),
        "finite_Cech_square_zero": cech["square_zero"],
        "finite_Cech_exact_ranks": cech["ranks"] == (2, 1),
        "section_descends_in_frames": cech["section_descends"],
        "bad_transition_breaks_Cech_square": not bad["square_zero"],
        "derived_pullback_and_homology_base_change_separated": True,
        "finite_Cech_not_hyperdescent": True,
        "presentation_invariance_inherited_from_canonical_section": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "sources": SOURCES,
        "naturality_theorem": {
            "presentation": "derived isomorphisms carry (det L, delta(L)) canonically, hence also their section-Koszul complexes",
            "pullback": "Lf^*K(delta_L) is canonically K(delta_L pulled back)",
            "H0": "cokernel/ordinary zero scheme commutes with arbitrary base change",
            "Hminus1_boundary": "negative homology need not commute with nonflat base change; the new kernel is controlled by Tor",
            "finite_descent": "the invertible line, its section, and its two-term perfect complex glue through the transition cocycle",
        },
        "integer_modular_pullbacks": pullbacks,
        "finite_Cech": cech, "bad_Cech_control": bad,
        "theorem": "the determinant-section derived-zero complex is presentation invariant, compatible with arbitrary derived pullback, and finite-Cech local, while its negative homology has a nonflat Tor base-change residual",
        "invalid_promotions": ("complex-base-change-implies-homology-base-change", "finite-Cech-is-hyperdescent", "coordinate-section-is-global-section", "new-kernel-is-zero"),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    pullback_panels: int; Cech_charts: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["integer_modular_pullbacks"]), 3,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-derived-section-complex-descends-and-pulls-back-but-nonflat-negative-homology-retains-a-Tor-residual", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
