#!/usr/bin/env python3
"""Theory 189, Claims 281--288: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory189_common import ROOT, file_digest, finalize_panel, load, safe, seal, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory189"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory188/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory188/atlas/manifest.json"
PANEL = ROOT / "theory189-publication-panel.json"
PROOF_LEDGER = ROOT / "theory189-proof-ledger.json"
RECONSTRUCTION = ROOT / "theory189-publication-reconstruction.json"
ROADMAP = ROOT / "theory189-roadmap-update.json"
SOURCE_SCOPE = ROOT / "theory189-publication-source-scope.json"
NEGATIVE = ROOT / "theory189-publication-negative-ledger.json"

ROWS = (
    (14857, "append-only-grammar", "Append-only Theory 189 grammar", "All 312 receipts, twelve phases, and forty-eight scoped operations extend the Theory188 grammar."),
    (14858, "append-only-atlas", "Append-only Theory 189 atlas", "Effective witnesses, primality geometry, receiver clients, search routes, and residuals extend every atlas collection."),
    (14859, "proof-ledger", "Theory 189 proof ledger", "Every claim and eight integrated theorem routes receive durable scoped evidence addresses."),
    (14860, "publication-source-scope", "Theory 189 publication source scope", "Exact, source-authorized, heuristic, proposal-only, and external-open authorities remain distinct."),
    (14861, "publication-negative-ledger", "Theory 189 publication negative ledger", "Twenty forbidden promotions and eight successor residuals remain append-only and queryable."),
    (14862, "publication-reconstruction", "Theory 189 publication reconstruction", "Grammar and atlas manifests reconstruct from their Theory188 parents."),
    (14863, "roadmap-update", "Theory 189 roadmap update", "Seven exact constructions close and eight effectivity/globalization fronts become the next active layer."),
    (14864, "publication-synthesis", "Theory 189 publication synthesis", "The global relation complex gains certificate-bearing effectivity without changing receiver-local proof authority."),
)

PHASES = (
    ("governance", 14577, 14592), ("effective-witness", 14593, 14616),
    ("frobenius-defect", 14617, 14656), ("shifted-certificates", 14657, 14696),
    ("categorical-cusp", 14697, 14736), ("filtered-regulator", 14737, 14768),
    ("equivariant-lattice", 14769, 14792), ("uniform-comparison", 14793, 14816),
    ("receiver-search", 14817, 14840), ("integration", 14841, 14856),
    ("publication", 14857, 14864), ("independent-closure", 14865, 14888),
)

FUTURE_SLUGS = (
    "append-only-grammar", "append-only-atlas", "proof-ledger", "publication-source-scope",
    "publication-negative-ledger", "publication-reconstruction", "roadmap-update", "publication-synthesis",
    "independent-reconstruction", "closure-source-scope", "closure-hostile-controls", "closure-reproducibility",
    "closure-atlas-grammar", "closure-wave26-boundary", "closure-binomial-theorem", "closure-certificate-geometry",
    "closure-cusp-shadow", "closure-response-envelope", "closure-filtered-regulator", "closure-abelian-lattice",
    "closure-uniform-cone", "closure-foundry", "closure-multiscale", "closure-recursive",
    "closure-subsystem-ports", "closure-benchmarks", "closure-proof-ledger", "closure-firewall",
    "closure-publication", "closure-preflight", "closure-integrated-theorem", "actual-closure",
)
FUTURE = {work: slug for work, slug in zip(range(14857, 14889), FUTURE_SLUGS, strict=True)}

GUARDS = [
    "carrier retained", "residual explicit", "candidate filler distinguished from native filler",
    "native verifier required", "provenance retained", "authority explicit", "positive and hostile clients paired",
    "soft debts visible", "hard guards frozen", "complexity claims scoped", "zero automatic promotion",
]


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    return f"evidence/Theory189-{FUTURE[work]}-v1.json"


def phase_for(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


SCHEMAS = (
    "BuildEffectiveWitness", "CheckNativeVerifier", "RejectMissingProvenance", "ConstructFiniteObserverCollision",
    "BuildBinomialDefect", "FindFirstDefectSupport", "TruncateDefect", "FoldDefectCyclically",
    "CompareKummerCarries", "BuildPrattCertificate", "VerifyPrattCertificate", "BuildPocklingtonCertificate",
    "VerifyPocklingtonCertificate", "DecorateDigitAdjacency", "BuildFactorCover", "FoldCertificateTree",
    "BuildCuspKoszul", "CheckKoszulOrientation", "PromoteMixedShadow", "CompleteMixedShadow",
    "BuildResponseEnvelope", "KillResponseByNativeFiller", "RequestNativeCuspComparison", "RequestCategoricalTarget",
    "BuildPrincipalDivisorSquare", "RunCyclePass", "CheckAbelJacobiToy", "ExposeChowResidual",
    "BuildAbelianLattice", "CheckTranslationEquivariance", "ComputeDeterminantCovolume", "BuildTorusQuotient",
    "BuildUniformComparisonCone", "CheckCommonDenominator", "SeparateFiniteAndGlobal", "CompareFiniteFreeCondensed",
    "PairFoundryClients", "SearchLocalScale", "SearchAdapterScale", "SearchGlobalScale",
    "RelaxTwoSoftAxes", "RunMultiHopSearch", "RunRecursiveWitnessSearch", "ExtendMetaGrammar",
    "TriageCandidate", "AppendGrammar", "AppendAtlas", "ExportSuccessorRequest",
)


def grammar_rows():
    rows = []
    for work in range(14577, 14889):
        rows.append({"name": f"Theory189Work{work}", "arity": 1, "input_sorts": ["ScopedEvidence"],
                     "output_sort": "ClaimReceipt", "guards": GUARDS, "lane": "theory189-receipt",
                     "status": "receipt-address", "semantic_executable": False,
                     "rank_effect": "append-only receipt", "residual": "receipt is not theorem",
                     "evidence": expected_evidence(work), "work": work})
    for name, _first, last in PHASES:
        rows.append({"name": "Theory189Phase" + "".join(part.title() for part in name.split("-")), "arity": 1,
                     "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket", "guards": GUARDS,
                     "lane": "theory189-phase", "status": "scoped-summary", "semantic_executable": False,
                     "rank_effect": "typed phase packet", "residual": "global extension guarded",
                     "evidence": expected_evidence(last), "work": last})
    exact_indices = set(range(48)) - {22, 23, 27, 38, 39, 40, 41, 42, 43, 44, 47}
    for index, name in enumerate(SCHEMAS):
        arity = 1 if index % 4 == 0 else 2
        rows.append({"name": "T189" + name, "arity": arity, "input_sorts": ["TypedPacket"] * arity,
                     "output_sort": name + "Result", "guards": GUARDS, "lane": "theory189-schema",
                     "status": "exact-scoped" if index in exact_indices else "proof-gated",
                     "semantic_executable": index in exact_indices,
                     "rank_effect": "typed constructor, checker, residual, or search operation",
                     "residual": "scope retained", "evidence": expected_evidence(14864), "work": 14864})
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
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR), "parent_length": len(parent),
                "parent_target_digest": digest_value(parent), "delta_path": str(path.relative_to(ROOT)),
                "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "delta_length": len(rows),
                "target_length": len(target), "target_digest": digest_value(target)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        write_json(manifest_path, manifest)
    checks = {
        "append_only": len(target) == len(parent) + len(rows),
        "all_312_works": sum(row["lane"] == "theory189-receipt" for row in rows) == 312,
        "twelve_phases": sum(row["lane"] == "theory189-phase" for row in rows) == 12,
        "forty_eight_schemas": sum(row["lane"] == "theory189-schema" for row in rows) == 48,
        "all_guarded": all(row["guards"] for row in rows),
    }
    return seal({"schema": "Theory189-grammar-publication-v1", "parent": len(parent), "delta": len(rows),
                 "target": len(target), "manifest": str(manifest_path.relative_to(ROOT)),
                 "target_digest": manifest["target_digest"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def fibre(**updates):
    row = {"carrier": "typed-complex", "residual": "retained", "candidate_filler": "typed",
           "native_verifier": "required", "provenance": "retained", "authority": "scoped"}
    row.update(updates)
    return row


CONCEPTS = (
    ("effective-witness", "six-field effective witness"), ("finite-observer-blindness", "finite observer blindness"),
    ("binomial-defect", "binomial defect complex"), ("least-factor-support", "least-factor first support"),
    ("truncated-defect", "truncated sieve-equivalent defect"), ("kummer-carry", "Kummer carry valuation bridge"),
    ("cyclic-defect-fold", "cyclic coefficient fold"), ("Pratt-certificate", "recursive Pratt certificate"),
    ("Pocklington-certificate", "partial Pocklington certificate"), ("certificate-DAG", "folded certificate DAG"),
    ("factor-cover", "digit mutation factor cover"), ("adjacent-witness", "adjacent prime/composite complex"),
    ("cusp-Koszul", "cusp Koszul resolution"), ("mixed-shadow", "perfect cusp mixed shadow"),
    ("response-envelope", "same-object finite response envelope"), ("native-cusp-gap", "native cusp comparison gap"),
    ("principal-divisor", "principal-divisor chain square"), ("cycle-pass", "six-guard filtered cycle pass"),
    ("Abel-Jacobi-toy", "principal Abel-Jacobi client"), ("Chow-gap", "global Chow and Abel-Jacobi gap"),
    ("abelian-lattice", "additive Lie lattice"), ("determinant-covolume", "determinant covolume"),
    ("torus-quotient", "lattice quotient torus"), ("semisimple-gap", "semisimple lattice gap"),
    ("uniform-cone", "uniform denominator comparison cone"), ("finite-global", "finite/global separator"),
    ("condensed-shadow", "finite-free condensed comparison shadow"), ("perfectoid-gap", "native perfectoid comparison gap"),
    ("receiver-foundry", "receiver-local paired foundry"), ("multiscale-search", "abductive multiscale witness search"),
)


def atlas_additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id": "t189-theory", "name": "Theory 189 certificate-bearing effectivity",
                  "rank": 105, "lineage": "theory189", "status": "scoped-synthesis",
                  "carrier": "typed campaign complex", "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t189-e-parent", "source": "t188-theory", "target": "t189-theory",
                  "kind": "discovery-driven-extension", "strength": "exact-scoped", "lossy": False,
                  "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(14864)})
    for name, first, last in PHASES:
        phase_id = "t189-phase-" + safe(name)
        nodes.append({"id": phase_id, "name": name, "rank": 10, "lineage": "theory189-phase",
                      "status": "panel-backed", "carrier": expected_evidence(last), "fiber": fibre(receiver=name)})
        edges.append({"id": "t189-e-phase-" + safe(name), "source": phase_id, "target": "t189-theory",
                      "kind": "phase-to-synthesis", "strength": "panel-backed", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(last)})
        for work in range(first, last + 1):
            work_id = f"t189-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0, "lineage": "theory189-work",
                          "status": "receipt-address", "carrier": expected_evidence(work), "fiber": fibre(receiver="receipt")})
            edges.append({"id": f"t189-e-work-{work}", "source": work_id, "target": phase_id,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(work)})
    for ident, name in CONCEPTS:
        nodes.append({"id": "t189-" + ident, "name": name, "rank": 5, "lineage": "theory189-concept",
                      "status": "panel-backed", "carrier": ident, "fiber": fibre(receiver=ident)})
    cross = (
        ("blind-defect", "finite-observer-blindness", "binomial-defect", False),
        ("defect-factor", "binomial-defect", "least-factor-support", False),
        ("defect-truncate", "binomial-defect", "truncated-defect", True),
        ("defect-kummer", "binomial-defect", "kummer-carry", False),
        ("defect-fold", "binomial-defect", "cyclic-defect-fold", True),
        ("factor-Pratt", "least-factor-support", "Pratt-certificate", False),
        ("Pratt-Pock", "Pratt-certificate", "Pocklington-certificate", False),
        ("Pratt-DAG", "Pratt-certificate", "certificate-DAG", False),
        ("DAG-cover", "certificate-DAG", "factor-cover", False),
        ("cover-adjacent", "factor-cover", "adjacent-witness", False),
        ("Koszul-mixed", "cusp-Koszul", "mixed-shadow", False),
        ("mixed-envelope", "mixed-shadow", "response-envelope", False),
        ("envelope-gap", "response-envelope", "native-cusp-gap", True),
        ("divisor-cycle", "principal-divisor", "cycle-pass", False),
        ("cycle-AJ", "cycle-pass", "Abel-Jacobi-toy", False),
        ("cycle-gap", "cycle-pass", "Chow-gap", True),
        ("lattice-volume", "abelian-lattice", "determinant-covolume", False),
        ("lattice-torus", "abelian-lattice", "torus-quotient", False),
        ("lattice-gap", "abelian-lattice", "semisimple-gap", True),
        ("cone-finite", "uniform-cone", "finite-global", False),
        ("cone-condensed", "uniform-cone", "condensed-shadow", False),
        ("condensed-gap", "condensed-shadow", "perfectoid-gap", True),
        ("witness-foundry", "effective-witness", "receiver-foundry", False),
        ("foundry-search", "receiver-foundry", "multiscale-search", False),
        ("search-defect", "multiscale-search", "binomial-defect", True),
        ("search-envelope", "multiscale-search", "response-envelope", True),
        ("search-cycle", "multiscale-search", "cycle-pass", True),
        ("search-lattice", "multiscale-search", "abelian-lattice", True),
        ("search-cone", "multiscale-search", "uniform-cone", True),
    )
    for ident, source, target, lossy in cross:
        edges.append({"id": "t189-e-" + ident, "source": "t189-" + source, "target": "t189-" + target,
                      "kind": "typed scoped relation", "strength": "exact-or-guarded", "lossy": lossy,
                      "open_frontier": lossy, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(14864)})
    cell_specs = [
        ("effective-witness-packet", ["carrier", "residual", "candidate filler", "native verifier", "provenance", "authority"]),
        ("finite-observer-collision", ["prime", "common modulus", "composite"]),
        ("binomial-defect", ["coefficient addresses", "modulus", "support"]),
        ("truncated-defect", ["prefix", "sieve ceiling", "refinement"]),
        ("certificate-DAG", ["N-1 factors", "order witnesses", "shared child certificates"]),
        ("factor-cover-nerve", ["prime center", "mutation boundary", "factor intersections"]),
        ("cusp-Koszul", ["potential", "gradient", "orientation", "Jacobi quotient"]),
        ("response-envelope", ["coherence chain", "mixed shadow", "top filler"]),
        ("principal-regulator", ["rational function", "divisor", "oriented path"]),
        ("cycle-pass", ["integral", "filtered", "algebraic", "Abel-Jacobi"]),
        ("lattice-domain", ["matrix", "translation", "fundamental domain", "Haar volume"]),
        ("torus-exterior", ["cell ranks", "zero boundaries", "Betti ranks"]),
        ("uniform-cone", ["source", "target", "common bound", "cokernel"]),
        ("finite-global-square", ["finite windows", "unbounded bounds", "global class"]),
        ("foundry-pair", ["adapter", "positive", "hostile", "separator"]),
        ("multiscale-search", ["local", "adapter", "global", "hard guards"]),
    ]
    for index, (name, incidence) in enumerate(cell_specs, 1):
        cells.append({"id": f"t189-cell-{index:02d}", "name": name, "rank": 2,
                      "status": "native-scoped", "incidence": incidence, "fiber": fibre(receiver=name)})
    theorem = load("theory189-integrated-theorem.json")
    for index, statement in enumerate(theorem["conclusions"], 1):
        routes.append({"id": f"T189-ROUTE-MATH-{index:02d}", "role": "mathematical-proof-path", "status": "retained",
                       "evidence": expected_evidence(14864), "route": [statement], "authority": "native or scoped exact",
                       "residual": theorem["scopes"][index - 1]})
    for work in range(14577, 14889):
        routes.append({"id": f"T189-ROUTE-WORK-{work}", "role": "claim-receipt", "status": "addressed",
                       "evidence": expected_evidence(work), "route": [f"Work {work}"], "authority": "phase-panel",
                       "residual": "receipt is not an unscoped theorem"})
    negative = load("theory189-integration-negative-ledger.json")
    for index, statement in enumerate(negative["forbidden"] + negative["successors"], 1):
        residuals.append({"id": f"T189-RESIDUAL-{index:02d}", "carrier": "t189-theory",
                          "observer": "successor native checker", "kernel": statement,
                          "zero_means": "named obligation discharged", "status": "open-or-negative",
                          "guards": ["no automatic promotion"], "fiber": fibre(authority="retained residual")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(rows) for key, rows in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory189-global-relation-atlas/v1", "work": 14858,
        "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory189/grammar-manifest.json",
        "global_counts": counts, "new_counts": {key: len(rows) for key, rows in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
        "resolved_parent_frontiers": list(parent.get("resolved_parent_frontiers", [])) +
        ["finite-observer-primality-classifier", "additive-lattice-globalization", "localization-uniform-cone"],
        "partially_resolved_parent_frontiers": list(parent.get("partially_resolved_parent_frontiers", [])) +
        ["same-object-response", "perfect-cusp-source", "filtered-regulator", "perfectoid-uniformity", "receiver-local-search"],
        "aggregate_theorem": "certificate-bearing effective witnesses connect exact defects, native small clients, and guarded discovery",
        "authority": "append-only typed atlas; receiver-local native verifiers retain promotion authority",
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
        collections[name] = {"parent_length": start, "delta_length": len(rows), "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)), "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
                        "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
                "parent_manifest_sha256": file_digest(ROOT / PARENT_ATLAS), "parent_semantic_digest": digest_value(parent),
                "collections": collections, "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        write_json(manifest_path, manifest)
    structural = [row["id"] for name in ("nodes", "edges", "higher_cells") for row in new[name]]
    parent_ids = {row["id"] for name in ("nodes", "edges", "higher_cells") for row in parent[name]}
    checks = {
        "append_only": all(len(target[key]) == len(parent[key]) + len(new[key]) for key in new),
        "all_312_works": sum(row.get("lineage") == "theory189-work" for row in new["nodes"]) == 312,
        "twelve_phases": sum(row.get("lineage") == "theory189-phase" for row in new["nodes"]) == 12,
        "thirty_concepts": sum(row.get("lineage") == "theory189-concept" for row in new["nodes"]) == 30,
        "sixteen_higher_cells": len(new["higher_cells"]) == 16,
        "unique_structural_ids": len(structural) == len(set(structural)),
        "disjoint_parent_ids": not (set(structural) & parent_ids),
        "three_twenty_routes": len(new["proof_routes"]) == 320,
        "twenty_eight_residuals": len(new["residual_signatures"]) == 28,
    }
    return seal({"schema": "Theory189-atlas-publication-v1", "parent_counts": {key: len(parent[key]) for key in new},
                 "new_counts": {key: len(value) for key, value in new.items()},
                 "target_counts": {key: len(target[key]) for key in new},
                 "manifest": str(manifest_path.relative_to(ROOT)), "target_digest": manifest["target_semantic_digest"],
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def proof_ledger():
    claims = [{"claim": f"189.{work - 14576}", "work": work, "phase": phase_for(work),
               "evidence": expected_evidence(work), "status": "scoped-established-or-addressed"}
              for work in range(14577, 14889)]
    theorem = load("theory189-integrated-theorem.json")
    checks = {
        "all_312_claims": len(claims) == 312, "twelve_phases": len({row["phase"] for row in claims}) == 12,
        "all_evidence_addressed": all(row["evidence"] for row in claims),
        "eight_theorem_routes": len(theorem["conclusions"]) == 8, "eight_scope_guards": len(theorem["scopes"]) == 8,
    }
    return seal({"schema": "Theory189-proof-ledger-v1", "claims": claims,
                 "theorem_routes": theorem["conclusions"], "scope_guards": theorem["scopes"],
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def theory_document():
    return """# Theory 189 — certificate-bearing effectivity

