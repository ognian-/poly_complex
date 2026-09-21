#!/usr/bin/env python3
"""Publish reconstructible Theory228 grammar, coordinate, atlas, and halo deltas."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory228_campaign import PHASES
from theory228_checkers import build as build_checkers
from theory228_common import (FIRST_WORK, LAST_WORK, ROOT, digest, file_digest,
                              finalize_panel, load, safe, seal, valid_digest)


PARENT_GRAMMAR = "atlas-deltas/theory227/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory227/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory228"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
HALO_DIRECTORY = ROOT / "halo-deltas/theory228"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/ObserverRelative228.lean",
    "env-lean/EnvLean/Theory228Kernel.lean",
    "env-lean/Theory228Export.lean",
)
GUARDS = (
    "carrier, coefficient, grading, receiver, and observer family retained",
    "action, isotropy, orientation, occurrence, branch, cut, and basepoint retained",
    "source, quotient, counterobserver, and residual retained",
    "finite exact, source-scoped, conditional, formal, and kernel-checked authority separated",
    "geometric, analytic, measurable, categorical, and computational realization separated",
    "source version and content digest retained",
    "search proposes; manual adjudication and native proof promote",
)
SCHEMAS = (
    ("PinCorpusObservatory", 1, "SourcePinnedCorpusPacket", "governance", "protocol-exact"),
    ("BuildC24A2Source", 1, "CyclicCurvedSource", "cyclic_source", "bounded-exact"),
    ("CompareSourceToFrozenReceiver", 2, "SourceReceiverSeparator", "cyclic_source", "bounded-exact-negative"),
    ("CompleteAddressedCyclicCuts", 1, "CutAddressedPlanarPacket", "cyclic_planar", "bounded-exact"),
    ("AuditLiteralCutTransport", 2, "CutTransportResidual", "cyclic_planar", "bounded-exact"),
    ("VerifyBetaCorrection", 2, "FilteredConvolutionCorrection", "corpus_exact", "finite-exact-source"),
    ("InvertCondensedIncidence", 1, "CondensedIncidencePacket", "corpus_exact", "finite-exact-source"),
    ("CertifyObserverRelativeQuotient", 3, "ObserverFamilySufficientStatistic", "observer_relative", "kernel-and-bounded-exact"),
    ("PullCuspCotangent", 1, "SenCounterobserver", "observer_relative", "finite-exact"),
    ("BuildRelativeCyclicComplex", 1, "RelativeCyclicMixedComplex", "hodge_karoubi", "source-scoped"),
    ("ProjectKaroubiHarmonic", 1, "KaroubiHarmonicPacket", "hodge_karoubi", "finite-exact-source"),
    ("BuildDBSquareZeroExtension", 1, "DBSquareZeroExtension", "hodge_karoubi", "source-scoped"),
    ("CompareDBToKaroubi", 3, "AbsoluteHodgeKaroubiFoldPacket", "hodge_karoubi", "conditional-hole"),
    ("StabilizePrelocalizedSchober", 1, "StabilizedSchoberPacket", "wave31_adapters", "source-scoped"),
    ("AttachCutTransportToSchober", 2, "CyclicSchoberTransportPacket", "wave31_adapters", "conditional"),
    ("RegisterW33HyperspecialResidue", 1, "HyperspecialResiduePacket", "wave31_adapters", "finite-exact-source"),
    ("CompareParahoricHeckeMotives", 1, "ParahoricHeckePacket", "wave31_adapters", "source-scoped"),
    ("StabilizeNewtonStratumTrace", 2, "StableGeometricTracePacket", "wave31_adapters", "source-scoped"),
    ("ConnectParahoricToNewton", 3, "ParahoricNewtonPacket", "wave31_adapters", "conditional-hole"),
    ("RegisterPrimitiveMFLattice", 1, "PrimitiveHodgeMFLattice", "wave31_adapters", "finite-exact-source"),
    ("LiftPrimitiveMFToChow", 2, "HigherCodimensionCyclePacket", "wave31_adapters", "conditional-hole"),
    ("SearchMultiInputConstructions", 2, "TypedParetoPortfolio", "search", "checked-proposal"),
    ("RunBlindFirstHalo", 1, "RecurrentBenchmarkPacket", "halo", "manual-advisory"),
    ("AdjudicateCandidate", 1, "ScopedAtlasDecision", "adjudication", "manual-scoped"),
    ("ReviewExactnessAndProvenance", 1, "PublicationVerdict", "review", "independent-review"),
)


class PublicationError(RuntimeError):
    pass


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def expected(work):
    match = re.search(r"\((evidence/Theory228-[^)]+\.json)\)",
                      (ROOT / f"work-{work}.md").read_text())
    if not match or not (ROOT / match.group(1)).exists():
        raise PublicationError(f"missing Work/evidence address {work}")
    return match.group(1)


def phase_bounds():
    for index, (name, *_rest) in enumerate(PHASES):
        first = FIRST_WORK + 32 * index
        yield name, first, first + 31


def completeness():
    phase_rows, receipts = [], []
    for name, first, last in phase_bounds():
        path = f"theory228-{name}-phase-panel.json"
        panel = load(path)
        if not valid_digest(panel) or panel["failures"]:
            raise PublicationError(f"invalid phase panel {path}")
        phase_rows.append({"phase": name, "path": path, "digest": panel["digest"],
                           "sha256": file_digest(path), "work_range": [first, last]})
        for work in range(first, last + 1):
            evidence = expected(work)
            row = load(evidence)
            if not valid_digest(row) or row["work"] != work or row["phase"] != name:
                raise PublicationError(f"receipt mismatch {work}")
            if row["panel_digest"] != panel["digest"] or not all(row["phase_checks"].values()):
                raise PublicationError(f"failed receipt {work}")
            receipts.append({"work": work, "evidence": evidence,
                             "sha256": file_digest(evidence), "document": row["document"]})
    return seal({
        "schema": "Theory228-campaign-completeness-v1", "phase_panels": phase_rows,
        "receipts": receipts, "phase_count": len(phase_rows), "receipt_count": len(receipts),
        "work_range": [FIRST_WORK, LAST_WORK], "historical_work_replays": 0,
        "automatic_promotions": 0,
    })


def parent_pins():
    governance = load("theory228-governance.json")
    benchmark = governance["pins"]["benchmarks"]
    return seal({"schema": "Theory228-parent-pins-v1", "pins": {
        "grammar_manifest_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_target_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_manifest_sha256": file_digest(PARENT_ATLAS),
        "atlas_target_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "Theory227_closure_sha256": file_digest("theory227-closure-panel.json"),
        "Theory227_closure_digest": load("theory227-closure-panel.json")["digest"],
        "campaign_contract_sha256": file_digest("theory228-campaign-contract.json"),
        "campaign_contract_digest": load("theory228-campaign-contract.json")["digest"],
        "frozen_benchmark_v5_path": benchmark["path"],
        "frozen_benchmark_v5_sha256": file_digest(benchmark["path"]),
        "frozen_benchmark_v5_digest": load(benchmark["path"])["digest"],
        "governance_digest": governance["digest"],
    }})


def grammar_bundle(pins):
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), []
    for name, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({
                "name": f"Theory228Work{work}", "arity": 1,
                "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                "guards": list(GUARDS), "lane": "theory228-receipt", "status": "receipt-address",
                "semantic_executable": False, "executor": None,
                "residual": "receipt is not itself a proof", "evidence": expected(work), "work": work,
            })
        rows.append({
            "name": "Theory228Phase" + safe(name).title().replace("-", ""), "arity": 1,
            "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
            "guards": list(GUARDS), "lane": "theory228-phase", "status": "panel-backed",
            "semantic_executable": False, "executor": None,
            "residual": "authority remains claim-local", "evidence": expected(last), "work": last,
        })
    for name, arity, output, module, status in SCHEMAS:
        rows.append({
            "name": "T228" + name, "arity": arity,
            "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
            "guards": list(GUARDS), "lane": "theory228-construction-schema", "status": status,
            "semantic_executable": True, "executor": f"apoly/theory228_{module}.py",
            "residual": "manual theorem promotion required", "evidence": "theory228-synthesis.json",
            "work": LAST_WORK,
        })
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    p = pins["pins"]
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": p["grammar_manifest_sha256"], "parent_length": len(parent),
        "parent_target_digest": p["grammar_target_digest"],
        "delta_path": "atlas-deltas/theory228/grammar.jsonl",
        "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows),
    }
    return parent, rows, raw, manifest


def coordinate_record(identifier, coordinate_type, carrier, coefficient, values, labels,
                      observer, authority, evidence, guards=(), symmetry=()):
    shape = [len(values)]
    source = load(evidence)
    provenance = {"extractor": "Theory228TypedCoordinate/v1", "path": evidence,
                  "source_digest": source["digest"]}
    typed = {"carrier": carrier, "coefficient": coefficient, "coordinate_type": coordinate_type,
             "observer": observer, "values": values, "axes": [{"name": "component", "labels": labels}]}
    return {
        "schema": "Theory228-coordinate-object-v1", "id": identifier,
        "coordinate_type": coordinate_type, "carrier": carrier, "coefficient": coefficient,
        "values": values, "axes": typed["axes"], "shape": shape, "normalization": "literal",
        "observer": observer, "authority": authority, "guards": list(guards),
        "symmetry": list(symmetry), "provenance": provenance,
        "raw_value_hash": digest(values), "shape_hash": digest(shape),
        "typed_value_hash": digest(typed),
        "semantic_hash": digest({"typed": typed, "guards": list(guards),
                                 "symmetry": list(symmetry), "authority": authority}),
    }


def coordinate_bundle():
    records = (
        coordinate_record("coord-t228-cyclic-source", "CurvedSourceProfile",
                          "C24-induced rank-one A2 source", "Q/C", [48, 24, 24, 48, 18, 20],
                          ["carrier-dim", "addresses", "arrow-rank", "theta-rank", "left-kernel-lb", "right-kernel-lb"],
                          "exact source/receiver rank", "bounded-exact", "theory228-cyclic-source.json"),
        coordinate_record("coord-t228-cyclic-cut", "CyclicCutProfile",
                          "length-four frozen planar histories", "Z", [53432, 8770, 24508, 6190, 15738],
                          ["histories", "closed", "addressed-states", "C4-orbits", "new-cut-addresses"],
                          "exhaustive address census", "bounded-exact", "theory228-cyclic-planar.json"),
        coordinate_record("coord-t228-cut-transport", "TransportDefectProfile",
                          "addressed cyclic cut transport", "Z", [136680, 95234, 6654, 34792],
                          ["tests", "direct-rules", "equal-eval-no-rule", "incidence-mismatch"],
                          "literal transport audit", "bounded-exact", "theory228-cyclic-planar.json"),
        coordinate_record("coord-t228-necklace-collapse", "ForgetfulOrbitProfile",
                          "C4-addressed planar orbits", "Z", [6190, 1626, 3252, 3870],
                          ["addressed", "token", "token-shade", "token-degree-shade"],
                          "orbit census under forgetful projections", "bounded-exact", "theory228-cyclic-planar.json"),
        coordinate_record("coord-t228-beta-weight4", "GammaBetaCoefficientProfile",
                          "weight-four beta correction", "Q[zeta(2),zeta(3),zeta(4)]",
                          ["1", "-1", "1", "-1", "1", "-3/2", "1/2", "-1"],
                          ["1", "z2*ab", "z3*a2b", "z4*a3b", "z3*ab2", "z4*a2b2", "z2^2*a2b2", "z4*ab3"],
                          "formal beta expansion", "finite-exact-source", "theory228-corpus-exact.json"),
        coordinate_record("coord-t228-golay-condensation", "CondensedIncidenceProfile",
                          "Golay cyclic-flat condensation", "Q", [6, 9, -1, -1],
                          ["matrix-size", "Schubert-chains", "h-discriminant-sign", "P-discriminant-sign"],
                          "exact incidence inversion", "finite-exact-source", "theory228-corpus-exact.json",
                          guards=("matroid valuativity retained",)),
        coordinate_record("coord-t228-observer-quotient", "ObserverRelativeQuotientProfile",
                          "six-element three-fibre quotient", "Z", [6, 3, 3, 1, 0],
                          ["source-size", "fibres", "declared-observers", "escape-witness", "escape-factors"],
                          "exact factorization/counterobserver", "kernel-and-bounded-exact", "theory228-observer-relative.json"),
        coordinate_record("coord-t228-sen-cusp", "CotangentCokernelProfile",
                          "u=t^2,v=t^3 truncated cusp normalization", "Q", [4, 3, 1, 4],
                          ["target-dim", "image-rank", "cokernel-dim", "smooth-control-rank"],
                          "cotangent pullback", "finite-exact", "theory228-observer-relative.json"),
        coordinate_record("coord-t228-karoubi-ranks", "KaroubiHarmonicRankProfile",
                          "cyclic regular modules C_n, 2<=n<=8", "Q", [1, 2, 3, 4, 5, 6, 7],
                          ["n2", "n3", "n4", "n5", "n6", "n7", "n8"],
                          "rank(I-P)", "finite-exact-source", "theory228-hodge-karoubi.json",
                          symmetry=("cyclic",)),
        coordinate_record("coord-t228-positroid-duality", "OpenPositroidDualCount",
                          "Pi(1,n) over F3 and orthogonal complements", "Z", [4, 8],
                          ["n3", "n4"], "exact finite-point count", "finite-exact-source",
                          "theory228-wave31-adapters.json"),
        coordinate_record("coord-t228-w33-residue", "SphericalBuildingProfile",
                          "Sp4(F3) hyperspecial residue W(3,3)", "Z", [51840, 40, 40, 160, 1620],
                          ["group-order", "points", "lagrangians", "incidences", "apartments"],
                          "finite building census", "finite-exact-source", "theory228-wave31-adapters.json"),
        coordinate_record("coord-t228-primitive-mf", "PrimitiveHodgeRankProfile",
                          "separated-variable hypersurface m=2,d=8", "Z", [2, 8, 343, 344],
                          ["m", "d", "primitive-rank", "full-middle-rank"],
                          "matrix-factorization Hodge rank", "finite-exact-source", "theory228-wave31-adapters.json",
                          guards=("not a classical Chow producer",)),
        coordinate_record("coord-t228-newton-breakpoint", "NewtonBreakpointControl",
                          "rank-eight Newton polygon pilots", "Z", [8, 0, 1],
                          ["N", "source-half-integral-count", "hostile-half-integral-count"],
                          "breakpoint integrality", "finite-exact-source", "theory228-wave31-adapters.json"),
        coordinate_record("coord-t228-search", "RecursiveSearchProfile",
                          "Theory228 typed construction grammar", "Z", [111, 29, 140, 16, 3, 4],
                          ["inherited-rules", "new-rules", "total-rules", "candidates", "masked-recoveries", "decisive-holes"],
                          "bounded multi-input saturation", "checked-proposal", "theory228-search.json"),
        coordinate_record("coord-t228-halo", "BenchmarkHaloProfile",
                          "four-client recurrent benchmark halo", "Z", [15, 7, 2, 0],
                          ["hard-obligations", "partial-witnesses", "deep-attacks", "discharges"],
                          "blind-first manual halo", "manual-advisory", "theory228-halo.json"),
        coordinate_record("coord-t228-adjudication", "CandidateAdjudicationProfile",
                          "Theory228 search candidates", "Z", [16, 11, 5, 5],
                          ["total", "atlas-admissible", "conditional-blocked", "false-identifications-rejected"],
                          "manual adjudication", "manual-scoped", "theory228-adjudication.json"),
        coordinate_record("coord-t228-lean", "FormalAuthorityProfile",
                          "Theory228 selected Lean kernel", "Z", [47, 16, 0],
                          ["declarations", "theorems", "unexpected-axioms"],
                          "Lean kernel export", "kernel-checked", "theory228-lean-build-receipt.json"),
        coordinate_record("coord-t228-corpus-intake", "CorpusObservatoryProfile",
                          "Theory228 pinned corpus intake", "Z", [3, 4, 3, 9],
                          ["target-papers", "wave-files", "reader-lanes", "additional-pinned-trees"],
                          "source/provenance census", "protocol-exact", "theory228-governance.json"),
    )
    if len({row["id"] for row in records}) != len(records):
        raise PublicationError("duplicate coordinate ID")
    raw = "".join(atlas_canonical(row) + "\n" for row in records).encode("ascii")
    bundle = seal({
        "schema": "Theory228-coordinate-delta-v1", "parent_count": 187,
        "parent_delta": "theory202-coordinate-delta.jsonl", "new_count": len(records),
        "target_count": 187 + len(records), "jsonl": "theory228-coordinate-delta.jsonl",
        "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": list(records),
    })
    return list(records), raw, bundle


def fibre(**updates):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
            "orientation": "retained", "occurrence": "retained", "action": "retained",
            "observer_family": "retained", "receiver": "retained", "source_version": "retained",
            "residual_family": "retained", "authority": "scoped",
            "registry_version": "Theory228-v1", **updates}


def node(slug, name, status, carrier, rank=8, lineage="theory228-client", features=None):
    row = {"id": "t228-" + slug, "name": name, "rank": rank, "lineage": lineage,
           "status": status, "carrier": carrier, "fiber": fibre(authority=status, receiver=slug)}
    if features is not None:
        row["features"] = [features]
    return row


def atlas_additions(synthesis, ranking, coordinates):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append(node("theory", "Theory228 observer-relative corpus observatory",
                      "mixed-authority", "theory228-synthesis.json", rank=144, lineage="theory228"))
    edges.append({"id": "t228-e-parent", "source": "t227-theory", "target": "t228-theory",
                  "kind": "observer-relative-source-pinned-halo-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True,
                  "guards": list(GUARDS), "evidence": expected(FIRST_WORK)})
    for name, _first, last in phase_bounds():
        slug = "phase-" + safe(name)
        nodes.append(node(slug, f"Theory228 {name}", "panel-backed",
                          f"theory228-{name}-phase-panel.json", rank=10, lineage="theory228-phase"))
        edges.append({"id": "t228-e-" + slug, "source": "t228-" + slug,
                      "target": "t228-theory", "kind": "phase-to-synthesis",
                      "strength": "validated", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS), "evidence": expected(last)})
    clients = (
        ("governance", "Source-pinned Corpus Observatory", "protocol-exact"),
        ("cyclic-source", "C24-induced A2 curved source", "bounded-exact"),
        ("cyclic-planar", "Addressed cyclic cut completion", "bounded-exact"),
        ("corpus-exact", "Exact corpus packets", "finite-exact-source"),
        ("observer-relative", "Observer-relative quotient certificates", "kernel-and-bounded-exact"),
        ("hodge-karoubi", "Absolute-Hodge Karoubi bridge", "mixed-conditional"),
        ("wave31-adapters", "Wave31 typed adapters", "mixed-exact-source"),
        ("search", "Recursive multi-input search", "checked-proposal"),
        ("halo-registry", "Benchmark registry v6", "protocol"),
        ("halo", "Blind-first recurrent halo", "manual-scoped"),
        ("adjudication", "Complete candidate adjudication", "manual-scoped"),
        ("formal", "Selective Lean kernel", "kernel-checked"),
        ("review", "Independent exactness/provenance review", "manual-scoped"),
        ("synthesis", "Guarded Theory228 synthesis", "mixed-authority"),
    )
    for slug, title, status in clients:
        evidence = "theory228-lean-build-receipt.json" if slug == "formal" else f"theory228-{slug}.json"
        nodes.append(node("client-" + slug, title, status, evidence))
        edges.append({"id": "t228-e-client-" + slug, "source": "t228-client-" + slug,
                      "target": "t228-theory", "kind": "client-in-campaign", "strength": status,
                      "lossy": False, "open_frontier": True, "reflects": True,
                      "guards": list(GUARDS), "evidence": evidence})
    manifest = load("benchmark-clients/manifest.json")
    for index, entry in enumerate(manifest["clients"], 1):
        spec, slug = load(entry["path"]), safe(entry["client_id"])
        nid = "t228-benchmark-" + slug
        nodes.append(node("benchmark-" + slug, entry["client_id"], "stable-hard-state-open",
                          entry["path"], rank=5, lineage="theory228-benchmark",
                          features=[row["id"] for row in spec["hard_obligations"]]))
        edges.append({"id": f"t228-e-benchmark-{index}", "source": nid,
                      "target": "t228-client-halo-registry", "kind": "stable-client-in-halo",
                      "strength": "append-only-v6", "lossy": False, "open_frontier": True,
                      "reflects": True, "guards": list(GUARDS), "evidence": entry["path"]})
        for obligation in spec["hard_obligations"]:
            residuals.append({"id": "T228-RESIDUAL-BENCHMARK-" + obligation["id"],
                              "carrier": nid, "observer": "benchmark native debt",
                              "kernel": obligation["statement"], "zero_means": obligation["discharge_test"],
                              "status": "open", "guards": list(GUARDS),
                              "fiber": fibre(authority="standing-hard-obligation",
                                               expected_type=obligation["expected_type"])})
    for row in coordinates:
        slug = "coordinate-" + safe(row["id"])
        nodes.append(node(slug, row["id"], row["authority"], row["carrier"], rank=1,
                          lineage="theory228-coordinate",
                          features=[row["coordinate_type"], row["shape"], row["observer"], row["values"]]))
        nodes[-1]["fiber"].update({"coefficient": row["coefficient"], "coordinate": row["id"],
                                   "axes": row["axes"], "semantic_hash": row["semantic_hash"]})
        edges.append({"id": "t228-e-" + slug, "source": "t228-" + slug,
                      "target": "t228-theory", "kind": "typed-coordinate-in-atlas",
                      "strength": row["authority"], "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS) + row["guards"],
                      "evidence": row["provenance"]["path"]})
    for relative in MODULE_PATHS:
        slug = "formal-" + safe(Path(relative).stem)
        nodes.append(node(slug, Path(relative).stem, "kernel-checked", relative,
                          rank=2, lineage="theory228-formal", features=file_digest(relative)))
        edges.append({"id": "t228-e-" + slug, "source": "t228-" + slug,
                      "target": "t228-theory", "kind": "formal-module-of-campaign",
                      "strength": "kernel-checked", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS),
                      "evidence": "theory228-lean-build-receipt.json"})
    cell_rows = (
        ("observer-fold", "observer-relative quotient and counterobserver", ["t228-client-observer-relative"]),
        ("cyclic-source", "curved source versus frozen receiver", ["t228-client-cyclic-source"]),
        ("cyclic-cut", "addressed cyclic completion and transport defect", ["t228-client-cyclic-planar"]),
        ("hodge-cyclic", "DB extension versus Karoubi harmonic carrier", ["t228-client-hodge-karoubi", "t228-client-observer-relative"]),
        ("schober-cut", "stabilized schober and cyclic cuts", ["t228-client-wave31-adapters", "t228-client-cyclic-planar"]),
        ("parahoric-newton", "W33 residue to parahoric/Newton route", ["t228-client-wave31-adapters"]),
        ("corpus-search", "source-pinned corpus through recursive search", ["t228-client-governance", "t228-client-search", "t228-client-adjudication"]),
        ("halo", "blind, internal, and literature benchmark layers", ["t228-client-halo", "t228-client-halo-registry"]),
        ("unified", "Theory228 observer-relative synthesis", ["t228-cell-observer-fold", "t228-cell-cyclic-source", "t228-cell-cyclic-cut", "t228-cell-hodge-cyclic", "t228-cell-schober-cut", "t228-cell-parahoric-newton", "t228-cell-corpus-search", "t228-cell-halo"]),
    )
    for index, (slug, title, incidence) in enumerate(cell_rows):
        cells.append({"id": "t228-cell-" + slug, "name": title, "rank": 16 + index,
                      "status": "guarded-cross-chart", "incidence": incidence,
                      "fiber": fibre(authority="mixed-guarded", receiver=slug)})
    adjudication = load("theory228-adjudication.json")
    search = load("theory228-search.json")
    by_id = {row["candidate_id"]: row for row in search["retained_candidates"]}
    for index, row in enumerate(adjudication["candidate_adjudications"], 1):
        candidate = by_id[row["candidate_id"]]
        routes.append({"id": f"T228-ADJ-{index:03d}", "role": "manual-adjudication",
                       "status": row["decision"], "evidence": "theory228-adjudication.json",
                       "route": [row["candidate_id"]] + candidate["rules"],
                       "authority": candidate["authority"], "residual": row["missing"] + row["residuals"]})
    halo = load("theory228-halo.json")
    for client, packet in halo["run_manifest"]["client_deltas"].items():
        routes.append({"id": "T228-HALO-" + safe(client).upper(), "role": "benchmark-halo",
                       "status": "hard-state-open", "evidence": packet["path"],
                       "route": [client, "blind", "internal", "literature", "manual adjudication"],
                       "authority": "manual-scoped", "residual": "standing obligations remain open"})
    for name, _arity, output, module, status in SCHEMAS:
        routes.append({"id": "T228-SCHEMA-" + safe(name).upper(), "role": "construction-schema",
                       "status": status, "evidence": f"apoly/theory228_{module}.py",
                       "route": [name, output], "authority": status,
                       "residual": "manual theorem promotion required"})
    for row in ranking["candidates"]:
        routes.append({"id": f"T228-SUCCESSOR-{row['rank']:02d}", "role": "ranked-successor",
                       "status": "open", "evidence": "theory228-successor-ranking.json",
                       "route": [row["frontier"]], "authority": "manual-scoped",
                       "residual": row["aim"]})
        residuals.append({"id": f"T228-RESIDUAL-SUCCESSOR-{row['rank']:02d}",
                          "carrier": "t228-theory", "observer": "successor native debt",
                          "kernel": row["frontier"], "zero_means": row["aim"] + " is discharged",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="proposal-only")})
    specific = (
        ("DB-CYCLIC", "graded DB-to-relative-cyclic comparison and harmonic survival"),
        ("NORMALIZER-HECKE", "full normalizer lift through parahoric Hecke transport"),
        ("SATAKE-TRACE", "Satake-to-individual-Newton stable trace map"),
        ("CLASSICAL-CHOW", "same-object Chow producer for the primitive MF family"),
        ("SCHOBER-CHOICE", "choice-independent stabilized cyclic transport"),
        ("SEN-SOLID", "nonsplit solid descent retaining the Sen counterresidual"),
    )
    for slug, kernel in specific:
        residuals.append({"id": "T228-RESIDUAL-" + slug, "carrier": "t228-theory",
                          "observer": "typed native debt", "kernel": kernel,
                          "zero_means": "the named missing construction is supplied in its native receiver",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="open")})
    return out


def atlas_bundle(synthesis, ranking, coordinates, pins, coordinate_bundle_value):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions(synthesis, ranking, coordinates)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory228-observer-relative-corpus-observatory-atlas/v1",
        "work": LAST_WORK, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory228/grammar-manifest.json",
        "halo": "halo-deltas/theory228/manifest.json",
        "coordinate_registry": {"parent_count": coordinate_bundle_value["parent_count"],
                                "delta": coordinate_bundle_value["jsonl"],
                                "count": coordinate_bundle_value["target_count"]},
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", []))
                            + [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": synthesis["aggregate_theorem"]["statement"],
        "authority": "kernel, exact, source, conditional, review, proposal, and open statuses remain separate",
    })
    target = dict(overlay)
    target.update({name: parent[name] + new[name] for name in COLLECTIONS})
    raws, collections, deltas = {}, {}, {}
    for name in COLLECTIONS:
        start, rows = len(parent[name]), new[name]
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + index,
                                       "payload": row}) + "\n"
                      for index, row in enumerate(rows)).encode("ascii")
        raws[name] = raw
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": f"atlas-deltas/theory228/atlas/{name}.jsonl",
                        "file_sha256": hashlib.sha256(raw).hexdigest(), "record_count": len(rows)}
    p = pins["pins"]
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
                "parent_manifest_sha256": p["atlas_manifest_sha256"],
                "parent_semantic_digest": p["atlas_target_digest"],
                "collections": collections, "deltas": deltas,
                "top_level_overlay": overlay, "target_semantic_digest": digest_value(target)}
    return parent, new, target, raws, manifest


def validate_atlas(parent, new, target):
    for name in COLLECTIONS:
        ids = [row["id"] for row in new[name]]
        if len(ids) != len(set(ids)) or set(ids).intersection(row["id"] for row in parent[name]):
            raise PublicationError(f"atlas ID collision: {name}")
    node_ids = {row["id"] for row in target["nodes"]}
    relation_ids = node_ids | {row["id"] for row in target["edges"]} | {row["id"] for row in target["higher_cells"]}
    if any(row["source"] not in node_ids or row["target"] not in node_ids for row in new["edges"]):
        raise PublicationError("dangling atlas edge")
    if any(item not in relation_ids for row in new["higher_cells"] for item in row["incidence"]):
        raise PublicationError("dangling higher incidence")
    if any(row["carrier"] not in node_ids for row in new["residual_signatures"]):
        raise PublicationError("dangling residual carrier")
    if target["global_counts"] != {name: len(target[name]) for name in COLLECTIONS}:
        raise PublicationError("atlas count mismatch")


def halo_manifest():
    rows = []
    for path in sorted((ROOT / "halo-runs/theory228").glob("*.json")):
        packet = load(path)
        if not valid_digest(packet):
            raise PublicationError(f"invalid halo packet {path}")
        rows.append({"path": str(path.relative_to(ROOT)), "schema": packet["schema"],
                     "digest": packet["digest"], "sha256": file_digest(path)})
    if len(rows) != 8:
        raise PublicationError(f"expected 8 halo packets, found {len(rows)}")
    return seal({"schema": "Theory228-halo-delta-manifest-v1", "campaign": "Theory228",
                 "parent_manifest": "halo-deltas/theory227/manifest.json",
                 "parent_manifest_sha256": file_digest("halo-deltas/theory227/manifest.json"),
                 "run_manifest": "halo-runs/theory228/run-manifest.json", "packets": rows,
                 "packet_count": len(rows), "blind_input_manifest": "benchmark-clients/manifest-v5.json",
                 "published_registry_manifest": "benchmark-clients/manifest.json",
                 "blind_isolation": "role-attested; not cryptographically sandboxed",
                 "raw_agent_transport_logs_retained": False, "automatic_promotions": 0})


def install(outputs):
    for path, data in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and path.read_bytes() != data:
            raise PublicationError(f"immutable output differs: {path.relative_to(ROOT)}")
        if not path.exists():
            path.write_bytes(data)


def build(write=False):
    synthesis = load("theory228-synthesis.json")
    ranking = load("theory228-successor-ranking.json")
    pins, complete, halo = parent_pins(), completeness(), halo_manifest()
    checker_panel, checker = build_checkers(False)
    replay = load("theory228-deterministic-replay.json")
    lean = load("theory228-lean-build-receipt.json")
    assurance = seal({
        "schema": "Theory228-publication-assurance-v1",
        "checker_digest": checker["digest"], "replay_digest": replay["digest"],
        "Lean_digest": lean["digest"], "review_digest": load("theory228-review.json")["digest"],
        "checks": {"checker_green": checker_panel["failures"] == 0,
                   "replay_green": load("theory228-replay-computation-panel.json")["failures"] == 0,
                   "Lean_green": valid_digest(lean) and not lean["unexpected_axioms"],
                   "review_green": load("theory228-review-computation-panel.json")["failures"] == 0},
        "blind_isolation": "role-attested; immutable v5 inputs independently replayed",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    _gp, grammar_rows, grammar_raw, grammar_manifest = grammar_bundle(pins)
    coordinates, coordinate_raw, coordinate_meta = coordinate_bundle()
    atlas_parent, atlas_new, atlas_target, atlas_raw, atlas_manifest = atlas_bundle(
        synthesis, ranking, coordinates, pins, coordinate_meta)
    validate_atlas(atlas_parent, atlas_new, atlas_target)
    benchmark_residuals = sum(row["id"].startswith("T228-RESIDUAL-BENCHMARK-")
                              for row in atlas_new["residual_signatures"])
    checks = {
        "parent_pins_valid": valid_digest(pins),
        "campaign_complete": complete["receipt_count"] == 640 and complete["phase_count"] == 20,
        "assurance_green": all(assurance["checks"].values()),
        "twenty_five_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == len(SCHEMAS) == 25,
        "eighteen_typed_coordinates": len(coordinates) == 18
            and sum(row.get("lineage") == "theory228-coordinate" for row in atlas_new["nodes"]) == 18,
        "nine_cross_chart_cells": len(atlas_new["higher_cells"]) == 9,
        "fifteen_benchmark_residuals": benchmark_residuals == 15,
        "eight_halo_packets": halo["packet_count"] == 8,
        "sixteen_candidates_adjudicated": len(load("theory228-adjudication.json")["candidate_adjudications"]) == 16,
        "fifteen_hard_obligations_open": synthesis["benchmark_state"]["hard_obligations"] == 15
            and synthesis["benchmark_state"]["open"] == 15 and not synthesis["benchmark_state"]["hard_discharges"],
        "five_successors_retained": len(ranking["candidates"]) == 5,
        "immutable_blind_parent": pins["pins"]["frozen_benchmark_v5_path"] == "benchmark-clients/manifest-v5.json",
        "zero_replays_and_promotions": complete["historical_work_replays"] == complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory228-publication-panel-v1", "theory": 228,
        "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
        "assurance_digest": assurance["digest"], "ranking_digest": ranking["digest"],
        "coordinate_delta_digest": coordinate_meta["digest"],
        "halo_manifest_digest": halo["digest"], "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication checks failed: {checks}")
    counts = atlas_manifest["top_level_overlay"]["global_counts"]
    discovery_lines = "\n".join(f"- {row}" for row in synthesis["discovery_summary"])
    successor_lines = "\n".join(f"{row['rank']}. **{row['frontier']}** — {row['aim']}."
                                  for row in ranking["candidates"])
    document = f"""# Theory 228: Observer-Relative Folds and the Corpus Observatory

