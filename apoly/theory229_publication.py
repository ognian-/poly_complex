#!/usr/bin/env python3
"""Publish reconstructible Theory229 grammar, coordinate, atlas, and halo deltas."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory229_campaign import PHASES
from theory229_checkers import build as build_checkers
from theory229_common import (FIRST_WORK, LAST_WORK, ROOT, digest, file_digest,
                              finalize_panel, load, safe, seal, valid_digest)


PARENT_GRAMMAR = "atlas-deltas/theory228/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory228/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory229"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
HALO_DIRECTORY = ROOT / "halo-deltas/theory229"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = (
    "env-lean/EnvLean/AdapterKernel229.lean",
    "env-lean/EnvLean/Theory229Kernel.lean",
    "env-lean/Theory229Export.lean",
)
REPORT_PATHS = (
    "theory229-db-cyclic-agent-report.md",
    "theory229-frontier-agent-report.md",
    "theory229-blind-agent-report.md",
)
GUARDS = (
    "carrier, coefficient, grading, parity, receiver, and observer retained",
    "action, inertia, orientation, occurrence, branch, cut, and monodromy retained",
    "projector embedding, source, quotient, counterobserver, and residual retained",
    "finite exact, source-scoped, conditional, formal, and kernel-checked authority separated",
    "geometric, arithmetic, analytic, categorical, and computational realization separated",
    "source version and content digest retained",
    "search proposes; manual adjudication and native proof promote",
)
SCHEMAS = (
    ("PinTheory229Governance", 1, "SourcePinnedCampaign", "governance", "protocol-exact"),
    ("BuildEvenDBSquareZero", 2, "EvenDBSquareZero", "db_cyclic", "mixed-exact-source"),
    ("TakeRelativeHC0", 1, "RelativeHC0", "db_cyclic", "finite-exact"),
    ("ProjectKaroubiDegreeZero", 1, "EvenDBRelativeCyclicSurvival", "db_cyclic", "finite-exact-source"),
    ("ComputeEmbeddedHarmonicGraph", 1, "EmbeddedHarmonicProjector", "db_cyclic", "finite-exact"),
    ("LiftDBToMixedComplex", 3, "GradedDBRelativeCyclicComparison", "db_cyclic", "conditional-hole"),
    ("ApplyKoszulCyclicSign", 2, "KoszulCyclicPacket", "db_cyclic", "finite-exact"),
    ("BuildPointedTransgression", 2, "PointedCyclicWitness", "db_cyclic", "finite-exact-normalized"),
    ("ExtractNormalizerCharacter", 1, "NormalizerCharacterPacket", "frontiers", "finite-exact"),
    ("RejectD8Factorization", 2, "NormalizerHeckeSeparator", "frontiers", "kernel-checked"),
    ("BuildNormalizerInertia", 1, "InertialHeckePacket", "deep_adapters", "conditional-hole"),
    ("AttachWeilDescent", 2, "WeilParahoricTracePacket", "deep_adapters", "conditional-hole"),
    ("BuildMFAugmentationTensor", 1, "PrimitiveMFCoordinates", "frontiers", "finite-exact-source"),
    ("MutateGeneralTypeOrlov", 2, "GeneralTypeChowPacket", "deep_adapters", "conditional-hole"),
    ("BuildCYOrlovCycle", 1, "CYChowCycleFamily", "deep_adapters", "source-scoped"),
    ("ProjectPrimitiveChow", 2, "PrimitiveChowClass", "deep_adapters", "mixed-exact-source"),
    ("TestCutMonodromy", 1, "ChoiceIndependentCutTransport", "frontiers", "finite-exact"),
    ("TransportOrthogonalContragredient", 2, "ContragredientPositroidPacket", "deep_adapters", "finite-exact"),
    ("LiftContragredientSchober", 3, "CyclicSchoberPseudonaturality", "deep_adapters", "conditional-hole"),
    ("BuildNonsplitCech", 1, "NonsplitCechPacket", "frontiers", "finite-exact"),
    ("CompleteSolidDescent", 2, "CompletedSolidDescentPacket", "deep_adapters", "source-scoped"),
    ("PreserveSenResidual", 2, "SolidSenComparison", "deep_adapters", "mixed-exact-source"),
    ("ExchangeFiniteFreeLimit", 2, "FiniteFreeTensorLimitPacket", "deep_adapters", "finite-exact-source"),
    ("LiftUnboundedSolidComparison", 3, "UnboundedSolidComparison", "deep_adapters", "conditional-hole"),
    ("SearchKernelVisibleAdapters", 2, "TypedParetoPortfolio", "search", "checked-proposal"),
    ("RecoverMaskedAdapter", 2, "MaskedRecoveryPacket", "search", "checked-proposal"),
    ("RunBenchmarkHalo", 1, "RecurrentBenchmarkPacket", "halo", "manual-advisory"),
    ("AdjudicateCandidate", 1, "ScopedAtlasDecision", "adjudication", "manual-scoped"),
    ("FormalizeAdapterKernel", 1, "KernelCheckedAdapterPacket", "formal", "kernel-checked"),
    ("ReviewExactness", 1, "PublicationVerdict", "review", "independent-review"),
    ("SynthesizeKernelVisibleReceiver", 2, "GuardedSynthesis", "synthesis", "mixed-authority"),
)


class PublicationError(RuntimeError):
    pass


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def expected(work):
    match = re.search(r"\((evidence/Theory229-[^)]+\.json)\)",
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
        path = f"theory229-{name}-phase-panel.json"; panel = load(path)
        if not valid_digest(panel) or panel["failures"]:
            raise PublicationError(f"invalid phase panel {path}")
        phase_rows.append({"phase": name, "path": path, "digest": panel["digest"],
                           "sha256": file_digest(path), "work_range": [first, last]})
        for work in range(first, last + 1):
            evidence = expected(work); row = load(evidence)
            if not valid_digest(row) or row["work"] != work or row["phase"] != name:
                raise PublicationError(f"receipt mismatch {work}")
            if row["panel_digest"] != panel["digest"] or not all(row["phase_checks"].values()):
                raise PublicationError(f"failed receipt {work}")
            receipts.append({"work": work, "evidence": evidence,
                             "sha256": file_digest(evidence), "document": row["document"]})
    return seal({"schema": "Theory229-campaign-completeness-v1",
                 "phase_panels": phase_rows, "receipts": receipts,
                 "phase_count": len(phase_rows), "receipt_count": len(receipts),
                 "work_range": [FIRST_WORK, LAST_WORK], "historical_work_replays": 0,
                 "automatic_promotions": 0})


def parent_pins():
    governance = load("theory229-governance.json")
    frozen = governance["pins"]["benchmarks"]
    return seal({"schema": "Theory229-parent-pins-v1", "pins": {
        "grammar_manifest_sha256": file_digest(PARENT_GRAMMAR),
        "grammar_target_digest": digest_value(reconstruct_grammar(PARENT_GRAMMAR)),
        "atlas_manifest_sha256": file_digest(PARENT_ATLAS),
        "atlas_target_digest": digest_value(fast_materialize(PARENT_ATLAS)),
        "Theory228_closure_sha256": file_digest("theory228-closure-panel.json"),
        "Theory228_closure_digest": load("theory228-closure-panel.json")["digest"],
        "campaign_contract_sha256": file_digest("theory229-campaign-contract.json"),
        "campaign_contract_digest": load("theory229-campaign-contract.json")["digest"],
        "frozen_benchmark_v6_path": frozen["path"],
        "frozen_benchmark_v6_sha256": file_digest(frozen["path"]),
        "frozen_benchmark_v6_digest": load(frozen["path"])["digest"],
        "published_benchmark_v7_digest": load("benchmark-clients/manifest.json")["digest"],
        "governance_digest": governance["digest"],
    }})


def grammar_bundle(pins):
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), []
    for name, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({"name": f"Theory229Work{work}", "arity": 1,
                         "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                         "guards": list(GUARDS), "lane": "theory229-receipt",
                         "status": "receipt-address", "semantic_executable": False,
                         "executor": None, "residual": "receipt is not itself a proof",
                         "evidence": expected(work), "work": work})
        rows.append({"name": "Theory229Phase" + safe(name).title().replace("-", ""), "arity": 1,
                     "input_sorts": ["TypedClaimFamily"], "output_sort": "ValidatedPhasePacket",
                     "guards": list(GUARDS), "lane": "theory229-phase", "status": "panel-backed",
                     "semantic_executable": False, "executor": None,
                     "residual": "authority remains claim-local", "evidence": expected(last), "work": last})
    for name, arity, output, module, status in SCHEMAS:
        rows.append({"name": "T229" + name, "arity": arity,
                     "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
                     "guards": list(GUARDS), "lane": "theory229-construction-schema", "status": status,
                     "semantic_executable": True, "executor": f"apoly/theory229_{module}.py",
                     "residual": "manual theorem promotion required", "evidence": "theory229-synthesis.json",
                     "work": LAST_WORK})
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    p = pins["pins"]
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": p["grammar_manifest_sha256"], "parent_length": len(parent),
                "parent_target_digest": p["grammar_target_digest"],
                "delta_path": "atlas-deltas/theory229/grammar.jsonl",
                "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
                "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows)}
    return rows, raw, manifest


def coordinate_record(identifier, coordinate_type, carrier, coefficient, values, labels,
                      observer, authority, evidence, guards=(), symmetry=()):
    shape = [len(values)]; source = load(evidence)
    provenance = {"extractor": "Theory229TypedCoordinate/v1", "path": evidence,
                  "source_digest": source["digest"]}
    typed = {"carrier": carrier, "coefficient": coefficient, "coordinate_type": coordinate_type,
             "observer": observer, "values": values,
             "axes": [{"name": "component", "labels": labels}]}
    return {"schema": "Theory229-coordinate-object-v1", "id": identifier,
            "coordinate_type": coordinate_type, "carrier": carrier, "coefficient": coefficient,
            "values": values, "axes": typed["axes"], "shape": shape, "normalization": "literal",
            "observer": observer, "authority": authority, "guards": list(guards),
            "symmetry": list(symmetry), "provenance": provenance,
            "raw_value_hash": digest(values), "shape_hash": digest(shape),
            "typed_value_hash": digest(typed),
            "semantic_hash": digest({"typed": typed, "guards": list(guards),
                                     "symmetry": list(symmetry), "authority": authority})}


def coordinate_bundle():
    rows = [
        coordinate_record("coord-t229-db-harmonic", "EmbeddedProjectorProfile", "nonsplit DB square-zero harmonic block", "Q", [2, 2, 1], ["nonsplit-rank", "split-rank", "difference-rank"], "embedded harmonic graph", "finite-exact-source", "theory229-db-cyclic.json", guards=("even postcohomology only",)),
        coordinate_record("coord-t229-relative-chain", "RelativeCyclicWitnessProfile", "Q[y]/y3 relative to Q[x]/x2", "Q", [4, 2, 1], ["C1-dimension", "boundary-rank", "witness-lines"], "relative cyclic nonboundary", "finite-exact-normalized", "theory229-db-cyclic.json"),
        coordinate_record("coord-t229-koszul", "ParityProjectorProfile", "odd cyclic line", "Q", [0, 1], ["ordinary-rank", "Koszul-rank"], "cyclic harmonic rank", "finite-exact", "theory229-db-cyclic.json"),
        coordinate_record("coord-t229-normalizer", "NormalizerCharacterProfile", "W33 selected apartment normalizer on ambient H1", "Z", [32, 8, 4, 9, 81, 72], ["normalizer-order", "visible-D8", "kernel-order", "small-trace", "large-trace", "gap"], "kernel character non-descent", "finite-exact-source", "theory229-frontiers.json"),
        coordinate_record("coord-t229-mf343", "MFAugmentationProfile", "m2 d8 split octic fourfold", "Z", [512, 343, 169], ["labels", "primitive-rank", "relation-budget"], "augmentation tensor", "finite-exact-source", "theory229-frontiers.json"),
        coordinate_record("coord-t229-cy2401", "PrimitiveChowProfile", "m3 d8 Calabi-Yau octic sixfold", "Z", [4096, 2401, 1695], ["labels", "primitive-rank", "relation-budget"], "Orlov/Chow cycle family", "mixed-exact-source", "theory229-deep-adapters.json"),
        coordinate_record("coord-t229-cy-gram", "TensorGramProfile", "fourfold augmentation tensor", "Z", [8, 1372], ["determinant-base", "determinant-exponent"], "exact Gram determinant", "finite-exact", "theory229-deep-adapters.json"),
        coordinate_record("coord-t229-cut-monodromy", "CutMonodromyProfile", "four addressed cuts", "Z", [4, 1], ["full-turn-order", "unipotent-defect-rank"], "choice-independence", "finite-exact", "theory229-frontiers.json", symmetry=("C4",)),
        coordinate_record("coord-t229-positroid", "ContragredientOrbitProfile", "open Gr(2,4)(F3) positroid", "Z", [130, 28, 11, 9], ["all-planes", "open-planes", "C4-orbits", "D8-orbits"], "contragredient orbit census", "finite-exact", "theory229-deep-adapters.json"),
        coordinate_record("coord-t229-cech", "NonsplitCechProfile", "Q(sqrt2) over Q", "Q", [4, 1, 1], ["tensor-basis", "difference-rank", "equalizer-dimension"], "Cech effectivity", "finite-exact", "theory229-frontiers.json"),
        coordinate_record("coord-t229-solid-sen", "SolidSenGuardProfile", "cusp-torus-Kummer perfectoid product", "Z", [3, 2, 1], ["prime", "Kummer-degree", "Sen-cokernel-lower-bound"], "descent with surviving Sen residual", "mixed-exact-source", "theory229-deep-adapters.json"),
        coordinate_record("coord-t229-search", "RecursiveSearchProfile", "Theory229 typed adapter grammar", "Z", [140, 36, 176, 27, 4], ["inherited", "new", "total", "candidates", "masked-recoveries"], "bounded recursive saturation", "checked-proposal", "theory229-search.json"),
        coordinate_record("coord-t229-adjudication", "CandidateAdjudicationProfile", "Theory229 search portfolio", "Z", [27, 19, 8, 7], ["total", "admitted", "blocked", "false-identifications"], "manual adjudication", "manual-scoped", "theory229-adjudication.json"),
        coordinate_record("coord-t229-halo", "BenchmarkHaloProfile", "four-client recurrent halo", "Z", [15, 9, 4, 0], ["hard-obligations", "partial-witnesses", "structural-attacks", "discharges"], "blind-first benchmark halo", "manual-advisory", "theory229-halo.json"),
        coordinate_record("coord-t229-lean", "FormalAuthorityProfile", "Theory229 selected Lean kernel", "Z", [89, 29, 0], ["declarations", "theorems", "unexpected-axioms"], "Lean declaration export", "kernel-checked", "theory229-lean-build-receipt.json"),
        coordinate_record("coord-t229-corpus", "CorpusReaderProfile", "Theory229 pinned intake", "Z", [8, 4, 3, 5], ["source-trees", "wave-files", "reader-reports", "roles"], "source/provenance census", "protocol-exact", "theory229-governance.json"),
    ]
    if len({row["id"] for row in rows}) != len(rows):
        raise PublicationError("duplicate coordinate ID")
    raw = "".join(atlas_canonical(row) + "\n" for row in rows).encode("ascii")
    parent_count = load("theory228-coordinate-delta.json")["target_count"]
    bundle = seal({"schema": "Theory229-coordinate-delta-v1", "parent_count": parent_count,
                   "parent_delta": "theory228-coordinate-delta.jsonl", "new_count": len(rows),
                   "target_count": parent_count + len(rows), "jsonl": "theory229-coordinate-delta.jsonl",
                   "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": rows})
    return rows, raw, bundle


def fibre(**updates):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
            "orientation": "retained", "occurrence": "retained", "action": "retained",
            "observer_family": "retained", "receiver": "retained", "source_version": "retained",
            "residual_family": "retained", "authority": "scoped",
            "registry_version": "Theory229-v1", **updates}


def node(slug, name, status, carrier, rank=8, lineage="theory229-client", features=None):
    row = {"id": "t229-" + slug, "name": name, "rank": rank, "lineage": lineage,
           "status": status, "carrier": carrier, "fiber": fibre(authority=status, receiver=slug)}
    if features is not None:
        row["features"] = [features]
    return row


def atlas_additions(synthesis, ranking, coordinates):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append(node("theory", "Theory229 kernel-visible adapter campaign", "mixed-authority",
                      "theory229-synthesis.json", rank=145, lineage="theory229"))
    edges.append({"id": "t229-e-parent", "source": "t228-theory", "target": "t229-theory",
                  "kind": "kernel-visible-adapter-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True,
                  "guards": list(GUARDS), "evidence": "theory229-synthesis.json"})
    clients = (
        ("governance", "Theory229 pinned governance", "protocol-exact"),
        ("db-cyclic", "DB and relative-cyclic adapters", "mixed-exact-source"),
        ("frontiers", "four exact adapter frontiers", "mixed-exact-source"),
        ("deep-adapters", "deep geometric adapter passages", "source-scoped"),
        ("search", "recursive kernel-visible search", "checked-proposal"),
        ("halo", "recurrent benchmark halo", "manual-advisory"),
        ("adjudication", "manual candidate adjudication", "manual-scoped"),
        ("review", "independent reconstruction review", "independent-review"),
        ("synthesis", "guarded cross-lineage synthesis", "mixed-authority"),
    )
    for slug, title, status in clients:
        evidence = f"theory229-{slug}.json"
        nodes.append(node("client-" + slug, title, status, evidence, rank=12))
        edges.append({"id": "t229-e-client-" + slug, "source": "t229-client-" + slug,
                      "target": "t229-theory", "kind": "validated-client-of-campaign",
                      "strength": status, "lossy": False, "open_frontier": "conditional" in status,
                      "reflects": True, "guards": list(GUARDS), "evidence": evidence})
    for row in coordinates:
        slug = "coordinate-" + row["id"]
        nodes.append(node(slug, row["id"], row["authority"], row["provenance"]["path"], rank=3,
                          lineage="theory229-coordinate",
                          features=[row["coordinate_type"], row["shape"], row["observer"], row["values"]]))
        nodes[-1]["fiber"].update({"coefficient": row["coefficient"], "coordinate": row["id"],
                                   "axes": row["axes"], "semantic_hash": row["semantic_hash"]})
        edges.append({"id": "t229-e-" + slug, "source": "t229-" + slug,
                      "target": "t229-theory", "kind": "typed-coordinate-in-atlas",
                      "strength": row["authority"], "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS) + row["guards"],
                      "evidence": row["provenance"]["path"]})
    for relative in MODULE_PATHS:
        slug = "formal-" + safe(Path(relative).stem)
        nodes.append(node(slug, Path(relative).stem, "kernel-checked", relative,
                          rank=2, lineage="theory229-formal", features=file_digest(relative)))
        edges.append({"id": "t229-e-" + slug, "source": "t229-" + slug,
                      "target": "t229-theory", "kind": "formal-module-of-campaign",
                      "strength": "kernel-checked", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS),
                      "evidence": "theory229-lean-build-receipt.json"})
    for relative in REPORT_PATHS:
        slug = "reader-" + safe(Path(relative).stem)
        nodes.append(node(slug, Path(relative).stem, "advisory", relative,
                          rank=1, lineage="theory229-reader", features=file_digest(relative)))
        edges.append({"id": "t229-e-" + slug, "source": "t229-" + slug,
                      "target": "t229-theory", "kind": "reader-report-of-campaign",
                      "strength": "advisory", "lossy": False, "open_frontier": True,
                      "reflects": True, "guards": list(GUARDS), "evidence": relative})
    cell_rows = (
        ("db-harmonic", "DB residual through HC0 and embedded harmonic graph", ["t229-client-db-cyclic"]),
        ("normalizer", "full-normalizer character and inertial repair", ["t229-client-frontiers", "t229-client-deep-adapters"]),
        ("mf-chow", "matrix-factorization coordinates and Chow passage", ["t229-client-frontiers", "t229-client-deep-adapters"]),
        ("schober", "cut monodromy and contragredient variance", ["t229-client-frontiers", "t229-client-deep-adapters"]),
        ("solid-sen", "nonsplit descent with surviving Sen residual", ["t229-client-frontiers", "t229-client-deep-adapters"]),
        ("search", "recursive search and manual adjudication", ["t229-client-search", "t229-client-adjudication"]),
        ("halo", "blind and conditioned benchmark halo", ["t229-client-halo"]),
        ("formal-review", "formal kernels and independent review", ["t229-formal-adapterkernel229", "t229-formal-theory229kernel", "t229-client-review"]),
        ("reader-triangle", "three independent discovery readers", ["t229-reader-theory229-db-cyclic-agent-report", "t229-reader-theory229-frontier-agent-report", "t229-reader-theory229-blind-agent-report"]),
        ("unified", "Theory229 kernel-visible synthesis", ["t229-cell-db-harmonic", "t229-cell-normalizer", "t229-cell-mf-chow", "t229-cell-schober", "t229-cell-solid-sen", "t229-cell-search", "t229-cell-halo", "t229-cell-formal-review", "t229-cell-reader-triangle"]),
    )
    for index, (slug, title, incidence) in enumerate(cell_rows):
        cells.append({"id": "t229-cell-" + slug, "name": title, "rank": 16 + index,
                      "status": "guarded-cross-chart", "incidence": incidence,
                      "fiber": fibre(authority="mixed-guarded", receiver=slug)})
    search = load("theory229-search.json"); by_id = {row["candidate_id"]: row for row in search["retained_candidates"]}
    for index, row in enumerate(load("theory229-adjudication.json")["decisions"], 1):
        candidate = by_id[row["candidate_id"]]
        routes.append({"id": f"T229-ADJ-{index:03d}", "role": "manual-adjudication",
                       "status": row["decision"], "evidence": "theory229-adjudication.json",
                       "route": [row["candidate_id"]] + candidate["rules"],
                       "authority": candidate["authority"],
                       "residual": row["missing"] + row["residuals"]})
    for path in sorted((ROOT / "halo-runs/theory229").glob("*.json")):
        packet = load(path)
        routes.append({"id": "T229-HALO-" + safe(packet["id"]).upper(), "role": "benchmark-halo",
                       "status": "hard-state-open", "evidence": str(path.relative_to(ROOT)),
                       "route": [packet["id"], packet["role"]], "authority": "manual-advisory",
                       "residual": "standing obligations remain open"})
    for name, _arity, output, module, status in SCHEMAS:
        routes.append({"id": "T229-SCHEMA-" + safe(name).upper(), "role": "construction-schema",
                       "status": status, "evidence": f"apoly/theory229_{module}.py",
                       "route": [name, output], "authority": status,
                       "residual": "manual theorem promotion required"})
    for row in ranking["candidates"]:
        routes.append({"id": f"T229-SUCCESSOR-{row['rank']:02d}", "role": "ranked-successor",
                       "status": "open", "evidence": "theory229-successor-ranking.json",
                       "route": [row["frontier"]], "authority": "manual-scoped", "residual": row["aim"]})
        residuals.append({"id": f"T229-RESIDUAL-SUCCESSOR-{row['rank']:02d}",
                          "carrier": "t229-theory", "observer": "successor native debt",
                          "kernel": row["frontier"], "zero_means": row["aim"] + " is discharged",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="proposal-only")})
    manifest = load("benchmark-clients/manifest.json")
    for entry in manifest["clients"]:
        spec = load(entry["path"])
        for obligation in spec["hard_obligations"]:
            residuals.append({"id": "T229-RESIDUAL-BENCHMARK-" + safe(obligation["id"]).upper(),
                              "carrier": "t229-theory", "observer": entry["client_id"],
                              "kernel": obligation["id"], "zero_means": "the standing hard obligation has a native proof",
                              "status": obligation["status"], "guards": list(GUARDS),
                              "fiber": fibre(authority="open", receiver=entry["client_id"])})
    for slug, kernel in (
        ("DB-MIXED", "graded Koszul DB-to-relative-cyclic mixed-complex map"),
        ("PROJECTOR-GRAPH", "functorial embedded harmonic projector comparison"),
        ("NORMALIZER-INERTIA", "normalizer-inertial parahoric restriction"),
        ("WEIL-TRACE", "Weil-compatible sheaf-function trace"),
        ("GENERAL-TYPE-ORLOV", "explicit rank-343 exceptional-component mutations"),
        ("SCHOBER-CONTRAGREDIENT", "contragredient braid pseudonaturality"),
        ("UNBOUNDED-SOLID", "unbounded completed tensor-limit comparison"),
        ("NATIVE-BENCHMARK", "same-object benchmark-level comparison squares"),
    ):
        residuals.append({"id": "T229-RESIDUAL-" + slug, "carrier": "t229-theory",
                          "observer": "typed native debt", "kernel": kernel,
                          "zero_means": "the named construction is supplied in its native receiver",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="open")})
    return out


def atlas_bundle(synthesis, ranking, coordinates, pins, coordinate_meta):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions(synthesis, ranking, coordinates)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({"format_version": 2,
                    "identifier": "Coh_poly/Theory229-kernel-visible-adapter-atlas/v1",
                    "work": LAST_WORK, "parent": PARENT_ATLAS,
                    "grammar": "atlas-deltas/theory229/grammar-manifest.json",
                    "halo": "halo-deltas/theory229/manifest.json",
                    "coordinate_registry": {"parent_count": coordinate_meta["parent_count"],
                                            "delta": coordinate_meta["jsonl"],
                                            "count": coordinate_meta["target_count"]},
                    "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
                    "new_counts": {name: len(new[name]) for name in COLLECTIONS},
                    "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
                    "aggregate_theorem": synthesis["aggregate_theorem"]["statement"],
                    "authority": "kernel, exact, source, conditional, review, proposal, and open statuses remain separate"})
    target = dict(overlay); target.update({name: parent[name] + new[name] for name in COLLECTIONS})
    raws, collections, deltas = {}, {}, {}
    for name in COLLECTIONS:
        start, rows = len(parent[name]), new[name]
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + index,
                                       "payload": row}) + "\n" for index, row in enumerate(rows)).encode("ascii")
        raws[name] = raw
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": f"atlas-deltas/theory229/atlas/{name}.jsonl",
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
    for path in sorted((ROOT / "halo-runs/theory229").glob("*.json")):
        packet = load(path)
        if not valid_digest(packet):
            raise PublicationError(f"invalid halo packet {path}")
        rows.append({"path": str(path.relative_to(ROOT)), "schema": packet["schema"],
                     "digest": packet["digest"], "sha256": file_digest(path)})
    if len(rows) != 8:
        raise PublicationError(f"expected 8 halo packets, found {len(rows)}")
    return seal({"schema": "Theory229-halo-delta-manifest-v1", "campaign": "Theory229",
                 "parent_manifest": "halo-deltas/theory228/manifest.json",
                 "parent_manifest_sha256": file_digest("halo-deltas/theory228/manifest.json"),
                 "packets": rows, "packet_count": len(rows),
                 "blind_input_manifest": "benchmark-clients/manifest-v6.json",
                 "published_registry_manifest": "benchmark-clients/manifest-v7.json",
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
    synthesis = load("theory229-synthesis.json"); ranking = load("theory229-successor-ranking.json")
    pins, complete, halo = parent_pins(), completeness(), halo_manifest()
    checker_panel, checker = build_checkers(False)
    replay = load("theory229-deterministic-replay.json"); lean = load("theory229-lean-build-receipt.json")
    assurance = seal({"schema": "Theory229-publication-assurance-v1",
                      "checker_digest": checker["digest"], "replay_digest": replay["digest"],
                      "Lean_digest": lean["digest"], "review_digest": load("theory229-review.json")["digest"],
                      "checks": {"checker_green": checker_panel["failures"] == 0,
                                 "replay_green": load("theory229-replay-computation-panel.json")["failures"] == 0,
                                 "Lean_green": valid_digest(lean) and not lean["unexpected_axioms"],
                                 "review_green": load("theory229-review-computation-panel.json")["failures"] == 0},
                      "blind_isolation": "role-attested; immutable v6 inputs independently audited",
                      "historical_work_replays": 0, "automatic_promotions": 0})
    grammar_rows, grammar_raw, grammar_manifest = grammar_bundle(pins)
    coordinates, coordinate_raw, coordinate_meta = coordinate_bundle()
    atlas_parent, atlas_new, atlas_target, atlas_raw, atlas_manifest = atlas_bundle(
        synthesis, ranking, coordinates, pins, coordinate_meta)
    validate_atlas(atlas_parent, atlas_new, atlas_target)
    benchmark_residuals = sum(row["id"].startswith("T229-RESIDUAL-BENCHMARK-")
                              for row in atlas_new["residual_signatures"])
    checks = {
        "parent_pins_valid": valid_digest(pins),
        "campaign_complete": complete["receipt_count"] == 640 and complete["phase_count"] == 20,
        "assurance_green": all(assurance["checks"].values()),
        "thirty_one_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == len(SCHEMAS) == 31,
        "sixteen_typed_coordinates": len(coordinates) == 16 and sum(row.get("lineage") == "theory229-coordinate" for row in atlas_new["nodes"]) == 16,
        "ten_cross_chart_cells": len(atlas_new["higher_cells"]) == 10,
        "fifteen_benchmark_residuals": benchmark_residuals == 15,
        "eight_halo_packets": halo["packet_count"] == 8,
        "twenty_seven_candidates_adjudicated": len(load("theory229-adjudication.json")["decisions"]) == 27,
        "fifteen_hard_obligations_open": synthesis["benchmark_state"]["hard_obligations"] == 15 and synthesis["benchmark_state"]["open"] == 15 and not synthesis["benchmark_state"]["hard_discharges"],
        "six_successors_retained": len(ranking["candidates"]) == 6,
        "immutable_blind_parent": pins["pins"]["frozen_benchmark_v6_path"] == "benchmark-clients/manifest-v6.json",
        "v7_registry_published": load("benchmark-clients/manifest.json")["registry_version"] == 7,
        "zero_replays_and_promotions": complete["historical_work_replays"] == complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory229-publication-panel-v1", "theory": 229,
                            "parent_pins_digest": pins["digest"], "completeness_digest": complete["digest"],
                            "assurance_digest": assurance["digest"], "ranking_digest": ranking["digest"],
                            "coordinate_delta_digest": coordinate_meta["digest"],
                            "halo_manifest_digest": halo["digest"],
                            "grammar_target_digest": grammar_manifest["target_digest"],
                            "atlas_target_digest": atlas_manifest["target_semantic_digest"],
                            "historical_work_replays": 0, "automatic_promotions": 0}, checks)
    if panel["failures"]:
        raise PublicationError(f"publication checks failed: {checks}")
    counts = atlas_manifest["top_level_overlay"]["global_counts"]
    discovery_lines = "\n".join(f"- {row}" for row in synthesis["discovery_summary"])
    successor_lines = "\n".join(f"{row['rank']}. **{row['frontier']}** — {row['aim']}."
                                  for row in ranking["candidates"])
    document = f"""# Theory 229: Kernel-Visible Adapters

