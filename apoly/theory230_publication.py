#!/usr/bin/env python3
"""Publish Theory230 benchmark, grammar, coordinate, halo, and atlas deltas."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re
from pathlib import Path

from atlas_delta_adapter import canonical as atlas_canonical, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory230_campaign import PHASES
from theory230_common import (FIRST_WORK, LAST_WORK, ROOT, digest, file_digest,
                              finalize_panel, load, safe, seal, valid_digest)


PARENT_GRAMMAR = "atlas-deltas/theory229/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory229/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory230"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
HALO_DIRECTORY = ROOT / "halo-deltas/theory230"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")
MODULE_PATHS = ("env-lean/EnvLean/NativeRepair230.lean",
                "env-lean/EnvLean/Theory230Kernel.lean", "env-lean/Theory230Export.lean")
REPORT_PATHS = ("theory230-db-koszul-agent-report.md", "theory230-inertial-weil-agent-report.md",
                "theory230-corpus-agent-report.md", "theory230-blind-agent-report.md")
GUARDS = (
    "carrier, coefficient, chain degree, real rank, filtration, and parity retained",
    "action, isotropy, Galois inertia, Frobenius, Newton labels, and variance separated",
    "kernel, projector, source companion, native receiver, and residual retained",
    "finite exact, source-scoped, conditional, formal, review, and proposal authority separated",
    "search proposes; manual adjudication and native proof promote",
)
SCHEMAS = (
    ("PinNativeRepairGovernance", 1, "SourcePinnedCampaign", "governance", "protocol-exact"),
    ("BuildNormalizedRelativeMixedComplex", 2, "RelativeMixedComplex", "db_transgression", "finite-exact"),
    ("DetectConnesBoundary", 2, "HN1Transgression", "db_transgression", "finite-exact-source"),
    ("RejectHN0Lift", 2, "NegativeCyclicObstruction", "db_transgression", "kernel-checked"),
    ("RequestDBSourceCompanion", 1, "DBSourceCompanionHole", "db_transgression", "conditional-hole"),
    ("BuildBetaDefectCocycle", 2, "FilteredCorrectionPacket", "hodge_defect", "mixed-exact-source"),
    ("BuildFullNormalizerGroupoid", 1, "NormalizerActionGroupoid", "inertial_weil", "finite-exact"),
    ("TakeObserverMinimalIsotropy", 2, "H1MinimalReceiver", "inertial_weil", "finite-exact"),
    ("AttachIntegralSmithSeparator", 2, "IsotropySmithPacket", "inertial_weil", "finite-exact"),
    ("SeparateWeilAndNewton", 3, "ParahoricWeilNewtonContract", "inertial_weil", "source-interface"),
    ("ProjectOrlovEulerOrthogonal", 3, "OrlovMutationProjector", "native_repairs", "kernel-checked-schema"),
    ("RequestRank343CycleMatrix", 1, "GeneralTypeChowHole", "native_repairs", "conditional-hole"),
    ("TransportContragredientGroupoid", 2, "ContragredientFiniteShadow", "native_repairs", "finite-exact"),
    ("BuildSignedRetractProjector", 2, "CategoricalProjector", "categorical_repair", "mixed-exact-source"),
    ("TargetPeriodicSODDuality", 2, "PeriodicSODContragredientTarget", "categorical_repair", "source-scoped"),
    ("ExtendCechToBoundedPerfect", 2, "BoundedPerfectDescent", "native_repairs", "finite-exact"),
    ("GuardUnboundedByFiniteTor", 2, "FiniteTorCompletedBaseChange", "solid_finite_tor", "source-scoped"),
    ("RejectUnrestrictedTensorLimit", 2, "UniformSupportObstruction", "solid_finite_tor", "finite-exact"),
    ("AntiUnifyKernelVisibleRepair", 3, "NativeRepairSchema", "search", "checked-proposal"),
    ("SearchNativeRepairFoundry", 3, "TypedParetoPortfolio", "search", "checked-proposal"),
    ("RecoverMaskedRepair", 2, "MaskedRecoveryPacket", "search", "checked-proposal"),
    ("RejectHostileErasure", 2, "TypedSeparator", "search", "checked-proposal"),
    ("RunBlindBenchmarkHalo", 1, "BlindBenchmarkPacket", "halo", "manual-advisory"),
    ("RunConditionedCorpusHalo", 2, "ConditionedBenchmarkPacket", "halo", "manual-advisory"),
    ("AdjudicateNativeRepair", 1, "ScopedAtlasDecision", "adjudication", "manual-scoped"),
    ("FormalizeNativeRepairKernel", 1, "KernelCheckedRepairPacket", "formal", "kernel-checked"),
    ("ReconstructFiniteReceivers", 1, "IndependentReconstruction", "checkers", "independent-review"),
    ("ReviewNativeRepairScope", 1, "PublicationVerdict", "review", "independent-review"),
    ("SynthesizeNativeRepairCampaign", 2, "GuardedSynthesis", "synthesis", "mixed-authority"),
)


class PublicationError(RuntimeError):
    pass


def json_bytes(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True) + "\n").encode()


def expected(work):
    match = re.search(r"\((evidence/Theory230-[^)]+\.json)\)",
                      (ROOT / f"work-{work}.md").read_text())
    if not match or not (ROOT / match.group(1)).is_file():
        raise PublicationError(f"missing Work/evidence address {work}")
    return match.group(1)


def phase_bounds():
    for index, (name, *_rest) in enumerate(PHASES):
        first = FIRST_WORK + 32 * index
        yield name, first, first + 31


def completeness():
    phases, receipts = [], []
    for name, first, last in phase_bounds():
        path = f"theory230-{name}-phase-panel.json"; panel = load(path)
        if not valid_digest(panel) or panel["failures"]:
            raise PublicationError(f"invalid phase panel {path}")
        phases.append({"phase": name, "path": path, "digest": panel["digest"],
                       "sha256": file_digest(path), "work_range": [first, last]})
        for work in range(first, last + 1):
            evidence = expected(work); row = load(evidence)
            if not valid_digest(row) or row["work"] != work or row["phase"] != name:
                raise PublicationError(f"receipt mismatch {work}")
            if row["panel_digest"] != panel["digest"] or not all(row["phase_checks"].values()):
                raise PublicationError(f"failed receipt {work}")
            receipts.append({"work": work, "evidence": evidence,
                             "sha256": file_digest(evidence), "document": row["document"]})
    return seal({"schema": "Theory230-campaign-completeness-v1",
                 "phase_panels": phases, "receipts": receipts,
                 "phase_count": len(phases), "receipt_count": len(receipts),
                 "work_range": [FIRST_WORK, LAST_WORK],
                 "historical_work_replays": 0, "automatic_promotions": 0})


def benchmark_bundle():
    parent = load("benchmark-clients/manifest-v7.json")
    halo = load("theory230-halo.json")
    by_client = {}
    for row in halo["obligations"]:
        by_client.setdefault(row["client"], []).append(row)
    packets, entries = {}, []
    for entry in parent["clients"]:
        old = load(entry["path"]); packet = copy.deepcopy(old); packet.pop("digest", None)
        client = entry["client_id"]; rows = by_client[client]
        packet.update({
            "schema": "BenchmarkClientSpec-v8", "spec_version": 8,
            "previous_packet_digest": old["digest"],
            "campaign_state": {
                "campaign": "Theory230", "authority": "append-only bounded campaign delta; all standing obligations remain open",
                "bounded_advances": [row["Theory230_gain"] for row in rows],
                "remaining_native_inputs": [row["remaining_native_input"] for row in rows],
                "hard_discharges": [],
                "next_exact_input": next((row["remaining_native_input"] for row in rows if row["conditioned_status"] != "no-discharge"), rows[0]["remaining_native_input"]),
            },
        })
        packet["version_pins"] = {**packet.get("version_pins", {}),
                                  "Theory230_governance_digest": load("theory230-governance.json")["digest"],
                                  "parent_v7_manifest_digest": parent["digest"],
                                  "source_policy": "exact, formal, source-scoped, conditional, review, and proposal authority remain separate"}
        packet = seal(packet); path = f"benchmark-clients/{client}-v8.json"
        packets[path] = packet
        entries.append({"client_id": client, "path": path, "digest": packet["digest"], "spec_version": 8})
    manifest = seal({"schema": "BenchmarkClientManifest-v8", "registry_version": 8,
                     "previous_manifest_path": "benchmark-clients/manifest-v7.json",
                     "previous_manifest_digest": parent["digest"], "clients": entries,
                     "policy": parent["policy"], "hard_discharge_count": 0,
                     "automatic_promotions": 0})
    return packets, manifest


def grammar_bundle():
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), []
    for name, first, last in phase_bounds():
        for work in range(first, last + 1):
            rows.append({"name": f"Theory230Work{work}", "arity": 1,
                         "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
                         "guards": list(GUARDS), "lane": "theory230-receipt",
                         "status": "receipt-address", "semantic_executable": False,
                         "executor": None, "residual": "receipt is not itself a proof",
                         "evidence": expected(work), "work": work})
        rows.append({"name": "Theory230Phase" + safe(name).title().replace("-", ""),
                     "arity": 1, "input_sorts": ["TypedClaimFamily"],
                     "output_sort": "ValidatedPhasePacket", "guards": list(GUARDS),
                     "lane": "theory230-phase", "status": "panel-backed",
                     "semantic_executable": False, "executor": None,
                     "residual": "authority remains claim-local", "evidence": expected(last), "work": last})
    for name, arity, output, module, status in SCHEMAS:
        rows.append({"name": "T230" + name, "arity": arity,
                     "input_sorts": ["TypedPacket"] * arity, "output_sort": output,
                     "guards": list(GUARDS), "lane": "theory230-construction-schema",
                     "status": status, "semantic_executable": True,
                     "executor": f"apoly/theory230_{module}.py",
                     "residual": "manual theorem promotion required",
                     "evidence": "theory230-synthesis.json", "work": LAST_WORK})
    for index, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + index}"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows)).encode("ascii")
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
                "parent_manifest_sha256": file_digest(PARENT_GRAMMAR), "parent_length": len(parent),
                "parent_target_digest": digest_value(parent),
                "delta_path": "atlas-deltas/theory230/grammar.jsonl",
                "delta_sha256": hashlib.sha256(raw).hexdigest(), "delta_length": len(rows),
                "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows)}
    return rows, raw, manifest


def coordinate(identifier, kind, carrier, coefficient, values, labels, observer, authority, evidence, guards=()):
    source = load(evidence); shape = [len(values)]
    typed = {"carrier": carrier, "coefficient": coefficient, "coordinate_type": kind,
             "observer": observer, "values": values,
             "axes": [{"name": "component", "labels": labels}]}
    return {"schema": "Theory230-coordinate-object-v1", "id": identifier,
            "coordinate_type": kind, "carrier": carrier, "coefficient": coefficient,
            "values": values, "axes": typed["axes"], "shape": shape, "normalization": "literal",
            "observer": observer, "authority": authority, "guards": list(guards), "symmetry": [],
            "provenance": {"extractor": "Theory230TypedCoordinate/v1", "path": evidence,
                           "source_digest": source["digest"]},
            "raw_value_hash": digest(values), "shape_hash": digest(shape),
            "typed_value_hash": digest(typed),
            "semantic_hash": digest({"typed": typed, "guards": list(guards), "authority": authority})}


def coordinate_bundle():
    rows = [
        coordinate("coord-t230-db-transgression", "MixedComplexTransgressionProfile", "dual-number relative mixed complex", "Q", [1, 2, 1], ["boundary-rank", "Euler-detection", "HN-degree"], "nonzero Connes transgression", "finite-exact-source", "theory230-db-transgression.json"),
        coordinate("coord-t230-beta-defect", "FilteredDefectProfile", "Q[x,y]/(x2,y2)", "Q", [1, 0, 0, 7], ["raw-rank", "corrected-linear-rank", "corrected-quadratic-rank", "checked-degrees"], "Beta correction cocycle", "mixed-exact-source", "theory230-hodge-defect.json"),
        coordinate("coord-t230-normalizer-groupoid", "ActionGroupoidProfile", "W33 selected apartment normalizer", "Z", [32, 8, 256, 4], ["group-order", "objects", "arrows", "chamber-stabilizer"], "full arrow receiver", "finite-exact", "theory230-inertial-weil.json"),
        coordinate("coord-t230-observer-minimum", "ObserverMinimalReceiverProfile", "ambient H1 normalizer action", "Z", [256, 128, 64, 16, 2], ["full-rank", "H1-minimal-rank", "bare-rank", "quotient-order", "residual-isotropy"], "observer-relative quotient", "finite-exact", "theory230-inertial-weil.json"),
        coordinate("coord-t230-isotropy-character", "NormalizerCharacterProfile", "ambient H1", "Z", [81, 9, 45, 36, 72], ["identity-trace", "involution-trace", "trivial-multiplicity", "sign-multiplicity", "gap"], "integral isotropy separator", "finite-exact", "theory230-inertial-weil.json"),
        coordinate("coord-t230-smith", "IntegralSmithProfile", "trace-9 involution minus identity", "Z", [36, 36, 36, 36], ["rank-Q", "rank-F2", "rank-F3", "rank-F5"], "coefficient-stable separator", "finite-exact", "theory230-inertial-weil.json"),
        coordinate("coord-t230-weil", "FiniteWeilTraceProfile", "split F3 fixture", "Z", [-80, -80, -8, -8], ["kernel-1", "kernel-2", "other-1", "other-2"], "constant Weil trace", "finite-exact-control", "theory230-inertial-weil.json"),
        coordinate("coord-t230-orlov", "OrlovProjectorProfile", "five-dimensional Euler control", "Q", [5, 2, 3, 0], ["ambient-rank", "exceptional-rank", "projector-rank", "orthogonality-defect"], "mutation projection", "kernel-checked-schema", "theory230-native-repairs.json"),
        coordinate("coord-t230-mf343", "GeneralTypeMutationFrontier", "rank-343 octic MF family", "Z", [512, 343, 169, 2, 3], ["generators", "primitive-rank", "relations", "exceptional-components", "missing-data-kinds"], "same-object Chow frontier", "source-interface", "theory230-native-repairs.json"),
        coordinate("coord-t230-contragredient", "ContragredientGroupoidProfile", "Gr(2,4)(F3)", "Z", [130, 390, 0, 0, 0], ["objects", "arrows-tested", "composition-failures", "involution-failures", "target-failures"], "strict inverse-transpose duality", "finite-exact", "theory230-native-repairs.json"),
        coordinate("coord-t230-cech-perfect", "BoundedPerfectDescentProfile", "Q(sqrt2)/Q bounded complex", "Z", [2, 1, 1, 0, 0], ["degree0-equalizer", "degree1-equalizer", "differential-rank", "chain-square-defect", "H1"], "bounded-perfect Cech descent", "finite-exact", "theory230-native-repairs.json"),
        coordinate("coord-t230-finite-tor", "FiniteTorProfile", "completed base change", "Z", [0, 1, 9], ["amplitude-low", "amplitude-high", "tested-truncations"], "unbounded completeness guard", "source-scoped", "theory230-solid-finite-tor.json"),
        coordinate("coord-t230-radon", "SignedRetractProfile", "rank-two Radon control", "Z", [0, 1], ["signed-idempotence-defect", "erased-sign-defect"], "categorical projector", "mixed-exact-source", "theory230-categorical-repair.json"),
        coordinate("coord-t230-search", "NativeRepairSearchProfile", "Theory230 foundry", "Z", [176, 39, 215, 33, 6, 7], ["inherited", "new", "total", "candidates", "masked", "hostile-rejected"], "bounded recursive search", "checked-proposal", "theory230-search.json"),
        coordinate("coord-t230-adjudication", "CandidateAdjudicationProfile", "Theory230 search portfolio", "Z", [33, 26, 6, 1, 12], ["total", "admitted", "blocked", "rejected-control", "false-identifications"], "manual adjudication", "manual-scoped", "theory230-adjudication.json"),
        coordinate("coord-t230-halo", "BenchmarkHaloProfile", "four-client recurrent halo", "Z", [15, 7, 0], ["hard-obligations", "structural-advances", "discharges"], "blind-first halo", "manual-advisory", "theory230-halo.json"),
        coordinate("coord-t230-lean", "FormalAuthorityProfile", "Theory230 Lean kernel", "Z", [59, 29, 0], ["declarations", "theorems", "unexpected-axioms"], "declaration export", "kernel-checked", "theory230-lean-build-receipt.json"),
    ]
    raw = "".join(atlas_canonical(row) + "\n" for row in rows).encode("ascii")
    parent_count = load("theory229-coordinate-delta.json")["target_count"]
    meta = seal({"schema": "Theory230-coordinate-delta-v1", "parent_count": parent_count,
                 "parent_delta": "theory229-coordinate-delta.jsonl", "new_count": len(rows),
                 "target_count": parent_count + len(rows), "jsonl": "theory230-coordinate-delta.jsonl",
                 "jsonl_sha256": hashlib.sha256(raw).hexdigest(), "records": rows})
    return rows, raw, meta


def fibre(**updates):
    return {"carrier": "typed-complex", "coefficient": "retained", "grading": "retained",
            "orientation": "retained", "occurrence": "retained", "action": "retained",
            "observer_family": "retained", "receiver": "retained", "source_version": "retained",
            "residual_family": "retained", "authority": "scoped",
            "registry_version": "Theory230-v1", **updates}


def node(slug, name, status, carrier, rank=8, lineage="theory230-client", features=None):
    row = {"id": "t230-" + slug, "name": name, "rank": rank, "lineage": lineage,
           "status": status, "carrier": carrier,
           "fiber": fibre(authority=status, receiver=slug)}
    if features is not None:
        row["features"] = [features]
    return row


def atlas_additions(coordinates, benchmark_manifest):
    out = {name: [] for name in COLLECTIONS}
    nodes, edges, cells, routes, residuals = (out[name] for name in COLLECTIONS)
    nodes.append(node("theory", "Theory230 native-repair campaign", "mixed-authority",
                      "theory230-synthesis.json", rank=146, lineage="theory230"))
    edges.append({"id": "t230-e-parent", "source": "t229-theory", "target": "t230-theory",
                  "kind": "kernel-visible-native-repair-extension", "strength": "append-only",
                  "lossy": False, "open_frontier": True, "reflects": True,
                  "guards": list(GUARDS), "evidence": "theory230-synthesis.json"})
    clients = (
        ("governance", "pinned Theory230 governance", "protocol-exact"),
        ("db-transgression", "DB relative-cyclic transgression", "finite-exact-source"),
        ("hodge-defect", "filtered Beta defect repair", "mixed-exact-source"),
        ("inertial-weil", "normalizer and Weil/Newton receiver", "mixed-exact-source"),
        ("native-repairs", "Orlov, contragredient, and bounded-perfect repairs", "mixed-exact-source"),
        ("solid-finite-tor", "finite-Tor solid repair", "source-scoped"),
        ("categorical-repair", "signed categorical projector", "mixed-exact-source"),
        ("search", "recursive native-repair foundry", "checked-proposal"),
        ("adjudication", "manual candidate adjudication", "manual-scoped"),
        ("halo", "recurrent benchmark halo", "manual-advisory"),
        ("checkers", "independent finite reconstruction", "independent-review"),
        ("review", "independent scope review", "independent-review"),
        ("synthesis", "guarded native-repair synthesis", "mixed-authority"),
    )
    for slug, title, status in clients:
        evidence = "theory230-independent-reconstruction.json" if slug == "checkers" else f"theory230-{slug}.json"
        nodes.append(node("client-" + slug, title, status, evidence, rank=12))
        edges.append({"id": "t230-e-client-" + slug, "source": "t230-client-" + slug,
                      "target": "t230-theory", "kind": "validated-client-of-campaign",
                      "strength": status, "lossy": False, "open_frontier": "conditional" in status,
                      "reflects": True, "guards": list(GUARDS), "evidence": evidence})
    for row in coordinates:
        slug = "coordinate-" + row["id"]
        nodes.append(node(slug, row["id"], row["authority"], row["provenance"]["path"],
                          rank=3, lineage="theory230-coordinate",
                          features=[row["coordinate_type"], row["shape"], row["observer"], row["values"]]))
        nodes[-1]["fiber"].update({"coefficient": row["coefficient"], "coordinate": row["id"],
                                   "axes": row["axes"], "semantic_hash": row["semantic_hash"]})
        edges.append({"id": "t230-e-" + slug, "source": "t230-" + slug,
                      "target": "t230-theory", "kind": "typed-coordinate-in-atlas",
                      "strength": row["authority"], "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS) + row["guards"],
                      "evidence": row["provenance"]["path"]})
    for relative in MODULE_PATHS:
        slug = "formal-" + safe(Path(relative).stem)
        nodes.append(node(slug, Path(relative).stem, "kernel-checked", relative,
                          rank=2, lineage="theory230-formal", features=file_digest(relative)))
        edges.append({"id": "t230-e-" + slug, "source": "t230-" + slug,
                      "target": "t230-theory", "kind": "formal-module-of-campaign",
                      "strength": "kernel-checked", "lossy": False, "open_frontier": False,
                      "reflects": True, "guards": list(GUARDS),
                      "evidence": "theory230-lean-build-receipt.json"})
    for relative in REPORT_PATHS:
        slug = "reader-" + safe(Path(relative).stem)
        nodes.append(node(slug, Path(relative).stem, "advisory", relative,
                          rank=1, lineage="theory230-reader", features=file_digest(relative)))
        edges.append({"id": "t230-e-" + slug, "source": "t230-" + slug,
                      "target": "t230-theory", "kind": "reader-report-of-campaign",
                      "strength": "advisory", "lossy": False, "open_frontier": True,
                      "reflects": True, "guards": list(GUARDS), "evidence": relative})
    cell_rows = (
        ("db", "HC0 survival, HN0 obstruction, and HN1 transgression", ["t230-client-db-transgression"]),
        ("filtered", "Beta correction and DB filtration", ["t230-client-hodge-defect", "t230-client-db-transgression"]),
        ("normalizer", "full arrows, observer quotient, Weil and Newton guards", ["t230-client-inertial-weil"]),
        ("orlov", "Euler mutation projector and rank-343 frontier", ["t230-client-native-repairs"]),
        ("categorical", "contragredient variance and signed retract", ["t230-client-native-repairs", "t230-client-categorical-repair"]),
        ("solid", "bounded-perfect and finite-Tor descent", ["t230-client-native-repairs", "t230-client-solid-finite-tor"]),
        ("foundry", "anti-unified search and adjudication", ["t230-client-search", "t230-client-adjudication"]),
        ("halo", "blind and conditioned benchmark halo", ["t230-client-halo"]),
        ("assurance", "formal kernels and independent reconstruction", ["t230-client-checkers", "t230-client-review"]),
        ("unified", "Theory230 guarded synthesis", ["t230-cell-db", "t230-cell-filtered", "t230-cell-normalizer", "t230-cell-orlov", "t230-cell-categorical", "t230-cell-solid", "t230-cell-foundry", "t230-cell-halo", "t230-cell-assurance"]),
    )
    for index, (slug, title, incidence) in enumerate(cell_rows):
        cells.append({"id": "t230-cell-" + slug, "name": title, "rank": 16 + index,
                      "status": "guarded-cross-chart", "incidence": incidence,
                      "fiber": fibre(authority="mixed-guarded", receiver=slug)})
    search = load("theory230-search.json")
    by_id = {row["candidate_id"]: row for row in search["retained_candidates"]}
    for index, decision in enumerate(load("theory230-adjudication.json")["decisions"], 1):
        candidate = by_id[decision["candidate_id"]]
        routes.append({"id": f"T230-ADJ-{index:03d}", "role": "manual-adjudication",
                       "status": decision["decision"], "evidence": "theory230-adjudication.json",
                       "route": [decision["candidate_id"]] + candidate["rules"],
                       "authority": candidate["authority"],
                       "residual": decision["missing"] + decision["residuals"]})
    for index, row in enumerate(load("theory230-halo.json")["obligations"], 1):
        routes.append({"id": f"T230-HALO-{index:02d}", "role": "benchmark-halo",
                       "status": row["conditioned_status"], "evidence": "theory230-halo.json",
                       "route": [row["client"], row["obligation_id"]], "authority": "manual-advisory",
                       "residual": row["remaining_native_input"]})
    for name, _arity, output, module, status in SCHEMAS:
        routes.append({"id": "T230-SCHEMA-" + safe(name).upper(), "role": "construction-schema",
                       "status": status, "evidence": f"apoly/theory230_{module}.py",
                       "route": [name, output], "authority": status,
                       "residual": "manual theorem promotion required"})
    for row in load("theory230-synthesis.json")["ranked_successors"]:
        routes.append({"id": f"T230-SUCCESSOR-{row['rank']:02d}", "role": "ranked-successor",
                       "status": "open", "evidence": "theory230-synthesis.json",
                       "route": [row["name"]], "authority": "manual-scoped", "residual": row["scope"]})
        residuals.append({"id": f"T230-RESIDUAL-SUCCESSOR-{row['rank']:02d}",
                          "carrier": "t230-theory", "observer": "successor native debt",
                          "kernel": row["name"], "zero_means": row["scope"] + " is discharged",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="proposal-only")})
    for entry in benchmark_manifest["clients"]:
        spec = load(entry["path"]) if (ROOT / entry["path"]).is_file() else None
        obligations = spec["hard_obligations"] if spec else next(
            load(old["path"])["hard_obligations"] for old in load("benchmark-clients/manifest-v7.json")["clients"] if old["client_id"] == entry["client_id"])
        for obligation in obligations:
            residuals.append({"id": "T230-RESIDUAL-BENCHMARK-" + safe(obligation["id"]).upper(),
                              "carrier": "t230-theory", "observer": entry["client_id"],
                              "kernel": obligation["id"], "zero_means": "the standing hard obligation has a native proof",
                              "status": obligation["status"], "guards": list(GUARDS),
                              "fiber": fibre(authority="open", receiver=entry["client_id"])})
    for slug, kernel in (
        ("DB-SOURCE-COMPANION", "filtered graded source eta_r mapping to omega_r"),
        ("PARAHORIC-WEIL", "normalizer-to-parahoric lift and Weil sheaf-function trace"),
        ("NEWTON-LABEL", "external admissible Newton-label attachment"),
        ("RANK343-EULER", "two 512-entry Euler rows and exceptional Gram"),
        ("RANK343-CHOW", "projected same-object CH2 cycle matrix"),
        ("SCHOBER-PSEUDONATURALITY", "contragredient braid pseudonaturality"),
        ("CONTINUOUS-TOWER", "continuous completed tensor/inverse-limit exchange"),
        ("NATIVE-BENCHMARK", "standing benchmark comparison squares"),
    ):
        residuals.append({"id": "T230-RESIDUAL-" + slug, "carrier": "t230-theory",
                          "observer": "typed native debt", "kernel": kernel,
                          "zero_means": "the named construction exists in its native receiver",
                          "status": "open", "guards": list(GUARDS),
                          "fiber": fibre(authority="open")})
    return out


def atlas_bundle(coordinates, benchmark_manifest, coordinate_meta):
    parent = fast_materialize(PARENT_ATLAS); new = atlas_additions(coordinates, benchmark_manifest)
    overlay = {key: value for key, value in parent.items() if key not in new}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory230-native-repair-atlas/v1", "work": LAST_WORK,
        "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory230/grammar-manifest.json",
        "halo": "halo-deltas/theory230/manifest.json",
        "benchmark_registry": "benchmark-clients/manifest-v8.json",
        "coordinate_registry": {"parent_count": coordinate_meta["parent_count"],
                                "delta": coordinate_meta["jsonl"],
                                "count": coordinate_meta["target_count"]},
        "global_counts": {name: len(parent[name]) + len(new[name]) for name in COLLECTIONS},
        "new_counts": {name: len(new[name]) for name in COLLECTIONS},
        "global_frontiers": list(parent.get("global_frontiers", [])) +
                            [row["id"] for row in new["residual_signatures"]],
        "aggregate_theorem": load("theory230-synthesis.json")["campaign_thesis"],
        "authority": "kernel, exact, source, conditional, review, proposal, and open statuses remain separate",
    })
    target = dict(overlay); target.update({name: parent[name] + new[name] for name in COLLECTIONS})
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
        deltas[name] = {"path": f"atlas-deltas/theory230/atlas/{name}.jsonl",
                        "file_sha256": hashlib.sha256(raw).hexdigest(), "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
                "parent_manifest_sha256": file_digest(PARENT_ATLAS),
                "parent_semantic_digest": digest_value(parent), "collections": collections,
                "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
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
    for path in ("theory230-halo.json", "theory230-halo-computation-panel.json",
                 "theory230-blind-agent-report.md", "theory230-corpus-agent-report.md"):
        full = ROOT / path
        rows.append({"path": path, "sha256": file_digest(path),
                     "digest": load(path)["digest"] if path.endswith(".json") else None,
                     "kind": "packet" if path.endswith(".json") else "role-report"})
    return seal({"schema": "Theory230-halo-delta-manifest-v1", "campaign": "Theory230",
                 "parent_manifest": "halo-deltas/theory229/manifest.json",
                 "parent_manifest_sha256": file_digest("halo-deltas/theory229/manifest.json"),
                 "packets": rows, "packet_count": len(rows),
                 "blind_input_manifest": "benchmark-clients/manifest-v7.json",
                 "published_registry_manifest": "benchmark-clients/manifest-v8.json",
                 "blind_isolation": "role-attested; not cryptographically sandboxed",
                 "automatic_promotions": 0})


def install(outputs, mutable=()):
    mutable = {ROOT / path for path in mutable}
    for path, data in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists() and path.read_bytes() != data and path not in mutable:
            raise PublicationError(f"immutable output differs: {path.relative_to(ROOT)}")
        if not path.exists() or path.read_bytes() != data:
            path.write_bytes(data)


def build(write=False):
    complete = completeness(); benchmark_packets, benchmark_manifest = benchmark_bundle()
    grammar_rows, grammar_raw, grammar_manifest = grammar_bundle()
    coordinates, coordinate_raw, coordinate_meta = coordinate_bundle()
    parent, new, target, atlas_raw, atlas_manifest = atlas_bundle(
        coordinates, benchmark_manifest, coordinate_meta)
    validate_atlas(parent, new, target)
    halo = halo_manifest(); replay = load("theory230-deterministic-replay.json")
    assurance = seal({
        "schema": "Theory230-publication-assurance-v1",
        "checker_digest": load("theory230-independent-reconstruction.json")["digest"],
        "replay_digest": replay["digest"],
        "Lean_digest": load("theory230-lean-build-receipt.json")["digest"],
        "review_digest": load("theory230-review.json")["digest"],
        "checks": {
            "checker_green": load("theory230-checkers-computation-panel.json")["failures"] == 0,
            "replay_green": load("theory230-replay-computation-panel.json")["failures"] == 0,
            "Lean_green": not load("theory230-lean-build-receipt.json")["unexpected_axioms"],
            "review_green": load("theory230-review-computation-panel.json")["failures"] == 0,
        },
        "blind_isolation": "role-attested; immutable v7 inputs independently audited",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    benchmark_residuals = sum(row["id"].startswith("T230-RESIDUAL-BENCHMARK-")
                              for row in new["residual_signatures"])
    checks = {
        "campaign_complete": complete["receipt_count"] == 640 and complete["phase_count"] == 20,
        "assurance_green": all(assurance["checks"].values()),
        "twenty_nine_executable_schemas": sum(row["semantic_executable"] for row in grammar_rows) == len(SCHEMAS) == 29,
        "seventeen_typed_coordinates": len(coordinates) == 17 and sum(row.get("lineage") == "theory230-coordinate" for row in new["nodes"]) == 17,
        "ten_cross_chart_cells": len(new["higher_cells"]) == 10,
        "fifteen_benchmark_residuals": benchmark_residuals == 15,
        "four_halo_artifacts": halo["packet_count"] == 4,
        "thirty_three_candidates_adjudicated": len(load("theory230-adjudication.json")["decisions"]) == 33,
        "fifteen_hard_obligations_open": sum(len(packet["hard_obligations"]) for packet in benchmark_packets.values()) == 15 and benchmark_manifest["hard_discharge_count"] == 0,
        "six_successors_retained": len(load("theory230-synthesis.json")["ranked_successors"]) == 6,
        "immutable_blind_parent": load("theory230-halo.json")["frozen_benchmark"]["path"] == "benchmark-clients/manifest-v7.json",
        "v8_registry_constructed": benchmark_manifest["registry_version"] == 8,
        "zero_replays_and_promotions": complete["historical_work_replays"] == complete["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory230-publication-panel-v1", "theory": 230,
        "completeness_digest": complete["digest"], "assurance_digest": assurance["digest"],
        "coordinate_delta_digest": coordinate_meta["digest"], "halo_manifest_digest": halo["digest"],
        "benchmark_manifest_digest": benchmark_manifest["digest"],
        "grammar_target_digest": grammar_manifest["target_digest"],
        "atlas_target_digest": atlas_manifest["target_semantic_digest"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if panel["failures"]:
        raise PublicationError(f"publication checks failed: {checks}")
    counts = atlas_manifest["top_level_overlay"]["global_counts"]
    synthesis = load("theory230-synthesis.json")
    discovery_lines = "\n".join(f"- **{row['name']}.** {row['statement']}" for row in synthesis["discoveries"])
    successor_lines = "\n".join(f"{row['rank']}. **{row['name']}** — {row['scope']}."
                                  for row in synthesis["ranked_successors"])
    document = f"""# Theory 230: Native Repair by Visible Kernels

