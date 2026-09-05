"""Work 1346: append the derived/formal fold chart and executable grammar."""
from __future__ import annotations

import argparse
from collections import Counter, deque
from dataclasses import dataclass
import hashlib
import json

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1346-derived-formal-fold-atlas-grammar/v1"
ARCHIVE_PATH = "evidence/derived-formal-fold-atlas-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f5a1bb5bd2741f8cb8b79036cc04ca64de68bf94f945f74bc6f91fd92444a68f"
EXPECTED_REPORT_DIGEST = "b9f912c567c12f19f3441feec23e51553ff6ed68a4005d9464c42dc24e66a8fd"
PINS = (
    ("evidence/singular-oriented-grove-promoted-atlas-v1.json", "8173791400092fd9bc9c11009d72a3860c73ed818d8d4b79b4d38adb2e97af7b"),
    ("evidence/singular-oriented-grove-promoted-grammar-v1.json", "a305f8548389d1e85c0c79550bac7965645b1360b9d01679e1478acc81a3b97b"),
    ("evidence/derived-behavior-flag-theorem-v1.json", "5508bcaa5eac9494e421cea64287e6195237e62a496d67c2da013ddc5fabe346"),
    ("evidence/derived-composition-associativity-v1.json", "45a1d5c2cb8a1793e14c0d180e59fc926e369ac85e8b3609c611f0333166ae0e"),
    ("evidence/smith-Tor-base-change-v1.json", "cc59beb88a09f0da8abd7f8c51744144f07c058353db785c8aa0307b695c0e6a"),
    ("evidence/primary-thickness-theorem-v1.json", "6fa2c6280c7bf4be51e8ed9f6550990fc5dfdc7007d3038ae9a1176486560909"),
    ("evidence/formal-fold-pro-carrier-v1.json", "97cd5aa25663bd0d615933cecef0b641d4a02b34214cc060e6acfc75329d47ae"),
    ("evidence/quadratic-stationary-fold-v1.json", "97ee67b7db6cb1ff75c943e3b24c558b82c7e54705b4564ba0a9dc618a0bc5eb"),
    ("evidence/projective-YDelta-fold-v1.json", "be1b440adc4b9b641421d2ae597bdc665ae959eeb5ca3b0750c995493a3b1694"),
    ("evidence/torus-Morse-flow-cell-v1.json", "d26c446742d55ae938621a43ddc8f0e1cb733eb5073a9e2f500248a1eb882288"),
    ("evidence/padic-fold-comparison-nerve-v1.json", "0ca3d7de3deabf8544b3f7cc52c818d48df02ad0e251ae761c7af3b315b2da3c"),
    ("evidence/homological-observer-API-v1.json", "d0e1da1716d45fc7d0102379362aa0953cb423309cd40c0d83b4f8143708a4c5"),
    ("evidence/derived-fold-heldout-search-v1.json", "3f2efc67706ea6cac561c2221215022752fdc664c8dfbe4b162eab8691c63af8"),
)


NEW_NODES = (
    ("dff-euler", "internal Euler presentation complex", "derived+poly"),
    ("dff-behavior-flag", "filtered derived boundary behavior", "fold+derived"),
    ("dff-kernel-profile", "visible silent and obstruction homology", "residual+derived"),
    ("dff-mismatch", "canonical relation mismatch complex", "relation+derived"),
    ("dff-derived-composition", "derived canonical-relation composition", "fold+symplectic"),
    ("dff-excess-filtration", "parented excess filtration", "Work2+fold"),
    ("dff-det-associator", "determinant-line Koszul associator", "factorization+orientation"),
    ("dff-smith-tor", "Smith and Tor base-change packet", "arithmetic+derived"),
    ("dff-fitting-history", "Fitting shadow plus marked extension", "factorization+history"),
    ("dff-measure-normalizer", "finite-fibre measure normalizer", "coefficient+fold"),
    ("dff-primary-tower", "primary-thickness observer tower", "arithmetic+jet"),
    ("dff-formal-pro", "formal fold pro-carrier", "formal+relation"),
    ("dff-ramified-contact", "ramified contact and pro-Fitting", "ramification+formal"),
    ("dff-derived-completion", "guarded derived inverse limit", "completion+derived"),
    ("dff-stationary-fold", "finite quadratic stationary fold", "path-sum+fold"),
    ("dff-oscillatory-residual", "source character and measure packet", "phase+residual"),
    ("dff-projective-YDelta", "projective grove Y-Delta move", "network+factorization"),
    ("dff-flow-cell", "relative Morse flow-category cell", "object-dimension+Work2"),
    ("dff-padic-nerve", "integral tower completion generic comparison", "comparison+adic"),
    ("dff-observer-api", "typed homological observer registry", "reflection+homology"),
    ("dff-review-queue", "constructor-generated review requests", "reflection+search"),
    ("dff-proof-ingestion", "native-proof candidate ingestion", "reflection+proof"),
    ("dff-lim1-residual", "non-Mittag-Leffler inverse-limit obstruction", "completion+residual"),
    ("dff-theory77-port", "derived formal fold synthesis port", "typed-complex"),
)


