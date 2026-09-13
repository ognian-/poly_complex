#!/usr/bin/env python3
"""Append-only grammar and atlas integration, Works 4544--4545."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory135_common import ROOT, emit, flat, load, phase_common, scaffold


ENTRIES = {
    4544: ("theory135-grammar-integration.md", "Append-only grammar integration", r"""
The Theory 134 grammar is extended append-only by one evidence-backed production
for each of Works 4432--4543 and two explicitly open adapter requests.  Parent
productions remain byte-semantically unchanged, every construction points to its
passing receipt, and open rules do not execute.  The resulting grammar has 3,467
productions and retains heuristic search as visibility rather than proof.
"""),
    4545: ("theory135-atlas-integration.md", "Append-only global-atlas integration", r"""
Theory 135 is appended as canonical JSONL deltas over the Theory 134 atlas.  Work
nodes, typed bridge cells, all candidate paths, rejected paths, hostile controls,
formal statements, and independent checks remain separately queryable.  Every
higher-cell incidence resolves, an in-memory SQLite reconstruction has identical
counts, and no database file becomes the source of truth.  This integration makes
new relations searchable without asserting classic Hodge.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory135-" + path[10:-3] for work, path in DOCUMENTS.items()}
GRAMMAR_PARENT = "atlas-deltas/theory134/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory134/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory135"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
GRAMMAR_WORKS = range(4432, 4544)
ATLAS_WORKS = range(4432, 4545)
OUTPUTS = {work: f"Theory135Work{work}" for work in ATLAS_WORKS}

PHASES = (
    (4432, 4443, "governance"), (4444, 4455, "relative-Kummer"),
    (4456, 4467, "Fano-incidence"), (4468, 4479, "motivic-horn"),
    (4480, 4491, "geometric-operator"), (4492, 4503, "Fredholm-jets"),
    (4504, 4515, "pressure-geometry"), (4516, 4527, "integrability-factorization"),
    (4528, 4539, "reflection-search"), (4540, 4544, "assurance-grammar"),
)

BRIDGES = (
    ("prospective-governance", "sources, types, commitments, controls, and stopping gates are frozen", (4432, 4433, 4434, 4441, 4442, 4443)),
    ("relative-Kummer-kernel", "opposite product-star boundaries produce a nonzero diagonal relative kernel", (4444, 4445, 4446, 4455)),
    ("signed-root-seam", "the root-difference stencil maps the relative class to opposite rational trace packets", (4447, 4448, 4449, 4450)),
    ("relative-Galois-descent", "the integral difference-basis action fixes the rational trace", (4451, 4452, 4453)),
    ("algebraic-seam-stop", "formal relative closure is nonvacuous but no algebraic seam is supplied", (4454, 4455)),
    ("finite-plane-packet", "one matching produces a finite reduced etale 343-plane packet", (4456, 4457, 4458)),
    ("connected-finite-obstruction", "the connected root source cannot vary through the finite packet", (4459, 4460, 4461, 4462)),
    ("correspondence-rescue", "a finite root-locus incidence correspondence retains endpoints but not source dimension", (4463, 4464, 4465, 4467)),
    ("root-zero-cycle", "the rational trace is a nonzero degree-zero cycle on the root locus", (4468, 4469, 4470)),
    ("localization-lift", "Bloch localization supplies a nonzero source higher-Chow class with the root boundary", (4471, 4472, 4473)),
    ("Galois-Reynolds-lift", "finite averaging produces a rational invariant localization lift", (4474, 4475)),
    ("finite-incidence-push", "the root boundary pushes to the selected homologically-zero plane difference", (4476, 4477)),
    ("motivic-horn-stop", "the higher class lacks a higher-dimensional target incidence filler and regulator", (4478, 4479)),
    ("Schottky-disk-system", "twelve exact compact containments define a graph-directed holomorphic IFS", (4480, 4481, 4482, 4483)),
    ("Bergman-transfer", "weighted composition on four Bergman disks is bounded and trace class", (4484, 4485, 4486, 4487)),
    ("real-transfer-shadow", "the real Lipschitz receiver has an exact contracting Lasota--Yorke bound", (4488, 4489, 4490, 4491)),
    ("fixed-point-Jacobian", "geometric traces refine symbolic word counts by the fixed-point denominator", (4492, 4493, 4494, 4495)),
    ("Fredholm-jet-tower", "the primitive product splits into value and positive transverse jet layers", (4496, 4497, 4498, 4500)),
    ("constant-section-factor", "the old symbolic determinant is the literal constant-section invariant factor", (4498, 4499, 4501, 4502, 4503)),
    ("geometric-roof-Livsic", "an exact period-five pair separates the roof from three symbolic classes", (4504, 4505, 4506, 4507, 4510)),
    ("pressure-rank-four", "the Livsic quotient promotes the roof to a fourth positive pressure direction", (4508, 4509, 4511, 4512, 4515)),
    ("matrix-pressure-transport", "trace, length, roof class, and pressure variance form a guarded adapter", (4512, 4513, 4514)),
    ("S4-integrability-cokernel", "the eight-dimensional local-Hessian cokernel splits as 3+2+3", (4516, 4517, 4518)),
    ("tree-obstruction-module", "the known incompatible tree orbit occupies the two three-dimensional summands", (4519, 4521)),
    ("factorization-equivariant-filler", "the small extra-ray orbit fills the known obstruction with two-dimensional kernel", (4520, 4522, 4523, 4527)),
    ("unfilled-22-frontier", "the small filler misses [22], while the regular orbit carries it noncanonically", (4524, 4525, 4526)),
    ("Reynolds-meta-rule", "Galois and stabilizer averaging induce a guarded finite-group grammar operation", (4530, 4534, 4535, 4539)),
    ("residual-aware-reflection", "strict and two-axis relaxed search retain completion similarities and type debt", (4528, 4529, 4531, 4532, 4533)),
    ("reflection-adjudication", "native review retains promoted, rejected, deferred, and open candidates", (4535, 4536, 4537, 4538, 4539)),
    ("independent-formal-hostile", "standalone computation, Lean, hostile controls, and prospective hashes agree", (4540, 4541, 4542, 4543)),
)

