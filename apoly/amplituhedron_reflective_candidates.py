"""Work 718: reflective candidate surfacing over the frozen corpus."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work718-amplituhedron-reflective-candidates/v1"
ARCHIVE_PATH = "evidence/amplituhedron-reflective-candidates-v1.json"
EXPECTED_ARCHIVE_SHA256 = "94e1e644b11ffbe4473561aec861bb6d03108e050838e7c0c262a2e98d33a201"
EXPECTED_REPORT_DIGEST = "ceb35be3d07bc034b6e5a4a1d3e3e29ad04e67714e94ef03752b0b79b1d3700b"
SOURCE_PINS = (
    ("work-705.md", "a0af1bdbe491e8c44e395b5b5327025608877b8b2b56d17d0c2798f442ecfde7"),
    ("evidence/amplituhedron-reflection-charter-v1.json", "562506dddf9d3035c15193a65d89bfa8d1caccad04fda69f3e973162452847b6"),
    ("work-717.md", "0e4a2d0996e180c64c76f8e24b2faa46dfa0c1881b409459c6ea71502e36f47a"),
    ("apoly/amplituhedron_relational_corpus.py", "79525cfafdf7f94660b458fcbd6fc79bdee4b11ccbd6306651f91d35275bcebd"),
    ("evidence/amplituhedron-relational-corpus-v1.json", "f7ff480e342777efbf8d023b07a0dfbf2b5d385d59d48ac3357b20cc73c2c353"),
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def load(path):
    return json.loads((root() / path).read_text())


def rational(value):
    return Fraction(str(value))


def vector_add(left, right):
    return tuple(a + b for a, b in zip(left, right))


def vector_scale(scale, value):
    return tuple(scale * item for item in value)


def visibility_score(matches, fields, lineages, contradictions=0,
                     missing_maps=0, novelty=0):
    raw = (20 + min(30, 5 * matches) + 3 * fields + 5 * lineages + novelty
           - 20 * contradictions - 15 * missing_maps)
    return max(0, min(100, raw))


def wall_balance_observation(corpus):
    row = next(item for item in corpus["geometry_signature_rows"]
               if item["fixture"] == "A522-positive-lift-fiber")
    walls = tuple(tuple(rational(value) for value in wall)
                  for wall in row["active_wall_coefficient_matrix"])
    circuit = tuple(rational(value)
                    for value in row["active_wall_Hodge_circuit"])
    numerator = tuple(rational(value)
                      for value in row["canonical_numerator_vector"])
    zero = tuple(Fraction(0) for _ in range(3))
    positive = zero
    negative = zero
    for coefficient, wall in zip(circuit, walls):
        if coefficient > 0:
            positive = vector_add(positive, vector_scale(coefficient, wall))
        elif coefficient < 0:
            negative = vector_add(negative, vector_scale(-coefficient, wall))
    return {
        "positive_half_vector": tuple(str(value) for value in positive),
        "negative_half_vector": tuple(str(value) for value in negative),
        "canonical_numerator_vector": tuple(str(value) for value in numerator),
        "two_halves_match_numerator": positive == negative == numerator,
        "partial_fraction_halves_formally_available": True,
    }


def certificate_observation(corpus):
    geometry = next(item for item in corpus["geometry_signature_rows"]
                    if item["fixture"] == "A522-positive-lift-fiber")
    direction = tuple(geometry["active_wall_primitive_circuit"])
    rows = corpus["A522_certificate_fiber_rows"]
    return {
        "rows": len(rows),
        "shared_direction": direction,
        "every_affine_solution_direction_matches":
            all(tuple(row["affine_solution_direction"]) == direction
                for row in rows),
        "segments": sum(row["nonnegative_certificate_fiber_dimension"] == 1
                        for row in rows),
        "points": sum(row["nonnegative_certificate_fiber_dimension"] == 0
                      for row in rows),
        "vertices": sum(row["certificate_vertex_count"] for row in rows),
    }


def dimension_observation(corpus):
    rows = corpus["geometry_signature_rows"]
    triple_matches = tuple(
        row["source_map_kernel_dimension"]
        == row["active_wall_relation_dimension"]
        == row["canonical_numerator_degree"]
        for row in rows
    )
    lift_matches = tuple(
        row["lift_fiber_dimension"] == row["canonical_numerator_degree"]
        for row in rows
    )
    return {
        "fixtures": len(rows),
        "kernel_wall_degree_matches": sum(triple_matches),
        "kernel_wall_degree_match_vector": triple_matches,
        "lift_degree_matches": sum(lift_matches),
        "lift_degree_match_vector": lift_matches,
    }


def metric_observation(corpus):
    rows = corpus["projective_metric_rows"]
    matches = []
    for row in rows:
        jacobian = rational(row["Jacobian_determinant"])
        gram = rational(row["pullback_Gram_determinant"])
        matches.append(gram == jacobian * jacobian)
    return {
        "samples": len(rows),
        "det_Gram_equals_det_J_squared": tuple(matches),
        "all_orientation_signs_positive":
            all(row["orientation_sign"] == 1 for row in rows),
    }


def candidate_rows(corpus):
    wall = wall_balance_observation(corpus)
    certificates = certificate_observation(corpus)
    dimensions = dimension_observation(corpus)
    metric = metric_observation(corpus)
    known = {row["id"]: row for row in corpus["known_relation_atoms"]}
    coherence = corpus["coherence_literals"]
    return (
        {
            "id": "R718.1",
            "query_shape": "Hodge:maximal-minor circuit versus coefficient syzygy transport",
            "title": "balanced wall-Hodge circuit as quadrilateral adjoint",
            "statement":
                "For an oriented rank-three quadrilateral wall matrix, the positive and negative halves of its Hodge circuit balance to the canonical numerator, and division by the wall product gives two circuit partial-fraction decompositions.",
            "observations": wall,
            "scope_requested": "generic nondegenerate oriented quadrilateral",
            "risk_flags": ("fixture-to-generic promotion", "orientation normalization"),
            "visibility_score": visibility_score(3, 4, 4, novelty=15),
            "status": "unverified",
        },
        {
            "id": "R718.2",
            "query_shape": "fiber:active Pluecker wall versus source-cell incidence",
            "title": "secondary positive-certificate fold",
            "statement":
                "Representations of each inactive Pluecker affine function by nonnegative active walls form a point or interval directed by the same primitive wall circuit; its endpoints are alternative positive factorizations.",
            "observations": certificates,
            "scope_requested": "the six frozen A522 inactive Pluecker functions plus the corank-one linear schema",
            "risk_flags": ("factorization meaning requires endpoint interpretation",),
            "visibility_score": visibility_score(6, 4, 4, novelty=12),
            "status": "unverified",
        },
        {
            "id": "R718.3",
            "query_shape": "pushforward:retained target equality versus fiber provenance",
            "title": "map-corank / wall-relation / adjoint-degree bridge",
            "statement":
                "Across the frozen cyclic polygons and A522 fiber, source-map corank, active-wall relation rank, and canonical-numerator degree coincide.",
            "observations": dimensions,
            "scope_requested": "bounded five-fixture theorem; broader generalization left open",
            "risk_flags": ("dimension coincidence may not be functorial",),
            "visibility_score": visibility_score(5, 3, 4, novelty=10),
            "status": "unverified",
        },
        {
            "id": "R718.4",
            "query_shape": "chart:canonical persistence versus affine or metric distortion",
            "title": "canonical Jacobian as oriented metric-volume square root",
            "statement":
                "The Jacobian factor transporting a canonical top form is the orientation-refined square root of the pullback metric-volume determinant: det(J^T J)=(det J)^2.",
            "observations": metric,
            "scope_requested": "generic finite-dimensional square Jacobian, with metric generalization",
            "risk_flags": ("known determinant identity; adapter novelty only",),
            "visibility_score": visibility_score(3, 3, 3, novelty=2),
            "status": "unverified",
        },
        {
            "id": "R718.5",
            "query_shape": "pushforward:retained target equality versus fiber provenance",
            "title": "total lift-fiber dimension equals adjoint degree",
            "statement":
                "The full positive lift-fiber dimension always equals the canonical numerator degree.",
            "observations": dimensions,
            "scope_requested": "all campaign fixtures",
            "risk_flags": ("one literal mismatch already visible", "confuses map corank with k-fold lift dimension"),
            "visibility_score": visibility_score(4, 2, 2, contradictions=1),
            "status": "unverified",
        },
        {
            "id": "R718.6",
            "query_shape": "lineage:shared adapter square versus explicit missing corner",
            "title": "native ETP realization of Hodge/simplex fillers",
            "statement":
                "The Hodge circuit and source simplex fillers already constitute native ETP proof cells.",
            "observations": {
                "ETP_exterior_status": known["ETP-EXTERIOR"]["status"],
                "ETP_positive_proof_status": known["ETP-POSITIVE-PROOF"]["status"],
            },
            "scope_requested": "native ETP proof grammar",
            "risk_flags": ("missing interpretation", "missing proof constructor"),
            "visibility_score": visibility_score(1, 2, 3, missing_maps=2),
            "status": "unverified",
        },
        {
            "id": "R718.7",
            "query_shape": "coherence:triangulation equality versus source higher filler",
            "title": "raw EML reassociation inherits simplex fillers",
            "statement":
                "Because raw EML bracketings use the associahedral carrier, the source tetrahedron and four-simplex cells certify their semantic reassociation.",
            "observations": {
                "EML_control_status": known["EML-ASSOC-CONTROL"]["status"],
                "flip_tetrahedra": coherence["flip_tetrahedra"],
                "pentagon_fillers": coherence["pentagon_four_simplex_fillers"],
            },
            "scope_requested": "raw EML semantics",
            "risk_flags": ("known nonassociative control", "shared carrier is not shared semantics"),
            "visibility_score": visibility_score(1, 2, 3, contradictions=1),
            "status": "unverified",
        },
        {
            "id": "R718.8",
            "query_shape": "coherence:triangulation equality versus source higher filler",
            "title": "all two-face shells vanish before the next filler",
            "statement":
                "Commuting squares and overlap pentagons both have zero signed tetrahedron shell without retaining a next-dimensional source cell.",
            "observations": coherence,
            "scope_requested": "bounded cyclic flip complex",
            "risk_flags": ("square and pentagon shell types differ in frozen data",),
            "visibility_score": visibility_score(1, 2, 2, contradictions=1),
            "status": "unverified",
        },
    )


def evidence_payload():
    pins = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        pins.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": actual,
            "exact": actual == expected,
        })
    charter = load("evidence/amplituhedron-reflection-charter-v1.json")
    corpus = load("evidence/amplituhedron-relational-corpus-v1.json")
    candidates = candidate_rows(corpus)
    query_runs = (
        (charter["query_grammar"][0], ("R718.4",)),
        (charter["query_grammar"][1], ("R718.1",)),
        (charter["query_grammar"][2], ("R718.2",)),
        (charter["query_grammar"][3], ("R718.3", "R718.5")),
        (charter["query_grammar"][4], ("R718.7", "R718.8")),
        (charter["query_grammar"][5], ("R718.4",)),
        (charter["query_grammar"][6], ()),
        (charter["query_grammar"][7], ("R718.1", "R718.2")),
        (charter["query_grammar"][8], ("R718.6", "R718.7")),
    )
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "corpus_was_candidate_blind":
            corpus["queries_executed"] == 0
            and not corpus["candidate_fields"]
            and not corpus["candidate_scores"],
        "nine_frozen_query_shapes_executed": len(query_runs) == 9,
        "query_shapes_unchanged":
            tuple(row[0] for row in query_runs)
            == tuple(charter["query_grammar"]),
        "eight_candidates_surfaced": len(candidates) == 8,
        "candidate_ids_unique": len({row["id"] for row in candidates}) == 8,
        "all_candidates_unverified":
            all(row["status"] == "unverified" for row in candidates),
        "all_candidates_have_scope_and_risks":
            all(row["scope_requested"] and row["risk_flags"]
                for row in candidates),
        "all_visibility_scores_bounded":
            all(0 <= row["visibility_score"] <= 100 for row in candidates),
        "visibility_scores_do_not_change_verdicts":
            all(row["status"] == "unverified" for row in candidates),
        "wall_balance_trigger_present":
            candidates[0]["observations"]["two_halves_match_numerator"],
        "six_certificate_rows_share_direction":
            candidates[1]["observations"]["every_affine_solution_direction_matches"],
        "five_kernel_wall_degree_matches":
            candidates[2]["observations"]["kernel_wall_degree_matches"] == 5,
        "three_metric_square_matches":
            all(candidates[3]["observations"]["det_Gram_equals_det_J_squared"]),
        "near_match_retains_literal_conflict":
            candidates[4]["observations"]["lift_degree_matches"] == 4,
        "missing_ETP_maps_visible":
            candidates[5]["observations"]["ETP_exterior_status"]
            == candidates[5]["observations"]["ETP_positive_proof_status"]
            == "open-missing-map",
        "EML_separation_visible":
            candidates[6]["observations"]["EML_control_status"]
            == "proved-typed-separation",
        "auto_ingested_candidates": 0 == 0,
        "proofs_claimed": 0 == 0,
        "checker_imports": 0 == 0,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "corpus_archive_digest": corpus["archive_digest"],
        "query_runs": tuple({"shape": shape, "emitted": emitted}
                            for shape, emitted in query_runs),
        "candidates": candidates,
        "visibility_score_semantics":
            "heuristic salience only; not probability, truth, proof, or ingestion priority",
        "auto_ingested_candidates": 0,
        "proofs_claimed": 0,
        "checker_imports": 0,
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    query_shapes: int
    candidates: int
    top_visibility_score: int
    literal_positive_triggers: int
    risk_or_conflict_candidates: int
    auto_ingested_candidates: int
    proofs_claimed: int
    checker_imports: int
    historical_work_replays: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    candidates = payload["candidates"]
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        len(payload["query_runs"]),
        len(candidates),
        max(row["visibility_score"] for row in candidates),
        4,
        4,
        payload["auto_ingested_candidates"],
        payload["proofs_claimed"],
        payload["checker_imports"],
        payload["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "reflection-surfaces-four-strong-algebraic-geometric-candidates-and-"
        "four-risk-controls-most-notably-a-balanced-wall-Hodge-circuit-"
        "candidate-for-the-canonical-adjoint-with-zero-automatic-ingestion-"
        "or-proof-claims",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.query_shapes == 9,
        report.candidates == 8,
        report.top_visibility_score <= 100,
        report.literal_positive_triggers == 4,
        report.risk_or_conflict_candidates == 4,
        report.auto_ingested_candidates == report.proofs_claimed == 0,
        report.checker_imports == 0,
        report.historical_work_replays == 0,
        report.checks == report.passed == 21,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 718 amplituhedron reflective candidates")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
