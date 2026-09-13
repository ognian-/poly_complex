#!/usr/bin/env python3
"""Grammar, atlas, synthesis, and capstone integration, Works 4787--4791."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from theory111_closure import reconstruct_grammar
from theory137_assurance import hostile_results, heldout_results, run_lean
from theory137_common import ROOT, emit, flat, load, phase_common, scaffold
from theory137_independent import compute as independent_compute, serial


ENTRIES = {
    4787: ("theory137-grammar-integration.md", "Theory 137 append-only grammar integration", r"""
The Theory-136 grammar is extended by one receipt-backed production for each
of Works 4672--4786 and eight explicitly nonexecuting residual requests.  The
parent 3,589 productions remain an exact prefix.  All 115 Work rules point to
passing evidence; every residual rule names its missing checker.  The target
has 3,712 productions, and heuristic visibility acquires no proof authority.
"""),
    4788: ("theory137-atlas-integration.md", "Theory 137 append-only atlas integration", r"""
Canonical JSONL deltas append Theory 137 to the global relation atlas.  Work
nodes, typed bridges, strict and relaxed multi-input paths, rejected
candidates, independent checks, formal statements, hostile controls,
prospective outcomes, panels, and residuals remain separately queryable.
Every incidence resolves, and a disposable in-memory SQLite reconstruction
has identical counts.  SQLite remains an adapter, not the source of truth.
"""),
    4789: ("theory137-roadmap-and-typed-integration.md", "Theory 137 typed-complex and roadmap integration", r"""
The cumulative typed-complex map and long-range roadmap now record Theory
137's cross-packet detector boundary, nonisotrivial marked response jet,
integral/modular star residual, completed observable cylinder, two-place
Schottky chart, and uniform positive ternary filling.  They also retain the
unevaluated regulator, third-order family, branch-intertwiner, noncoinduced
Bockstein, perfectoid comparison, arbitrary-cycle, and classic-Hodge stops.
"""),
    4790: ("theory137-synthesis-and-successor-frontier.md", "Theory 137 synthesis and successor frontier", r"""
Twelve grouped theorems state the campaign's scoped mathematical gains and
their exact residuals.  The ranked successor frontier couples the two hardest
motivic tests with third-order deformation, a noncoinduced modular carrier,
and geometric locally analytic transfer.  Minimum-support positivity and
perfectoid tensor descent remain orthogonal leverage.  The pre-capstone
inventory accounts for all 120 Work documents and all 118 earlier receipts.
"""),
    4791: ("theory137-full-assurance.md", "Theory 137 full campaign assurance", r"""
The capstone checks all 119 prior Theory-137 receipts, the standalone 159-check
reconstruction, warning-free 165-statement Lean core, 24 hostile controls, 96
prospective commitments, grammar and atlas content hashes, resolved
incidences, and SQLite parity.  All pass without historical replay.  The
24-step, 120-Work campaign closes with a stronger global relation complex and
a sharper classic-Hodge attack surface, not a proof of the conjecture.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory137-" + path[10:-3] for work, path in DOCUMENTS.items()}

GRAMMAR_PARENT = "atlas-deltas/theory136/grammar-manifest.json"
ATLAS_PARENT = "atlas-deltas/theory136/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory137"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
GRAMMAR_WORKS = range(4672, 4787)
ATLAS_WORKS = range(4672, 4788)

STEP_NAMES = (
    "governance", "target-quotient", "specialization-tame", "regulator",
    "incidence-deformation", "incidence-persistence", "filtered-response",
    "motivic-period", "star-Shapiro", "modular-Hessian", "modular-residual",
    "factorization-Tate", "completed-cylinder", "continuous-contraction",
    "condensed-comparison", "congruence-Lie", "Schottky-closure",
    "perfectoid-boundary", "ternary-proof", "positive-sparsity",
    "cross-lineage", "reflection", "assurance", "integration",
)
PHASES = tuple((4672 + 5 * index, 4676 + 5 * index, name)
               for index, name in enumerate(STEP_NAMES))

