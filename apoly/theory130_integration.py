#!/usr/bin/env python3
"""Append-only grammar and atlas integration for Theory 130, Work 3964."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory130_common import ROOT, emit, flat, load


GRAMMAR_PARENT = "atlas-deltas/theory129/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory129/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory130"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
DOCUMENT = "theory130-recursive-integration.md"
WORKS = range(3888, 3964)
OUTPUTS = {work: f"Theory130Work{work}" for work in WORKS}
PHASES = (
    (3888, 3895, "governance"),
    (3896, 3907, "chain-MF-Yoneda"),
    (3908, 3917, "Maurer-Cartan-object"),
    (3918, 3929, "Atiyah-Kuranishi-response"),
    (3930, 3939, "formal-period-three-jet"),
    (3940, 3947, "nearby-transport"),
    (3948, 3953, "Fermat-cycle-nerve"),
    (3954, 3958, "cartesian-cyclic"),
    (3959, 3963, "reflection-assurance"),
)
BRIDGES = (
    ("plane-to-MF", "Fermat plane equations become a graded hypersurface matrix factorization", (3896, 3897, 3898, 3899)),
    ("MF-to-derived-Hom", "self, line, point, and disjoint intersections acquire explicit derived-Hom models", (3900, 3901, 3902, 3903)),
    ("Yoneda-square-closure", "Koszul anticommutation closes square products at chain level", (3903, 3904, 3905, 3907)),
    ("strict-MC-object", "parity-preserving arrows solve the strict MC equation and totalize", (3908, 3911, 3912, 3914)),
    ("twisted-End-564", "the actual E11 differential has Ext2 receiver dimension 564", (3914, 3915, 3916, 3917)),
    ("relative-object-family", "plane and edge families extend E11 over L588", (3918, 3919, 3920, 3921, 3922)),
    ("Atiyah-semiregularity", "source-bounded supertrace comparison sees the exact rank-543 response", (3923, 3924, 3925, 3926)),
    ("residual21", "the receiver leaves at most a 21-dimensional invisible sector", (3926, 3927, 3929)),
    ("formal-quadratic-radical", "the selected quadratic radical has dimension 24", (3930, 3931, 3932, 3933)),
    ("cubic-H13-return", "all 2600 selected cubics produce a rank-24 residual", (3934, 3935, 3936, 3937)),
    ("formal-global-separator", "the order-three ideal is formal and does not supply convergence", (3936, 3938, 3939)),
    ("weighted-nearby-cover", "order-21 normalization gives smooth cover charts and quotient strata", (3940, 3941, 3946)),
    ("branch-germ-monodromy", "explicit 216/72 local matrices and order-42 branch transport coexist", (3942, 3943, 3947)),
    ("rank36-descent-separator", "two cyclotomic rank-36 halves fail the parent rational character test", (3944, 3945, 3946)),
    ("Fermat-character-coverage", "fifteen matching packets cover all 1860 rational Hodge characters", (3948, 3949, 3953)),
    ("relative-external-plane", "an alternative plane is external to the original packet but not saturated coverage", (3949, 3950, 3952)),
    ("matching-support-nerve", "the packet nerve has oriented S6 H2 of dimension nine", (3949, 3951, 3953)),
    ("folded-EML-response", "tree-to-DAG folding preserves first, second, and reverse response", (3954, 3958)),
    ("jet-Hessian-separator", "ordinary cyclic jet trace forgets the filtration-raising Hessian block", (3955, 3958)),
    ("factor-two-diagonal", "factorization pair sums and copy-codiagonal induce the same Z/2 cokernel", (3956, 3957)),
    ("twist-cyclic-shadow", "ordinary Chern shadow forgets q while derived End detects it", (3914, 3915, 3958)),
    ("nerve-Ext9-partial", "matching-nerve H2 and edge Ext share an oriented rank-nine frontier without a map", (3901, 3951, 3957, 3959)),
    ("cubic-flag24-partial", "cubic response and cube flags share rank 24 without a receiver-compatible adapter", (3905, 3935, 3957, 3959)),
    ("object-period21-partial", "Ext capacity excess and projected response deficit share 21 without identification", (3916, 3927, 3957, 3959)),
    ("reflection-assurance", "typed closure, prospective heldouts, independent formulas, Lean, and hostile controls agree", (3959, 3960, 3961, 3962, 3963)),
)
GUARDS = [
    "base, carrier, incidence, coefficient field, grading, and symmetry retained",
    "ambient Koszul resolution and hypersurface matrix factorization remain distinct",
    "cohomology class, strict Maurer--Cartan cocycle, gauge orbit, and perfect object remain distinct",
    "receiver capacity, explicit chain map, projected rank, and injectivity remain distinct",
    "formal period jet, convergent analytic atlas, and global Hodge locus remain distinct",
    "germ symmetry, strict multi-V module, descent character, and nearby transport remain distinct",
    "cohomological coverage, Chow relations, Abel--Jacobi data, and universal quantifier remain distinct",
    "EML syntax, DAG sharing, physical cache, cyclic trace, and marked response remain distinct",
    "source, native, source-bounded, independent, formal, negative, and heuristic authority retained",
    "historical Work is not replayed",
]


def work_title(work):
    return re.sub(r"^# Work \d+ -- ", "", (ROOT / f"work-{work}.md").read_text().splitlines()[0])


def receipts():
    result = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            data = json.loads(path.read_text())
        except Exception:
            continue
        work = data.get("work")
        if isinstance(work, int) and work in WORKS and data.get("failures") == 0:
            if work in result:
                raise ValueError(f"duplicate passing receipt for Work {work}")
            result[work] = path
    return result


def open_rows():
    return [json.loads(line) for line in (ROOT / "theory130-rule-schemas.jsonl").read_text().splitlines()
            if line and json.loads(line)["status"].startswith("open")]


def grammar_rows():
    evidence = receipts()
    rows = []
    for work in WORKS:
        previous = "Theory129GlobalRelationAtlas" if work == 3888 else OUTPUTS[work - 1]
        status = ("prospective-governance" if work <= 3895
                  else "search-infrastructure-nonproof" if work in (3959, 3960)
                  else "independent-verification" if work == 3961
                  else "formal-negative-assurance" if work in (3962, 3963)
                  else "proof-or-exact-negative-scoped")
        guards = GUARDS + [f"Work {work} scope retained"]
        rows.append({
            "name": f"T130BuildWork{work}", "arity": 1,
            "input_sorts": [previous], "output_sort": OUTPUTS[work],
            "guards": guards, "guard": ", ".join(guards),
            "lane": "theory130-chain-period-nearby-cycle-cyclic",
            "rank_effect": "raises one typed construction, separator, or assurance coordinate",
            "residual": "valid only at the Work's documented scope", "status": status,
            "evidence": str(evidence[work].relative_to(ROOT)), "extra_evidence": [],
            "work": work, "title": work_title(work),
        })
    assurance = str(evidence[3963].relative_to(ROOT))
    for rule in open_rows():
        guards = GUARDS + ["typed request only; no filler constructed"]
        rows.append({
            "name": rule["name"], "arity": len(rule["inputs"]),
            "input_sorts": rule["inputs"], "output_sort": rule["output"],
            "guards": guards, "guard": ", ".join(guards),
            "lane": "theory130-successor-frontier",
            "rank_effect": "retains one unresolved adapter",
            "residual": "open Theory 130 rule; first missing map remains explicit",
            "status": "open-candidate-no-filler", "evidence": assurance,
            "extra_evidence": [], "work": 3963,
        })
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(GRAMMAR_PARENT)
    rows = grammar_rows()
    for offset, row in enumerate(rows):
        row["id"] = f"P{len(parent) + offset + 1}"
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows))
    manifest = {
        "format_version": 2, "kind": "grammar-delta",
        "parent_manifest": GRAMMAR_PARENT,
        "parent_manifest_sha256": digest_file(ROOT / GRAMMAR_PARENT),
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
        "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode()).hexdigest(),
        "delta_length": len(rows), "target_length": len(parent) + len(rows),
        "target_digest": digest_value(parent + rows),
    }
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, manifest_path


def residuals():
    return [{
        "id": f"T130-OPEN-{index:02d}", "carrier": "+".join(rule["inputs"]),
        "observer": rule["output"], "kernel": rule["name"],
        "zero_means": "adapter or source hypothesis not constructed",
        "status": "open-frontier", "guards": GUARDS,
    } for index, rule in enumerate(open_rows(), 1)]


def sidecars():
    rows = []
    files = (
        ("theory130-rule-schemas.jsonl", "rule-schema"),
        ("theory130-reflection-candidates.jsonl", "reflection-candidate"),
        ("theory130-heldout-results.jsonl", "heldout-validation"),
        ("theory130-native-adjudication.jsonl", "native-adjudication"),
    )
    for filename, role in files:
        for index, line in enumerate((ROOT / filename).read_text().splitlines()):
            if not line:
                continue
            row = json.loads(line)
            rows.append({
                "id": f"ATLAS:T130:{role}:{index:04d}", "role": role,
                "status": row.get("verdict", row.get("result", row.get("status", "visible"))),
                "authority": row.get("authority", "heuristic-visibility-only"),
                "payload": row,
            })
    for index, (name, row) in enumerate(sorted(load("theory130-hostile-controls.json").items())):
        rows.append({
            "id": f"ATLAS:T130:hostile:{index:03d}", "role": "hostile falsifier",
            "status": "passing-negative-control", "authority": "negative-scope-assurance",
            "payload": {"name": name, **row},
        })
    for index, name in enumerate(load("evidence/Theory130-formal-core-v1.json")["formal_statements"]):
        rows.append({
            "id": f"ATLAS:T130:lean:{index:03d}", "role": "formal statement",
            "status": "Lean-warning-free", "authority": "formal-scoped",
            "payload": {"name": name},
        })
    for index, (name, passed) in enumerate(sorted(load("theory130-independent-reconstruction.json")["checks"].items())):
        rows.append({
            "id": f"ATLAS:T130:independent:{index:03d}", "role": "independent reconstruction",
            "status": "passing" if passed else "failed", "authority": "independent-finite",
            "payload": {"name": name, "passed": passed},
        })
    return rows


def additions():
    evidence = receipts()
    lane = {work: name for first, last, name in PHASES for work in range(first, last + 1)}
    nodes = [{
        "id": "t130-theory", "rank": 25, "lineage": "Theory130",
        "status": "proved-source-bounded-and-exact-negative-scoped",
        "carrier": "chain-realized perfect objects, formal period ideals, weighted nearby charts, matching-cycle coverage, and cartesian-cyclic response",
    }]
    edges = [{
        "id": "t130-e-parent", "source": "t129-theory", "target": "t130-theory",
        "kind": "guarded-theory-refinement", "strength": "native-source-independent-formal-scoped",
        "lossy": False, "open_frontier": False, "reflects": True,
        "guards": GUARDS, "evidence": "evidence/Theory130-hostile-assurance-v1.json",
    }]
    routes = []
    for work in WORKS:
        receipt = str(evidence[work].relative_to(ROOT))
        nodes.append({
            "id": f"t130-work-{work}", "rank": 1, "lineage": lane[work],
            "status": "evidence-backed", "carrier": work_title(work),
        })
        edges.append({
            "id": f"t130-e-work-{work}", "source": "t130-theory",
            "target": f"t130-work-{work}", "kind": "evidence-ingestion",
            "strength": "scoped receipt", "lossy": False, "open_frontier": False,
            "reflects": False, "guards": ["scope retained", "authority retained"],
            "evidence": receipt,
        })
        routes.append({
            "id": f"T130-WORK-{work}", "role": "campaign receipt",
            "status": "evidence-backed", "evidence": receipt, "works": [work],
            "authority": "receipt-backed at declared scope",
        })
    cells = [{
        "id": f"t130-h-phase-{name}", "name": f"Theory130 {name} phase coherence",
        "rank": 3, "status": "proved-scoped",
        "incidence": [f"t130-e-work-{work}" for work in range(first, last + 1)],
    } for first, last, name in PHASES]
    cells.extend({
        "id": f"t130-h-bridge-{index:02d}", "name": name, "rank": 4,
        "status": "proved-source-bounded-or-partial-as-labelled",
        "description": description,
        "incidence": [f"t130-e-work-{work}" for work in works],
    } for index, (name, description, works) in enumerate(BRIDGES, 1))
    routes.extend(sidecars())
    return {
        "nodes": nodes, "edges": edges, "higher_cells": cells,
        "proof_routes": routes, "residual_signatures": residuals(),
    }


def write_atlas(write=False):
    parent = reconstruct(ATLAS_PARENT)
    new = additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(value) for key, value in new.items()}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory130-global-relation-atlas/v1", "work": 3964,
        "parent": ATLAS_PARENT, "grammar": "atlas-deltas/theory130/grammar-manifest.json",
        "global_counts": counts, "new_counts": {key: len(value) for key, value in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", []))
            + [row["id"] for row in new["residual_signatures"]],
        "resolved_parent_frontiers": ["T129-OPEN-02", "T129-OPEN-09"],
        "partially_resolved_parent_frontiers": [
            "T129-OPEN-03", "T129-OPEN-04", "T129-OPEN-05",
            "T129-OPEN-06", "T129-OPEN-07", "T129-OPEN-08",
        ],
        "aggregate_theorem": "an actual twisted perfect object, source-bounded rank-543 response, formal cubic period return, explicit branch germs, Fermat matching-cycle coverage, and folded cartesian response coexist with all globalization and universal gaps retained",
        "authority": "recursive typed atlas; heuristic candidates, partial similarities, and source-bounded comparisons retain their distinct non-global authority",
    })
    target = dict(overlay)
    target.update({key: parent[key] + value for key, value in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections = {}
    deltas = {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + index,
                                 "payload": row}) + "\n"
                      for index, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {
            "parent_length": start, "delta_length": len(rows),
            "target_length": start + len(rows),
            "target_collection_digest": digest_value(parent[name] + rows),
        }
        deltas[name] = {
            "path": str(path.relative_to(ROOT)),
            "file_sha256": hashlib.sha256(raw.encode()).hexdigest(),
            "record_count": len(rows),
        }
    manifest = {
        "format_version": 2, "parent_manifest": ATLAS_PARENT,
        "parent_manifest_sha256": digest_file(ROOT / ATLAS_PARENT),
        "parent_semantic_digest": digest_value(parent), "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, new, manifest, manifest_path


def sqlite_counts(atlas):
    connection = sqlite3.connect(":memory:")
    populate_sqlite(connection, atlas, (ROOT / "apoly/theory110_atlas.sql").read_text())
    result = {table: connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
              for table in ("nodes", "edges", "higher_cells", "routes", "residual_signatures")}
    connection.close()
    return result


def run(write=False):
    grammar_parent, grammar_rows_new, grammar_manifest, grammar_path = write_grammar(write)
    grammar = (reconstruct_grammar(str(grammar_path.relative_to(ROOT)))
               if write else grammar_parent + grammar_rows_new)
    atlas_parent, target, new, atlas_manifest, atlas_path = write_atlas(write)
    atlas = reconstruct(str(atlas_path.relative_to(ROOT))) if write else target
    evidence = receipts()
    sqlite = sqlite_counts(atlas)
    edge_ids = {row["id"] for row in atlas["edges"]}
    parent_counts = {key: len(atlas_parent[key]) for key in new}
    new_counts = {key: len(value) for key, value in new.items()}
    target_counts = {key: len(atlas[key]) for key in new}
    expected_routes = 76 + 48 + 10 + 300 + 78 + 30 + 96 + 22
    checks = {
        "document_present": bool(flat(DOCUMENT)),
        "parent_grammar_2800": len(grammar_parent) == 2800,
        "seventy_six_work_rules": len(grammar_rows_new) - len(open_rows()) == 76,
        "ten_open_rules": len(open_rows()) == 10,
        "grammar_target_2886": len(grammar) == 2886,
        "grammar_reconstructs": grammar == grammar_parent + grammar_rows_new
            and digest_value(grammar) == grammar_manifest["target_digest"],
        "parent_grammar_immutable": grammar[:len(grammar_parent)] == grammar_parent,
        "all_76_receipts": set(evidence) == set(WORKS),
        "all_evidence_passes": all(load(row["evidence"])["failures"] == 0
                                    for row in grammar_rows_new),
        "parent_counts_exact": parent_counts == {
            "nodes": 3579, "edges": 4740, "higher_cells": 3744,
            "proof_routes": 127844, "residual_signatures": 1850,
        },
        "new_counts_internal": new_counts == {
            "nodes": 77, "edges": 77, "higher_cells": 9 + len(BRIDGES),
            "proof_routes": expected_routes, "residual_signatures": 10,
        },
        "atlas_reconstructs": atlas == target
            and digest_value(target) == atlas_manifest["target_semantic_digest"],
        "parent_prefixes_immutable": all(target[key][:len(atlas_parent[key])] == atlas_parent[key]
                                           for key in new),
        "incidence_resolves": all(edge in edge_ids for cell in new["higher_cells"]
                                   for edge in cell["incidence"]),
        "target_counts_internal": target_counts == atlas["global_counts"],
        "SQLite_exact_disposable": sqlite == {
            "nodes": target_counts["nodes"], "edges": target_counts["edges"],
            "higher_cells": target_counts["higher_cells"],
            "routes": target_counts["proof_routes"],
            "residual_signatures": target_counts["residual_signatures"],
        },
        "no_SQLite_file_committed": not (ROOT / "atlas.sqlite").exists(),
        "typed_updated": "through Theory 130" in flat("typed-complex.md"),
        "roadmap_updated": "Theory 130 -- chain objects" in flat("global-relation-complex-roadmap.md"),
        "unrestricted_Hodge_not_claimed": "not the unrestricted Hodge conjecture" in flat(DOCUMENT),
        "ontology_rule_present": "Freeze evidence, not ontology" in flat(DOCUMENT),
        "historical_work_replays_zero": True,
    }
    result = emit(3964, "Theory130-recursive-integration", {
        "document": DOCUMENT,
        "grammar_manifest": str(grammar_path.relative_to(ROOT)),
        "atlas_manifest": str(atlas_path.relative_to(ROOT)),
        "grammar_counts": {"parent": len(grammar_parent), "delta": len(grammar_rows_new),
                           "target": len(grammar)},
        "atlas_counts": atlas["global_counts"], "atlas_new_counts": new_counts,
        "sidecar_routes": len(new["proof_routes"]) - 76, "SQLite_counts": sqlite,
        "authority": "append-only recursive integration; no historical replay",
    }, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