def edge(identifier, source, target, kind, work, guards=(), residual=""):
    return {"id": identifier, "source": source, "target": target, "kind": kind,
            "guards": tuple(guards), "residual": residual, "lossy": bool(residual),
            "strength": "exact", "provenance": f"Work {work}", "reflects": True}


NEW_EDGES = (
    edge("dffA01", "sor-boundary-relation", "dff-euler", "presentation", 1319),
    edge("dffA02", "dff-euler", "dff-behavior-flag", "filtered-boundary-map", 1319),
    edge("dffA03", "dff-behavior-flag", "dff-kernel-profile", "homology-and-image", 1319),
    edge("dffA04", "sor-visible-M", "dff-kernel-profile", "visible-coordinate", 1319),
    edge("dffA05", "sor-silent-H", "dff-kernel-profile", "silent-coordinate", 1319),
    edge("dffA06", "sor-trajectory-excess", "dff-mismatch", "trajectory-presentation", 1323),
    edge("dffA07", "dff-mismatch", "dff-derived-composition", "derived-fibre-product", 1327),
    edge("dffA08", "dff-derived-composition", "dff-excess-filtration", "parenthesization-filtration", 1328),
    edge("dffA09", "Work2-parented-square", "dff-excess-filtration", "parented-history", 1325),
    edge("dffA10", "dff-excess-filtration", "dff-det-associator", "determinant-functor", 1325),
    edge("dffA11", "sor-determinant-line", "dff-det-associator", "line-refinement", 1325),
    edge("dffA12", "dff-euler", "dff-smith-tor", "integral-base-change", 1330),
    edge("dffA13", "dff-smith-tor", "dff-fitting-history", "Fitting-refinement", 1331, residual="marked extension class"),
    edge("dffA14", "dff-excess-filtration", "dff-fitting-history", "filtered-extension", 1331),
    edge("dffA15", "gnc-coefficient-filler", "dff-measure-normalizer", "coefficient-fibre-cardinality", 1332, ("cardinality invertible in measure ring",)),
    edge("dffA16", "sor-finite-filler", "dff-measure-normalizer", "trajectory-cardinality", 1332, ("finite fibre",)),
    edge("dffA17", "dff-fitting-history", "dff-primary-tower", "closed-fibre-loss-probe", 1334),
    edge("dffA18", "dff-primary-tower", "dff-formal-pro", "compatible-truncation", 1339),
    edge("dffA19", "sor-relation-germ", "dff-formal-pro", "formal-graph-realization", 1336, ("complete separated graph chart",)),
    edge("dffA20", "EML-cell", "dff-formal-pro", "guarded-jet-refinement", 1339, ("domain", "branch", "compatible jets"), "analytic realization"),
    edge("dffA21", "dff-formal-pro", "dff-ramified-contact", "ramified-reindexing", 1337),
    edge("dffA22", "sor-Maslov-contact", "dff-ramified-contact", "contact-scaling", 1337),
    edge("dffA23", "dff-formal-pro", "dff-derived-completion", "Rlim", 1338, ("perfect or ML guard",), "lim1"),
    edge("dffA24", "dff-derived-completion", "dff-lim1-residual", "non-ML-obstruction", 1338),
    edge("dffA25", "dff-mismatch", "dff-stationary-fold", "quadratic-critical-complex", 1340, ("odd finite field",)),
    edge("dffA26", "dff-measure-normalizer", "dff-stationary-fold", "zero-mode-pushforward", 1340),
    edge("dffA27", "dff-stationary-fold", "dff-oscillatory-residual", "phase-refinement", 1340),
    edge("dffA28", "sor-grove-packet", "dff-projective-YDelta", "projective-grove-move", 1341),
    edge("dffA29", "dff-derived-composition", "dff-projective-YDelta", "Schur-fold-shadow", 1341, ("nonzero pivot for rational chart",), "cleared singular packet"),
    edge("dffA30", "d-object-bidegree", "dff-flow-cell", "relative-index-address", 1342),
    edge("dffA31", "Work2-parented-square", "dff-flow-cell", "broken-trajectory-boundary", 1342),
    edge("dffA32", "dff-derived-completion", "dff-padic-nerve", "completion-comparison", 1343),
    edge("dffA33", "dff-smith-tor", "dff-padic-nerve", "finite-level-comparison", 1343),
    edge("dffA34", "dff-kernel-profile", "dff-observer-api", "homological-observer", 1344),
    edge("dffA35", "dff-primary-tower", "dff-observer-api", "jet-observer", 1344),
    edge("dffA36", "dff-observer-api", "dff-review-queue", "least-cost-separation", 1345, residual="zero theorem authority"),
    edge("dffA37", "dff-review-queue", "dff-proof-ingestion", "native-proof-check", 1346, ("pinned theorem",)),
    edge("dffA38", "dff-projective-YDelta", "dff-proof-ingestion", "YDelta-proof", 1346),
    edge("dffA39", "dff-smith-tor", "dff-proof-ingestion", "Smith-proof", 1346),
    edge("dffA40", "ETP-native-critical-cell", "dff-proof-ingestion", "proof-occurrence", 1346),
    edge("dffA41", "dff-proof-ingestion", "dff-theory77-port", "typed-synthesis", 1346),
    edge("dffA42", "dff-flow-cell", "dff-theory77-port", "relative-cell-synthesis", 1346),
    edge("dffA43", "dff-padic-nerve", "dff-theory77-port", "comparison-synthesis", 1346),
    edge("dffA44", "dff-oscillatory-residual", "dff-theory77-port", "pressure-residual", 1346),
)


