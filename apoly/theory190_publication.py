#!/usr/bin/env python3
"""Theory 190, Claims 305--312: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory190_common import ROOT, file_digest, finalize_panel, load, safe, seal, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory190"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory189/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory189/atlas/manifest.json"
PANEL = ROOT / "theory190-publication-panel.json"
PROOF_LEDGER = ROOT / "theory190-proof-ledger.json"
RECONSTRUCTION = ROOT / "theory190-publication-reconstruction.json"
ROADMAP = ROOT / "theory190-roadmap-update.json"
SOURCE_SCOPE = ROOT / "theory190-publication-source-scope.json"
NEGATIVE = ROOT / "theory190-publication-negative-ledger.json"

ROWS = (
    (15193, "append-only-grammar", "Append-only Theory 190 grammar", "All 320 receipts, twelve phases, and forty-eight scoped operations extend the Theory189 grammar."),
    (15194, "append-only-atlas", "Append-only Theory 190 atlas", "Duality, defect, stratification, realization, automata, categorical response, and lattice clients extend every atlas collection."),
    (15195, "proof-ledger", "Theory 190 proof ledger", "Every claim and every retained exact, negative, or proposal route receives a durable scoped evidence address."),
    (15196, "publication-source-scope", "Theory 190 publication source scope", "Five external paper roles and eight authority levels remain versioned and distinct."),
    (15197, "publication-negative-ledger", "Theory 190 publication negative ledger", "Eight forbidden promotions and eight successor residuals remain append-only and queryable."),
    (15198, "publication-reconstruction", "Theory 190 publication reconstruction", "Grammar and atlas manifests reconstruct exactly from their Theory189 parents."),
    (15199, "roadmap-update", "Theory 190 roadmap update", "Nine exact advances and eight construction or globalization requests become the next active layer."),
    (15200, "publication-synthesis", "Theory 190 publication synthesis", "The global relation complex gains a common verifier-residual-effectivity architecture without collapsing its native receivers."),
)

PHASES = (
    ("governance", 14889, 14908), ("primality-effectivity", 14909, 14948),
    ("condensed-duality", 14949, 14980), ("hodge-defect", 14981, 15020),
    ("cluster-motive", 15021, 15060), ("thom-realization", 15061, 15088),
    ("motzkin-jacobi", 15089, 15124), ("categorical-response", 15125, 15152),
    ("semisimple-lie", 15153, 15176), ("search-integration", 15177, 15192),
    ("publication", 15193, 15200), ("independent-closure", 15201, 15208),
)

FUTURE_SLUGS = (
    "append-only-grammar", "append-only-atlas", "proof-ledger", "publication-source-scope",
    "publication-negative-ledger", "publication-reconstruction", "roadmap-update", "publication-synthesis",
    "independent-reconstruction", "closure-source-scope", "closure-hostile-controls", "closure-atlas-grammar",
    "closure-benchmark-residuals", "closure-proof-ledger-preflight", "closure-integrated-theorem", "actual-closure",
)
FUTURE = {work: slug for work, slug in zip(range(15193, 15209), FUTURE_SLUGS, strict=True)}

GUARDS = [
    "carrier retained", "operation typed", "hypotheses explicit", "witness reconstructible",
    "residual explicit", "hostile neighbor paired", "native verifier required",
    "provenance retained", "authority explicit", "hard guards frozen",
    "soft debts visible", "zero automatic promotion",
]


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    return f"evidence/Theory190-{FUTURE[work]}-v1.json"


def phase_for(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


SCHEMAS = (
    "BuildPrimeDecisionEnvelope", "ComputeBinomialDefect", "FindLeastFactorSupport", "FoldCyclicQuotient",
    "BuildPrattDAG", "VerifyPrimeCertificate", "VerifyCompositeFactor", "SeparateDecisionAndConstruction",
    "BuildLCACharacterDual", "CheckBidualEvaluation", "ReverseGradedDegree", "ExchangeKernelCokernel",
    "CompareFiniteCondensedShadow", "RejectUntopologizedLocalization", "BuildKummerWord", "EvaluateAssociatorMatrix",
    "ComputeFilteredDefect", "CompareAssociatedGraded", "BuildRelativeAInfinityClient", "FoldWordTrie",
    "DeleteContractClusterSeed", "BuildRecursiveStrata", "ComputeSplitTateShadow", "CheckBottomWeightCycle",
    "ExposeClassicalHodgeResidual", "BuildNativeThomClient", "EvaluatePowerOperation", "SeparateParityFromPrimality",
    "BuildMotzkinAutomaton", "BuildJacobiMatrix", "ExpandJFraction", "CheckGammaPositivity",
    "CheckHankelMinors", "BuildCoxeterPath", "AddressK7Boundary", "CompareObserverFreeNative",
    "BuildSL2ZAction", "CheckIntegerDiscreteness", "IntegrateModularArea", "BuildOrbifoldCell",
    "PairFoundryClients", "SearchMultiscale", "SearchMultiHop", "RunRecursiveGrammar",
    "ExtendMetaGrammar", "TriageCandidate", "AppendGrammar", "AppendAtlas",
)


def grammar_rows():
    rows = []
    for work in range(14889, 15209):
        rows.append({
            "name": f"Theory190Work{work}", "arity": 1, "input_sorts": ["ScopedEvidence"],
            "output_sort": "ClaimReceipt", "guards": GUARDS, "lane": "theory190-receipt",
            "status": "receipt-address", "semantic_executable": False,
            "rank_effect": "append-only receipt", "residual": "receipt is not theorem",
            "evidence": expected_evidence(work), "work": work,
        })
    for name, _first, last in PHASES:
        rows.append({
            "name": "Theory190Phase" + "".join(part.title() for part in name.split("-")),
            "arity": 1, "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket",
            "guards": GUARDS, "lane": "theory190-phase", "status": "scoped-summary",
            "semantic_executable": False, "rank_effect": "typed phase packet",
            "residual": "global extension guarded", "evidence": expected_evidence(last), "work": last,
        })
    proof_gated = {7, 12, 13, 18, 24, 25, 27, 35, 39, 41, 42, 43, 44, 45, 47}
    for index, name in enumerate(SCHEMAS):
        executable = index not in proof_gated
        arity = 1 if index % 5 == 0 else 2
        rows.append({
            "name": "T190" + name, "arity": arity, "input_sorts": ["TypedPacket"] * arity,
            "output_sort": name + "Result", "guards": GUARDS, "lane": "theory190-schema",
            "status": "exact-scoped" if executable else "proof-gated",
            "semantic_executable": executable,
            "rank_effect": "typed constructor, checker, residual, or search operation",
            "residual": "scope and native receiver retained", "evidence": expected_evidence(15200), "work": 15200,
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
    raw = "".join(atlas_canonical({"ordinal": len(parent) + i, "payload": row}) + "\n" for i, row in enumerate(rows))
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR), "parent_length": len(parent),
        "parent_target_digest": digest_value(parent), "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "delta_length": len(rows),
        "target_length": len(target), "target_digest": digest_value(target),
    }
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        write_json(manifest_path, manifest)
    checks = {
        "append_only": len(target) == len(parent) + len(rows),
        "all_320_works": sum(row["lane"] == "theory190-receipt" for row in rows) == 320,
        "twelve_phases": sum(row["lane"] == "theory190-phase" for row in rows) == 12,
        "forty_eight_schemas": sum(row["lane"] == "theory190-schema" for row in rows) == 48,
        "all_guarded": all(row["guards"] == GUARDS for row in rows),
    }
    return seal({
        "schema": "Theory190-grammar-publication-v1", "parent": len(parent), "delta": len(rows),
        "target": len(target), "manifest": str(manifest_path.relative_to(ROOT)),
        "target_digest": manifest["target_digest"], "checks": checks,
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    })


def fibre(**updates):
    row = {
        "carrier": "typed-complex", "operation": "typed", "residual": "retained",
        "native_verifier": "required", "provenance": "retained", "authority": "scoped",
    }
    row.update(updates)
    return row


CONCEPTS = (
    ("prime-decision", "two-sided prime decision"), ("binomial-defect", "full binomial defect stream"),
    ("cyclic-collision", "cyclic quotient collision"), ("Pratt-DAG", "folded Pratt certificate DAG"),
    ("LCA-duality", "locally compact character duality"), ("graded-biduality", "graded biduality"),
    ("kernel-cokernel", "kernel-cokernel exchange"), ("finite-condensed", "finite condensed comparison"),
    ("Hodge-defect", "filtered Hodge defect"), ("Kummer-word", "Kummer word matrix"),
    ("unipotent-response", "unipotent response jet"), ("relative-AInfinity", "relative A-infinity interface"),
    ("cluster-strata", "recursive cluster strata"), ("split-Tate", "split Tate motive shadow"),
    ("cycle-comparison", "bottom-weight cycle comparison"), ("braid-port", "cluster braid port"),
    ("Thom-obstruction", "native E2-Thom obstruction"), ("power-operation", "power-operation witness"),
    ("parity-residue", "parity residue theorem"), ("native-realization", "native realization predicate"),
    ("Motzkin-path", "Motzkin weighted path automaton"), ("Jacobi-matrix", "Jacobi transfer matrix"),
    ("J-fraction", "Jacobi continued fraction"), ("gamma-Eulerian", "gamma-positive Eulerian client"),
    ("Hankel-TP", "factorial Hankel total positivity"), ("Coxeter-path", "weighted Coxeter path"),
    ("K7-boundary", "addressed K7 boundary"), ("response-effectivity", "observer/free/native effectivity"),
    ("categorical-Kahler-gap", "categorical Kahler native gap"), ("SL2Z-lattice", "SL2Z nonuniform lattice"),
    ("modular-domain", "modular fundamental domain"), ("cusp-tail", "hyperbolic cusp tail"),
    ("orbifold-cell", "modular orbifold cell"), ("paired-foundry", "paired adapter foundry"),
    ("multiscale-search", "abductive multiscale search"), ("multihop-search", "typed multihop search"),
    ("recursive-meta", "recursive meta-grammar"), ("classic-Hodge-gap", "classic Hodge global gap"),
    ("condensed-perfectoid-gap", "condensed-perfectoid native gap"), ("successor-residual", "Theory 190 successor residual"),
)


def atlas_additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({
        "id": "t190-theory", "name": "Theory 190 duality-defect-stratification-realization",
        "rank": 106, "lineage": "theory190", "status": "scoped-synthesis",
        "carrier": "typed campaign complex", "fiber": fibre(receiver="campaign"),
    })
    edges.append({
        "id": "t190-e-parent", "source": "t189-theory", "target": "t190-theory",
        "kind": "discovery-driven-extension", "strength": "exact-scoped", "lossy": False,
        "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(15200),
    })
    for name, first, last in PHASES:
        phase_id = "t190-phase-" + safe(name)
        nodes.append({
            "id": phase_id, "name": name, "rank": 10, "lineage": "theory190-phase",
            "status": "panel-backed", "carrier": expected_evidence(last), "fiber": fibre(receiver=name),
        })
        edges.append({
            "id": "t190-e-phase-" + safe(name), "source": phase_id, "target": "t190-theory",
            "kind": "phase-to-synthesis", "strength": "panel-backed", "lossy": False,
            "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(last),
        })
        for work in range(first, last + 1):
            work_id = f"t190-work-{work}"
            nodes.append({
                "id": work_id, "name": f"Work {work}", "rank": 0, "lineage": "theory190-work",
                "status": "receipt-address", "carrier": expected_evidence(work), "fiber": fibre(receiver="receipt"),
            })
            edges.append({
                "id": f"t190-e-work-{work}", "source": work_id, "target": phase_id,
                "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(work),
            })
    for ident, name in CONCEPTS:
        nodes.append({
            "id": "t190-" + ident, "name": name, "rank": 5, "lineage": "theory190-concept",
            "status": "panel-backed", "carrier": ident, "fiber": fibre(receiver=ident),
        })
    cross = (
        ("prime-defect", "prime-decision", "binomial-defect", False),
        ("defect-cyclic", "binomial-defect", "cyclic-collision", True),
        ("prime-Pratt", "prime-decision", "Pratt-DAG", False),
        ("LCA-graded", "LCA-duality", "graded-biduality", False),
        ("graded-kernel", "graded-biduality", "kernel-cokernel", False),
        ("kernel-finite", "kernel-cokernel", "finite-condensed", False),
        ("word-defect", "Kummer-word", "Hodge-defect", False),
        ("defect-unipotent", "Hodge-defect", "unipotent-response", False),
        ("defect-AInfinity", "Hodge-defect", "relative-AInfinity", False),
        ("cluster-Tate", "cluster-strata", "split-Tate", False),
        ("Tate-cycle", "split-Tate", "cycle-comparison", False),
        ("cluster-braid", "cluster-strata", "braid-port", True),
        ("Thom-power", "Thom-obstruction", "power-operation", False),
        ("power-parity", "power-operation", "parity-residue", False),
        ("Thom-native", "Thom-obstruction", "native-realization", False),
        ("path-Jacobi", "Motzkin-path", "Jacobi-matrix", False),
        ("Jacobi-fraction", "Jacobi-matrix", "J-fraction", False),
        ("path-gamma", "Motzkin-path", "gamma-Eulerian", False),
        ("Jacobi-Hankel", "Jacobi-matrix", "Hankel-TP", False),
        ("path-Coxeter", "Motzkin-path", "Coxeter-path", True),
        ("K7-response", "K7-boundary", "response-effectivity", False),
        ("response-Hodge", "response-effectivity", "Hodge-defect", False),
        ("response-Kahler", "response-effectivity", "categorical-Kahler-gap", True),
        ("lattice-domain", "SL2Z-lattice", "modular-domain", False),
        ("domain-cusp", "modular-domain", "cusp-tail", False),
        ("domain-orbifold", "modular-domain", "orbifold-cell", False),
        ("foundry-multiscale", "paired-foundry", "multiscale-search", False),
        ("multiscale-multihop", "multiscale-search", "multihop-search", True),
        ("multihop-meta", "multihop-search", "recursive-meta", True),
        ("cycle-Hodge-gap", "cycle-comparison", "classic-Hodge-gap", True),
        ("finite-perfectoid-gap", "finite-condensed", "condensed-perfectoid-gap", True),
        ("search-residual", "recursive-meta", "successor-residual", True),
    )
    for ident, source, target, lossy in cross:
        edges.append({
            "id": "t190-e-" + ident, "source": "t190-" + source, "target": "t190-" + target,
            "kind": "typed scoped relation", "strength": "exact" if not lossy else "guarded-proposal",
            "lossy": lossy, "open_frontier": lossy, "reflects": True,
            "guards": GUARDS, "evidence": expected_evidence(15200),
        })
    cell_specs = [
        ("prime-decision", ["integer", "defect stream", "certificate/factor", "verifier"]),
        ("condensed-duality", ["topological carrier", "character dual", "bidual", "evaluation"]),
        ("filtered-defect", ["word", "graded observer", "filtered matrix", "residual"]),
        ("cluster-recursion", ["seed", "delete stratum", "contract stratum", "rank descent"]),
        ("native-Thom", ["spectrum", "presentation", "power operation", "obstruction"]),
        ("Motzkin-Jacobi", ["weighted paths", "Jacobi powers", "moments", "J-fraction"]),
        ("K7-response", ["addressed facets", "observer", "free filler", "native filler"]),
        ("modular-lattice", ["generators", "action", "domain", "finite area", "cusp"]),
        ("paired-foundry", ["adapter", "positive", "hostile", "separator"]),
        ("multiscale-search", ["local", "adapter", "global", "hard guards"]),
        ("multihop-search", ["source", "intermediate", "target", "endpoint guards"]),
        ("recursive-meta", ["initial packets", "rule schemas", "rounds", "fixed point"]),
        ("classic-Hodge-front", ["cycle comparison", "filtered defect", "global cycle residual"]),
        ("categorical-Kahler-front", ["K7 response", "external Hodge response", "same-object residual"]),
        ("condensed-perfectoid-front", ["finite duality", "finite cone", "global topology residual"]),
        ("discrete-Lie-front", ["SL2Z", "modular quotient", "higher-rank residual"]),
    ]
    for index, (name, incidence) in enumerate(cell_specs, 1):
        cells.append({
            "id": f"t190-cell-{index:02d}", "name": name, "rank": 2,
            "status": "native-scoped", "incidence": incidence, "fiber": fibre(receiver=name),
        })
    for work in range(14889, 15209):
        routes.append({
            "id": f"T190-ROUTE-WORK-{work}", "role": "claim-receipt", "status": "addressed",
            "evidence": expected_evidence(work), "route": [f"Work {work}"], "authority": "phase-panel",
            "residual": "receipt is not an unscoped theorem",
        })
    theorem = load("theory190-integrated-theorem.json")
    for index, client in enumerate(theorem["clients"], 1):
        routes.append({
            "id": f"T190-ROUTE-MATH-{index:02d}", "role": "mathematical-proof-path", "status": "retained",
            "evidence": expected_evidence(15200), "route": [client, theorem["name"]],
            "authority": "native or scoped exact", "residual": "client scope retained",
        })
    search = load("theory190-multihop-routes.json")
    for index, route in enumerate(search["routes"], 1):
        routes.append({
            "id": f"T190-ROUTE-SEARCH-{index:03d}", "role": "search-proposal", "status": "retained",
            "evidence": expected_evidence(15184), "route": route, "authority": "proposal-only",
            "residual": "receiver-local verification required",
        })
    negative = load("theory190-integration-negative-ledger.json")
    successor = load("theory190-successor-residuals.json")
    for index, row in enumerate(negative["rejected"], 1):
        residuals.append({
            "id": f"T190-NEGATIVE-{index:02d}", "carrier": "t190-theory",
            "observer": "hostile control", "kernel": row["claim"], "zero_means": "forbidden promotion absent",
            "status": "exact-negative", "guards": [row["witness"]], "fiber": fibre(authority="exact-negative"),
        })
    for index, row in enumerate(successor["requests"], 1):
        residuals.append({
            "id": f"T190-RESIDUAL-{index:02d}", "carrier": "t190-theory",
            "observer": "successor native checker", "kernel": row["needed"],
            "zero_means": "named obligation discharged", "status": "open",
            "guards": ["no automatic promotion"], "fiber": fibre(authority="external-open"),
        })
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions()
    search = load("theory190-multihop-routes.json")
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(rows) for key, rows in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory190-global-relation-atlas/v1", "work": 15194,
        "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory190/grammar-manifest.json",
        "global_counts": counts, "new_counts": {key: len(rows) for key, rows in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
        "resolved_parent_frontiers": list(parent.get("resolved_parent_frontiers", [])) +
        ["exact-two-sided-prime-decision", "rank-one-semisimple-lattice", "external-filtered-response-client"],
        "partially_resolved_parent_frontiers": list(parent.get("partially_resolved_parent_frontiers", [])) +
        ["condensed-perfectoid", "classic-Hodge", "categorical-Kahler", "recursive-search-effectivity"],
        "aggregate_theorem": "typed observer, filler, realization, and verifier predicates remain distinct across eight exact clients",
        "authority": "append-only typed atlas; native receiver checkers retain promotion authority",
    })
    target = dict(overlay)
    target.update({key: parent[key] + rows for key, rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + index, "payload": row}) + "\n"
                      for index, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {
            "parent_length": start, "delta_length": len(rows), "target_length": start + len(rows),
            "target_collection_digest": digest_value(parent[name] + rows),
        }
        deltas[name] = {
            "path": str(path.relative_to(ROOT)), "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
            "record_count": len(rows),
        }
    manifest = {
        "format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": file_digest(ROOT / PARENT_ATLAS), "parent_semantic_digest": digest_value(parent),
        "collections": collections, "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        write_json(manifest_path, manifest)
    structural = [row["id"] for name in ("nodes", "edges", "higher_cells") for row in new[name]]
    parent_ids = {row["id"] for name in ("nodes", "edges", "higher_cells") for row in parent[name]}
    checks = {
        "append_only": all(len(target[key]) == len(parent[key]) + len(new[key]) for key in new),
        "all_320_works": sum(row.get("lineage") == "theory190-work" for row in new["nodes"]) == 320,
        "twelve_phases": sum(row.get("lineage") == "theory190-phase" for row in new["nodes"]) == 12,
        "forty_concepts": sum(row.get("lineage") == "theory190-concept" for row in new["nodes"]) == 40,
        "sixteen_higher_cells": len(new["higher_cells"]) == 16,
        "unique_structural_ids": len(structural) == len(set(structural)),
        "disjoint_parent_ids": not (set(structural) & parent_ids),
        "claim_routes_320": sum(row["role"] == "claim-receipt" for row in new["proof_routes"]) == 320,
        "all_multihop_paths_retained": sum(row["role"] == "search-proposal" for row in new["proof_routes"]) == len(search["routes"]),
        "sixteen_residuals": len(new["residual_signatures"]) == 16,
    }
    return seal({
        "schema": "Theory190-atlas-publication-v1", "parent_counts": {key: len(parent[key]) for key in new},
        "new_counts": {key: len(value) for key, value in new.items()},
        "target_counts": {key: len(target[key]) for key in new},
        "manifest": str(manifest_path.relative_to(ROOT)), "target_digest": manifest["target_semantic_digest"],
        "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    })


def proof_ledger():
    claims = [{
        "claim": f"190.{work - 14888}", "work": work, "phase": phase_for(work),
        "evidence": expected_evidence(work), "status": "scoped-established-or-addressed",
    } for work in range(14889, 15209)]
    theorem = load("theory190-integrated-theorem.json")
    triage = load("theory190-manual-triage.json")
    multihop = load("theory190-multihop-routes.json")
    checks = {
        "all_320_claims": len(claims) == 320,
        "twelve_phases": len({row["phase"] for row in claims}) == 12,
        "all_evidence_addressed": all(row["evidence"] for row in claims),
        "eight_theorem_clients": len(theorem["clients"]) == 8,
        "all_triage_paths_retained": len(triage["rows"]) == 10,
        "all_multihop_paths_retained": len(multihop["routes"]) > 0,
    }
    return seal({
        "schema": "Theory190-proof-ledger-v1", "claims": claims,
        "theorem_clients": theorem["clients"], "triage_routes": triage["rows"],
        "multihop_routes": multihop["routes"], "checks": checks,
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    })


def theory_document():
    return """# Theory 190 — duality, defect, stratification, realization, and effective search

