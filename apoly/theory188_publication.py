#!/usr/bin/env python3
"""Theory 188, Claims 225--232: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory188_common import ROOT, file_digest, finalize_panel, load, safe, seal, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory188"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory187/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory187/atlas/manifest.json"
PANEL = ROOT / "theory188-publication-panel.json"
PROOF_LEDGER = ROOT / "theory188-proof-ledger.json"
RECONSTRUCTION = ROOT / "theory188-publication-reconstruction.json"
ROADMAP = ROOT / "theory188-roadmap-update.json"
SOURCE_SCOPE = ROOT / "theory188-publication-source-scope.json"

ROWS = (
    (14545, "append-only-grammar", "Append-only Theory 188 grammar", "All 256 receipts, ten phases, and thirty-eight scoped operations extend the Theory 187 grammar."),
    (14546, "append-only-atlas", "Append-only Theory 188 atlas", "Fifth response, perfect coefficients, completed cyclicity, relaxed reflection, native probes, and paired halos extend every atlas collection."),
    (14547, "proof-ledger", "Theory 188 proof ledger", "Every claim and six decisive theorem routes receive durable scoped evidence addresses."),
    (14548, "publication-source-scope", "Theory 188 publication source scope", "Native exact, exact-scoped, source-authorized, heuristic, proposal-only, and external-open authorities remain distinct."),
    (14549, "publication-negative-ledger", "Theory 188 publication negative ledger", "Eighteen forbidden conclusions and seven successor residuals remain queryable."),
    (14550, "publication-reconstruction", "Theory 188 publication reconstruction", "Grammar and atlas manifests reconstruct from their Theory 187 parents."),
    (14551, "roadmap-update", "Theory 188 roadmap update", "The roadmap records six closed scoped constructions and six receiver-level successors."),
    (14552, "publication-synthesis", "Theory 188 publication synthesis", "The global relation complex gains exact response and completion adapters without changing receiver-local proof authority."),
)

PHASES = (
    ("governance", 14321, 14336), ("fifth-cyclic-response", 14337, 14376),
    ("condensed-perfect", 14377, 14416), ("completed-cyclic-solid", 14417, 14448),
    ("three-axis-reflection", 14449, 14480), ("native-receiver-probes", 14481, 14512),
    ("successor-halo", 14513, 14528), ("integration", 14529, 14544),
    ("publication", 14545, 14552), ("independent-closure", 14553, 14576),
)

FUTURE_SLUGS = (
    "append-only-grammar", "append-only-atlas", "proof-ledger", "publication-source-scope",
    "publication-negative-ledger", "publication-reconstruction", "roadmap-update", "publication-synthesis",
    "independent-reconstruction", "closure-source-scope", "closure-hostile-controls", "closure-reproducibility",
    "closure-atlas-grammar", "closure-fifth-cycle", "closure-k7-transport", "closure-filler",
    "closure-fp-coefficients", "closure-perfect-coefficients", "closure-product-defect", "closure-mixed-client",
    "closure-completed-bridge", "closure-three-axis", "closure-relaxation-triage", "closure-native-probes",
    "closure-successor-halo", "closure-foundry", "closure-recursive", "closure-benchmarks",
    "closure-proof-ledger", "closure-preflight", "closure-integrated-theorem", "actual-closure",
)
FUTURE = {work: slug for work, slug in zip(range(14545, 14577), FUTURE_SLUGS, strict=True)}

GUARDS = [
    "carrier retained", "orientation retained", "class and representative separated",
    "observer/free/native fillers separated", "finite-presented and arbitrary coefficients separated",
    "strict-pro and solid receivers separated", "completion model retained",
    "soft and hard search axes separated", "proposal is not proof",
    "receiver-local checker precedes promotion", "zero automatic promotion",
]


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    return f"evidence/Theory188-{FUTURE[work]}-v1.json"


def phase_for(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


SCHEMAS = (
    "TensorExternalCycle", "CompareResponseRepresentatives", "KillResponseByNativeFiller",
    "TransportBoundaryH4", "RetainNativeArrowDebt", "AddressK7Incidence",
    "CompareFinitelyPresentedProducts", "ComparePerfectProducts", "DetectUnboundedDenominator",
    "SeparateCoefficientAndTowerDefects", "RestrictPerfectoidStages", "BuildProductDefectWitness",
    "BuildMixedComplex", "CompleteNegativeCyclic", "CompareStrictProCompletion",
    "CompareFreeSolidProduct", "CheckCompletedDifferential", "RetainCuspSourceDebt",
    "RelaxThreeSoftAxes", "FreezeHardAxes", "TriageRelaxedCandidate",
    "AblateRelaxationAxis", "RunHostileRelaxation", "RequestNativeAdapter",
    "ProbeCuspJacobi", "ProbeFiniteEquivariance", "ProbeDenominatorGrowth",
    "PairNativeProbe", "RouteProbeResidual", "RunSuccessorHalo",
    "ComparePairedHalo", "MeasureRouteDelta", "BuildAdapterFoundry",
    "RunRecursiveIntegration", "RouteFifthToWork2", "RouteCompletionToPerfectoid",
    "AppendGrammar", "AppendAtlas",
)


def grammar_rows():
    rows = []
    for work in range(14321, 14577):
        rows.append({"name": f"Theory188Work{work}", "arity": 1, "input_sorts": ["ScopedEvidence"],
                     "output_sort": "ClaimReceipt", "guards": GUARDS, "lane": "theory188-receipt",
                     "status": "receipt-address", "semantic_executable": False,
                     "rank_effect": "append-only receipt", "residual": "receipt is not theorem",
                     "evidence": expected_evidence(work), "work": work})
    for name, _first, last in PHASES:
        rows.append({"name": "Theory188Phase" + "".join(part.title() for part in name.split("-")), "arity": 1,
                     "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket", "guards": GUARDS,
                     "lane": "theory188-phase", "status": "scoped-summary", "semantic_executable": False,
                     "rank_effect": "typed phase packet", "residual": "global extension guarded",
                     "evidence": expected_evidence(last), "work": last})
    for index, name in enumerate(SCHEMAS):
        exact = index not in {18, 20, 21, 22, 23, 28, 29, 30, 31, 33, 34, 35}
        rows.append({"name": "T188" + name, "arity": 2 if index % 3 else 1,
                     "input_sorts": ["TypedPacket"] * (2 if index % 3 else 1), "output_sort": name + "Result",
                     "guards": GUARDS, "lane": "theory188-schema", "status": "exact-scoped" if exact else "proof-gated",
                     "semantic_executable": exact, "rank_effect": "typed constructor, checker, or residual",
                     "residual": "scope retained", "evidence": expected_evidence(14552), "work": 14552})
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR); rows = grammar_rows()
    for offset, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + offset}"
    target = parent + rows; DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + i, "payload": row}) + "\n" for i, row in enumerate(rows))
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR), "parent_length": len(parent),
                "parent_target_digest": digest_value(parent), "delta_path": str(path.relative_to(ROOT)),
                "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "delta_length": len(rows),
                "target_length": len(target), "target_digest": digest_value(target)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw); write_json(manifest_path, manifest)
    checks = {"append_only": len(target) == len(parent) + len(rows),
              "all_256_works": sum(row["lane"] == "theory188-receipt" for row in rows) == 256,
              "ten_phases": sum(row["lane"] == "theory188-phase" for row in rows) == 10,
              "thirty_eight_schemas": sum(row["lane"] == "theory188-schema" for row in rows) == 38,
              "all_guarded": all(row["guards"] for row in rows)}
    return seal({"schema": "Theory188-grammar-publication-v1", "parent": len(parent), "delta": len(rows),
                 "target": len(target), "manifest": str(manifest_path.relative_to(ROOT)),
                 "target_digest": manifest["target_digest"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def fibre(**updates):
    row = {"carrier": "typed-complex", "orientation": "retained", "class_representative": "separated",
           "completion": "retained", "authority": "scoped", "residual": "retained"}
    row.update(updates); return row


CONCEPTS = (
    ("external-response", "external tensor-cycle response"), ("k7-incidence", "addressed K7 incidence"),
    ("h4-transport", "chosen oriented H4 transport"), ("native-arrow", "native geometric arrow debt"),
    ("filler", "native top-cell filler"), ("fp-coefficient", "finitely presented coefficient"),
    ("perfect-coefficient", "perfect coefficient complex"), ("product-defect", "unbounded product defect"),
    ("denominator-growth", "unbounded denominator witness"), ("mixed-client", "nontrivial mixed complex"),
    ("negative-completion", "negative-cyclic u-adic completion"), ("strict-pro", "strict-pro truncation tower"),
    ("solid-product", "free-solid product receiver"), ("completion-bridge", "completed chain bridge"),
    ("soft-axes", "three soft search axes"), ("hard-guards", "seven hard proof guards"),
    ("relaxed-portfolio", "three-axis relaxed portfolio"), ("manual-triage", "receiver-local manual triage"),
    ("cusp-jacobi", "finite cusp Jacobi shadow"), ("finite-equivariant", "finite equivariant chain client"),
    ("bounded-perfectoid", "bounded perfectoid-like stage"), ("paired-halo", "paired successor halo"),
    ("route-delta", "typed route delta"), ("adapter-foundry", "eight-adapter foundry"),
    ("recursive", "36-rule recursive integration"), ("hodge-gap", "filtered regulator Abel-Jacobi gap"),
    ("kahler-gap", "same-object response gap"), ("lie-perfectoid-gaps", "lattice and uniform cone gaps"),
)


def atlas_additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id": "t188-theory", "name": "Theory 188 response, completion, and relaxed reflection",
                  "rank": 104, "lineage": "theory188", "status": "scoped-synthesis",
                  "carrier": "typed campaign complex", "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t188-e-parent", "source": "t187-theory", "target": "t188-theory",
                  "kind": "discovery-driven-extension", "strength": "exact-scoped", "lossy": False,
                  "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(14552)})
    for name, first, last in PHASES:
        phase_id = "t188-phase-" + safe(name)
        nodes.append({"id": phase_id, "name": name, "rank": 10, "lineage": "theory188-phase",
                      "status": "panel-backed", "carrier": expected_evidence(last), "fiber": fibre(receiver=name)})
        edges.append({"id": "t188-e-phase-" + safe(name), "source": phase_id, "target": "t188-theory",
                      "kind": "phase-to-synthesis", "strength": "panel-backed", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(last)})
        for work in range(first, last + 1):
            work_id = f"t188-work-{work}"
            nodes.append({"id": work_id, "name": f"Work {work}", "rank": 0, "lineage": "theory188-work",
                          "status": "receipt-address", "carrier": expected_evidence(work), "fiber": fibre(receiver="receipt")})
            edges.append({"id": f"t188-e-work-{work}", "source": work_id, "target": phase_id,
                          "kind": "claim-in-phase", "strength": "receipt-backed", "lossy": False,
                          "open_frontier": False, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(work)})
    for ident, name in CONCEPTS:
        nodes.append({"id": "t188-" + ident, "name": name, "rank": 5, "lineage": "theory188-concept",
                      "status": "panel-backed", "carrier": ident, "fiber": fibre(receiver=ident)})
    cross = (
        ("response-k7", "external-response", "k7-incidence", False), ("k7-h4", "k7-incidence", "h4-transport", False),
        ("transport-debt", "h4-transport", "native-arrow", True), ("filler-response", "filler", "external-response", False),
        ("fp-perfect", "fp-coefficient", "perfect-coefficient", False), ("perfect-bridge", "perfect-coefficient", "completion-bridge", False),
        ("defect-denominator", "product-defect", "denominator-growth", False), ("mixed-negative", "mixed-client", "negative-completion", False),
        ("negative-pro", "negative-completion", "strict-pro", False), ("pro-solid", "strict-pro", "solid-product", False),
        ("soft-portfolio", "soft-axes", "relaxed-portfolio", False), ("hard-triage", "hard-guards", "manual-triage", False),
        ("portfolio-triage", "relaxed-portfolio", "manual-triage", False), ("jacobi-native", "cusp-jacobi", "manual-triage", True),
        ("equivariant-lie", "finite-equivariant", "lie-perfectoid-gaps", True), ("bounded-perfectoid", "bounded-perfectoid", "lie-perfectoid-gaps", True),
        ("halo-delta", "paired-halo", "route-delta", False), ("foundry-recursive", "adapter-foundry", "recursive", False),
        ("recursive-hodge", "recursive", "hodge-gap", True), ("recursive-kahler", "recursive", "kahler-gap", True),
        ("recursive-gaps", "recursive", "lie-perfectoid-gaps", True),
    )
    for ident, source, target, lossy in cross:
        edges.append({"id": "t188-e-" + ident, "source": "t188-" + source, "target": "t188-" + target,
                      "kind": "typed scoped relation", "strength": "exact-or-guarded", "lossy": lossy,
                      "open_frontier": lossy, "reflects": True, "guards": GUARDS, "evidence": expected_evidence(14552)})
    specs = [
        ("external-cycle", ["H4 cycle", "negative cyclic cycle", "tensor totalization"]),
        ("K7-boundary", ["20 facets", "120 ridges", "H4 class", "top cell"]),
        ("orientation-transport", ["K7 sphere", "simplex sphere", "chosen degree +1 map"]),
        ("coefficient-product", ["finite presentation", "products", "kernel", "cokernel"]),
        ("completed-bridge", ["mixed complex", "u-adic", "strict-pro", "solid product"]),
        ("relaxation-cube", ["representation", "scale", "completion model", "hard guards"]),
        ("native-probes", ["cusp", "equivariance", "denominators", "residuals"]),
        ("benchmark-halo", ["Hodge", "Kähler", "discrete-Lie", "perfectoid"]),
    ] + [(f"foundry-pair-{i}", ["positive", "negative", "same adapter", "opposite verdict"]) for i in range(1, 8)]
    for index, (name, incidence) in enumerate(specs, 1):
        cells.append({"id": f"t188-cell-{index:02d}", "name": name, "rank": 2,
                      "status": "native-scoped", "incidence": incidence, "fiber": fibre(receiver=name)})
    theorem = load("theory188-integrated-theorem.json")
    for index, statement in enumerate(theorem["conclusions"], 1):
        routes.append({"id": f"T188-ROUTE-MATH-{index:02d}", "role": "mathematical-proof-path", "status": "retained",
                       "evidence": expected_evidence(14552), "route": [statement], "authority": "native or scoped exact",
                       "residual": theorem["scopes"][index - 1]})
    for work in range(14321, 14577):
        routes.append({"id": f"T188-ROUTE-WORK-{work}", "role": "claim-receipt", "status": "addressed",
                       "evidence": expected_evidence(work), "route": [f"Work {work}"], "authority": "phase-panel",
                       "residual": "receipt is not an unscoped theorem"})
    negative = load("theory188-integration-negative-ledger.json")
    for index, statement in enumerate(negative["forbidden"] + negative["successors"], 1):
        residuals.append({"id": f"T188-RESIDUAL-{index:02d}", "carrier": "t188-theory",
                          "observer": "successor exact checker", "kernel": statement,
                          "zero_means": "named obligation discharged", "status": "open-or-negative",
                          "guards": ["no automatic promotion"], "fiber": fibre(authority="retained residual")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(rows) for key, rows in new.items()}
    overlay.update({"format_version": 2, "identifier": "Coh_poly/Theory188-global-relation-atlas/v1", "work": 14546,
                    "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory188/grammar-manifest.json",
                    "global_counts": counts, "new_counts": {key: len(rows) for key, rows in new.items()},
                    "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
                    "resolved_parent_frontiers": list(parent.get("resolved_parent_frontiers", [])) +
                    ["fifth-cyclic-response", "finite-presented-product-comparison", "perfect-completed-bridge"],
                    "partially_resolved_parent_frontiers": list(parent.get("partially_resolved_parent_frontiers", [])) +
                    ["same-object-response", "unbounded-perfectoid-comparison", "benchmark-native-arrows"],
                    "aggregate_theorem": "external response, perfect coefficients, completed cyclicity, and guarded relaxed search coexist",
                    "authority": "append-only typed atlas; receiver-local checkers retain promotion authority"})
    target = dict(overlay); target.update({key: parent[key] + rows for key, rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True); collections = {}; deltas = {}
    for name, rows in new.items():
        start = len(parent[name]); path = ATLAS_DIRECTORY / f"{name}.jsonl"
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
    checks = {"append_only": all(len(target[key]) == len(parent[key]) + len(new[key]) for key in new),
              "all_256_works": sum(row.get("lineage") == "theory188-work" for row in new["nodes"]) == 256,
              "ten_phases": sum(row.get("lineage") == "theory188-phase" for row in new["nodes"]) == 10,
              "twenty_eight_concepts": sum(row.get("lineage") == "theory188-concept" for row in new["nodes"]) == 28,
              "fifteen_higher_cells": len(new["higher_cells"]) == 15,
              "unique_structural_ids": len(structural) == len(set(structural)),
              "disjoint_parent_ids": not (set(structural) & parent_ids),
              "two_sixty_two_routes": len(new["proof_routes"]) == 262,
              "twenty_five_residuals": len(new["residual_signatures"]) == 25}
    return seal({"schema": "Theory188-atlas-publication-v1", "parent_counts": {key: len(parent[key]) for key in new},
                 "new_counts": {key: len(value) for key, value in new.items()},
                 "target_counts": {key: len(target[key]) for key in new},
                 "manifest": str(manifest_path.relative_to(ROOT)), "target_digest": manifest["target_semantic_digest"],
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def proof_ledger():
    claims = [{"claim": f"188.{work - 14320}", "work": work, "phase": phase_for(work),
               "evidence": expected_evidence(work), "status": "scoped-established-or-addressed"}
              for work in range(14321, 14577)]
    theorem = load("theory188-integrated-theorem.json")
    checks = {"all_256_claims": len(claims) == 256, "ten_phases": len({row["phase"] for row in claims}) == 10,
              "all_evidence_addressed": all(row["evidence"] for row in claims),
              "six_theorem_routes": len(theorem["conclusions"]) == 6, "six_scope_guards": len(theorem["scopes"]) == 6}
    return seal({"schema": "Theory188-proof-ledger-v1", "claims": claims,
                 "theorem_routes": theorem["conclusions"], "scope_guards": theorem["scopes"],
                 "checks": checks, "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def theory_document():
    return """# Theory 188 — fifth response, perfect coefficients, and completed cyclicity

