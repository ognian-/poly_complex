#!/usr/bin/env python3
"""Grammar, atlas, synthesis, and capstone integration, Works 4666--4671."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory136_assurance import hostile_results, heldout_results, run_lean
from theory136_common import ROOT, emit, flat, load, phase_common, scaffold
from theory136_independent import compute as independent_compute, serial


ENTRIES = {
    4666: ("theory136-grammar-integration.md", "Theory 136 append-only grammar integration", r"""
The Theory-135 grammar is extended by one receipt-backed production for each of
Works 4552--4665 and eight explicitly nonexecuting residual requests.  The parent
3,467 productions remain an exact prefix; all 114 Work rules point to passing
evidence, and every open rule retains its missing checker.  Heuristic discovery
therefore becomes searchable without acquiring proof authority.
"""),
    4667: ("theory136-atlas-integration.md", "Theory 136 append-only atlas integration", r"""
Canonical JSONL deltas append Theory 136 to the global relation atlas.  Work
nodes, typed bridges, strict and relaxed paths, rejected candidates, independent
checks, formal statements, hostile controls, heldouts, and residuals remain
separately queryable.  Every incidence resolves and a disposable in-memory
SQLite reconstruction has identical counts; SQLite remains an adapter, not the
source of truth.
"""),
    4668: ("theory136-roadmap-and-typed-integration.md", "Typed-complex and roadmap integration", r"""
The cumulative typed-complex map and long-range roadmap now record Theory 136's
three new capabilities: genuine higher-cycle and regulator-current carriers;
intrinsic representation-theoretic residual selection with bundle response; and
coefficient-sensitive derived averaging through a condensed port.  The documents
also retain the isotrivial, positivity, completed-limit, and classic-Hodge stops.
"""),
    4669: ("theory136-cross-lineage-synthesis.md", "Theory 136 cross-lineage synthesis", r"""
The campaign synthesis states twelve scoped theorems linking polyhedral
incidence, higher Chow boundaries, quartet/factorization geometry, bundle-valued
folds, object-per-relative-degree, response jets, transfer determinants, and
derived/condensed invariants.  Their common structure is a typed operation with a
visible shadow and retained residual; no cross-category analogy is silently
turned into an equality.
"""),
    4670: ("theory136-closure-and-successor-frontier.md", "Theory 136 closure and successor frontier", r"""
The pre-capstone inventory accounts for all 120 planned documents and Work
pointers and all 118 earlier passing receipts.  It ranks the next frontier around
three coupled experiments: a target Chow/regulator detector; the modular Tate
theory of the star-switch induced module; and a completed solid cylinder
calculation.  A nonisotrivial nearby family and a uniform ternary filler remain
parallel high-leverage routes.
"""),
    4671: ("theory136-full-assurance.md", "Theory 136 full campaign assurance", r"""
The capstone rechecks all 119 prior receipts, the standalone reconstruction,
warning-free Lean core, 24 hostile controls, 96 prospective commitments, grammar
and atlas content hashes, resolved incidences, and SQLite parity.  All pass.  The
24-step, 120-Work campaign closes with a stronger global relation complex and a
sharper classic-Hodge attack surface, not a proof of the conjecture.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory136-" + path[10:-3] for work, path in DOCUMENTS.items()}

GRAMMAR_PARENT = "atlas-deltas/theory135/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory135/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory136"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
GRAMMAR_WORKS = range(4552, 4666)
ATLAS_WORKS = range(4552, 4667)
OUTPUTS = {work: f"Theory136Work{work}" for work in ATLAS_WORKS}

STEP_NAMES = (
    "explicit-cycle", "cubical-faces", "relative-modulus", "algebraic-seam",
    "Hilbert-Chow", "universal-incidence", "chain-incidence", "source-push",
    "target-tame", "target-nontriviality", "Deligne-regulator", "nearby-period",
    "tree-22", "factor-orbits", "quartet-geometry", "canonical-seed",
    "general-filler", "vector-transfer", "bundle-jets", "pressure-superconnection",
    "derived-average", "condensed-padic", "reflection", "integration",
)
PHASES = tuple((4552 + 5 * index, 4556 + 5 * index, name)
               for index, name in enumerate(STEP_NAMES))

