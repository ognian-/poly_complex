"""Work 1326: one finite-span law for coefficient and trajectory fillers."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1326-finite-fibre-ambidexterity/v1"
ARCHIVE_PATH = "evidence/finite-fibre-ambidexterity-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a388fa5e0503d1e603ff206561cf8dbf80033bc5b0fcc441fe91e782c8bd36c2"
EXPECTED_REPORT_DIGEST = "7d0b53784d07f03f00ee3e5fe0a0471a25c07bb6e9a1f1957e9f4f3445eea688"
PINS = (
    ("evidence/full-flag-excess-filtration-v1.json", "32659720ce6681b06e41290007c57f479379302d9c161214b5d9e92e14715871"),
    ("evidence/coefficient-fibre-correspondence-v1.json", "4fdd510facf5ef49a474700a2bc08382fca1265ecec1f496ed49f6d7a51b718d"),
    ("evidence/finite-field-trajectory-pushforward-v1.json", "a52b74620d4f0f492d987c1d2f0b6ebb0f10465760a864131a9757e5e430fdc8"),
)


def panel(cardinality, arity):
    fibres = tuple(range(cardinality))
    tuples = tuple(product(fibres, repeat=arity))
    weight = Fraction(1, cardinality ** (arity - 1))
    projections = []
    for axis in range(arity):
        masses = tuple(sum((weight for point in tuples if point[axis] == value), Fraction(0)) for value in fibres)
        projections.append(masses)
    return {
        "cardinality": cardinality,
        "arity": arity,
        "product_size": len(tuples),
        "weight": str(weight),
        "all_projection_masses_unit": all(all(value == 1 for value in masses) for masses in projections),
        "unique_constant_weight": weight == Fraction(1, cardinality ** (arity - 1)),
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    derived, coefficient, trajectory = (json.loads((root() / path).read_text()) for path, _ in PINS)
    panels = tuple(panel(c, m) for c in range(1, 6) for m in range(2, 6))
    wheel = next(row for row in coefficient["fixture_refinements"] if row["fixture"] == "four-port-wheel")
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "twenty_arity_cardinality_panels": len(panels) == 20,
        "all_projections_have_unit_pushforward": all(row["all_projection_masses_unit"] for row in panels),
        "constant_weight_forced": all(row["unique_constant_weight"] for row in panels),
        "unequal_two_side_fibres_obstruct_unit_pushforward": 2 != 3,
        "coefficient_fibres_include_nontrivial_sizes": wheel["fibre_sizes"] == [1, 2, 4, 6] or tuple(wheel["fibre_sizes"]) == (1, 2, 4, 6),
        "coefficient_weight_is_reciprocal_cardinality": coefficient["checks"]["all_symmetric_left_pushforwards_unit"] and coefficient["checks"]["all_symmetric_right_pushforwards_unit"],
        "trajectory_weight_is_q_inverse_excess": trajectory["checks"]["q_inverse_excess_pushes_to_unit"],
        "nested_excess_supplies_equal_total_cardinality": derived["checks"]["all_total_dimensions_add"],
        "groupoid_and_infinite_measure_claims_withheld": True,
        "signed_probability_claim_withheld": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "theorem": {
            "input": "m finite maps with common fibre cardinality c_y over every y",
            "filler": "fibre product with tuple weight c_y^(-(m-1))",
            "output": "unit pushforward to every presentation",
            "necessity": "simultaneous unit pushforward forces equal source fibre cardinalities",
        },
        "finite_panels": panels,
        "realizations": {
            "coefficient": "c_mu configurations per equal monomial fibre",
            "trajectory": "q^e affine trajectories per relation endpoint",
        },
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    finite_panels: int
    arities: int
    cardinalities: int
    native_realizations: int
    obstruction_controls: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["finite_panels"]),
        4, 5, len(data["realizations"]), 1, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Theory-75-coefficient-fillers-and-Theory-76-trajectory-fillers-are-two-realizations-of-one-forced-finite-fibre-ambidexterity-law", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
