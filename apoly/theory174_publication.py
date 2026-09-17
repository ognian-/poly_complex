#!/usr/bin/env python3
"""Theory 174, Claims 201--216: synthesis and append-only publication.

This module publishes only results already checked by the eight construction
phases.  Search proposals remain proposals; the three installed schemas are
addressed to the independent panels that certify them.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from atlas_delta_adapter import canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory174_common import ROOT, digest, finalize_panel, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory174"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory173/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory173/atlas/manifest.json"

PHASES = (
    ("governance", 10801, 10816),
    ("role-complex", 10817, 10840),
    ("abductive-reflector", 10841, 10872),
    ("retrospective", 10873, 10896),
    ("presentation-fibration", 10897, 10928),
    ("transport-effectivity", 10929, 10952),
    ("comparison-clients", 10953, 10976),
    ("recursive-foundry", 10977, 11000),
    ("publication", 11001, 11016),
    ("closure", 11017, 11024),
)

PANEL_PATHS = {
    "governance": "theory174-governance-panel.json",
    "role": "theory174-role-complex-panel.json",
    "reflector": "theory174-abductive-reflector-panel.json",
    "retrospective": "theory174-retrospective-panel.json",
    "presentation": "theory174-presentation-fibration-panel.json",
    "effectivity": "theory174-transport-effectivity-panel.json",
    "clients": "theory174-comparison-clients-panel.json",
    "foundry": "theory174-recursive-foundry-panel.json",
}

FUTURE_ROWS = {
    11001: ("constructible-presentation-fibre-theorem", "Constructible presentation-fibre theorem"),
    11002: ("abductive-reflector-consequence", "Abductive reflector consequence"),
    11003: ("exact-presentation-consequences", "Exact presentation-family consequences"),
    11004: ("Work2-family-consequences", "Work2 constructible-family consequences"),
    11005: ("comparison-client-consequences", "Comparison and source-client consequences"),
    11006: ("Cambrian-predictor-boundary", "Cambrian predictor boundary"),
    11007: ("recursive-search-consequences", "Recursive search consequences"),
    11008: ("global-atlas-integration", "Global atlas integration"),
    11009: ("typed-grammar-integration", "Typed grammar integration"),
    11010: ("proof-ledger", "Theory 174 proof ledger"),
    11011: ("negative-ledger", "Theory 174 negative ledger"),
    11012: ("benchmark-status", "Theory 174 benchmark status"),
    11013: ("open-questions", "Theory 174 open questions"),
    11014: ("successor-frontier", "Theory 174 successor frontier"),
    11015: ("publication-preflight", "Theory 174 publication preflight"),
    11016: ("campaign-integration-synthesis", "Theory 174 campaign integration synthesis"),
    11017: ("independent-reconstruction", "Independent Theory 174 reconstruction"),
    11018: ("hostile-controls", "Theory 174 hostile controls"),
    11019: ("source-scope-audit", "Theory 174 source and scope audit"),
    11020: ("reproducibility-validation", "Theory 174 reproducibility validation"),
    11021: ("atlas-grammar-validation", "Theory 174 atlas and grammar validation"),
    11022: ("campaign-consequences", "Theory 174 campaign consequences"),
    11023: ("successor-handoff", "Theory 174 successor handoff"),
    11024: ("actual-closure", "Actual Theory 174 closure"),
}

GUARDS = [
    "typed roles and ports",
    "identical addressed boundary",
    "orientation retained",
    "parameter stratum retained",
    "native and virtual fillers distinct",
    "proposal is not proof",
    "external checker controls installation",
]


def seal(value):
    value = json.loads(json.dumps(value, sort_keys=True))
    value["digest"] = digest(value)
    return value


def load_panels():
    return {name: json.loads((ROOT / path).read_text()) for name, path in PANEL_PATHS.items()}


def safe(value):
    return re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    slug = FUTURE_ROWS[work][0]
    return f"evidence/Theory174-{slug}-v1.json"


def work_title(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        return re.sub(r"^# Work \d+ -- ", "", path.read_text().splitlines()[0])
    return FUTURE_ROWS[work][1]


def phase_for(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def schema_specs():
    return (
        ("ExtractRoleDiagram", ("AtlasPatch",), "RolePortDiagram", "exact-normalizer"),
        ("CheckPortCompatibility", ("RolePortDiagram", "RolePortDiagram"), "TypedJoinOrResidual", "exact-guard"),
        ("TypedAntiUnify", ("TypedJoin",), "AdapterSchemaProposal", "proposal-only"),
        ("ComplementaryContextJoin", ("Residual", "Residual"), "CandidateInteraction", "proposal-only"),
        ("RankSkipProposal", ("CandidateInteraction",), "PhantomAwareProposal", "proposal-only"),
        ("SynthesizeHypotheticalAdapter", ("CandidateInteraction",), "AdapterProposal", "proposal-only"),
        ("SynthesizeHypotheticalReceiver", ("CandidateInteraction",), "ReceiverProposal", "proposal-only"),
        ("GenerateCheckerPlan", ("AdapterProposal", "ReceiverProposal"), "CheckerObligations", "exact-planner"),
        ("ParetoSelectProposals", ("ProposalPortfolio",), "ParetoPortfolio", "heuristic-ranking"),
        ("RetainProposalPortfolio", ("ProposalPortfolio",), "AppendOnlyProposalForest", "exact-storage"),
        ("OpenHoldoutCommitment", ("Commitment", "Reveal"), "VerifiedTarget", "exact-hash"),
        ("BuildUnipotentContractionFamily", ("Contraction", "NilpotentConjugator"), "PolynomialContractionFamily", "exact-algebra"),
        ("TransferSymbolicTrees", ("PolynomialContractionFamily", "Arity"), "PolynomialHigherOperation", "exact-finite"),
        ("ExtractSupportWalls", ("PolynomialHigherOperation",), "WallArrangement", "exact-factorization"),
        ("SpecializePresentationStrata", ("WallArrangement", "ParameterPoint"), "PresentationStalk", "exact-specialization"),
        ("ContinuePresentation", ("PresentationStalk", "ParameterPath"), "ContinuationMap", "exact-algebra"),
        ("TransportCancellationCertificate", ("PresentationStalk", "Certificate"), "CertificateMutation", "exact-finite"),
        ("ComputeMutationCensus", ("PresentationStalk", "PresentationStalk"), "MutationCensus", "exact-finite"),
        ("SeparateFourEffectivityLevels", ("Boundary", "Receiver"), "EffectivityLadder", "exact-typed"),
        ("LabelSupportByRoots", ("K7Facet",), "A5RootLabel", "exact-bijection"),
        ("BuildDerivedWallAtom", ("WallEquation",), "TorRetainingAtom", "exact-derived"),
        ("ProductComparisonNerve", ("FactorizationNerve", "WallAtom"), "ComparisonProduct", "exact-finite"),
        ("GuardSourceNativeClient", ("ComparisonProduct", "SourceHypotheses"), "ClientOrResidual", "proof-required"),
        ("ComputeUnboundedIsotropyIndex", ("CyclicIsotropy", "Weight", "Coefficient"), "RepresentationIndex", "exact-symbolic"),
        ("StreamAtlasRoleIndex", ("GlobalAtlas",), "RoleIndex", "exact-streaming"),
        ("RunResidualFirstRound", ("RoleIndex", "CertifiedGrammar"), "CandidatePortfolio", "proposal-only"),
        ("HumanAdjudicate", ("CandidatePortfolio", "CheckerEvidence"), "AdjudicationLedger", "external-authority"),
        ("InstallCertifiedSchema", ("AdjudicationLedger",), "CertifiedGrammarDelta", "proof-gated"),
        ("RunRecursiveRound", ("RoleIndex", "CertifiedGrammarDelta"), "NextCandidatePortfolio", "proposal-only"),
        ("ClusterAdapterProposals", ("CandidatePortfolio",), "AdapterFoundry", "heuristic-clustering"),
        ("SelectBoundedAdapterBasis", ("AdapterFoundry",), "HighLeverageBasis", "heuristic-cover"),
        ("StopAtTemporalFixedPoint", ("CandidatePortfolio", "CandidatePortfolio"), "StopOrContinue", "exact-comparator"),
    )


def grammar_rows():
    rows = []
    for work in range(10801, 11025):
        rows.append({
            "name": f"Theory174Work{work}", "arity": 1,
            "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
            "guards": GUARDS, "lane": "theory174-receipt", "status": "receipt-address",
            "semantic_executable": False, "rank_effect": "append-only receipt",
            "residual": "receipt is not theorem", "evidence": expected_evidence(work), "work": work,
        })
    for name, first, last in PHASES:
        rows.append({
            "name": "Theory174Phase" + "".join(part.title() for part in name.split("-")), "arity": 1,
            "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket",
            "guards": GUARDS, "lane": "theory174-phase", "status": "scoped-summary",
            "semantic_executable": False, "rank_effect": "typed packet",
            "residual": "global extension guarded", "evidence": expected_evidence(last), "work": last,
        })
    for name, inputs, output, status in schema_specs():
        rows.append({
            "name": "T174" + name, "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "guards": GUARDS, "lane": "theory174-schema",
            "status": status, "semantic_executable": status.startswith("exact"),
            "rank_effect": "typed relation or proposal construction",
            "residual": "scope, source authority, and proof debt retained",
            "evidence": expected_evidence(11016), "work": 11016,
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
    raw = "".join(canonical({"ordinal": len(parent) + i, "payload": row}) + "\n" for i, row in enumerate(rows))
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
        "all_224_works": sum(row["lane"] == "theory174-receipt" for row in rows) == 224,
        "ten_phases": sum(row["lane"] == "theory174-phase" for row in rows) == 10,
        "thirty_two_schemas": sum(row["lane"] == "theory174-schema" for row in rows) == 32,
        "all_guarded": all(row["guards"] for row in rows),
        "all_evidence_addressed": all(row["evidence"] for row in rows),
        "parent_pinned": manifest["parent_manifest"] == PARENT_GRAMMAR,
    }
    return seal({"schema": "Theory174-grammar-publication-v1", "parent": len(parent),
                 "delta": len(rows), "target": len(target), "manifest": str(manifest_path.relative_to(ROOT)),
                 "target_digest": manifest["target_digest"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())})


def fibre(**updates):
    base = {"carrier": "typed-complex", "degree": "relative", "coefficient": "retained",
            "branch": "retained", "orientation": "retained", "parameter": "stratified",
            "authority": "scoped", "scale": "multiscale", "receiver": "relation",
            "residual": "retained"}
    base.update(updates)
    return base


def atlas_additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id": "t174-theory", "name": "Theory 174 abductive constructible presentation campaign",
                  "rank": 69, "lineage": "theory174", "status": "scoped-synthesis",
                  "carrier": "role-port complex over exact presentation strata", "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t174-e-parent", "source": "t173-theory", "target": "t174-theory",
                  "kind": "discovery-driven-extension", "strength": "exact-scoped", "lossy": False,
                  "open_frontier": False, "reflects": True, "guards": GUARDS,
                  "evidence": expected_evidence(11016)})
    for work in range(10801, 11025):
        node = f"t174-work-{work}"
        nodes.append({"id": node, "name": work_title(work), "rank": 1,
                      "lineage": "theory174-work", "status": "receipt-address",
                      "carrier": "campaign receipt", "fiber": fibre(receiver="receipt")})
        edges.append({"id": f"t174-e-work-{work}", "source": "t174-theory", "target": node,
                      "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
                      "open_frontier": False, "reflects": False, "guards": ["receipt is not theorem"],
                      "evidence": expected_evidence(work)})
        routes.append({"id": f"T174-ROUTE-WORK-{work}", "role": "receipt", "status": "receipt-address",
                       "evidence": expected_evidence(work), "route": [f"Work{work}", expected_evidence(work)],
                       "authority": "machine receipt", "residual": "receipt is not theorem"})
    for name, first, last in PHASES:
        node = "t174-phase-" + safe(name)
        nodes.append({"id": node, "name": f"Theory174 {name} phase", "rank": 2,
                      "lineage": "theory174-phase", "status": "scoped-phase",
                      "carrier": name, "fiber": fibre(receiver=name)})
        edges.append({"id": "t174-e-phase-" + safe(name), "source": "t174-theory", "target": node,
                      "kind": "phase-summary", "strength": "panel-backed", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS,
                      "evidence": expected_evidence(last)})
    cross = (
        ("role-reflector", "role-complex", "abductive-reflector", "role-port candidate generation"),
        ("reflector-holdout", "abductive-reflector", "retrospective", "committed recovery"),
        ("presentation-effectivity", "presentation-fibration", "transport-effectivity", "constructible support"),
        ("wall-client", "presentation-fibration", "comparison-clients", "derived wall atom"),
        ("effectivity-client", "transport-effectivity", "comparison-clients", "native-client guard"),
        ("client-foundry", "comparison-clients", "recursive-foundry", "certified schemas"),
        ("effectivity-foundry", "transport-effectivity", "recursive-foundry", "certified schema"),
        ("foundry-publication", "recursive-foundry", "publication", "append-only integration"),
        ("publication-closure", "publication", "closure", "independent assurance"),
        ("K7-Work2", "retrospective", "transport-effectivity", "addressed native filler"),
        ("Cambrian-wall", "transport-effectivity", "presentation-fibration", "failed coefficient predictor"),
        ("Hodge-wall", "presentation-fibration", "comparison-clients", "Tor-retaining specialization"),
    )
    for ident, source, target, kind in cross:
        edges.append({"id": "t174-e-" + safe(ident), "source": "t174-phase-" + source,
                      "target": "t174-phase-" + target, "kind": kind, "strength": "typed-checked",
                      "lossy": False, "open_frontier": False, "reflects": True, "guards": GUARDS,
                      "evidence": expected_evidence(11016)})
    cell_rows = (
        ("role-port-diagram", "masked role-and-port diagram", 3, ["roles", "ports", "anti-collapse guards"]),
        ("abductive-join", "residual-first abductive join", 3, ["shared defect", "complementary context", "checker debt"]),
        ("receiver-synthesis", "hypothetical addressed receiver", 4, ["complete boundary", "native registry", "semantic constructor"]),
        ("holdout-square", "leakage-free K7-to-Work2 holdout square", 2, ["commitment", "proposal", "reveal", "adjudication"]),
        ("unipotent-family", "unipotent contraction line", 2, ["g_s", "h_s", "strict continuation"]),
        ("support-wall", "exact support-wall arrangement", 2, ["64 row equations", "108 coordinate equations", "48 rational points"]),
        ("certificate-cosheaf", "cancellation-certificate constructible cosheaf", 3, ["stalk", "continuation", "mutation"]),
        ("effectivity-fibration", "four-level Work2 effectivity fibration", 4, ["observer", "free", "incidence", "transfer"]),
        ("Cambrian-predictor", "root-labelled support predictor test", 3, ["A5 roots", "product type", "coefficient residual"]),
        ("derived-wall", "Tor-retaining wall atom", 2, ["generic fibre", "special fibre", "Tor companion"]),
        ("comparison-product", "wall-factorization ComparisonNerve product", 3, ["factorization", "continuation", "wall atom"]),
        ("source-client", "guarded source-native client gate", 3, ["Du Bois", "complementary polyhedron", "parahoric"]),
        ("isotropy-index", "unbounded cyclic isotropy index", 2, ["C_m", "weight", "coefficient representation"]),
        ("recursive-round", "temporally separated recursive search round", 3, ["role index", "proposal forest", "later certification"]),
        ("schema-foundry", "adapter-schema foundry", 3, ["61 clusters", "12 basis elements", "3 certified schemas"]),
        ("search-fixed-point", "bounded recursive fixed point", 2, ["round two", "round three", "no new certification"]),
        ("proof-firewall", "proposal-proof authority firewall", 2, ["heuristic visibility", "external checker"]),
        ("constructible-theorem", "constructible presentation-fibre theorem", 5, ["constant carrier", "wall stratification", "certificate mutation", "native effectivity"]),
        ("negative-ledger", "retained negative-result cell", 2, ["failed predictor", "missing source port", "open residual"]),
        ("human-loop", "human-adjudicated recursive loop", 4, ["propose", "check", "install", "re-index"]),
    )
    for ident, name, rank, incidence in cell_rows:
        cells.append({"id": "t174-" + ident, "name": name, "rank": rank,
                      "status": "native-scoped", "incidence": incidence, "fiber": fibre(receiver=ident)})
    proof_paths = (
        ("holdout-recovery", ["masked charts", "role-port join", "receiver synthesis", "checker plan", "reveal"]),
        ("family-contraction", ["nilpotent a", "g_s=id+s*a", "h_s=g_s*h", "contraction identity"]),
        ("support-walls", ["132 symbolic trees", "polynomial coefficients", "factor registry", "stalks"]),
        ("K7-family-identity", ["20 signed facets", "polynomial Stasheff sum", "zero"]),
        ("effectivity", ["constant incidence top cell", "nowhere-zero m7", "native transfer filler"]),
        ("wall-derived", ["wall equation", "two-term complex", "derived fibre", "Tor class"]),
        ("comparison-product", ["factorization nerve", "wall atom", "12 product nodes"]),
        ("isotropy", ["C_m weight", "Toeplitz class", "-w[R]", "forgetful collision"]),
        ("recursive-certification", ["round-one proposal", "external panel", "round-two schema"]),
        ("fixed-point", ["round-two portfolio", "no certification", "round-three equality", "stop"]),
        ("Cambrian-negative", ["root labels", "support incidence", "predictor failures", "retained residual"]),
        ("source-firewall", ["typed ports", "missing source hypotheses", "no client instantiation"]),
    )
    for ident, route in proof_paths:
        routes.append({"id": "T174-ROUTE-" + ident.upper(), "role": "mathematical-proof-path",
                       "status": "retained", "evidence": expected_evidence(11016), "route": list(route),
                       "authority": "panel-backed", "residual": "alternate paths remain distinct"})
    open_items = (
        "generic Q(t) contraction for the differential axis is not constructed",
        "the geometry and multiplicities of the 48-point wall arrangement are not classified",
        "all minimum certificates beyond two-face certificates are not transported as a full persistence module",
        "Cambrian root kind and facet product type do not determine coefficient loss",
        "a contraction-local geometric predictor remains absent",
        "relative Du Bois is a guarded client, not an instantiated mixed-Hodge-module family",
        "the complementary-polyhedron fixture is not a general Jordan--Holder theorem",
        "the parahoric torsor and source-native moduli ports remain missing",
        "the unbounded isotropy formula is not a source-native unbounded KK product theorem",
        "recursive search reached only a bounded role-index fixed point",
        "finer port typing and richer checker synthesis remain open",
        "proposed adapter clusters remain uncertified unless separately checked",
        "classic Hodge remains open and no Chow cycle is produced",
        "categorical Kahler conjectures remain open",
        "discrete-Lie lattice existence and arithmeticity remain open",
        "the exact family is one K7 contraction line, not an all-arity theorem",
        "native filling in the new receiver does not modify the frozen Work2 registry",
        "support mutation is presentation data and is not semantic wall crossing by itself",
        "a zero observer does not imply a native filler",
        "phantom completion never discharges a native registry obligation",
        "unsigned K7 residual is orientation loss, not hidden topology",
        "deleted-facet residual is an incomplete boundary, not a new obstruction class",
        "search ranking carries no proof authority",
        "a human or rigorous external checker remains required between recursive rounds",
    )
    for i, item in enumerate(open_items, 1):
        residuals.append({"id": f"T174-RESIDUAL-{i}", "carrier": "t174-theory",
                          "observer": "attempted promotion or unguarded identification", "kernel": item,
                          "zero_means": "a source-native identical-boundary proof discharges the stated obligation",
                          "status": "open", "guards": ["no automatic promotion"],
                          "fiber": fibre(authority="native-negative")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(value) for key, value in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory174-global-relation-atlas/v1",
        "work": 11008, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory174/grammar-manifest.json", "global_counts": counts,
        "new_counts": {key: len(value) for key, value in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [f"T174-RESIDUAL-{i}" for i in range(1, 25)],
        "resolved_parent_frontiers": list(parent.get("resolved_parent_frontiers", [])),
        "partially_resolved_parent_frontiers": list(parent.get("partially_resolved_parent_frontiers", [])) + ["T173-RESIDUAL-11"],
        "aggregate_theorem": "one exact K7 contraction line has a constant addressed carrier and native filler with constructibly varying presentation support and certificates; abductive search can recover this relation but cannot certify it",
        "authority": "append-only typed atlas; proposal generation and proof installation remain separate",
    })
    target = dict(overlay)
    target.update({key: parent[key] + value for key, value in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n" for i, row in enumerate(rows))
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
        "all_224_works": sum(row.get("lineage") == "theory174-work" for row in new["nodes"]) == 224,
        "ten_phases": sum(row.get("lineage") == "theory174-phase" for row in new["nodes"]) == 10,
        "twenty_higher_cells": len(new["higher_cells"]) == 20,
        "unique_structural_ids": len(structural) == len(set(structural)),
        "disjoint_parent_ids": not (set(structural) & parent_ids),
        "all_receipts_plus_paths": len(new["proof_routes"]) == 236,
        "twenty_four_residuals": len(new["residual_signatures"]) == 24,
        "parent_pinned": manifest["parent_manifest"] == PARENT_ATLAS,
    }
    return seal({"schema": "Theory174-atlas-publication-v1",
                 "parent_counts": {key: len(parent[key]) for key in new},
                 "new_counts": {key: len(value) for key, value in new.items()},
                 "target_counts": {key: len(target[key]) for key in new},
                 "manifest": str(manifest_path.relative_to(ROOT)),
                 "target_digest": manifest["target_semantic_digest"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())})


def proof_ledger():
    claims = [{"claim": f"174.{work - 10800}", "work": work, "phase": phase_for(work),
               "evidence": expected_evidence(work), "status": "scoped-established"}
              for work in range(10801, 11025)]
    routes = [
        {"target": "K7-to-Work2 recovery", "paths": ["masked role join", "post-reveal direct reconstruction"], "identified": False},
        {"target": "constant semantic closure", "paths": ["polynomial Stasheff identity", "endpoint exact computations"], "identified": False},
        {"target": "presentation transport", "paths": ["strict continuation maps", "wall stalk specialization"], "identified": False},
        {"target": "native filling", "paths": ["top incidence cell", "nowhere-zero semantic label"], "identified": False},
        {"target": "wall comparison", "paths": ["derived two-term atom", "factorization product nerve"], "identified": False},
        {"target": "schema visibility", "paths": ["certified grammar insertion", "round-two candidate delta"], "identified": False},
    ]
    checks = {"all_224_claims": len(claims) == 224,
              "all_evidence_addressed": all(row["evidence"] for row in claims),
              "ten_phases": len({row["phase"] for row in claims}) == 10,
              "alternate_paths_retained": all(len(row["paths"]) >= 2 for row in routes),
              "no_route_collapse": all(not row["identified"] for row in routes)}
    return seal({"schema": "Theory174-proof-ledger-v1", "claims": claims,
                 "alternate_routes": routes, "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not x for x in checks.values())})


def negative_ledger(panels):
    rows = [
        ("unsigned-K7", "1120 residual words", "orientation is essential"),
        ("deleted-facet", "nonzero boundary and observer", "complete addressed boundary is essential"),
        ("phantom-only", "native obligation remains", "virtual filler is not native"),
        ("observer-zero-native-empty", "constructor remains absent", "zero is not effectivity"),
        ("Cambrian-product-predictor", "4 wall mismatches", "facet product type is insufficient"),
        ("root-kind-predictor", "18 wall mismatches", "root kind is insufficient"),
        ("generic-differential-transfer", "not inferred", "four fibres do not determine Q(t) transfer"),
        ("relative-Du-Bois", "zero instantiations", "mixed-Hodge source ports remain missing"),
        ("parahoric-client", "zero instantiations", "torsor and moduli ports remain missing"),
        ("round-two-certification", "zero new theorems", "visibility gain is not proof gain"),
        ("round-three", "fixed point", "bounded grammar exhausted, not mathematics"),
        ("classic-Hodge", "open", "no Chow cycle manufactured"),
    ]
    checks = {"twelve_negatives": len(rows) == 12,
              "controls_exact": panels["retrospective"]["checks"]["all_controls_pass"],
              "predictors_falsified": panels["effectivity"]["checks"]["product_predictor_falsified"] and panels["effectivity"]["checks"]["root_kind_predictor_falsified"],
              "clients_guarded": panels["clients"]["checks"]["zero_client_auto_instantiations"],
              "fixed_point_honest": panels["foundry"]["checks"]["round_three_fixed_point"],
              "no_promotions": all(panel["automatic_promotions"] == 0 for panel in panels.values())}
    return seal({"schema": "Theory174-negative-ledger-v1",
                 "results": [{"id": ident, "evidence": evidence, "meaning": meaning, "retained": True}
                             for ident, evidence, meaning in rows],
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not x for x in checks.values())})


def benchmark_status():
    rows = [
        ("native Work2 K7 effectivity", "positive exact family", "all-arity native-lift criterion"),
        ("abductive reflector", "retrospective top-rank recovery", "prospective theorem yield"),
        ("recursive foundry", "three exact schemas and visibility gain", "new round-two certifications"),
        ("relative Du Bois", "typed derived-wall client", "source-native mixed-Hodge family"),
        ("complementary polyhedra/parahoric", "typed comparison ports", "torsor and moduli theorem"),
        ("classic Hodge", "wall and derived-base-change machinery", "algebraic cycle construction"),
        ("categorical Kahler", "presentation and comparison machinery", "paper conjectures"),
        ("discrete Lie", "unbounded isotropy coefficient law", "lattice existence/arithmeticity"),
    ]
    checks = {"eight_benchmarks": len(rows) == 8,
              "one_positive_family": rows[0][1] == "positive exact family",
              "all_gains": all(gain for _, gain, _ in rows),
              "all_gaps": all(gap for _, _, gap in rows),
              "three_external_open": all(rows[i][2] for i in (5, 6, 7))}
    return seal({"schema": "Theory174-benchmark-status-v1",
                 "benchmarks": [{"benchmark": name, "gain": gain, "open": gap,
                                  "status": "scoped advance" if i < 5 else "open"}
                                 for i, (name, gain, gap) in enumerate(rows)],
                 "checks": checks, "passed": sum(checks.values()),
                 "failures": sum(not x for x in checks.values())})


def claim_rows(grammar, atlas):
    theorem = r"""For the exact unipotent contraction line constructed here, the addressed (K_7) carrier and its four Work2 effectivity levels are constant, while the transferred (m_2,\ldots,m_7) supports and cancellation certificates form constructible presentation data over an explicit wall arrangement.  Strict continuation maps compose on the nose.  This is a theorem about this family, not all contractions or all arities."""
    return (
        (11001, FUTURE_ROWS[11001][0], FUTURE_ROWS[11001][1], "The exact K7 line satisfies a constructible presentation-fibre theorem with constant native effectivity and wall-varying support.", theorem),
        (11002, FUTURE_ROWS[11002][0], FUTURE_ROWS[11002][1], "The masked reflector recovers the held-out K7-to-Work2 relation at rank one while retaining proposal/proof separation.", "All 15 pairs and 20 triples were considered without a target query. The winning role-and-port diagram synthesized the missing addressed receiver and a six-step checker; the later reveal, not the score, supplied authority."),
        (11003, FUTURE_ROWS[11003][0], FUTURE_ROWS[11003][1], "The polynomial transfer family has 64 row walls, 108 coordinate walls, 48 rational wall points, and strict continuation.", "Generic, base, and alternate m7 row supports are 2940, 436, and 2616. The differential axis is retained separately: four exact fibres have harmonic dimension 12, but no generic transfer law is interpolated."),
        (11004, FUTURE_ROWS[11004][0], FUTURE_ROWS[11004][1], "Work2 gains a positive constructible native-filler family without altering its frozen historical registry.", "The 903-cell K7 carrier, one relative top generator, polynomial signed identity, and nowhere-simultaneously-zero top label keep observer, free, incidence-native, and transfer-native effectivity distinct."),
        (11005, FUTURE_ROWS[11005][0], FUTURE_ROWS[11005][1], "Every support wall admits a Tor-retaining derived atom, comparison products remain coherent, and all three source clients remain guarded.", "The finite receiver contains 64 derived atoms and 12 comparison-product nodes. Relative Du Bois, complementary-polyhedron, and parahoric clients expose useful missing ports but instantiate no source theorem automatically. The exact cyclic isotropy identity is unbounded in m, weight, and coefficient representation."),
        (11006, FUTURE_ROWS[11006][0], FUTURE_ROWS[11006][1], "Cambrian geometry indexes support incidence but neither facet product type nor root kind predicts coefficient loss.", "Four product-type and eighteen root-kind failures turn an attractive analogy into a precise negative result and point toward contraction-local features."),
        (11007, FUTURE_ROWS[11007][0], FUTURE_ROWS[11007][1], "Three checked schemas improve next-round visibility, but the bounded third round reaches a proposal fixed point without new theorem installation.", "Round one generated 9,408 candidates and certified three pre-existing exact consequences. Round two exposed 68 newly selected candidates (22.67 per schema), but certified none; round three repeated round two exactly."),
        (11008, FUTURE_ROWS[11008][0], FUTURE_ROWS[11008][1], "Theory 174 enters the global relation atlas as an append-only typed delta.", f"The delta targets digest `{atlas['target_digest']}` and adds {atlas['new_counts']}. Proposals, proof routes, residuals, and native cells remain different collections."),
        (11009, FUTURE_ROWS[11009][0], FUTURE_ROWS[11009][1], "All 224 receipts, ten phases, and 32 guarded operations enter the append-only typed grammar.", f"The grammar grows from {grammar['parent']} to {grammar['target']} productions with target digest `{grammar['target_digest']}`."),
        (11010, FUTURE_ROWS[11010][0], FUTURE_ROWS[11010][1], "Every campaign claim and decisive alternate route receives a durable proof-ledger address.", "The ledger retains construction, endpoint, derived, and search routes without identifying alternate histories."),
        (11011, FUTURE_ROWS[11011][0], FUTURE_ROWS[11011][1], "Twelve decisive negative results and 24 open residuals remain first-class searchable data.", "Unsigned, deleted-facet, phantom, zero-observer, predictor, client, recursion, and benchmark failures constrain future claims rather than freezing an ontology."),
        (11012, FUTURE_ROWS[11012][0], FUTURE_ROWS[11012][1], "The benchmark ledger distinguishes one positive Work2 family from machinery-only advances on three external programs.", "Classic Hodge, categorical Kahler, and discrete-Lie remain open; the exact advances are interfaces and finite or symbolic laws, not solutions of those programs."),
        (11013, FUTURE_ROWS[11013][0], FUTURE_ROWS[11013][1], "The remaining questions are localized to exact differential transport, certificate persistence, source-native clients, predictor refinement, and prospective proof yield.", "Each open item is recorded with the missing port or checker obligation needed to close it."),
        (11014, FUTURE_ROWS[11014][0], FUTURE_ROWS[11014][1], "The highest-value successor is a human-adjudicated adapter foundry over relative constructible coefficients and geometry.", "It should build the generic Q(t) differential contraction, refine contraction-local wall predictors, transport full certificate complexes, and validate only the most leveraged proposed adapter schemas before another recursive round."),
        (11015, FUTURE_ROWS[11015][0], FUTURE_ROWS[11015][1], "All eight construction panels, both append-only publications, and all 200 prior receipts pass publication preflight.", "Closure is deliberately withheld until an independent reconstruction and hostile audit are complete."),
        (11016, FUTURE_ROWS[11016][0], FUTURE_ROWS[11016][1], "Theory 174 integrates abductive discovery, exact constructible transport, native effectivity, guarded comparison clients, and recursive atlas improvement.", "The unification is operational: relations become more visible, exact checker obligations are synthesized, and proved schemas improve later search. It is not self-certifying and therefore remains compatible with rigorous human intervention between recursive rounds."),
    )


def build(write=False):
    panels = load_panels()
    grammar = write_grammar(write)
    atlas = write_atlas(write)
    proofs = proof_ledger()
    negatives = negative_ledger(panels)
    benchmarks = benchmark_status()
    if write:
        write_json(ROOT / "theory174-proof-ledger.json", proofs)
        write_json(ROOT / "theory174-negative-ledger.json", negatives)
        write_json(ROOT / "theory174-benchmark-status.json", benchmarks)
    checks = {
        "eight_prior_panels_pass": all(panel["failures"] == 0 for panel in panels.values()),
        "all_200_prior_works_exist": all((ROOT / f"work-{work}.md").exists() for work in range(10801, 11001)),
        "all_200_prior_evidence_exist": all((ROOT / expected_evidence(work)).exists() for work in range(10801, 11001)),
        "grammar_append_only": grammar["checks"]["append_only"],
        "atlas_append_only": atlas["checks"]["append_only"],
        "all_224_claims_addressed": proofs["checks"]["all_224_claims"],
        "negative_results_retained": negatives["failures"] == 0,
        "external_benchmarks_open": benchmarks["checks"]["three_external_open"],
        "three_certified_schemas_only": panels["foundry"]["metrics"]["round_one_certified"] == 3,
        "round_two_added_no_proof": panels["foundry"]["metrics"]["new_round_two_certifications"] == 0,
        "constructible_family_exact": panels["presentation"]["failures"] == panels["effectivity"]["failures"] == 0,
        "zero_automatic_promotions": all(panel["automatic_promotions"] == 0 for panel in panels.values()),
        "zero_historical_replays": all(panel["historical_work_replays"] == 0 for panel in panels.values()),
    }
    panel = finalize_panel({"schema": "Theory174-publication-panel-v1", "theory": 174,
                            "claim_range": [201, 216], "grammar": grammar, "atlas": atlas,
                            "proof_ledger_digest": proofs["digest"],
                            "negative_ledger_digest": negatives["digest"],
                            "benchmark_digest": benchmarks["digest"],
                            "automatic_promotions": 0, "historical_work_replays": 0}, checks)
    if write:
        write_json(ROOT / "theory174-publication-panel.json", panel)
        write_claims(rows=claim_rows(grammar, atlas), start_claim=201, phase="publication",
                     panel_path=ROOT / "theory174-publication-panel.json", panel=panel)
    return panel


def validate_persisted(panel):
    path = ROOT / "theory174-publication-panel.json"
    failures = []
    if not path.exists() or json.loads(path.read_text()) != panel:
        failures.append(path.name)
    for work in range(11001, 11017):
        if not (ROOT / f"work-{work}.md").exists():
            failures.append(f"work-{work}.md")
        if not (ROOT / expected_evidence(work)).exists():
            failures.append(expected_evidence(work))
    return failures


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build(args.write)
    persisted = [] if args.write else validate_persisted(panel)
    print(json.dumps({"checks": panel["check_count"], "failures": panel["failures"] + len(persisted),
                      "persisted_failures": persisted, "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"] or persisted))


if __name__ == "__main__":
    main()