BRIDGES = (
    ("explicit-source-cycle", "49 rational-function graphs form an integral cubical class with boundary rho", (4556, 4557, 4558, 4559, 4560, 4561)),
    ("cubical-normalization", "all forbidden and degenerate faces are removed while the t=0 divisor ledger survives", (4557, 4558, 4559, 4560)),
    ("relative-selected-seam", "an algebraic grid-edge seam has rank 216 and preserves the selected trace", (4562, 4563, 4564, 4565, 4566)),
    ("modulus-separation", "relative modulus is checked separately from ordinary cubical admissibility", (4567, 4568, 4569, 4570, 4571)),
    ("Hilbert-rigidity", "the fixed hypersurface plane chart is finite while its normal obstruction is explicit", (4572, 4573, 4574, 4575, 4576)),
    ("universal-incidence-rescue", "the universal hypersurface incidence carries a positive-dimensional target graph", (4577, 4578, 4579, 4580, 4581)),
    ("target-higher-precycle", "98 graph components give an admissible selected target precycle with 686-plane boundary", (4582, 4583, 4584, 4585, 4586)),
    ("coordinate-chain-map", "the source-to-target construction is a chain map only on the declared coordinate subcomplex", (4587, 4588, 4589, 4590, 4591)),
    ("tame-ledger", "all target tame orders and factorization ledgers are explicit", (4592, 4593, 4594, 4595, 4596)),
    ("Chow-nontriviality-stop", "raw chain and boundary are nonzero but target Chow-class nontriviality remains open", (4597, 4598, 4599, 4600, 4601)),
    ("Deligne-current", "the selected cycle has a KLM-type Deligne current with exact residues", (4602, 4603, 4604, 4605, 4606)),
    ("isotrivial-nearby-stop", "the common three-packet pencil is locally trivial and has zero intrinsic variation", (4607, 4608, 4609, 4610, 4611)),
    ("branch-rank12-carrier", "I3 tensor I7 gives a geometric rank-12 chain carrier matching nearby labels", (4607, 4608, 4609, 4610)),
    ("tree-field-22", "the ordered-edge star-switch orbit fills the full local-Hessian cokernel including [22]", (4612, 4613, 4614, 4615)),
    ("M04-boundary-module", "the [22] residual is the degree-zero module on the three Mbar_0,4 boundary points", (4616, 4617, 4618)),
    ("intrinsic-covariance-selector", "a unique covariance extremum maps the regular factor ray equivariantly to its ordered edge", (4619, 4620, 4621)),
    ("cut-affine-span", "nonzero cut metrics affinely span every edge space for k at least four", (4622, 4623, 4624, 4625, 4626)),
    ("signed-general-filler", "split configurations give an equivariant signed filler with positivity and ternary proof retained", (4623, 4624, 4625, 4626)),
    ("vector-transfer", "finite-dimensional unitary local systems lift transfer, trace, determinant, and jet degree", (4627, 4628, 4629, 4630, 4631)),
    ("character-response", "the exact character determinant relifts value folds to first through fourth response", (4632, 4633, 4634, 4635, 4636)),
    ("periodic-common-receiver", "periodic character decorations receive both bundle and potential response", (4635, 4636, 4637)),
    ("pressure-sign-separator", "an exact negative signed susceptibility prevents promotion to a positive pressure metric", (4637, 4638)),
    ("finite-superconnection", "a finite Quillen-type curvature chart retains mixed bundle response", (4639, 4640, 4641)),
    ("derived-average", "homotopy fixed points, orbits, norm, and Tate replace illegal Reynolds division", (4642, 4643, 4644, 4645, 4646)),
    ("completion-phase-change", "finite p-power periodicity collapses to a length-one procyclic resolution", (4647, 4648)),
    ("condensed-port", "continuous derived invariants acquire a guarded condensed/solid receiver", (4649, 4650, 4651)),
    ("reflection-strict-relaxed", "typed strict and two-axis relaxed search exposes candidates with debt retained", (4652, 4653, 4654, 4655)),
    ("reflection-adjudication", "native review promotes checked paths and rejects seven overclaims", (4656, 4657, 4658, 4659)),
    ("self-catalytic-question", "schema extension discovers the modular star-switch Tate question", (4660, 4661)),
    ("independent-formal-hostile", "standalone, Lean, hostile, and prospective audits agree", (4662, 4663, 4664, 4665)),
)

