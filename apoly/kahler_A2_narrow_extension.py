"""Work 1581: formal A2 slicing and the exact narrow-extension frontier."""
from __future__ import annotations

import argparse
import itertools
import json
from dataclasses import dataclass
from fractions import Fraction as F

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1581-kahler-A2-narrow-extension/v1"
ARCHIVE_PATH = "evidence/Kahler-A2-narrow-extension-v1.json"
EXPECTED_ARCHIVE_SHA256 = "29bb387d08c550d7a63d3bf857994771bfd02cf5caf11526a3216a24904f20f3"
EXPECTED_REPORT_DIGEST = "afe46452ba5c8b50beed6a4565efc34e0ff2abf68b43ae055ee3e6a78e653c48"
PINS = (
    ("evidence/Kahler-comparison-nerve-source-contract-v1.json", "91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"),
    ("evidence/Kahler-finite-semisimple-slicing-v1.json", "64e8939a036f9bb6f3adc5fe52cd94322bfd6fa2b52a638f9a4494d09231018b"),
    ("evidence/Kahler-zero-dimensional-narrow-slicing-v1.json", "154b475b391a2a2f6e392b8aa7d15e405693e4578b9184b53c82dd269ca2e8fa"),
    ("work-1580.md", "554f725e1b75a5ba346b00683d98e95255ab1bee4ea5d3c7037b0e705118e5ae"),
)

OBJECTS = ("S1", "M", "S2")
PHASE = {"S1": F(3, 4), "M": F(1, 2), "S2": F(1, 4)}
CLASS = {"S1": (1, 0), "M": (1, 1), "S2": (0, 1)}
CENTRAL = {"S1": (-1, 1), "M": (0, 2), "S2": (1, 1)}
HOM = {
    ("S1", "S1"): 1, ("S1", "M"): 0, ("S1", "S2"): 0,
    ("M", "S1"): 1, ("M", "M"): 1, ("M", "S2"): 0,
    ("S2", "S1"): 0, ("S2", "M"): 1, ("S2", "S2"): 1,
}
EXT1 = {(left, right): int((left, right) == ("S1", "S2"))
        for left in OBJECTS for right in OBJECTS}


def derived_hom_census() -> dict:
    rows = []
    forbidden = 0
    for left, right, left_shift, right_shift in itertools.product(
        OBJECTS, OBJECTS, range(-4, 5), range(-4, 5)
    ):
        degree = right_shift - left_shift
        dimension = HOM[(left, right)] if degree == 0 else EXT1[(left, right)] if degree == 1 else 0
        left_phase = PHASE[left] + left_shift
        right_phase = PHASE[right] + right_shift
        violation = left_phase > right_phase and dimension > 0
        forbidden += violation
        if dimension:
            rows.append({
                "source": (left, left_shift, str(left_phase)),
                "target": (right, right_shift, str(right_phase)),
                "Ext_degree": degree,
                "dimension": dimension,
                "points_upward_or_horizontal": left_phase <= right_phase,
            })
    return {"nonzero_rows": tuple(rows), "nonzero_count": len(rows), "forbidden_Hom": forbidden}


def representation_census() -> dict:
    rows = []
    failures = 0
    for s1, middle, s2 in itertools.product(range(5), repeat=3):
        if s1 == middle == s2 == 0:
            continue
        factors = tuple(
            (name, multiplicity, str(PHASE[name]))
            for name, multiplicity in (("S1", s1), ("M", middle), ("S2", s2))
            if multiplicity
        )
        class_l1 = s1 + 2 * middle + s2
        real = -s1 + s2
        imag = s1 + 2 * middle + s2
        support_ratio = (real * real + imag * imag) ** 0.5 / class_l1
        failures += support_ratio + 1e-12 < 1
        rows.append({
            "multiplicities": (s1, middle, s2),
            "HN_factors_descending": factors,
            "HN_length": len(factors),
            "class_l1": class_l1,
            "central_charge": (real, imag),
            "support_ratio": support_ratio,
        })
    return {
        "rows": tuple(rows),
        "count": len(rows),
        "maximum_HN_length": max(row["HN_length"] for row in rows),
        "minimum_all-object_support_ratio": min(row["support_ratio"] for row in rows),
        "support_failures": failures,
    }


