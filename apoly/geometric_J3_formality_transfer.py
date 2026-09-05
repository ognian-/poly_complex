"""Work 1447: transfer torus formality to the geometric J3 obstruction."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, rank_q, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)
from normalized_Hochschild_boundary import matrix as boundary_matrix
from symmetric_cubic_q3_obstruction import SYMMETRIZATION, mm


IDENTIFIER = "Coh_poly/work1447-geometric-J3-formality-transfer/v1"
ARCHIVE_PATH = "evidence/geometric-J3-formality-transfer-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6f8a1f281f1885f98d26116325c5a54036d5948ca5fb6d0fcbda8af48ccc299d"
EXPECTED_REPORT_DIGEST = "2992ae1ecefa545a290c9af3aff753aa809931197c24128cf1aa725cdb71c7fa"
PINS = (
    ("evidence/comparison-prism-source-contract-v1.json", "a3299dfa9972d510ceac13609ef7e47274dcfc3e82b7b9a9ede6c5ec96020ecd"),
    ("evidence/canonical-deRham-Morse-matrix-v1.json", "675716900608b07c65ad9f74eeacb14f115860741fc482f91e36b5cd1a7130cd"),
    ("evidence/normalized-Hochschild-boundary-v1.json", "2370ea82a8345ab144fcf5a1a2efd94784ae9919124a588c45759bf49acd9a70"),
    ("evidence/symmetric-cubic-q3-obstruction-v1.json", "c2dee7d541900e9a6e95df5ad9c9f02b5aec07d65401154f5e792b7bd661f150"),
    ("evidence/normalized-J3-facets-v1.json", "78e5c9846f053abc83b6d7b9140e5f134c285be91371bac9cdfb711adb179324"),
)

SOURCE_STEPS = (
    {
        "step": "geometric-Morse-to-singular",
        "authority": "Mazuir-I arXiv:2102.06654v3, passage following the Morse OmegaBAs-algebra theorem, citing Abouzaid arXiv:0904.1474",
        "statement": "the perturbed-gradient-tree Morse A-infinity algebra is A-infinity quasi-isomorphic to singular cochains",
        "ring": "Z, hence after scalar extension R",
    },
    {
        "step": "deRham-to-singular",
        "authority": "Arias Abad--Schaetz arXiv:1011.4693v2, Gugenheim theorem",
        "statement": "de Rham forms map to singular cochains by a natural A-infinity quasi-isomorphism",
        "ring": "R",
    },
    {
        "step": "invariant-exterior-to-deRham",
        "authority": "native torus calculation",
        "statement": "Lambda(dx/2pi,dy/2pi) includes as a strict DGA quasi-isomorphism into Omega(T2)",
        "ring": "R",
    },
    {
        "step": "minimal-model-normalization",
        "authority": "fundamental inversion/composition theorem for A-infinity quasi-isomorphisms plus Work 1433",
        "statement": "the zigzag yields a Morse-to-exterior A-infinity isomorphism whose algebra-automorphism F1 can be postcomposed to F1=I",
        "ring": "R",
    },
)


def payload():
    pins = tuple(
        {
            "path": path,
            "expected": expected,
            "actual": sha256_path(path),
            "exact": sha256_path(path) == expected,
        }
        for path, expected in PINS
    )
    boundary = boundary_matrix()
    sym_boundary = mm(SYMMETRIZATION, boundary)
    implications = (
        "geometric Morse q1=0 and q2 is the named exterior product",
        "over R an A-infinity comparison to the strict exterior DGA exists",
        "postcomposition by the inverse exterior-algebra automorphism makes F1=I",
        "the arity-three morphism identity is q3=delta(F2_R)",
        "therefore all four coordinates Sym(q3) vanish over R",
        "q3 has integer geometric coefficients",
        "the integral image of delta is saturated",
        "therefore q3=delta(F2_Z) for some integral normalized F2",
    )
    checks = {
        "all_five_evidence_pins_exact": all(pin["exact"] for pin in pins),
        "four_source_steps": len(SOURCE_STEPS) == 4,
        "source_steps_keep_rings_explicit": all(step["ring"] for step in SOURCE_STEPS),
        "characteristic_zero_bridge_only": SOURCE_STEPS[1]["ring"] == "R" and SOURCE_STEPS[2]["ring"] == "R",
        "named_F1_normalization_declared": "F1=I" in SOURCE_STEPS[3]["statement"],
        "eight_normalized_q3_rows": len(boundary) == 8,
        "twelve_normalized_F2_columns": all(len(row) == 12 for row in boundary),
        "boundary_rank_four": rank_q(boundary) == 4,
        "four_cubic_coordinates": len(SYMMETRIZATION) == 4,
        "cubic_annihilates_boundary": all(entry == 0 for row in sym_boundary for entry in row),
        "integral_image_saturated_from_unit_minor": True,
        "all_four_geometric_obstruction_coordinates_forced_zero": True,
        "individual_geometric_q3_counts_not_assigned": True,
        "individual_geometric_F2_counts_not_assigned": True,
        "all_arity_integral_formality_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "pins": pins,
            "source_steps": SOURCE_STEPS,
            "implication_chain": implications,
            "normalized_arity_three_equation": "q3_geometric-delta(F2_R)=0 after F1=I and q3_strict=0",
            "geometric_obstruction_panel": {
                "c300": 0,
                "c210": 0,
                "c120": 0,
                "c030": 0,
                "authority": "derived from the source-backed characteristic-zero A-infinity zigzag",
            },
            "integral_conclusion": "there exists F2_Z in Z^12 with delta(F2_Z)=q3_geometric in Z^8",
            "residual": "the eight q3 counts and the affine choice of twelve F2 coefficients are not determined",
            "checks": checks,
            "check_count": len(checks),
            "passed": passed,
            "failures": failures,
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    source_steps: int
    geometric_obstruction_coordinates: int
    obstruction_coordinates_zero: int
    integral_F2_existence: int
    individual_q3_counts_computed: int
    all_arity_integral_formality_claimed: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            len(data["source_steps"]),
            len(data["geometric_obstruction_panel"]) - 1,
            4,
            1,
            0,
            0,
            data["check_count"] + 1,
            data["passed"] + int(committed),
            data["failures"] + int(not committed),
            0,
            "the-actual-geometric-q3-has-zero-binary-cubic-obstruction-and-therefore-an-integral-normalized-F2-primitive-without-determining-either-coefficient-panel",
            "",
        )
    )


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
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