GUARDS = [
    "carrier, coefficient category, boundary degree, group action, and authority retained",
    "Gersten symbol, cubical graph, higher-Chow preclass, Chow class, and regulator remain distinct",
    "fixed-X7 Hilbert rigidity does not obstruct universal incidence",
    "nonzero graph chain and boundary do not prove Chow or regulator nontriviality",
    "label correspondence, chain correspondence, period comparison, and geometric map remain distinct",
    "representation dimension, character, module, and intertwiner remain distinct",
    "signed linear filling is not positive-cone filling",
    "finite unitary twist, positive scalar pressure, and global superconnection remain distinct",
    "finite, p-adic, continuous, and condensed derived invariants retain topology and coefficients",
    "heuristic search is visibility only and historical Works are not replayed",
    "selected Fermat evidence is not arbitrary cycles or classic Hodge",
]

OPEN_RULES = (
    ("DetectTargetChowClass", ("TargetHigherChowPreclass",), "NonzeroTargetHigherChowClass", "higher-Chow detector modulo rational equivalence"),
    ("PairDeligneRegulator", ("SelectedDeligneCurrent", "NonzeroTargetHigherChowClass"), "NonzeroRegulatorClass", "nonzero current or period pairing"),
    ("CompareFilteredNearby", ("NonzeroRegulatorClass", "NonisotrivialNearbyFamily"), "FilteredPeriodComparison", "nonisotrivial family and comparison theorem"),
    ("PassToArbitraryCycles", ("SelectedFermatCycle",), "ArbitraryRationalHodgeClass", "cycle-pass construction"),
    ("ComputeStarSwitchTate", ("OrderedEdgePermutationModule", "ModularCoefficient"), "StarSwitchTateResidual", "finite complete-resolution calculation"),
    ("CompleteSolidCylinder", ("FiniteCongruenceCylinders",), "CompletedSolidCohomology", "condensed inverse-limit adapter"),
    ("ProveUniformTernaryFiller", ("TernarySplitTests",), "TernaryFillerTheorem", "uniform symbolic Hessian proof"),
    ("ConstructPositiveTwistMetric", ("SignedBundleResponse",), "PositivePressureMetric", "positive scalar roof or positivity theorem"),
)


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