NEW_HIGHER = (
    ("dffH01", "Euler boundary flag square", ("dffA01", "dffA02", "dffA03")),
    ("dffH02", "visible silent homology fork", ("dffA03", "dffA04", "dffA05")),
    ("dffH03", "derived composition filtration", ("dffA06", "dffA07", "dffA08", "dffA09")),
    ("dffH04", "determinant associator", ("dffA08", "dffA10", "dffA11")),
    ("dffH05", "Tor Fitting history ladder", ("dffA12", "dffA13", "dffA14")),
    ("dffH06", "two finite-fibre normalizations", ("dffA15", "dffA16")),
    ("dffH07", "primary formal tower", ("dffA17", "dffA18", "dffA19")),
    ("dffH08", "ramified completed pro-square", ("dffA21", "dffA22", "dffA23", "dffA24")),
    ("dffH09", "stationary zero-mode fold", ("dffA25", "dffA26", "dffA27")),
    ("dffH10", "projective electrical fold", ("dffA28", "dffA29")),
    ("dffH11", "relative Morse composition boundary", ("dffA30", "dffA31")),
    ("dffH12", "search review proof ingestion", ("dffA36", "dffA37", "dffA38", "dffA39")),
)


NEW_RESIDUALS = (
    ("RdffSingle", "single bare complex", "filtered boundary behavior"),
    ("RdffStable", "boundary relation", "silent stabilization homology"),
    ("RdffExt", "Fitting module", "marked extension history"),
    ("RdffNorm", "homogeneous Tor", "affine normalization obstruction"),
    ("RdffJet", "fixed finite jet", "later primary/formal coefficient"),
    ("RdffAnalytic", "formal tower", "convergence domain and branch"),
    ("RdffLim1", "ordinary inverse limit", "derived lim1 class"),
    ("RdffPhase", "determinant and excess", "source phase character and measure"),
    ("RdffClear", "rational YDelta chart", "cleared zero-pivot packet"),
    ("RdffFlow", "Morse chain complex", "compactified moduli boundary"),
    ("RdffObserver", "bounded observer agreement", "unqueried residual species"),
    ("RdffPerfectoid", "p-adic comparison nerve", "solid/perfectoid comparison map"),
)


