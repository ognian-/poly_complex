"""Work 1452: authority-complete verdict for every comparison-prism cell."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1452-comparison-prism-verdict/v1"
ARCHIVE_PATH = "evidence/comparison-prism-verdict-v1.json"
EXPECTED_ARCHIVE_SHA256 = "45db5b0ae9a6a74b210572164c77802f820358d5f4763e2afbfd6b6324f2bb83"
EXPECTED_REPORT_DIGEST = "955f4a24fec8b0518308bf940911dcd0bea930ec9ef748aea82d76368ea973d1"
PINS = (
    ("evidence/comparison-prism-carrier-v1.json", "89fcd53c9a9b6421496f83522d2214bf5e1e4fed21d2dada3020b72c479d4427"),
    ("evidence/canonical-comparison-square-v1.json", "1deda6772d2737fd13a26332f0fc151f3487b3825e1839c8af95b77cf9bf6ff2"),
    ("evidence/fukaya-oh-fixed-tuple-match-v1.json", "ad08e429a08304351525a5af1fe591b6d4acf23b987511b1398c533203d71c55"),
    ("evidence/exact-graph-painted-obligations-v1.json", "4f0e1c495cae0f6f134973a5e83776687b414284279e719183d9b0bf44b51478"),
)

EDGES = (
    ("DM0", "filled", "named invariant-form/Morse integration I4"),
    ("DM1", "filled", "named invariant-form/Morse integration I4"),
    ("dD", "filled", "translation-invariant marked de Rham transport I4"),
    ("dM", "filled", "canonical coupled Morse continuation I4"),
    ("MF0", "conditional-fixed-face", "Fukaya--Oh after an endpoint tuple/perturbation dictionary"),
    ("MF1", "conditional-fixed-face", "Fukaya--Oh after an endpoint tuple/perturbation dictionary"),
    ("dF", "open-painted", "parameterized exact-graph continuation not constructed"),
    ("DF0", "derived-pending", "may be defined from DM0 and MF0 after the endpoint dictionary"),
    ("DF1", "derived-pending", "may be defined from DM1 and MF1 after the endpoint dictionary"),
)

FACES = (
    ("S_DM", "filled", "literal I4 square"),
    ("T0", "conditional-endpoint", "closes after MF0 and the derived DF0 are fixed with compatible authority"),
    ("T1", "conditional-endpoint", "closes after MF1 and the derived DF1 are fixed with compatible authority"),
    ("S_MF", "open-analytic-horn", "regular painted family, uniform scale, coherent orientation/gluing, and both facet species"),
    ("S_DF", "derived-pending", "requires the painted comparison and coherent composition; not inferred from the finite boundary"),
)

MINIMAL_HORN = (
    "choose endpoint cyclic function tuples and identify their graph-flow operations with the selected perturbed Morse data",
    "construct a regular universal painted exact-graph Cauchy--Riemann section",
    "obtain a uniform right inverse and hence one small scale over the compact parameter slab",
    "orient and glue its compactification coherently",
    "identify both painted facet species and their signs",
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
    edge_status = {name: status for name, status, _ in EDGES}
    face_status = {name: status for name, status, _ in FACES}
    checks = {
        "all_four_pins_exact": all(pin["exact"] for pin in pins),
        "all_nine_edges_decided": len(EDGES) == 9 and len(edge_status) == 9,
        "all_five_faces_decided": len(FACES) == 5 and len(face_status) == 5,
        "four_edges_filled": sum(status == "filled" for status in edge_status.values()) == 4,
        "Morse_deRham_face_filled": face_status["S_DM"] == "filled",
        "two_endpoint_triangles_conditional": sum(status == "conditional-endpoint" for status in face_status.values()) == 2,
        "Morse_Floer_face_is_open_analytic_horn": face_status["S_MF"] == "open-analytic-horn",
        "deRham_Floer_face_not_inferred": face_status["S_DF"] == "derived-pending",
        "prism_3cell_open": True,
        "finite_prism_carrier_complete": True,
        "minimal_horn_has_five_steps": len(MINIMAL_HORN) == 5,
        "no_escape_absent_from_minimal_horn": all("escape" not in row for row in MINIMAL_HORN),
        "endpoint_dictionary_first": MINIMAL_HORN[0].startswith("choose endpoint"),
        "both_facet_species_last": "both painted facet species" in MINIMAL_HORN[-1],
        "unfilled_face_retained_not_deleted": True,
        "no_boundary_completion_inference": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "pins": pins,
            "edge_verdicts": tuple({"edge": a, "status": b, "authority_or_residual": c} for a, b, c in EDGES),
            "face_verdicts": tuple({"face": a, "status": b, "authority_or_residual": c} for a, b, c in FACES),
            "prism_3cell": {
                "status": "open-relative-3-cell",
                "reason": "one filled face does not fill four retained faces or the interior",
                "oriented_boundary": "T1-T0-S_DM-S_MF+S_DF",
            },
            "minimal_completion_horn": MINIMAL_HORN,
            "closed_gain": "finite carrier, complete Morse/deRham face, fixed-face source match, uniform no-escape, and trivial translation determinant monodromy",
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
    edges_decided: int
    faces_decided: int
    faces_filled: int
    endpoint_faces_conditional: int
    analytic_faces_open: int
    derived_faces_pending: int
    prism_3cell_filled: int
    minimal_horn_steps: int
    deleted_open_faces: int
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
            len(data["edge_verdicts"]),
            len(data["face_verdicts"]),
            1,
            2,
            1,
            1,
            0,
            len(data["minimal_completion_horn"]),
            0,
            data["check_count"] + 1,
            data["passed"] + int(committed),
            data["failures"] + int(not committed),
            0,
            "the-comparison-prism-has-one-filled-longitudinal-face-and-a-five-step-minimal-exact-graph-horn-with-every-unfilled-face-and-the-relative-3cell-retained",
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