GUARDS = [
    "carrier, coefficient category, boundary degree, topology, action, positivity, and authority retained",
    "raw chain, formal quotient, higher-Chow class, current, and nonzero regulator remain distinct",
    "order-two incidence persistence is not an all-order formal or algebraic family",
    "rank equality is not a representation or an intertwiner",
    "integral, characteristic two, characteristic three, and good-characteristic results remain separated",
    "continuous observable functions, measures, group algebras, and abstract modules remain distinct",
    "a typed perfectoid coefficient is not a completed tensor-descent comparison",
    "positive residual representation is relative to the Hessian quotient and split dictionary",
    "heuristic search is visibility only and historical Works are not replayed",
    "the selected Fermat benchmark is not arbitrary cycles or classic Hodge",
]

OPEN_RULES = (
    ("DescendCrossPacketChowDetector", ("FormalCrossPacketDetector",),
     "NonzeroTargetHigherChowClass", "descent through global rational equivalence"),
    ("EvaluateAntiRegulatorPairing", ("AntiInvariantKLMCurrent", "ClosedAntiTestSector"),
     "NonzeroRegulatorClass", "evaluated nonzero Deligne pairing on a proved class"),
    ("IntegrateIncidenceThirdOrder", ("IncidenceOrderTwoJet",),
     "AlgebraicHigherChowFamily", "third obstruction and algebraization"),
    ("ConstructBranchResponseIntertwiner", ("BranchAntiCarrier", "FilteredResponseRankSix"),
     "BranchResponseIntertwiner", "action-compatible geometric correspondence"),
    ("FindNoncoinducedHessianBockstein", ("HessianTorsionFour", "ModularTreeCarrier"),
     "HessianTateConnectingClass", "noncoinduced carrier and nonzero connecting map"),
    ("ComparePerfectoidTensorDescent", ("SchottkyPerfectoidCoefficient", "CondensedCylinder"),
     "PerfectoidCondensedComparison", "derived completed tensor versus v-totalization"),
    ("OptimizePositiveSupport", ("PositiveSplitFiller",),
     "MinimumPositiveSupport", "exact orbit-aware conic optimization"),
    ("BuildGeometricPadicTransfer", ("OpenSchottkyClosure", "CharacterResponseJet"),
     "LocallyAnalyticTransfer", "geometric locally analytic operator and bounds"),
)