GUARDS = [
    "source, carrier, coefficient field, boundary, incidence, and authority retained",
    "formal relative chain, algebraic morphism, correspondence, and higher-Chow class remain distinct",
    "connected-to-finite obstruction does not obstruct correspondences",
    "zero pushforward shadow does not imply a zero source class",
    "symbolic k0 factor and full geometric Fredholm determinant remain distinct",
    "finite covariance and asymptotic pressure variance remain distinct",
    "representation dimensions, characters, modules, and intertwiners remain distinct",
    "finite-group averaging requires equivariance and invertible group order",
    "native, source-bounded, independent, formal, heuristic, partial, and negative authority retained",
    "historical Work is not replayed",
]


def work_title(work):
    first = (ROOT / f"work-{work}.md").read_text().splitlines()[0]
    return re.sub(r"^# Work \d+ -- ", "", first)


def receipts(works):
    wanted, result = set(works), {}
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
    return [row for row in jsonl_rows("theory135-rule-schemas.jsonl")
            if row["authority"].startswith("open")]


def grammar_rows():
    evidence, rows = receipts(GRAMMAR_WORKS), []
    for work in GRAMMAR_WORKS:
        previous = "Theory134GlobalRelationAtlas" if work == 4432 else OUTPUTS[work - 1]
        guards = GUARDS + [f"Work {work} scope retained"]
        status = ("prospective-governance" if work <= 4443 else
                  "search-infrastructure-nonproof" if 4528 <= work <= 4539 else
                  "independent-formal-or-negative-assurance" if work >= 4540 else
                  "proof-source-exact-partial-or-negative-scoped")
        rows.append({"name": f"T135BuildWork{work}", "arity": 1,
                     "input_sorts": [previous], "output_sort": OUTPUTS[work],
                     "guards": guards, "guard": ", ".join(guards),
                     "lane": "theory135-relative-analytic-successor", "status": status,
                     "rank_effect": "adds one typed construction, obstruction, adapter, or assurance coordinate",
                     "residual": "valid only at the Work's documented scope",
                     "evidence": str(evidence[work].relative_to(ROOT)), "extra_evidence": [],
                     "work": work, "title": work_title(work)})
    assurance = str(evidence[4542].relative_to(ROOT))
    for rule in open_rows():
        guards = GUARDS + ["typed request only; required filler absent"]
        rows.append({"name": rule["name"], "arity": len(rule["inputs"]),
                     "input_sorts": rule["inputs"], "output_sort": rule["output"],
                     "guards": guards, "guard": ", ".join(guards),
                     "lane": "theory135-successor-frontier", "status": "open-candidate-no-filler",
                     "rank_effect": "retains an unresolved typed adapter",
                     "residual": "no construction at the declared target type",
                     "evidence": assurance, "extra_evidence": [], "work": 4542, "title": rule["name"]})
    return rows