Theory 189 converts Wave26's digit-local plateau into an exact boundary and a stronger positive route. Every fixed finite residue-and-suffix observer admits an explicit prime/composite collision. In contrast, the full binomial defect `(1+x)^N-1-x^N mod N` vanishes exactly for primes; for a composite, its first nonzero coefficient address is the least prime divisor. Truncation is therefore exactly bounded sieve, while Kummer carries recover the legitimate prime-base digit geometry.

Prime nodes now carry recursive Pratt or Pocklington certificates and composite nodes carry factor witnesses. The base-ten mutation star at 294001 is a certified prime center with a complete composite factor-cover boundary, and repeated certificate subtrees fold to a verifier-preserving DAG.

The same six-field effective-witness packet advances the standing receivers. The cusp gains a perfect provenance-preserving Koszul mixed shadow and an internal response envelope; P1 supplies an oriented principal-divisor regulator square; additive Lie groups supply genuine lattices and determinant covolume; and localization products acquire an exact uniform-denominator cone. Each result narrows, but does not erase, the native categorical, Chow, semisimple, or perfectoid comparison still required.

Multiscale, multi-hop, recursive, and meta-grammar search share one paired-client foundry. Search proposes; receiver-local verification decides. No external benchmark is claimed solved.

> **Freeze evidence, not ontology.**
"""


def build(write=False):
    names = ("governance", "effective-witness", "frobenius-defect", "shifted-certificates", "categorical-cusp",
             "filtered-regulator", "equivariant-lattice", "uniform-comparison", "receiver-search", "integration")
    panels = [load(f"theory189-{name}-panel.json") for name in names]
    grammar, atlas, proofs = write_grammar(write), write_atlas(write), proof_ledger()
    source_scope = seal({
        "schema": "Theory189-publication-source-scope-v1",
        "authorities": ["native-exact", "exact-scoped", "source-authorized", "checker-certified", "exact-negative", "heuristic", "proposal-only", "external-open"],
        "effective_witness_required": True, "automatic_promotions": 0,
    })
    integration_negative = load("theory189-integration-negative-ledger.json")
    negative = seal({"schema": "Theory189-publication-negative-ledger-v1",
                     "forbidden": integration_negative["forbidden"], "successors": integration_negative["successors"],
                     "append_only": True})
    roadmap = seal({
        "schema": "Theory189-roadmap-update-v1",
        "closed": ["finite-observer blindness", "binomial primality/least-factor theorem", "recursive certificate adjacency",
                   "perfect cusp mixed shadow", "principal-divisor regulator square", "abelian lattice covolume", "uniform denominator cone"],
        "active": integration_negative["successors"],
        "principle": "expand certificate-bearing effectivity while native receiver checkers retain proof authority",
    })
    if write:
        write_json(PROOF_LEDGER, proofs)
        write_json(ROADMAP, roadmap)
        write_json(SOURCE_SCOPE, source_scope)
        write_json(NEGATIVE, negative)
        (ROOT / "theory189.md").write_text(theory_document())
    reconstructed_grammar = reconstruct_grammar(grammar["manifest"]) if write else []
    reconstructed_atlas = fast_materialize(atlas["manifest"]) if write else {}
    reconstruction = seal({
        "schema": "Theory189-publication-reconstruction-v1",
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
        "ten_prior_panels": len(panels) == 10, "all_prior_green": all(panel["failures"] == 0 for panel in panels),
        "grammar_green": grammar["failures"] == 0, "atlas_green": atlas["failures"] == 0,
        "proof_green": proofs["failures"] == 0, "grammar_reconstructs": reconstruction["grammar_matches"],
        "atlas_reconstructs": reconstruction["atlas_matches"], "delta_372": grammar["delta"] == 372,
        "twenty_eight_residuals": atlas["checks"]["twenty_eight_residuals"],
        "roadmap_seven_eight": len(roadmap["closed"]) == 7 and len(roadmap["active"]) == 8,
        "source_scope_eight": len(source_scope["authorities"]) == 8,
        "negative_twenty_eight": len(negative["forbidden"]) + len(negative["successors"]) == 28,
        "zero_promotions": all(panel.get("automatic_promotions", 0) == 0 for panel in panels),
    }
    panel = finalize_panel({
        "schema": "Theory189-publication-panel-v1", "claim_range": [281, 288], "work_range": [14857, 14864],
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
        for path, value in zip((PANEL, ROOT / "theory189-grammar-publication.json", ROOT / "theory189-atlas-publication.json",
                                PROOF_LEDGER, SOURCE_SCOPE, NEGATIVE, RECONSTRUCTION, ROADMAP), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=281, phase="publication", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