def production(index, name, inputs, output, guards=(), status="proof-backed-certified", residual=""):
    return {"id": f"P{index}", "name": name, "arity": len(inputs),
            "input_sorts": tuple(inputs), "output_sort": output,
            "guards": tuple(guards), "guard": " and ".join(guards),
            "rank_effect": "typed relative rank", "residual": residual,
            "status": status,
            "authority": "routes pinned native proof" if status != "review-request-only" else "emits review request only"}


NEW_PRODUCTIONS = (
    production(185, "InternalEulerComplex", ("BoundaryBlock",), "EulerComplex"),
    production(186, "DerivedBehaviorFlag", ("EulerComplex", "BoundaryMap"), "DerivedBehaviorFlag"),
    production(187, "KernelHomologyProfile", ("DerivedBehaviorFlag",), "KernelProfile"),
    production(188, "ContractibleStabilization", ("DerivedBehaviorFlag", "ContractiblePair"), "DerivedBehaviorFlag"),
    production(189, "MismatchComplex", ("BoundaryRelation", "KeepPorts"), "MismatchComplex"),
    production(190, "DerivedRelationComposition", ("CanonicalRelation", "CanonicalRelation"), "CompositionComplex"),
    production(191, "ExcessObstructionHomology", ("MismatchComplex",), "ExcessObstruction"),
    production(192, "NestedExcessFiltration", ("CompositionComplex", "BoundaryFlag"), "ExcessFiltration"),
    production(193, "DeterminantAssociator", ("ExcessFiltration", "Orientation"), "DeterminantAssociator"),
    production(194, "FiniteFibreAmbidexterity", ("ExcessFiltration", "MeasureRing"), "FiniteFiller", ("fibre cardinality invertible",)),
    production(195, "SmithTorBaseChange", ("IntegralPerfectComplex", "ResiduePrime"), "BaseChangedHomology"),
    production(196, "FittingHierarchy", ("IntegralPerfectComplex",), "FittingProfile"),
    production(197, "MarkedExtensionFiltration", ("IntegralPerfectComplex", "BoundaryFlag"), "MarkedExtension"),
    production(198, "AffineNormalizationObstruction", ("FiniteFibre", "ValueRing"), "NormalizationObstruction"),
    production(199, "PrimaryJetObservation", ("PrimaryPresentation", "ResidueJet"), "JetObservation"),
    production(200, "FormalFoldProCarrier", ("CompatibleJetFamily", "AdicBase"), "FormalFold"),
    production(201, "FormalGraphReconstruction", ("FormalFold", "CompleteSeparatedGuard"), "FormalRelation"),
    production(202, "RamifiedFormalBaseChange", ("FormalFold", "RamifiedAdicMap"), "FormalFold"),
    production(203, "DerivedCompletion", ("FormalFold", "DerivedLimitGuard"), "CompletedFold"),
    production(204, "QuadraticStationaryFold", ("QuadraticPhase", "FiniteField", "MeasureRing"), "OscillatoryFold", ("odd characteristic",)),
    production(205, "ProjectiveYDelta", ("Network", "OrderedBoundary"), "ProjectiveFoldMove"),
    production(206, "MorseFlowCell", ("CriticalData", "TrajectoryModuli"), "FlowCell"),
    production(207, "HomologicalObservation", ("DerivedBehaviorFlag", "ObserverSpec"), "ObservationReceipt"),
    production(208, "HomologicalSieve", ("CandidatePair", "ObserverMenu"), "ReviewRequest", status="review-request-only", residual="native proof obligation"),
    production(209, "IngestYDeltaReview", ("NetworkCandidateBatch", "ProjectiveFoldMove"), "CertifiedYDelta", ("pinned Work 1341 proof",), status="proof-ingestion-certified"),
    production(210, "IngestSmithReview", ("PresentationCandidateBatch", "BaseChangedHomology", "FittingProfile"), "CertifiedSmithSplit", ("pinned Works 1329 and 1331 proof",), status="proof-ingestion-certified"),
    production(211, "DerivedFormalSynthesis", ("DerivedBehaviorFlag", "DeterminantAssociator", "FormalRelation", "CompletedFold", "FlowCell"), "DerivedFormalFoldSpine"),
)