def write_grammar(write=False):
    parent, rows = reconstruct_grammar(GRAMMAR_PARENT), grammar_rows()
    for offset, row in enumerate(rows):
        row["id"] = f"P{len(parent) + offset + 1}"
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent) + index, "payload": row}) + "\n"
                  for index, row in enumerate(rows))
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": GRAMMAR_PARENT,
                "parent_manifest_sha256": digest_file(ROOT / GRAMMAR_PARENT),
                "parent_length": len(parent), "parent_target_digest": digest_value(parent),
                "delta_path": str(path.relative_to(ROOT)), "delta_sha256": hashlib.sha256(raw.encode()).hexdigest(),
                "delta_length": len(rows), "target_length": len(parent) + len(rows),
                "target_digest": digest_value(parent + rows)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, manifest_path


def residuals():
    values = (
        ("algebraic-seam", "FormalRelativeKummerCycle", "AlgebraicRelativeCycle", "geometric seam or modulus pair"),
        ("higher-incidence", "HigherChowLocalizationClass", "TargetHigherChowClass", "higher-dimensional incidence correspondence"),
        ("explicit-Bloch-cycle", "AbstractLocalizationLift", "ExplicitAdmissibleHigherCycle", "face-proper representative"),
        ("target-tame", "ExplicitAdmissibleHigherCycle", "ClosedTargetCycle", "target rational functions and tame symbols"),
        ("regulator", "ClosedTargetCycle", "SelectedNormalFunction", "Deligne regulator and nontriviality"),
        ("global-period", "SelectedNormalFunction", "GlobalFilteredPeriodAtlas", "global comparison and algebraicity"),
        ("arbitrary-cycle", "SelectedFermatPlaneDifference", "ArbitraryRationalHodgeClass", "cycle-class passage"),
        ("universal-Hodge", "ArbitraryRationalHodgeClass", "ClassicHodgeConjecture", "universal quantifier"),
        ("integrability-22", "ResidualS4Module22", "GeometricIntegrabilityFiller", "witnessed tree field or canonical seed"),
        ("completion-functor", "MotivicAndAnalyticCompletionPattern", "TypedCompletionFunctor", "cross-category functor"),
        ("higher-rank-transfer", "RankOneSchottkyTransfer", "HigherRankTransferAtlas", "receiver and trace theory"),
        ("pressure-cross-terms", "PositivePressureMetric4", "ExplicitPressureGram4", "spectral or numerical covariance values"),
        ("canonical-regular-seed", "RegularFactorizationCarrier24", "CanonicalCokernelSurjection", "geometric selection principle"),
        ("Reynolds-noninvertible", "FiniteGroupAveraging", "IntegralOrModularAveraging", "group-order torsion replacement"),
    )
    return [{"id": f"T135-OPEN-{index:02d}", "carrier": carrier, "observer": observer,
             "kernel": name, "zero_means": missing, "status": "open-frontier", "guards": GUARDS}
            for index, (name, carrier, observer, missing) in enumerate(values, 1)]


def sidecars():
    rows = []
    files = (("theory135-rule-schemas.jsonl", "rule-schema"),
             ("theory135-adapter-signatures.jsonl", "adapter-signature"),
             ("theory135-strict-candidates.jsonl", "strict-candidate"),
             ("theory135-relaxed-candidates.jsonl", "relaxed-candidate"),
             ("theory135-heldout-results.jsonl", "heldout-validation"),
             ("theory135-reflection-adjudication.jsonl", "native-adjudication"))
    for filename, role in files:
        for index, row in enumerate(jsonl_rows(filename)):
            rows.append({"id": f"ATLAS:T135:{role}:{index:04d}", "role": role,
                         "status": row.get("status", row.get("revealed", row.get("authority", "visible"))),
                         "authority": row.get("authority", "heuristic-visibility-only"), "payload": row})
    for index, (name, row) in enumerate(sorted(load("theory135-hostile-results.json").items())):
        rows.append({"id": f"ATLAS:T135:hostile:{index:03d}", "role": "hostile falsifier",
                     "status": "passing-negative-control", "authority": row["authority"],
                     "payload": {"name": name, **row}})
    formal = load("evidence/Theory135-formal-core-v1.json")
    for index, name in enumerate(formal["formal_statements"]):
        rows.append({"id": f"ATLAS:T135:lean:{index:03d}", "role": "formal statement",
                     "status": "Lean-warning-free", "authority": "formal-scoped", "payload": {"name": name}})
    independent = load("theory135-independent-reconstruction.json")
    for index, (name, passed) in enumerate(sorted(independent["checks"].items())):
        rows.append({"id": f"ATLAS:T135:independent:{index:03d}", "role": "independent reconstruction",
                     "status": "passing" if passed else "failed", "authority": "independent-finite",
                     "payload": {"name": name, "passed": passed}})
    return rows


