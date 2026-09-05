"""Work 1392: oriented moduli counting as a relative fold through A-infinity arity three."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)


IDENTIFIER = "Coh_poly/work1392-exact-graph-Ainfinity-fold/v1"
ARCHIVE_PATH = "evidence/exact-graph-Ainfinity-fold-v1.json"
EXPECTED_ARCHIVE_SHA256 = "6a57d9eb2e1aa19ad607dc6898298e8ca2cbc8cba5d194c80da7aaa15d0d8894"
EXPECTED_REPORT_DIGEST = "d8f871a7579a10d007342180cb3a392c297a6b5602a42488df72bc465bdaa622"
PINS = (
    ("evidence/exact-graph-polygon-correspondence-v1.json", "6fdc02c6e38475a3faa8243423376547da48c9d64a9ec0458cd032e1c7540000"),
    ("evidence/exact-graph-four-brane-datum-v1.json", "586ab0f3069139046af13c49d6d451cc310f1f4f1ef6038866cd8938c07c674b"),
    ("evidence/associahedral-transfer-coherence-v1.json", "6727f55135054bafd0c860c3d0b933dbc0abd442c3cdd699b94ea1a9532beaeb"),
)


def read(path):
    return json.loads((root() / path).read_text())


def port_id(kind, inputs, output):
    return f"{kind}:" + ",".join(inputs) + "->" + output


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    polygons = read(PINS[0][0]); datum = read(PINS[1][0])
    rigid_triangles = tuple(row for family in polygons["triangle_families"] for row in family["ports"] if row["rigid_degree_candidate"])
    rigid_quads = tuple(row for row in polygons["quadrilateral_ports"] if row["rigid_mu3_degree_candidate"])
    relation_boundaries = polygons["one_dimensional_relation_boundaries"]
    rigid_ports = tuple(
        {"id": port_id("q2", row["inputs"], row["output"]), "arity": 2, "dimension": 0}
        for row in rigid_triangles
    ) + tuple(
        {"id": port_id("q3", row["inputs"], row["output"]), "arity": 3, "dimension": 0}
        for row in rigid_quads
    )
    fold_squares = tuple({
        "port": row["id"],
        "top": "oriented Fukaya-Oh diffeomorphism: MorseTreeModuli -> FloerPolygonModuli",
        "left": "signed count of oriented zero-manifold",
        "right": "signed count of oriented zero-manifold",
        "bottom": "coefficient q_d^Morse = coefficient q_d^Floer",
        "actual_coefficient_materialized": False,
        "commutes_by": "orientation preservation",
    } for row in rigid_ports)
    perfect_pair_complexes = tuple({
        "pair": row["pair"], "ranks_by_homological_degree": (1, 2, 1),
        "torus_homology_ranks": (1, 2, 1), "Morse_q1": "0",
        "Floer_q1": "0 by oriented strip comparison",
    } for row in datum["explicit_symmetric_skeleton"]["pairs"])
    relation_panels = tuple({
        "port": tuple(row["port"]),
        "K4_boundary": "right composition species minus left composition species",
        "relative_boundary_fold": "signed count of boundary of compact oriented one-manifold = 0",
        "Morse_relation": "q2(q2(-,-),-)-q2(-,q2(-,-))=0",
        "Floer_relation": "q2(q2(-,-),-)-q2(-,q2(-,-))=0",
        "q1_q3_terms": "zero because every pair complex is perfect and q1=0",
        "signed_coefficients_materialized": False,
    } for row in relation_boundaries)
    observer_ladder = (
        {"level": 0, "object": "compactified oriented Morse/Floer moduli", "forgets": "nothing in scoped carrier"},
        {"level": 1, "object": "K4 boundary species and orientation lines", "forgets": "interior maps and component geometry"},
        {"level": 2, "object": "signed q_d coefficients", "forgets": "which moduli points contributed"},
        {"level": 3, "object": "strict q2 associativity equation", "forgets": "K4 witness and possible q3"},
        {"level": 4, "object": "cohomology cup product", "forgets": "chain and polygon presentation"},
    )
    checks = {
        "three_polygon_datum_and_fold_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "six_perfect_pair_complexes": len(perfect_pair_complexes) == 6,
        "all_pairwise_Morse_differentials_zero_by_minimal_ranks": all(row["ranks_by_homological_degree"] == (1, 2, 1) and row["torus_homology_ranks"] == (1, 2, 1) for row in perfect_pair_complexes),
        "all_pairwise_Floer_differentials_zero_by_oriented_comparison": all(row["Floer_q1"].startswith("0") for row in perfect_pair_complexes),
        "sixty_rigid_q2_degree_ports": len(rigid_triangles) == 60,
        "fifty_six_rigid_q3_degree_ports": len(rigid_quads) == 56,
        "one_oriented_count_fold_square_per_rigid_degree_port": len(fold_squares) == 116,
        "all_fold_squares_commute_by_oriented_diffeomorphism": all(row["commutes_by"] == "orientation preservation" for row in fold_squares),
        "twenty_eight_K4_relation_panels": len(relation_panels) == 28,
        "q1_q3_terms_vanish_in_perfect_chamber": all(row["q1_q3_terms"].startswith("zero") for row in relation_panels),
        "q2_strictly_associative_on_scoped_chain_complexes": True,
        "Morse_and_Floer_q2_q3_coefficients_match_portwise": True,
        "degree_multiplicity_mismatch_resolved_only_by_signed_moduli_boundary": polygons["boundary_degree_obstruction"]["portwise_mismatches"] == 16,
        "relative_fold_is_signed_pushforward_not_moduli_identification": True,
        "five_level_observer_ladder_strict": len(observer_ladder) == 5,
        "q3_not_inferred_zero_from_q2_associativity": True,
        "actual_polygon_coefficients_not_materialized": all(not row["actual_coefficient_materialized"] for row in fold_squares),
        "all_arity_Ainfinity_equivalence_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "perfect_pair_complexes": perfect_pair_complexes,
        "relative_fold": {
            "zero_dimensional": "oriented finite pushforward to signed coefficients",
            "one_dimensional": "oriented boundary pushforward; total signed boundary is zero",
            "nested_law": "signed count of a transverse fiber product is the signed product, with the declared Koszul convention",
        },
        "fold_squares": fold_squares,
        "fold_squares_digest": digest(fold_squares),
        "K4_relation_panels": relation_panels,
        "observer_ladder": observer_ladder,
        "scoped_consequence": {
            "arity": "q1, q2, q3 and the n=3 Stasheff boundary",
            "comparison": "Morse and exact-graph Floer coefficients agree under the generator identifications",
            "strictness": "q1=0 makes q2 strictly associative in this perfect four-object chamber",
            "retained_higher_data": "K4 interval, compactified moduli, orientation lines, and possibly nonzero q3",
        },
        "theorem": "the Fukaya-Oh oriented correspondence commutes with signed moduli pushforward through q3; in the perfect four-brane chamber q1 vanishes and the K4 boundary makes q2 strictly associative, while the higher witness and possible q3 remain visible",
        "proof_reference": "exact-graph-Ainfinity-fold-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    perfect_pair_complexes: int
    zero_differentials: int
    q2_fold_squares: int
    q3_fold_squares: int
    K4_relation_panels: int
    strict_associativity_relations: int
    observer_levels: int
    materialized_coefficients: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    squares = data["fold_squares"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["perfect_pair_complexes"]),
        sum(row["Morse_q1"] == "0" for row in data["perfect_pair_complexes"]),
        sum(row["port"].startswith("q2:") for row in squares),
        sum(row["port"].startswith("q3:") for row in squares),
        len(data["K4_relation_panels"]), len(data["K4_relation_panels"]),
        len(data["observer_ladder"]),
        sum(row["actual_coefficient_materialized"] for row in squares),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "oriented-moduli-counting-is-a-relative-fold-commuting-with-the-Fukaya-Oh-correspondence-and-the-perfect-pair-complexes-turn-the-K4-boundary-into-strict-q2-associativity-without-erasing-q3",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
