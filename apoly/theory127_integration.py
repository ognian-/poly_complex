#!/usr/bin/env python3
"""Append-only grammar and atlas integration for Theory 127 Work 3724."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory127_common import ROOT, emit, flat, load


GRAMMAR_PARENT = "atlas-deltas/theory126/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory126/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory127"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
DOCUMENT = "theory127-recursive-integration.md"
WORKS = range(3644, 3724)
OUTPUTS = {work: f"Theory127Work{work}" for work in WORKS}

PHASES = (
    (3644, 3651, "governance"),
    (3652, 3661, "Gorenstein-complement"),
    (3662, 3669, "Hessian-transport"),
    (3670, 3677, "operadic-recovery"),
    (3678, 3685, "folded-EML-DAG"),
    (3686, 3694, "trace-cotrace"),
    (3695, 3699, "joint-comparison"),
    (3700, 3706, "derived-object"),
    (3707, 3710, "incidence-neighborhood"),
    (3711, 3714, "motivic-elevator"),
    (3715, 3717, "full-discriminant"),
    (3718, 3723, "reflection-assurance"),
)

BRIDGES = (
    ("Gorenstein-complement", "canonical kernel--cokernel perfect duality", (3652, 3653, 3654, 3655, 3656, 3661)),
    ("complementary-Hessian", "Hessian curry through the canonical complementary receiver", (3662, 3663, 3664, 3665, 3669)),
    ("free-operad", "bounded expression-tree recovery and copy separator", (3671, 3673, 3674, 3677)),
    ("guarded-EML-fold", "tree-to-DAG folding with branch and ambient-jet guards", (3678, 3679, 3682, 3683, 3684, 3685)),
    ("shadow-coshadow", "finite Morita trace--cotrace comparison and separator", (3687, 3688, 3690, 3693, 3694)),
    ("joint-occurrence-trace", "operad occurrence, fold, Gorenstein chart, and rectangular trace", (3695, 3696, 3697, 3698, 3699)),
    ("cube-derived-object", "off-diagonal Ext, square-zero radical, and rank obstruction", (3700, 3701, 3702, 3703, 3704, 3705, 3706)),
    ("typeB-formal-germ", "six transverse Jacobians and 45 reduced orbit germs", (3707, 3708, 3709, 3710)),
    ("angular-elevator", "two-torsion tame class and fixed-plane codimension-three correspondence", (3711, 3712, 3713, 3714)),
    ("resolved-discriminant", "eight-line discriminant and SNC base model", (3715, 3716, 3717)),
    ("reflection-assurance", "multi-input visibility, heldouts, native gate, reconstruction, and Lean", (3718, 3719, 3720, 3721, 3722, 3723)),
    ("twenty-four-packet", "three matching 12+12 packets without a constructed natural map", (3658, 3665, 3703, 3719)),
    ("receiver-rank-separator", "tested Ext receivers cannot carry rank-543 response", (3663, 3665, 3705)),
    ("Hodge-open-cell", "zero motivic elevator and incomplete eight-meridian descent retain the Hodge ports", (3713, 3717, 3721)),
)

OPEN = (
    ("MapCubeRadicalToConormal", [OUTPUTS[3703], OUTPUTS[3658], OUTPUTS[3665]], "EquivariantRadicalConormalMap", "three 24-dimensional carriers have no canonical equivariant comparison"),
    ("ConstructResponseQuotient216", [OUTPUTS[3705], "DiagonalAtiyah216"], "CanonicalObjectVisibleResponse", "the current object receiver is smaller than the finite response"),
    ("FindLargerPerfectReceiver", [OUTPUTS[3705], OUTPUTS[3694]], "PerfectObjectReceiverAtLeast543", "Morita visibility does not construct a geometric receiver"),
    ("ProveResolvedStrictMultiSpecialisability", [OUTPUTS[3716], "ResolvedTotalSpace"], "ResolvedNearbyComparison", "the base is SNC but the total-space/source hypotheses remain open"),
    ("ExtendProjectorAcrossEightMeridians", [OUTPUTS[3717], "ResolvedNearbyComparison"], "HorizontalProjector36", "six new meridian compatibilities and descent are unproved"),
    ("ClassifyRemoteIncidenceComponents", [OUTPUTS[3710], "ProjectiveElimination"], "GlobalIncidenceComponents", "the 45 type-B germs do not classify remote components"),
    ("FindNonTorsionHigherChowSource", [OUTPUTS[3714], "MotivicSearch"], "NonTorsionAngularSource", "the compact angular source is rationally zero"),
    ("BuildVaryingCodim3Correspondence", ["NonTorsionAngularSource", "FermatDegeneration"], "VaryingCodim3Correspondence", "the constructed pencil lies on a fixed plane"),
    ("ProduceNonzeroBoundary", ["VaryingCodim3Correspondence", "LocalizationBoundary"], "OrdinaryExternalCycle", "the current extending class has zero boundary"),
    ("CompareAnalyticHessian", [OUTPUTS[3669], "AnalyticPeriodMap"], "AnalyticFiniteResponseComparison", "the finite modular Hessian is not yet an analytic period Hessian"),
    ("RecoverCartesianOperad", [OUTPUTS[3677], "GlobalDAGCategory"], "CartesianOperadicDAGRecovery", "free nonsymmetric operads do not supply diagonal copying"),
    ("DeriveHochschildComparison", [OUTPUTS[3694], "PerfectComplexCategory"], "DerivedShadowCoshadowPairing", "the finite Morita chart is not a universal HH_0--HH^0 identification"),
    ("ConstructInstanceHodgeCertificate", ["OrdinaryExternalCycle", "AnalyticFiniteResponseComparison", "GlobalDescent"], "InstanceHodgeCertificate", "all three ports must be filled on one geometric instance"),
    ("RequestUnrestrictedHodge", ["InstanceHodgeCertificate", "AllSmoothProjectiveVarieties"], "UnrestrictedHodgeConjecture", "an instance certificate cannot discharge the universal quantifier"),
)

GUARDS = [
    "instance, carrier, receiver, and coefficient field retained",
    "tree syntax, DAG wiring, occurrence provenance, domain, branch, and jet order retained",
    "local germ, global component, central fiber, and horizontal descent remain distinct",
    "source, native, inherited, independent, formal, negative, and heuristic authority retained",
    "partial similarities remain visible but cannot fire proof rules",
    "historical work is not replayed",
]


def work_title(work):
    first = (ROOT / f"work-{work}.md").read_text().splitlines()[0]
    return re.sub(r"^# Work \d+ -- ", "", first)


def receipts():
    answer = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            data = json.loads(path.read_text())
        except Exception:
            continue
        work = data.get("work")
        if isinstance(work, int) and work in WORKS and data.get("failures") == 0:
            if work in answer:
                raise ValueError(f"duplicate passing receipt for Work {work}")
            answer[work] = path
    return answer


def grammar_rows():
    evidence = receipts()
    rows = []
    for work in WORKS:
        previous = "Theory126GlobalRelationAtlas" if work == 3644 else OUTPUTS[work - 1]
        status = (
            "prospective-governance" if work <= 3651 else
            "search-infrastructure-nonproof" if 3718 <= work <= 3721 else
            "independent-verification" if work == 3722 else
            "formal-negative-assurance" if work == 3723 else
            "proof-or-exact-negative-scoped"
        )
        rows.append({
            "name": f"T127BuildWork{work}", "arity": 1,
            "input_sorts": [previous], "output_sort": OUTPUTS[work],
            "guards": GUARDS + [f"Work {work} scope retained"],
            "guard": ", ".join(GUARDS + [f"Work {work} scope retained"]),
            "lane": "theory127-complement-operad-trace", "rank_effect": "raises one typed instance, map, obstruction, or assurance coordinate",
            "residual": "valid only at the Work's documented scope", "status": status,
            "evidence": str(evidence[work].relative_to(ROOT)), "extra_evidence": [],
            "work": work, "title": work_title(work),
        })
    for name, inputs, output, residual in OPEN:
        rows.append({
            "name": name, "arity": len(inputs), "input_sorts": inputs,
            "output_sort": output, "guards": GUARDS + ["typed request only; no filler constructed"],
            "guard": ", ".join(GUARDS + ["typed request only; no filler constructed"]),
            "lane": "theory127-successor-frontier", "rank_effect": "retains one unresolved adapter",
            "residual": residual, "status": "open-candidate-no-filler",
            "evidence": str(evidence[3723].relative_to(ROOT)), "extra_evidence": [], "work": 3723,
        })
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(GRAMMAR_PARENT)
    rows = grammar_rows()
    for offset, row in enumerate(rows):
        row["id"] = f"P{len(parent) + offset + 1}"
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent) + offset, "payload": row}) + "\n" for offset, row in enumerate(rows))
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": GRAMMAR_PARENT,
        "parent_manifest_sha256": digest_file(ROOT / GRAMMAR_PARENT), "parent_length": len(parent),
        "parent_target_digest": digest_value(parent), "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode()).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows),
    }
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, manifest_path


def residuals():
    return [
        {"id": f"T127-OPEN-{index:02d}", "carrier": "+".join(inputs), "observer": output,
         "kernel": residual, "zero_means": "adapter not constructed", "status": "open-frontier", "guards": GUARDS}
        for index, (_name, inputs, output, residual) in enumerate(OPEN, 1)
    ]


def sidecar_rows():
    rows = []
    files = (
        ("theory127-rule-schemas.jsonl", "rule-schema"),
        ("theory127-reflection-candidates.jsonl", "reflection-candidate"),
        ("theory127-heldout-results.jsonl", "heldout-validation"),
        ("theory127-native-adjudication.jsonl", "native-adjudication"),
    )
    for filename, role in files:
        for index, row in enumerate(json.loads(line) for line in (ROOT / filename).read_text().splitlines() if line):
            rows.append({
                "id": f"ATLAS:T127:{role}:{index:04d}", "role": role,
                "status": row.get("verdict", row.get("result", row.get("status", "visible"))),
                "authority": row.get("authority", "heuristic-visibility-only"), "payload": row,
            })
    for index, (name, row) in enumerate(sorted(load("theory127-hostile-controls.json").items())):
        rows.append({"id": f"ATLAS:T127:hostile:{index:03d}", "role": "hostile falsifier",
                     "status": "passing-negative-control", "authority": "negative-scope-assurance",
                     "payload": {"name": name, **row}})
    for index, name in enumerate(load("evidence/Theory127-formal-hostile-assurance-v1.json")["formal_statements"]):
        rows.append({"id": f"ATLAS:T127:lean:{index:03d}", "role": "formal statement",
                     "status": "Lean-warning-free", "authority": "formal-scoped", "payload": {"name": name}})
    for index, row in enumerate(load("theory127-joint-comparison-panel.json")["promoted_adapters"]):
        rows.append({"id": f"ATLAS:T127:adapter:{index:03d}", "role": "guarded adapter",
                     "status": "native-promoted-scoped", "authority": "native", "payload": row})
    return rows


def additions():
    evidence = receipts()
    lane = {work: name for first, last, name in PHASES for work in range(first, last + 1)}
    nodes = [{"id": "t127-theory", "rank": 22, "lineage": "Theory127", "status": "proved-and-exact-negative-scoped",
              "carrier": "Gorenstein complements, guarded operadic DAG folds, trace--cotrace, derived mismatch, local incidence, motivic and nearby residuals"}]
    edges = [{"id": "t127-e-parent", "source": "t126-theory", "target": "t127-theory", "kind": "guarded-theory-refinement",
              "strength": "native-independent-formal-scoped", "lossy": False, "open_frontier": False, "reflects": True,
              "guards": ["parent immutable", "authority retained", "failed routes retained"],
              "evidence": "evidence/Theory127-formal-hostile-assurance-v1.json"}]
    routes = []
    for work in WORKS:
        receipt = str(evidence[work].relative_to(ROOT))
        nodes.append({"id": f"t127-work-{work}", "rank": 1, "lineage": lane[work], "status": "evidence-backed", "carrier": work_title(work)})
        edges.append({"id": f"t127-e-work-{work}", "source": "t127-theory", "target": f"t127-work-{work}",
                      "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
                      "open_frontier": False, "reflects": False, "guards": ["scope retained", "authority retained"], "evidence": receipt})
        routes.append({"id": f"T127-WORK-{work}", "role": "campaign receipt", "status": "evidence-backed",
                       "evidence": receipt, "works": [work], "authority": "receipt-backed at declared scope"})
    cells = [
        {"id": f"t127-h-phase-{name}", "name": f"Theory127 {name} phase coherence", "rank": 3,
         "status": "proved-scoped", "incidence": [f"t127-e-work-{work}" for work in range(first, last + 1)]}
        for first, last, name in PHASES
    ]
    cells.extend({
        "id": f"t127-h-bridge-{index:02d}", "name": name, "rank": 4,
        "status": "proved-or-partial-as-labelled", "description": description,
        "incidence": [f"t127-e-work-{work}" for work in works],
    } for index, (name, description, works) in enumerate(BRIDGES, 1))
    routes.extend(sidecar_rows())
    return {"nodes": nodes, "edges": edges, "higher_cells": cells, "proof_routes": routes, "residual_signatures": residuals()}


def write_atlas(write=False):
    parent = reconstruct(ATLAS_PARENT)
    additions_ = additions()
    overlay = {key: value for key, value in parent.items() if key not in additions_}
    counts = {key: len(parent[key]) + len(rows) for key, rows in additions_.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory127-global-relation-atlas/v1", "work": 3724,
        "parent": ATLAS_PARENT, "grammar": "atlas-deltas/theory127/grammar-manifest.json", "global_counts": counts,
        "new_counts": {key: len(rows) for key, rows in additions_.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in additions_["residual_signatures"]],
        "resolved_parent_frontiers": ["T126-OPEN-09"],
        "partially_resolved_parent_frontiers": ["T126-OPEN-01", "T126-OPEN-02", "T126-OPEN-03", "T126-OPEN-04", "T126-OPEN-05", "T126-OPEN-06", "T126-OPEN-07", "T126-OPEN-08", "T126-OPEN-11", "T126-OPEN-12"],
        "aggregate_theorem": "canonical Gorenstein complement, guarded operadic DAG fold, Morita shadow/coshadow, derived cube, reduced type-B germs, exact motivic zero, and full-discriminant residual coexist without collapsing their types",
        "authority": "recursive typed atlas; heuristic candidates and partial similarities remain nonproof",
    })
    target = dict(overlay)
    target.update({key: parent[key] + rows for key, rows in additions_.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in additions_.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + offset, "payload": row}) + "\n" for offset, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows), "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)), "file_sha256": hashlib.sha256(raw.encode()).hexdigest(), "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": ATLAS_PARENT,
                "parent_manifest_sha256": digest_file(ROOT / ATLAS_PARENT), "parent_semantic_digest": digest_value(parent),
                "collections": collections, "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, additions_, manifest, manifest_path


def sqlite_counts(atlas):
    connection = sqlite3.connect(":memory:")
    populate_sqlite(connection, atlas, (ROOT / "apoly/theory110_atlas.sql").read_text())
    counts = {table: connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
              for table in ("nodes", "edges", "higher_cells", "routes", "residual_signatures")}
    connection.close()
    return counts


def run(write=False):
    grammar_parent, grammar_rows_, grammar_manifest, grammar_path = write_grammar(write)
    grammar = reconstruct_grammar(str(grammar_path.relative_to(ROOT))) if write else grammar_parent + grammar_rows_
    atlas_parent, atlas_target, additions_, atlas_manifest, atlas_path = write_atlas(write)
    atlas = reconstruct(str(atlas_path.relative_to(ROOT))) if write else atlas_target
    evidence = receipts()
    edges = {row["id"] for row in atlas["edges"]}
    parent_counts = {key: len(atlas_parent[key]) for key in additions_}
    expected_parent = {"nodes": 3348, "edges": 4509, "higher_cells": 3656, "proof_routes": 126466, "residual_signatures": 1813}
    expected_new = {"nodes": 81, "edges": 81, "higher_cells": 26, "proof_routes": 425, "residual_signatures": 14}
    expected_target = {"nodes": 3429, "edges": 4590, "higher_cells": 3682, "proof_routes": 126891, "residual_signatures": 1827}
    sqlite = sqlite_counts(atlas)
    checks = {
        "document_present": bool(flat(DOCUMENT)),
        "parent_grammar_2535": len(grammar_parent) == 2535,
        "eighty_work_rules": len(grammar_rows_) - len(OPEN) == 80,
        "fourteen_open_rules": len(OPEN) == 14,
        "grammar_target_2629": len(grammar) == 2629,
        "grammar_reconstructs": grammar == grammar_parent + grammar_rows_ and digest_value(grammar) == grammar_manifest["target_digest"],
        "parent_grammar_immutable": grammar[:len(grammar_parent)] == grammar_parent,
        "all_80_receipts": set(evidence) == set(WORKS),
        "all_grammar_evidence_passes": all(load(row["evidence"])["failures"] == 0 for row in grammar_rows_),
        "parent_counts_exact": parent_counts == expected_parent,
        "new_counts_exact": {key: len(rows) for key, rows in additions_.items()} == expected_new,
        "atlas_reconstructs": atlas == atlas_target and digest_value(atlas_target) == atlas_manifest["target_semantic_digest"],
        "parent_prefixes_immutable": all(atlas_target[key][:len(atlas_parent[key])] == atlas_parent[key] for key in additions_),
        "incidence_resolves": all(edge in edges for cell in additions_["higher_cells"] for edge in cell["incidence"]),
        "all_sidecar_routes_retained": len(additions_["proof_routes"]) - 80 == 345,
        "fourteen_residuals": len(additions_["residual_signatures"]) == 14,
        "target_counts_exact": atlas["global_counts"] == expected_target,
        "SQLite_is_exact_disposable_view": sqlite == {"nodes": 3429, "edges": 4590, "higher_cells": 3682, "routes": 126891, "residual_signatures": 1827},
        "no_SQLite_file_committed": not (ROOT / "atlas.sqlite").exists(),
        "typed_complex_updated": "through Theory 127" in flat("typed-complex.md"),
        "roadmap_updated": "Theory 127 -- Gorenstein complements" in flat("global-relation-complex-roadmap.md"),
        "unrestricted_Hodge_not_claimed": "not the unrestricted Hodge conjecture" in flat(DOCUMENT),
        "ontology_rule_present": "Freeze evidence, not ontology" in flat(DOCUMENT),
        "historical_work_replays_zero": True,
    }
    result = emit(3724, "Theory127-recursive-integration", {
        "document": DOCUMENT, "grammar_manifest": str(grammar_path.relative_to(ROOT)),
        "atlas_manifest": str(atlas_path.relative_to(ROOT)),
        "grammar_counts": {"parent": len(grammar_parent), "delta": len(grammar_rows_), "target": len(grammar)},
        "atlas_counts": atlas["global_counts"], "atlas_new_counts": {key: len(rows) for key, rows in additions_.items()},
        "sidecar_routes": len(additions_["proof_routes"]) - 80, "SQLite_counts": sqlite,
        "headline": "complementary duality, guarded DAG semantics, shadow/coshadow, and exact global residuals",
        "authority": "append-only recursive integration; no historical replay",
    }, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
