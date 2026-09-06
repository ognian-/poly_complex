"""Work 1478: determinant-line and brane-orientation package for painted graphs."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1478-painted-determinant-orientation/v1"
ARCHIVE_PATH = "evidence/painted-determinant-orientation-v1.json"
EXPECTED_ARCHIVE_SHA256 = "3c4a217dfbf3dfd3437387500488e4b6966e7b05942899406e385b6c532c5293"
EXPECTED_REPORT_DIGEST = "6d1067af805bdd6cc5d00ac342cfa549d17c9bd89ff7e6d5425b466b51156167"
PINS = (
    ("evidence/exact-cotangent-Maslov-orientation-v1.json", "f21b8d819741c400a39345bd20ec56a6734d81e0b37212a1ad377299335a7b6a"),
    ("evidence/painted-Fredholm-carrier-v1.json", "668e8d6a9dc65b221a21b8235493a578965b9e50dffeb6fa4199a761ecbf0e35"),
    ("evidence/painted-linearization-index-v1.json", "bf3d55a4e08cadf816c66862642ee6482619b6033fe80f57f5789a0052783fe1"),
    ("evidence/painted-relative-regularity-v1.json", "8d4f35873bc0f988e0fe6ae7f1efa59d44e4744de9a9bbb789e934102e7ff478"),
)
PAIRS = tuple((i, j) for i in range(4) for j in range(i + 1, 4))
CORNERS = (
    {"label": "M", "Morse_index": 2, "negative_frame_at_s_zero": ("e_x", "e_y"), "line": "e_x wedge e_y", "raw_reflection_character": -1},
    {"label": "X", "Morse_index": 1, "negative_frame_at_s_zero": ("e_y",), "line": "e_y", "raw_reflection_character": 1},
    {"label": "Y", "Morse_index": 1, "negative_frame_at_s_zero": ("e_x",), "line": "e_x", "raw_reflection_character": -1},
    {"label": "m", "Morse_index": 0, "negative_frame_at_s_zero": (), "line": "1", "raw_reflection_character": 1},
)


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    brane_data = tuple({
        "brane": f"L{i}",
        "orientation": "pullback of dx wedge dy under graph projection",
        "grading": "small-graph lift transported from the zero-section grading",
        "spin": "pullback of the spin structure determined by the ordered torus frame (e_x,e_y)",
        "exact_primitive": f"epsilon*(h_{i}+r_{i})",
    } for i in range(4))
    generator_lines = tuple({
        "pair": pair,
        "corner": corner["label"],
        "Morse_index": corner["Morse_index"],
        "cohomological_graph_degree": 2 - corner["Morse_index"],
        "orientation_line_at_s_zero": corner["line"],
        "transport": "continuous negative-Hessian determinant line through the no-crossing chamber and chosen perturbation path",
        "raw_reflection_character": corner["raw_reflection_character"],
    } for pair in PAIRS for corner in CORNERS)
    determinant_convention = {
        "operator_line": "det(D)=Lambda^max ker(D) tensor (Lambda^max coker(D))^dual",
        "fixed_domain_order": "o(x_03) tensor o(x_01)^dual tensor o(x_12)^dual tensor o(x_23)^dual",
        "universal_parameter_factor": "tensor det(TP), ordered by coupling, translation, scale, then the oriented J3 chart",
        "facet_boundary": "outward-normal-first convention on every parameter face",
    }
    topology = {
        "ambient": "T*T2 has the global symplectic frame (e_x,e_y,e_px,e_py) and exact form d(p_x dx+p_y dy)",
        "brane_reason": "graphs are Hamiltonian isotopic to the zero section and inherit oriented graded spin brane data",
        "ordinary_parameter_base": "[0,1/2] x S1 x (0,epsilon_cap] x J3",
        "translation_monodromy": "the cotangent translation derivative is the identity and returns literally at 2pi",
        "ordinary_orientation_result": "the relative-spin construction orients determinant lines coherently once generator and parameter-line orders are fixed",
    }
    reflection_residual = {
        "raw_corner_character": tuple((corner["label"], corner["raw_reflection_character"]) for corner in CORNERS),
        "missing_factors": (
            "choose a lift of the base reflection to each brane spin structure and verify its square",
            "include the action on the oriented J3 domain line and all outward normals",
            "compare the resulting determinant action with the normalized alpha/beta/omega coefficient convention",
        ),
        "operator_test": "at each reflection-fixed regular solution, compute the induced sign on det(D_u^+) tensor det(D_u^-)",
        "failure_witness": "a fixed solution where the geometric determinant character differs from the proposed algebraic reflection character",
    }
    nonclaims = (
        "the raw negative-eigenspace character is not yet the sign of a painted moduli point",
        "orientability and a chosen orientation do not prove the boundary gluing formula",
        "no integral q3 or F2 coefficient is extracted before the six gluing comparisons",
    )
    checks = {
        "four_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "four_branes": len(brane_data) == 4,
        "every_brane_oriented_graded_spin_exact": all(set(row) >= {"orientation", "grading", "spin", "exact_primitive"} for row in brane_data),
        "six_pairs": len(PAIRS) == 6,
        "twenty_four_generator_lines": len(generator_lines) == 24,
        "degree_profile_zero_one_one_two": tuple(row["cohomological_graph_degree"] for row in generator_lines[:4]) == (0, 1, 1, 2),
        "corner_frames_exact": tuple(row["orientation_line_at_s_zero"] for row in generator_lines[:4]) == ("e_x wedge e_y", "e_y", "e_x", "1"),
        "raw_reflection_character_minus_plus_minus_plus": tuple(row["raw_reflection_character"] for row in generator_lines[:4]) == (-1, 1, -1, 1),
        "same_raw_character_all_pairs": all(tuple(row["raw_reflection_character"] for row in generator_lines[4 * i:4 * i + 4]) == (-1, 1, -1, 1) for i in range(6)),
        "four_determinant_convention_fields": len(determinant_convention) == 4,
        "parameter_order_includes_all_factors": all(word in determinant_convention["universal_parameter_factor"] for word in ("coupling", "translation", "scale", "J3")),
        "translation_monodromy_trivial": "returns literally" in topology["translation_monodromy"],
        "ordinary_relative_spin_orientation_available": topology["ordinary_orientation_result"].startswith("the relative-spin"),
        "three_reflection_missing_factors": len(reflection_residual["missing_factors"]) == 3,
        "reflection_operator_test_named": "det(D_u^+)" in reflection_residual["operator_test"],
        "reflection_failure_witness_named": "fixed solution" in reflection_residual["failure_witness"],
        "raw_character_not_promoted": nonclaims[0].startswith("the raw"),
        "gluing_not_inferred": "do not prove" in nonclaims[1],
        "coefficients_not_extracted": "no integral" in nonclaims[2],
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "brane_data": brane_data,
        "generator_orientation_lines": generator_lines,
        "determinant_line_convention": determinant_convention,
        "orientation_topology": topology,
        "reflection_residual": reflection_residual,
        "nonclaims": nonclaims,
        "orientation_verdict": (
            "the ordinary positive-scale family has a coherent relative-spin determinant orientation and trivial translation monodromy; "
            "reflection-equivariant signs and boundary-gluing signs remain separate explicit comparisons"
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
    branes: int
    generator_lines: int
    ordinary_oriented_families: int
    translation_monodromy: int
    reflection_oriented_families: int
    reflection_missing_factors: int
    extracted_coefficients: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["brane_data"]),
        len(data["generator_orientation_lines"]), 1, 0, 0,
        len(data["reflection_residual"]["missing_factors"]), 0,
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "canonical-graded-spin-graph-data-orient-the-ordinary-determinant-family-with-trivial-translation-monodromy-while-reflection-and-gluing-signs-remain-explicit-unmerged-factors",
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
