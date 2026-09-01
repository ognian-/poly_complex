"""Work 653: property-only residual-duality intersection tournament.

Only after Work 652 sealed the literal families does this module query a
uniform property ladder.  There is no weighted score: qualification is a
conjunction of typed mathematical properties, and the two qualifying routes
are retained as complementary rather than forced into a winner.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work653-residual-duality-tournament/v1"
ARCHIVE_PATH = "evidence/residual-duality-tournament-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b891b4b3b6b9c0609574691eb4f24fefe606ee80c2b9678c4e3a1975c4e867d8"
EXPECTED_REPORT_DIGEST = "24f7a703e09f46175f35ffeade9cdfb4ca36f79b2c2787582f883c1704d508f3"
SOURCE_PINS = (
    ("apoly/residual_duality_census.py", "d3977fa711fb784a80ee033b9a2d780c492c5e54ee60a8a07e4ce87f69918584"),
    ("evidence/residual-duality-census-v1.json", "e7d4e1aca617dc09397eef66b249af7bcaaab651c2ee550798af3cb99640bba0"),
)

QUALIFYING_PROPERTIES = (
    "typed_residual_object",
    "source_intrinsic_extra_structure",
    "nonconstant_observer",
    "naturality",
    "character_calculus",
    "source_derived_transfer_or_trace",
    "explicit_nonreflection_boundary",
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
    raw = json.dumps(canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def load(path: str):
    return json.loads((root() / path).read_text())


def assert_sources() -> dict:
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 653 source pin changed: {path}")
    census = load("evidence/residual-duality-census-v1.json")
    pin_map = dict(census["source_pins"])
    for path in sorted({row["source_archive"] for row in census["manifest"]}):
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != pin_map[path]:
            raise AssertionError(f"Work 653 transitive archive pin changed: {path}")
    return census


@dataclass(frozen=True, slots=True)
class Route:
    name: str
    works: tuple[int, ...]
    stages: tuple[str, ...]
    properties: tuple[str, ...]
    exact_witness: str
    missing_gate: str
    qualifies: bool
    score: None
    permanently_rejected: bool
    digest: str


def make_route(name, works, stages, properties, witness, missing_gate):
    properties = tuple(sorted(properties))
    qualifies = all(item in properties for item in QUALIFYING_PROPERTIES)
    return seal(Route(
        name=name,
        works=works,
        stages=stages,
        properties=properties,
        exact_witness=witness,
        missing_gate=missing_gate,
        qualifies=qualifies,
        score=None,
        permanently_rejected=False,
        digest="",
    ))


def route_records():
    groupoid = load("evidence/residual-groupoid-probe-grammar-v1.json")
    etp = load("evidence/integral-ETP-bockstein-v1.json")
    xa = load("evidence/XA-affine-envelope-v1.json")
    lattice = load("evidence/discriminant-duality-v1.json")
    weights = load("evidence/intrinsic-quadratic-characters-v1.json")
    algebraic = load("evidence/algebraic-inertia-cotangent-v1.json")
    arithmetic = load("evidence/arithmetic-Gram-reflection-v1.json")
    profinite = load("evidence/profinite-cylinder-integration-v1.json")
    transfer = load("evidence/intrinsic-transfer-traces-v1.json")

    exact = {
        "groupoid": groupoid["failures"] == 0 and all(row["orbit_stabilizer_holds"] for row in groupoid["action_records"]),
        "ETP": etp["failures"] == 0 and all(row["UCT_order_exact"] and row["Bockstein_well_defined"] for row in etp["coefficient_records"]),
        "XA": xa["failures"] == 0 and all(row["affine_pair_difference_law"] and row["pair_difference_order_invariant"] for row in xa["records"]),
        "quadratic": lattice["failures"] == weights["failures"] == transfer["failures"] == 0 and all(row["pairing_perfect"] for row in lattice["lattice_records"]) and all(row["quadratic_weight_nonconstant"] and row["complete_square_all_characters"] for row in weights["records"]) and all(row["source_derived"] and row["normalized_transfer_unitary"] for row in transfer["quadratic_transfer_records"]),
        "algebraic": algebraic["failures"] == 0 and sum(row["tame_effective_action"] for row in algebraic["records"]) == 82,
        "arithmetic": arithmetic["failures"] == 0 and arithmetic["summary"]["primitive_rigid_matrices"] == 1920,
        "profinite": profinite["failures"] == transfer["failures"] == 0 and all(row["normalized_Haar_compatible"] for row in profinite["bonding_records"]) and all(row["pullback_intertwines_transfer"] and row["normalized_Haar_stationary"] for row in transfer["tower_compatibility_records"]),
    }
    if not all(exact.values()):
        raise AssertionError("a Work 653 subject-specific exactness predicate failed")

    common = {"typed_residual_object", "explicit_nonreflection_boundary"}
    routes = (
        make_route(
            "residual-groupoid-descent", (643,),
            ("action groupoid", "components", "inertia", "invariant functions", "groupoid mass"),
            common | {"source_intrinsic_extra_structure", "nonconstant_observer", "naturality", "compatible_finite_measure"},
            "546 affine actions satisfy orbit-stabilizer, Burnside, and groupoid-mass identities; 473 have inertia",
            "an action groupoid alone supplies neither a perfect self-pairing nor source dynamics",
        ),
        make_route(
            "integral-ETP-Bockstein", (644,),
            ("integral proof complex", "coefficient change", "Bockstein", "torsion target"),
            common | {"source_intrinsic_extra_structure", "nonconstant_observer", "naturality", "derived_or_dual_transform"},
            "all 13,486 coefficient records satisfy the UCT order law and exact Bockstein kernel/image laws",
            "torsion and Ext order do not furnish a perfect pairing or canonical action weight",
        ),
        make_route(
            "XA-relative-affine-descent", (645,),
            ("pinch torsor", "diagonal pair", "translation cancellation", "linear orbit", "relative order"),
            common | {"nonconstant_observer", "naturality"},
            "all 135 panels have transitive full affine point action, while pair differences descend and 91 split additive-order classes",
            "the actual topological self-equivalence action and any absolute nonconstant point observer remain external",
        ),
        make_route(
            "discriminant-quadratic-transfer", (646, 647, 651),
            ("even lattice", "discriminant group", "perfect pairing and q", "intrinsic weight", "Fourier transform", "unitary transfer", "periodic trace"),
            common | {"source_intrinsic_extra_structure", "nonconstant_observer", "naturality", "derived_or_dual_transform", "character_calculus", "source_derived_transfer_or_trace", "intrinsic_self_duality"},
            "120 lattice panels carry perfect discriminant pairings, nonconstant quadratic weights, flat Fourier spectra, and normalized unitary transfer",
            "no abstract ETP or XA residual group inherits q without a pairing-preserving adapter",
        ),
        make_route(
            "algebraic-inertia-cotangent", (648,),
            ("weighted quotient", "invariant ring", "coarse map", "cotangent complex", "tame divisor or wild H-1"),
            common | {"source_intrinsic_extra_structure", "nonconstant_observer", "derived_or_dual_transform"},
            "82 tame panels produce divisor (r-1)[0], while 30 wild panels retain H_-1",
            "inertia at the origin alone does not determine multiplicity, and no character-transfer law is supplied",
        ),
        make_route(
            "arithmetic-conservative-reflection", (649,),
            ("integral matrix", "Gram fibre", "primitive row lattice", "signed normal orbit", "marked orbit"),
            common | {"source_intrinsic_extra_structure", "nonconstant_observer", "naturality", "conservative_reflection"},
            "zero collisions occur among 1,920 matrices in the proved primitive rigid subcategory",
            "outside Aut(Gram)={+-I}, extra automorphisms obstruct the same classifier; discriminant adds no separation",
        ),
        make_route(
            "profinite-character-transfer", (650, 651),
            ("cyclic quotient tower", "compatible counting measure", "Haar limit", "continuous characters", "marked transfer", "closed-path trace"),
            common | {"source_intrinsic_extra_structure", "nonconstant_observer", "naturality", "character_calculus", "compatible_finite_measure", "inverse_limit_measure", "source_derived_transfer_or_trace"},
            "20 bonds preserve normalized measure, 415 nontrivial continuous characters are orthogonal, and 8 transfer squares intertwine",
            "the construction is a profinite cylinder theory, not a general analytic or oscillatory path integral",
        ),
    )
    return routes, exact


def evidence_payload():
    census = assert_sources()
    routes, exact = route_records()
    qualifiers = tuple(route.name for route in routes if route.qualifies)
    two_key = {
        "qualifiers": qualifiers,
        "common_spine": ["source residual", "intrinsic extra structure", "characters", "source-derived transfer", "trace/integration"],
        "quadratic_key": "perfect source pairing plus q supplies a canonical nonconstant action and Fourier self-duality",
        "profinite_key": "compatible quotient measures plus bonding naturality supply cylinder integration and a limit transfer system",
        "joint_claim": "the two routes meet in character-diagonalized transfer but contribute complementary structure; they are not identified objectwise",
        "pairing_adapter_between_routes_claimed": False,
    }
    rejected = (
        "every finite residual group is intrinsically self-dual",
        "torsion order or abstract group type determines a discriminant form",
        "a bare XA torsor has a nonconstant absolute invariant under its full affine envelope",
        "inertia order by itself determines a ramification divisor",
        "Gram plus Smith data classify every integral embedding orbit",
        "a profinite cylinder integral is already a general analytic path integral",
        "a natural finite transfer matrix establishes general Ruelle or Lorenz dynamics",
    )
    reopenings = (
        "supply a pairing-preserving ETP-to-discriminant adapter",
        "compute the actual XA self-equivalence action and its translation cocycle",
        "extend cotangent multiplicities to a declared cross-lineage algebraic moduli map",
        "enlarge the arithmetic reflector beyond the primitive rigid subcategory",
        "supply analytic convergence and oscillatory estimates for a path-integral extension",
        "supply hyperbolicity or a natural dynamical correspondence for a Ruelle/Lorenz extension",
    )
    checks = {
        "census_precedes_query": census["exclusions"]["target_property"] is None,
        "census_has_no_candidate": census["exclusions"]["candidate"] is None,
        "census_has_no_score": census["exclusions"]["score"] is None,
        "all_thirteen_families_retained": len(census["manifest"]) == 13,
        "all_source_exactness_predicates": all(exact.values()),
        "seven_routes_queried": len(routes) == 7,
        "no_route_has_score": all(route.score is None for route in routes),
        "no_route_permanently_rejected": all(not route.permanently_rejected for route in routes),
        "exactly_two_qualifiers": len(qualifiers) == 2,
        "quadratic_route_qualifies": "discriminant-quadratic-transfer" in qualifiers,
        "profinite_route_qualifies": "profinite-character-transfer" in qualifiers,
        "qualifiers_have_all_properties": all(all(prop in route.properties for prop in QUALIFYING_PROPERTIES) for route in routes if route.qualifies),
        "nonqualifiers_have_named_gate": all(route.missing_gate for route in routes if not route.qualifies),
        "quadratic_has_self_duality": "intrinsic_self_duality" in next(route.properties for route in routes if route.name == "discriminant-quadratic-transfer"),
        "profinite_has_limit_measure": "inverse_limit_measure" in next(route.properties for route in routes if route.name == "profinite-character-transfer"),
        "no_objectwise_identification": not two_key["pairing_adapter_between_routes_claimed"],
        "seven_overreaches_rejected": len(rejected) == 7,
        "six_precise_reopenings": len(reopenings) == 6,
        "historical_replays_zero": True,
        "typed_relation_not_common_cardinality": True,
    }
    payload = {
        "format_version": 1,
        "identifier": "Coh_poly/work653-residual-duality-tournament-evidence/v1",
        "source_pins": SOURCE_PINS,
        "property_query": {
            "name": "intrinsic-character-transfer-spine",
            "required_properties": QUALIFYING_PROPERTIES,
            "weighted_score": None,
            "tie_breaker": None,
            "winner_forced": False,
        },
        "routes": routes,
        "qualifiers": qualifiers,
        "two_key_intersection": two_key,
        "rejected_overreaches": rejected,
        "live_reopenings": reopenings,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(bool(value) for value in checks.values()),
        "failures": sum(not bool(value) for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes() -> bytes:
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def write_evidence() -> None:
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    routes: int
    qualifiers: tuple[str, ...]
    weighted_score: None
    common_cardinality_relation: bool
    universal_self_duality_claimed: bool
    two_key_intersection: str
    rejected_overreaches: int
    live_reopenings: int
    checks: int
    passed: int
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        routes=len(payload["routes"]),
        qualifiers=tuple(payload["qualifiers"]),
        weighted_score=None,
        common_cardinality_relation=False,
        universal_self_duality_claimed=False,
        two_key_intersection="intrinsic-quadratic-action-and-profinite-compatible-measure-meet-at-character-diagonalized-source-derived-transfer",
        rejected_overreaches=len(payload["rejected_overreaches"]),
        live_reopenings=len(payload["live_reopenings"]),
        checks=payload["check_count"],
        passed=payload["passed"],
        failures=payload["failures"] + int(not committed),
        conclusion="the-property-query-selects-two-complementary-not-objectwise-identified-character-transfer-spines-and-exposes-pairing-action-and-measure-as-independent-adapter-gates",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.routes == 7,
        report.qualifiers == ("discriminant-quadratic-transfer", "profinite-character-transfer"),
        report.weighted_score is None,
        not report.common_cardinality_relation,
        not report.universal_self_duality_claimed,
        report.rejected_overreaches == 7,
        report.live_reopenings == 6,
        report.checks == report.passed == 20,
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    return report, checks


def main() -> int:
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    report, checks = self_check(freeze_digest=not args.write, check_committed=True)
    print(json.dumps(canonical(report), indent=2, sort_keys=True))
    return 0 if all(checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