BRIDGES = (
    ("governed-detector-campaign", "prospective commitments and typed stops govern all five mathematical fronts", (4672, 4673, 4674, 4675, 4784, 4785)),
    ("formal-cross-packet-detector", "the selected class survives normalization and known ruling relations in a rank-433 formal quotient", (4676, 4677, 4678, 4679, 4680, 4681)),
    ("tame-Fourier-stop", "specialization and tame Fourier functionals detect only before global rational-equivalence descent", (4682, 4683, 4684, 4685, 4686)),
    ("anti-current-sector", "the selected KLM current has a symmetry-compatible anti sector but no evaluated nonzero pairing", (4687, 4688, 4689, 4690, 4691)),
    ("nonisotrivial-incidence", "a rank-28 non-gauge tangent sector contains an explicit anti-invariant direction", (4692, 4693, 4694, 4695, 4696, 4697)),
    ("order-two-plane-persistence", "one rational acceleration preserves all 686 marked planes through second order", (4697, 4698, 4699, 4700, 4701)),
    ("marked-filtered-response", "Jacobian multiplication has ranks 6-635-635-6, nonzero square, zero cube, and a separate acceleration", (4702, 4703, 4704, 4705, 4706)),
    ("period-comparison-stop", "the cohomological cycle square stays zero while ambient filtration varies and branch actions fail to intertwine", (4707, 4708, 4709, 4710, 4711)),
    ("ordered-edge-Tate", "the ordered-edge module is induced from C2 and has an exact coefficient-sensitive Tate packet", (4712, 4713, 4714, 4715, 4716)),
    ("integral-Hessian-wall", "Smith form gives a free rank-eight residual plus four two-torsion classes", (4717, 4718, 4719, 4720, 4721)),
    ("canonical-half-star", "the even star map admits a unique equivariant integral half which surjects onto the free residual", (4722, 4723, 4724, 4725, 4726)),
    ("factor-ray-parity-bridge", "the 24-ray orbit maps through a two-element fibre onto ordered edges and the half-star free quotient", (4727, 4728, 4729, 4730, 4731)),
    ("completed-coinduced-contraction", "an explicit nonaveraging homotopy contracts continuous coinduced observables in positive degree", (4732, 4733, 4734, 4735, 4736, 4737, 4738)),
    ("observable-separators", "function, measure, group-algebra, trivial-coefficient, and arbitrary-module carriers remain distinct", (4739, 4740, 4750)),
    ("solid-condensed-cylinder", "solidity and the profinite comparison identify continuous, solid, and condensed observable invariants with Z2[0]", (4742, 4743, 4744, 4745, 4747, 4751)),
    ("Lie-filtered-object-per-degree", "congruence Lie layers and the cylinder assemble degreewise without collapsing filtration", (4746, 4749, 4751)),
    ("zero-observable-Bockstein", "the coinduced observable Bockstein vanishes and cannot explain Hessian torsion", (4748, 4729, 4779, 4780)),
    ("two-place-Schottky", "one faithful integral F2 representation is real discrete and dense in an index-four 2-adic open subgroup", (4752, 4753, 4754, 4755, 4761)),
    ("Schottky-observers", "real length, two-adic discriminant depth, nonlinear character response, and Iwasawa measure structure share a carrier but not an observer", (4756, 4757, 4758, 4759)),
    ("perfectoid-source-port", "the open closure accepts a guarded perfectoid coefficient while comparison remains open", (4760, 4761)),
    ("uniform-ternary-filler", "polynomial-transpose surjectivity proves all ternary residuals fill outside characteristic two", (4762, 4763, 4764, 4765)),
    ("positive-split-completion", "signed span plus a strictly positive zero relation fills the full residual cone over Q and R", (4766, 4767, 4768, 4769, 4770, 4771)),
    ("typed-multi-input-reflection", "pairs, triples, and beam-selected quadruples expose guarded cross-lineage candidates", (4772, 4773, 4774, 4775)),
    ("native-reflection-adjudication", "native panels promote nine candidates, retain five, and reject four", (4776, 4777, 4778, 4779)),
    ("self-catalytic-negative-result", "reflection closes three parent targets and discovers that the needed modular Bockstein carrier must be noncoinduced", (4779, 4780, 4781)),
    ("independent-formal-prospective-hostile", "independent computation, Lean, commitments, and mutations agree on gains and stops", (4782, 4783, 4784, 4785, 4786)),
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
        previous = "Theory136GlobalRelationAtlas" if work == 4672 else f"Theory137Work{work - 1}"
        phase = STEP_NAMES[(work - 4672) // 5]
        guards = GUARDS + [f"Work {work} declared scope retained"]
        status = ("prospective-governance" if work <= 4675 else
                  "heuristic-search-nonproof" if 4772 <= work <= 4781 else
                  "independent-formal-prospective-or-negative-assurance" if work >= 4782 else
                  "native-source-bounded-partial-or-negative-scoped")
        result.append({"name": f"T137BuildWork{work}", "arity": 1,
                       "input_sorts": [previous], "output_sort": f"Theory137Work{work}",
                       "guards": guards, "guard": ", ".join(guards),
                       "lane": f"theory137-{phase}", "status": status,
                       "rank_effect": "adds one typed construction, obstruction, response, or assurance coordinate",
                       "residual": "valid only at the Work's documented scope",
                       "evidence": str(evidence[work].relative_to(ROOT)), "extra_evidence": [],
                       "work": work, "title": work_title(work)})
    assurance = str(evidence[4786].relative_to(ROOT))
    for name, inputs, output, missing in OPEN_RULES:
        guards = GUARDS + ["typed residual request only; external checker absent"]
        result.append({"name": f"T137Open{name}", "arity": len(inputs),
                       "input_sorts": list(inputs), "output_sort": output,
                       "guards": guards, "guard": ", ".join(guards),
                       "lane": "theory137-successor-frontier", "status": "open-candidate-no-filler",
                       "rank_effect": "retains an unresolved typed adapter",
                       "residual": missing, "evidence": assurance, "extra_evidence": [],
                       "work": 4786, "title": name})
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
        ("cross-packet-Chow", "FormalCrossPacketDetector", "NonzeroTargetHigherChowClass", "descent through global rational equivalence"),
        ("anti-regulator", "AntiInvariantKLMCurrent", "NonzeroRegulatorPairing", "evaluate a closed anti-sector pairing on a proved class"),
        ("third-order-incidence", "IncidenceOrderTwoJet", "AlgebraicHigherChowFamily", "third obstruction and algebraization"),
        ("branch-response", "RankSixBranchAndResponse", "GeometricIntertwiner", "action-compatible correspondence"),
        ("noncoinduced-Bockstein", "HessianTorsionAndModularTate", "NonzeroConnectingClass", "noncoinduced modular carrier"),
        ("perfectoid-tensor-descent", "SchottkyPerfectoidCoefficient", "PerfectoidCondensedComparison", "completed derived tensor and v-totalization theorem"),
        ("minimum-positive-support", "PositiveSplitFiber", "MinimumSupportSelector", "exact orbit-aware conic optimization"),
        ("geometric-padic-transfer", "OpenSchottkyClosure", "LocallyAnalyticTransfer", "operator construction and spectral bounds"),
        ("arbitrary-cylinder-coefficients", "CoinducedObservableCylinder", "GeneralContinuousModuleCylinder", "module-specific resolution"),
        ("observable-measure-duality", "ContinuousFunctions", "MeasureOrDistributionComparison", "topological duality and nuclearity hypotheses"),
        ("integral-positive-filler", "RationalPositiveFiller", "IntegralPositiveFiller", "integrality or saturation theorem"),
        ("characteristic-two-positive", "CharacteristicTwoResidual", "ModularPositiveReplacement", "ordered or hyperfield replacement"),
        ("differentiated-current-period", "MarkedFilteredJet", "DifferentiatedRegulatorComparison", "integrated cycle family and evaluated current"),
        ("arbitrary-cycle-pass", "SelectedFermatCycle", "ArbitraryRationalHodgeClass", "cycle-pass construction"),
        ("descent-global", "LocalSelectedComparison", "GlobalAlgebraicComparison", "descent and globalization"),
        ("classic-Hodge", "ArbitraryRationalHodgeClass", "ClassicHodgeConjecture", "universal quantifier"),
    )
    return [{"id": f"T137-OPEN-{index:02d}", "carrier": carrier, "observer": observer,
             "kernel": name, "zero_means": missing, "status": "open-frontier", "guards": GUARDS}
            for index, (name, carrier, observer, missing) in enumerate(values, 1)]


def sidecars():
    result = []
    files = (
        ("theory137-adapter-signatures.jsonl", "adapter-signature"),
        ("theory137-rule-schemas.jsonl", "rule-schema"),
        ("theory137-single-source-candidates.jsonl", "single-source-candidate"),
        ("theory137-strict-multi-candidates.jsonl", "strict-candidate"),
        ("theory137-relaxed-multi-candidates.jsonl", "relaxed-candidate"),
        ("theory137-reflection-adjudication.jsonl", "native-adjudication"),
        ("theory137-residual-route-ranking.jsonl", "residual-ranking"),
        ("theory137-heldout-results.jsonl", "heldout-validation"),
    )
    for filename, role in files:
        for index, row in enumerate(jsonl_rows(filename)):
            result.append({"id": f"ATLAS:T137:{role}:{index:04d}", "role": role,
                           "status": row.get("status", row.get("authority", "visible")),
                           "authority": row.get("authority", "heuristic-visibility-only"),
                           "payload": row})
    for index, (name, row) in enumerate(sorted(load("theory137-hostile-results.json").items())):
        result.append({"id": f"ATLAS:T137:hostile:{index:03d}", "role": "hostile falsifier",
                       "status": "passing-negative-control", "authority": row["authority"],
                       "payload": {"name": name, **row}})
    formal = load("evidence/Theory137-formal-core-v1.json")
    for index, name in enumerate(formal["formal_statements"]):
        result.append({"id": f"ATLAS:T137:lean:{index:03d}", "role": "formal statement",
                       "status": "Lean-warning-free", "authority": "formal-scoped",
                       "payload": {"name": name}})
    independent = load("theory137-independent-reconstruction.json")
    for index, (name, passed) in enumerate(sorted(independent["checks"].items())):
        result.append({"id": f"ATLAS:T137:independent:{index:03d}", "role": "independent reconstruction",
                       "status": "passing" if passed else "failed", "authority": "independent-finite",
                       "payload": {"name": name, "passed": passed}})
    for filename in sorted(ROOT.glob("theory137-*-panel.json")):
        result.append({"id": f"ATLAS:T137:panel:{filename.stem}", "role": "native laboratory panel",
                       "status": "stored-current-state", "authority": "native-or-source-bounded-as-labelled",
                       "payload": {"path": filename.name,
                                   "sha256": hashlib.sha256(filename.read_bytes()).hexdigest()}})
    return result


def additions():
    evidence = receipts(ATLAS_WORKS)
    step_by_work = {work: name for first, last, name in PHASES
                    for work in range(first, last + 1)}
    nodes = [{"id": "t137-theory", "rank": 32, "lineage": "Theory137",
              "status": "native-source-independent-formal-partial-negative-and-heuristic-scoped",
              "carrier": "cross-packet detectors, marked incidence jets, modular stars, completed cylinders, two-place Schottky geometry, positive fillers, and typed reflection"}]
    edges = [{"id": "t137-e-parent", "source": "t136-theory", "target": "t137-theory",
              "kind": "guarded-theory-refinement", "strength": "native-source-independent-formal-scoped",
              "lossy": False, "open_frontier": False, "reflects": True, "guards": GUARDS,
              "evidence": "evidence/Theory137-assurance-theorem-v1.json"}]
    routes = []
    for work in ATLAS_WORKS:
        receipt = str(evidence[work].relative_to(ROOT))
        nodes.append({"id": f"t137-work-{work}", "rank": 1,
                      "lineage": step_by_work[work], "status": "evidence-backed",
                      "carrier": work_title(work)})
        edges.append({"id": f"t137-e-work-{work}", "source": "t137-theory",
                      "target": f"t137-work-{work}", "kind": "evidence-ingestion",
                      "strength": "scoped receipt", "lossy": False,
                      "open_frontier": False, "reflects": False,
                      "guards": ["scope retained", "authority retained"], "evidence": receipt})
        routes.append({"id": f"T137-WORK-{work}", "role": "campaign receipt",
                       "status": "evidence-backed", "evidence": receipt, "works": [work],
                       "authority": "receipt-backed at declared scope"})
    cells = []
    for first, last, name in PHASES:
        available = [work for work in range(first, last + 1) if work in ATLAS_WORKS]
        if available:
            cells.append({"id": f"t137-h-phase-{name}",
                          "name": f"Theory137 {name} step coherence", "rank": 3,
                          "status": "proved-scoped",
                          "incidence": [f"t137-e-work-{work}" for work in available]})
    cells.extend({"id": f"t137-h-bridge-{index:02d}", "name": name, "rank": 4,
                  "status": "proved-source-independent-or-partial-as-labelled",
                  "description": description,
                  "incidence": [f"t137-e-work-{work}" for work in works]}
                 for index, (name, description, works) in enumerate(BRIDGES, 1))
    routes.extend(sidecars())
    return {"nodes": nodes, "edges": edges, "higher_cells": cells,
            "proof_routes": routes, "residual_signatures": residuals()}


def write_atlas(write=False):
    parent, new = reconstruct(ATLAS_PARENT), additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(value) for key, value in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory137-global-relation-atlas/v1",
        "work": 4788, "parent": ATLAS_PARENT,
        "grammar": "atlas-deltas/theory137/grammar-manifest.json",
        "global_counts": counts, "new_counts": {key: len(value) for key, value in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", []))
                            + [row["id"] for row in new["residual_signatures"]],
        "resolved_parent_frontiers": ["T136-OPEN-07", "T136-OPEN-08", "T136-OPEN-14"],
        "partially_resolved_parent_frontiers": ["T136-OPEN-01", "T136-OPEN-02", "T136-OPEN-03",
                                                 "T136-OPEN-13", "T136-OPEN-15", "T136-OPEN-16"],
        "aggregate_theorem": "formal Chow and anti-regulator detectors stop honestly; marked incidence reaches order two; parity relifts the free star residual; coinduced observables contract continuously and condensedly; one integral Schottky group bifurcates across places; ternary residuals fill positively outside characteristic two",
        "authority": "recursive typed atlas; heuristic similarity, partial adapters, negative separators, source bounds, and proof authority remain distinct",
    })
    target = dict(overlay)
    target.update({key: parent[key] + value for key, value in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start, path = len(parent[name]), ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + index,
                                 "payload": row}) + "\n" for index, row in enumerate(rows))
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
    works = list(range(4672, 4792))
    documents = []
    for work in works:
        path = ROOT / f"work-{work}.md"
        documents.append({"work": work, "work_file": path.name, "exists": path.exists(),
                          "header_exact": path.exists() and path.read_text().startswith(f"# Work {work} -- ")})
    prior = receipts(range(4672, prior_last + 1))
    return {"planned_range": [4672, 4791], "planned_count": len(works),
            "work_files": documents,
            "all_work_files": all(row["exists"] and row["header_exact"] for row in documents),
            "prior_receipt_range": [4672, prior_last], "prior_receipts": len(prior),
            "prior_all_passing": len(prior) == prior_last - 4672 + 1,
            "historical_replays": 0}


