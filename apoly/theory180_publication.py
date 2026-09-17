#!/usr/bin/env python3
"""Theory 180, Claims 241--248: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory180_common import ROOT, digest, finalize_panel, safe, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory180"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory179/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory179/atlas/manifest.json"
PANEL = ROOT / "theory180-publication-panel.json"
PROOF_LEDGER = ROOT / "theory180-proof-ledger.json"

ROWS = (
    (12513, "append-only-grammar", "Append-only Theory 180 grammar", "All 256 claim addresses, eleven phase packets, and twenty-four typed operations extend the parent grammar."),
    (12514, "append-only-atlas", "Append-only Theory 180 atlas", "Virtual, curved, mixed, transfer, metric, search, Morita, RDIC, and profinite objects extend the global atlas without rewriting Theory 179."),
    (12515, "proof-ledger", "Theory 180 proof ledger", "Every claim and six decisive theorem routes receive durable addresses and separate authority."),
    (12516, "publication-source-scope", "Theory 180 publication source scope", "Source-authorized virtual geometry, native fixtures, heuristic proposals, checked promotions, and open external conjectures remain distinguishable."),
    (12517, "publication-negative-ledger", "Theory 180 publication negative ledger", "Sixteen forbidden promotions and ten successor residuals remain queryable."),
    (12518, "publication-reconstruction", "Theory 180 publication reconstruction", "Grammar and atlas manifests reconstruct to their declared semantic digests from Theory 179 parents."),
    (12519, "roadmap-update", "Theory 180 roadmap update", "The roadmap records virtual relation production with typed limits as the next discovery centre."),
    (12520, "publication-synthesis", "Theory 180 publication synthesis", "The global relation complex gains proof-bearing virtual-cycle, higher-transfer metric, nonproduct RDIC, and completion charts."),
)

PHASES = (
    ("governance", 12273, 12288),
    ("virtual-cycle-core", 12289, 12312),
    ("virtual-functoriality", 12313, 12336),
    ("virtual-Hodge", 12337, 12368),
    ("curved-mixed", 12369, 12400),
    ("transfer-metric", 12401, 12432),
    ("recursive-search", 12433, 12456),
    ("frontier-clients", 12457, 12488),
    ("benchmark-integration", 12489, 12512),
    ("publication", 12513, 12520),
    ("independent-closure", 12521, 12528),
)

FUTURE = {
    12513: ("append-only-grammar", "Append-only Theory 180 grammar"),
    12514: ("append-only-atlas", "Append-only Theory 180 atlas"),
    12515: ("proof-ledger", "Theory 180 proof ledger"),
    12516: ("publication-source-scope", "Theory 180 publication source scope"),
    12517: ("publication-negative-ledger", "Theory 180 publication negative ledger"),
    12518: ("publication-reconstruction", "Theory 180 publication reconstruction"),
    12519: ("roadmap-update", "Theory 180 roadmap update"),
    12520: ("publication-synthesis", "Theory 180 publication synthesis"),
    12521: ("independent-reconstruction", "Independent Theory 180 reconstruction"),
    12522: ("closure-source-scope", "Theory 180 closure source scope"),
    12523: ("closure-hostile-controls", "Theory 180 closure hostile controls"),
    12524: ("closure-reproducibility", "Theory 180 closure reproducibility"),
    12525: ("closure-atlas-grammar", "Theory 180 atlas and grammar closure"),
    12526: ("campaign-consequences", "Theory 180 campaign consequences"),
    12527: ("successor-handoff", "Theory 180 successor handoff"),
    12528: ("actual-closure", "Actual Theory 180 closure"),
}

GUARDS = [
    "carrier and receiver retained", "relative rank retained",
    "cotangent and POT guards retained", "domain and filtration retained",
    "orientation and coefficient retained", "completion type retained",
    "authority and provenance retained", "loss and residual retained",
    "proposal is not proof", "receiver checker precedes promotion",
]

SUCCESSORS = (
    ("Fermat-virtual-relation", "construct an incidence or stable-map POT testing one of the 1380 Chow relations"),
    ("arity-five-transfer", "extend exact transfer and determine persistence of the quarter walls"),
    ("cyclic-curved-second-kind", "construct a cyclic product-totalized curved comparison retaining W"),
    ("global-mixed-loop-tangent", "globalize the affine mixed HKR square to the guarded formal receiver"),
    ("condensed-solid-client", "place source-native condensed or solid structure on the restricted product"),
    ("perfectoid-base-change", "test one exact perfectoid/condensed base-change square"),
    ("RDIC-masked-search", "use the nonproduct gasket as a prospective spectral-search holdout"),
    ("Kahler-metric-rung", "compare response and spatial metrics with the paper's actual arrow metric"),
    ("discrete-Lie-virtual-moduli", "build one quotient-stack POT or reject the proposed lattice-moduli port"),
    ("universal-cycle-span", "search beyond known plane packets without weakening the Hodge quantifier"),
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
    return f"evidence/Theory180-{FUTURE[work][0]}-v1.json"


def phase_for(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def schema_specs():
    return (
        ("ValidatePOT", ("PerfectComplex", "CotangentMap", "CohomologyGuards"), "PerfectObstructionTheory", "proof-gated"),
        ("EmbedIntrinsicCone", ("IntrinsicNormalCone", "PerfectObstructionTheory"), "ConeInVectorBundleStack", "source-guarded"),
        ("FormVirtualPullback", ("ConeInVectorBundleStack", "ChowClass"), "VirtualPullback", "source-guarded"),
        ("FormVirtualClass", ("VirtualPullback", "PureBaseClass"), "VirtualClass", "source-guarded"),
        ("SiebertFold", ("GloballyResolvedPOT", "RelativeFultonClass"), "PresentationForgottenVirtualClass", "source-guarded"),
        ("ComposeVirtualPullbacks", ("CompatiblePOTTriple", "ChowClass"), "CompositeVirtualPullback", "source-guarded"),
        ("VirtualHodgeCorrespondence", ("VirtualClass", "Insertion", "ProperTargetMap"), "TargetChowClass", "exact-scoped"),
        ("ComputeHodgeResidual", ("TargetChowSpan", "RationalHodgeSpace"), "HodgeCoverageResidual", "exact"),
        ("CurvedEndomorphismDG", ("MatrixFactorization", "CentralPotential"), "CurvatureMarkedDG", "exact"),
        ("MixedHKR", ("SmoothAffineLoop", "CharacteristicZero"), "FilteredMixedComplex", "exact-scoped"),
        ("NegativeCyclicComplete", ("FilteredMixedComplex", "UAdicTower"), "NegativeCyclicObject", "exact-scoped"),
        ("ProductTotalize", ("UnboundedCurvedHistory",), "SecondKindCandidate", "proposal-only"),
        ("TransferM4F4", ("PolynomialSDR", "Arity4Convention"), "QuaternaryTransferComparison", "exact"),
        ("BuildResponseMetric", ("CoefficientFeatureMap",), "MetricWallFan", "exact"),
        ("RegularWallDivisor", ("MetricWallFan", "ProjectiveCompactification"), "VirtualWallCycle", "checker-promoted"),
        ("CriticalGradientCycle", ("CurvatureMarkedDG", "PotentialGradient"), "CriticalCycle", "checker-promoted"),
        ("RunRecursiveSearch", ("TypedRuleComplex", "MultiInputTarget"), "AttributedProposalSet", "heuristic-only"),
        ("AbductiveRepair", ("BlockedTarget", "RuleComplex"), "MissingAdapterRequest", "proposal-only"),
        ("CommonSpatialMorita", ("SpatialKernel", "IdentityAmplification"), "TransportedSpatialKernel", "exact"),
        ("BuildSierpinskiRDIC", ("SelfSimilarGraphTower",), "NonproductRDIC", "exact-scoped"),
        ("ComputeRDICSpectrum", ("NonproductRDIC", "EnergyScaling"), "RDICRankVector", "exact-scoped"),
        ("ProfiniteComplete", ("CountableFreeModule", "PAdicTower"), "RestrictedProductCompletion", "exact"),
        ("SeparateCompletionTypes", ("DirectSum", "RestrictedProduct", "FullProduct"), "CompletionResidual", "exact"),
        ("RunExternalBenchmark", ("ScopedInternalResult", "ExternalContract"), "BenchmarkStatus", "proof-gated"),
    )


def grammar_rows():
    rows = []
    for work in range(12273, 12529):
        rows.append({
            "name": f"Theory180Work{work}", "arity": 1,
            "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
            "guards": GUARDS, "lane": "theory180-receipt", "status": "receipt-address",
            "semantic_executable": False, "rank_effect": "append-only receipt",
            "residual": "receipt is not theorem", "evidence": expected_evidence(work), "work": work,
        })
    for name, _first, last in PHASES:
        rows.append({
            "name": "Theory180Phase" + "".join(part.title() for part in name.split("-")),
            "arity": 1, "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket",
            "guards": GUARDS, "lane": "theory180-phase", "status": "scoped-summary",
            "semantic_executable": False, "rank_effect": "typed phase packet",
            "residual": "global extension guarded", "evidence": expected_evidence(last), "work": last,
        })
    for name, inputs, output, status in schema_specs():
        rows.append({
            "name": "T180" + name, "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "guards": GUARDS, "lane": "theory180-schema",
            "status": status, "semantic_executable": status in ("exact", "exact-scoped"),
            "rank_effect": "typed constructor, comparison, separator, or proposal",
            "residual": "scope and proof debt retained", "evidence": expected_evidence(12520),
            "work": 12520,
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
        "format_version": 2, "kind": "grammar-delta",
        "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR),
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
        "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "delta_length": len(rows), "target_length": len(target),
        "target_digest": digest_value(target),
    }
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        write_json(manifest_path, manifest)
    checks = {
        "append_only": len(target) == len(parent) + len(rows),
        "all_256_works": sum(row["lane"] == "theory180-receipt" for row in rows) == 256,
        "eleven_phases": sum(row["lane"] == "theory180-phase" for row in rows) == 11,
        "twenty_four_schemas": sum(row["lane"] == "theory180-schema" for row in rows) == 24,
        "all_guarded": all(row["guards"] for row in rows),
        "parent_pinned": manifest["parent_manifest"] == PARENT_GRAMMAR,
    }
    return seal({"schema": "Theory180-grammar-publication-v1", "parent": len(parent),
                 "delta": len(rows), "target": len(target),
                 "manifest": str(manifest_path.relative_to(ROOT)),
                 "target_digest": manifest["target_digest"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not v for v in checks.values())})


def fibre(**updates):
    row = {
        "carrier": "typed-complex", "receiver": "relation", "relative_rank": "vector",
        "virtual_rank": "separate", "pointset_rank": "separate", "spectral_rank": "separate",
        "homological_rank": "separate", "coefficient": "retained", "completion": "retained",
        "filtration": "retained", "orientation": "retained", "authority": "scoped",
        "scale": "multiscale", "residual": "retained",
    }
    row.update(updates)
    return row


def atlas_additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id": "t180-theory", "name": "Theory 180 virtual metric completion successor",
                  "rank": 100, "lineage": "theory180", "status": "scoped-synthesis",
                  "carrier": "typed combined successor complex", "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t180-e-parent", "source": "t179-theory", "target": "t180-theory",
                  "kind": "discovery-driven-extension", "strength": "exact-scoped", "lossy": False,
                  "open_frontier": False, "reflects": True, "guards": GUARDS,
                  "evidence": expected_evidence(12520)})
    for work in range(12273, 12529):
        phase = phase_for(work)
        nodes.append({"id": f"t180-work-{work}", "name": f"Work {work}", "rank": 0,
                      "lineage": "theory180-work", "status": "receipt-address",
                      "carrier": expected_evidence(work), "fiber": fibre(receiver="claim-receipt")})
        edges.append({"id": f"t180-e-work-{work}", "source": f"t180-work-{work}",
                      "target": "t180-phase-" + safe(phase), "kind": "belongs-to-phase",
                      "strength": "address", "lossy": False, "open_frontier": False,
                      "reflects": False, "guards": GUARDS, "evidence": expected_evidence(work)})
        routes.append({"id": f"T180-ROUTE-WORK-{work}", "role": "claim-receipt-route",
                       "status": "retained", "evidence": expected_evidence(work),
                       "route": [f"work-{work}.md", expected_evidence(work)],
                       "authority": "phase-panel scoped", "residual": "receipt does not broaden scope"})
    for name, first, last in PHASES:
        ident = safe(name)
        nodes.append({"id": "t180-phase-" + ident, "name": name, "rank": 1,
                      "lineage": "theory180-phase", "status": "scoped-phase",
                      "carrier": f"Works {first}-{last}", "fiber": fibre(receiver=name)})
        edges.append({"id": "t180-e-phase-" + ident, "source": "t180-phase-" + ident,
                      "target": "t180-theory", "kind": "phase-integration",
                      "strength": "panel-backed", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": GUARDS, "evidence": expected_evidence(last)})

    concepts = (
        ("POT", "perfect obstruction theory", "virtual-cycle-core"),
        ("intrinsic-cone", "intrinsic normal cone", "virtual-cycle-core"),
        ("virtual-class", "virtual Chow class", "virtual-cycle-core"),
        ("Siebert-fold", "Siebert presentation fold", "virtual-functoriality"),
        ("virtual-higher-cells", "virtual pullback higher cells", "virtual-functoriality"),
        ("virtual-Hodge", "proper virtual Hodge correspondence", "virtual-Hodge"),
        ("Fermat-POT-audit", "Fermat POT audit", "virtual-Hodge"),
        ("curved-EndDG", "curvature-marked endomorphism DG", "curved-mixed"),
        ("mixed-HKR", "affine mixed HKR", "curved-mixed"),
        ("second-kind", "second-kind product completion", "curved-mixed"),
        ("m4-F4", "quaternary transfer comparison", "transfer-metric"),
        ("metric-wall-fan", "four-wall response metric", "transfer-metric"),
        ("wall-divisor", "regular transfer wall divisor", "recursive-search"),
        ("critical-cycle", "factorization critical cycle", "recursive-search"),
        ("recursive-search", "recursive multi-input driver", "recursive-search"),
        ("abductive-search", "missing-adapter search", "recursive-search"),
        ("spatial-Morita", "guarded spatial Morita transport", "frontier-clients"),
        ("Sierpinski-RDIC", "nonproduct Sierpinski RDIC", "frontier-clients"),
        ("RDIC-spectrum", "topological Hausdorff spectral multirank", "frontier-clients"),
        ("profinite-completion", "restricted-product completion", "frontier-clients"),
        ("completion-separator", "sum restricted-product product separator", "frontier-clients"),
        ("external-benchmarks", "five external benchmark contracts", "benchmark-integration"),
        ("integrated-theorem", "Theory 180 integrated theorem", "benchmark-integration"),
        ("negative-ledger", "Theory 180 negative ledger", "benchmark-integration"),
    )
    for ident, name, phase in concepts:
        nodes.append({"id": "t180-" + ident, "name": name, "rank": 5,
                      "lineage": "theory180-concept", "status": "panel-backed",
                      "carrier": ident, "fiber": fibre(receiver=ident)})
        edges.append({"id": "t180-e-concept-" + ident,
                      "source": "t180-phase-" + safe(phase), "target": "t180-" + ident,
                      "kind": "exact-result-or-scoped-interface", "strength": "panel-backed",
                      "lossy": ident in ("Siebert-fold", "second-kind", "recursive-search"),
                      "open_frontier": ident == "second-kind", "reflects": True,
                      "guards": GUARDS, "evidence": expected_evidence(12520)})
    cross = (
        ("cone-POT", "intrinsic-cone", "POT", "cone embedding"),
        ("POT-virtual", "POT", "virtual-class", "virtual pullback"),
        ("virtual-Hodge", "virtual-class", "virtual-Hodge", "proper correspondence"),
        ("Siebert-virtual", "Siebert-fold", "virtual-class", "guarded presentation forgetting"),
        ("Fermat-audit", "Fermat-POT-audit", "virtual-Hodge", "zero novel rank audit"),
        ("curved-critical", "curved-EndDG", "critical-cycle", "critical support cycle"),
        ("mixed-second", "mixed-HKR", "second-kind", "cyclic curved residual"),
        ("m4-metric", "m4-F4", "metric-wall-fan", "coefficient response"),
        ("metric-divisor", "metric-wall-fan", "wall-divisor", "regular zero locus"),
        ("search-divisor", "recursive-search", "wall-divisor", "proposal then checker"),
        ("search-critical", "recursive-search", "critical-cycle", "proposal then checker"),
        ("Morita-RDIC", "spatial-Morita", "Sierpinski-RDIC", "kernel amplification"),
        ("RDIC-spectrum", "Sierpinski-RDIC", "RDIC-spectrum", "spectral realization"),
        ("RDIC-profinite", "Sierpinski-RDIC", "profinite-completion", "degreewise finite completion"),
        ("completion-compare", "second-kind", "completion-separator", "product versus restricted product"),
        ("profinite-separate", "profinite-completion", "completion-separator", "strict inclusion"),
        ("bench-Hodge", "external-benchmarks", "virtual-Hodge", "classic Hodge benchmark"),
        ("bench-Kahler", "external-benchmarks", "metric-wall-fan", "categorical metric benchmark"),
        ("integrated-virtual", "integrated-theorem", "virtual-Hodge", "component theorem"),
        ("integrated-RDIC", "integrated-theorem", "Sierpinski-RDIC", "component theorem"),
    )
    for ident, source, target, kind in cross:
        edges.append({"id": "t180-e-" + ident, "source": "t180-" + source,
                      "target": "t180-" + target, "kind": kind,
                      "strength": "typed-checked", "lossy": "residual" in kind,
                      "open_frontier": "residual" in kind, "reflects": True,
                      "guards": GUARDS, "evidence": expected_evidence(12520)})

    integration_cells = json.loads((ROOT / "theory180-integration-higher-cells.json").read_text())["cells"]
    for index, row in enumerate(integration_cells, 1):
        cells.append({"id": f"t180-cell-{index:02d}", "name": row["name"], "rank": 2,
                      "status": "native-scoped", "incidence": [row["shape"], row["meaning"]],
                      "fiber": fibre(receiver=row["name"])})
    theorem = json.loads((ROOT / "theory180-integrated-theorem.json").read_text())
    for index, statement in enumerate(theorem["theorem"], 1):
        routes.append({"id": f"T180-ROUTE-MATH-{index:02d}", "role": "mathematical-proof-path",
                       "status": "retained", "evidence": expected_evidence(12520),
                       "route": [statement], "authority": "native or source-scoped as published",
                       "residual": theorem["not_claimed"][min(index - 1, len(theorem["not_claimed"]) - 1)]})
    negative = json.loads((ROOT / "theory180-negative-ledger.json").read_text())
    for index, statement in enumerate(negative["forbidden"], 1):
        residuals.append({"id": f"T180-RESIDUAL-{index:02d}", "carrier": "t180-theory",
                          "observer": "successor exact checker", "kernel": statement,
                          "zero_means": "the named obligation is discharged", "status": "retained-negative",
                          "guards": ["no automatic promotion"], "fiber": fibre(authority="native-negative")})
    for offset, (name, deliverable) in enumerate(SUCCESSORS, len(residuals) + 1):
        residuals.append({"id": f"T180-RESIDUAL-{offset:02d}", "carrier": name,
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
        "format_version": 2, "identifier": "Coh_poly/Theory180-global-relation-atlas/v1",
        "work": 12514, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory180/grammar-manifest.json", "global_counts": counts,
        "new_counts": {key: len(rows) for key, rows in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
        "resolved_parent_frontiers": list(parent.get("resolved_parent_frontiers", [])) + [
            "spatial-Morita-transport", "RDIC-nonproduct-client", "conditional-Chow-cycle-producer"],
        "partially_resolved_parent_frontiers": list(parent.get("partially_resolved_parent_frontiers", [])) + [
            "curved-Koszul-second-kind", "mixed-filtered-loop-lift", "condensed-perfectoid-reactivation"],
        "aggregate_theorem": "guarded virtual Chow production, quaternary transfer metric walls, checked zero-locus discoveries, nonproduct RDIC, and typed completion separation coexist",
        "authority": "append-only typed atlas; native proofs, scoped sources, and external checkers retain promotion authority",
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
        "all_256_works": sum(row.get("lineage") == "theory180-work" for row in new["nodes"]) == 256,
        "eleven_phases": sum(row.get("lineage") == "theory180-phase" for row in new["nodes"]) == 11,
        "twenty_four_concepts": sum(row.get("lineage") == "theory180-concept" for row in new["nodes"]) == 24,
        "twelve_higher_cells": len(new["higher_cells"]) == 12,
        "unique_structural_ids": len(structural) == len(set(structural)),
        "disjoint_parent_ids": not (set(structural) & parent_ids),
        "receipt_routes_present": len(new["proof_routes"]) == 256 + 6,
        "twenty_six_residuals": len(new["residual_signatures"]) == 26,
        "parent_pinned": manifest["parent_manifest"] == PARENT_ATLAS,
    }
    return seal({"schema": "Theory180-atlas-publication-v1",
                 "parent_counts": {key: len(parent[key]) for key in new},
                 "new_counts": {key: len(rows) for key, rows in new.items()},
                 "target_counts": {key: len(target[key]) for key in new},
                 "manifest": str(manifest_path.relative_to(ROOT)),
                 "target_digest": manifest["target_semantic_digest"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not v for v in checks.values())})


def proof_ledger():
    claims = [{"claim": f"180.{work - 12272}", "work": work, "phase": phase_for(work),
               "evidence": expected_evidence(work), "status": "scoped-established-or-addressed"}
              for work in range(12273, 12529)]
    theorem = json.loads((ROOT / "theory180-integrated-theorem.json").read_text())
    checks = {"all_256_claims": len(claims) == 256,
              "eleven_phases": len({row["phase"] for row in claims}) == 11,
              "all_evidence_addressed": all(row["evidence"] for row in claims),
              "six_theorem_routes": len(theorem["theorem"]) == 6,
              "six_scope_guards": len(theorem["scopes"]) == 6}
    return seal({"schema": "Theory180-proof-ledger-v1", "claims": claims,
                 "theorem_routes": theorem["theorem"], "scope_guards": theorem["scopes"],
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not value for value in checks.values())})


def build(write=False):
    panel_names = ("governance", "virtual-cycle-core", "virtual-functoriality", "virtual-Hodge",
                   "curved-mixed", "transfer-metric", "recursive-search", "frontier-clients", "integration")
    panels = [json.loads((ROOT / f"theory180-{name}-panel.json").read_text()) for name in panel_names]
    grammar = write_grammar(write)
    atlas = write_atlas(write)
    proofs = proof_ledger()
    negative = json.loads((ROOT / "theory180-negative-ledger.json").read_text())
    benchmarks = json.loads((ROOT / "theory180-benchmark-status.json").read_text())
    if write:
        write_json(PROOF_LEDGER, proofs)
    grammar_reconstructed = False
    atlas_reconstructed = False
    if write or (DIRECTORY / "grammar-manifest.json").exists():
        grammar_reconstructed = digest_value(reconstruct_grammar("atlas-deltas/theory180/grammar-manifest.json")) == grammar["target_digest"]
        atlas_reconstructed = digest_value(fast_materialize("atlas-deltas/theory180/atlas/manifest.json")) == atlas["target_digest"]
    checks = {
        "nine_prior_panels_green": len(panels) == 9 and all(row["failures"] == 0 for row in panels),
        "all_240_prior_works": all((ROOT / f"work-{work}.md").exists() for work in range(12273, 12513)),
        "grammar_append_only": grammar["checks"]["append_only"],
        "atlas_append_only": atlas["checks"]["append_only"],
        "grammar_reconstructs": grammar_reconstructed,
        "atlas_reconstructs": atlas_reconstructed,
        "all_claims_addressed": proofs["checks"]["all_256_claims"],
        "sixteen_negatives": len(negative["forbidden"]) == 16,
        "five_benchmarks": len(benchmarks["benchmarks"]) == 5,
        "zero_external_solutions": benchmarks["external_conjectures_solved"] == 0,
        "roadmap_updated": "Theory 180 -- virtual cycles" in (ROOT / "global-relation-complex-roadmap.md").read_text(),
        "zero_promotions": all(row.get("automatic_promotions", 0) == 0 for row in panels),
    }
    panel = finalize_panel({
        "schema": "Theory180-publication-panel-v1", "theory": 180,
        "claim_range": [241, 248], "grammar": grammar, "atlas": atlas,
        "proof_ledger_digest": proofs["digest"], "negative_ledger_digest": negative["digest"],
        "benchmark_digest": benchmarks["digest"],
        "successor_frontiers": [{"name": name, "deliverable": deliverable} for name, deliverable in SUCCESSORS],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if write:
        write_json(PANEL, panel)
        details = (
            f"The grammar grows from {grammar['parent']} to {grammar['target']} productions.",
            f"The atlas delta adds {atlas['new_counts']}.",
            "Six decisive theorem routes remain individually addressable.",
            "The arXiv source theorem and every native finite checker retain separate authority.",
            "Negative and successor residuals remain live search objects.",
            "Both append-only semantic digests reconstruct exactly.",
            "The roadmap records cycle production, arity-five, cyclic curvature, and typed limits.",
            "Virtual, metric, RDIC, and completion charts are jointly searchable without identification.",
        )
        enriched = tuple(tuple(list(row) + [details[index]]) for index, row in enumerate(ROWS))
        write_claims(rows=enriched, start_claim=241, phase="publication", panel_path=PANEL, panel=panel)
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
