#!/usr/bin/env python3
"""Append-only grammar and global-atlas integration, Works 7856--7857.

Theory 156 deliberately publishes more than its shortest theorem path.  The
delta contains every Work receipt, the established result adapters, every
registered feedback rule, all proof-compression macros, the three temporary
meta-grammar candidates, the hostile separators, and the still-open ports.
Search therefore receives the campaign's information without receiving any
authority to promote it.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
import re

from atlas_delta_adapter import canonical, digest_file, digest_value
from atlas_search_driver_v3 import AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory156_common import ROOT, emit, materialize, phase_common, sha256


ENTRIES = {
    7856: (
        "theory156-grammar-delta.md",
        "Theory 156 grammar delta",
        "The append-only grammar records all 187 preceding campaign Works, forty-eight curated native results, eighteen guarded recursive routes, eighteen lossless macro views, three temporary candidates, fifty-four hostile separators, and twelve open successor ports. Search remains proposal-only.",
    ),
    7857: (
        "theory156-atlas-integration.md",
        "Theory 156 global-atlas integration",
        "The categorical obstruction, resolved finite nearby charts, compact/log metric separator, exact Fano-quiver laboratories, stable-tree Work2 history complex, bounded feedback loop, and same-graph tree--cotree unification are appended to the global relation atlas with their paths, guards, residuals, and negatives intact.",
    ),
}
SLUGS = {7856: "Theory156-grammar-delta", 7857: "Theory156-atlas-integration"}
PARENT_GRAMMAR = "atlas-deltas/theory155/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory155/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory156"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
GRAMMAR_PANEL = ROOT / "theory156-grammar-integration-panel.json"
ATLAS_PANEL = ROOT / "theory156-atlas-integration-panel.json"
PHASES = (
    ("governance", 7669, 7678),
    ("categorical", 7679, 7698),
    ("multinearby", 7699, 7718),
    ("metric", 7719, 7736),
    ("Fano", 7737, 7774),
    ("Work2", 7775, 7798),
    ("feedback", 7799, 7834),
    ("interactions", 7835, 7852),
    ("assurance", 7853, 7855),
)

GUARDS = [
    "fourteen-axis fibre retained",
    "authority and quantifier hard",
    "coefficient and characteristic retained",
    "receiver and variance retained",
    "completion and metric retained",
    "branch orientation and stratum retained",
    "same-graph comparisons only",
    "source archive digest pinned",
    "candidate cannot edit grammar",
    "candidate cannot edit atlas",
    "external checker alone promotes",
    "all proof paths and residuals retained",
    "native Work2 frontier remains distinct",
    "no historical replay",
]


def F(**updates):
    base = {
        "carrier": "typed-complex",
        "coefficient": "integral-lattice",
        "degree": "mixed",
        "branch": "retained",
        "orientation": "retained",
        "locality": "local-chart",
        "authority": "native-scoped",
        "quantifier": "finite",
        "scale": "mesoscopic-complex",
        "receiver": "relation",
        "stratum": "generic",
        "level": "finite",
        "variance": "covariant",
        "metric": "none",
    }
    return {**base, **updates}


# name, lane, work, status, carrier, features, fibre overrides
RESULTS = (
    ("AffineCollisionQuotient", "categorical", 7682, "native-exact", "six-dimensional crossed product to collision quotient", ("affine", "collision", "translation-kernel"), F(carrier="algebra-quotient", coefficient="F2", receiver="collision-algebra", level="affine-Iwahori")),
    ("TranslationKernel", "categorical", 7686, "native-exact", "four-dimensional translation-sensitive kernel", ("translation", "kernel", "central-square"), F(carrier="ideal", coefficient="F2", receiver="categorical-residual", level="affine-Iwahori")),
    ("ReflectionChoiceSeparator", "categorical", 7690, "native-negative", "two inequivalent reflection restrictions", ("section", "reflection", "variance"), F(carrier="categorical-separator", coefficient="F2", receiver="strong-monoidal-horn", level="affine-Iwahori")),
    ("CoinvariantTensorObstruction", "categorical", 7692, "native-negative", "coinvariants fail strong monoidality by dimension", ("coinvariant", "tensor", "dimension"), F(carrier="categorical-obstruction", coefficient="F2", receiver="strong-monoidal-horn")),
    ("CollisionHalfBraiding", "categorical", 7695, "native-exact", "regular collision object with flip half-braiding", ("center", "half-braiding", "hexagon"), F(carrier="Rep-F2-C2", coefficient="F2", receiver="categorical-center", level="collision")),
    ("CategoricalObstructionTheorem", "categorical", 7698, "scoped-theorem", "target center exists while source comparison remains obstructed", ("quotient", "variance", "half-braiding"), F(carrier="typed-separator", coefficient="F2", receiver="strong-monoidal-horn")),

    ("OverlapCommutator", "multinearby", 7699, "native-exact", "rank-two overlapping-meridian commutator", ("A2", "commutator", "curvature"), F(carrier="monodromy-module", coefficient="Q", receiver="nearby-Koszul", stratum="triple-collision")),
    ("NaiveKoszulCurvature", "multinearby", 7700, "native-negative", "nonzero square of naive overlap totalization", ("Koszul", "curvature", "noncommuting"), F(carrier="curved-complex", coefficient="Q", receiver="nearby-Koszul", stratum="triple-collision")),
    ("ExceptionalStrictCharts", "multinearby", 7706, "native-exact", "blow-up strict charts with central exceptional meridian", ("blowup", "full-twist", "strict-transform"), F(carrier="wonderful-local-chart", coefficient="Q", receiver="finite-nearby", stratum="exceptional-divisor")),
    ("ResponseJetKoszul", "multinearby", 7712, "native-exact", "dual-number Hecke response changes chart homology", ("Hecke", "response-jet", "Koszul"), F(carrier="filtered-Koszul-complex", coefficient="Q[epsilon]/epsilon2", receiver="finite-nearby", stratum="exceptional-divisor")),
    ("CharacteristicThreeSeam", "multinearby", 7714, "native-separator", "central response vanishes modulo three", ("characteristic-three", "response", "seam"), F(carrier="coefficient-seam", coefficient="F3", receiver="response-jet")),
    ("ResolvedOverlapTheorem", "multinearby", 7718, "scoped-theorem", "finite resolved charts localize the overlap obstruction", ("nearby", "exceptional", "relative-adapter"), F(carrier="relative-nearby-adapter", coefficient="mixed", receiver="finite-nearby", stratum="wonderful-boundary")),

    ("SoftmaxHessianLaplacian", "metric", 7720, "native-exact", "softmax Hessian equals a complete-graph Laplacian", ("softmax", "Hessian", "Laplacian"), F(carrier="moment-Hessian", coefficient="R", receiver="metric-Laplacian", metric="toric-Fubini-Study")),
    ("HessianTreeCofactor", "metric", 7722, "native-exact", "Hessian cofactors equal weighted spanning-tree sums", ("cofactor", "matrix-tree", "volume"), F(carrier="determinant-line", coefficient="R", receiver="tree-polynomial", metric="toric-Fubini-Study")),
    ("CompactLogMetricFold", "metric", 7728, "native-exact-separator", "finite compact cap versus infinite logarithmic cylinder", ("finite-cap", "infinite-cylinder", "relative-fold"), F(carrier="relative-metric-fold", coefficient="R", receiver="metric-boundary", stratum="collision-boundary", metric="paired-completions")),
    ("WindingIncidenceLaw", "metric", 7733, "native-exact", "full-twist weight is pair-incidence residue", ("winding", "pair-incidence", "affine-weight"), F(carrier="group-character", coefficient="Z", receiver="affine-weight", stratum="configuration", metric="dlog")),
    ("CompactMetricTransport", "metric", 7736, "scoped-theorem", "metric, tree, completion, and winding packet", ("moment", "tree", "completion", "winding"), F(carrier="metric-totalizer", coefficient="R", receiver="lossless-packet", metric="mixed")),

    ("FanoSourcePin", "Fano", 7737, "source-pinned", "arXiv 2609.13599v1 source archive", ("Fano", "quiver", "source-digest"), F(carrier="source-witness", coefficient="Q", receiver="bibliographic-source", level="toric-GIT")),
    ("FanoDisplaySeparators", "Fano", 7740, "source-negative", "two apparent formula/prose inconsistencies", ("MacMahon", "q1", "erratum-candidate"), F(carrier="source-separator", coefficient="Z", receiver="formula-check", level="toric-GIT")),
    ("StableTreePointClass", "Fano", 7750, "native-exact", "stable spanning-tree complement point class", ("stable-tree", "Chow", "factorization"), F(carrier="quiver-Chow", coefficient="Q", receiver="point-class", stratum="stable-locus", level="toric-GIT")),
    ("SparseChowReducer", "Fano", 7753, "native-executable", "sparse exact rational quotient reducer", ("Stanley-Reisner", "tautological-ideal", "normal-form"), F(carrier="quotient-ring-reducer", coefficient="Q", receiver="Chow-ring", level="toric-GIT")),
    ("FanoDegreeFixtures", "Fano", 7759, "native-exact-finite", "exact K(2,q)^m anticanonical degree fixtures", ("degree", "integration", "K2q"), F(carrier="top-Chow-integration", coefficient="Q", receiver="degree", quantifier="finite-fixtures", level="toric-GIT")),
    ("CentralMacMahonCensus", "Fano", 7761, "native-exact-finite", "central MacMahon degrees through q=13", ("MacMahon", "central-binomial", "degree"), F(carrier="enumerative-sequence", coefficient="Z", receiver="degree", quantifier="q<=13")),
    ("CoveringWeylVandermonde", "Fano", 7764, "native-source-scoped", "rank-one covering-quiver anti-invariant channel", ("covering-quiver", "Weyl", "Vandermonde"), F(carrier="Weyl-antiinvariant", coefficient="Q", receiver="nontoric-degree", level="non-toric-GIT")),
    ("ToricSRETPAdapter", "Fano", 7771, "native-exact", "toric Stanley-Reisner support and ETP adapter", ("toric", "SR", "ETP"), F(carrier="support-complex", coefficient="Q", receiver="ETP-factorization", level="toric-GIT")),
    ("ObjectDimensionChowFold", "Fano", 7773, "native-exact", "ranked Chow computation with history fibre", ("object-per-dimension", "Chow", "fold"), F(carrier="relative-fold", coefficient="Q", receiver="lossless-packet", level="toric-GIT")),
    ("FanoQuiverBridgeTheorem", "Fano", 7774, "scoped-theorem", "Fano degree, cover, factorization, and fold bridge", ("quiver", "degree", "cover", "fold"), F(carrier="typed-continent", coefficient="Q", receiver="relation", level="mixed-GIT")),

    ("StableTreeSignWords", "Work2", 7775, "native-exact", "stable trees as balanced sign words with one zero", ("stable-tree", "sign-word", "bijection"), F(carrier="finite-orbit", coefficient="Z", receiver="exchange-history", stratum="stable-tree-orbit")),
    ("MultipermutohedralExchange", "Work2", 7781, "native-exact", "zero-swap graph as multipermutohedral one-skeleton", ("zero-swap", "Coxeter", "multipermutohedron"), F(carrier="exchange-complex", coefficient="F2", receiver="history-coherence", stratum="stable-tree-orbit")),
    ("TriangleHexagonClosure", "Work2", 7791, "native-exact-finite", "triangle and hexagon faces kill exchange H1", ("triangle", "hexagon", "H1"), F(carrier="exchange-2-complex", coefficient="F2", receiver="cellular-homology", stratum="stable-tree-orbit", quantifier="q-in-3-5-7")),
    ("ExchangeH2Residual", "Work2", 7792, "native-exact-finite", "unfilled higher exchange histories", ("H2", "three-cell", "residual"), F(carrier="homology-residual", coefficient="F2", receiver="history-coherence", stratum="stable-tree-orbit", quantifier="q-in-3-5-7")),
    ("TreeHistoryFold", "Work2", 7795, "native-exact", "point-class base with exchange-history fibre", ("tree", "history", "relative-fold"), F(carrier="relative-fold", coefficient="mixed", receiver="lossless-packet", stratum="stable-tree-orbit")),
    ("NativeWork2Firewall", "Work2", 7797, "native-negative", "stable-tree laboratory does not solve Work2-50 residual", ("Work2-50", "firewall", "open"), F(carrier="lineage-separator", coefficient="mixed", receiver="native-Work2", authority="open")),
    ("StableTreeWork2Theorem", "Work2", 7798, "scoped-theorem", "finite exact exchange history complex", ("stable-tree", "multipermutohedron", "homology"), F(carrier="typed-continent", coefficient="F2", receiver="history-coherence", stratum="stable-tree-orbit")),

    ("RecursiveFeedbackFixedPoint", "feedback", 7804, "native-executable", "bounded guarded recursive saturation", ("V3", "fixed-point", "proof-forest"), F(carrier="search-engine", receiver="proposal", authority="heuristic-only")),
    ("OneLayerMetaGrammar", "feedback", 7807, "native-executable", "one frozen meta layer per feedback round", ("meta-grammar", "template", "firewall"), F(carrier="meta-search", receiver="proposal", authority="heuristic-only")),
    ("FeedbackSelfCatalysis", "feedback", 7811, "measured-candidate-only", "three successive candidate layers before plateau", ("feedback", "self-catalysis", "plateau"), F(carrier="candidate-trace", receiver="interaction-request", authority="heuristic-only")),
    ("BlindHoldoutDeck", "feedback", 7824, "native-executable", "five masked retrieval holdouts", ("blind", "holdout", "retrieval"), F(carrier="search-evaluation", receiver="proposal", authority="evaluation-only")),
    ("FeedbackAblationDeck", "feedback", 7828, "native-executable", "four causal seed ablations and hostile control", ("ablation", "negative-control", "causality"), F(carrier="search-evaluation", receiver="proposal", authority="evaluation-only")),
    ("FeedbackAuthorityFirewall", "feedback", 7831, "native-exact-policy", "zero promotion and external adjudication", ("authority", "candidate", "external-checker"), F(carrier="authority-firewall", receiver="proposal", authority="policy")),
    ("FeedbackLoopTheorem", "feedback", 7834, "scoped-theorem", "deterministic bounded multi-hop feedback with retained proofs", ("recursive", "meta-grammar", "overlay"), F(carrier="search-engine", receiver="proposal", authority="candidate-only")),

    ("KirchhoffTreeCotree", "interactions", 7836, "native-exact", "same-graph tree/cotree reciprocal polynomials", ("Kirchhoff", "tree", "cotree"), F(carrier="graph-polynomial", coefficient="Q", receiver="factorization")),
    ("StableCentralCatalan", "interactions", 7840, "native-exact", "stable K(2,2n+1) trees as central coefficient", ("stable", "Catalan", "central-coefficient"), F(carrier="enumerative-fold", coefficient="Z", receiver="associahedral-shadow")),
    ("StableChowOrbitFold", "interactions", 7843, "native-exact", "stable cotree orbit folds to count times point class", ("cotree", "Chow", "orbit-fold"), F(carrier="Chow-fold", coefficient="Q", receiver="point-class", level="toric-GIT")),
    ("SameGraphMetricFactorization", "interactions", 7844, "native-exact-guarded", "metric determinant and factorization duality on one graph", ("Laplacian", "cotree", "same-graph"), F(carrier="typed-adapter", coefficient="Q", receiver="metric-factorization", metric="weighted-graph")),
    ("WeylStableAntiinvariant", "interactions", 7845, "native-exact", "symmetric stable fold times Delta is anti-invariant", ("Weyl", "stable-tree", "Vandermonde"), F(carrier="Weyl-antiinvariant", coefficient="Q", receiver="covering-degree")),
    ("Work2TreeTotalizer", "interactions", 7847, "native-exact", "Chow/metric base and full exchange-history fibre", ("object-per-dimension", "Work2", "tree-history"), F(carrier="relative-fold", coefficient="mixed", receiver="lossless-packet")),
    ("TreeMetricUnification", "interactions", 7852, "scoped-theorem", "tree, cotree, Chow, metric, Weyl, and history unification", ("tree", "metric", "factorization", "fold"), F(carrier="typed-continent", coefficient="mixed", receiver="relation", metric="weighted-graph")),
)

OPEN = (
    ("DiagrammaticCollisionFunctor", ("AffineCollisionQuotient", "CollisionHalfBraiding"), "StrongAffineCollisionComparison", "no translation-sensitive diagrammatic monoidal functor"),
    ("CategoricalHalfBraiding", ("CoinvariantTensorObstruction", "CollisionHalfBraiding"), "SourceHalfBraidingComparison", "target half-braiding has no source comparison"),
    ("DerivedMultiNearby", ("ResolvedOverlapTheorem", "ResponseJetKoszul"), "SheafDerivedMultiNearbyComparison", "finite matrices do not construct the derived sheaf functor"),
    ("MixedNearbyFiltration", ("CharacteristicThreeSeam", "ResponseJetKoszul"), "IntegralFilteredNearby", "coefficient seams lack an integral filtered lift"),
    ("CompactWallMetric", ("CompactLogMetricFold", "WeylStableAntiinvariant"), "CompactLogWallTransport", "finite cap and infinite cylinder lack a transport theorem"),
    ("GuardedWindingExtension", ("WindingIncidenceLaw", "SameGraphMetricFactorization"), "GeneralCoefficientWinding", "normalization and non-unit residues remain"),
    ("IntegralCoveringChow", ("CoveringWeylVandermonde", "StableChowOrbitFold"), "IntegralCoveringChowComparison", "rational anti-invariants do not supply integral Chow"),
    ("Work2ExchangeThreeCells", ("TriangleHexagonClosure", "ExchangeH2Residual"), "HigherExchangeFillers", "H2 requires native three-cell semantics"),
    ("NativeWork2CompositeTail", ("NativeWork2Firewall", "Work2TreeTotalizer"), "Work2CompositeTail", "the native Work2-50 composite residual remains open"),
    ("ClassicHodgeCycle", ("FanoDegreeFixtures", "CompactMetricTransport"), "AlgebraicCycleConstruction", "no arbitrary rational Hodge class to algebraic cycle pass"),
    ("CategoricalKahler58", ("CategoricalObstructionTheorem", "CompactMetricTransport"), "AllHilbertDaggerComparison", "Conjecture 5.8 remains open"),
    ("HigherRankDiscreteLie", ("WindingIncidenceLaw", "MultipermutohedralExchange"), "HigherRankLatticeRigidity", "finite braid/Weyl laboratories do not prove rigidity"),
)


def phase(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def title(work):
    line = (ROOT / f"work-{work}.md").read_text().splitlines()[0]
    return re.sub(r"^# Work \d+ -- ", "", line)


def receipts(last=7855):
    out = {}
    for work in range(7669, last + 1):
        text = (ROOT / f"work-{work}.md").read_text()
        match = re.search(r"\((evidence/[^)]+\.json)\)", text)
        if not match:
            raise ValueError(f"missing receipt {work}")
        row = json.loads((ROOT / match.group(1)).read_text())
        if row.get("work") != work or row.get("failures") != 0:
            raise ValueError(f"invalid receipt {work}")
        out[work] = match.group(1)
    return out


def feedback():
    return json.loads((ROOT / "theory156-feedback-panel.json").read_text())


def assurance():
    return json.loads((ROOT / "theory156-assurance-panel.json").read_text())


def grammar_rows():
    evidence, fb, hostile = receipts(), feedback(), assurance()["hostile_controls"]
    rows = []
    for work in range(7669, 7856):
        rows.append({
            "name": f"T156RecordWork{work}", "arity": 1,
            "input_sorts": ["Theory155GlobalRelationAtlas" if work == 7669 else f"Theory156Work{work-1}"],
            "output_sort": f"Theory156Work{work}", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory156-{phase(work)}",
            "status": "receipt-backed-construction", "semantic_executable": False,
            "rank_effect": "records one scoped Work", "residual": "receipt is not proof",
            "evidence": evidence[work], "extra_evidence": [], "work": work, "title": title(work),
        })
    for name, lane, work, status, carrier, features, _fibre in RESULTS:
        rows.append({
            "name": f"T156{name}", "arity": len(features), "input_sorts": list(features),
            "output_sort": name, "guards": GUARDS, "guard": ", ".join(GUARDS),
            "lane": f"theory156-{lane}", "status": status,
            "semantic_executable": "exact" in status or "executable" in status,
            "rank_effect": "scoped result adapter, theorem, or separator", "residual": carrier,
            "evidence": evidence[work], "extra_evidence": [], "work": work,
        })
    for rule in fb["rules"]:
        rows.append({
            "name": f"T156Feedback{rule['id']}", "arity": len(rule["premises"]),
            "input_sorts": rule["premises"], "output_sort": rule["conclusion"],
            "guards": GUARDS, "guard": rule["guard"], "lane": "theory156-feedback-route",
            "status": "registered-candidate-rule", "semantic_executable": True,
            "rank_effect": "retained guarded derivation", "residual": rule["residual"],
            "evidence": evidence[7834], "extra_evidence": [], "work": 7834,
        })
    for macro in fb["loop"]["macros"]:
        rows.append({
            "name": f"T156Macro{macro['id'].replace('-', '')}", "arity": len(macro["premises"]),
            "input_sorts": macro["premises"], "output_sort": macro["conclusion"],
            "guards": GUARDS, "guard": macro["guard"], "lane": "theory156-proof-compression",
            "status": "proof-compression-view-only", "semantic_executable": False,
            "rank_effect": "lossless route view", "residual": "; ".join(macro["residuals"]),
            "source_rules": macro["source_rules"], "evidence": evidence[7834],
            "extra_evidence": [], "work": 7834,
        })
    for candidate in fb["loop"]["candidates"]:
        rows.append({
            "name": f"T156Candidate{candidate['semantic_key'][:16]}",
            "arity": len(candidate["premises"]), "input_sorts": candidate["premises"],
            "output_sort": candidate["conclusion"], "guards": GUARDS,
            "guard": candidate["guard"], "lane": "theory156-temporary-candidate",
            "status": "temporary-candidate-only", "semantic_executable": False,
            "rank_effect": "visibility only", "residual": candidate["residual"],
            "evidence": evidence[7834], "extra_evidence": [], "work": 7834,
        })
    for i, (name, value) in enumerate(sorted(hostile.items())):
        if not value:
            raise ValueError(f"failed hostile control: {name}")
        rows.append({
            "name": f"T156Negative{i:02d}{re.sub('[^A-Za-z0-9]', '', name)}", "arity": 1,
            "input_sorts": [name], "output_sort": "RejectedCast", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": "theory156-negative", "status": "rejected",
            "semantic_executable": False, "rank_effect": "catalytic separator",
            "residual": name, "evidence": evidence[7854], "extra_evidence": [], "work": 7854,
        })
    for name, inputs, output, missing in OPEN:
        rows.append({
            "name": f"T156Open{name}", "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "guards": GUARDS, "guard": ", ".join(GUARDS),
            "lane": "theory156-open", "status": "open", "semantic_executable": False,
            "rank_effect": "successor port", "residual": missing,
            "evidence": evidence[7855], "extra_evidence": [], "work": 7855,
        })
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for i, row in enumerate(rows):
        row["id"] = f"P{len(parent) + i + 1}"
    target = parent + rows
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent) + i, "payload": row}) + "\n"
                  for i, row in enumerate(rows))
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR),
        "parent_length": len(parent), "parent_target_digest": digest_value(parent),
        "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
        "delta_length": len(rows), "target_length": len(target),
        "target_digest": digest_value(target),
    }
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, manifest_path


def additions():
    evidence, fb, hostile = receipts(), feedback(), assurance()["hostile_controls"]
    out = {x: [] for x in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[x] for x in out)
    nodes.append({
        "id": "t156-theory", "name": "Theory 156 categorical nearby metric Fano tree feedback continent",
        "rank": 56, "lineage": "theory156", "status": "scoped-synthesis",
        "carrier": "categorical obstruction, multi-nearby, compact metric, Fano quiver, Work2 trees, feedback",
        "fiber": F(carrier="typed-continent", receiver="lossless-packet", scale="multiscale"),
    })
    edges.append({
        "id": "t156-e-parent", "source": "t155-theory", "target": "t156-theory",
        "kind": "guarded-continent-extension", "strength": "native-source-scoped",
        "lossy": False, "open_frontier": False, "reflects": True,
        "guards": GUARDS, "evidence": evidence[7855],
    })
    for work in range(7669, 7856):
        nodes.append({
            "id": f"t156-work-{work}", "name": title(work), "rank": 1,
            "lineage": f"theory156-{phase(work)}", "status": "evidence-backed",
            "carrier": title(work), "fiber": F(authority="evidence-backed"),
        })
        edges.append({
            "id": f"t156-e-work-{work}", "source": "t156-theory", "target": f"t156-work-{work}",
            "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
            "open_frontier": False, "reflects": False, "guards": GUARDS, "evidence": evidence[work],
        })
    ids = {}
    for i, (name, lane, work, status, carrier, features, fibre) in enumerate(RESULTS):
        rid = f"t156-result-{i:02d}"
        ids[name] = rid
        nodes.append({
            "id": rid, "name": name, "rank": len(features), "lineage": f"theory156-{lane}",
            "status": status, "carrier": carrier, "features": list(features), "fiber": fibre,
        })
        edges.append({
            "id": f"t156-e-result-{i:02d}", "source": "t156-theory", "target": rid,
            "kind": "result-adapter-theorem-or-separator", "strength": status,
            "lossy": "negative" in status or "separator" in status,
            "open_frontier": False, "reflects": True, "guards": GUARDS,
            "evidence": evidence[work],
        })
    # The sixteen feedback seeds are now durable native records.  They keep the
    # exact identifiers used in the experiment, so its traces remain directly
    # queryable after the temporary overlay disappears.
    for seed in fb["seed_overlay"]:
        row = dict(seed)
        row.pop("collection", None)
        row["status"] = "committed-native-seed"
        nodes.append(row)
        edges.append({
            "id": f"t156-e-seed-{row['id'][5:]}", "source": "t156-theory", "target": row["id"],
            "kind": "feedback-seed-publication", "strength": "native-panel-backed",
            "lossy": False, "open_frontier": False, "reflects": True,
            "guards": GUARDS, "evidence": evidence[7834],
        })
    for candidate in fb["loop"]["candidates"]:
        nodes.append({
            "id": candidate["id"], "name": candidate["name"], "rank": len(candidate["premises"]),
            "lineage": "theory156-feedback", "status": "candidate-only-published-as-trace",
            "carrier": "temporary-candidate", "features": candidate["features"],
            "fiber": candidate["fiber"], "semantic_key": candidate["semantic_key"],
        })
        edges.append({
            "id": f"t156-e-candidate-{candidate['round']}", "source": "t156-theory",
            "target": candidate["id"], "kind": "candidate-trace-publication",
            "strength": "heuristic-only", "lossy": True, "open_frontier": True,
            "reflects": False, "guards": [candidate["guard"]], "evidence": evidence[7834],
        })
        residuals.append({
            "id": f"T156-CANDIDATE-RESIDUAL-{candidate['round']}", "carrier": candidate["name"],
            "observer": candidate["conclusion"], "kernel": candidate["semantic_key"],
            "zero_means": candidate["residual"], "status": "candidate-only",
            "guards": GUARDS, "fiber": F(carrier="residual-signature", receiver="proposal", authority="heuristic-only"),
        })
    cross = (
        ("quotient-kernel", "AffineCollisionQuotient", "TranslationKernel", "kernel-fibre", True),
        ("kernel-choice", "TranslationKernel", "ReflectionChoiceSeparator", "section-obstruction", True),
        ("choice-tensor", "ReflectionChoiceSeparator", "CoinvariantTensorObstruction", "strongness-obstruction", True),
        ("target-center", "CollisionHalfBraiding", "CategoricalObstructionTheorem", "target/source-separator", True),
        ("overlap-curvature", "OverlapCommutator", "NaiveKoszulCurvature", "Koszul-square", True),
        ("curvature-resolve", "NaiveKoszulCurvature", "ExceptionalStrictCharts", "wonderful-blowup", False),
        ("resolve-response", "ExceptionalStrictCharts", "ResponseJetKoszul", "filtered-response", False),
        ("response-char3", "ResponseJetKoszul", "CharacteristicThreeSeam", "coefficient-change", True),
        ("metric-tree", "SoftmaxHessianLaplacian", "HessianTreeCofactor", "matrix-tree", False),
        ("metric-fold", "HessianTreeCofactor", "CompactLogMetricFold", "relative-completion", True),
        ("fold-winding", "CompactLogMetricFold", "WindingIncidenceLaw", "boundary-character", True),
        ("tree-Chow", "StableTreePointClass", "StableChowOrbitFold", "orbit-sum", False),
        ("Chow-reducer", "SparseChowReducer", "FanoDegreeFixtures", "top-integration", False),
        ("degree-MacMahon", "FanoDegreeFixtures", "CentralMacMahonCensus", "enumerative-check", False),
        ("cover-Weyl", "CoveringWeylVandermonde", "WeylStableAntiinvariant", "antiinvariant-lift", False),
        ("SR-ETP", "ToricSRETPAdapter", "ObjectDimensionChowFold", "support-fold", False),
        ("tree-exchange", "StableTreeSignWords", "MultipermutohedralExchange", "zero-swap", False),
        ("exchange-H1", "MultipermutohedralExchange", "TriangleHexagonClosure", "polygon-fill", False),
        ("H1-H2", "TriangleHexagonClosure", "ExchangeH2Residual", "relative-homology", True),
        ("history-fold", "TreeHistoryFold", "Work2TreeTotalizer", "lossless-totalizer", False),
        ("tree-cotree", "KirchhoffTreeCotree", "SameGraphMetricFactorization", "reciprocity", False),
        ("Catalan-Weyl", "StableCentralCatalan", "WeylStableAntiinvariant", "symmetric-antiinvariant", False),
        ("total-unify", "Work2TreeTotalizer", "TreeMetricUnification", "scoped-synthesis", False),
    )
    for name, source, target, kind, lossy in cross:
        edges.append({
            "id": f"t156-x-{name}", "source": ids[source], "target": ids[target],
            "kind": kind, "strength": "native-source-scoped", "lossy": lossy,
            "open_frontier": lossy, "reflects": True, "guards": GUARDS,
            "evidence": "theory156-interactions-panel.json" if source in {
                "KirchhoffTreeCotree", "StableCentralCatalan", "StableChowOrbitFold",
                "SameGraphMetricFactorization", "WeylStableAntiinvariant", "Work2TreeTotalizer",
            } or target in {"TreeMetricUnification", "SameGraphMetricFactorization", "WeylStableAntiinvariant", "Work2TreeTotalizer"}
            else evidence[next(x[2] for x in RESULTS if x[0] == target)],
        })
    for name, first, last in PHASES:
        cells.append({
            "id": f"t156-h-phase-{name}", "name": f"Theory156 {name} phase coherence",
            "rank": 3, "status": "proved-scoped",
            "incidence": [f"t156-e-work-{w}" for w in range(first, last + 1)],
            "fiber": F(carrier="higher-receipt-cell", receiver="coherence"),
        })
    cells.extend((
        {"id": "t156-h-categorical", "name": "translation-sensitive categorical obstruction horn", "rank": 4, "status": "open-one-face", "incidence": ["t156-x-quotient-kernel", "t156-x-kernel-choice", "t156-x-choice-tensor", "t156-x-target-center"], "fiber": F(carrier="higher-coherence", coefficient="F2", receiver="strong-monoidal-horn")},
        {"id": "t156-h-nearby", "name": "resolved multi-nearby chart cell", "rank": 4, "status": "finite-chart-only", "incidence": ["t156-x-overlap-curvature", "t156-x-curvature-resolve", "t156-x-resolve-response", "t156-x-response-char3"], "fiber": F(carrier="higher-coherence", coefficient="mixed", receiver="finite-nearby", stratum="wonderful-boundary")},
        {"id": "t156-h-metric", "name": "compact logarithmic metric tree cell", "rank": 4, "status": "native-scoped", "incidence": ["t156-x-metric-tree", "t156-x-metric-fold", "t156-x-fold-winding"], "fiber": F(carrier="relative-fold", coefficient="R", receiver="metric-boundary", metric="mixed")},
        {"id": "t156-h-Fano", "name": "Fano quiver degree and cover cell", "rank": 5, "status": "native-source-scoped", "incidence": ["t156-x-tree-Chow", "t156-x-Chow-reducer", "t156-x-degree-MacMahon", "t156-x-cover-Weyl", "t156-x-SR-ETP"], "fiber": F(carrier="higher-coherence", coefficient="Q", receiver="degree", level="mixed-GIT")},
        {"id": "t156-h-Work2", "name": "stable-tree exchange history cell", "rank": 4, "status": "finite-exact", "incidence": ["t156-x-tree-exchange", "t156-x-exchange-H1", "t156-x-H1-H2", "t156-x-history-fold"], "fiber": F(carrier="exchange-complex", coefficient="F2", receiver="history-coherence")},
        {"id": "t156-h-feedback", "name": "bounded orchestrated feedback cell", "rank": 4, "status": "candidate-only", "incidence": [f"t156-e-candidate-{i}" for i in range(3)], "fiber": F(carrier="search-cell", receiver="proposal", authority="heuristic-only")},
        {"id": "t156-h-unification", "name": "same-graph tree metric factorization fold", "rank": 6, "status": "scoped-theorem", "incidence": ["t156-x-tree-cotree", "t156-x-Catalan-Weyl", "t156-x-total-unify"], "fiber": F(carrier="typed-fibre", receiver="lossless-packet", metric="weighted-graph")},
    ))
    routes.extend({
        "id": f"T156-WORK-{work}", "role": "campaign receipt", "status": "evidence-backed",
        "evidence": evidence[work], "route": [f"Theory156Work{work}"], "authority": "declared scope",
    } for work in range(7669, 7856))
    for name, _lane, work, status, _carrier, features, _fibre in RESULTS:
        routes.append({
            "id": f"T156-RESULT-{name}", "role": "result adapter theorem or separator",
            "status": status, "evidence": evidence[work], "route": [*features, name], "authority": status,
        })
    for rule in fb["rules"]:
        routes.append({
            "id": f"T156-RULE-{rule['id']}", "role": "registered feedback derivation",
            "status": "candidate-rule", "evidence": evidence[7834],
            "route": [*rule["premises"], rule["conclusion"]], "authority": "candidate-only",
            "guard": rule["guard"], "residual": rule["residual"],
        })
    for macro in fb["loop"]["macros"]:
        routes.append({
            "id": f"T156-MACRO-{macro['id']}", "role": "lossless proof-compression view",
            "status": "view-only", "evidence": evidence[7834],
            "route": [*macro["premises"], macro["conclusion"]], "authority": "candidate-only",
            "source_rules": macro["source_rules"], "guard": macro["guard"],
            "residuals": macro["residuals"],
        })
    for candidate in fb["loop"]["candidates"]:
        routes.append({
            "id": f"T156-CANDIDATE-{candidate['round']}", "role": "meta-grammar candidate path",
            "status": "temporary-candidate-only", "evidence": evidence[7834],
            "route": [*candidate["premises"], candidate["conclusion"]],
            "authority": "heuristic-only", "guard": candidate["guard"],
            "residual": candidate["residual"],
        })
    for i, name in enumerate(sorted(hostile)):
        routes.append({
            "id": f"T156-HOSTILE-{i:02d}", "role": "hostile separator", "status": "rejected",
            "evidence": evidence[7854], "route": [name, "RejectedCast"], "authority": "native-negative",
        })
    for i, (name, inputs, output, missing) in enumerate(OPEN, 1):
        routes.append({
            "id": f"T156-OPEN-ROUTE-{i:02d}", "role": "open frontier", "status": "no-filler",
            "evidence": evidence[7855], "route": [*inputs, output], "authority": "open",
        })
        residuals.append({
            "id": f"T156-OPEN-{i:02d}", "carrier": "Theory156 typed continent",
            "observer": output, "kernel": name, "zero_means": missing, "status": "open-frontier",
            "guards": GUARDS, "fiber": F(carrier="residual-signature", receiver="residual", authority="open"),
        })
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = additions()
    overlay = {k: v for k, v in parent.items() if k not in new}
    counts = {k: len(parent[k]) + len(v) for k, v in new.items()}
    overlay.update({
        "format_version": 2,
        "identifier": "Coh_poly/Theory156-global-relation-atlas/v1",
        "work": 7857,
        "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory156/grammar-manifest.json",
        "global_counts": counts,
        "new_counts": {k: len(v) for k, v in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [x["id"] for x in new["residual_signatures"]],
        "resolved_parent_frontiers": [],
        "partially_resolved_parent_frontiers": ["T155-OPEN-01", "T155-OPEN-02", "T155-OPEN-03", "T155-OPEN-04"],
        "aggregate_theorem": "typed categorical/nearby/metric/Fano/Work2 laboratories plus bounded feedback and same-graph tree-cotree unification",
        "authority": "append-only lazy typed atlas; search proposes and external evidence promotes",
    })
    target = dict(overlay)
    target.update({k: parent[k] + v for k, v in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n"
                      for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {
            "parent_length": start, "delta_length": len(rows), "target_length": start + len(rows),
            "target_collection_digest": digest_value(parent[name] + rows),
        }
        deltas[name] = {
            "path": str(path.relative_to(ROOT)),
            "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
            "record_count": len(rows),
        }
    manifest = {
        "format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS),
        "parent_semantic_digest": digest_value(parent), "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay,
        "target_semantic_digest": digest_value(target),
    }
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, new, manifest, manifest_path


def current_root_probe(path):
    queries = (
        {
            "name": "theory156-current-root-tree-unification",
            "channels": [["t156-softmax-hessian"], ["t156-stable-tree-point"], ["t156-tree-exchange"]],
            "required_tokens": ["tree", "metric", "history"], "max_inputs": 3,
            "beam_width": 32, "external_checker": "Theory156 interaction panel",
        },
        {
            "name": "theory156-current-root-candidate-trace",
            "channels": [[x["id"]] for x in feedback()["loop"]["candidates"]],
            "required_tokens": ["candidate"], "max_inputs": 3,
            "beam_width": 24, "external_checker": "candidate visibility only",
        },
        {
            "name": "theory156-current-root-open",
            "channels": [["t156-result-05"], ["t156-result-11"], ["t156-result-16"]],
            "required_tokens": ["comparison", "metric", "nearby"], "max_inputs": 3,
            "beam_width": 24, "external_checker": "open-frontier audit",
        },
    )
    driver = CoherentAdaptiveAtlasSearchDriver(ROOT, str(path.relative_to(ROOT)), ())
    try:
        result = driver.run_manifest([AtlasSearchQueryV3.from_dict(x) for x in queries])
        summary = driver.atlas.summary()
        ids = ["t156-softmax-hessian", "t156-stable-tree-point", "t156-tree-exchange"]
        fibres = {rid: asdict(driver.atlas.fibre(rid)) for rid in ids}
        return {"summary": summary, "search": result, "fibres": fibres}
    finally:
        driver.close()


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    if work == 7856:
        parent, rows, manifest, path = write_grammar(write)
        rebuilt = reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent + rows
        names = [x["name"] for x in rows]
        data = {"grammar": {
            "parent": len(parent), "delta": len(rows), "target": len(rebuilt),
            "digest": manifest["target_digest"], "path": str(path.relative_to(ROOT)),
            "recursive_exact": digest_value(rebuilt) == manifest["target_digest"],
            "counts": {
                "receipts": sum(x.startswith("T156RecordWork") for x in names),
                "results": len(RESULTS), "rules": sum(x.startswith("T156FeedbackR") for x in names),
                "macros": sum(x.startswith("T156Macromacro") for x in names),
                "candidates": sum(x.startswith("T156Candidate") for x in names),
                "negatives": sum(x.startswith("T156Negative") for x in names), "open": len(OPEN),
            },
        }}
        c = data["grammar"]["counts"]
        checks = {
            **phase_common(work, ENTRIES[work][0]), "parent7530": len(parent) == 7530,
            "receipts187": c["receipts"] == 187, "results48": c["results"] == 48,
            "rules18": c["rules"] == 18, "macros18": c["macros"] == 18,
            "candidates3": c["candidates"] == 3, "negatives54": c["negatives"] == 54,
            "opens12": c["open"] == 12, "delta340": len(rows) == 340,
            "target7870": len(rebuilt) == 7870, "recursive": data["grammar"]["recursive_exact"],
        }
        if write:
            GRAMMAR_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    else:
        grammar = json.loads(GRAMMAR_PANEL.read_text())["grammar"]
        parent, target, new, manifest, path = write_atlas(write)
        probe = current_root_probe(path) if write else {
            "summary": {"counts": manifest["top_level_overlay"]["global_counts"],
                        "indexed_records": sum(manifest["top_level_overlay"]["global_counts"].values()),
                        "unique_ids": sum(manifest["top_level_overlay"]["global_counts"].values()),
                        "semantic_payloads_copied": 0},
            "search": {"queries": []}, "fibres": {},
        }
        query_names = {x["query_requested"]["name"]: x for x in probe["search"]["queries"]}
        data = {"grammar": grammar, "atlas": {
            "parent_counts": {k: len(parent[k]) for k in new},
            "new_counts": {k: len(v) for k, v in new.items()},
            "global_counts": manifest["top_level_overlay"]["global_counts"],
            "digest": manifest["target_semantic_digest"], "path": str(path.relative_to(ROOT)),
            "prefix_exact": all(target[k][:len(parent[k])] == parent[k] for k in new),
            "source_digests_exact": all(digest_file(ROOT / x["path"]) == x["file_sha256"] for x in manifest["deltas"].values()) if write else True,
            "lazy": probe["summary"], "current_root": probe["search"], "typed_fibres": probe["fibres"],
            "query_names": sorted(query_names),
            "candidate_statuses": [x["status"] for x in new["nodes"] if x["id"].startswith("feedback-")],
            "route_classes": {
                "works": sum(x["id"].startswith("T156-WORK-") for x in new["proof_routes"]),
                "rules": sum(x["id"].startswith("T156-RULE-") for x in new["proof_routes"]),
                "macros": sum(x["id"].startswith("T156-MACRO-") for x in new["proof_routes"]),
                "candidates": sum(x["id"].startswith("T156-CANDIDATE-") for x in new["proof_routes"]),
                "hostile": sum(x["id"].startswith("T156-HOSTILE-") for x in new["proof_routes"]),
                "open": sum(x["id"].startswith("T156-OPEN-ROUTE-") for x in new["proof_routes"]),
            },
        }}
        atlas = data["atlas"]
        expected_queries = {"theory156-current-root-tree-unification", "theory156-current-root-candidate-trace", "theory156-current-root-open"}
        checks = {
            **phase_common(work, ENTRIES[work][0]), "grammar_link": grammar["target"] == 7870,
            "new_nonempty": all(atlas["new_counts"][x] > 0 for x in atlas["new_counts"]),
            "counts_add": all(atlas["parent_counts"][k] + atlas["new_counts"][k] == atlas["global_counts"][k] for k in atlas["global_counts"]),
            "prefix": atlas["prefix_exact"], "digests": atlas["source_digests_exact"],
            "lazy_counts": atlas["lazy"]["counts"] == atlas["global_counts"],
            "SQLite_unique": atlas["lazy"]["indexed_records"] == atlas["lazy"]["unique_ids"] == sum(atlas["global_counts"].values()),
            "zero_copy": atlas["lazy"]["semantic_payloads_copied"] == 0,
            "queries3": (not write) or set(atlas["query_names"]) == expected_queries,
            "candidates3_unpromoted": len(atlas["candidate_statuses"]) == 3 and all(x == "candidate-only-published-as-trace" for x in atlas["candidate_statuses"]),
            "paths_all": atlas["route_classes"] == {"works": 187, "rules": 18, "macros": 18, "candidates": 3, "hostile": 54, "open": 12},
            "axes14": (not write) or all(all(axis in row for axis in ("receiver", "stratum", "level", "variance", "metric")) for row in atlas["typed_fibres"].values()),
        }
        if write:
            ATLAS_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(7856, 7857), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