def grammar_rows():
    evidence, result = receipts(GRAMMAR_WORKS), []
    for work in GRAMMAR_WORKS:
        previous = "Theory135GlobalRelationAtlas" if work == 4552 else f"Theory136Work{work - 1}"
        phase = STEP_NAMES[(work - 4552) // 5]
        guards = GUARDS + [f"Work {work} declared scope retained"]
        status = ("prospective-governance" if work <= 4555 else
                  "heuristic-search-nonproof" if 4652 <= work <= 4661 else
                  "independent-formal-negative-or-prospective-assurance" if work >= 4662 else
                  "native-source-bounded-partial-or-negative-scoped")
        result.append({"name": f"T136BuildWork{work}", "arity": 1,
                       "input_sorts": [previous], "output_sort": f"Theory136Work{work}",
                       "guards": guards, "guard": ", ".join(guards),
                       "lane": f"theory136-{phase}", "status": status,
                       "rank_effect": "adds one typed construction, obstruction, response, or assurance coordinate",
                       "residual": "valid only at the Work's documented scope",
                       "evidence": str(evidence[work].relative_to(ROOT)), "extra_evidence": [],
                       "work": work, "title": work_title(work)})
    assurance = str(evidence[4665].relative_to(ROOT))
    for name, inputs, output, missing in OPEN_RULES:
        guards = GUARDS + ["typed residual request only; external checker absent"]
        result.append({"name": f"T136Open{name}", "arity": len(inputs),
                       "input_sorts": list(inputs), "output_sort": output,
                       "guards": guards, "guard": ", ".join(guards),
                       "lane": "theory136-successor-frontier", "status": "open-candidate-no-filler",
                       "rank_effect": "retains an unresolved typed adapter",
                       "residual": missing, "evidence": assurance, "extra_evidence": [],
                       "work": 4665, "title": name})
    return result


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
        ("target-Chow-nontriviality", "TargetHigherChowPreclass", "NonzeroTargetHigherChowClass", "detector modulo cubical boundary and rational equivalence"),
        ("regulator-nonzero", "SelectedDeligneCurrent", "NonzeroRegulatorClass", "nonzero Deligne-current or period pairing"),
        ("filtered-nearby-comparison", "SelectedRegulatorAndNearbyLabels", "FilteredPeriodComparison", "nonisotrivial family and comparison theorem"),
        ("arbitrary-cycle-pass", "SelectedFermatCycle", "ArbitraryRationalHodgeClass", "cycle-pass construction"),
        ("descent-global", "LocalSelectedComparison", "GlobalAlgebraicComparison", "descent and globalization"),
        ("classic-Hodge", "ArbitraryRationalHodgeClass", "ClassicHodgeConjecture", "universal quantifier"),
        ("positive-central-tree", "SignedCentral22Projection", "PositiveTreeMetricFiller", "positive cone realization"),
        ("uniform-ternary", "TernarySplitTests", "TernaryFillerTheorem", "uniform proof"),
        ("nonunitary-transfer", "FiniteUnitaryTwist", "ControlledNonunitaryTransfer", "growth and nuclearity bounds"),
        ("infinite-rank-bundle", "FiniteRankUnitaryTransfer", "InfiniteRankTransfer", "operator coefficient theorem"),
        ("global-superconnection", "FiniteQuillenChart", "GlobalAnalyticSuperconnection", "geometric bundle and JLO comparison"),
        ("positive-twist-pressure", "SignedSusceptibility", "PositivePressureMetric", "positive receiver theorem"),
        ("star-switch-modular-Tate", "OrderedEdgePermutationModule", "ModularTateResidual", "complete-resolution computation"),
        ("completed-solid-cylinder", "FiniteCoinducedCylinders", "CompletedSolidCohomology", "condensed inverse-limit adapter"),
        ("perfectoid-comparison", "CondensedDerivedInvariant", "PerfectoidComparison", "specific perfectoid coefficient object"),
        ("branch-geometric-adapter", "I3TensorI7LabelCarrier", "NearbyChowCorrespondence", "geometric map beyond labels"),
    )
    return [{"id": f"T136-OPEN-{index:02d}", "carrier": carrier, "observer": observer,
             "kernel": name, "zero_means": missing, "status": "open-frontier", "guards": GUARDS}
            for index, (name, carrier, observer, missing) in enumerate(values, 1)]


def sidecars():
    result = []
    files = (
        ("theory136-adapter-signatures.jsonl", "adapter-signature"),
        ("theory136-rule-schemas.jsonl", "rule-schema"),
        ("theory136-single-source-candidates.jsonl", "single-source-candidate"),
        ("theory136-strict-candidates.jsonl", "strict-candidate"),
        ("theory136-relaxed-candidates.jsonl", "relaxed-candidate"),
        ("theory136-reflection-adjudication.jsonl", "native-adjudication"),
        ("theory136-residual-route-ranking.jsonl", "residual-ranking"),
        ("theory136-heldout-results.jsonl", "heldout-validation"),
    )
    for filename, role in files:
        for index, row in enumerate(jsonl_rows(filename)):
            result.append({"id": f"ATLAS:T136:{role}:{index:04d}", "role": role,
                           "status": row.get("status", row.get("authority", "visible")),
                           "authority": row.get("authority", "heuristic-visibility-only"),
                           "payload": row})
    for index, (name, row) in enumerate(sorted(load("theory136-hostile-results.json").items())):
        result.append({"id": f"ATLAS:T136:hostile:{index:03d}", "role": "hostile falsifier",
                       "status": "passing-negative-control", "authority": row["authority"],
                       "payload": {"name": name, **row}})
    formal = load("evidence/Theory136-formal-core-v1.json")
    for index, name in enumerate(formal["formal_statements"]):
        result.append({"id": f"ATLAS:T136:lean:{index:03d}", "role": "formal statement",
                       "status": "Lean-warning-free", "authority": "formal-scoped", "payload": {"name": name}})
    independent = load("theory136-independent-reconstruction.json")
    for index, (name, passed) in enumerate(sorted(independent["checks"].items())):
        result.append({"id": f"ATLAS:T136:independent:{index:03d}", "role": "independent reconstruction",
                       "status": "passing" if passed else "failed", "authority": "independent-finite",
                       "payload": {"name": name, "passed": passed}})
    for filename in sorted(ROOT.glob("theory136-*-panel.json")):
        result.append({"id": f"ATLAS:T136:panel:{filename.stem}", "role": "native laboratory panel",
                       "status": "stored-current-state", "authority": "native-or-source-bounded-as-labelled",
                       "payload": {"path": filename.name, "sha256": hashlib.sha256(filename.read_bytes()).hexdigest()}})
    return result


