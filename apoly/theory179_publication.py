#!/usr/bin/env python3
"""Theory 179, Claims 261--272: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory179_common import ROOT, digest, finalize_panel, safe, write_claims, write_json


DIRECTORY = ROOT / "atlas-deltas/theory179"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
PARENT_GRAMMAR = "atlas-deltas/theory178/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory178/atlas/manifest.json"
PANEL = ROOT / "theory179-publication-panel.json"
PROOF_LEDGER = ROOT / "theory179-proof-ledger.json"

ROWS = (
    (12245, "append-only-grammar", "Append-only Theory 179 grammar", "All 288 campaign receipts, thirteen phase packets, and twenty-four guarded operations extend the parent-pinned typed grammar."),
    (12246, "append-only-atlas", "Append-only Theory 179 atlas", "Native results, source-scoped adapters, proposals, obstructions, alternate routes, spectral signatures, and higher cells extend the global atlas without rewriting Theory 178."),
    (12247, "campaign-proof-ledger", "Theory 179 proof ledger", "Every campaign claim and seven decisive alternate-route families receive durable addresses and distinct authority."),
    (12248, "published-negative-ledger", "Published Theory 179 negative ledger", "Sixteen refutations, forbidden promotions, and open global conclusions remain searchable."),
    (12249, "publication-source-scope", "Theory 179 publication source scope", "Native reconstructions, arXiv 2609.18115 source claims, heuristic candidates, and external benchmarks retain separate authority types."),
    (12250, "fractional-metric-publication", "Fractional and metric publication", "The filtered three-halves carrier, hierarchical spectrum, anisotropic kernels, response jets, and metric-shape separators are co-published."),
    (12251, "coefficient-toric-publication", "Coefficient and toric publication", "Marked Morita spans, pulled-back wall subdivisions, stacky indices, fibre tests, and obstruction classes retain their typed interfaces."),
    (12252, "automata-higher-publication", "Automata and higher-transfer publication", "Prospective partial actions and the explicit m2/F2/m3/F3 tables enter with checkers, hostile controls, and specialization walls."),
    (12253, "Koszul-bar-publication", "Koszul and full-bar publication", "The guarded source theorem, explicit unbounded bar, linear-curved separator, and missing mixed/Hodge lift enter together."),
    (12254, "search-theorem-publication", "Search-derived theorem publication", "Typed folding and spectral tension retain proposal authority, while the exact transfer-wall fan receives theorem authority from its independent checker."),
    (12255, "append-only-reconstruction", "Theory 179 append-only reconstruction", "Both manifests reconstruct from their pinned Theory 178 parents to their declared semantic digests."),
    (12256, "publication-synthesis", "Theory 179 publication synthesis", "Theory 179 becomes a searchable fractional-geometric, metric, Morita, toric, automata, higher-transfer, Koszul, and reflective-search extension."),
)

PHASES = (
    ("governance", 11985, 12000), ("fractional-realization", 12001, 12024),
    ("offdiagonal-heat", 12025, 12048), ("Morita-refinement", 12049, 12072),
    ("dependent-toric", 12073, 12096), ("prospective-automata", 12097, 12120),
    ("higher-transfer", 12121, 12152), ("Koszul-loop-formal", 12153, 12184),
    ("spectral-fold-search", 12185, 12208), ("benchmark-reactivation", 12209, 12232),
    ("integration", 12233, 12244), ("publication", 12245, 12256),
    ("closure", 12257, 12272),
)

FUTURE = {
    12245: ("append-only-grammar", "Append-only Theory 179 grammar"),
    12246: ("append-only-atlas", "Append-only Theory 179 atlas"),
    12247: ("campaign-proof-ledger", "Theory 179 proof ledger"),
    12248: ("published-negative-ledger", "Published Theory 179 negative ledger"),
    12249: ("publication-source-scope", "Theory 179 publication source scope"),
    12250: ("fractional-metric-publication", "Fractional and metric publication"),
    12251: ("coefficient-toric-publication", "Coefficient and toric publication"),
    12252: ("automata-higher-publication", "Automata and higher-transfer publication"),
    12253: ("Koszul-bar-publication", "Koszul and full-bar publication"),
    12254: ("search-theorem-publication", "Search-derived theorem publication"),
    12255: ("append-only-reconstruction", "Theory 179 append-only reconstruction"),
    12256: ("publication-synthesis", "Theory 179 publication synthesis"),
    12257: ("independent-reconstruction", "Independent Theory 179 reconstruction"),
    12258: ("closure-source-scope", "Theory 179 closure source scope"),
    12259: ("closure-hostile-controls", "Theory 179 closure hostile controls"),
    12260: ("closure-reproducibility", "Theory 179 closure reproducibility"),
    12261: ("closure-atlas-grammar", "Theory 179 atlas and grammar closure"),
    12262: ("closure-fractional-geometry", "Fractional geometry closure"),
    12263: ("closure-heat-shape", "Heat and metric-shape closure"),
    12264: ("closure-Morita", "Morita refinement closure"),
    12265: ("closure-toric", "Dependent toric closure"),
    12266: ("closure-automata", "Prospective automata closure"),
    12267: ("closure-higher-transfer", "Higher transfer closure"),
    12268: ("closure-Koszul", "Koszul loop-formal closure"),
    12269: ("closure-spectral-search", "Spectral search closure"),
    12270: ("campaign-consequences", "Theory 179 campaign consequences"),
    12271: ("successor-handoff", "Theory 179 successor handoff"),
    12272: ("actual-closure", "Actual Theory 179 closure"),
}

GUARDS = [
    "carrier and receiver retained", "relative rank vector retained",
    "domain and filtration retained", "orientation and branch retained",
    "coefficient and marked class retained", "authority retained",
    "loss and residual retained", "proposal is not proof",
    "receiver-local checker precedes promotion",
]

SUCCESSORS = (
    ("curved-Koszul-second-kind", "construct a curved bar or second-kind comparison retaining W"),
    ("mixed-filtered-loop-lift", "supply an S1-equivariant mixed and filtered loop/tangent comparison"),
    ("spatial-Morita-transport", "separate or construct spatial kernels across coefficient refinements"),
    ("metric-transfer-walls", "put positive metric and continuation data on the m3 support fan"),
    ("recursive-prospective-automata", "run typed partial automata across newly unrelated receivers"),
    ("higher-arity-transfer", "extend explicit comparison tables beyond arity three"),
    ("external-cycle-and-completion", "supply Chow cycle and inverse universal-completion ports"),
    ("spectral-search-calibration", "calibrate tension scores on further masked theorem/obstruction pairs"),
    ("RDIC-nonproduct-clients", "test native fractional incidence beyond product Cantor carriers"),
    ("condensed-perfectoid-reactivation", "reconnect locally finite unbounded comparison to condensed descent"),
)


def seal(value):
    value["digest"] = digest(value)
    return value


def expected_evidence(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        hits = re.findall(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if hits:
            return hits[-1]
    return f"evidence/Theory179-{FUTURE[work][0]}-v1.json"


def work_title(work):
    path = ROOT / f"work-{work}.md"
    if path.exists():
        return re.sub(r"^# Work \d+ -- ", "", path.read_text().splitlines()[0])
    return FUTURE[work][1]


def phase_for(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def schema_specs():
    return (
        ("BuildFilteredFractionalCarrier", ("Interval", "SelfSimilarMeasureSpace"), "FilteredIncidenceCarrier", "exact"),
        ("ComputeHierarchicalSpectrum", ("FilteredIncidenceCarrier",), "SpectralDirectionObject", "exact"),
        ("FormAnisotropicHeatProduct", ("QuadraticOperator", "QuarticOrHierarchicalOperator"), "HeatKernelFamily", "exact"),
        ("ComputeOffDiagonalKernel", ("HeatKernelFamily", "PointPair"), "SignedKernelResponse", "exact-numerical-certified"),
        ("BuildResponseJet", ("HeatTraceFamily", "OperatorWeights"), "ResponseJet", "exact"),
        ("CommonMarkedAmplification", ("MarkedMatrixAlgebraFamily",), "DirectedCommonReceiverSpan", "exact"),
        ("TransportCoefficientObject", ("DirectedCommonReceiverSpan", "CoefficientObject"), "TransportedCoefficientObject", "exact-scoped"),
        ("PullbackWallSubdivision", ("LatticeMap", "TargetFan"), "SourceSubdivision", "exact"),
        ("CheckFibreDescent", ("SourceSubdivision", "Decoration"), "DescentOrResidual", "exact"),
        ("ComputeToricObstruction", ("DecoratedFan",), "FibreAndCurlObstruction", "exact"),
        ("RunProspectivePartialAction", ("MaskedTarget", "TypedPartialAutomaton"), "RankedProposal", "proposal-only"),
        ("AdjudicateMaskedProposal", ("RankedProposal", "ReceiverChecker"), "CertificateOrObstruction", "proof-gated"),
        ("TransferM2F2", ("PolynomialSDR", "BinaryInputs"), "BinaryTransferComparison", "exact"),
        ("TransferM3F3", ("PolynomialSDR", "TernaryInputs"), "TernaryTransferComparison", "exact"),
        ("SpecializePolynomialTransfer", ("TernaryTransferComparison", "RationalFibre"), "SpecializedComparison", "exact"),
        ("BuildUnboundedKoszulAdapter", ("LocallyFiniteUnboundedComplex",), "LoopTangentFormalSpan", "source-guarded"),
        ("ReopenFullBar", ("ExteriorFactor",), "UnboundedBarHistory", "exact"),
        ("SeparateLinearCurved", ("DifferentialOrPredifferential",), "LinearOrCurvedResidual", "exact"),
        ("ProbeMixedHodgeLift", ("LoopTangentFormalSpan", "MixedOperator"), "LiftOrResidual", "exact-negative-client"),
        ("FoldTypedRelationComplex", ("TypedRelationComplex", "SafeFibreKey"), "FoldedChainComplex", "exact"),
        ("ComputeRelationSpectrum", ("FoldedChainComplex",), "SpectralTensionRanking", "heuristic-only"),
        ("RankAdaptiveCandidate", ("SpectralTensionRanking", "AdapterLibrary"), "ProposalPortfolio", "proposal-only"),
        ("BuildSupportWallFan", ("PolynomialOperationTable",), "ConstructibleSupportFan", "exact"),
        ("RunExternalBenchmark", ("ScopedInternalTheorem", "ExternalContract"), "BenchmarkStatus", "proof-gated"),
    )


def grammar_rows():
    rows = []
    for work in range(11985, 12273):
        rows.append({
            "name": f"Theory179Work{work}", "arity": 1,
            "input_sorts": ["ScopedEvidence"], "output_sort": "ClaimReceipt",
            "guards": GUARDS, "lane": "theory179-receipt", "status": "receipt-address",
            "semantic_executable": False, "rank_effect": "append-only receipt",
            "residual": "receipt is not theorem", "evidence": expected_evidence(work), "work": work,
        })
    for name, _first, last in PHASES:
        rows.append({
            "name": "Theory179Phase" + "".join(part.title() for part in name.split("-")),
            "arity": 1, "input_sorts": ["ClaimReceiptFamily"], "output_sort": "ScopedPhasePacket",
            "guards": GUARDS, "lane": "theory179-phase", "status": "scoped-summary",
            "semantic_executable": False, "rank_effect": "typed phase packet",
            "residual": "global extension guarded", "evidence": expected_evidence(last), "work": last,
        })
    for name, inputs, output, status in schema_specs():
        rows.append({
            "name": "T179" + name, "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "guards": GUARDS, "lane": "theory179-schema",
            "status": status, "semantic_executable": status.startswith("exact"),
            "rank_effect": "typed operation, comparison, separator, or proposal",
            "residual": "scope and proof debt retained", "evidence": expected_evidence(12256),
            "work": 12256,
        })
    return rows


def write_grammar(write=False):
    parent = reconstruct_grammar(PARENT_GRAMMAR)
    rows = grammar_rows()
    for offset, row in enumerate(rows, 1):
        row["id"] = f"P{len(parent) + offset}"
    target = parent + rows
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(atlas_canonical({"ordinal": len(parent) + i, "payload": row}) + "\n"
                  for i, row in enumerate(rows))
    manifest = {
        "format_version": 2, "kind": "grammar-delta",
        "parent_manifest": PARENT_GRAMMAR,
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
        write_json(manifest_path, manifest)
    checks = {
        "append_only": len(target) == len(parent) + len(rows),
        "all_288_works": sum(row["lane"] == "theory179-receipt" for row in rows) == 288,
        "thirteen_phases": sum(row["lane"] == "theory179-phase" for row in rows) == 13,
        "twenty_four_schemas": sum(row["lane"] == "theory179-schema" for row in rows) == 24,
        "all_guarded": all(row["guards"] for row in rows),
        "parent_pinned": manifest["parent_manifest"] == PARENT_GRAMMAR,
    }
    return seal({"schema": "Theory179-grammar-publication-v1", "parent": len(parent),
                 "delta": len(rows), "target": len(target),
                 "manifest": str(manifest_path.relative_to(ROOT)),
                 "target_digest": manifest["target_digest"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def fibre(**updates):
    row = {
        "carrier": "typed-complex", "receiver": "relation", "relative_rank": "vector",
        "pointset_rank": "separate", "spectral_rank": "separate", "heat_rank": "separate",
        "homological_rank": "separate", "coefficient": "retained", "marked_class": "retained",
        "filtration": "retained", "branch": "retained", "orientation": "retained",
        "authority": "scoped", "scale": "multiscale", "residual": "retained",
    }
    row.update(updates)
    return row


def atlas_additions():
    out = {name: [] for name in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    nodes, edges, cells, routes, residuals = (out[name] for name in out)
    nodes.append({"id": "t179-theory", "name": "Theory 179 fractional metric Morita toric higher Koszul successor",
                  "rank": 96, "lineage": "theory179", "status": "scoped-synthesis",
                  "carrier": "typed combined successor complex", "fiber": fibre(receiver="campaign")})
    edges.append({"id": "t179-e-parent", "source": "t178-theory", "target": "t179-theory",
                  "kind": "discovery-driven-extension", "strength": "exact-scoped", "lossy": False,
                  "open_frontier": False, "reflects": True, "guards": GUARDS,
                  "evidence": expected_evidence(12256)})
    for work in range(11985, 12273):
        ident = f"t179-work-{work}"
        nodes.append({"id": ident, "name": work_title(work), "rank": 1,
                      "lineage": "theory179-work", "status": "receipt-address",
                      "carrier": "campaign receipt", "fiber": fibre(receiver="receipt")})
        edges.append({"id": f"t179-e-work-{work}", "source": "t179-theory", "target": ident,
                      "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
                      "open_frontier": False, "reflects": False, "guards": ["receipt is not theorem"],
                      "evidence": expected_evidence(work)})
        routes.append({"id": f"T179-ROUTE-WORK-{work}", "role": "receipt", "status": "receipt-address",
                       "evidence": expected_evidence(work), "route": [f"Work{work}", expected_evidence(work)],
                       "authority": "machine receipt", "residual": "receipt is not theorem"})
    for name, _first, last in PHASES:
        ident = "t179-phase-" + safe(name)
        nodes.append({"id": ident, "name": f"Theory179 {name} phase", "rank": 2,
                      "lineage": "theory179-phase", "status": "scoped-phase", "carrier": name,
                      "fiber": fibre(receiver=name)})
        edges.append({"id": "t179-e-phase-" + safe(name), "source": "t179-theory", "target": ident,
                      "kind": "phase-summary", "strength": "panel-backed", "lossy": False,
                      "open_frontier": False, "reflects": True, "guards": GUARDS,
                      "evidence": expected_evidence(last)})

    concepts = (
        ("fractional-carrier", "filtered interval-Cantor 3/2 carrier", 6, "fractional-realization"),
        ("hierarchical-spectrum", "hierarchical half spectrum", 5, "fractional-realization"),
        ("anisotropic-kernel", "quadratic-quartic signed kernel", 5, "offdiagonal-heat"),
        ("response-jet", "heat response gradient and Hessian", 4, "offdiagonal-heat"),
        ("metric-shape", "metric-shape transport separator", 5, "offdiagonal-heat"),
        ("Morita-context", "matrix Morita context", 4, "Morita-refinement"),
        ("common-amplification", "marked M24 common span", 5, "Morita-refinement"),
        ("marked-obstruction", "positive K0 marked obstruction", 4, "Morita-refinement"),
        ("toric-subdivision", "dependent-root pulled-back subdivision", 5, "dependent-toric"),
        ("toric-obstruction", "fibre and polygon obstruction packet", 5, "dependent-toric"),
        ("partial-automaton", "prospective residual partial automaton", 5, "prospective-automata"),
        ("prospective-adjudication", "three certificate three obstruction adjudication", 5, "prospective-automata"),
        ("m2-F2", "binary transfer comparison", 5, "higher-transfer"),
        ("m3-F3", "ternary transfer comparison", 7, "higher-transfer"),
        ("transfer-wall", "m3 support wall fan", 5, "spectral-fold-search"),
        ("Koszul-adapter", "unbounded Koszul loop tangent formal adapter", 6, "Koszul-loop-formal"),
        ("full-bar", "full exterior bar history", 5, "Koszul-loop-formal"),
        ("linear-curved", "linear curved separator", 4, "Koszul-loop-formal"),
        ("mixed-residual", "S1 mixed Hodge lift residual", 4, "Koszul-loop-formal"),
        ("typed-fold", "typed relation chain quotient", 5, "spectral-fold-search"),
        ("relation-spectrum", "folded relation spectral tension", 5, "spectral-fold-search"),
        ("adaptive-portfolio", "adaptive proposal portfolio", 4, "spectral-fold-search"),
        ("external-benchmarks", "three guarded external benchmarks", 5, "benchmark-reactivation"),
        ("integrated-theorem", "Theory179 integrated theorem", 9, "integration"),
    )
    for ident, name, rank, phase in concepts:
        nodes.append({"id": "t179-" + ident, "name": name, "rank": rank,
                      "lineage": "theory179-concept", "status": "panel-backed", "carrier": ident,
                      "fiber": fibre(receiver=ident)})
        edges.append({"id": "t179-e-concept-" + ident, "source": "t179-phase-" + safe(phase),
                      "target": "t179-" + ident, "kind": "exact-result-or-scoped-interface",
                      "strength": "panel-backed", "lossy": ident in ("metric-shape", "Koszul-adapter", "relation-spectrum"),
                      "open_frontier": ident == "mixed-residual", "reflects": True,
                      "guards": GUARDS, "evidence": expected_evidence(12256)})
    cross = (
        ("fractional-spectrum", "fractional-carrier", "hierarchical-spectrum", "native spectral realization"),
        ("spectrum-kernel", "hierarchical-spectrum", "anisotropic-kernel", "same dimension different shape"),
        ("kernel-jet", "anisotropic-kernel", "response-jet", "log-heat response"),
        ("jet-shape", "response-jet", "metric-shape", "shape observer"),
        ("half-shadow", "fractional-carrier", "common-amplification", "half trace shadow only"),
        ("Morita-span", "Morita-context", "common-amplification", "directed common receiver"),
        ("marked-separator", "marked-obstruction", "common-amplification", "obstruction then span"),
        ("toric-repair", "toric-subdivision", "toric-obstruction", "descent-or-obstruction"),
        ("automata-toric", "partial-automaton", "toric-obstruction", "fibre checker schema"),
        ("automata-adjudicate", "partial-automaton", "prospective-adjudication", "external checker"),
        ("binary-ternary", "m2-F2", "m3-F3", "homotopy transfer recursion"),
        ("ternary-wall", "m3-F3", "transfer-wall", "coefficient support subdivision"),
        ("wall-toric", "transfer-wall", "toric-subdivision", "rational fan adapter"),
        ("Koszul-bar", "Koszul-adapter", "full-bar", "explicit linear model"),
        ("curved-separator", "linear-curved", "Koszul-adapter", "hypothesis boundary"),
        ("mixed-open", "mixed-residual", "Koszul-adapter", "missing lift"),
        ("fold-spectrum", "typed-fold", "relation-spectrum", "quotient spectral probe"),
        ("spectrum-adaptive", "relation-spectrum", "adaptive-portfolio", "heuristic ranking"),
        ("search-wall", "adaptive-portfolio", "transfer-wall", "proposal checked to theorem"),
        ("benchmark-coeff", "external-benchmarks", "common-amplification", "finite Hodge client"),
        ("benchmark-wall", "external-benchmarks", "transfer-wall", "Kahler wall client"),
        ("integrated-fractional", "integrated-theorem", "fractional-carrier", "component theorem"),
        ("integrated-higher", "integrated-theorem", "m3-F3", "component theorem"),
        ("integrated-search", "integrated-theorem", "relation-spectrum", "component theorem"),
    )
    for ident, source, target, kind in cross:
        edges.append({"id": "t179-e-" + ident, "source": "t179-" + source, "target": "t179-" + target,
                      "kind": kind, "strength": "typed-checked", "lossy": "only" in kind or "heuristic" in kind,
                      "open_frontier": kind == "missing lift", "reflects": True, "guards": GUARDS,
                      "evidence": expected_evidence(12256)})

    cell_rows = (
        ("fractional-product", 4, ["interval", "Cantor", "product measure", "incidence filtration"]),
        ("dimension-separator", 4, ["Hausdorff 3/2", "spectral 3/2", "topological 1", "finite-CW obstruction"]),
        ("heat-shape", 5, ["trace", "off-diagonal kernel", "gradient", "Hessian", "positivity"]),
        ("Morita-square", 4, ["source algebra", "source projection", "M24", "rank-12 projection"]),
        ("toric-descent", 5, ["lattice map", "subdivision", "fibre", "apartment", "obstruction"]),
        ("prospective-triad", 6, ["Markov+", "Markov-", "Fourier+", "Fourier-", "reaction+", "reaction-"]),
        ("binary-transfer", 4, ["mu", "m2", "F2", "differential"]),
        ("ternary-transfer", 6, ["left tree", "right tree", "residual", "m3", "F3", "base change"]),
        ("bar-history", 5, ["exterior factor", "bar words", "polynomial dual", "truncation", "next class"]),
        ("loop-tangent-formal", 4, ["loop", "tangent", "formal stack", "source guards"]),
        ("mixed-horn", 4, ["Connes B", "tangent operator", "filtered comparison", "open face"]),
        ("typed-fold-square", 4, ["raw boundary", "quotient boundary", "q1", "q2"]),
        ("spectral-promotion", 4, ["fold", "tension", "proposal", "checker"]),
        ("transfer-wall-fan", 5, ["m3 table", "root 0", "root 1/2", "three chambers", "Boolean apartment"]),
        ("proof-forest", 7, ["fractional", "heat", "Morita", "toric", "transfer", "Koszul", "search"]),
        ("integrated", 8, ["RDIC", "metrics", "factorization", "automata", "higher transfer", "Koszul", "fold", "benchmarks"]),
    )
    for ident, rank, incidence in cell_rows:
        cells.append({"id": "t179-cell-" + ident, "name": ident.replace("-", " "), "rank": rank,
                      "status": "native-scoped", "incidence": incidence, "fiber": fibre(receiver=ident)})

    route_data = json.loads((ROOT / "theory179-proof-route-forest.json").read_text())["routes"]
    for index, row in enumerate(route_data, 1):
        routes.append({"id": f"T179-ROUTE-MATH-{index:02d}", "role": "mathematical-proof-path",
                       "status": "retained", "evidence": expected_evidence(12256),
                       "route": row["routes"], "authority": "panel-backed and fieldwise scoped",
                       "residual": row["identification"]})
    negative = json.loads((ROOT / "theory179-negative-ledger.json").read_text())
    for index, row in enumerate(negative["retained"], 1):
        residuals.append({"id": f"T179-RESIDUAL-{index:02d}", "carrier": "t179-theory",
                          "observer": "successor exact checker", "kernel": row["reason"],
                          "zero_means": "the named obligation is discharged", "status": row["status"],
                          "guards": ["no automatic promotion"], "fiber": fibre(authority="native-negative")})
    for offset, (name, deliverable) in enumerate(SUCCESSORS, len(residuals) + 1):
        residuals.append({"id": f"T179-RESIDUAL-{offset:02d}", "carrier": name,
                          "observer": "successor exact checker", "kernel": deliverable,
                          "zero_means": "deliverable constructed and independently validated", "status": "open",
                          "guards": ["freeze evidence, not ontology"], "fiber": fibre(authority="successor-frontier")})
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = atlas_additions()
    overlay = {key: value for key, value in parent.items() if key not in new}
    counts = {key: len(parent[key]) + len(rows) for key, rows in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory179-global-relation-atlas/v1",
        "work": 12246, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory179/grammar-manifest.json", "global_counts": counts,
        "new_counts": {key: len(rows) for key, rows in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [row["id"] for row in new["residual_signatures"]],
        "resolved_parent_frontiers": list(parent.get("resolved_parent_frontiers", [])) + ["fractional-geometric-realization", "off-diagonal-heat-geometry", "Morita-denominator-refinement", "dependent-root-toric-repair", "prospective-automata-transfer", "regular-higher-transfer-tables", "spectral-fold-search"],
        "partially_resolved_parent_frontiers": list(parent.get("partially_resolved_parent_frontiers", [])) + ["Hodge-Kahler-benchmark-reactivation"],
        "aggregate_theorem": "filtered 3/2 geometry, kernel shape, common marked amplification, guarded toric repair, prospective partial automata, explicit ternary transfer, linear full bar, and spectral fold search coexist with typed separators",
        "authority": "append-only typed atlas; exact checkers and scoped sources retain promotion authority",
    })
    target = dict(overlay)
    target.update({key: parent[key] + rows for key, rows in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(atlas_canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n"
                      for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
                        "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
                "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS),
                "parent_semantic_digest": digest_value(parent), "collections": collections,
                "deltas": deltas, "top_level_overlay": overlay,
                "target_semantic_digest": digest_value(target)}
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        write_json(manifest_path, manifest)
    structural = [row["id"] for name in ("nodes", "edges", "higher_cells") for row in new[name]]
    parent_ids = {row["id"] for name in ("nodes", "edges", "higher_cells") for row in parent[name]}
    checks = {
        "append_only": all(len(target[key]) == len(parent[key]) + len(new[key]) for key in new),
        "all_288_works": sum(row.get("lineage") == "theory179-work" for row in new["nodes"]) == 288,
        "thirteen_phases": sum(row.get("lineage") == "theory179-phase" for row in new["nodes"]) == 13,
        "twenty_four_concepts": sum(row.get("lineage") == "theory179-concept" for row in new["nodes"]) == 24,
        "sixteen_higher_cells": len(new["higher_cells"]) == 16,
        "unique_structural_ids": len(structural) == len(set(structural)),
        "disjoint_parent_ids": not (set(structural) & parent_ids),
        "receipt_routes_present": len(new["proof_routes"]) == 288 + 7,
        "twenty_six_residuals": len(new["residual_signatures"]) == 26,
        "parent_pinned": manifest["parent_manifest"] == PARENT_ATLAS,
    }
    return seal({"schema": "Theory179-atlas-publication-v1",
                 "parent_counts": {key: len(parent[key]) for key in new},
                 "new_counts": {key: len(rows) for key, rows in new.items()},
                 "target_counts": {key: len(target[key]) for key in new},
                 "manifest": str(manifest_path.relative_to(ROOT)),
                 "target_digest": manifest["target_semantic_digest"], "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def proof_ledger():
    claims = [{"claim": f"179.{work - 11984}", "work": work, "phase": phase_for(work),
               "evidence": expected_evidence(work), "status": "scoped-established-or-addressed"}
              for work in range(11985, 12273)]
    alternate = json.loads((ROOT / "theory179-proof-route-forest.json").read_text())["routes"]
    checks = {"all_288_claims": len(claims) == 288,
              "thirteen_phases": len({row["phase"] for row in claims}) == 13,
              "all_evidence_addressed": all(row["evidence"] for row in claims),
              "seven_alternate_families": len(alternate) == 7,
              "authority_distinctions_retained": all(row["identification"] for row in alternate)}
    return seal({"schema": "Theory179-proof-ledger-v1", "claims": claims,
                 "alternate_routes": alternate, "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not value for value in checks.values())})


def build(write=False):
    panel_names = ("governance", "fractional-realization", "offdiagonal-heat", "Morita-refinement",
                   "dependent-toric", "prospective-automata", "regular-higher-transfer",
                   "koszul-loop-formal", "spectral-fold-search", "benchmark-reactivation", "integration")
    panels = [json.loads((ROOT / f"theory179-{name}-panel.json").read_text()) for name in panel_names]
    grammar = write_grammar(write)
    atlas = write_atlas(write)
    proofs = proof_ledger()
    negative = json.loads((ROOT / "theory179-negative-ledger.json").read_text())
    benchmarks = json.loads((ROOT / "theory179-external-benchmark-status.json").read_text())
    if write:
        write_json(PROOF_LEDGER, proofs)
    grammar_reconstructed = write and digest_value(reconstruct_grammar("atlas-deltas/theory179/grammar-manifest.json")) == grammar["target_digest"]
    atlas_reconstructed = write and digest_value(fast_materialize("atlas-deltas/theory179/atlas/manifest.json")) == atlas["target_digest"]
    if not write and (DIRECTORY / "grammar-manifest.json").exists():
        grammar_reconstructed = digest_value(reconstruct_grammar("atlas-deltas/theory179/grammar-manifest.json")) == grammar["target_digest"]
        atlas_reconstructed = digest_value(fast_materialize("atlas-deltas/theory179/atlas/manifest.json")) == atlas["target_digest"]
    checks = {
        "eleven_prior_panels_green": len(panels) == 11 and all(row["failures"] == 0 for row in panels),
        "all_260_prior_works": all((ROOT / f"work-{work}.md").exists() for work in range(11985, 12245)),
        "all_260_prior_evidence": all((ROOT / expected_evidence(work)).exists() for work in range(11985, 12245)),
        "grammar_append_only": grammar["checks"]["append_only"],
        "atlas_append_only": atlas["checks"]["append_only"],
        "grammar_reconstructs": grammar_reconstructed,
        "atlas_reconstructs": atlas_reconstructed,
        "all_claims_addressed": proofs["checks"]["all_288_claims"],
        "sixteen_negatives": len(negative["retained"]) == 16,
        "three_benchmarks": len(benchmarks["benchmarks"]) == 3,
        "zero_external_solutions": benchmarks["external_conjectures_solved"] == 0,
        "zero_replays": all(row["historical_work_replays"] == 0 for row in panels),
        "zero_promotions": all(row["automatic_promotions"] == 0 for row in panels),
    }
    panel = finalize_panel({
        "schema": "Theory179-publication-panel-v1", "theory": 179,
        "claim_range": [261, 272], "grammar": grammar, "atlas": atlas,
        "proof_ledger_digest": proofs["digest"], "negative_ledger_digest": negative["digest"],
        "benchmark_digest": benchmarks["digest"],
        "successor_frontiers": [{"name": name, "deliverable": deliverable} for name, deliverable in SUCCESSORS],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    if write:
        write_json(PANEL, panel)
        details = (
            f"The grammar grows from {grammar['parent']} to {grammar['target']} productions.",
            f"The atlas delta adds {atlas['new_counts']}.",
            "Seven alternate mathematical route families remain distinct.",
            "Every negative is retained as a typed residual rather than a deleted attempt.",
            "The source ledger pins the exact theorem scope and explicitly absent claims.",
            "Dimension coordinates and kernel-shape separators are both queryable.",
            "Coefficient and toric repairs share fibre tests but not carriers.",
            "Automata proposals and higher-transfer proofs retain different authorities.",
            "The full linear bar is co-published with curved and mixed residuals.",
            "The proposal-to-theorem authority transition is represented explicitly.",
            "Grammar and atlas semantic digests reconstruct exactly.",
            "Ten successor residuals are frozen before closure.",
        )
        enriched = tuple(tuple(list(row) + [details[index]]) for index, row in enumerate(ROWS))
        write_claims(rows=enriched, start_claim=261, phase="publication", panel_path=PANEL, panel=panel)
    return panel


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build(args.write)
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