def run(work: int, write: bool = False):
    if work == 4787:
        parent, rows, manifest, path = write_grammar(write)
        grammar = reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent + rows
        evidence = receipts(GRAMMAR_WORKS)
        extras = {"parent3589": len(parent) == 3589,
                  "work_rules115": len(rows) - len(OPEN_RULES) == 115,
                  "open8": len(OPEN_RULES) == 8, "target3712": len(grammar) == 3712,
                  "reconstructs": grammar == parent + rows and digest_value(grammar) == manifest["target_digest"],
                  "parent_immutable": grammar[:len(parent)] == parent,
                  "all_receipts": set(evidence) == set(GRAMMAR_WORKS),
                  "all_pass": all(load(str(receipt.relative_to(ROOT)))["failures"] == 0
                                  for receipt in evidence.values())}
        body = {"document": DOCUMENTS[work], "grammar_manifest": str(path.relative_to(ROOT)),
                "grammar_counts": {"parent": len(parent), "delta": len(rows), "target": len(grammar)},
                "authority": "append-only grammar integration without historical replay"}
    elif work == 4788:
        parent, target, new, manifest, path = write_atlas(write)
        atlas = reconstruct(str(path.relative_to(ROOT))) if write else target
        edge_ids = {row["id"] for row in atlas["edges"]}
        target_counts = {key: len(atlas[key]) for key in new}
        sqlite = sqlite_counts(atlas)
        expected_sqlite = {"nodes": target_counts["nodes"], "edges": target_counts["edges"],
                           "higher_cells": target_counts["higher_cells"],
                           "routes": target_counts["proof_routes"],
                           "residual_signatures": target_counts["residual_signatures"]}
        parent_manifest = load(ATLAS_PARENT)
        extras = {"parent_counts_match_manifest": all(
                      len(parent[name]) == parent_manifest["collections"][name]["target_length"]
                      for name in new),
                  "new_counts_match": {key: len(value) for key, value in new.items()}
                                      == manifest["top_level_overlay"]["new_counts"],
                  "reconstructs": atlas == target and digest_value(atlas) == manifest["target_semantic_digest"],
                  "parent_immutable": all(atlas[key][:len(parent[key])] == parent[key] for key in new),
                  "incidence_resolves": all(edge in edge_ids for cell in new["higher_cells"]
                                             for edge in cell["incidence"]),
                  "SQLite_exact": sqlite == expected_sqlite,
                  "no_SQLite_file": not (ROOT / "atlas.sqlite").exists(),
                  "grammar3712": len(reconstruct_grammar("atlas-deltas/theory137/grammar-manifest.json")) == 3712}
        body = {"document": DOCUMENTS[work], "atlas_manifest": str(path.relative_to(ROOT)),
                "atlas_counts": target_counts,
                "atlas_new_counts": {key: len(value) for key, value in new.items()},
                "sidecar_routes": len(sidecars()), "SQLite_counts": sqlite,
                "authority": "append-only canonical atlas with disposable SQLite reconstruction"}
    elif work == 4789:
        typed, roadmap = flat("typed-complex.md"), flat("global-relation-complex-roadmap.md")
        extras = {"typed_status": "through Theory 137" in typed,
                  "typed_section": "## Theory 137 --" in typed,
                  "roadmap_status": "through Theory 137" in roadmap,
                  "roadmap_section": "## Theory 137 --" in roadmap,
                  "six_lanes": all(token in typed for token in
                                     ("cross-packet", "marked response", "half-star",
                                      "observable cylinder", "two-place", "positive ternary")),
                  "stops_retained": all(token in roadmap.lower() for token in
                                         ("target chow", "regulator pairing", "perfectoid", "classic hodge"))}
        body = {"document": DOCUMENTS[work],
                "updated": ["typed-complex.md", "global-relation-complex-roadmap.md"],
                "authority": "cumulative integration with explicit open gates"}
    elif work == 4790:
        synthesis = flat("theory-137.md")
        frontier = (ROOT / "theory137-successor-frontier.md").read_text()
        sections = re.findall(r"## Theorem 137\.[A-L]", synthesis)
        ranks = re.findall(r"^## \d+\. ", frontier, re.MULTILINE)
        inventory = campaign_inventory(4789)
        if write:
            (ROOT / "theory137-campaign-inventory.json").write_text(
                json.dumps(inventory, sort_keys=True, indent=2) + "\n")
        extras = {"twelve_theorems": len(sections) == 12,
                  "unique": len(sections) == len(set(sections)),
                  "six_lineages": all(token in synthesis.lower() for token in
                                        ("chow", "response", "tate", "cylinder", "schottky", "ternary")),
                  "stops": all(token in synthesis.lower() for token in
                                ("does not prove the classic hodge conjecture", "regulator remains open", "perfectoid")),
                  "frontier_twelve": len(ranks) == 12,
                  "planned120": inventory["planned_count"] == 120,
                  "all_documents": inventory["all_work_files"],
                  "prior118": inventory["prior_receipts"] == 118 and inventory["prior_all_passing"],
                  "no_replays": inventory["historical_replays"] == 0}
        body = {"document": DOCUMENTS[work], "synthesis": "theory-137.md",
                "successor_frontier": "theory137-successor-frontier.md",
                "inventory": "theory137-campaign-inventory.json",
                "authority": "twelve scoped grouped theorems and ranked residual frontier"}
    else:
        inventory = campaign_inventory(4790)
        independent = serial(independent_compute())
        formal = run_lean()
        hostiles, heldouts = hostile_results(), heldout_results()
        grammar = reconstruct_grammar("atlas-deltas/theory137/grammar-manifest.json")
        atlas = reconstruct("atlas-deltas/theory137/atlas/manifest.json")
        sqlite = sqlite_counts(atlas)
        expected_sqlite = {"nodes": len(atlas["nodes"]), "edges": len(atlas["edges"]),
                           "higher_cells": len(atlas["higher_cells"]),
                           "routes": len(atlas["proof_routes"]),
                           "residual_signatures": len(atlas["residual_signatures"])}
        capstone = {"inventory": inventory,
                    "independent": {"checks": independent["check_count"],
                                    "failures": independent["failures"]},
                    "Lean": {"returncode": formal.returncode,
                             "stdout": formal.stdout, "stderr": formal.stderr},
                    "hostiles": len(hostiles),
                    "hostiles_all_rejected": all(row["rejected"] for row in hostiles.values()),
                    "heldouts": len(heldouts),
                    "heldouts_all_hashes": all(row["mask_integrity"] for row in heldouts),
                    "grammar": len(grammar), "atlas_counts": expected_sqlite,
                    "SQLite_counts": sqlite, "classic_Hodge": False,
                    "target_Chow_nonzero": None, "regulator_nonzero": None,
                    "perfectoid_comparison": False, "historical_replays": 0}
        if write:
            (ROOT / "theory137-capstone.json").write_text(
                json.dumps(capstone, sort_keys=True, indent=2) + "\n")
        extras = {"prior119": inventory["prior_receipts"] == 119 and inventory["prior_all_passing"],
                  "planned120": inventory["planned_count"] == 120 and inventory["all_work_files"],
                  "independent": independent["failures"] == 0 and independent["check_count"] == 159,
                  "Lean": formal.returncode == 0 and not formal.stdout and not formal.stderr,
                  "hostile24": len(hostiles) == 24 and capstone["hostiles_all_rejected"],
                  "heldout96": len(heldouts) == 96 and capstone["heldouts_all_hashes"],
                  "grammar3712": len(grammar) == 3712,
                  "atlas_SQLite": sqlite == expected_sqlite,
                  "no_replays": capstone["historical_replays"] == 0,
                  "scope_open": (not capstone["classic_Hodge"]
                                 and capstone["target_Chow_nonzero"] is None
                                 and capstone["regulator_nonzero"] is None
                                 and not capstone["perfectoid_comparison"])}
        body = {"document": DOCUMENTS[work], "capstone": "theory137-capstone.json",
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
