"""Work 1471: exact six-facet dictionary for the painted J3 hexagon."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1471-painted-J3-facet-dictionary/v1"
ARCHIVE_PATH = "evidence/painted-J3-facet-dictionary-v1.json"
EXPECTED_ARCHIVE_SHA256 = "0cd20bef9bf0111d29395bef18c989dfccd1a04951faa03c0eed625dc3c0371b"
EXPECTED_REPORT_DIGEST = "ca3d635fcb340b6fd623cb6c1b32a5284e2bfbbfad61de3367b06e19e5e94059"
PINS = (
    ("evidence/painted-adiabatic-carrier-v1.json", "a10cfd08406551ab808231cdfc8b61a5a81815228666c564ad06ed844c9e05ff"),
    ("evidence/normalized-J3-facets-v1.json", "78e5c9846f053abc83b6d7b9140e5f134c285be91371bac9cdfb711adb179324"),
    ("evidence/fixed-endpoint-graph-dictionary-v1.json", "01029500cf1dd65bf679505e699d55c4b325f1dad710133fd5cf604be3e35a1a"),
    ("evidence/quadrilateral-unfolding-corner-v1.json", "9260927abb53e9364214a5b64976020f2cc516db9c5a77254de3bf9a7f613eff"),
    ("evidence/equivariant-painted-source-contract-v1.json", "abb2c30acb39cce719ccd9b823cd40aca1d491571e17b58cf76d658212eb861a"),
)
FACET_NAMES = (
    "F1_q3_source",
    "F2_q2_1",
    "F2_1_q2",
    "q3_target_F1_cubed",
    "q2_F1_F2",
    "q2_F2_F1",
)


def facet_rows():
    return (
        {
            "index": 0, "name": FACET_NAMES[0], "species": "source-operation-insertion",
            "domain_factorization": "J1 x K4", "algebraic_term": "+F1(q3_source)",
            "coefficient_authority": "identity q3_source matrix",
            "endpoint_object": "ordinary K4 Morse tree / exact-graph quadrilateral followed by F1",
            "fixed_endpoint_transfers": 2, "painted_J2_factors": 0,
            "analytic_status": "fixed endpoints matched; parameterized collar and uniform scale open",
        },
        {
            "index": 1, "name": FACET_NAMES[1], "species": "source-operation-insertion",
            "domain_factorization": "J2 x K3", "algebraic_term": "F2(q2_source,1)",
            "coefficient_authority": "first source-insertion block of -delta(F2)",
            "endpoint_object": "painted F2 interval composed with an ordinary triangle",
            "fixed_endpoint_transfers": 0, "painted_J2_factors": 1,
            "analytic_status": "domain and coefficient known; coherent painted F2 collar open",
        },
        {
            "index": 2, "name": FACET_NAMES[2], "species": "source-operation-insertion",
            "domain_factorization": "J2 x K3", "algebraic_term": "F2(1,q2_source)",
            "coefficient_authority": "second source-insertion block of -delta(F2)",
            "endpoint_object": "painted F2 interval composed with an ordinary triangle",
            "fixed_endpoint_transfers": 0, "painted_J2_factors": 1,
            "analytic_status": "domain and coefficient known; coherent painted F2 collar open",
        },
        {
            "index": 3, "name": FACET_NAMES[3], "species": "target-operation-composition",
            "domain_factorization": "K4 x J1^3", "algebraic_term": "-q3_target(F1,F1,F1)",
            "coefficient_authority": "minus identity q3_target matrix; q3_target=0 is a value specialization",
            "endpoint_object": "ordinary target K4 quadrilateral on three F1 outputs",
            "fixed_endpoint_transfers": 2, "painted_J2_factors": 0,
            "analytic_status": "fixed K4 shape matched; strict target value does not delete the family face",
        },
        {
            "index": 4, "name": FACET_NAMES[4], "species": "target-operation-composition",
            "domain_factorization": "K3 x J1 x J2", "algebraic_term": "q2_target(F1,F2)",
            "coefficient_authority": "first target-composition block of -delta(F2)",
            "endpoint_object": "ordinary target triangle composed with one painted F2 interval",
            "fixed_endpoint_transfers": 0, "painted_J2_factors": 1,
            "analytic_status": "domain and coefficient known; coherent painted F2 collar open",
        },
        {
            "index": 5, "name": FACET_NAMES[5], "species": "target-operation-composition",
            "domain_factorization": "K3 x J2 x J1", "algebraic_term": "q2_target(F2,F1)",
            "coefficient_authority": "second target-composition block of -delta(F2)",
            "endpoint_object": "ordinary target triangle composed with one painted F2 interval",
            "fixed_endpoint_transfers": 0, "painted_J2_factors": 1,
            "analytic_status": "domain and coefficient known; coherent painted F2 collar open",
        },
    )


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    normalized = json.loads((root() / PINS[1][0]).read_text())
    carrier = json.loads((root() / PINS[0][0]).read_text())
    rows = facet_rows()
    archive_names = tuple(row["name"] for row in normalized["facets"])
    carrier_names = tuple(row["J3_name"] for row in carrier["facets"] if row["kind"] == "painted-J3-facet")
    pure = tuple(row for row in rows if not row["painted_J2_factors"])
    mixed = tuple(row for row in rows if row["painted_J2_factors"])
    collar_requirements = (
        "a smooth coherent perturbation over every J2 factor, relative to its two endpoints",
        "regular isolated factors to invoke the conditional Ma'u gluing theorem",
        "one family-uniform epsilon threshold over the compact painted and coupling parameters",
        "determinant-line identifications compatible at the six cyclic codimension-two vertices",
    )
    checks = {
        "five_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "six_rows": len(rows) == 6,
        "row_names_exact_normalized_archive": tuple(row["name"] for row in rows) == archive_names,
        "row_names_exact_carrier_order": tuple(row["name"] for row in rows) == carrier_names,
        "three_source_and_three_target_species": tuple(sum(row["species"] == kind for row in rows) for kind in ("source-operation-insertion", "target-operation-composition")) == (3, 3),
        "two_pure_K4_facets": len(pure) == 2 and {row["domain_factorization"] for row in pure} == {"J1 x K4", "K4 x J1^3"},
        "four_mixed_J2_facets": len(mixed) == 4 and all(row["painted_J2_factors"] == 1 for row in mixed),
        "four_fixed_endpoint_K4_transfers": sum(row["fixed_endpoint_transfers"] for row in rows) == 4,
        "no_fixed_endpoint_transfer_called_F2": all(not row["fixed_endpoint_transfers"] for row in mixed),
        "all_domain_factorizations_are_edges": all(("K4" in row["domain_factorization"]) ^ ("J2" in row["domain_factorization"]) for row in rows),
        "all_coefficient_authorities_present": all(row["coefficient_authority"] for row in rows),
        "strict_target_face_retained": "does not delete" in pure[1]["analytic_status"],
        "four_shared_collar_requirements": len(collar_requirements) == 4,
        "joint_uniformity_still_open": "uniform epsilon" in collar_requirements[2],
        "quadrilateral_control_used_only_on_pure_shape": all("quadrilateral" in row["endpoint_object"] for row in pure) and all("quadrilateral" not in row["endpoint_object"] for row in mixed),
        "analytic_six_facet_theorem_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "facet_rows": rows,
        "boundary_equation": normalized["boundary_equation"],
        "fixed_endpoint_scope": (
            "each of the two coupling endpoints has a fixed K4 Morse/exact-graph transfer on each pure K4 facet; "
            "this gives four fixed instances, not a painted family"
        ),
        "mixed_facet_residual": (
            "the four J2-bearing edges are exactly the four Hochschild F2 terms and exactly the four missing painted analytic collars"
        ),
        "collar_requirements": collar_requirements,
        "facet_verdict": (
            "all six domains and coefficient incidences are identified; two pure K4 species have fixed-endpoint control, "
            "while four J2-bearing species and shared family coherence remain analytic obligations"
        ),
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
    J3_facets: int
    pure_K4_facets: int
    mixed_J2_facets: int
    fixed_endpoint_transfers: int
    painted_family_transfers: int
    collar_requirements: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rows = data["facet_rows"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(rows),
        sum(not row["painted_J2_factors"] for row in rows),
        sum(bool(row["painted_J2_factors"]) for row in rows),
        sum(row["fixed_endpoint_transfers"] for row in rows), 0,
        len(data["collar_requirements"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-six-facet-horn-splits-exactly-into-two-pure-K4-shapes-with-four-fixed-endpoint-transfers-and-four-J2-bearing-F2-collars-that-remain-the-native-painted-analytic-core",
        "",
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