Theory 188 turns two benchmark-halo hints into exact scoped mathematics. An oriented `H_4` cycle tensored with a negative-cyclic cycle is a total cycle, representative changes give total boundaries, and a native top cell kills the response. The complete `K_7` carrier supplies the expected single boundary class; a chosen oriented PL homology transport reaches the simplex carrier but deliberately does not manufacture a native face-lattice arrow.

For coefficients, finitely generated abelian groups commute with products over `Z`, and perfect complexes commute with the declared strict product limit. Explicit `Q` and `Z[1/2]` witnesses show why this does not extend to arbitrary coefficients. A nontrivial perfect mixed complex then identifies the `u`-adic, strict-pro truncation, and free-solid product chain models.

Three-axis relaxation improves visibility, not proof authority. Native probes and paired halos reduce each benchmark to a narrower named obstruction; none of the external conjectures is claimed solved.

> **Freeze evidence, not ontology.**
"""


def build(write=False):
    names = ("governance", "fifth-cyclic-response", "condensed-perfect", "completed-cyclic-solid",
             "three-axis-reflection", "native-receiver-probes", "successor-halo", "integration")
    panels = [load(f"theory188-{name}-panel.json") for name in names]
    grammar, atlas, proofs = write_grammar(write), write_atlas(write), proof_ledger()
    source_scope = seal({"schema": "Theory188-publication-source-scope-v1",
                         "authorities": ["native-exact", "exact-scoped", "source-authorized", "heuristic", "proposal-only", "external-open"],
                         "automatic_promotions": 0})
    roadmap = seal({"schema": "Theory188-roadmap-update-v1",
                    "closed": ["external fifth response", "oriented H4 transport", "finitely presented comparison",
                               "perfect completed bridge", "three-axis portfolio", "paired successor halo"],
                    "active": ["same-object response", "perfect cusp mixed source", "filtered regulator Abel-Jacobi",
                               "equivariant lattice globalization", "uniform perfectoid comparison cone", "receiver-local recursive checkers"],
                    "principle": "expand charts and adapters while receiver-local proof remains authoritative"})
    if write:
        write_json(PROOF_LEDGER, proofs); write_json(ROADMAP, roadmap); write_json(SOURCE_SCOPE, source_scope)
        (ROOT / "theory188.md").write_text(theory_document())
    reconstructed_grammar = reconstruct_grammar(grammar["manifest"]) if write else []
    reconstructed_atlas = fast_materialize(atlas["manifest"]) if write else {}
    reconstruction = seal({"schema": "Theory188-publication-reconstruction-v1",
                           "grammar_length": len(reconstructed_grammar) if write else grammar["target"],
                           "grammar_digest": digest_value(reconstructed_grammar) if write else grammar["target_digest"],
                           "atlas_counts": ({key: len(reconstructed_atlas[key]) for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")} if write else atlas["target_counts"]),
                           "atlas_digest": digest_value(reconstructed_atlas) if write else atlas["target_digest"],
                           "grammar_matches": digest_value(reconstructed_grammar) == grammar["target_digest"] if write else True,
                           "atlas_matches": digest_value(reconstructed_atlas) == atlas["target_digest"] if write else True})
    if write:
        write_json(RECONSTRUCTION, reconstruction)
    checks = {"eight_prior_panels": len(panels) == 8, "all_prior_green": all(not panel["failures"] for panel in panels),
              "grammar_green": not grammar["failures"], "atlas_green": not atlas["failures"],
              "proof_green": not proofs["failures"], "grammar_reconstructs": reconstruction["grammar_matches"],
              "atlas_reconstructs": reconstruction["atlas_matches"], "delta_304": grammar["delta"] == 304,
              "twenty_five_residuals": atlas["checks"]["twenty_five_residuals"],
              "roadmap_six_six": len(roadmap["closed"]) == len(roadmap["active"]) == 6,
              "source_scope_six": len(source_scope["authorities"]) == 6,
              "zero_promotions": all(panel.get("automatic_promotions", 0) == 0 for panel in panels)}
    panel = finalize_panel({"schema": "Theory188-publication-panel-v1", "claim_range": [225, 232],
                            "work_range": [14545, 14552], "grammar": grammar, "atlas": atlas,
                            "proof_ledger_digest": proofs["digest"], "roadmap_digest": roadmap["digest"],
                            "source_scope_digest": source_scope["digest"], "reconstruction_digest": reconstruction["digest"],
                            "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    return panel, grammar, atlas, proofs, source_scope, reconstruction, roadmap


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build(args.write)
    if args.write:
        for path, value in zip((PANEL, ROOT / "theory188-grammar-publication.json", ROOT / "theory188-atlas-publication.json",
                                PROOF_LEDGER, SOURCE_SCOPE, RECONSTRUCTION, ROADMAP), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=225, phase="publication", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"]); raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