def additions():
    evidence = receipts(ATLAS_WORKS)
    lane = {work: name for first, last, name in PHASES for work in range(first, last + 1)}
    nodes = [{"id": "t135-theory", "rank": 30, "lineage": "Theory135",
              "status": "proved-source-independent-formal-partial-negative-and-heuristic-scoped",
              "carrier": "relative Kummer chains, finite incidence and motivic localization, geometric Schottky operators, Fredholm jets, pressure classes, S4 fillers, and residual-aware reflection"}]
    edges = [{"id": "t135-e-parent", "source": "t134-theory", "target": "t135-theory",
              "kind": "guarded-theory-refinement", "strength": "native-source-independent-formal-scoped",
              "lossy": False, "open_frontier": False, "reflects": True, "guards": GUARDS,
              "evidence": "evidence/Theory135-hostile-control-results-v1.json"}]
    routes = []
    for work in ATLAS_WORKS:
        receipt = str(evidence[work].relative_to(ROOT))
        nodes.append({"id": f"t135-work-{work}", "rank": 1, "lineage": lane[work],
                      "status": "evidence-backed", "carrier": work_title(work)})
        edges.append({"id": f"t135-e-work-{work}", "source": "t135-theory", "target": f"t135-work-{work}",
                      "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
                      "open_frontier": False, "reflects": False, "guards": ["scope retained", "authority retained"],
                      "evidence": receipt})
        routes.append({"id": f"T135-WORK-{work}", "role": "campaign receipt", "status": "evidence-backed",
                       "evidence": receipt, "works": [work], "authority": "receipt-backed at declared scope"})
    cells = [{"id": f"t135-h-phase-{name}", "name": f"Theory135 {name} phase coherence", "rank": 3,
              "status": "proved-scoped", "incidence": [f"t135-e-work-{work}" for work in range(first, last + 1)]}
             for first, last, name in PHASES]
    cells.extend({"id": f"t135-h-bridge-{index:02d}", "name": name, "rank": 4,
                  "status": "proved-source-independent-or-partial-as-labelled", "description": description,
                  "incidence": [f"t135-e-work-{work}" for work in works]}
                 for index, (name, description, works) in enumerate(BRIDGES, 1))
    routes.extend(sidecars())
    return {"nodes": nodes, "edges": edges, "higher_cells": cells,
            "proof_routes": routes, "residual_signatures": residuals()}


def write_atlas(write=False):
    parent, new = reconstruct(ATLAS_PARENT), additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(value) for key, value in new.items()}
    overlay.update({"format_version": 2, "identifier": "Coh_poly/Theory135-global-relation-atlas/v1",
                    "work": 4545, "parent": ATLAS_PARENT,
                    "grammar": "atlas-deltas/theory135/grammar-manifest.json",
                    "global_counts": counts, "new_counts": {key: len(value) for key, value in new.items()},
                    "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
                    "resolved_parent_frontiers": ["T134-OPEN-06", "T134-OPEN-10"],
                    "partially_resolved_parent_frontiers": ["T134-OPEN-01", "T134-OPEN-03", "T134-OPEN-07", "T134-OPEN-08", "T134-OPEN-09", "T134-OPEN-11"],
                    "aggregate_theorem": "formal Kummer closure reaches a finite-incidence obstruction and localization lift; geometric transfer reaches its jet determinant and pressure metric; factorization fills the witnessed integrability module while typed residuals remain",
                    "authority": "recursive typed atlas; heuristic similarity, pattern rules, source-bounded implications, negative separators, and proof authority remain distinct"})
    target = dict(overlay)
    target.update({key: parent[key] + value for key, value in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start, path = len(parent[name]), ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + index, "payload": row}) + "\n"
                      for index, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)), "file_sha256": hashlib.sha256(raw.encode()).hexdigest(),
                        "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": ATLAS_PARENT,
                "parent_manifest_sha256": digest_file(ROOT / ATLAS_PARENT),
                "parent_semantic_digest": digest_value(parent), "collections": collections,
                "deltas": deltas, "top_level_overlay": overlay, "target_semantic_digest": digest_value(target)}
    path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, new, manifest, path