{synthesis['aggregate_theorem']['statement']}

## Main discoveries

{discovery_lines}

## Recurrent benchmark halo

The blind packet was frozen against immutable benchmark registry v6 before internal or literature
conditioning. Nine bounded partial witnesses sharpened the four clients, but all 15 hard
obligations remain open. The append-only registry is now v7. Blindness is a documented role
protocol, not cryptographic process isolation.

## Typed coordinates and global atlas

Sixteen carrier- and authority-guarded coordinates expose projector deformation, parity,
normalizer character, matrix-factorization and Chow ranks, monodromy, contragredient orbits,
non-split descent, Sen residuals, search, adjudication, halo, formal, and provenance profiles.
The reconstructed atlas contains {counts['nodes']} nodes, {counts['edges']} edges,
{counts['higher_cells']} higher cells, {counts['proof_routes']} proof routes, and
{counts['residual_signatures']} residual signatures.

## Successor frontier

{successor_lines}

## Closure

The 640-work ledger, 20 phase panels, eight halo packets, 31 executable construction schemas,
16 typed coordinates, 29 Lean theorems, exact reconstruction review, deterministic replay,
grammar reconstruction, and atlas reconstruction pass. No full graded DB comparison, arbitrary
classical-Hodge theorem, parahoric-to-Newton globalization, schober equivalence, unbounded solid
comparison, categorical-Kahler conjecture, measurable-rigidity theorem, or standing benchmark
obligation is claimed.
"""
    roadmap = f"""# Theory 229 roadmap update

