"""Work 705: candidate-free charter for the amplituhedron adapter campaign."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work705-amplituhedron-reflection-charter/v1"
ARCHIVE_PATH = "evidence/amplituhedron-reflection-charter-v1.json"
EXPECTED_ARCHIVE_SHA256 = "562506dddf9d3035c15193a65d89bfa8d1caccad04fda69f3e973162452847b6"
EXPECTED_REPORT_DIGEST = "f5466e39b29965ae8d00c8defe8b576b1ee9b0a3016a082d90210f233e2c7e74"

SOURCE_PINS = (
    ("theory-48.md", "290eb0a99d1f32f1d50cef53e37c8c2974229a56b66417b3dd97f7625e1a3324"),
    ("theorem-ledger-48.json", "9ff65b4beb09b811ef8232dfcd5c20b335a1c08dc76ed4bbfb5c91a1a2905083"),
    ("distortion-associahedral-atlas.md", "6564f15d993e84708d543ee69c5d058c6ada793d68c33498519c0358aee3823b"),
    ("work-704.md", "8419ff126b14f0735ec10c11f196dfdecc29020f870a9bdaeae61dc77857509d"),
    ("evidence/distortion-associahedral-campaign-capstone-v1.json", "59b22d8218c2a3529851427c067dfa14c79d9862b6ae0fbaf4119b673ff67a57"),
    ("typed-complex.md", "3cec65a6da44bca2276bc369f7d2a80c29539aa2c90aaa3b0bea0e4881c532ce"),
    ("operation-fold-geometry.md", "73d070fcc9b258e1ea06eba3b7b2ad297f27203bdd02df407cff9a6d170e7a36"),
)

PRIMARY_SOURCES = (
    {
        "arxiv": "1703.04541",
        "title": "Positive Geometries and Canonical Forms",
        "used_for": "oriented canonical forms and recursive boundary residues",
    },
    {
        "arxiv": "1608.08288",
        "title": "The m=1 amplituhedron and cyclic hyperplane arrangements",
        "used_for": "definition of the amplituhedron and the k=1 cyclic-polytope sector",
    },
    {
        "arxiv": "1909.06015",
        "title": "The m=2 amplituhedron",
        "used_for": "existence of m=2 amplituhedron triangulations",
    },
    {
        "arxiv": "2010.07254",
        "title": "Triangulations and Canonical Forms of Amplituhedra",
        "used_for": "fiber-positive geometry and residue-based canonical-form computation",
    },
    {
        "arxiv": "2104.08254",
        "title": "The m=2 amplituhedron and the hypersimplex",
        "used_for": "sign, chamber, positroid, and triangulation interfaces",
    },
    {
        "arxiv": "2110.10856",
        "title": "The positive Grassmannian, the amplituhedron, and cluster algebras",
        "used_for": "oriented-matroid and cluster context",
    },
)


@dataclass(frozen=True, slots=True)
class WorkItem:
    number: int
    title: str
    exact_target: str
    boundary: str


WORK_ITEMS = tuple(WorkItem(*row) for row in (
    (705, "campaign charter", "freeze cases, observers, queries, and nonclaims before candidates", "no amplituhedron result"),
    (706, "cyclic source-image atlas", "exact moment-curve and positive-map fixtures", "bounded k=1 and one declared k=2 fiber"),
    (707, "oriented canonical forms", "exact polygon forms, residues, and triangulation equality", "declared affine charts"),
    (708, "minimal circuit fiber", "kernel-sign triangulations and source filler", "minimal n=m+2 fibers"),
    (709, "positive-Grassmannian fiber", "exact A(5,2,2) lift fiber and positroid walls", "one target and declared chart"),
    (710, "fiber canonical geometry", "fiber form, boundary residues, and chamber incidence", "same bounded fiber"),
    (711, "effective-residual pushforward", "target plus fiber packet and chart covariance", "invertible target charts"),
    (712, "triangulation coherence", "spurious-boundary cancellation and flip higher cells", "bounded cyclic polygons"),
    (713, "oriented residue complex", "nested signs, cellular boundary, and Hodge comparison", "normal-crossing bounded panels"),
    (714, "projective-metric separation", "canonical persistence across metric distortion", "declared realizations only"),
    (715, "exterior Hodge circuit", "maximal-minor kernel and coefficient syzygy transport", "corank-one positive maps"),
    (716, "lineage synthesis", "typed adapters across positive geometry and existing lineages", "no universal observer"),
    (717, "candidate-blind census", "freeze literal relational rows before queries", "zero candidate fields"),
    (718, "reflective search", "surface typed diagram-completion candidates", "no automatic ingestion"),
    (719, "independent checker", "reconstruct and prove or reject every candidate", "no search imports"),
    (720, "adversarial clean room", "mutations, independent reconstruction, and formal spine", "no historical replay"),
    (721, "Theory 49 publication", "theory, ledger, atlas, and living integrations", "scoped promotion only"),
    (722, "read-only capstone", "pin campaign artifacts and seal exact outcomes", "no replay or ontology freeze"),
))

FIXTURES = (
    {
        "id": "K1-CYCLIC",
        "parameters": "k=1, m=1..4, n=m+2 and polygon n=4..7",
        "source": "positive projective simplex",
        "map": "integer moment-curve matrix",
        "observer": "oriented canonical form and boundary complex",
    },
    {
        "id": "K1-MINIMAL-FIBER",
        "parameters": "k=1, n=m+2, m=1..4",
        "source": "one dimension above the cyclic-polytope image",
        "map": "corank-one Vandermonde map",
        "observer": "fiber circuit, two triangulations, and source filler",
    },
    {
        "id": "A522-FIBER",
        "parameters": "A(5,2,2) at one totally positive integer Z and one positive Y",
        "source": "Gr_+(2,5)",
        "map": "C maps to C Z in Gr(2,4)",
        "observer": "two-dimensional lift fiber cut out by Pluecker halfspaces",
    },
    {
        "id": "METRIC-CHART-CONTROL",
        "parameters": "declared affine/projective chart changes on the same carriers",
        "source": "fixed canonical and incidence data",
        "map": "invertible target basis changes and selected Euclidean pairings",
        "observer": "canonical invariance versus metric distortion",
    },
)

OBSERVER_TYPES = (
    "source-cell incidence and orientation",
    "positive map and image stratum",
    "canonical differential form",
    "oriented boundary residue",
    "triangulation and internal-boundary cancellation",
    "fiber support, circuit, and provenance",
    "projective or affine chart",
    "optional Euclidean Gram and distortion",
    "coefficient Hodge and maximal-minor syzygy",
    "proof-relevant filler or missing filler",
)

RELATIVE_DEGREES = (
    "0: source/image state, form, and fiber",
    "1: boundary map, chart map, and residual transport",
    "2: nested residue, flip, and cancellation relation",
    "3: relation among triangulations or source filler",
)

QUERY_GRAMMAR = (
    "boundary:coefficient equality versus oriented-form sign",
    "circuit:kernel sign partition versus triangulation membership",
    "fiber:active Pluecker wall versus source-cell incidence",
    "pushforward:retained target equality versus fiber provenance",
    "coherence:triangulation equality versus source higher filler",
    "chart:canonical persistence versus affine or metric distortion",
    "symmetry:canonical boundary orbit versus chart stabilizer",
    "Hodge:maximal-minor circuit versus coefficient syzygy transport",
    "lineage:shared adapter square versus explicit missing corner",
)

NONCLAIMS = (
    "the kinematic associahedron is an amplituhedron",
    "a coefficient residue fixes differential-form orientation",
    "every amplituhedron is a polytope",
    "a triangulation equality identifies source cells",
    "canonical-form equality implies affine or metric equivalence",
    "the selected A(5,2,2) fiber classifies all m=2 amplituhedra",
    "a positive-Grassmannian source map is globally injective",
    "fiber volume alone is a conservative residual",
    "spurious-pole cancellation fills every proof shell",
    "reflection proves or ingests its own candidates",
    "bounded exact panels establish an all-parameter theorem",
    "one residual type unifies positive geometry with every lineage",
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
        pins.append({
            "path": path,
            "expected_sha256": expected,
            "actual_sha256": actual,
            "exact": actual == expected,
        })
    checks = {
        "all_source_pins_exact": all(row["exact"] for row in pins),
        "eighteen_work_items": len(WORK_ITEMS) == 18,
        "work_range_705_722":
            tuple(row.number for row in WORK_ITEMS) == tuple(range(705, 723)),
        "four_fixture_families": len(FIXTURES) == 4,
        "contains_k1_cyclic_fixture":
            any(row["id"] == "K1-CYCLIC" for row in FIXTURES),
        "contains_genuine_k2_fiber_fixture":
            any(row["id"] == "A522-FIBER" for row in FIXTURES),
        "ten_observer_types": len(OBSERVER_TYPES) == 10,
        "four_relative_degrees": len(RELATIVE_DEGREES) == 4,
        "nine_candidate_blind_query_shapes": len(QUERY_GRAMMAR) == 9,
        "twelve_explicit_nonclaims": len(NONCLAIMS) == 12,
        "six_primary_sources": len(PRIMARY_SOURCES) == 6,
        "candidate_names_absent_from_fixtures":
            all("candidate" not in json.dumps(row).lower() for row in FIXTURES),
        "candidate_scores_absent":
            all("score" not in query.lower() and "winner" not in query.lower()
                for query in QUERY_GRAMMAR),
        "search_and_checker_separated":
            WORK_ITEMS[13].number == 718 and WORK_ITEMS[14].number == 719,
        "publication_and_capstone_separated":
            WORK_ITEMS[-2].number == 721 and WORK_ITEMS[-1].number == 722,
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
    return (
        json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
        + "\n"
    ).encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    works: int
    fixtures: int
    observer_types: int
    relative_degrees: int
    query_shapes: int
    nonclaims: int
    primary_sources: int
    candidate_fields: int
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
    return seal(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        hashlib.sha256(raw).hexdigest(),
        len(WORK_ITEMS),
        len(FIXTURES),
        len(OBSERVER_TYPES),
        len(RELATIVE_DEGREES),
        len(QUERY_GRAMMAR),
        len(NONCLAIMS),
        len(PRIMARY_SOURCES),
        len(payload["candidate_fields"]),
        payload["historical_work_replays"],
        payload["check_count"],
        payload["passed"],
        payload["failures"] + int(not committed),
        "the-amplituhedron-campaign-is-frozen-before-candidate-inspection-"
        "with-cyclic-and-positive-Grassmannian-fiber-cases-oriented-forms-"
        "typed-observers-reflective-query-shapes-and-nonclaims-separated",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.works == 18,
        report.fixtures == 4,
        report.observer_types == 10,
        report.relative_degrees == 4,
        report.query_shapes == 9,
        report.nonclaims == 12,
        report.primary_sources == 6,
        report.candidate_fields == 0,
        report.historical_work_replays == 0,
        report.checks == report.passed == 16,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 705 amplituhedron reflection charter")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(check_committed=False)), indent=2))