{synthesis['aggregate_theorem']['statement']}

## Main discoveries

{discovery_lines}

## Recurrent benchmark halo

The blind packet was frozen against the immutable v5 registry before internal and literature
conditioning. Seven bounded partial witnesses and two structural attacks sharpened the clients;
all 15 hard obligations remain open and automatic promotions are zero. Blindness is a documented
role protocol, not a claim of cryptographic process isolation.

The fresh independent role review is retained in
`theory228-independent-agent-review.md`; it found no value or digest mismatch and records the
limits of role-attested isolation and the distinction between relative addresses and content identity.

## Typed coordinates and global atlas

Eighteen carrier- and authority-guarded coordinates are directly queryable. They retain cyclic
addresses, cut defects, Karoubi ranks, Sen cokernel, W33 residue data, primitive Hodge rank,
search accounting, and provenance rather than exposing bare coincident numbers. The reconstructed
atlas contains {counts['nodes']} nodes, {counts['edges']} edges, {counts['higher_cells']} higher
cells, {counts['proof_routes']} proof routes, and {counts['residual_signatures']} residual signatures.

## Successor frontier

{successor_lines}

## Closure

The 640-work ledger, 20 phase panels, eight halo packets, 25 construction schemas, 18 typed
coordinates, selective Lean kernel, deterministic replay, source/provenance audit, grammar
reconstruction, and atlas reconstruction pass. No categorical-Kahler conjecture, classical Hodge
conjecture, measurable rigidity theorem, nonsplit condensed descent theorem, general schober
equivalence, or DB-to-cyclic comparison is claimed.
"""
    roadmap = f"""# Theory 228 roadmap update

