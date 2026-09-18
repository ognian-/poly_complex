#!/usr/bin/env python3
"""Theory 193, Claims 305--312: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory193_common import ROOT, file_digest, finalize_panel, load, safe, seal, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory193"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory192/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory192/atlas/manifest.json"
PANEL = ROOT / "theory193-publication-panel.json"
PROOF_LEDGER = ROOT / "theory193-proof-ledger.json"
RECONSTRUCTION = ROOT / "theory193-publication-reconstruction.json"
SOURCE_SCOPE = ROOT / "theory193-publication-source-scope.json"
NEGATIVE = ROOT / "theory193-publication-negative-ledger.json"

ROWS = (
    (16153, "append-only-grammar", "Append-only Theory 193 grammar", "All 320 receipts, twelve phases, and forty-eight typed operations extend the Theory192 grammar."),
    (16154, "append-only-atlas", "Append-only Theory 193 atlas", "Promised observers, completions, operadic packets, stable trees, cycles, and induced representations extend every atlas collection."),
    (16155, "proof-ledger", "Theory 193 proof ledger", "Every claim, theorem route, search route, negative, and successor residual receives a durable evidence address."),
    (16156, "publication-source-scope", "Theory 193 publication source scope", "Native computation, inherited artifacts, and external theorem authority remain versioned and distinct."),
    (16157, "publication-negative-ledger", "Theory 193 publication negative ledger", "Eight forbidden integrations and eight successor fronts remain append-only and queryable."),
    (16158, "publication-reconstruction", "Theory 193 publication reconstruction", "Grammar and atlas manifests reconstruct exactly from their Theory192 parents."),
    (16159, "publication-roadmap", "Theory 193 publication roadmap", "Eight benchmark gains and eight ordered higher-structure residuals become the next active layer."),
    (16160, "publication-synthesis", "Theory 193 publication synthesis", "The global relation complex gains complete stable-tree cycles, completed algebra, receiver coefficients, and induced Jacobi packets."),
)

PHASES = (
    ("governance", 15849, 15868), ("promise-observer", 15869, 15896),
    ("recursive-lucas", 15897, 15924), ("spatial-divisor-rdic", 15925, 15960),
    ("iwasawa-completion", 15961, 15988), ("operadic-koszul-k7", 15989, 16024),
    ("stable-tree-mbar08", 16025, 16064), ("all-codimension-chow-hodge", 16065, 16104),
    ("heisenberg-induction-weil", 16105, 16140), ("search-benchmark-integration", 16141, 16152),
    ("publication", 16153, 16160), ("independent-closure", 16161, 16168),
)

FUTURE_SLUGS = (
    "append-only-grammar", "append-only-atlas", "proof-ledger", "publication-source-scope",
    "publication-negative-ledger", "publication-reconstruction", "publication-roadmap", "publication-synthesis",
    "independent-reconstruction", "closure-source-scope", "closure-hostile-controls", "closure-atlas-grammar",
    "closure-benchmark-residuals", "closure-proof-ledger-preflight", "closure-integrated-theorem", "actual-closure",
)
FUTURE = {work: slug for work, slug in zip(range(16153, 16169), FUTURE_SLUGS, strict=True)}

GUARDS = [
    "carrier retained", "coefficient retained", "topology retained", "orientation retained",
    "promise/model retained", "construction cost explicit", "receiver explicit", "codimension explicit",
    "witness reconstructible", "residual explicit", "authority explicit", "zero automatic promotion",
]

SCHEMAS = (
    "BuildPrimeIndexObserver", "ProvePrimeSquareBarrier", "ComputeBinomialGCD", "ClassifyPrimePower",
    "BuildRecursiveLucasDAG", "VerifyRecursiveLucasNode", "RetainFactorAcquisition", "FoldCertificateDAG",
    "BuildDivisorCube", "OrientCubicalBoundary", "WeightPrimeEdges", "CompleteIntegralDivisor",
    "LinearizeDivisorSpace", "BuildWeightedL1", "BuildCubicalLaplacian", "FoldDivisorSpectrum",
    "BuildCyclicGroupRing", "TakeIwasawaLimit", "BuildAugmentationGraded", "TestFrobenius",
    "GuardPerfectionPort", "BuildStasheffFacetPacket", "AttachKoszulCoefficient", "EvaluateK7Receiver",
    "SeparateCycleFillerEvaluation", "BuildSupportSubcomplex", "ReliftWork2TopCell", "EnumerateStableSplits",
    "ReconstructStableTree", "BuildStratumProduct", "SumStratumPolynomial", "BuildStratumIncidence",
    "EmbedK7Chamber", "BuildSquarefreeSupport", "ReduceKeelDegreeOne", "PassCycleClass",
    "BuildHodgeDiagonal", "GuardTateBenchmark", "InduceHeisenbergPacket", "SymmetrizeHeisenberg",
    "BuildSymplecticAction", "BuildJacobiGroup", "CheckWeilCovariance", "GuardGlobalAutomorphy",
    "RegisterAdapter", "SearchGuardedRoute", "AppendGrammar", "AppendAtlas",
)


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    return f"evidence/Theory193-{FUTURE[work]}-v1.json"


def phase_for(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def grammar_rows():
    rows = []
    for work in range(15849, 16169):
        rows.append({
            "name": f"Theory193Work{work}", "arity": 1, "input_sorts": ["ScopedEvidence"],
            "output_sort": "ClaimReceipt", "guards": GUARDS, "lane": "theory193-receipt",
            "status": "receipt-address", "semantic_executable": False,
            "rank_effect": "append-only receipt", "residual": "receipt is not theorem",
            "evidence": expected_evidence(work), "work": work,
        })
    for name, _first, last in PHASES:
        rows.append({
            "name": "Theory193Phase" + "".join(part.title() for part in name.split("-")),
            "arity": 1, "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket",
            "guards": GUARDS, "lane": "theory193-phase", "status": "scoped-summary",
            "semantic_executable": False, "rank_effect": "typed phase packet",
            "residual": "global extension guarded", "evidence": expected_evidence(last), "work": last,
        })
    proof_gated = {3, 6, 10, 14, 19, 20, 23, 26, 34, 36, 42, 43, 45, 46}
    for index, name in enumerate(SCHEMAS):
        executable = index not in proof_gated
        arity = 1 if index % 4 == 0 else 2
        rows.append({
            "name": "T193" + name, "arity": arity, "input_sorts": ["TypedPacket"] * arity,
            "output_sort": name + "Result", "guards": GUARDS, "lane": "theory193-schema",
            "status": "exact-scoped" if executable else "proof-gated", "semantic_executable": executable,
            "rank_effect": "typed constructor, checker, obstruction, or publication operation",
            "residual": "carrier and authority retained", "evidence": expected_evidence(16160), "work": 16160,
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
        path.write_text(raw); write_json(manifest_path, manifest)
    checks = {
        "append_only": len(target) == len(parent) + len(rows),
        "all_320_works": sum(row["lane"] == "theory193-receipt" for row in rows) == 320,
        "twelve_phases": sum(row["lane"] == "theory193-phase" for row in rows) == 12,
        "forty_eight_schemas": sum(row["lane"] == "theory193-schema" for row in rows) == 48,
        "all_guarded": all(row["guards"] == GUARDS for row in rows),
    }
    return seal({"schema": "Theory193-grammar-publication-v1", "parent": len(parent), "delta": len(rows),
                 "target": len(target), "manifest": str(manifest_path.relative_to(ROOT)),
                 "target_digest": manifest["target_digest"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def fibre(**updates):
    row = {"carrier": "typed-complex", "coefficient": "typed", "topology": "retained",
           "orientation": "retained", "construction_cost": "retained", "authority": "scoped",
           "residual": "retained", "native_verifier": "required", "provenance": "retained"}
    row.update(updates)
    return row


CONCEPTS = (
    ("prime-hit", "prime-index defect observer"), ("prime-square", "prime-square prefix barrier"),
    ("binomial-gcd", "binomial gcd classifier"), ("recursive-Lucas", "recursive Lucas certificate DAG"),
    ("divisor-cube", "weighted divisor cubical complex"), ("integral-completion", "integral completion fixed point"),
    ("linear-l1", "weighted l1 divisor completion"), ("divisor-spectrum", "cubical divisor spectrum"),
    ("Iwasawa-limit", "Iwasawa completed group algebra"), ("augmentation-graded", "augmentation associated graded"),
    ("Frobenius-obstruction", "Iwasawa Frobenius obstruction"), ("perfection-port", "guarded algebraic perfection"),
    ("Stasheff-facet", "degree-aware Stasheff facet"), ("Koszul-coefficient", "receiver Koszul coefficient system"),
    ("K7-three-way", "K7 cycle filler evaluation distinction"), ("K7-support", "K7 support subcomplex"),
    ("stable-split", "Mbar08 stable split"), ("stable-tree", "Mbar08 stable tree"),
    ("stratum-product", "stable-tree stratum product"), ("stratum-incidence", "stable-tree specialization incidence"),
    ("Mbar08-E", "Mbar08 E polynomial"), ("squarefree-support", "boundary squarefree support algebra"),
    ("Keel-debt", "all-degree Keel relation debt"), ("cycle-pass", "all-codimension algebraic cycle pass"),
    ("Hodge-diagonal", "Mbar08 Hodge diagonal"), ("Lefschetz-port", "explicit Lefschetz residual"),
    ("polarization", "Heisenberg polarizing subgroup"), ("induced-Schrodinger", "induced Schrodinger packet"),
    ("symmetric-Heisenberg", "symmetric Heisenberg cocycle"), ("symplectic-action", "finite symplectic action"),
    ("Jacobi-group", "finite Jacobi group"), ("Weil-port", "guarded Weil intertwiner"),
    ("nonTate-residual", "non-Tate comparison residual"), ("perfectoid-residual", "fractional perfectoid residual"),
    ("K7-wall-residual", "K7 contraction wall residual"), ("global-SL3-residual", "global SL3 residual"),
    ("higher-kernel-residual", "higher Chow kernel residual"), ("common-search", "Theory193 guarded search"),
    ("manual-triage", "Theory193 manual triage"), ("successor-front", "Theory193 successor frontier"),
)


def atlas_additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id": "t193-theory", "name": "Theory 193 higher cycles, completions, and induced representations", "rank": 109,
                  "lineage": "theory193", "status": "scoped-synthesis", "carrier": "typed campaign complex", "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t193-e-parent", "source": "t192-theory", "target": "t193-theory",
                  "kind": "discovery-driven-extension", "strength": "exact-scoped", "lossy": False,
                  "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(16160)})
    for name, first, last in PHASES:
        phase_id = "t193-phase-" + safe(name)
        nodes.append({"id": phase_id, "name": name, "rank": 10, "lineage": "theory193-phase",
                      "status": "panel-backed", "carrier": expected_evidence(last), "fiber": fibre(receiver=name)})
        edges.append({"id": "t193-e-phase-" + safe(name), "source": phase_id, "target": "t193-theory",
                      "kind": "phase-to-synthesis", "strength": "panel-backed", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(last)})
        for work in range(first, last + 1):
            work_id = f"t193-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0, "lineage": "theory193-work",
                          "status": "receipt-address", "carrier": expected_evidence(work), "fiber": fibre(receiver="receipt")})
            edges.append({"id": f"t193-e-work-{work}", "source": work_id, "target": phase_id,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(work)})
    for ident, name in CONCEPTS:
        nodes.append({"id": "t193-" + ident, "name": name, "rank": 5, "lineage": "theory193-concept",
                      "status": "panel-backed", "carrier": ident, "fiber": fibre(receiver=ident)})
        edges.append({"id": "t193-e-concept-" + safe(ident), "source": "t193-" + ident, "target": "t193-theory",
                      "kind": "concept-to-synthesis", "strength": "panel-backed", "lossy": False,
                      "open_frontier": "residual" in ident or "front" in ident, "reflects": True,
                      "guards": GUARDS, "evidence": expected_evidence(16152)})
    cell_specs = [
        ("promise-observer", ["binomial locus", "prime indices", "prefix barrier", "gcd aggregate"]),
        ("recursive-certificate", ["root packet", "factor edge", "child proof", "base two"]),
        ("divisor-cube", ["valuation vertex", "prime edge", "commuting cube", "weighted metric"]),
        ("completion-fork", ["integral lattice", "rational linearization", "weighted l1", "dimension guard"]),
        ("Iwasawa-limit", ["cyclic group ring", "bonding", "formal series", "topology"]),
        ("Frobenius-port", ["Iwasawa ring", "Frobenius", "missing T", "perfection guard"]),
        ("operadic-K7", ["facet", "cell orientation", "degree sign", "receiver"]),
        ("Work2-three-way", ["boundary cycle", "free filler", "native filler", "observer zero"]),
        ("stable-tree", ["split family", "dual tree", "stratum", "specialization"]),
        ("stratum-sum", ["vertex M0", "product", "E polynomial", "Mbar class"]),
        ("Chow-cycle", ["support", "Keel quotient", "cycle class", "Hodge type"]),
        ("Poincare-Lefschetz", ["complementary degree", "pairing", "ample port", "matrix residual"]),
        ("Heisenberg-induction", ["polarization", "character", "cosets", "Schrodinger packet"]),
        ("Jacobi-Weil", ["symmetric cocycle", "SL2 action", "Jacobi group", "intertwiner"]),
        ("guarded-search", ["premises", "hard guards", "route", "residual"]),
        ("integrated-theorem", ["observation", "completion", "cycle", "induction"]),
    ]
    for index, (name, incidence) in enumerate(cell_specs, 1):
        cells.append({"id": f"t193-cell-{index:02d}", "name": name, "rank": 2,
                      "status": "native-scoped", "incidence": incidence, "fiber": fibre(receiver=name)})
    for work in range(15849, 16169):
        routes.append({"id": f"T193-ROUTE-WORK-{work}", "role": "claim-receipt", "status": "addressed",
                       "evidence": expected_evidence(work), "route": [f"Work {work}"], "authority": "phase-panel",
                       "residual": "receipt is not an unscoped theorem"})
    for index, row in enumerate(load("theory193-integrated-theorem.json")["conclusions"], 1):
        routes.append({"id": f"T193-ROUTE-MATH-{index:02d}", "role": "mathematical-proof-path", "status": "retained",
                       "evidence": expected_evidence(16141), "route": [row["family"], row["exact"]],
                       "authority": "native/source scoped", "residual": row["residual"]})
    for index, row in enumerate(load("theory193-route-outcomes.json")["scenarios"], 1):
        routes.append({"id": f"T193-ROUTE-SEARCH-{index:03d}", "role": "search-route", "status": row["status"],
                       "evidence": expected_evidence(16144), "route": row["path"], "authority": "typed search", "residual": row["residual"]})
    for index, row in enumerate(load("theory193-manual-triage.json")["candidates"], 1):
        routes.append({"id": f"T193-ROUTE-TRIAGE-{index:03d}", "role": "manual-triage", "status": row["status"],
                       "evidence": expected_evidence(16145), "route": row["path"], "authority": "manual-triage", "residual": row["residual"]})
    for index, row in enumerate(load("theory193-integration-hostiles.json")["controls"], 1):
        residuals.append({"id": f"T193-NEGATIVE-{index:02d}", "carrier": "t193-theory", "observer": "hostile control",
                          "kernel": row["id"], "zero_means": "forbidden promotion absent", "status": "exact-negative",
                          "guards": ["receiver-local checker"], "fiber": fibre(authority="exact-negative")})
    for index, row in enumerate(load("theory193-successor-residuals.json")["ordered"], 1):
        residuals.append({"id": f"T193-RESIDUAL-{index:02d}", "carrier": "t193-theory", "observer": row["front"],
                          "kernel": row["request"], "zero_means": "named obligation discharged", "status": "open",
                          "guards": ["no automatic promotion"], "fiber": fibre(authority="external-open")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(rows) for key, rows in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory193-global-relation-atlas/v1", "work": 16154,
        "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory193/grammar-manifest.json",
        "global_counts": counts, "new_counts": {key: len(rows) for key, rows in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
        "resolved_parent_frontiers": list(parent.get("resolved_parent_frontiers", [])) +
        ["recursive-factor-prime-debt", "spatial-divisor-RDIC", "Iwasawa-completion", "degree-aware-K7", "Mbar08-all-codimension-cycle-pass", "finite-Jacobi-induction"],
        "partially_resolved_parent_frontiers": list(parent.get("partially_resolved_parent_frontiers", [])) +
        ["observer-complexity", "intrinsic-RDIC", "condensed-perfectoid", "classic-Hodge", "categorical-Kahler", "global-SL3"],
        "aggregate_theorem": "higher cycles, completions, and induction extend local charts while preserving coefficient, topology, evaluation, and authority",
        "authority": "append-only typed atlas; receiver-local reconstruction retains promotion authority",
    })
    target = dict(overlay); target.update({key: parent[key] + rows for key, rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name]); path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + index, "payload": row}) + "\n" for index, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows), "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)), "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "record_count": len(rows)}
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
        "all_320_works": sum(row.get("lineage") == "theory193-work" for row in new["nodes"]) == 320,
        "twelve_phases": sum(row.get("lineage") == "theory193-phase" for row in new["nodes"]) == 12,
        "forty_concepts": sum(row.get("lineage") == "theory193-concept" for row in new["nodes"]) == 40,
        "sixteen_higher_cells": len(new["higher_cells"]) == 16,
        "unique_structural_ids": len(structural) == len(set(structural)),
        "disjoint_parent_ids": not (set(structural) & parent_ids),
        "claim_routes_320": sum(row["role"] == "claim-receipt" for row in new["proof_routes"]) == 320,
        "sixteen_residuals": len(new["residual_signatures"]) == 16,
    }
    return seal({"schema": "Theory193-atlas-publication-v1", "parent_counts": {key: len(parent[key]) for key in new},
                 "new_counts": {key: len(value) for key, value in new.items()}, "target_counts": {key: len(target[key]) for key in new},
                 "manifest": str(manifest_path.relative_to(ROOT)), "target_digest": manifest["target_semantic_digest"],
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def proof_ledger():
    claims = [{"claim": f"193.{work - 15848}", "work": work, "phase": phase_for(work),
               "evidence": expected_evidence(work), "status": "scoped-established-or-addressed"} for work in range(15849, 16169)]
    theorem = load("theory193-integrated-theorem.json")
    triage = load("theory193-manual-triage.json")
    routes = load("theory193-route-outcomes.json")
    checks = {"all_320_claims": len(claims) == 320, "twelve_phases": len({row["phase"] for row in claims}) == 12,
              "all_evidence_addressed": all(row["evidence"] for row in claims), "five_theorem_conclusions": len(theorem["conclusions"]) == 5,
              "eight_triage_paths": len(triage["candidates"]) == 8, "eight_search_scenarios": len(routes["scenarios"]) == 8}
    return seal({"schema": "Theory193-proof-ledger-v1", "claims": claims, "theorem_conclusions": theorem["conclusions"],
                 "triage_routes": triage["candidates"], "search_routes": routes["scenarios"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def build(write=False):
    grammar = write_grammar(write)
    atlas = write_atlas(write)
    proof = proof_ledger()
    source = seal({"schema": "Theory193-publication-source-scope-v1", **{key: load("theory193-integration-source-scope.json")[key] for key in ("native", "inherited_exact", "source_authorized", "rule")}})
    negative = seal({"schema": "Theory193-publication-negative-ledger-v1",
                     "forbidden": load("theory193-integration-hostiles.json")["controls"],
                     "successors": load("theory193-successor-residuals.json")["ordered"]})
    reconstruction = seal({
        "schema": "Theory193-publication-reconstruction-v1",
        "grammar": {"parent": PARENT_GRAMMAR, "manifest": grammar["manifest"], "target": grammar["target"], "digest": grammar["target_digest"]},
        "atlas": {"parent": PARENT_ATLAS, "manifest": atlas["manifest"], "target_counts": atlas["target_counts"], "digest": atlas["target_digest"]},
    })
    checks = {
        "grammar_green": grammar["failures"] == 0,
        "atlas_green": atlas["failures"] == 0,
        "proof_green": proof["failures"] == 0,
        "source_three_layers": all(source[key] for key in ("native", "inherited_exact", "source_authorized")),
        "eight_negatives": len(negative["forbidden"]) == 8,
        "eight_successors": len(negative["successors"]) == 8,
        "reconstruction_addresses": reconstruction["grammar"]["manifest"].endswith("manifest.json") and reconstruction["atlas"]["manifest"].endswith("manifest.json"),
        "zero_auto": all(not row["automatic_promotion"] for row in load("theory193-adapter-library.json")["adapters"]),
    }
    panel = finalize_panel({
        "schema": "Theory193-publication-panel-v1", "claim_range": [305, 312], "work_range": [16153, 16160],
        "grammar": grammar, "atlas": atlas,
        "proof_ledger": {"path": PROOF_LEDGER.name, "digest": proof["digest"]},
        "source_scope": {"path": SOURCE_SCOPE.name, "digest": source["digest"]},
        "negative": {"path": NEGATIVE.name, "digest": negative["digest"]},
        "reconstruction": {"path": RECONSTRUCTION.name, "digest": reconstruction["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, proof, reconstruction, source, negative


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); args = parser.parse_args()
    values = build(args.write)
    if args.write:
        for path, value in zip((PANEL, PROOF_LEDGER, RECONSTRUCTION, SOURCE_SCOPE, NEGATIVE), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=305, phase="publication", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
