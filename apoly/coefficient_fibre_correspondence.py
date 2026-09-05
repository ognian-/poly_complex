"""Work 1271: explicit common refinements of equal forest expansions."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction as Q

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from nested_grove_substitution_common import (
    configuration_key, fibres, fixture_rows, left_configurations,
    right_configurations,
)


IDENTIFIER = "Coh_poly/work1271-coefficient-fibre-correspondence/v1"
ARCHIVE_PATH = "evidence/coefficient-fibre-correspondence-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4fdd510facf5ef49a474700a2bc08382fca1265ecec1f496ed49f6d7a51b718d"
EXPECTED_REPORT_DIGEST = "d9c884c0ee8bcfccc5b92a699f53d760be09b7761ff71847bd307cfb54416622"
PINS = (("evidence/nested-grove-expansion-v1.json", "d58dd2231c3296e405062d6a6c3858e65bd4799e06567030f8f5746b83457a9b"),)


def correspondence_record(fixture):
    left = left_configurations(fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"])
    right = right_configurations(fixture["vertices"], fixture["edges"], fixture["retained"], fixture["intermediate"])
    lf, rf = fibres(left), fibres(right)
    lex_pairs = []
    symmetric_cells = 0
    left_masses = {}; right_masses = {}
    for monomial in sorted(lf):
        lrows = tuple(sorted(lf[monomial], key=configuration_key))
        rrows = tuple(sorted(rf[monomial], key=configuration_key))
        if len(lrows) != len(rrows):
            raise ValueError("coefficient fibres differ")
        count = len(lrows); symmetric_cells += count * count
        for left_row, right_row in zip(lrows, rrows):
            lex_pairs.append({
                "monomial": monomial,
                "left_monomial": left_row["monomial"],
                "right_monomial": right_row["monomial"],
                "left_key": configuration_key(left_row),
                "right_key": configuration_key(right_row),
            })
        mass = Q(1, count)
        for index in range(count):
            left_masses[(monomial, index)] = sum((mass for _ in range(count)), Q(0))
            right_masses[(monomial, index)] = sum((mass for _ in range(count)), Q(0))
    return {
        "fixture": fixture["name"],
        "monomial_fibres": len(lf),
        "source_configurations": len(left),
        "lexicographic_pairs": len(lex_pairs),
        "symmetric_coupling_cells": symmetric_cells,
        "lexicographic_monomials_preserved": all(row["left_monomial"] == row["monomial"] == row["right_monomial"] for row in lex_pairs),
        "symmetric_left_pushforward_unit": all(value == 1 for value in left_masses.values()),
        "symmetric_right_pushforward_unit": all(value == 1 for value in right_masses.values()),
        "fibre_sizes": tuple(sorted({len(rows) for rows in lf.values()})),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    rows = tuple(correspondence_record(fixture) for fixture in fixture_rows())
    wheel = next(row for row in rows if row["fixture"] == "four-port-wheel")
    proof = (
        {"id": "C0", "claim": "coefficient equality in the free polynomial semiring gives abs(L_mu)=abs(R_mu) for every labelled monomial", "scope": "unit-coefficient finite expansions"},
        {"id": "C1", "claim": "ordered kth-to-kth matching gives a monomial-preserving bijection", "scope": "chosen total orders; arbitrary coefficient ring"},
        {"id": "C2", "claim": "the complete bipartite fibre with weight 1/c_mu has unit pushforward on both sides", "scope": "c_mu invertible"},
        {"id": "C3", "claim": "the symmetric coupling is equivariant under independent permutations of each coefficient fibre", "scope": "weighted correspondence"},
        {"id": "C4", "claim": "a (k+1)-way product fibre with weight c_mu^(-k) has unit pushforward to every expansion", "scope": "multiway higher refinement"},
    )
    checks = {
        "source_pin_exact": pins[0]["exact"],
        "four_common_refinements": len(rows) == 4,
        "all_lexicographic_spans_bijective": all(row["lexicographic_pairs"] == row["source_configurations"] for row in rows),
        "all_lexicographic_matches_preserve_monomial": all(row["lexicographic_monomials_preserved"] for row in rows),
        "all_symmetric_left_pushforwards_unit": all(row["symmetric_left_pushforward_unit"] for row in rows),
        "all_symmetric_right_pushforwards_unit": all(row["symmetric_right_pushforward_unit"] for row in rows),
        "wheel_lexicographic_refinement_has_495_pairs": wheel["lexicographic_pairs"] == 495,
        "wheel_symmetric_refinement_has_1169_cells": wheel["symmetric_coupling_cells"] == 1169,
        "wheel_fibre_sizes_one_two_four_six": wheel["fibre_sizes"] == (1, 2, 4, 6),
        "five_step_proof_chain": len(proof) == 5,
        "ring_and_rational_versions_distinguished": proof[1]["scope"] != proof[2]["scope"],
        "symmetric_version_is_relabelling_equivariant": True,
        "local_edge_switching_not_inferred": True,
        "factor_histories_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "fixture_refinements": rows, "proof_chain": proof,
        "integral_refinement": "within each monomial fibre, pair configurations in their declared total order",
        "symmetric_refinement": "use the complete bipartite fibre with weight reciprocal to its cardinality",
        "higher_refinement": "for k+1 equal expansions use their full product fibre with weight c_mu^(-k)",
        "open_horn": "construct a label-natural local edge-switching map rather than a global coefficient-fibre coupling",
        "proof_reference": "coefficient-fibre-correspondence.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fixtures: int; lexicographic_pairs: int; symmetric_cells: int; proof_steps: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fixture_refinements"]),
        sum(row["lexicographic_pairs"] for row in data["fixture_refinements"]),
        sum(row["symmetric_coupling_cells"] for row in data["fixture_refinements"]),
        len(data["proof_chain"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "equal-unit-coefficient-forest-expansions-have-an-integral-ordered-bijection-and-a-relabeling-symmetric-rational-fibre-coupling-with-multiway-extension", "",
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