Theory 228 makes observer-relative sufficiency the common language for folds: a quotient is
lossless only for observers that factor through it, while an escape counterobserver is a typed
certificate of retained loss. A source-pinned read-only Corpus Observatory now feeds three
separate reader roles into exact reconstruction, bounded search, manual adjudication, and the
append-only atlas. Eighteen typed coordinates make the resulting numerical fingerprints directly
searchable without identifying their carriers.

The next frontier is ordered by missing native inputs: DB-to-relative-cyclic comparison and
harmonic survival; full-normalizer parahoric-to-Newton transport; a classical Chow producer for
the primitive matrix-factorization family; choice-independent cyclic schober transport; and a
Sen-aware nonsplit condensed descent packet. All four recurrent benchmark clients remain open.

> **Freeze evidence, not ontology.**
"""
    outputs = {
        ROOT / "theory228-parent-pins.json": json_bytes(pins),
        ROOT / "theory228-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory228-publication-assurance.json": json_bytes(assurance),
        ROOT / "theory228-coordinate-delta.json": json_bytes(coordinate_meta),
        ROOT / "theory228-coordinate-delta.jsonl": coordinate_raw,
        ROOT / "theory228-closure-panel.json": json_bytes(panel),
        ROOT / "theory-228.md": document.encode(),
        ROOT / "theory228-roadmap-update.md": roadmap.encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
        HALO_DIRECTORY / "manifest.json": json_bytes(halo),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory228/grammar-manifest.json")) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory228/atlas/manifest.json")) != atlas_manifest["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return panel


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"],
                      "atlas_target": panel["atlas_target_digest"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