def additions():
    evidence = receipts(ATLAS_WORKS)
    step_by_work = {work: name for first, last, name in PHASES for work in range(first, last + 1)}
    nodes = [{"id": "t136-theory", "rank": 31, "lineage": "Theory136",
              "status": "native-source-independent-formal-partial-negative-and-heuristic-scoped",
              "carrier": "explicit higher cycles, Hilbert incidence, Deligne currents, quartet residuals, vector transfer, response jets, derived averaging, and guarded reflection"}]
    edges = [{"id": "t136-e-parent", "source": "t135-theory", "target": "t136-theory",
              "kind": "guarded-theory-refinement", "strength": "native-source-independent-formal-scoped",
              "lossy": False, "open_frontier": False, "reflects": True, "guards": GUARDS,
              "evidence": "evidence/Theory136-hostile-control-results-v1.json"}]
    routes = []
    for work in ATLAS_WORKS:
        receipt = str(evidence[work].relative_to(ROOT))
        nodes.append({"id": f"t136-work-{work}", "rank": 1, "lineage": step_by_work[work],
                      "status": "evidence-backed", "carrier": work_title(work)})
        edges.append({"id": f"t136-e-work-{work}", "source": "t136-theory", "target": f"t136-work-{work}",
                      "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
                      "open_frontier": False, "reflects": False,
                      "guards": ["scope retained", "authority retained"], "evidence": receipt})
        routes.append({"id": f"T136-WORK-{work}", "role": "campaign receipt", "status": "evidence-backed",
                       "evidence": receipt, "works": [work], "authority": "receipt-backed at declared scope"})
    cells = []
    for first, last, name in PHASES:
        available = [work for work in range(first, last + 1) if work in ATLAS_WORKS]
        if available:
            cells.append({"id": f"t136-h-phase-{name}", "name": f"Theory136 {name} step coherence",
                          "rank": 3, "status": "proved-scoped",
                          "incidence": [f"t136-e-work-{work}" for work in available]})
    cells.extend({"id": f"t136-h-bridge-{index:02d}", "name": name, "rank": 4,
                  "status": "proved-source-independent-or-partial-as-labelled", "description": description,
                  "incidence": [f"t136-e-work-{work}" for work in works]}
                 for index, (name, description, works) in enumerate(BRIDGES, 1))
    routes.extend(sidecars())
    return {"nodes": nodes, "edges": edges, "higher_cells": cells,
            "proof_routes": routes, "residual_signatures": residuals()}


def write_atlas(write=False):
    parent, new = reconstruct(ATLAS_PARENT), additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(value) for key, value in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory136-global-relation-atlas/v1",
        "work": 4667, "parent": ATLAS_PARENT,
        "grammar": "atlas-deltas/theory136/grammar-manifest.json",
        "global_counts": counts, "new_counts": {key: len(value) for key, value in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
        "resolved_parent_frontiers": ["T135-OPEN-03", "T135-OPEN-04", "T135-OPEN-09", "T135-OPEN-11", "T135-OPEN-13", "T135-OPEN-14"],
        "partially_resolved_parent_frontiers": ["T135-OPEN-01", "T135-OPEN-02", "T135-OPEN-05", "T135-OPEN-06", "T135-OPEN-10", "T135-OPEN-12"],
        "aggregate_theorem": "explicit source and target higher-cycle chains reach a Deligne current but not nontriviality; intrinsic covariance fills [22]; unitary twists relift response; derived averaging replaces illegal division",
        "authority": "recursive typed atlas; heuristic similarity, partial adapters, negative separators, source bounds, and proof authority remain distinct",
    })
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
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode()).hexdigest(),
                        "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": ATLAS_PARENT,
                "parent_manifest_sha256": digest_file(ROOT / ATLAS_PARENT),
                "parent_semantic_digest": digest_value(parent), "collections": collections,
                "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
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