def sqlite_counts(atlas):
    connection = sqlite3.connect(":memory:")
    populate_sqlite(connection, atlas, (ROOT / "apoly/theory110_atlas.sql").read_text())
    result = {table: connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
              for table in ("nodes", "edges", "higher_cells", "routes", "residual_signatures")}
    connection.close()
    return result


def run(work: int, write: bool = False):
    if work == 4544:
        parent, rows, manifest, path = write_grammar(write)
        grammar = reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent + rows
        evidence = receipts(GRAMMAR_WORKS)
        extras = {"parent3353": len(parent) == 3353, "work_rules112": len(rows) - len(open_rows()) == 112,
                  "open2": len(open_rows()) == 2, "target3467": len(grammar) == 3467,
                  "reconstructs": grammar == parent + rows and digest_value(grammar) == manifest["target_digest"],
                  "parent_immutable": grammar[:len(parent)] == parent,
                  "all_receipts": set(evidence) == set(GRAMMAR_WORKS),
                  "all_pass": all(load(str(path.relative_to(ROOT)))["failures"] == 0 for path in evidence.values())}
        body = {"document": DOCUMENTS[work], "grammar_manifest": str(path.relative_to(ROOT)),
                "grammar_counts": {"parent": len(parent), "delta": len(rows), "target": len(grammar)},
                "authority": "append-only grammar integration without historical replay"}
    else:
        parent, target, new, manifest, path = write_atlas(write)
        atlas = reconstruct(str(path.relative_to(ROOT))) if write else target
        edge_ids = {row["id"] for row in atlas["edges"]}
        target_counts = {key: len(atlas[key]) for key in new}
        sqlite = sqlite_counts(atlas)
        extras = {"parent_counts": {key: len(parent[key]) for key in new} == {"nodes": 4103, "edges": 5264, "higher_cells": 3943, "proof_routes": 133219, "residual_signatures": 1896},
                  "new_counts": {key: len(value) for key, value in new.items()} == manifest["top_level_overlay"]["new_counts"],
                  "reconstructs": atlas == target and digest_value(atlas) == manifest["target_semantic_digest"],
                  "parent_immutable": all(atlas[key][:len(parent[key])] == parent[key] for key in new),
                  "incidence_resolves": all(edge in edge_ids for cell in new["higher_cells"] for edge in cell["incidence"]),
                  "SQLite_exact": sqlite == {"nodes": target_counts["nodes"], "edges": target_counts["edges"], "higher_cells": target_counts["higher_cells"], "routes": target_counts["proof_routes"], "residual_signatures": target_counts["residual_signatures"]},
                  "no_SQLite_file": not (ROOT / "atlas.sqlite").exists(),
                  "typed_updated": "through Theory 135" in flat("typed-complex.md"),
                  "roadmap_updated": "Theory 135 -- relative closure" in flat("global-relation-complex-roadmap.md"),
                  "grammar3467": len(reconstruct_grammar("atlas-deltas/theory135/grammar-manifest.json")) == 3467}
        body = {"document": DOCUMENTS[work], "atlas_manifest": str(path.relative_to(ROOT)),
                "atlas_counts": target_counts, "atlas_new_counts": {key: len(value) for key, value in new.items()},
                "sidecar_routes": len(sidecars()), "SQLite_counts": sqlite,
                "authority": "append-only canonical atlas with disposable SQLite reconstruction"}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, DOCUMENTS[work]), **extras}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scaffold", action="store_true")
    args = parser.parse_args()
    if args.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif args.work is not None:
        run(args.work, args.write)
    else:
        parser.error("choose --scaffold or --work")