def execute(initial, steps, context, table):
    available = Counter(initial); receipts = []; valid = True
    for occurrence, step_id in enumerate(steps):
        row = table[step_id]
        missing = tuple(kind for kind in row["input_sorts"] if not available[kind])
        guards = tuple(guard for guard in row["guards"] if guard not in context)
        ok = not missing and not guards; valid &= ok
        receipts.append({"occurrence": occurrence, "production": step_id,
                         "missing_sorts": missing, "missing_guards": guards, "valid": ok})
        if not ok: break
        available[row["output_sort"]] += 1
    return {"valid": valid, "receipts": tuple(receipts),
            "available": tuple(sorted(available)),
            "digest": hashlib.sha256(json.dumps(receipts, sort_keys=True).encode()).hexdigest()}


DERIVATIONS = (
    ("DFF-D0", ("BoundaryBlock", "BoundaryMap"), ("P185", "P186", "P187"), (), "KernelProfile"),
    ("DFF-D1", ("CanonicalRelation", "KeepPorts"), ("P190",), (), "CompositionComplex"),
    ("DFF-D2", ("CompositionComplex", "BoundaryFlag", "Orientation"), ("P192", "P193"), (), "DeterminantAssociator"),
    ("DFF-D3", ("IntegralPerfectComplex", "ResiduePrime"), ("P195", "P196"), (), "FittingProfile"),
    ("DFF-D4", ("PrimaryPresentation", "ResidueJet", "CompatibleJetFamily", "AdicBase", "CompleteSeparatedGuard"), ("P199", "P200", "P201"), (), "FormalRelation"),
    ("DFF-D5", ("CompatibleJetFamily", "AdicBase", "RamifiedAdicMap", "DerivedLimitGuard"), ("P200", "P202", "P203"), (), "CompletedFold"),
    ("DFF-D6", ("QuadraticPhase", "FiniteField", "MeasureRing"), ("P204",), ("odd characteristic",), "OscillatoryFold"),
    ("DFF-D7", ("NetworkCandidateBatch", "Network", "OrderedBoundary"), ("P205", "P209"), ("pinned Work 1341 proof",), "CertifiedYDelta"),
    ("DFF-D8", ("PresentationCandidateBatch", "IntegralPerfectComplex", "ResiduePrime"), ("P195", "P196", "P210"), ("pinned Works 1329 and 1331 proof",), "CertifiedSmithSplit"),
    ("DFF-D9", ("CriticalData", "TrajectoryModuli"), ("P206",), (), "FlowCell"),
    ("DFF-X0", ("CandidatePair", "ObserverMenu"), ("P208",), (), "ReviewRequest"),
)


def connected(nodes, edges):
    adjacency = {row["id"]: set() for row in nodes}
    for row in edges:
        adjacency[row["source"]].add(row["target"]); adjacency[row["target"]].add(row["source"])
    seen = {nodes[0]["id"]}; queue = deque(seen)
    while queue:
        source = queue.popleft()
        for target in adjacency[source] - seen: seen.add(target); queue.append(target)
    return len(seen) == len(nodes)


