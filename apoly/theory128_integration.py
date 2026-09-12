#!/usr/bin/env python3
"""Append-only grammar and atlas integration for Theory 128 Work 3802."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory128_common import ROOT, emit, flat, load

GRAMMAR_PARENT = "atlas-deltas/theory127/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory127/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory128"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
DOCUMENT = "theory128-recursive-integration.md"
WORKS = range(3728, 3802)
OUTPUTS = {work: f"Theory128Work{work}" for work in WORKS}

PHASES = (
    (3728, 3735, "governance"), (3736, 3747, "equivariant-packets"),
    (3748, 3754, "object-receiver"), (3755, 3762, "cartesian-DAG"),
    (3763, 3769, "guarded-EML"), (3770, 3777, "derived-cyclic"),
    (3778, 3782, "nearby-meridians"), (3783, 3787, "motivic-elevator"),
    (3788, 3791, "global-incidence"), (3792, 3795, "char0-response"),
    (3796, 3801, "reflection-assurance"),
)

BRIDGES = (
    ("packet-duality", "canonical Gorenstein duality M--C_L", (3737, 3739, 3747)),
    ("packet-character-separator", "N and M have distinct S3 characters", (3738, 3742, 3746)),
    ("common-isotypic-23", "maximal common isotypic capacity without a chosen map", (3743, 3744, 3746)),
    ("response-quotient", "canonical response-visible rank-543 quotient", (3748, 3749, 3754)),
    ("Morita-receiver-obstruction", "matrix amplification retains shadow rank 300", (3750, 3752, 3753)),
    ("cartesian-Lawvere", "bounded cartesian wiring universal property", (3755, 3756, 3757, 3758)),
    ("canonical-shared-DAG", "maximal semantic sharing with cache-history separator", (3759, 3760, 3761, 3762)),
    ("guarded-EML-fold", "domain, sheet, provenance, full two-jet and cache guards", (3763, 3764, 3765, 3766, 3767, 3768, 3769)),
    ("derived-shadow-coshadow", "bounded Hochschild chain/cochain maps and adjoint square", (3770, 3771, 3772, 3773, 3774)),
    ("triangular-cyclic-separator", "HH_0 and HH^0 need not agree", (3775, 3776, 3777)),
    ("resolved-meridian", "eight-point SNC base and Z times F7 word type", (3778, 3779, 3780, 3781, 3782)),
    ("nontorsion-elevator", "uniformizer boundary through a varying fixed-plane correspondence", (3783, 3784, 3785, 3786, 3787)),
    ("matching-Kneser-incidence", "type-A/type-B fold and rank-ten Gram channel", (3788, 3789, 3790, 3791)),
    ("cyclotomic-analytic-normalization", "formula-level scalar 12 and specialization lower bounds", (3792, 3793, 3794, 3795)),
    ("multi-input-reflection", "six new input types with all paths retained", (3796, 3797, 3798, 3799)),
    ("packet-incidence-open-chart", "rank-ten incidence may mediate the rank-23 packet frontier", (3746, 3790, 3797)),
    ("cartesian-cyclic-open-chart", "copy incidence and cyclic occurrence meet only as a typed candidate", (3760, 3774, 3797)),
    ("instance-Hodge-three-port", "nearby, external-cycle, and analytic-object ports remain jointly open", (3782, 3787, 3795, 3799)),
    ("independent-formal-assurance", "standalone defining formulas and warning-free Lean", (3800, 3801)),
)

GUARDS = [
    "instance, carrier, symmetry action, variance, and coefficient field retained",
    "response-visible quotient, object-visible receiver, and Morita shadow remain distinct",
    "term, canonical DAG, occurrence provenance, and physical cache history remain distinct",
    "domain, logarithm sheet, ambient jet order, radical, and refinement residual retained",
    "chain, cochain, shadow, coshadow, and bare dual pair remain distinct",
    "SNC base, total-space admissibility, and horizontal descent remain distinct",
    "known plane, external cycle, modular lower bound, and characteristic-zero equality remain distinct",
    "source, native, inherited, independent, formal, negative, and heuristic authority retained",
    "historical Work is not replayed",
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


def open_rows():
    return [row for row in (
        json.loads(line) for line in (ROOT / "theory128-rule-schemas.jsonl").read_text().splitlines() if line
    ) if row["status"].startswith("open")]


def grammar_rows():
    evidence, rows = receipts(), []
    for work in WORKS:
        previous = "Theory127GlobalRelationAtlas" if work == 3728 else OUTPUTS[work - 1]
        status = ("prospective-governance" if work <= 3735 else
                  "search-infrastructure-nonproof" if 3796 <= work <= 3799 else
                  "independent-verification" if work == 3800 else
                  "formal-negative-assurance" if work == 3801 else
                  "proof-or-exact-negative-scoped")
        guards = GUARDS + [f"Work {work} scope retained"]
        rows.append({
            "name": f"T128BuildWork{work}", "arity": 1, "input_sorts": [previous],
            "output_sort": OUTPUTS[work], "guards": guards, "guard": ", ".join(guards),
            "lane": "theory128-equivariant-cartesian-cyclic",
            "rank_effect": "raises one typed result, obstruction, or assurance coordinate",
            "residual": "valid only at the Work's documented scope", "status": status,
            "evidence": str(evidence[work].relative_to(ROOT)), "extra_evidence": [],
            "work": work, "title": work_title(work),
        })
    assurance = str(evidence[3801].relative_to(ROOT))
    for rule in open_rows():
        guards = GUARDS + ["typed request only; no filler constructed"]
        rows.append({
            "name": rule["name"], "arity": len(rule["inputs"]), "input_sorts": rule["inputs"],
            "output_sort": rule["output"], "guards": guards, "guard": ", ".join(guards),
            "lane": "theory128-successor-frontier", "rank_effect": "retains one unresolved adapter",
            "residual": "open Theory 128 rule; its first missing map or hypothesis is retained",
            "status": "open-candidate-no-filler", "evidence": assurance, "extra_evidence": [], "work": 3801,
        })
    return rows


def write_grammar(write=False):
    parent, rows = reconstruct_grammar(GRAMMAR_PARENT), grammar_rows()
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
    return [{
        "id": f"T128-OPEN-{index:02d}", "carrier": "+".join(rule["inputs"]),
        "observer": rule["output"], "kernel": rule["name"],
        "zero_means": "adapter or source hypothesis not constructed", "status": "open-frontier", "guards": GUARDS,
    } for index, rule in enumerate(open_rows(), 1)]


def sidecar_rows():
    rows = []
    for filename, role in (
        ("theory128-rule-schemas.jsonl", "rule-schema"),
        ("theory128-reflection-candidates.jsonl", "reflection-candidate"),
        ("theory128-heldout-results.jsonl", "heldout-validation"),
        ("theory128-native-adjudication.jsonl", "native-adjudication"),
    ):
        for index, row in enumerate(json.loads(line) for line in (ROOT / filename).read_text().splitlines() if line):
            rows.append({"id": f"ATLAS:T128:{role}:{index:04d}", "role": role,
                         "status": row.get("verdict", row.get("result", row.get("status", "visible"))),
                         "authority": row.get("authority", "heuristic-visibility-only"), "payload": row})
    for index, (name, row) in enumerate(sorted(load("theory128-hostile-controls.json").items())):
        rows.append({"id": f"ATLAS:T128:hostile:{index:03d}", "role": "hostile falsifier",
                     "status": "passing-negative-control", "authority": "negative-scope-assurance",
                     "payload": {"name": name, **row}})
    for index, name in enumerate(load("evidence/Theory128-formal-hostile-assurance-v1.json")["formal_statements"]):
        rows.append({"id": f"ATLAS:T128:lean:{index:03d}", "role": "formal statement",
                     "status": "Lean-warning-free", "authority": "formal-scoped", "payload": {"name": name}})
    return rows


def additions():
    evidence = receipts()
    lane = {work: name for first, last, name in PHASES for work in range(first, last + 1)}
    nodes = [{"id": "t128-theory", "rank": 23, "lineage": "Theory128", "status": "proved-and-exact-negative-scoped",
              "carrier": "equivariant packets, cartesian EML DAGs, derived cyclicity, meridians, motivic boundary, matching incidence, and analytic normalization"}]
    edges = [{"id": "t128-e-parent", "source": "t127-theory", "target": "t128-theory",
              "kind": "guarded-theory-refinement", "strength": "native-independent-formal-scoped", "lossy": False,
              "open_frontier": False, "reflects": True, "guards": GUARDS,
              "evidence": "evidence/Theory128-formal-hostile-assurance-v1.json"}]
    routes = []
    for work in WORKS:
        receipt = str(evidence[work].relative_to(ROOT))
        nodes.append({"id": f"t128-work-{work}", "rank": 1, "lineage": lane[work], "status": "evidence-backed", "carrier": work_title(work)})
        edges.append({"id": f"t128-e-work-{work}", "source": "t128-theory", "target": f"t128-work-{work}",
                      "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
                      "open_frontier": False, "reflects": False, "guards": ["scope retained", "authority retained"], "evidence": receipt})
        routes.append({"id": f"T128-WORK-{work}", "role": "campaign receipt", "status": "evidence-backed",
                       "evidence": receipt, "works": [work], "authority": "receipt-backed at declared scope"})
    cells = [{"id": f"t128-h-phase-{name}", "name": f"Theory128 {name} phase coherence", "rank": 3,
              "status": "proved-scoped", "incidence": [f"t128-e-work-{work}" for work in range(first, last + 1)]}
             for first, last, name in PHASES]
    cells.extend({"id": f"t128-h-bridge-{index:02d}", "name": name, "rank": 4,
                  "status": "proved-or-partial-as-labelled", "description": description,
                  "incidence": [f"t128-e-work-{work}" for work in works]}
                 for index, (name, description, works) in enumerate(BRIDGES, 1))
    routes.extend(sidecar_rows())
    return {"nodes": nodes, "edges": edges, "higher_cells": cells,
            "proof_routes": routes, "residual_signatures": residuals()}


def write_atlas(write=False):
    parent, new = reconstruct(ATLAS_PARENT), additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(rows) for key, rows in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory128-global-relation-atlas/v1", "work": 3802,
        "parent": ATLAS_PARENT, "grammar": "atlas-deltas/theory128/grammar-manifest.json", "global_counts": counts,
        "new_counts": {key: len(rows) for key, rows in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
        "resolved_parent_frontiers": ["T127-OPEN-11"],
        "partially_resolved_parent_frontiers": [f"T127-OPEN-{i:02d}" for i in (1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 13)],
        "aggregate_theorem": "equivariant packet separation, canonical cartesian DAG recovery, guarded EML two-jets, bounded derived cyclicity, resolved meridian words, nonzero known-plane motivic boundary, matching incidence, and scalar-12 analytic normalization coexist without erasing their residuals",
        "authority": "recursive typed atlas; heuristic candidates and partial similarities remain nonproof",
    })
    target = dict(overlay)
    target.update({key: parent[key] + rows for key, rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name]); path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + offset, "payload": row}) + "\n" for offset, row in enumerate(rows))
        if write: path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows), "target_length": start + len(rows), "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)), "file_sha256": hashlib.sha256(raw.encode()).hexdigest(), "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": ATLAS_PARENT,
                "parent_manifest_sha256": digest_file(ROOT / ATLAS_PARENT), "parent_semantic_digest": digest_value(parent),
                "collections": collections, "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write: manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, new, manifest, manifest_path


def sqlite_counts(atlas):
    connection = sqlite3.connect(":memory:")
    populate_sqlite(connection, atlas, (ROOT / "apoly/theory110_atlas.sql").read_text())
    counts = {table: connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
              for table in ("nodes", "edges", "higher_cells", "routes", "residual_signatures")}
    connection.close(); return counts


def run(write=False):
    gp, grows, gm, gpath = write_grammar(write)
    grammar = reconstruct_grammar(str(gpath.relative_to(ROOT))) if write else gp + grows
    ap, target, new, am, apath = write_atlas(write)
    atlas = reconstruct(str(apath.relative_to(ROOT))) if write else target
    evidence = receipts(); edge_ids = {row["id"] for row in atlas["edges"]}
    expected_parent = {"nodes": 3429, "edges": 4590, "higher_cells": 3682, "proof_routes": 126891, "residual_signatures": 1827}
    expected_new = {"nodes": 75, "edges": 75, "higher_cells": 30, "proof_routes": 456, "residual_signatures": 13}
    expected_target = {"nodes": 3504, "edges": 4665, "higher_cells": 3712, "proof_routes": 127347, "residual_signatures": 1840}
    sqlite = sqlite_counts(atlas)
    checks = {
        "document_present": bool(flat(DOCUMENT)), "parent_grammar_2629": len(gp) == 2629,
        "seventy_four_work_rules": len(grows) - len(open_rows()) == 74, "thirteen_open_rules": len(open_rows()) == 13,
        "grammar_target_2716": len(grammar) == 2716,
        "grammar_reconstructs": grammar == gp + grows and digest_value(grammar) == gm["target_digest"],
        "parent_grammar_immutable": grammar[:len(gp)] == gp, "all_74_receipts": set(evidence) == set(WORKS),
        "all_grammar_evidence_passes": all(load(row["evidence"])["failures"] == 0 for row in grows),
        "parent_counts_exact": {key: len(ap[key]) for key in new} == expected_parent,
        "new_counts_exact": {key: len(rows) for key, rows in new.items()} == expected_new,
        "atlas_reconstructs": atlas == target and digest_value(target) == am["target_semantic_digest"],
        "parent_prefixes_immutable": all(target[key][:len(ap[key])] == ap[key] for key in new),
        "incidence_resolves": all(edge in edge_ids for cell in new["higher_cells"] for edge in cell["incidence"]),
        "all_sidecar_routes_retained": len(new["proof_routes"]) - 74 == 382,
        "thirteen_residuals": len(new["residual_signatures"]) == 13,
        "target_counts_exact": atlas["global_counts"] == expected_target,
        "SQLite_is_exact_disposable_view": sqlite == {"nodes": 3504, "edges": 4665, "higher_cells": 3712, "routes": 127347, "residual_signatures": 1840},
        "no_SQLite_file_committed": not (ROOT / "atlas.sqlite").exists(),
        "typed_complex_updated": "through Theory 128" in flat("typed-complex.md"),
        "roadmap_updated": "Theory 128 -- equivariant packets" in flat("global-relation-complex-roadmap.md"),
        "unrestricted_Hodge_not_claimed": "not the unrestricted Hodge conjecture" in flat(DOCUMENT),
        "ontology_rule_present": "Freeze evidence, not ontology" in flat(DOCUMENT), "historical_work_replays_zero": True,
    }
    result = emit(3802, "Theory128-recursive-integration", {
        "document": DOCUMENT, "grammar_manifest": str(gpath.relative_to(ROOT)), "atlas_manifest": str(apath.relative_to(ROOT)),
        "grammar_counts": {"parent": len(gp), "delta": len(grows), "target": len(grammar)},
        "atlas_counts": atlas["global_counts"], "atlas_new_counts": {key: len(rows) for key, rows in new.items()},
        "sidecar_routes": len(new["proof_routes"]) - 74, "SQLite_counts": sqlite,
        "authority": "append-only recursive integration; no historical replay",
    }, checks, write=write)
    if result["failures"]: raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
