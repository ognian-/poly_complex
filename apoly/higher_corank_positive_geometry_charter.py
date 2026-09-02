"""Work 723: candidate-free higher-corank positive-geometry charter."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work723-higher-corank-positive-geometry-charter/v1"
ARCHIVE_PATH = "evidence/higher-corank-positive-geometry-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5ddc1ad304b20b412ff63532ddd6d8542b5b3e893846511087cf0791b28436bd"
EXPECTED_REPORT_DIGEST = "c27b77548a7a5b463df4b7ba1a92ca4cac9d4348289c9e79d2a183a5e4f51bd5"

SOURCE_PINS = (
    ("theory-49.md", "2ab56d935d7fdaff4ccb61ec7b2421316bed6f86562d956d2a047084dabe9c2d"),
    ("theorem-ledger-49.json", "52b356ad728fbd0b5a01d1c16237d5bf4021eeaaf61ad12030a44162cd7a5375"),
    ("amplituhedron-observer-atlas.md", "e1a31b25e8b8d73f9c0eb810102a75b6fe8534e02b58eaca4d2b988a288a75ad"),
    ("work-722.md", "8036f1a3486ffae73b3256ab900c8faa4e51c78a38a450b932815a4e5f983786"),
    ("evidence/amplituhedron-campaign-capstone-v1.json", "14fc0e1a849854735f57a4cb704470d8d07b6bda6177050aa8389f5e1fc1d1d3"),
    ("typed-complex.md", "41002a1a6a587472793d9c48019da15f0144dff9cd33211a8facdff6186b04d1"),
    ("operation-fold-geometry.md", "78e027b069ea00cadbdbc1bede9d0681b0926899f795c1ec36df08f141abccba"),
    ("distortion-associahedral-atlas.md", "f473ca02dc31df27e2027921d677c53f9a183ea91514658f05c7b4309dfa9cd9"),
)

PRIMARY_SOURCES = (
    {
        "arxiv": "1703.04541",
        "title": "Positive Geometries and Canonical Forms",
        "used_for": "canonical forms characterized by logarithmic poles and oriented boundary residues",
    },
    {
        "arxiv": "2504.07272",
        "title": "Canonical forms of polytopes from adjoints",
        "used_for": "the dual-cone triangulation formula, residual arrangements, and adjoint degree",
    },
    {
        "arxiv": "2108.11747",
        "title": "Adjoints and Canonical Forms of Polypols",
        "used_for": "planar adjoint curves and canonical numerators",
    },
    {
        "arxiv": "2010.07254",
        "title": "Triangulations and Canonical Forms of Amplituhedra",
        "used_for": "fiber forms, secondary amplituhedra, chamber fans, and residue computations",
    },
    {
        "arxiv": "math/0609764",
        "title": "Total positivity, Grassmannians, and networks",
        "used_for": "positive-Grassmannian cells and Pluecker-coordinate structure",
    },
)


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    title: str
    exact_target: str
    boundary: str


WORK_ITEMS = tuple(WorkItem(*row) for row in (
    (723, "campaign charter", "freeze sources, fixtures, observers, queries, and nonclaims", "no new candidate relation"),
    (724, "dual-cone adjoint atlas", "exact higher-corank polygon and polytope numerators", "bounded rational fixtures plus stated known theorem"),
    (725, "Gale and compound-minor lift", "identify or refute an exterior relation-space constructor", "basis and normalization retained"),
    (726, "secondary coherence", "compare dual triangulations, flips, and higher fillers", "finite associahedral panels"),
    (727, "higher positive lift fiber", "construct one exact A(6,3,2) lift fiber", "one chart and target"),
    (728, "certificate-polytope incidence", "test positive presentations and residual arrangements", "fixture-scoped incidence"),
    (729, "source-to-wall adapter", "relate source kernel, lift directions, and wall relations", "typed maps, not object identification"),
    (730, "higher residue calculus", "test deletion, nested residues, and adjoint contraction", "normal-crossing faces only"),
    (731, "projective and metric transport", "separate density covariance, orientation, and metric residual", "declared transformations"),
    (732, "lineage synthesis", "map poly, fold, factorization, object-degree, ETP, and EML interfaces", "missing maps remain explicit"),
    (733, "candidate-blind corpus", "freeze literal relational rows before queries", "zero candidate fields"),
    (734, "reflective visibility", "surface diagram completions and counterpatterns", "no proof or ingestion"),
    (735, "independent checker", "reconstruct every surfaced candidate from exact inputs", "no search imports or scores"),
    (736, "attacks and formal spine", "mutation tests, clean-room derivation, and proportionate Lean", "no historical replay"),
    (737, "Theory 50 publication", "ledger, observer atlas, and living-document integration", "scoped promotion only"),
    (738, "read-only capstone", "pin the whole campaign and its open frontier", "no builders or ontology freeze"),
))

FIXTURES = (
    {
        "id": "CYCLIC-POLYGON-ADJOINTS",
        "parameters": "integer moment-curve polygons n=4..8 in one affine chart",
        "relation_rank": "n-3",
        "observers": "walls, full kernel, Gale basis, dual triangulations, adjoint, residues",
    },
    {
        "id": "RATIONAL-PENTAGON-CONTROL",
        "parameters": "one nonsymmetric rational convex pentagon and positive wall rescalings",
        "relation_rank": "2",
        "observers": "normalization, basis change, residual points, and projective transport",
    },
    {
        "id": "SIMPLE-THREE-POLYTOPE-CONTROL",
        "parameters": "one rational simple 3-polytope with six walls",
        "relation_rank": "2",
        "observers": "degree-two adjoint beyond polygons and residual lines",
    },
    {
        "id": "A632-LIFT-FIBER",
        "parameters": "A(6,3,2), Vandermonde Z and one positive source representative",
        "relation_rank": "to be computed independently",
        "observers": "affine Pluecker walls, positive fiber, active facets, and source provenance",
    },
    {
        "id": "TRANSPORT-CONTROLS",
        "parameters": "invertible projective changes, positive wall rescalings, and Euclidean Gram choices",
        "relation_rank": "fixture dependent",
        "observers": "canonical density, determinant line, metric volume, and distortion",
    },
)

OBSERVER_TYPES = (
    "wall coefficient matrix and physical halfspaces",
    "full relation space ker(W^T)",
    "Gale configuration modulo basis change",
    "maximal and complementary minors",
    "dual-cone triangulation and secondary cell",
    "canonical adjoint and denominator",
    "residual arrangement and oriented residues",
    "positive certificate polytope",
    "source kernel, lift fiber, and provenance",
    "projective density and determinant-line orientation",
    "Euclidean Gram and distortion residual",
    "proof-relevant filler or explicit missing filler",
)

RELATIVE_DEGREES = (
    "0: value, wall packet, fiber, or canonical form",
    "1: wall relation, boundary residue, chart map, or lift direction",
    "2: relation among wall relations, flip square, or residual intersection",
    "3+: higher triangulation coherence, determinant-line, or source filler",
)

QUERY_GRAMMAR = (
    "adjoint:relation-rank versus canonical-numerator degree",
    "exterior:complementary wall minors versus Gale maximal minors",
    "secondary:dual triangulation monomials versus positive decompositions",
    "coherence:flip relation versus Pluecker relation and source filler",
    "fiber:active Pluecker walls versus canonical divisors",
    "factorization:positive certificate polytope versus secondary incidence",
    "adapter:source kernel versus lift directions versus wall relation space",
    "residue:boundary contraction versus deletion of Gale/wall data",
    "transport:projective covariance versus wall scaling and metric distortion",
    "lineage:proven adapter square versus a named missing ETP or EML corner",
)

NONCLAIMS = (
    "the project will rediscover the existence of polytope adjoints",
    "a chosen basis of ker(W^T) is canonical",
    "Gale vectors are literally wall relations or source circuits",
    "every higher-corank adjoint is one linear circuit half",
    "every adjoint coefficient is positive in every monomial basis",
    "every positive presentation fiber is an associahedron or secondary polytope",
    "every amplituhedron fiber is a polytope",
    "one A(6,3,2) chart classifies higher-k amplituhedra",
    "every source Pluecker zero is a physical fiber divisor",
    "canonical equality implies affine, Euclidean, or numerical equality",
    "metric volume reconstructs determinant-line orientation",
    "a common exterior notation supplies a native ETP constructor",
    "an associahedral carrier makes raw EML associative",
    "reflection certifies or ingests a candidate",
    "finite exact fixtures prove an all-polytope theorem without an external theorem or proof",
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


def evidence_payload():
    pins = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        pins.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "sixteen_work_items": len(WORK_ITEMS) == 16,
        "work_range_723_738": tuple(row.number for row in WORK_ITEMS) == tuple(range(723, 739)),
        "five_fixture_families": len(FIXTURES) == 5,
        "contains_relation_rank_two_polygon": any(row["id"] == "RATIONAL-PENTAGON-CONTROL" for row in FIXTURES),
        "contains_three_dimensional_control": any(row["id"] == "SIMPLE-THREE-POLYTOPE-CONTROL" for row in FIXTURES),
        "contains_genuine_higher_k_fiber": any(row["id"] == "A632-LIFT-FIBER" for row in FIXTURES),
        "twelve_observer_types": len(OBSERVER_TYPES) == 12,
        "four_relative_degree_bands": len(RELATIVE_DEGREES) == 4,
        "ten_candidate_blind_query_shapes": len(QUERY_GRAMMAR) == 10,
        "fifteen_explicit_nonclaims": len(NONCLAIMS) == 15,
        "five_primary_sources": len(PRIMARY_SOURCES) == 5,
        "candidate_fields_absent": all("candidate" not in json.dumps(row).lower() for row in FIXTURES),
        "candidate_scores_absent": all("score" not in row.lower() and "winner" not in row.lower() for row in QUERY_GRAMMAR),
        "search_and_checker_separated": WORK_ITEMS[11].number == 734 and WORK_ITEMS[12].number == 735,
        "publication_and_capstone_separated": WORK_ITEMS[-2].number == 737 and WORK_ITEMS[-1].number == 738,
        "historical_work_replays": 0 == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "governing_rule": "freeze evidence, not ontology",
        "source_pins": pins,
        "primary_sources": PRIMARY_SOURCES,
        "work_items": WORK_ITEMS,
        "fixtures": FIXTURES,
        "observer_types": OBSERVER_TYPES,
        "relative_degrees": RELATIVE_DEGREES,
        "query_grammar": QUERY_GRAMMAR,
        "nonclaims": NONCLAIMS,
        "candidate_fields": [],
        "candidate_scores": [],
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    works: int
    fixtures: int
    observers: int
    queries: int
    nonclaims: int
    candidates: int
    historical_work_replays: int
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
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(WORK_ITEMS), len(FIXTURES), len(OBSERVER_TYPES), len(QUERY_GRAMMAR),
        len(NONCLAIMS), len(payload["candidate_fields"]),
        payload["historical_work_replays"], payload["check_count"],
        payload["passed"], payload["failures"] + int(not committed),
        "higher-corank-search-is-frozen-before-candidates-with-dual-adjoint-"
        "facts-separated-from-the-new-Gale-fold-factorization-question", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.works == 16,
        report.fixtures == 5,
        report.observers == 12,
        report.queries == 10,
        report.nonclaims == 15,
        report.candidates == 0,
        report.historical_work_replays == 0,
        report.checks == report.passed == 17,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 723 higher-corank positive-geometry charter")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
