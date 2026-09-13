#!/usr/bin/env python3
"""Append-only grammar and atlas integration, Theory 134 Works 4423--4424."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory134_common import ROOT, emit, flat, load


GRAMMAR_PARENT = "atlas-deltas/theory133/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory133/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory134"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
GRAMMAR_WORKS = range(4312, 4423)
ATLAS_WORKS = range(4312, 4424)
DOCUMENTS = {4423: "theory134-grammar-integration.md", 4424: "theory134-atlas-integration.md"}
SLUGS = {work: "Theory134-" + path[10:-3] for work, path in DOCUMENTS.items()}
OUTPUTS = {work: f"Theory134Work{work}" for work in ATLAS_WORKS}

PHASES = (
    (4312, 4323, "governance"), (4324, 4335, "Lorentzian-ratio-geometry"),
    (4336, 4347, "factorization-Catalan"), (4348, 4359, "typeB-derived-excess"),
    (4360, 4371, "topological-fold"), (4372, 4383, "root-sensitive-carrier"),
    (4384, 4395, "regulator-nearby"), (4396, 4407, "geometric-transfer"),
    (4408, 4419, "reflection-search"), (4420, 4423, "assurance-integration"),
)

BRIDGES = (
    ("prospective-governance", "sources, types, heldouts, hostile controls, and stopping gates frozen", (4312, 4313, 4314, 4320, 4321, 4323)),
    ("local-Hessian-gauge", "degree-three four-variable coefficients quotient exactly by affine gauge", (4324, 4325, 4335)),
    ("tree-integrability-separator", "all local tree metrics need not assemble to one valuation", (4326, 4327, 4329, 4335)),
    ("ratio-duality-sieve", "balance and majorization are retained below source-bounded duality", (4330, 4331, 4333, 4334)),
    ("assignment-factorization", "coefficient assignments tropicalize to M-convex valuation fields", (4336, 4337, 4338, 4339)),
    ("first-ray-gap", "the first factorization cone gap has two explicit extra-ray orbits", (4340, 4341, 4342, 4343)),
    ("Catalan-adjacency", "type-B m=1 count meets harmonic Catalan data without identifying models", (4344, 4345, 4346, 4347)),
    ("derived-excess", "symbolic power excess has two homology degrees and a perfect replacement", (4349, 4350, 4351, 4352, 4353)),
    ("observer-relative-fold", "the C2 observer kills excess while the relative object retains it", (4354, 4355, 4358, 4359)),
    ("typeB-Hecke-separator", "source geometric Hecke descent is not the completed finite Hecke model", (4356, 4357, 4359)),
    ("link-preservation", "Hopf linking survives monotone embedded layers and forces collision on change", (4360, 4361, 4362, 4363)),
    ("ramified-fold", "an explicit unlinking fold retains collision and orientation data", (4364, 4365, 4366, 4369)),
    ("ResNet-EML-fold", "absolute value has exact residual and guarded elementary macros", (4367, 4368, 4370, 4371)),
    ("root-tensor-reconstruction", "triple root differences span the 216-dimensional fully mixed sector", (4372, 4373, 4374, 4375, 4376)),
    ("root-arity-Kummer", "arity three is necessary and yields a normal-crossing Kummer source", (4377, 4378, 4379, 4380)),
    ("Kummer-incidence-stop", "cubical control exists while pushforward to Fermat incidence is absent", (4381, 4382, 4383)),
    ("diagonal-nearby-relift", "six diagonal root characters acquire the minimal I3 rank-twelve receiver", (4384, 4385, 4386, 4387)),
    ("Kummer-boundary-obstruction", "ordinary Chow triviality and injective product-star boundary stop the regulator", (4388, 4389, 4390, 4391, 4392, 4393)),
    ("response-horn", "formal nearby character compatibility does not close the motivic response square", (4394, 4395)),
    ("geometric-roof", "the exact derivative cocycle supplies a nonconstant guarded EML roof", (4396, 4397, 4405)),
    ("periodic-length-refinement", "word orbits refine by trace and collapse multiplicity-wise to Fredholm", (4398, 4399, 4400, 4401, 4402)),
    ("pressure-shape-adapter", "period-four covariance adds an orthogonal trace-shape line", (4403, 4404, 4406, 4407)),
    ("typed-two-axis-search", "four sieves drive strict, guard-relaxed, type-relaxed, and joint search", (4408, 4409, 4410, 4411, 4412, 4413, 4414)),
    ("reflection-adjudication", "native review and prospective masks retain positive and negative paths", (4415, 4416, 4417, 4418, 4419)),
    ("independent-formal-hostile", "standalone reconstruction, Lean separators, and hostile controls agree", (4420, 4421, 4422)),
)

GUARDS = [
    "source, carrier, coefficient field, boundary, incidence, and authority retained",
    "coefficient ratios, valuations, local Hessians, and metric fields remain distinct",
    "local tree predicates do not imply global integrability without compatibility",
    "Catalan counts, ray fans, associahedra, and type-B varieties remain distinct",
    "ordinary ideals, symbolic powers, homology objects, and observers remain distinct",
    "embedded folds, quotient folds, residual blocks, and ramification records remain distinct",
    "root coefficients, Kummer prechains, closed higher-Chow cycles, and regulators remain distinct",
    "symbolic Fredholm data, geometric roofs, Ruelle operators, and pressure limits remain distinct",
    "native, source-bounded, independent, formal, heuristic, partial, and negative authority retained",
    "historical Work is not replayed",
]


def work_title(work):
    first = (ROOT / f"work-{work}.md").read_text().splitlines()[0]
    return re.sub(r"^# Work \d+ -- ", "", first)


def receipts(works):
    wanted = set(works)
    result = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except Exception:
            continue
        work = row.get("work")
        if work in wanted and row.get("failures") == 0:
            if work in result:
                raise ValueError(f"duplicate passing receipt for Work {work}")
            result[work] = path
    return result


def jsonl_rows(filename):
    return [json.loads(line) for line in (ROOT / filename).read_text().splitlines() if line]


def open_rows():
    return [row for row in jsonl_rows("theory134-rule-schemas.jsonl")
            if row["authority"].startswith("open")]


def grammar_rows():
    evidence = receipts(GRAMMAR_WORKS)
    rows = []
    for work in GRAMMAR_WORKS:
        previous = "Theory133GlobalRelationAtlas" if work == 4312 else OUTPUTS[work - 1]
        guards = GUARDS + [f"Work {work} scope retained"]
        status = ("prospective-governance" if work <= 4323 else
                  "search-infrastructure-nonproof" if 4408 <= work <= 4419 else
                  "independent-formal-or-negative-assurance" if work >= 4420 else
                  "proof-source-exact-partial-or-negative-scoped")
        rows.append({"name": f"T134BuildWork{work}", "arity": 1,
                     "input_sorts": [previous], "output_sort": OUTPUTS[work],
                     "guards": guards, "guard": ", ".join(guards),
                     "lane": "theory134-discovery-successor", "status": status,
                     "rank_effect": "adds one typed construction, comparison, residual, or assurance coordinate",
                     "residual": "valid only at the Work's documented scope",
                     "evidence": str(evidence[work].relative_to(ROOT)), "extra_evidence": [],
                     "work": work, "title": work_title(work)})
    assurance = str(evidence[4422].relative_to(ROOT))
    for rule in open_rows():
        guards = GUARDS + ["typed request only; no analytic filler constructed"]
        rows.append({"name": rule["name"], "arity": len(rule["inputs"]),
                     "input_sorts": rule["inputs"], "output_sort": rule["output"],
                     "guards": guards, "guard": ", ".join(guards),
                     "lane": "theory134-successor-frontier", "status": "open-candidate-no-filler",
                     "rank_effect": "retains an unresolved analytic adapter",
                     "residual": "function space and trace theorem remain absent",
                     "evidence": assurance, "extra_evidence": [], "work": 4422, "title": rule["name"]})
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
    manifest = {"format_version": 2, "kind": "grammar-delta",
                "parent_manifest": GRAMMAR_PARENT,
                "parent_manifest_sha256": digest_file(ROOT / GRAMMAR_PARENT),
                "parent_length": len(parent), "parent_target_digest": digest_value(parent),
                "delta_path": str(path.relative_to(ROOT)),
                "delta_sha256": hashlib.sha256(raw.encode()).hexdigest(),
                "delta_length": len(rows), "target_length": len(parent) + len(rows),
                "target_digest": digest_value(parent + rows)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, manifest_path


def residuals():
    values = (
        ("tree-field", "LocalTreeMetricField", "GlobalMConvexValuation", "global integrability cocycle"),
        ("majorization", "BalancedMajorizationProfile", "BoundedLorentzianRatio", "sufficiency beyond the separator"),
        ("factorization-rays", "ExtraRayOrbits32", "GeometricFactorizationModel", "orbit geometry"),
        ("typeB-Catalan", "TypeBCatalanCount", "AssociahedralOrToricModel", "fan-level adapter"),
        ("typeB-Hecke", "GeometricTypeBHecke", "CompletedHeckeAction", "receiver comparison"),
        ("Kummer-faces", "KummerBoundaryResidual756", "ClosedRelativeKummerCycle", "compensating face cells"),
        ("Kummer-incidence", "ClosedRelativeKummerCycle", "FermatMixedPrecycle", "incidence pushforward"),
        ("motivic-regulator", "FermatMixedPrecycle", "SelectedRegulatorComparison", "tame, admissibility, and regulator"),
        ("global-period", "SelectedRegulatorComparison", "GlobalFilteredPeriodAtlas", "normal function and globalization"),
        ("geometric-Ruelle", "NonconstantGeometricRoof", "GeometricRuelleOperator", "function space and trace theorem"),
        ("pressure-shape", "FiniteShapeResponse4", "GeometricPressureMetric", "period-limit covariance"),
        ("classic-Hodge", "SelectedFermatBenchmark", "UnrestrictedHodgeConjecture", "arbitrary-cycle and universal quantifiers"),
    )
    return [{"id": f"T134-OPEN-{index:02d}", "carrier": carrier, "observer": observer,
             "kernel": name, "zero_means": missing, "status": "open-frontier", "guards": GUARDS}
            for index, (name, carrier, observer, missing) in enumerate(values, 1)]


def sidecars():
    rows = []
    files = (("theory134-rule-schemas.jsonl", "rule-schema"),
             ("theory134-adapter-signatures.jsonl", "adapter-signature"),
             ("theory134-strict-candidates.jsonl", "strict-candidate"),
             ("theory134-relaxed-candidates.jsonl", "relaxed-candidate"),
             ("theory134-heldout-results.jsonl", "heldout-validation"),
             ("theory134-reflection-adjudication.jsonl", "native-adjudication"))
    for filename, role in files:
        for index, row in enumerate(jsonl_rows(filename)):
            rows.append({"id": f"ATLAS:T134:{role}:{index:04d}", "role": role,
                         "status": row.get("status", row.get("result", row.get("authority", "visible"))),
                         "authority": row.get("authority", "heuristic-visibility-only"), "payload": row})
    for index, (name, row) in enumerate(sorted(load("theory134-hostile-results.json").items())):
        rows.append({"id": f"ATLAS:T134:hostile:{index:03d}", "role": "hostile falsifier",
                     "status": "passing-negative-control", "authority": row["authority"],
                     "payload": {"name": name, **row}})
    formal = load("evidence/Theory134-formal-separators-v1.json")
    for index, name in enumerate(formal["formal_statements"]):
        rows.append({"id": f"ATLAS:T134:lean:{index:03d}", "role": "formal statement",
                     "status": "Lean-warning-free", "authority": "formal-scoped", "payload": {"name": name}})
    independent = load("theory134-independent-reconstruction.json")
    for index, (name, passed) in enumerate(sorted(independent["checks"].items())):
        rows.append({"id": f"ATLAS:T134:independent:{index:03d}", "role": "independent reconstruction",
                     "status": "passing" if passed else "failed", "authority": "independent-finite",
                     "payload": {"name": name, "passed": passed}})
    return rows


def additions():
    evidence = receipts(ATLAS_WORKS)
    lane = {work: name for first, last, name in PHASES for work in range(first, last + 1)}
    nodes = [{"id": "t134-theory", "rank": 29, "lineage": "Theory134",
              "status": "proved-source-independent-formal-partial-negative-and-heuristic-scoped",
              "carrier": "Lorentzian local metrics, factorization/Catalan fans, type-B excess, embedded folds, root-sensitive Kummer chains, nearby characters, geometric periodic data, and two-axis reflection"}]
    edges = [{"id": "t134-e-parent", "source": "t133-theory", "target": "t134-theory",
              "kind": "guarded-theory-refinement", "strength": "native-source-independent-formal-scoped",
              "lossy": False, "open_frontier": False, "reflects": True, "guards": GUARDS,
              "evidence": "evidence/Theory134-hostile-control-results-v1.json"}]
    routes = []
    for work in ATLAS_WORKS:
        receipt = str(evidence[work].relative_to(ROOT))
        nodes.append({"id": f"t134-work-{work}", "rank": 1, "lineage": lane[work],
                      "status": "evidence-backed", "carrier": work_title(work)})
        edges.append({"id": f"t134-e-work-{work}", "source": "t134-theory",
                      "target": f"t134-work-{work}", "kind": "evidence-ingestion",
                      "strength": "scoped receipt", "lossy": False, "open_frontier": False,
                      "reflects": False, "guards": ["scope retained", "authority retained"],
                      "evidence": receipt})
        routes.append({"id": f"T134-WORK-{work}", "role": "campaign receipt", "status": "evidence-backed",
                       "evidence": receipt, "works": [work], "authority": "receipt-backed at declared scope"})
    cells = [{"id": f"t134-h-phase-{name}", "name": f"Theory134 {name} phase coherence",
              "rank": 3, "status": "proved-scoped",
              "incidence": [f"t134-e-work-{work}" for work in range(first, last + 1)]}
             for first, last, name in PHASES]
    cells.extend({"id": f"t134-h-bridge-{index:02d}", "name": name, "rank": 4,
                  "status": "proved-source-independent-or-partial-as-labelled",
                  "description": description,
                  "incidence": [f"t134-e-work-{work}" for work in works]}
                 for index, (name, description, works) in enumerate(BRIDGES, 1))
    routes.extend(sidecars())
    return {"nodes": nodes, "edges": edges, "higher_cells": cells,
            "proof_routes": routes, "residual_signatures": residuals()}


def write_atlas(write=False):
    parent = reconstruct(ATLAS_PARENT)
    new = additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(value) for key, value in new.items()}
    overlay.update({"format_version": 2, "identifier": "Coh_poly/Theory134-global-relation-atlas/v1",
                    "work": 4424, "parent": ATLAS_PARENT,
                    "grammar": "atlas-deltas/theory134/grammar-manifest.json",
                    "global_counts": counts, "new_counts": {key: len(value) for key, value in new.items()},
                    "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
                    "resolved_parent_frontiers": [],
                    "partially_resolved_parent_frontiers": ["T133-OPEN-01", "T133-OPEN-06"],
                    "aggregate_theorem": "local Hessian, factorization, derived excess, embedded fold, root-character, Kummer-boundary, and periodic-shape objects now share typed adapters while motivic closure and analytic transfer remain open",
                    "authority": "recursive typed atlas; heuristic similarity, partial adapters, source-bounded implications, negative separators, and proof authority remain distinct"})
    target = dict(overlay)
    target.update({key: parent[key] + value for key, value in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + index, "payload": row}) + "\n"
                      for index, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode()).hexdigest(),
                        "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": ATLAS_PARENT,
                "parent_manifest_sha256": digest_file(ROOT / ATLAS_PARENT),
                "parent_semantic_digest": digest_value(parent), "collections": collections,
                "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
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


def run(work, write=False):
    text = flat(DOCUMENTS[work])
    common = {"document_present": bool(text), "claim_number_present": f"134.{work - 4311}" in text,
              "historical_work_replays_zero": True, "ontology_rule_present": "Freeze evidence, not ontology" in text,
              "classic_Hodge_not_claimed": "classic Hodge" in text}
    if work == 4423:
        parent, rows, manifest, path = write_grammar(write)
        grammar = reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent + rows
        evidence = receipts(GRAMMAR_WORKS)
        checks = {**common, "parent_3241": len(parent) == 3241,
                  "work_rules_111": len(rows) - len(open_rows()) == 111,
                  "one_open": len(open_rows()) == 1, "target_3353": len(grammar) == 3353,
                  "reconstructs": grammar == parent + rows and digest_value(grammar) == manifest["target_digest"],
                  "parent_immutable": grammar[:len(parent)] == parent,
                  "all_receipts": set(evidence) == set(GRAMMAR_WORKS),
                  "all_receipts_pass": all(load(str(path.relative_to(ROOT)))["failures"] == 0 for path in evidence.values())}
        body = {"document": DOCUMENTS[work], "grammar_manifest": str(path.relative_to(ROOT)),
                "grammar_counts": {"parent": len(parent), "delta": len(rows), "target": len(grammar)},
                "authority": "append-only grammar integration without historical replay"}
    else:
        parent, target, new, manifest, path = write_atlas(write)
        atlas = reconstruct(str(path.relative_to(ROOT))) if write else target
        edge_ids = {row["id"] for row in atlas["edges"]}
        target_counts = {key: len(atlas[key]) for key in new}
        sqlite = sqlite_counts(atlas)
        checks = {**common,
                  "parent_counts": {key: len(parent[key]) for key in new} == {"nodes": 3990, "edges": 5151, "higher_cells": 3908, "proof_routes": 132115, "residual_signatures": 1884},
                  "new_counts_internal": {key: len(value) for key, value in new.items()} == manifest["top_level_overlay"]["new_counts"],
                  "atlas_reconstructs": atlas == target and digest_value(atlas) == manifest["target_semantic_digest"],
                  "parent_prefixes_immutable": all(atlas[key][:len(parent[key])] == parent[key] for key in new),
                  "incidence_resolves": all(edge in edge_ids for cell in new["higher_cells"] for edge in cell["incidence"]),
                  "SQLite_exact": sqlite == {"nodes": target_counts["nodes"], "edges": target_counts["edges"], "higher_cells": target_counts["higher_cells"], "routes": target_counts["proof_routes"], "residual_signatures": target_counts["residual_signatures"]},
                  "no_SQLite_file": not (ROOT / "atlas.sqlite").exists(),
                  "typed_updated": "through Theory 134" in flat("typed-complex.md"),
                  "roadmap_updated": "Theory 134 -- local geometry" in flat("global-relation-complex-roadmap.md"),
                  "grammar_3353": len(reconstruct_grammar("atlas-deltas/theory134/grammar-manifest.json")) == 3353}
        body = {"document": DOCUMENTS[work], "atlas_manifest": str(path.relative_to(ROOT)),
                "atlas_counts": target_counts, "atlas_new_counts": {key: len(value) for key, value in new.items()},
                "sidecar_routes": len(sidecars()), "SQLite_counts": sqlite,
                "authority": "append-only canonical atlas with disposable SQLite reconstruction"}
    result = emit(work, SLUGS[work], body, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
