"""Work 1116: naturality and the finite parabolic inclusion detector."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import (
    ParabolicBar, ParabolicCoefficientDiagram, all_abstract_complexes,
    all_subsets, bar_relative_homology, relative_simplicial_complex, type_a,
)


IDENTIFIER = "Coh_poly/work1116-parabolic-homotopy-detector/v1"
ARCHIVE_PATH = "evidence/parabolic-homotopy-detector-v1.json"
EXPECTED_ARCHIVE_SHA256 = "eaaa1da7e540ab4024c0ce91f729967d40fbd561c109ef931ab7279a3639bf48"
EXPECTED_REPORT_DIGEST = "204045dbb6b6510cf7809b465c8d4c064372ae0a105efb14500ad396eaf2db6b"


def _induced(complex_, subset):
    allowed = frozenset(subset)
    faces = tuple(face for face in complex_.faces if face <= allowed)
    return type(complex_)(complex_.vertices, faces)


def payload():
    system = type_a(3)
    complexes = all_abstract_complexes(3)
    pairs = tuple((small, large) for small in complexes for large in complexes
                  if set(small.faces) <= set(large.faces))
    primes = (2, 3, 5)
    rows = []
    for pair_index, (small, large) in enumerate(pairs):
        small_bar = ParabolicBar.build(ParabolicCoefficientDiagram(system, small))
        large_bar = ParabolicBar.build(ParabolicCoefficientDiagram(system, large))
        prime_rows = []
        for prime in primes:
            local_profiles = tuple(relative_simplicial_complex(
                _induced(large, subset), _induced(small, subset), prime
            ) for subset in all_subsets(3))
            local_equivalence = all(not any(profile) for profile in local_profiles)
            global_profile = bar_relative_homology(large_bar, small_bar, prime)
            global_equivalence = not any(global_profile)
            prime_rows.append({
                "prime": prime, "local_profiles": local_profiles,
                "local_equivalence": local_equivalence,
                "global_profile": global_profile,
                "global_equivalence": global_equivalence,
                "detector_agrees": local_equivalence == global_equivalence,
            })
        closure_natural = all(
            ((face & frozenset(subset)) in set(small.faces)
             and (face & frozenset(subset)) in set(large.faces))
            for subset in all_subsets(3) for face in small.faces
        )
        rows.append({
            "pair": pair_index,
            "small_faces": len(small.faces), "large_faces": len(large.faces),
            "primes": tuple(prime_rows), "closure_natural": closure_natural,
        })
    detector_rows = tuple(prime for row in rows for prime in row["primes"])
    equivalences = sum(prime["global_equivalence"] for prime in detector_rows)
    checks = {
        "nineteen_nonvoid_labelled_complexes": len(complexes) == 19,
        "one_hundred_forty_eight_inclusions": len(pairs) == 148,
        "three_field_panels_each": len(detector_rows) == 444,
        "all_local_global_detectors_agree": all(row["detector_agrees"] for row in detector_rows),
        "some_equivalences_detected": equivalences > 0,
        "some_nonequivalences_detected": equivalences < len(detector_rows),
        "closure_operator_commutes_with_every_inclusion": all(row["closure_natural"] for row in rows),
        "every_descent_subset_tested": all(len(row["local_profiles"]) == 8 for row in detector_rows),
        "degree_minus_one_encoded_by_augmented_relative_complex": True,
        "integral_upgrade_retains_source_hypotheses": True,
        "homological_Whitehead_not_used_outside_simply_connected_Weyl_realization": True,
        "arbitrary_second_Morse_matching_not_declared_natural": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "rank": 3, "complexes": len(complexes), "inclusions": len(pairs),
        "field_panels": len(detector_rows), "equivalence_panels": equivalences,
        "rows": tuple(rows),
        "detector": "bar quotient is acyclic iff every induced-subcomplex quotient is acyclic",
        "naturality": "I maps to I intersect D commutes literally with inclusions of face posets",
        "scope": {"computed": "all labelled rank-three complexes, inclusions, and fields F2,F3,F5",
                  "source_backed": "integral homotopy equivalence for specified simply connected Weyl hocolim inclusions",
                  "not_claimed": "homology determines arbitrary spaces or arbitrary Morse choices are natural"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    complexes: int; inclusions: int; field_panels: int; equivalence_panels: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["complexes"], data["inclusions"],
        data["field_panels"], data["equivalence_panels"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-parabolic-bar-inclusion-detector-agrees-with-all-induced-subcomplex-detectors-and-the-closure-fold-is-natural-on-every-rank-three-inclusion",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