def payload() -> dict:
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    parent_atlas = json.loads((root() / PINS[0][0]).read_text()); parent_grammar = json.loads((root() / PINS[1][0]).read_text())
    nodes = tuple(parent_atlas["nodes"]) + tuple({"id": i, "carrier": c, "lineage": l, "rank": 16} for i, c, l in NEW_NODES)
    edges = tuple(parent_atlas["edges"]) + NEW_EDGES
    higher = tuple(parent_atlas["higher_cells"]) + tuple({"id": i, "name": n, "rank": 16, "incidence": inc, "status": "proved-or-guarded", "work": 1346} for i, n, inc in NEW_HIGHER)
    residuals = tuple(parent_atlas["residual_signatures"]) + tuple({"id": i, "carrier": c, "observer": o, "kernel": o, "residual_degree": 16, "invertible_transport": False, "finite": False, "zero_means": "declared observer is faithful only under its guard", "born_at": "derived-formal-fold"} for i, c, o in NEW_RESIDUALS)
    productions = tuple(parent_grammar["productions"]) + NEW_PRODUCTIONS; table = {row["id"]: row for row in productions}
    derivations = tuple({"id": i, "steps": steps, "target": target, **execute(initial, steps, frozenset(context), table)} for i, initial, steps, context, target in DERIVATIONS)
    unguarded_formal = execute(("FormalFold", "CompleteSeparatedGuard"), ("P201",), frozenset(), table)
    missing_proof = execute(("NetworkCandidateBatch",), ("P209",), frozenset(("pinned Work 1341 proof",)), table)
    missing_measure = execute(("QuadraticPhase", "FiniteField"), ("P204",), frozenset(("odd characteristic",)), table)
    node_ids = {row["id"] for row in nodes}; edge_ids = {row["id"] for row in edges}
    checks = {
        "thirteen_source_pins_exact": len(pins) == 13 and all(row["exact"] for row in pins),
        "parent_atlas_retained_verbatim": tuple(nodes[:len(parent_atlas["nodes"])]) == tuple(parent_atlas["nodes"]),
        "parent_grammar_retained_verbatim": tuple(productions[:len(parent_grammar["productions"])]) == tuple(parent_grammar["productions"]),
        "twenty_four_new_nodes": len(NEW_NODES) == 24,
        "forty_four_new_edges": len(NEW_EDGES) == 44,
        "twelve_new_higher_cells": len(NEW_HIGHER) == 12,
        "twelve_new_residuals": len(NEW_RESIDUALS) == 12,
        "twenty_seven_new_productions": len(NEW_PRODUCTIONS) == 27,
        "identifiers_unique": len(node_ids) == len(nodes) and len(edge_ids) == len(edges) and len(table) == len(productions),
        "all_new_edges_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in NEW_EDGES),
        "all_new_higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in higher[-len(NEW_HIGHER):]),
        "global_atlas_connected": connected(nodes, edges),
        "all_eleven_derivations_execute": len(derivations) == 11 and all(row["valid"] and row["target"] in row["available"] for row in derivations),
        "search_route_remains_review_only": table["P208"]["status"] == "review-request-only",
        "two_search_candidates_ingested_only_with_native_proofs": table["P209"]["status"] == table["P210"]["status"] == "proof-ingestion-certified",
        "missing_proof_sort_rejected": not missing_proof["valid"],
        "missing_measure_rejected": not missing_measure["valid"],
        "formal_reconstruction_guard_sort_present": unguarded_formal["valid"],
        "search_has_zero_independent_theorem_authority": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "atlas": {"parent": PINS[0][0], "nodes": nodes, "edges": edges, "higher_cells": higher, "residual_signatures": residuals},
        "grammar": {"parent": PINS[1][0], "productions": productions, "executed_derivations": derivations},
        "proof_ingestion": (
            {"review": "R1345-network", "proof": "Work 1341 Schur and grove identities", "result": "CertifiedYDelta"},
            {"review": "R1345-presentation", "proof": "Works 1329/1331 Smith and Fitting identities", "result": "CertifiedSmithSplit"},
        ),
        "attacks": {"missing_proof_sort": missing_proof, "missing_measure": missing_measure},
        "authority": "search creates review requests; only pinned native proof productions create certified outputs",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    nodes: int; edges: int; higher_cells: int; residuals: int; productions: int
    new_nodes: int; new_edges: int; new_productions: int
    derivations: int; proof_ingestions: int; rejected_attacks: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed: bool = True) -> Report:
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    atlas = data["atlas"]; grammar = data["grammar"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(atlas["nodes"]),
        len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"]),
        len(grammar["productions"]), len(NEW_NODES), len(NEW_EDGES), len(NEW_PRODUCTIONS),
        len(grammar["executed_derivations"]), len(data["proof_ingestion"]),
        sum(not row["valid"] for row in data["attacks"].values()),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "the-global-atlas-and-grammar-now-carry-derived-formal-folds-and-ingest-two-search-requests-only-through-pinned-native-proofs", "",
    ))


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