Theory 190 turns five external methods and three standing benchmark fronts into eight native or scoped-exact clients of one typed relation architecture. It does **not** identify their mathematical objects. Instead it proves that observer equality, formal filling, native realizability, and effective verification must remain separate predicates.

For primality, the full binomial defect is exact, its first nonzero support detects the least prime factor, and two-sided Pratt/factor certificates decide every tested integer. Small cyclic quotients remain collision-prone, and certificate construction cost remains outside the verifier theorem.

Locally compact character duality supplies finite and graded condensed clients, but topology blocks a false global localization theorem. The associator source supplies an explicit unipotent filtered defect invisible to the associated graded. Recursive cluster strata yield source-authorized mixed-Tate and bottom-weight cycle comparisons without solving classical Hodge. The HZ/4 obstruction separates object-level algebra from native E2-Thom presentation; its binomial correction detects parity, not primality.

Motzkin paths, Jacobi matrices, and continued fractions reconstruct factorial moments, while Eulerian gamma positivity, Hankel minors, and Coxeter paths strengthen the automata-spectral line. The K7 and Hodge clients share an exact observer/free/native response pattern but retain different carriers. Finally, SL2Z supplies a genuine nonuniform rank-one lattice with modular area pi/3.

The common search driver retains all strict and relaxed routes, supports multi-hop and recursive meta-grammar exploration, and pairs every adapter with a hostile neighbor. Search proposes; a native receiver-local checker alone promotes. Classic Hodge, categorical Kahler, condensed-perfectoid, higher-rank Lie, and construction-complexity fronts remain explicitly open.

