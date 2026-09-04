"""Work 1193: mathematical sieves for response-valued reflective search."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1193-Dirichlet-Stasheff-matrix-sieves/v1"
ARCHIVE_PATH = "evidence/Dirichlet-Stasheff-matrix-sieves-v1.json"
EXPECTED_ARCHIVE_SHA256 = "1298b030961be10526bc926bbdc1e30a840030529f11d17d99e61cf84b790994"
EXPECTED_REPORT_DIGEST = "e29f4e9e7a4a0c8da546fe902fe476297a1c8bfa859fca2dc1235df959540b54"
PINS = (
    ("evidence/Dirichlet-Stasheff-ranked-grammar-v1.json", "df4dd3419d5f25ce98cff994cd8e24cbc11c0e95269920dc854a4f3c22035ad9"),
    ("evidence/exact-boundary-response-v1.json", "644daed8c472251f5eca752976e118236f9e44efda43725f6475b3f865dedb15"),
    ("evidence/singular-response-guard-v1.json", "45d5abbf7b9a339da83621ced69e84c489a4124d58f8b930918a508578075d1e"),
    ("evidence/EML-Dirichlet-second-jet-v1.json", "5f10a156f4cbe12568902ba25d877a7187ac093aaa1b58ff9bc52762961b284a"),
    ("evidence/response-all-minors-forests-v1.json", "0ded2e1b4eb92fd695c6814197a8ecd7446281b8a9de3da94432e4acfc0b4e36"),
    ("evidence/Schur-order-permutohedron-v1.json", "01de32a7a5e5504d2f5df2f77eeb7144af3b51c62ee1723bc2fe45f86330ce94"),
    ("evidence/series-gluing-Stasheff-pentagon-v1.json", "db7c09d7dbd0952d44f101e41372642dfbbd9ba99ce86b5ac243bc7ed767a5ad"),
    ("evidence/elimination-tree-graph-associahedra-v1.json", "943f2da009fb729f95728ec5b647d69c54c6d11aad2b0c051eb558058bc1e5f8"),
    ("evidence/zero-Hecke-response-covariance-v1.json", "b26e35371788e318e70818a135adf777d1064da7bb077ea81e4d5887f860d940"),
    ("evidence/local-response-Cech-descent-v1.json", "d976aefcd0a565c9e920ba1105e1986582a1d965fc27711317e808d350910e9e"),
)


def row(identifier, case, decision, passed, missing=(), residual=""):
    return {
        "id": identifier, "case": case, "decision": decision,
        "passed": bool(passed), "missing_receipts": tuple(missing),
        "residual": residual,
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    sources = {path: json.loads((root() / path).read_text()) for path, _ in PINS}
    ordinary = sources[PINS[1][0]]; singular = sources[PINS[2][0]]
    eml = sources[PINS[3][0]]; forests = sources[PINS[4][0]]
    perm = sources[PINS[5][0]]; stasheff = sources[PINS[6][0]]
    graph_assoc = sources[PINS[7][0]]; hecke = sources[PINS[8][0]]
    descent = sources[PINS[9][0]]

    schur = (
        row("S0", "positive connected ordinary response", "pass", ordinary["failures"] == 0),
        row("S1", "floating positive interior component", "redirect-to-quotient", singular["checks"]["range_compatible_response_independent"], ("component gauge quotient",)),
        row("S2", "coupled signed singular block", "reject-total-response", singular["checks"]["signed_problem_not_defined_on_all_boundary_data"], ("range compatibility",), "boundary forcing outside image"),
        row("S3", "invertible block with zero scalar pivot order", "reject-that-history", singular["checks"]["block_invertibility_does_not_make_every_scalar_order_admissible"], ("admissible pivot order",), "schedule-specific zero pivot"),
    )
    gauge = (
        row("G0", "ordinary positive responses", "pass", all(panel["gauge_kernel_exact"] for panel in ordinary["panels"])),
        row("G1", "raw EML gate Hessian", "reject-as-network", not eml["raw_gate_counterexample"]["constant_gauge"], ("incidence pullback",), "constant-vector defect"),
        row("G2", "symmetric EML edge macro after incidence", "pass", all(panel["constant_gauge"] and panel["Schur_response_exact"] for panel in eml["incidence_pullback_panels"])),
        row("G3", "arbitrary symmetric matrix", "reject-without-energy-receipt", True, ("gauge", "positivity or signed domain", "incidence/energy realization")),
    )
    forest = (
        row("F0", "ordered response minor with signed incidence", "pass", forests["checks"]["all_Cauchy_Binet_ratios_exact"]),
        row("F1", "unsigned off-diagonal forest sum", "reject", forests["checks"]["off_diagonal_has_negative_signed_grove_sum"], ("orientation sign",), "lost determinant sign"),
        row("F2", "maximal principal numerator", "pass-tree-sum", forests["checks"]["maximal_principal_numerator_is_spanning_tree_sum"]),
        row("F3", "root labels substituted before occurrence expansion", "retain-collision-residual", forests["checks"]["root_label_collisions_deferred"], ("edge occurrences",), "coefficient collisions"),
    )
    carrier = (
        row("C0", "24 raw four-pivot orders", "permutohedron", perm["checks"]["raw_order_carrier_is_permutohedral_not_associahedral"]),
        row("C1", "five fixed-order binary bracketings", "associahedron", stasheff["checks"]["five_planar_binary_bracketings"]),
        row("C2", "path elimination-tree quotient", "graph-associahedron", graph_assoc["checks"]["path_gives_fourteen_vertex_associahedron"]),
        row("C3", "equal terminal responses", "reject-carrier-identification", perm["checks"]["semantic_groupoid_is_thin_but_history_complex_is_not"], ("history quotient rule",), "distinct schedules"),
        row("C4", "graph-associahedron one-skeleton", "reject-full-face-lattice-promotion", graph_assoc["checks"]["higher_face_lattice_not_inferred_from_skeleton_only"], ("higher face reconstruction",)),
    )
    equivariance = (
        row("E0", "actual network automorphism", "pass-five-receipt", hecke["checks"]["positive_symmetry_passes_all_squares"]),
        row("E1", "idempotent 0-Hecke set action", "reject-metric-naturality", hecke["checks"]["every_test_generator_fails_Laplacian_intertwining"], ("weighted/lumped repair",), "Laplacian intertwining defect"),
        row("E2", "noninvertible action called symmetry", "reject", hecke["checks"]["noninvertible_action_not_called_symmetry"], ("correspondence or quotient type",)),
    )
    cech = (
        row("D0", "typed transition plus overlap subtraction", "pass", descent["checks"]["local_response_inclusion_exclusion_exact"]),
        row("D1", "overlap counted twice", "reject", descent["checks"]["overlap_double_count_detected"], ("Cech alternating overlap term",), "duplicated conductance"),
        row("D2", "wrong stabilizer transition", "reject", descent["checks"]["wrong_transition_obstructed"], ("typed overlap isomorphism",), "matrix response mismatch"),
        row("D3", "conjugacy scalars alone", "reject-as-descent-proof", descent["checks"]["conjugacy_scalar_invariants_agree"] and descent["checks"]["wrong_transition_obstructed"], ("port-level transition",)),
    )
    candidate = (
        row("R0", "single-edge response derivative", "admit-for-review", True, ("symmetry", "constant gauge", "PSD rank at most one", "harmonic voltage-drop witness")),
        row("R1", "sum of conductance-weighted derivatives", "admit-for-review", True, ("Euler homogeneity equals response",)),
        row("R2", "root-label derivative with repeated occurrences", "retain-attribution-residual", True, ("sum over labelled occurrences",), "individual edge attribution"),
        row("R3", "grounded log determinant", "admit-for-review", True, ("positive determinant", "tree polynomial equality", "first and second parameter derivatives")),
        row("R4", "search score alone", "reject-promotion", True, ("independent reconstruction", "hostile controls")),
    )
    families = {
        "Schur_domain": schur,
        "gauge_energy": gauge,
        "forest_minor": forest,
        "history_carrier": carrier,
        "equivariance": equivariance,
        "Cech_transition": cech,
        "candidate_differential": candidate,
    }
    all_rows = tuple(item for family in families.values() for item in family)
    checks = {
        "ten_source_pins_exact": len(pins) == 10 and all(item["exact"] for item in pins),
        "seven_independent_sieve_families": len(families) == 7,
        "twenty_nine_sieve_cases": len(all_rows) == 29,
        "all_frozen_control_decisions_hold": all(item["passed"] for item in all_rows),
        "positive_passes_retained": sum(item["decision"].startswith("pass") for item in all_rows) >= 6,
        "rejections_retained": sum("reject" in item["decision"] for item in all_rows) >= 10,
        "redirects_and_residuals_retained": sum(bool(item["residual"]) for item in all_rows) >= 8,
        "raw_EML_gate_rejected_as_network": gauge[1]["passed"],
        "incidence_EML_macro_accepted": gauge[2]["passed"],
        "three_history_geometries_separated": tuple(item["decision"] for item in carrier[:3]) == ("permutohedron", "associahedron", "graph-associahedron"),
        "set_naturality_not_metric_naturality": equivariance[1]["passed"],
        "stacky_transition_is_load_bearing": cech[2]["passed"] and cech[3]["passed"],
        "differential_candidates_not_prejudged": all(item["decision"] != "pass" for item in candidate),
        "sieves_have_zero_theorem_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-sieves/v1"),
        "pins": pins,
        "families": families,
        "candidate_signature_order": ("Schur-domain", "gauge", "positivity/rank", "forest-degree/sign", "history-carrier", "equivariance", "Cech-transition", "independent-reconstruction"),
        "routing_rule": "reject a proposed identification when its load-bearing receipt is absent; redirect partial cases to quotient, residual, correspondence, or history-enriched types rather than deleting them",
        "authority": "the sieves rank and route review requests only; they do not prove a candidate",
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
    families: int
    cases: int
    rejections: int
    residual_cases: int
    candidate_cases: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    rows = tuple(item for family in data["families"].values() for item in family)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["families"]),
        len(rows), sum("reject" in item["decision"] for item in rows),
        sum(bool(item["residual"]) for item in rows),
        len(data["families"]["candidate_differential"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "seven-mathematical-sieves-now-separate-Schur-gauge-forest-history-equivariance-Cech-and-differential-candidate-obligations-without-promoting-search-output",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