Theory 229 turns five missing-adapter frontiers into a common kernel-visible pattern. Coarse
agreement is insufficient whenever the quotient kernel remains visible to a demanded observer;
the needed repair is identified by an explicit residual such as an embedded projector graph,
inertia character, full-turn monodromy, contragredient action, exceptional Orlov component, or
Sen cokernel.

The next work should prioritize the graded DB mixed-complex lift and full inertial/Weil transport,
then use their residual calculus to drive the general-type Chow mutation, categorical schober,
and unbounded solid lanes. The adapter foundry should anti-unify these successful repairs while
keeping every authority and native-realization guard. All four recurrent benchmark clients and
all fifteen hard obligations remain open.

> **Freeze evidence, not ontology.**
"""
    outputs = {
        ROOT / "theory229-parent-pins.json": json_bytes(pins),
        ROOT / "theory229-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory229-publication-assurance.json": json_bytes(assurance),
        ROOT / "theory229-coordinate-delta.json": json_bytes(coordinate_meta),
        ROOT / "theory229-coordinate-delta.jsonl": coordinate_raw,
        ROOT / "theory229-closure-panel.json": json_bytes(panel),
        ROOT / "theory-229.md": document.encode(),
        ROOT / "theory229-roadmap-update.md": roadmap.encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
        HALO_DIRECTORY / "manifest.json": json_bytes(halo),
    }
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs)
        if digest_value(reconstruct_grammar("atlas-deltas/theory229/grammar-manifest.json")) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory229/atlas/manifest.json")) != atlas_manifest["target_semantic_digest"]:
            raise PublicationError("installed atlas reconstruction failed")
    return panel


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"],
                      "atlas_target": panel["atlas_target_digest"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