{synthesis['campaign_thesis'].capitalize()}.

## Main discoveries

{discovery_lines}

## Recurrent benchmark halo

The blind packet was frozen against immutable benchmark registry v7 before internal or
literature conditioning. Seven structural advances sharpened the four benchmark clients, but
all 15 hard obligations remain open. The append-only registry is now v8. Blindness remains a
documented role protocol, not cryptographic process isolation.

## Typed coordinates and global atlas

Seventeen carrier- and authority-guarded coordinates expose the DB transgression, filtered
defect cocycle, normalizer action groupoid, observer-minimal receiver, integral Smith separator,
finite Weil control, Orlov projector, contragredient groupoid, bounded-perfect descent,
finite-Tor guard, signed categorical projector, search, adjudication, halo, and formal profile.
The reconstructed atlas contains {counts['nodes']} nodes, {counts['edges']} edges,
{counts['higher_cells']} higher cells, {counts['proof_routes']} proof routes, and
{counts['residual_signatures']} residual signatures.

## Successor frontier

{successor_lines}

## Closure

The 640-work ledger, 20 phase panels, 29 executable construction schemas, 17 typed coordinates,
29 Lean theorems, exact finite reconstruction, deterministic replay, benchmark-v8 publication,
grammar reconstruction, and atlas reconstruction pass. No full DB chain comparison,
parahoric-to-Newton theorem, explicit rank-343 Chow cycle matrix, schober pseudonaturality,
unrestricted unbounded exchange, or standing benchmark obligation is claimed.
"""
    roadmap = """# Theory 230 roadmap update

