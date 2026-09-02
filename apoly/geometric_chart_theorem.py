"""Work 756: publication checker and ledger generator for Theory 51."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
import re
from pathlib import Path


IDENTIFIER = "Coh_poly/work756-geometric-chart-theorem/v1"
ARCHIVE_PATH = "evidence/geometric-chart-theorem-v1.json"
LEDGER_PATH = "theorem-ledger-51.json"
EXPECTED_ARCHIVE_SHA256 = "20e537252003749f1ebfa25f8f123ce25ceef540cc50152d576c609f577379c2"
EXPECTED_LEDGER_SHA256 = "7dbe188978d48a99529923ca316dc8e55bf2eb2168313a813ac741d2dfbfe044"
EXPECTED_REPORT_DIGEST = "b84b6f6382e8a306be3114e73c399b65c8fbbc49c8c872e128c1acdcca5591d5"

WORK_HASHES = (
    "24cbcbeab6bffbe24be6476484677e28bf424e79dd920d3cfcbd8c5448409eb2",
    "21eefd8e53291276eabf4bb26cff717c48facadd835ca79e3ff21444124bf0bc",
    "fc4f8dcb6b87311e88777c18c5f99e1cfc66a7b8449401ef6553ed7bc869b4c7",
    "1de7b4a99bf3416cc2fab801867cdc39bc291de0d936e6742a0e2252dcf68769",
    "d5eedb1d9fbbc16de823e23f8293d5cc7568a69be0d91a00687b7ccc043d427f",
    "192d78469fb586263c1aadcbe34943a77bdbacc27aa8c2bd2adae5ce2fa8aefe",
    "2ee7a1fc2c8d009a2d1008f76198b4d5e808d68a01584878554fece69a8ea64a",
    "382b9841ad4a2eec863712a854d8b220f20be532de4bfbb04550e6a85d5d22d7",
    "965f94384bcaf9ba44c22ebe47c02419a7302f7677737e04bb8ef74e61ccdfd2",
    "5bb75d89c201692729082aff49cabdfe55be09306c03ee53aabe019ebc90a223",
    "3b62a92fde7cf6afa13f241a36e20fb050d9797c14a6e9882ddd6b753c446617",
    "938d3d4a9517f88760aa7fdc06b6f430c4609407417cd00b9536f5a649153d80",
    "6cf6f1c78c7ccf5138683d4c68f59e1ffc86357c79e2ad49b82e94bfd6f26b66",
    "be0e71b1134d3134577ea61bcc9892f4235f2a7aa004de3514ff8649473f693c",
    "a2cebcec573b58685890b433f5a4c2b752af781eb56378d6fb3b08adde589360",
    "c2cb7f8f25d95cf24567cedfca61d079c944cd8406fe41efb48d07dec33d8c2a",
    "3758b70e0cfb247c08d2b0d66ba47cc63050cd5ae14d85af1a81ffa4a7930f82",
)

EVIDENCE_NAMES = (
    "geometric-chart-charter-v1", "private-phantom-exactification-v1",
    "shared-phantom-obstruction-v1", "geometric-realization-gates-v1",
    "geometric-chart-kernel-v1", "geometric-chart-contexts-v1",
    "global-relation-chart-grammar-v1", "geometric-chart-recognition-v1",
    "packed-polygon-chart-v1", "polygon-coherence-chart-v1",
    "chart-metric-cost-v1", "relative-koszul-chart-v1",
    "nonlinear-positive-chart-v1", "guarded-analytic-chart-v1",
    "geometric-chart-blind-corpus-v1", "geometric-chart-reflection-v1",
    "geometric-chart-independent-checker-v1",
)

EVIDENCE_HASHES = (
    "dea91ba994792463ccbddafb29ea8f276ac077cab009df27a295f97285b54899",
    "4f10553a4ea4079794f7034d5e1e8e15d341ed6bda381c8c81de7b118baeddbf",
    "8d0ad5c29519e58e3eceab313419e50d2f9a5020cb5395997e4d288a50ce027e",
    "828a50964bcfa7f93a31efe199c72ccf9aadf38150cbd8cefc2b33edad5346ef",
    "007e4a1c950b85d0200bbe5d4223fc371148a16a2a5df7739d6357637a8dc28a",
    "8653c01aeaa35fc1d99ce2a612d50049f3191ac7f46b2ba265f74307f2e96df4",
    "006f625c24089e8f76cd898a690a22992f954fdc9fb6355bba86389587d1d6ca",
    "19a4bb4fc087b6df95a126542c66e0ee26a6c9a92b3e3e1e04f5dbdb3394afd2",
    "5959bfc2f04b8489d4eab3d22ecb4374563cf3b9dcfd8b6ee339558f84de5d89",
    "298a94c89797e04efd5d2bd15db54503b5013dc386cfa63bcab8b0d891ad1fa2",
    "572745f0a473d00d0da8068d1f624790b4d94539fe8301d91db50b2c57026e42",
    "b45f86faeb7e50cc398a4effb39877c896afb4524f33257ca685a441e1260476",
    "4e9f15600a39c4e5319ba95ee544fed785d15df9b11af84159fef91e05e1c20d",
    "d32232f5826043038aa7fa808a0cc0d5bdd6ebaf2bd148983268cd269654c388",
    "cf526ae257f9ff488c505af5aee32eb97b191a742fc183d87e268529f675208b",
    "96da2f57fe92a9e111fe03e8fda649da0b7a5f016fd3c1f34a48561d3f5a5dcd",
    "0aa8fbd4424123e2aeb384ac5086ffab247099fc1f66c1250fd154d847c2ba58",
)

DOC_PINS = (
    ("theory-51.md", "abc0c63cdc028274bef743a8fcb7793162ed53319baf301ed2977c51782fef68"),
    ("geometric-chart-observer-atlas.md", "00a8f4f1d16b93613844ce5258f329bb1c2838d4123ea0eedfbf06c964b8b2c0"),
    ("geometric-relation-chart.md", "675c1a82a4377b278ae2661c525d5dbc08b6a51f369a9bf496f282fb2ab83591"),
    ("typed-complex.md", "e9ef999e4da3f7c1ef8d20243f791f3a7d79432dee2a5b8c9ddf586c13aa3220"),
    ("operation-fold-geometry.md", "7aa77667a2313d08dc8d93b6039e2629e2a9a8c3b899aa8e2dd8aeb15e0b39ef"),
    ("distortion-associahedral-atlas.md", "cb3b5a2ddb887c8b9387f3a75289fa6d9b43d7159d766b456f305a01930b5a5c"),
    ("env-lean/EnvLean/GeometricInsideOutside.lean", "e2dc2e3626839048b89dd3ed868b1e54df000d0e74519afec07ae5a081ea7d3c"),
)


def root():
    return Path(__file__).resolve().parents[1]


@dataclass(frozen=True, slots=True)
class TheoremRecord:
    id: str
    kind: str
    status: str
    statement: str
    scope: str
    dependencies: tuple[str, ...]
    artifacts: tuple[str, ...]


def tr(number, kind, status, statement, scope, dependencies=(), work=None):
    artifacts = () if work is None else (f"work-{work}.md",
        f"evidence/{EVIDENCE_NAMES[work-739]}.json")
    return TheoremRecord(f"T51.{number}", kind, status, statement, scope,
                         tuple(dependencies), artifacts)


RECORDS = (
    tr(1, "geometric-chart-charter", "promoted-definition", "A chart item is keyed by typed exposed boundary, guards, denotation, realization, residual, derivations, and cost.", "finite typed incidence schemas", work=739),
    tr(2, "private-rank-skip-exactification", "proved-bounded", "Every tested additive rank skip admits private contractible helper stages.", "endpoint and intermediate targets through depth seven", ("T51.1",), 740),
    tr(3, "private-retraction", "proved-bounded", "The private repair has qi=1 and iq-1=dH+Hd with acyclic relative quotient.", "Work-740 rational chain family", ("T51.2",), 740),
    tr(4, "shared-Maurer-Cartan-obstruction", "proved-linear", "Shared repairs require mixed sums delta_i delta_j+delta_j delta_i to vanish.", "finite linear repairs and generic expansion of D squared", ("T51.2",), 741),
    tr(5, "shared-relative-acyclicity", "proved-bounded", "Mixed-square compatibility does not imply homology neutrality; relative acyclicity is a second gate.", "28-pair repair atlas", ("T51.4",), 741),
    tr(6, "helper-rank-lower-bound", "proved-linear", "A rank-r curvature defect requires at least r linear helper channels.", "linear factorizations", ("T51.4",), 741),
    tr(7, "realization-ladder", "promoted-typed-boundary", "Formal, chain, homology, polygraphic, cellular, regular-CW, polyhedral, and metric realization are distinct gates.", "five separating 2-dimensional fixtures", ("T51.3",), 742),
    tr(8, "relational-chart-composition", "proved-finite", "Natural join and existential projection compose finite boundary relations.", "finite exact relations", ("T51.1",), 743),
    tr(9, "elimination-order-invariance", "proved-finite", "Canonical boundary denotation is independent of factor elimination order.", "four-factor cyclic binary fixture", ("T51.8",), 743),
    tr(10, "frontier-width-separation", "observed-bounded", "Equivalent orders can have different exposed frontier widths.", "width three versus four cyclic fixture", ("T51.9",), 743),
    tr(11, "semantic-key-packing", "proved-finite", "Equal full semantic keys pack derivations while unequal relations or guards remain separate.", "four-item finite fixture", ("T51.8",), 743),
    tr(12, "typed-context-action", "promoted-five-representations", "Outside contexts obey identity, composition, and congruence in five distinct typed actions.", "polynomial, proof, jet, fold, and metric panels", ("T51.8",), 744),
    tr(13, "relational-inside-outside", "proved-finite", "Equal inside relations remain equal after typed outside join and closure.", "binary equality/inequality fixture", ("T51.8", "T51.12"), 744),
    tr(14, "global-seed-grammar", "promoted-provisional-vocabulary", "A guarded 21-type 30-production grammar spans twelve active lineages.", "seed recognition vocabulary; not complete", ("T51.1",), 745),
    tr(15, "blinded-motif-recognition", "observed-bounded", "Typed incidence recognizes four hidden motifs amid near-miss decoys.", "27-node finite corpus", ("T51.14",), 746),
    tr(16, "Catalan-chart-packing", "proved-bounded", "Rooted polygon triangulations pack into quadratic interval items with Catalan root multiplicity.", "3 through 14 vertices", ("T51.11",), 747),
    tr(17, "polygon-inside-outside-count", "proved-combinatorial-panel", "Inside and outside Catalan counts multiply to diagonal occurrence multiplicity.", "rooted convex polygons in Work 747", ("T51.16", "T51.12"), 747),
    tr(18, "associahedral-ambiguity-links", "proved-bounded", "Two-diagonal completion fibers induce square or pentagon oriented closed links.", "rooted polygons through the decagon", ("T51.16",), 748),
    tr(19, "cost-truth-separation", "promoted-extraction-policy", "Pareto cost decorates representatives and is excluded from semantic equality.", "six illustrative realization vectors", ("T51.11",), 749),
    tr(20, "quotient-residual-metric", "proved-linear", "Section-dependent metric excess equals positive kernel residual energy.", "explicit surjective rational fold", ("T51.12",), 749),
    tr(21, "phantom-Schur-recovery", "proved-linear", "Schur elimination exactly recovers the pre-helper Hodge-like operator.", "explicit positive block operator", ("T51.3", "T51.20"), 749),
    tr(22, "relative-Koszul-chain-map", "proved-square-chart", "Facet substitutions induce chain maps of restricted Koszul complexes.", "square diagram over Q[x,y] with K(1,x,y)", ("T51.12",), 750),
    tr(23, "relative-Koszul-totalization", "proved-square-chart", "D=partial_rel+(-1)^p d_K squares to zero.", "432 basis probes on the nonconstant square diagram", ("T51.22",), 750),
    tr(24, "target-corank-two-divisors", "proved-exact-fixture", "All fifteen lift Pluecker coordinates are genuinely quadratic and require a nonlinear relation object.", "n=6,k=2,q=2 Vandermonde fixture", ("T51.14",), 751),
    tr(25, "Pluecker-relation-cells", "promoted-algebraic", "Quadratic divisor nodes obey ternary four-index Pluecker relation cells.", "fifteen fixture cells plus generic four-vector Lean identity", ("T51.24",), 751),
    tr(26, "positive-boundary-correspondence", "proved-finite-model", "Multivalued positive presentation transport is a total semantics-commuting span.", "six parent and three boundary integer presentations", ("T51.8",), 751),
    tr(27, "guarded-EML-jets", "proved-bounded", "EML differential, inverse, and cube-root laws hold on exact rational formal jets.", "orders one through ten at guarded centers", ("T51.12", "T51.14"), 752),
    tr(28, "branch-local-system", "proved-symbolic-model", "Logarithm branches form an integer local system with cocycle and monodromy retained.", "five symbolic lifts and local germs", ("T51.27",), 752),
    tr(29, "integration-affine-fiber", "proved-formal-panel", "Indefinite integration is an affine fiber and oriented FTC/Stokes and integration by parts hold exactly.", "one-variable rational formal polynomials", ("T51.12",), 752),
    tr(30, "fiberwise-descent", "promoted-universal-set-law", "An observer descends through a quotient exactly when constant on its kernel pair; graph retention recovers source data.", "generic section theorem in Lean and 1,924 finite cases", ("T51.8", "T51.13"), 755),
    tr(31, "acyclic-kernel-control", "promoted-qualified", "An acyclic chain kernel preserves homology while a nonacyclic kernel need not.", "fresh two-term rational controls; standard chain criterion", ("T51.30",), 755),
    tr(32, "regular-ambiguity-link-gate", "promoted-bounded-criterion", "Common core requires a connected 2-regular oriented semantic link before regular 2-cell promotion.", "33,864 simple graphs through six vertices plus polygon fixtures", ("T51.7", "T51.18"), 755),
    tr(33, "semantic-span-composition", "promoted-universal-relational-law", "Total semantics-commuting spans compose associatively by relational join.", "generic Lean theorem and 4,096 binary relation triples", ("T51.8", "T51.26", "T51.30"), 755),
    tr(34, "reflective-discovery-gate", "validated-bounded-method", "Blind feature search creates visibility only; independent reconstruction adjudicates candidates.", "twenty-record corpus, 35 implications, twelve adjudications", ("T51.15",), 755),
    tr(35, "geometric-inside-outside-synthesis", "promoted-layered-synthesis", "Interfaces, kernel pairs, ambiguity links, residuals, and typed contexts form a common compositional framework across the active lineages.", "the scoped Theory-51 packet", tuple(f"T51.{n}" for n in (3,7,8,12,18,20,23,25,28,30,32,33)), 755),
    tr(36, "general-phantom-realization", "open-realization", "Characterize which private/shared exactifications admit regular CW or polyhedral realizations.", "beyond the separating fixtures", ("T51.3", "T51.7")),
    tr(37, "separator-complexity", "open-complexity", "Prove width-sensitive complexity bounds for arbitrary incidence charts.", "general factor hypergraphs", ("T51.9", "T51.10")),
    tr(38, "grammar-completeness", "open-recognition", "Extend the grammar and determine a meaningful completeness class.", "global relation complex", ("T51.14", "T51.15")),
    tr(39, "global-higher-coherence", "open-coherence", "Determine which regular ambiguity links generate global proof coherence.", "beyond polygon square/pentagon faces", ("T51.18", "T51.32")),
    tr(40, "amplituhedron-residue-span", "open-positive-geometry", "Identify and prove the presentation correspondence for genuine amplituhedron residues.", "positive canonical-form boundaries", ("T51.26",)),
    tr(41, "nonlinear-Gale-duality", "open-nonlinear-geometry", "Construct nonlinear Gale/factorization geometry for quadratic divisor hypergraphs.", "target kernel corank greater than one", ("T51.24", "T51.25")),
    tr(42, "cellular-ring-Koszul-sheaf", "open-double-complex", "Extend relative/Koszul totalization to general cellular ring diagrams and secondary boundaries.", "beyond the square chart", ("T51.22", "T51.23")),
    tr(43, "global-analytic-sheaf", "open-analysis", "Build convergence-aware sheaf and monodromy semantics for guarded analytic cells.", "global analytic continuation and measures", ("T51.27", "T51.28", "T51.29")),
    tr(44, "nonlinear-residual-metric", "open-metric", "Make residual metrics functorial across nonlinear relations and positive spans.", "nonlinear and multivalued adapters", ("T51.20", "T51.21", "T51.26")),
    tr(45, "empirical-chart-superoptimization", "open-application", "Compare chart packing and higher coherence with e-graphs and polyhedral compiler systems.", "real workloads and measured hardware costs", ("T51.10", "T51.19", "T51.34")),
)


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


def ledger_payload():
    closed = tuple(row for row in RECORDS if not row.status.startswith("open-"))
    opened = tuple(row for row in RECORDS if row.status.startswith("open-"))
    payload = {
        "format_version": 1,
        "theory": "Theory 51",
        "title": "Geometric inside-outside charts for the global relation complex",
        "records": RECORDS,
        "summary": {"records": len(RECORDS), "closed_or_scoped": len(closed),
                    "open": len(opened)},
    }
    payload["ledger_digest"] = digest({**payload, "ledger_digest": ""})
    return payload


def ledger_bytes():
    return (json.dumps(canonical(ledger_payload()), indent=2, sort_keys=True)
            + "\n").encode()


def all_source_pins():
    works = tuple((f"work-{number}.md", hash_value)
                  for number, hash_value in zip(range(739, 756), WORK_HASHES))
    evidence = tuple((f"evidence/{name}.json", hash_value)
                     for name, hash_value in zip(EVIDENCE_NAMES, EVIDENCE_HASHES))
    return works + evidence + DOC_PINS


def source_rows():
    rows = []
    for path, expected in all_source_pins():
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    pins = source_rows()
    evidence = tuple(json.loads((root() / f"evidence/{name}.json").read_text())
                     for name in EVIDENCE_NAMES)
    theory = (root() / "theory-51.md").read_text()
    atlas = (root() / "geometric-chart-observer-atlas.md").read_text()
    lean = (root() / DOC_PINS[-1][0]).read_text()
    ids = tuple(row.id for row in RECORDS)
    id_positions = {identifier: index for index, identifier in enumerate(ids)}
    dependencies_ordered = all(
        dependency in id_positions and id_positions[dependency] < index
        for index, row in enumerate(RECORDS) for dependency in row.dependencies)
    artifacts_exist = all((root() / artifact).exists()
                          for row in RECORDS for artifact in row.artifacts)
    ledger_raw = ledger_bytes()
    ledger_committed = ((root() / LEDGER_PATH).exists()
                        and (root() / LEDGER_PATH).read_bytes() == ledger_raw)
    theorem_names = re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean,
                               flags=re.MULTILINE)
    checks = {
        "forty_one_source_pins_exact": len(pins) == 41 and all(row["exact"] for row in pins),
        "seventeen_evidence_archives": len(evidence) == 17,
        "all_archives_pass": all(row["failures"] == 0 for row in evidence),
        "four_hundred_eight_inherited_checks": sum(row["check_count"] for row in evidence) == 408,
        "all_inherited_checks_pass": sum(row["passed"] for row in evidence) == 408,
        "seventeen_work_titles": all((root() / f"work-{number}.md").read_text().startswith(f"# Work {number}") for number in range(739, 756)),
        "forty_five_records": len(RECORDS) == 45,
        "record_ids_sequential": ids == tuple(f"T51.{number}" for number in range(1, 46)),
        "record_ids_unique": len(set(ids)) == 45,
        "dependencies_resolve_backward": dependencies_ordered,
        "all_declared_artifacts_exist": artifacts_exist,
        "thirty_five_closed_or_scoped": sum(not row.status.startswith("open-") for row in RECORDS) == 35,
        "ten_open_reopenings": sum(row.status.startswith("open-") for row in RECORDS) == 10,
        "every_record_scoped": all(row.scope for row in RECORDS),
        "ledger_bytes_match": ledger_committed,
        "ledger_sha_frozen": not EXPECTED_LEDGER_SHA256 or hashlib.sha256(ledger_raw).hexdigest() == EXPECTED_LEDGER_SHA256,
        "theory_has_twenty_four_equations": all(f"51.{number}" in theory for number in range(1, 25)),
        "theory_states_freeze_rule": "Freeze evidence, not ontology" in theory,
        "theory_has_explicit_frontier": "## 14. Explicit frontier" in theory,
        "atlas_has_twelve_lineages": all(name in atlas for name in ("poly", "ETP", "EML", "fold", "factorization", "object-per-dimension", "Work2 topology", "metric", "positive geometry", "virtual index", "path integral", "dynamics")),
        "charter_marks_execution": "Theory 51 closure" in (root() / "geometric-relation-chart.md").read_text(),
        "typed_complex_updated": "Post–Theory-50 geometric chart realization" in (root() / "typed-complex.md").read_text(),
        "fold_document_updated": "Theory 51: folds as chart descent" in (root() / "operation-fold-geometry.md").read_text(),
        "metric_atlas_updated": "Theory 51 chart and ambiguity-link row" in (root() / "distortion-associahedral-atlas.md").read_text(),
        "ten_Lean_theorems": len(theorem_names) == 10,
        "Lean_has_no_proof_escape": all(token not in lean for token in ("sorry", "axiom", "admit")),
        "private_exactification_published": any(row.kind == "private-rank-skip-exactification" for row in RECORDS),
        "fiberwise_descent_published": any(row.kind == "fiberwise-descent" and row.status == "promoted-universal-set-law" for row in RECORDS),
        "relative_Koszul_published": any(row.kind == "relative-Koszul-totalization" for row in RECORDS),
        "nonlinear_divisor_published": any(row.kind == "target-corank-two-divisors" for row in RECORDS),
        "reflection_not_theorem_prover": evidence[-2]["status"].startswith("visibility candidates"),
        "three_held_out_answers": len(evidence[-1]["held_out_answers"]) == 3,
        "historical_work_replays_zero": all(row.get("historical_work_replays") == 0 for row in evidence),
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "ledger": {"path": LEDGER_PATH,
                   "sha256": hashlib.sha256(ledger_raw).hexdigest(),
                   "records": len(RECORDS)},
        "inherited": {"archives": len(evidence), "checks": 408,
                      "historical_work_replays": 0},
        "publication": {"theory": "theory-51.md",
                        "atlas": "geometric-chart-observer-atlas.md",
                        "living_documents": tuple(path for path, _ in DOC_PINS[2:6]),
                        "formal_spine": DOC_PINS[-1][0]},
        "status_counts": {status: sum(row.status == status for row in RECORDS)
                          for status in sorted({row.status for row in RECORDS})},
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
    ledger_path: str
    ledger_sha256: str
    records: int
    closed_or_scoped: int
    open_reopenings: int
    inherited_archives: int
    inherited_checks: int
    Lean_theorems: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    ledger_raw = ledger_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw
                and (root() / LEDGER_PATH).exists()
                and (root() / LEDGER_PATH).read_bytes() == ledger_raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        LEDGER_PATH, hashlib.sha256(ledger_raw).hexdigest(), 45, 35, 10,
        17, 408, 10, payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "Theory-51-publishes-geometric-inside-outside-charts-as-a-layered-framework-of-relations-contexts-kernel-pairs-ambiguity-links-and-residuals-with-ten-explicit-reopenings",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, (report.records, report.closed_or_scoped, report.open_reopenings) == (45, 35, 10),
        (report.inherited_archives, report.inherited_checks) == (17, 408),
        report.Lean_theorems == 10, report.checks == report.passed == 33,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.ledger_sha256 == EXPECTED_LEDGER_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 756 geometric chart theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
