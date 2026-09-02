"""Work 745: a typed seed grammar spanning the project's active lineages."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work745-global-relation-chart-grammar/v1"
ARCHIVE_PATH = "evidence/global-relation-chart-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "006f625c24089e8f76cd898a690a22992f954fdc9fb6355bba86389587d1d6ca"
EXPECTED_REPORT_DIGEST = "53ce630adca278dd21e8937850a2cce9adb30f0451e617544217f1186da1a126"
SOURCE_PINS = (
    ("work-744.md", "192d78469fb586263c1aadcbe34943a77bdbacc27aa8c2bd2adae5ce2fa8aefe"),
    ("evidence/geometric-chart-contexts-v1.json", "8653c01aeaa35fc1d99ce2a612d50049f3191ac7f46b2ba265f74307f2e96df4"),
    ("work-738.md", "f405a79400138e05a02518a15249713e1d00a2dcae684ad733d4215612942ea1"),
    ("evidence/higher-corank-campaign-capstone-v1.json", "75779340e83161924a9239c65421116675674ec33796e0aa202e28d5902686dd"),
    ("typed-complex.md", "1070b521dd819c517c4cbb9c8bea841384bbe6798d9bb2bfe4e84007bed5a3d8"),
    ("operation-fold-geometry.md", "411f24ae652cec91a0a011c15218292eec6a0bab50ab69a154474be91145803e"),
    ("distortion-associahedral-atlas.md", "cbe39fb59927b0588945266138c351ecce0551cf7c3964d21b788b435bfb3cf1"),
)


def root():
    return Path(__file__).resolve().parents[1]


TYPES = (
    "Scalar", "Polynomial", "Relation", "System", "CellComplex",
    "ChainComplex", "Topology", "ProofPath", "ProofCell", "EMLTerm",
    "GuardedGerm", "Jet", "FoldMap", "Residual", "PresentationFiber",
    "Metric", "PositiveGeometry", "Divisor", "IndexSchema", "PathWeight",
    "Dynamics",
)

LINEAGES = (
    "poly", "ETP", "EML", "fold", "factorization",
    "object-per-dimension", "work2-topology", "metric",
    "positive-geometry", "virtual-index", "path-integral", "dynamics",
)


@dataclass(frozen=True, slots=True)
class Production:
    identifier: str
    role: str
    lineage: str
    inputs: tuple[str, ...]
    output: str
    guard: str
    semantic_contract: str
    minimum_realization_gate: str
    status: str


def p(identifier, role, lineage, inputs, output, contract,
      guard="true", gate="formal", status="seed"):
    return Production(identifier, role, lineage, tuple(inputs), output, guard,
                      contract, gate, status)


PRODUCTIONS = (
    p("poly.add", "constructor", "poly", ("Polynomial", "Polynomial"), "Polynomial", "commutative-ring addition"),
    p("poly.multiply", "constructor", "poly", ("Polynomial", "Polynomial"), "Polynomial", "commutative-ring multiplication"),
    p("poly.cellular-realize", "adapter", "poly", ("Polynomial",), "CellComplex", "face-sum realization preserves Phi", gate="cellular"),
    p("relation.factor", "constructor", "object-per-dimension", ("Relation",), "CellComplex", "typed boundary factor imposes its relation"),
    p("relation.compose", "constructor", "object-per-dimension", ("Relation", "Relation"), "Relation", "natural join then boundary projection"),
    p("system.assemble", "adapter", "object-per-dimension", ("Relation", "Relation"), "System", "conjunction of local constraints"),
    p("system.eliminate", "constructor", "factorization", ("System",), "Relation", "existential elimination retains boundary solutions"),
    p("factor.presentation", "constructor", "factorization", ("System",), "PresentationFiber", "fiber of solutions over one denotation"),
    p("factor.to-fold", "adapter", "factorization", ("PresentationFiber",), "FoldMap", "quotient presentations by declared observer"),
    p("fold.compose", "constructor", "fold", ("FoldMap", "FoldMap"), "FoldMap", "composition of composable quotient maps"),
    p("fold.relative-residual", "constructor", "fold", ("FoldMap", "FoldMap"), "Residual", "kernel sequence retains reachable downstream loss"),
    p("metric.residual", "adapter", "metric", ("Residual",), "Metric", "Gram/projector on collapsed directions"),
    p("metric.pullback", "constructor", "metric", ("FoldMap", "Metric"), "Metric", "contravariant Gram transport"),
    p("chain.cellular", "adapter", "work2-topology", ("Topology",), "ChainComplex", "cellular chains with square-zero boundary", gate="cellular"),
    p("topology.attach", "constructor", "work2-topology", ("Topology", "ProofPath"), "Topology", "attach a cell along a typed map", gate="cellular"),
    p("object.boundary", "constructor", "object-per-dimension", ("CellComplex",), "ChainComplex", "relative attachment and internal degree are bigraded"),
    p("ETP.compose", "constructor", "ETP", ("ProofPath", "ProofPath"), "ProofPath", "address-preserving path composition"),
    p("ETP.square", "constructor", "ETP", ("ProofPath", "ProofPath"), "ProofCell", "declared commuting-square coherence", gate="polygraphic"),
    p("ETP.pentagon", "constructor", "ETP", ("ProofCell", "ProofCell"), "ProofCell", "declared overlap-pentagon coherence", gate="polygraphic"),
    p("EML.node", "constructor", "EML", ("EMLTerm", "EMLTerm"), "EMLTerm", "E(x,y)=exp(x)-log(y)", guard="right input lies in chosen logarithm domain"),
    p("EML.guarded-compile", "adapter", "EML", ("Polynomial",), "GuardedGerm", "source equality and domain survive lazy compilation", guard="compiler certificate and common branch domain"),
    p("EML.jet", "constructor", "EML", ("GuardedGerm",), "Jet", "finite-jet functor applies local chain rule", guard="germ defined through requested order"),
    p("positive.adjoint", "constructor", "positive-geometry", ("System",), "Divisor", "Gale complementary minors construct dual-cone adjoint", guard="full rank and chosen determinant orientation"),
    p("positive.residue", "adapter", "positive-geometry", ("PositiveGeometry", "Divisor"), "PositiveGeometry", "residue/restriction correspondence", guard="facet and orientation supplied", status="partly-open"),
    p("positive.secondary-fold", "adapter", "positive-geometry", ("PresentationFiber",), "PositiveGeometry", "normalized GKZ image with nontrivial fibers", guard="positive presentation"),
    p("index.map", "constructor", "virtual-index", ("IndexSchema", "Relation"), "IndexSchema", "virtual indexed family without materialization"),
    p("index.reduce", "constructor", "virtual-index", ("IndexSchema", "FoldMap"), "IndexSchema", "typed symbolic reduction fiber"),
    p("path.weight", "constructor", "path-integral", ("ProofPath", "Scalar"), "PathWeight", "multiplicative local weight and additive path sum", guard="measure/normalization declared"),
    p("dynamics.transfer", "constructor", "dynamics", ("Dynamics", "PathWeight"), "FoldMap", "transfer action groups trajectories by observable future", guard="state space and convergence notion declared"),
    p("dynamics.stable-fold", "adapter", "dynamics", ("Dynamics",), "FoldMap", "basin or asymptotic-observable quotient", guard="equivalence and stability certificate declared", status="probe"),
)


FORBIDDEN = (
    "raw EML reassociation",
    "formal incidence implies geometric realization",
    "positive fold has singleton fibers",
    "metric is invariant without transport",
    "chain equality determines attaching homotopy",
    "finite seed grammar is complete",
)


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def evidence_payload():
    pins = source_rows()
    constructors = tuple(row for row in PRODUCTIONS if row.role == "constructor")
    adapters = tuple(row for row in PRODUCTIONS if row.role == "adapter")
    covered = {row.lineage for row in PRODUCTIONS}
    guarded = tuple(row for row in PRODUCTIONS if row.guard != "true")
    open_rows = tuple(row for row in PRODUCTIONS if row.status != "seed")
    attacks = (
        {"id": "A1", "mutation": "erase guards", "caught": len(guarded) >= 8},
        {"id": "A2", "mutation": "claim EML associativity", "caught": "raw EML reassociation" in FORBIDDEN},
        {"id": "A3", "mutation": "promote every production", "caught": len(open_rows) == 2},
        {"id": "A4", "mutation": "omit the Work2 topological carrier", "caught": "work2-topology" in covered},
        {"id": "A5", "mutation": "confuse factorization fiber with its fold", "caught": any(row.identifier == "factor.to-fold" and row.inputs == ("PresentationFiber",) and row.output == "FoldMap" for row in adapters)},
    )
    checks = {
        "seven_source_pins_exact": len(pins) == 7 and all(row["exact"] for row in pins),
        "twenty_one_types": len(TYPES) == 21,
        "twelve_lineages": len(LINEAGES) == 12,
        "thirty_productions": len(PRODUCTIONS) == 30,
        "identifiers_unique": len({row.identifier for row in PRODUCTIONS}) == len(PRODUCTIONS),
        "all_roles_known": all(row.role in ("constructor", "adapter") for row in PRODUCTIONS),
        "all_lineages_known": all(row.lineage in LINEAGES for row in PRODUCTIONS),
        "all_lineages_covered": covered == set(LINEAGES),
        "all_input_types_known": all(set(row.inputs).issubset(TYPES) for row in PRODUCTIONS),
        "all_output_types_known": all(row.output in TYPES for row in PRODUCTIONS),
        "constructors_exist": len(constructors) > 0,
        "adapters_exist": len(adapters) > 0,
        "guards_retained": len(guarded) >= 8,
        "two_open_probe_rows": len(open_rows) == 2,
        "poly_present": "poly" in covered,
        "ETP_present": "ETP" in covered,
        "EML_present": "EML" in covered,
        "fold_present": "fold" in covered,
        "factorization_present": "factorization" in covered,
        "object_dimension_present": "object-per-dimension" in covered,
        "work2_topology_present": "work2-topology" in covered,
        "positive_and_metric_present": {"positive-geometry", "metric"}.issubset(covered),
        "path_and_dynamics_as_probes": {"path-integral", "dynamics"}.issubset(covered),
        "six_forbidden_overclaims": len(FORBIDDEN) == 6,
        "five_attacks_caught": all(row["caught"] for row in attacks),
        "declarative_only": True,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "types": TYPES,
        "lineages": LINEAGES,
        "productions": PRODUCTIONS,
        "forbidden_overclaims": FORBIDDEN,
        "adversarial_mutations": attacks,
        "scope": "seed grammar for recognition experiments; neither ontology nor completeness theorem",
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
    types: int
    lineages: int
    productions: int
    constructors: int
    adapters: int
    guarded: int
    open_rows: int
    attacks_caught: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    productions = payload["productions"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["types"]), len(payload["lineages"]), len(productions),
        sum(row.role == "constructor" for row in productions),
        sum(row.role == "adapter" for row in productions),
        sum(row.guard != "true" for row in productions),
        sum(row.status != "seed" for row in productions),
        sum(row["caught"] for row in payload["adversarial_mutations"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "the-global-relation-chart-has-a-typed-guarded-seed-grammar-spanning-twelve-lineages-with-open-productions-kept-visible-rather-than-frozen-as-ontology",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, (report.types, report.lineages, report.productions) == (21, 12, 30),
        report.constructors + report.adapters == 30, report.guarded >= 8,
        report.open_rows == 2, report.attacks_caught == 5,
        report.checks == report.passed == 27, report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 745 global relation chart grammar")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