Theory 230 changes the next frontier from finding more coarse coincidences to constructing the
smallest native repair detected by a named observer. Its decisive new pattern is degree-sensitive:
the Abel-Jacobi residual does not lift in HN0, but its Connes boundary is a canonical nonzero HN1
class. The same discipline selects an observer-minimal normalizer quotient, a corrected filtered
tensor product, a mutation projector, contragredient variance, and finite-Tor descent.

The next work should first construct the DB source companion and the normalizer-to-parahoric
lift; then compute the rank-343 Euler rows and projected Chow matrix, prove a genuinely
continuous tower exchange, and lift finite contragredient transport to schober
pseudonaturality. The native-repair foundry should recurse around these exact holes while every
standing benchmark obligation remains open.

> **Freeze evidence, not ontology.**
"""
    outputs = {
        ROOT / "theory230-campaign-completeness.json": json_bytes(complete),
        ROOT / "theory230-publication-assurance.json": json_bytes(assurance),
        ROOT / "theory230-coordinate-delta.json": json_bytes(coordinate_meta),
        ROOT / "theory230-coordinate-delta.jsonl": coordinate_raw,
        ROOT / "theory230-closure-panel.json": json_bytes(panel),
        ROOT / "theory-230.md": document.encode(),
        ROOT / "theory230-roadmap-update.md": roadmap.encode(),
        DIRECTORY / "grammar.jsonl": grammar_raw,
        DIRECTORY / "grammar-manifest.json": json_bytes(grammar_manifest),
        ATLAS_DIRECTORY / "manifest.json": json_bytes(atlas_manifest),
        HALO_DIRECTORY / "manifest.json": json_bytes(halo),
        ROOT / "benchmark-clients/manifest-v8.json": json_bytes(benchmark_manifest),
        ROOT / "benchmark-clients/manifest.json": json_bytes(benchmark_manifest),
    }
    for path, packet in benchmark_packets.items():
        outputs[ROOT / path] = json_bytes(packet)
    for name, raw in atlas_raw.items():
        outputs[ATLAS_DIRECTORY / f"{name}.jsonl"] = raw
    if write:
        install(outputs, mutable=("benchmark-clients/manifest.json",))
        if digest_value(reconstruct_grammar("atlas-deltas/theory230/grammar-manifest.json")) != grammar_manifest["target_digest"]:
            raise PublicationError("installed grammar reconstruction failed")
        if digest_value(fast_materialize("atlas-deltas/theory230/atlas/manifest.json")) != atlas_manifest["target_semantic_digest"]:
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