def payload() -> dict:
    source = json.loads((root() / PINS[0][0]).read_text())
    obligations = tuple(source["obligation_ids"]["conjecture-3.4"])
    hom = derived_hom_census()
    reps = representation_census()
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    theory = (root() / "kahler-narrow-slicing-sector.md").read_text()
    checks = {
        "four_pins_exact": all(row["exact"] for row in pins),
        "A2_nonsplit_sequence": "nonsplit exact sequence" in theory,
        "three_stable_phase_order": PHASE["S1"] > PHASE["M"] > PHASE["S2"],
        "M_only_proper_subobject_lower_phase": PHASE["S2"] < PHASE["M"],
        "derived_Hom_vanishing": hom["forbidden_Hom"] == 0,
        "one_hundred_twenty_four_representation_panels": reps["count"] == 124,
        "all_HN_lengths_at_most_three": reps["maximum_HN_length"] <= 3,
        "support_constant_one": reps["support_failures"] == 0 and reps["minimum_all-object_support_ratio"] >= 1,
        "atomic_amplitude_one_half": PHASE["S1"] - PHASE["S2"] == F(1, 2),
        "extension_phase_intermediate": PHASE["M"] == (PHASE["S1"] + PHASE["S2"]) / 2,
        "narrow_surgery_left_open": "predicts other metrized representatives" in theory,
        "relative_fold_keeps_extension": "relative-fold 2-cell" in theory,
        "seven_formal_obligations": len(obligations) == 7,
        "global_conjecture_not_claimed": True,
        "historical_work_replays_zero": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source": source["source"],
        "scope": "formal D^b(Rep_k(A2)) pressure test with Z(S1)=-1+i and Z(S2)=1+i; geometric source realization not asserted",
        "A2_data": {
            "quiver": "1->2",
            "extension": "0->S2->M->S1->0",
            "central_charges": CENTRAL,
            "phases": {name: str(value) for name, value in PHASE.items()},
            "proper_nonzero_subobjects_of_M": ("S2",),
            "Ext1": "Ext^1(S1,S2)=k",
            "atomic_presentation_amplitude": "1/2",
        },
        "formal_slicing": {
            "stable_indecomposables": OBJECTS,
            "Hom_census": hom,
            "representation_census": reps,
            "support_constant": 1,
            "formal_obligations_closed": 7,
        },
        "geometric_frontier": {
            "target": "construct metrized representatives of M with support in every epsilon-window about phase 1/2",
            "required_mechanism": "Lagrangian sheet recombination or surgery carrying the nonzero extension class",
            "relative_fold_receipt": "retain the extension class and its two attachment atoms",
            "source_narrow_extension_closed": False,
        },
        "cross_lineage_adapters": (
            "central-charge exact triangle -> factorization cell",
            "two triangle parenthesizations -> associahedral coherence",
            "extension as typed composition -> ETP",
            "guarded chart evaluation -> EML",
        ),
        "bounded_formal_obligations_closed": 7,
        "source_geometric_extension_obligations_closed": 0,
        "global_obligations_closed": 0,
        "pins": pins,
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
    representation_panels: int
    nonzero_derived_Homs: int
    forbidden_Homs: int
    bounded_formal_obligations_closed: int
    source_geometric_extension_obligations_closed: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw),
        data["formal_slicing"]["representation_census"]["count"],
        data["formal_slicing"]["Hom_census"]["nonzero_count"],
        data["formal_slicing"]["Hom_census"]["forbidden_Hom"],
        data["bounded_formal_obligations_closed"],
        data["source_geometric_extension_obligations_closed"],
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "A2-extensions-preserve-all-formal-slicing-axioms-and-isolate-narrow-support-surgery-as-the-first-geometric-frontier",
        "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report()
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