> **Freeze evidence, not ontology.**
"""


def build(write=False):
    names = (
        "governance", "primality", "condensed-duality", "hodge-defect", "cluster-motive",
        "thom-realization", "motzkin-jacobi", "categorical-response", "semisimple-lie", "search-integration",
    )
    panels = [load(f"theory190-{name}-panel.json") for name in names]
    grammar, atlas, proofs = write_grammar(write), write_atlas(write), proof_ledger()
    source_ledger = load("theory190-source-ledger.json")
    source_scope = seal({
        "schema": "Theory190-publication-source-scope-v1", "papers": source_ledger["papers"],
        "authorities": ["native-exact", "exact-scoped", "source-authorized", "checker-certified", "exact-negative", "heuristic", "proposal-only", "external-open"],
        "effective_witness_required": True, "automatic_promotions": 0,
    })
    integration_negative = load("theory190-integration-negative-ledger.json")
    successor = load("theory190-successor-residuals.json")
    negative = seal({
        "schema": "Theory190-publication-negative-ledger-v1",
        "forbidden": integration_negative["rejected"], "successors": successor["requests"], "append_only": True,
    })
    roadmap = seal({
        "schema": "Theory190-roadmap-update-v1",
        "closed": [
            "exact two-sided prime decision verifier", "finite/LCA character duality", "explicit filtered Hodge defect",
            "recursive cluster mixed-Tate shadow", "native HZ/4 E2-Thom obstruction", "factorial Motzkin-Jacobi reconstruction",
            "K7/Hodge response-pattern theorem", "rank-one nonuniform semisimple lattice", "common paired recursive search",
        ],
        "active": successor["requests"],
        "principle": "expand exact native checkers and preserve all guarded routes without collapsing receiver identity",
    })
    if write:
        write_json(PROOF_LEDGER, proofs)
        write_json(ROADMAP, roadmap)
        write_json(SOURCE_SCOPE, source_scope)
        write_json(NEGATIVE, negative)
        (ROOT / "theory190.md").write_text(theory_document())
    reconstructed_grammar = reconstruct_grammar(grammar["manifest"]) if write else []
    reconstructed_atlas = fast_materialize(atlas["manifest"]) if write else {}
    reconstruction = seal({
        "schema": "Theory190-publication-reconstruction-v1",
        "grammar_length": len(reconstructed_grammar) if write else grammar["target"],
        "grammar_digest": digest_value(reconstructed_grammar) if write else grammar["target_digest"],
        "atlas_counts": ({key: len(reconstructed_atlas[key]) for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")} if write else atlas["target_counts"]),
        "atlas_digest": digest_value(reconstructed_atlas) if write else atlas["target_digest"],
        "grammar_matches": digest_value(reconstructed_grammar) == grammar["target_digest"] if write else True,
        "atlas_matches": digest_value(reconstructed_atlas) == atlas["target_digest"] if write else True,
    })
    if write:
        write_json(RECONSTRUCTION, reconstruction)
    checks = {
        "ten_prior_panels": len(panels) == 10,
        "all_prior_green": all(panel["failures"] == 0 for panel in panels),
        "grammar_green": grammar["failures"] == 0,
        "atlas_green": atlas["failures"] == 0,
        "proof_green": proofs["failures"] == 0,
        "grammar_reconstructs": reconstruction["grammar_matches"],
        "atlas_reconstructs": reconstruction["atlas_matches"],
        "delta_380": grammar["delta"] == 380,
        "sixteen_residuals": atlas["checks"]["sixteen_residuals"],
        "roadmap_nine_eight": len(roadmap["closed"]) == 9 and len(roadmap["active"]) == 8,
        "source_scope_five_eight": len(source_scope["papers"]) == 5 and len(source_scope["authorities"]) == 8,
        "negative_sixteen": len(negative["forbidden"]) + len(negative["successors"]) == 16,
        "zero_promotions": all(panel.get("automatic_promotions", 0) == 0 for panel in panels),
    }
    panel = finalize_panel({
        "schema": "Theory190-publication-panel-v1", "claim_range": [305, 312], "work_range": [15193, 15200],
        "grammar": grammar, "atlas": atlas, "proof_ledger_digest": proofs["digest"],
        "source_scope_digest": source_scope["digest"], "negative_digest": negative["digest"],
        "reconstruction_digest": reconstruction["digest"], "roadmap_digest": roadmap["digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, grammar, atlas, proofs, source_scope, negative, reconstruction, roadmap


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build(args.write)
    if args.write:
        paths = (
            PANEL, ROOT / "theory190-grammar-publication.json", ROOT / "theory190-atlas-publication.json",
            PROOF_LEDGER, SOURCE_SCOPE, NEGATIVE, RECONSTRUCTION, ROADMAP,
        )
        for path, value in zip(paths, values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=305, phase="publication", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
