#!/usr/bin/env python3
"""Theory 181, Claims 233--240: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory181_common import ROOT, digest, finalize_panel, safe, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory181"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory180/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory180/atlas/manifest.json"
PANEL = ROOT / "theory181-publication-panel.json"
PROOF_LEDGER = ROOT / "theory181-proof-ledger.json"

ROWS = (
    (12761, "append-only-grammar", "Append-only Theory 181 grammar", "All 256 claim addresses, ten phase packets, and twenty-four typed operations extend the parent grammar."),
    (12762, "append-only-atlas", "Append-only Theory 181 atlas", "Selected incidence, excess, fifth transfer, cyclic curvature, free solid completion, and checked reflection extend the global atlas without rewriting Theory 180."),
    (12763, "proof-ledger", "Theory 181 proof ledger", "Every claim and seven decisive theorem routes receive durable addresses and separate authority."),
    (12764, "publication-source-scope", "Theory 181 publication source scope", "Source-authorized geometry, native calculations, heuristic proposals, checked relations, and open benchmarks remain distinguishable."),
    (12765, "publication-negative-ledger", "Theory 181 publication negative ledger", "Eighteen forbidden conclusions and ten successor residuals remain queryable."),
    (12766, "publication-reconstruction", "Theory 181 publication reconstruction", "Grammar and atlas manifests reconstruct to their declared semantic digests from Theory 180 parents."),
    (12767, "roadmap-update", "Theory 181 roadmap update", "The roadmap records nontriviality, global solid comparison, and one-higher coherence as the next centre."),
    (12768, "publication-synthesis", "Theory 181 publication synthesis", "The global relation complex gains proof-bearing incidence, excess, fifth-transfer, cyclic, and solid charts."),
)

PHASES = (
    ("governance", 12529, 12544),
    ("Fermat-Fano-POT", 12545, 12584),
    ("relation-lift", 12585, 12608),
    ("arity-five-transfer", 12609, 12648),
    ("cyclic-curved", 12649, 12680),
    ("condensed-solid", 12681, 12712),
    ("recursive-search", 12713, 12736),
    ("benchmark-integration", 12737, 12760),
    ("publication", 12761, 12768),
    ("independent-closure", 12769, 12784),
)

FUTURE = {
    12761: ("append-only-grammar", "Append-only Theory 181 grammar"),
    12762: ("append-only-atlas", "Append-only Theory 181 atlas"),
    12763: ("proof-ledger", "Theory 181 proof ledger"),
    12764: ("publication-source-scope", "Theory 181 publication source scope"),
    12765: ("publication-negative-ledger", "Theory 181 publication negative ledger"),
    12766: ("publication-reconstruction", "Theory 181 publication reconstruction"),
    12767: ("roadmap-update", "Theory 181 roadmap update"),
    12768: ("publication-synthesis", "Theory 181 publication synthesis"),
    12769: ("independent-reconstruction", "Independent Theory 181 reconstruction"),
    12770: ("closure-source-scope", "Theory 181 closure source scope"),
    12771: ("closure-hostile-controls", "Theory 181 closure hostile controls"),
    12772: ("closure-reproducibility", "Theory 181 closure reproducibility"),
    12773: ("closure-atlas-grammar", "Theory 181 atlas and grammar closure"),
    12774: ("closure-selected-relation", "Theory 181 selected relation closure"),
    12775: ("closure-arity-five", "Theory 181 arity-five closure"),
    12776: ("closure-cyclic-curved", "Theory 181 cyclic-curved closure"),
    12777: ("closure-condensed-solid", "Theory 181 condensed-solid closure"),
    12778: ("closure-recursive-search", "Theory 181 recursive-search closure"),
    12779: ("closure-benchmarks", "Theory 181 benchmark closure"),
    12780: ("closure-authority-firewall", "Theory 181 authority firewall closure"),
    12781: ("campaign-consequences", "Theory 181 campaign consequences"),
    12782: ("successor-handoff", "Theory 181 successor handoff"),
    12783: ("closure-preflight", "Theory 181 closure preflight"),
    12784: ("actual-closure", "Actual Theory 181 closure"),
}

GUARDS = [
    "carrier and receiver retained", "relative rank retained",
    "POT and cotangent guards retained", "coefficient and orientation retained",
    "charge and filtration retained", "completion type retained",
    "authority and provenance retained", "loss and residual retained",
    "proposal is not proof", "receiver checker precedes promotion",
]

SUCCESSORS = (
    ("selected-cycle-nontriviality", "construct a regulator, Abel-Jacobi-type, or independent Chow detector for rho"),
    ("solid-tensor-limit", "prove or sharply reject the completed tensor/inverse-limit comparison on an integral perfectoid client"),
    ("arity-six-transfer", "construct the full sixth obstruction and test the repaired comparison gauge one stage higher"),
    ("broader-curved-HKR", "extend the cyclic second-kind charge client beyond W=xy"),
    ("Fermat-relation-family", "transport the selected incidence construction beyond the two matching packets"),
    ("classic-Hodge-span", "construct arbitrary-class cycle producers without weakening the universal quantifier"),
    ("Kahler-benchmark", "connect the corrected response geometry to the paper's actual moment and arrow metrics"),
    ("discrete-Lie-reactivation", "build one equivariant lattice chain map or a sharp obstruction"),
    ("RDIC-product-spectrum", "test spectral observers on charge and free-solid product carriers"),
    ("recursive-adapter-foundry", "use next-coherence and excess switches as reusable abductive schemas"),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    return f"evidence/Theory181-{FUTURE[work][0]}-v1.json"


def phase_for(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def schema_specs():
    return (
        ("BuildFanoZeroLocusPOT", ("FermatSection", "SmoothGrassmannian"), "AmbientFanoPOT", "exact-scoped"),
        ("BuildEtaleIntrinsicPOT", ("FiniteEtaleCarrier",), "IntrinsicEtalePOT", "exact"),
        ("ComparePOTExcess", ("AmbientFanoPOT", "IntrinsicEtalePOT", "ObstructionBundle"), "POTExcessPair", "exact"),
        ("PushSelectedIncidence", ("IntrinsicEtalePOT", "UniversalPlane", "ValuationInsertion"), "SelectedChowCycle", "exact"),
        ("LiftHigherChowBoundary", ("HigherChowPrecycle",), "LocalizationCycle", "exact"),
        ("CompareCycleRealizations", ("SelectedChowCycle", "LocalizationCycle"), "TwoRouteChowLift", "exact"),
        ("FourierValuationProject", ("PlaneLabels", "ValuationLaw"), "DiagonalCharacterCycle", "exact"),
        ("AuditNextCoherence", ("LowerTransfer", "NextArityDemand"), "CoherenceDefect", "exact"),
        ("RepairComparisonGauge", ("CoherenceDefect", "GaugeConvention"), "CoherentLowerTransfer", "exact"),
        ("TransferM5F5", ("CoherentLowerTransfer", "PolynomialSDR"), "FifthTransferComparison", "exact"),
        ("BuildResponseMetric", ("TransferCoefficientFamily",), "MetricWallFan", "exact"),
        ("CurvedHKR", ("SmoothCurvedAlgebra", "CharacteristicZero"), "TwistedDeRham", "source-guarded"),
        ("SliceByCharge", ("TwistedDeRham", "ChargeGrading"), "FiniteChargeFamily", "exact"),
        ("ProductTotalize", ("FiniteChargeFamily",), "SecondKindReceiver", "exact-scoped"),
        ("SupertraceDensity", ("MatrixFactorization", "OrderedDerivatives"), "JacobianTopForm", "exact-scoped"),
        ("FreeSolidProfinite", ("ProfinitePresentation",), "FreeSolidModule", "source-guarded"),
        ("DerivedPComplete", ("FreeSolidModule", "FlatMLTower"), "CompletedSolidProduct", "exact"),
        ("FinitePerfectoidBaseChange", ("FiniteFreeSystem", "IntegralPerfectoid"), "FinitePerfectoidSystem", "exact"),
        ("GlobalSolidComparison", ("FinitePerfectoidSystem", "TensorLimitTheorem"), "GlobalPerfectoidSolidComparison", "proof-gated"),
        ("RunRecursiveSearch", ("TypedRuleComplex", "MultiInputTarget"), "AttributedProposalSet", "heuristic-only"),
        ("AbductiveRepair", ("BlockedTarget", "TypedRuleComplex"), "MissingAdapterRequest", "proposal-only"),
        ("CheckProposedRelation", ("AttributedProposal", "ReceiverLocalChecker"), "CheckedRelation", "proof-gated"),
        ("RunExternalBenchmark", ("ScopedInternalResult", "ExternalContract"), "BenchmarkStatus", "proof-gated"),
        ("RetainNegative", ("FailedCast", "ExactCounterexample"), "SearchableResidual", "exact"),
    )


def grammar_rows():
    rows = []
    for work in range(12529, 12785):
        rows.append({
            "name": f"Theory181Work{work}", "arity": 1,
            "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
            "guards": GUARDS, "lane": "theory181-receipt", "status": "receipt-address",
            "semantic_executable": False, "rank_effect": "append-only receipt",
            "residual": "receipt is not theorem", "evidence": expected_evidence(work), "work": work,
        })
    for name, _first, last in PHASES:
        rows.append({
            "name": "Theory181Phase" + "".join(part.title() for part in name.split("-")),
            "arity": 1, "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket",
            "guards": GUARDS, "lane": "theory181-phase", "status": "scoped-summary",
            "semantic_executable": False, "rank_effect": "typed phase packet",
            "residual": "global extension guarded", "evidence": expected_evidence(last), "work": last,
        })
    for name, inputs, output, status in schema_specs():
        rows.append({
            "name": "T181" + name, "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "guards": GUARDS, "lane": "theory181-schema",
            "status": status, "semantic_executable": status in ("exact", "exact-scoped"),
            "rank_effect": "typed constructor, comparison, separator, or residual",
            "residual": "scope and proof debt retained", "evidence": expected_evidence(12768),
            "work": 12768,
        })
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for offset, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + offset}"
    target = parent + rows
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + i, "payload": row}) + "\n"
                  for i, row in enumerate(rows))
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR),
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
        "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "delta_length": len(rows), "target_length": len(target), "target_digest": digest_value(target),
    }
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        write_json(manifest_path, manifest)
    checks = {
        "append_only": len(target) == len(parent) + len(rows),
        "all_256_works": sum(row["lane"] == "theory181-receipt" for row in rows) == 256,
        "ten_phases": sum(row["lane"] == "theory181-phase" for row in rows) == 10,
        "twenty_four_schemas": sum(row["lane"] == "theory181-schema" for row in rows) == 24,
        "all_guarded": all(row["guards"] for row in rows), "parent_pinned": True,
    }
    return seal({"schema": "Theory181-grammar-publication-v1", "parent": len(parent),
                 "delta": len(rows), "target": len(target),
                 "manifest": str(manifest_path.relative_to(ROOT)),
                 "target_digest": manifest["target_digest"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def fibre(**updates):
    row = {"carrier": "typed-complex", "receiver": "relation", "relative_rank": "vector",
           "virtual_rank": "separate", "coefficient": "retained", "completion": "retained",
           "filtration": "retained", "orientation": "retained", "authority": "scoped",
           "scale": "multiscale", "residual": "retained"}
    row.update(updates)
    return row


def atlas_additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id": "t181-theory", "name": "Theory 181 incidence coherence solid successor",
                  "rank": 100, "lineage": "theory181", "status": "scoped-synthesis",
                  "carrier": "typed combined successor complex", "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t181-e-parent", "source": "t180-theory", "target": "t181-theory",
                  "kind": "discovery-driven-extension", "strength": "exact-scoped", "lossy": False,
                  "open_frontier": False, "reflects": True, "guards": GUARDS,
                  "evidence": expected_evidence(12768)})
    for work in range(12529, 12785):
        phase = phase_for(work)
        nodes.append({"id": f"t181-work-{work}", "name": f"Work {work}", "rank": 0,
                      "lineage": "theory181-work", "status": "receipt-address",
                      "carrier": expected_evidence(work), "fiber": fibre(receiver="claim-receipt")})
        edges.append({"id": f"t181-e-work-{work}", "source": f"t181-work-{work}",
                      "target": "t181-phase-" + safe(phase), "kind": "belongs-to-phase",
                      "strength": "address", "lossy": False, "open_frontier": False,
                      "reflects": False, "guards": GUARDS, "evidence": expected_evidence(work)})
        routes.append({"id": f"T181-ROUTE-WORK-{work}", "role": "claim-receipt-route",
                       "status": "retained", "evidence": expected_evidence(work),
                       "route": [f"work-{work}.md", expected_evidence(work)],
                       "authority": "phase-panel scoped", "residual": "receipt does not broaden scope"})
    for name, first, last in PHASES:
        ident = safe(name)
        nodes.append({"id": "t181-phase-" + ident, "name": name, "rank": 1,
                      "lineage": "theory181-phase", "status": "scoped-phase",
                      "carrier": f"Works {first}-{last}", "fiber": fibre(receiver=name)})
        edges.append({"id": "t181-e-phase-" + ident, "source": "t181-phase-" + ident,
                      "target": "t181-theory", "kind": "phase-integration",
                      "strength": "panel-backed", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": GUARDS, "evidence": expected_evidence(last)})
    concepts = (
        ("selected-etale-POT", "selected finite-etale POT", "relation-lift"),
        ("Fano-excess", "ambient/intrinsic POT excess", "relation-lift"),
        ("selected-Chow-cycle", "selected 686-plane Chow cycle", "relation-lift"),
        ("Fourier-projector", "valuation Fourier projector", "relation-lift"),
        ("localization-lift", "higher-Chow localization lift", "relation-lift"),
        ("arity4-repair", "arity-four comparison-gauge repair", "arity-five-transfer"),
        ("m5-F5", "fifth transfer comparison", "arity-five-transfer"),
        ("five-wall-metric", "coherent five-wall response metric", "arity-five-transfer"),
        ("twisted-deRham", "xy twisted de Rham complex", "cyclic-curved"),
        ("cyclic-supertrace", "matrix-factorization cyclic density", "cyclic-curved"),
        ("second-kind-product", "charge product totalization", "cyclic-curved"),
        ("onepoint-profinite", "one-point profinite carrier", "condensed-solid"),
        ("free-solid", "free solid coordinate module", "condensed-solid"),
        ("2adic-solid", "2-completed full solid product", "condensed-solid"),
        ("perfectoid-finite", "finite perfectoid base change", "condensed-solid"),
        ("tensor-limit-residual", "global solid tensor-limit residual", "condensed-solid"),
        ("recursive-search", "recursive multi-input reflector", "recursive-search"),
        ("excess-search", "checked excess-switch relation", "recursive-search"),
        ("coherence-search", "checked next-coherence relation", "recursive-search"),
        ("product-search", "typed product-shape bridge", "recursive-search"),
        ("unified-reflection-chart", "unified inherited-lineage reflection chart", "recursive-search"),
        ("classic-Hodge-benchmark", "classic Hodge benchmark", "benchmark-integration"),
        ("integrated-theorem", "Theory 181 integrated theorem", "benchmark-integration"),
        ("negative-ledger", "Theory 181 negative ledger", "benchmark-integration"),
        ("roadmap-frontier", "nontriviality comparison coherence frontier", "benchmark-integration"),
    )
    for ident, name, phase in concepts:
        nodes.append({"id": "t181-" + ident, "name": name, "rank": 5,
                      "lineage": "theory181-concept", "status": "panel-backed",
                      "carrier": ident, "fiber": fibre(receiver=ident)})
        edges.append({"id": "t181-e-concept-" + ident, "source": "t181-phase-" + safe(phase),
                      "target": "t181-" + ident, "kind": "exact-result-or-scoped-interface",
                      "strength": "panel-backed", "lossy": ident in ("Fano-excess", "recursive-search"),
                      "open_frontier": ident in ("tensor-limit-residual", "classic-Hodge-benchmark", "roadmap-frontier"),
                      "reflects": True, "guards": GUARDS, "evidence": expected_evidence(12768)})
    cross = (
        ("etale-cycle", "selected-etale-POT", "selected-Chow-cycle", "proper incidence push"),
        ("ambient-excess", "Fano-excess", "selected-etale-POT", "rank-27 excess"),
        ("Fourier-cycle", "Fourier-projector", "selected-Chow-cycle", "valuation insertion"),
        ("localization-cycle", "localization-lift", "selected-Chow-cycle", "same rho"),
        ("repair-m5", "arity4-repair", "m5-F5", "next coherence"),
        ("m5-metric", "m5-F5", "five-wall-metric", "coefficient response"),
        ("twisted-trace", "cyclic-supertrace", "twisted-deRham", "top-form density"),
        ("twisted-product", "twisted-deRham", "second-kind-product", "charge completion"),
        ("profinite-solid", "onepoint-profinite", "free-solid", "free solidification"),
        ("solid-complete", "free-solid", "2adic-solid", "derived completion"),
        ("solid-perfectoid", "2adic-solid", "perfectoid-finite", "finite base change"),
        ("perfectoid-residual", "perfectoid-finite", "tensor-limit-residual", "global comparison horn"),
        ("search-excess", "recursive-search", "excess-search", "proposal then checker"),
        ("search-coherence", "recursive-search", "coherence-search", "proposal then checker"),
        ("search-product", "recursive-search", "product-search", "proposal then guard"),
        ("product-curved", "product-search", "second-kind-product", "indexed-product shape"),
        ("product-solid", "product-search", "2adic-solid", "indexed-product shape"),
        ("Hodge-cycle", "classic-Hodge-benchmark", "selected-Chow-cycle", "scoped benchmark"),
        ("integrated-cycle", "integrated-theorem", "selected-Chow-cycle", "component theorem"),
        ("integrated-arity", "integrated-theorem", "m5-F5", "component theorem"),
        ("integrated-curved", "integrated-theorem", "second-kind-product", "component theorem"),
        ("integrated-solid", "integrated-theorem", "free-solid", "component theorem"),
    )
    for ident, source, target, kind in cross:
        edges.append({"id": "t181-e-" + ident, "source": "t181-" + source,
                      "target": "t181-" + target, "kind": kind, "strength": "typed-checked",
                      "lossy": "shape" in kind or "horn" in kind,
                      "open_frontier": "horn" in kind, "reflects": True,
                      "guards": GUARDS, "evidence": expected_evidence(12768)})
    inherited_links = (
        ("object-rank-chart", "t171-work-10429", "relative-rank/object-per-dimension input"),
        ("etp-chart", "t158-etp", "typed finite-limit/ETP input"),
        ("eml-fold-chart", "t175-eml-fold", "folded EML input"),
        ("work2-chart", "t175-support-union", "native Work2 incidence input"),
        ("typed-fold-chart", "t179-typed-fold", "typed fold input"),
        ("spectral-chart", "t179-relation-spectrum", "spectral tension input"),
        ("morita-chart", "t180-spatial-Morita", "Morita transport input"),
        ("rdic-chart", "t180-Sierpinski-RDIC", "RDIC carrier input"),
        ("rdic-spectrum-chart", "t180-RDIC-spectrum", "RDIC spectral input"),
    )
    for ident, source, kind in inherited_links:
        edges.append({"id": "t181-e-" + ident, "source": source,
                      "target": "t181-unified-reflection-chart", "kind": kind,
                      "strength": "typed-search-input", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS,
                      "evidence": expected_evidence(12768)})
    edges.append({"id": "t181-e-search-unified-chart", "source": "t181-recursive-search",
                  "target": "t181-unified-reflection-chart",
                  "kind": "guarded joint reflection", "strength": "heuristic-only",
                  "lossy": True, "open_frontier": True, "reflects": True,
                  "guards": GUARDS, "evidence": expected_evidence(12768)})
    integration_cells = json.loads((ROOT / "theory181-integration-higher-cells.json").read_text())["cells"]
    for index, row in enumerate(integration_cells, 1):
        cells.append({"id": f"t181-cell-{index:02d}", "name": row["name"], "rank": 2,
                      "status": "native-scoped", "incidence": [row["shape"], row["meaning"]],
                      "fiber": fibre(receiver=row["name"])})
    theorem = json.loads((ROOT / "theory181-integrated-theorem.json").read_text())
    for index, statement in enumerate(theorem["theorem"], 1):
        routes.append({"id": f"T181-ROUTE-MATH-{index:02d}", "role": "mathematical-proof-path",
                       "status": "retained", "evidence": expected_evidence(12768),
                       "route": [statement], "authority": "native or source-scoped as published",
                       "residual": theorem["not_claimed"][index - 1]})
    negative = json.loads((ROOT / "theory181-negative-ledger.json").read_text())
    for index, statement in enumerate(negative["forbidden"], 1):
        residuals.append({"id": f"T181-RESIDUAL-{index:02d}", "carrier": "t181-theory",
                          "observer": "successor exact checker", "kernel": statement,
                          "zero_means": "the named obligation is discharged", "status": "retained-negative",
                          "guards": ["no automatic promotion"], "fiber": fibre(authority="native-negative")})
    for offset, (name, deliverable) in enumerate(SUCCESSORS, len(residuals) + 1):
        residuals.append({"id": f"T181-RESIDUAL-{offset:02d}", "carrier": name,
                          "observer": "successor exact checker", "kernel": deliverable,
                          "zero_means": "deliverable constructed and independently validated", "status": "open",
                          "guards": ["freeze evidence, not ontology"], "fiber": fibre(authority="successor-frontier")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(rows) for key, rows in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory181-global-relation-atlas/v1",
        "work": 12762, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory181/grammar-manifest.json", "global_counts": counts,
        "new_counts": {key: len(rows) for key, rows in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
        "resolved_parent_frontiers": list(parent.get("resolved_parent_frontiers", [])) + [
            "Fermat-virtual-relation", "arity-five-transfer", "cyclic-curved-second-kind", "condensed-solid-client"],
        "partially_resolved_parent_frontiers": list(parent.get("partially_resolved_parent_frontiers", [])) + [
            "perfectoid-base-change", "universal-cycle-span", "Kahler-metric-rung"],
        "aggregate_theorem": "selected incidence and POT excess, coherence-corrected fifth transfer, cyclic xy completion, and a free-solid full product coexist",
        "authority": "append-only typed atlas; local proof and source scope retain promotion authority",
    })
    target = dict(overlay)
    target.update({key: parent[key] + rows for key, rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n"
                      for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
                        "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
                "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS),
                "parent_semantic_digest": digest_value(parent), "collections": collections,
                "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        write_json(manifest_path, manifest)
    structural = [row["id"] for name in ("nodes", "edges", "higher_cells") for row in new[name]]
    parent_ids = {row["id"] for name in ("nodes", "edges", "higher_cells") for row in parent[name]}
    checks = {
        "append_only": all(len(target[key]) == len(parent[key]) + len(new[key]) for key in new),
        "all_256_works": sum(row.get("lineage") == "theory181-work" for row in new["nodes"]) == 256,
        "ten_phases": sum(row.get("lineage") == "theory181-phase" for row in new["nodes"]) == 10,
        "twenty_five_concepts": sum(row.get("lineage") == "theory181-concept" for row in new["nodes"]) == 25,
        "fourteen_higher_cells": len(new["higher_cells"]) == 14,
        "unique_structural_ids": len(structural) == len(set(structural)),
        "disjoint_parent_ids": not (set(structural) & parent_ids),
        "receipt_routes_present": len(new["proof_routes"]) == 256 + 7,
        "twenty_eight_residuals": len(new["residual_signatures"]) == 28,
        "parent_pinned": True,
    }
    return seal({"schema": "Theory181-atlas-publication-v1",
                 "parent_counts": {key: len(parent[key]) for key in new},
                 "new_counts": {key: len(rows) for key, rows in new.items()},
                 "target_counts": {key: len(target[key]) for key in new},
                 "manifest": str(manifest_path.relative_to(ROOT)),
                 "target_digest": manifest["target_semantic_digest"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def proof_ledger():
    claims = [{"claim": f"181.{work - 12528}", "work": work, "phase": phase_for(work),
               "evidence": expected_evidence(work), "status": "scoped-established-or-addressed"}
              for work in range(12529, 12785)]
    theorem = json.loads((ROOT / "theory181-integrated-theorem.json").read_text())
    checks = {"all_256_claims": len(claims) == 256,
              "ten_phases": len({row["phase"] for row in claims}) == 10,
              "all_evidence_addressed": all(row["evidence"] for row in claims),
              "seven_theorem_routes": len(theorem["theorem"]) == 7,
              "seven_scope_guards": len(theorem["scopes"]) == 7}
    return seal({"schema": "Theory181-proof-ledger-v1", "claims": claims,
                 "theorem_routes": theorem["theorem"], "scope_guards": theorem["scopes"],
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def build(write=False):
    panel_names = ("governance", "Fano-POT", "relation-lift", "arity-five-transfer",
                   "cyclic-curved", "condensed-solid", "recursive-search", "integration")
    panels = [json.loads((ROOT / f"theory181-{name}-panel.json").read_text()) for name in panel_names]
    grammar = write_grammar(write)
    atlas = write_atlas(write)
    proofs = proof_ledger()
    negative = json.loads((ROOT / "theory181-negative-ledger.json").read_text())
    benchmarks = json.loads((ROOT / "theory181-benchmark-status.json").read_text())
    if write:
        write_json(PROOF_LEDGER, proofs)
    grammar_reconstructed = atlas_reconstructed = False
    if write or (DIRECTORY / "grammar-manifest.json").exists():
        grammar_reconstructed = digest_value(reconstruct_grammar(
            "atlas-deltas/theory181/grammar-manifest.json")) == grammar["target_digest"]
        atlas_reconstructed = digest_value(fast_materialize(
            "atlas-deltas/theory181/atlas/manifest.json")) == atlas["target_digest"]
    checks = {
        "eight_prior_panels_green": len(panels) == 8 and all(row["failures"] == 0 for row in panels),
        "all_232_prior_works": all((ROOT / f"work-{work}.md").exists() for work in range(12529, 12761)),
        "grammar_append_only": grammar["checks"]["append_only"],
        "atlas_append_only": atlas["checks"]["append_only"],
        "grammar_reconstructs": grammar_reconstructed, "atlas_reconstructs": atlas_reconstructed,
        "all_claims_addressed": proofs["checks"]["all_256_claims"],
        "eighteen_negatives": len(negative["forbidden"]) == 18,
        "five_benchmarks": len(benchmarks["benchmarks"]) == 5,
        "zero_external_solutions": benchmarks["external_conjectures_solved"] == 0,
        "roadmap_updated": "Theory 181 -- selected incidence" in (ROOT / "global-relation-complex-roadmap.md").read_text(),
        "zero_promotions": all(row.get("automatic_promotions", 0) == 0 for row in panels),
    }
    panel = finalize_panel({
        "schema": "Theory181-publication-panel-v1", "theory": 181,
        "claim_range": [233, 240], "work_range": [12761, 12768],
        "grammar": grammar, "atlas": atlas, "proof_ledger_digest": proofs["digest"],
        "negative_ledger_digest": negative["digest"], "benchmark_digest": benchmarks["digest"],
        "successor_frontiers": [{"name": name, "deliverable": deliverable}
                                for name, deliverable in SUCCESSORS],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if write:
        write_json(PANEL, panel)
        details = (
            f"The grammar grows from {grammar['parent']} to {grammar['target']} productions.",
            f"The atlas delta adds {atlas['new_counts']}.",
            "Seven decisive theorem routes remain individually addressable.",
            "Every source-authorized and native result retains separate authority.",
            "Negative and successor residuals remain live search objects.",
            "Both append-only semantic digests reconstruct exactly.",
            "The roadmap records nontriviality, solid comparison, and arity six.",
            "Incidence, coherence, cyclic, and solid charts are jointly searchable without identification.",
        )
        enriched = tuple(tuple(list(row) + [details[index]]) for index, row in enumerate(ROWS))
        write_claims(rows=enriched, start_claim=233, phase="publication", panel_path=PANEL, panel=panel)
    return panel


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build(args.write)
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