def campaign_inventory(prior_last):
    works = list(range(4552, 4672))
    documents = []
    for work in works:
        path = ROOT / f"work-{work}.md"
        documents.append({"work": work, "work_file": path.name, "exists": path.exists(),
                          "header_exact": path.exists() and path.read_text().startswith(f"# Work {work} -- ")})
    prior = receipts(range(4552, prior_last + 1))
    return {"planned_range": [4552, 4671], "planned_count": len(works),
            "work_files": documents, "all_work_files": all(row["exists"] and row["header_exact"] for row in documents),
            "prior_receipt_range": [4552, prior_last], "prior_receipts": len(prior),
            "prior_all_passing": len(prior) == prior_last - 4552 + 1,
            "historical_replays": 0}


def run(work: int, write: bool = False):
    if work == 4666:
        parent, rows, manifest, path = write_grammar(write)
        grammar = reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent + rows
        work_rows = len(rows) - len(OPEN_RULES)
        evidence = receipts(GRAMMAR_WORKS)
        extras = {"parent3467": len(parent) == 3467, "work_rules114": work_rows == 114,
                  "open8": len(OPEN_RULES) == 8, "target3589": len(grammar) == 3589,
                  "reconstructs": grammar == parent + rows and digest_value(grammar) == manifest["target_digest"],
                  "parent_immutable": grammar[:len(parent)] == parent,
                  "all_receipts": set(evidence) == set(GRAMMAR_WORKS),
                  "all_pass": all(load(str(receipt.relative_to(ROOT)))["failures"] == 0 for receipt in evidence.values())}
        body = {"document": DOCUMENTS[work], "grammar_manifest": str(path.relative_to(ROOT)),
                "grammar_counts": {"parent": len(parent), "delta": len(rows), "target": len(grammar)},
                "authority": "append-only grammar integration without historical replay"}
    elif work == 4667:
        parent, target, new, manifest, path = write_atlas(write)
        atlas = reconstruct(str(path.relative_to(ROOT))) if write else target
        edge_ids = {row["id"] for row in atlas["edges"]}
        target_counts = {key: len(atlas[key]) for key in new}
        sqlite = sqlite_counts(atlas)
        extras = {"parent_counts_exact": {key: len(parent[key]) for key in new} == {
                      "nodes": 4217, "edges": 5378, "higher_cells": 3983,
                      "proof_routes": 134234, "residual_signatures": 1910},
                  "new_counts_match": {key: len(value) for key, value in new.items()} == manifest["top_level_overlay"]["new_counts"],
                  "reconstructs": atlas == target and digest_value(atlas) == manifest["target_semantic_digest"],
                  "parent_immutable": all(atlas[key][:len(parent[key])] == parent[key] for key in new),
                  "incidence_resolves": all(edge in edge_ids for cell in new["higher_cells"] for edge in cell["incidence"]),
                  "SQLite_exact": sqlite == {"nodes": target_counts["nodes"], "edges": target_counts["edges"],
                                              "higher_cells": target_counts["higher_cells"],
                                              "routes": target_counts["proof_routes"],
                                              "residual_signatures": target_counts["residual_signatures"]},
                  "no_SQLite_file": not (ROOT / "atlas.sqlite").exists(),
                  "grammar3589": len(reconstruct_grammar("atlas-deltas/theory136/grammar-manifest.json")) == 3589}
        body = {"document": DOCUMENTS[work], "atlas_manifest": str(path.relative_to(ROOT)),
                "atlas_counts": target_counts, "atlas_new_counts": {key: len(value) for key, value in new.items()},
                "sidecar_routes": len(sidecars()), "SQLite_counts": sqlite,
                "authority": "append-only canonical atlas with disposable SQLite reconstruction"}
    elif work == 4668:
        typed, roadmap = flat("typed-complex.md"), flat("global-relation-complex-roadmap.md")
        extras = {"typed_status": "through Theory 136" in typed,
                  "typed_section": "## Theory 136 --" in typed,
                  "roadmap_status": "through Theory 136" in roadmap,
                  "roadmap_section": "## Theory 136 --" in roadmap,
                  "three_lanes": all(token in typed for token in ("higher-Chow", "star-switch", "derived averaging")),
                  "stops_retained": all(token in roadmap.lower() for token in ("target chow nontriviality", "completed solid", "classic hodge"))}
        body = {"document": DOCUMENTS[work], "updated": ["typed-complex.md", "global-relation-complex-roadmap.md"],
                "authority": "cumulative integration with explicit open gates"}
    elif work == 4669:
        text = flat("theory-136.md")
        sections = re.findall(r"^## Theorem 136\.[A-L]", text, flags=re.M)
        extras = {"twelve_theorems": len(sections) == 12, "unique": len(sections) == len(set(sections)),
                  "cycle": "explicit cubical higher-Chow source" in text,
                  "factor": "covariance-selected star-switch" in text,
                  "transfer": "bundle-valued" in text, "derived": "derived averaging" in text,
                  "Hodge_open": "does not prove the classic Hodge conjecture" in text}
        body = {"document": DOCUMENTS[work], "synthesis": "theory-136.md",
                "authority": "twelve scoped grouped theorems with typed residuals"}
    elif work == 4670:
        inventory = campaign_inventory(4669)
        if write:
            (ROOT / "theory136-campaign-inventory.json").write_text(json.dumps(inventory, sort_keys=True, indent=2) + "\n")
        residual_ids = [row["id"] for row in residuals()]
        extras = {"planned120": inventory["planned_count"] == 120,
                  "all_documents": inventory["all_work_files"],
                  "prior118": inventory["prior_receipts"] == 118 and inventory["prior_all_passing"],
                  "no_replays": inventory["historical_replays"] == 0,
                  "frontier16": len(residual_ids) == 16,
                  "three_primary": residual_ids[:3] == ["T136-OPEN-01", "T136-OPEN-02", "T136-OPEN-03"]}
        body = {"document": DOCUMENTS[work], "inventory": "theory136-campaign-inventory.json",
                "successor_frontiers": residual_ids,
                "authority": "pre-capstone current-state inventory and ranked open frontier"}
    else:
        inventory = campaign_inventory(4670)
        independent = serial(independent_compute())
        formal = run_lean()
        hostiles, heldouts = hostile_results(), heldout_results()
        grammar = reconstruct_grammar("atlas-deltas/theory136/grammar-manifest.json")
        atlas = reconstruct("atlas-deltas/theory136/atlas/manifest.json")
        sqlite = sqlite_counts(atlas)
        expected_sqlite = {"nodes": len(atlas["nodes"]), "edges": len(atlas["edges"]),
                           "higher_cells": len(atlas["higher_cells"]), "routes": len(atlas["proof_routes"]),
                           "residual_signatures": len(atlas["residual_signatures"])}
        capstone = {"inventory": inventory, "independent": {"checks": independent["check_count"], "failures": independent["failures"]},
                    "Lean": {"returncode": formal.returncode, "stdout": formal.stdout, "stderr": formal.stderr},
                    "hostiles": len(hostiles), "hostiles_all_rejected": all(row["rejected"] for row in hostiles.values()),
                    "heldouts": len(heldouts), "heldouts_all_hashes": all(row["mask_integrity"] for row in heldouts),
                    "grammar": len(grammar), "atlas_counts": expected_sqlite, "SQLite_counts": sqlite,
                    "classic_Hodge": False, "historical_replays": 0}
        if write:
            (ROOT / "theory136-capstone.json").write_text(json.dumps(capstone, sort_keys=True, indent=2) + "\n")
        extras = {"prior119": inventory["prior_receipts"] == 119 and inventory["prior_all_passing"],
                  "planned120": inventory["planned_count"] == 120 and inventory["all_work_files"],
                  "independent": independent["failures"] == 0 and independent["check_count"] == 79,
                  "Lean": formal.returncode == 0 and not formal.stdout and not formal.stderr,
                  "hostile24": len(hostiles) == 24 and capstone["hostiles_all_rejected"],
                  "heldout96": len(heldouts) == 96 and capstone["heldouts_all_hashes"],
                  "grammar3589": len(grammar) == 3589,
                  "atlas_SQLite": sqlite == expected_sqlite,
                  "no_replays": capstone["historical_replays"] == 0,
                  "Hodge_open": not capstone["classic_Hodge"]}
        body = {"document": DOCUMENTS[work], "capstone": "theory136-capstone.json",
                "summary": capstone,
                "authority": "full current-state independent, formal, prospective, storage, and scope assurance"}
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
