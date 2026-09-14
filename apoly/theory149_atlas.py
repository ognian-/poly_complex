#!/usr/bin/env python3
"""Append-only grammar and global-atlas integration, Works 6696--6697."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sqlite3

from atlas_delta_adapter import canonical, digest_file, digest_value, populate_sqlite, reconstruct
from federated_atlas import FederatedAtlas
from theory111_closure import reconstruct_grammar
from theory149_common import ROOT, emit, materialize, phase_common
from typed_interactions import standard_calculus


ENTRIES = {
    6696: ("theory149-grammar-delta.md", "Theory 149 interaction-grammar delta", r"""
The append-only grammar records 194 campaign receipts, scoped result and
separator constructors, all fifteen typed interactions, six higher rule
relations, six native reflective promotions, and ten successor residuals.
Proof-skeleton search can address them, but grammar membership never supplies
native authority.
"""),
    6697: ("theory149-atlas-SQLite-integration.md", "Theory 149 atlas and SQLite integration", r"""
Theory 149 is appended as a digest-checked delta over Theory 148.  The global
atlas retains every Work route, alternate proof skeleton, prospective and
hostile outcome, independent check, formal shadow, matching-monodromy route,
new cross-lineage edge, higher interaction, and open residual.  Recursive
JSONL, lazy federation, and disposable SQLite views have equal semantics and
counts.
"""),
}
SLUGS = {w: "Theory149-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PARENT_GRAMMAR = "atlas-deltas/theory148/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory148/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory149"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
GRAMMAR_PANEL = ROOT / "theory149-grammar-integration-panel.json"
ATLAS_PANEL = ROOT / "theory149-atlas-integration-panel.json"

PHASES = (
    ("governance", 6502, 6511), ("federation", 6512, 6551),
    ("interactions", 6552, 6591), ("proof-synthesis", 6592, 6631),
    ("Fermat-family", 6632, 6651), ("mixed-K2", 6652, 6671),
    ("metric-algebraic", 6672, 6686), ("reflection", 6687, 6691),
    ("assurance", 6692, 6695),
)

GUARDS = [
    "carrier, coefficient, degree, branch, orientation, and marking retained",
    "locality, analytic domain, metric, scale, and approximation retained",
    "authority, quantifier, evidence, and open obligations retained",
    "search proposes; native evidence promotes",
    "alternate and failed routes remain addressable",
    "no historical replay",
]

RESULTS = (
    ("FederatedAtlas", "federation", "native-executable", 6551, "169703 lazy typed records", ("atlas", "lazy", "content-address")),
    ("DualAddressHandle", "federation", "native-executable", 6518, "root/source/payload digest handle", ("handle", "digest", "seek")),
    ("CompleteTypedFibre", "federation", "native-executable", 6525, "thirteen retained fibre fields", ("type", "guard", "authority")),
    ("RankSkippingLocalChart", "federation", "native-executable", 6538, "node-edge-higher bounded chart", ("incidence", "rank-skip", "chart")),
    ("TypedInteractionCalculus", "interaction", "native-executable", 6591, "fifteen operations and six relations", ("interaction", "ports", "residual")),
    ("SignedTotalizer", "interaction", "native-exact", 6559, "3*2-2*3=0", ("boundary", "sign", "totalize")),
    ("CoarseningResidual", "interaction", "native-exact-separator", 6563, "distinct refinements share coarse image", ("refinement", "coarsen", "residual")),
    ("CechDescentFixture", "interaction", "native-exact", 6568, "g01*g12=g02", ("Cech", "descent", "cocycle")),
    ("SmithIndexTwo", "interaction", "native-exact-separator", 6582, "rational rank two, lattice index two", ("saturation", "Smith", "integral")),
    ("MultiplicityFold", "interaction", "native-exact", 6585, "fold retains counts and totals", ("fold", "multiplicity", "transfer")),
    ("ResidualProofSynthesizer", "search", "native-executable", 6631, "typed backward skeleton search", ("search", "residual", "skeleton")),
    ("GuardDebtCorpus", "search", "native-executable", 6606, "relaxed debts retained in digest", ("guard-debt", "near", "route")),
    ("ExternalCheckerBoundary", "search", "native-executable", 6620, "four hostile witnesses rejected", ("checker", "authority", "negative")),
    ("AdaptiveMultiInputSearch", "search", "native-executable", 6626, "binary through four-input windows", ("multi-input", "arity", "adaptive")),
    ("FermatRelativeFamily", "Fermat-family", "native-scoped", 6651, "rank-216 relative rational packet", ("Fermat", "family", "cycle")),
    ("KummerCoveredFermat", "Fermat-family", "native-scoped", 6639, "rank-1860 on degree-49 cover", ("Kummer", "branch", "transport")),
    ("FermatInvariantRank216", "Fermat-family", "native-exact", 6643, "monodromy invariant packet", ("monodromy", "invariant", "matching")),
    ("FermatMonodromyRank1644", "Fermat-family", "native-exact-separator", 6649, "noninvariant complement", ("monodromy", "obstruction", "local-system")),
    ("RelativeRamanujanCycles", "Fermat-family", "native-scoped", 6646, "36 orbit directions times six", ("Ramanujan", "receiver", "relative-cycle")),
    ("MixedSupportBlochCycle", "mixed-K2", "native-exact", 6660, "closed z2(S,1) source", ("Bloch", "mixed-support", "closed")),
    ("GlobalTameSymbolBoundary", "mixed-K2", "native-exact-separator", 6663, "Gersten-exact source", ("K2", "tame-symbol", "exact")),
    ("LambdaInfinityCorner", "mixed-K2", "native-exact-separator", 6665, "second-cube inadmissible corner", ("parameter", "face", "obstruction")),
    ("MetricAlgebraicCommonCover", "metric", "native-scoped", 6686, "P1 algebraic-analytic refinement", ("metric", "Cech", "common-cover")),
    ("ResiduePeriodCell", "metric", "native-exact", 6679, "residue equals normalized period", ("residue", "period", "comparison")),
    ("EuclideanDistortionFour", "metric", "native-exact-residual", 6682, "coordinate factor in [1/4,4]", ("metric", "distortion", "interval")),
    ("FubiniStudyIsometry", "metric", "native-exact", 6683, "chart inversion isometric", ("Kahler", "metric", "isometry")),
    ("Theory149ProspectiveHostile", "reflection", "prospective-negative", 6688, "100 outcomes and 144 rejections", ("prospective", "hostile", "scope")),
    ("Theory149NativePromotions", "reflection", "native-scoped", 6690, "six new reflective schemas", ("reflection", "grammar", "promotion")),
    ("Independent94", "assurance", "read-free", 6692, "94 standard-library checks", ("independent", "finite", "assurance")),
    ("Formal77", "assurance", "warning-free-Lean", 6693, "77 theorem shadows", ("Lean", "formal", "scope")),
    ("MultiscaleAtlasFederation", "assurance", "native-executable", 6695, "39-record adapter; zero payload copies", ("multiscale", "federation", "persistent")),
)

PROMOTIONS = (
    ("LazyTypedFibreQuery", ("atlas-root", "record-id"), "TypedFibreHandle"),
    ("MonodromyInvariantTransport", ("relative-cycle", "monodromy-action"), "InvariantHorizontalCycle"),
    ("KummerCoveredTransport", ("cycle", "Kummer-cover", "branch"), "CoveredHorizontalCycle"),
    ("GerstenExactnessSieve", ("closed-Bloch-cycle", "global-symbol"), "ExactnessResidual"),
    ("ResiduePeriodComparison", ("common-cover", "dlog", "normalized-loop"), "CrossCarrierComparison"),
    ("MetricChoiceResidual", ("transition", "metric-choice"), "DistortionOrIsometry"),
)

OPEN = (
    ("NonIsotrivialFermatTransport", ("FermatRelativeFamily", "genuine-variation"), "NonIsotrivialCycleFamily", "diagonal isotrivial argument does not cross a genuine period variation"),
    ("FermatMonodromyRelift", ("FermatMonodromyRank1644", "local-system-cycle"), "DownstairsTwistedCycles", "noninvariant classes require twisted or covered carriers"),
    ("FermatIntegralSaturation", ("FermatInvariantRank216", "integral-intersection-lattice"), "IntegralFamilyCycles", "Smith data for the geometric lattice remains absent"),
    ("NonGlobalSymbolCechK2", ("GlobalTameSymbolBoundary", "Cech-K2-cocycle"), "NontrivialHigherChowClass", "closed source must escape a single function-field boundary"),
    ("LambdaInfinityCorrection", ("LambdaInfinityCorner", "cubical-correction"), "AdmissibleTwoCube", "corner components lie in cubical faces"),
    ("FermatK2Response", ("NontrivialHigherChowClass", "Fermat-cycle-receiver"), "FermatHigherChowCap", "response-preserving comparison is absent"),
    ("HigherMetricResiduePeriod", ("ResiduePeriodCell", "higher-common-cover"), "HigherMetricAlgebraicComparison", "only the controlled P1 cell is certified"),
    ("ProofSynthesisUniversality", ("ResidualProofSynthesizer", "unbounded-family"), "CompleteProofSearch", "finite search does not establish completeness"),
    ("CurrentRootMultiscaleRefresh", ("MultiscaleAtlasFederation", "Theory149-atlas-root"), "CurrentRootFederation", "pre-integration adapter points to the Theory148 root"),
    ("ClassicHodgeReverseCycle", ("NonIsotrivialCycleFamily", "arbitrary-Hodge-class"), "ClassicHodgeBridge", "reverse construction of algebraic cycles remains absent"),
)


def phase(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def title(work):
    return re.sub(r"^# Work \d+ -- ", "", (ROOT / f"work-{work}.md").read_text().splitlines()[0])


def receipts():
    result = {}
    for work in range(6502, 6696):
        text = (ROOT / f"work-{work}.md").read_text()
        match = re.search(r"\((evidence/[^)]+\.json)\)", text)
        if not match:
            raise ValueError(f"missing receipt {work}")
        path = ROOT / match.group(1)
        row = json.loads(path.read_text())
        if row.get("work") != work or row.get("failures") != 0:
            raise ValueError(f"invalid receipt {work}")
        result[work] = path
    return result


def grammar_rows():
    evidence = receipts()
    rows = []
    for work in range(6502, 6696):
        rows.append({"name": f"T149RecordWork{work}", "arity": 1,
            "input_sorts": ["Theory148GlobalRelationAtlas" if work == 6502 else f"Theory149Work{work-1}"],
            "output_sort": f"Theory149Work{work}", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory149-{phase(work)}",
            "status": "receipt-backed-construction", "semantic_executable": False,
            "rank_effect": "records one scoped Work", "residual": "receipt is not semantic proof",
            "evidence": str(evidence[work].relative_to(ROOT)), "extra_evidence": [], "work": work, "title": title(work)})
    for name, lineage, status, work, carrier, features in RESULTS:
        rows.append({"name": f"T149{name}", "arity": len(features), "input_sorts": list(features),
            "output_sort": name, "guards": GUARDS, "guard": ", ".join(GUARDS),
            "lane": f"theory149-{lineage}", "status": status,
            "semantic_executable": "executable" in status or "exact" in status,
            "rank_effect": "adds a scoped result or separator", "residual": carrier,
            "evidence": str(evidence[work].relative_to(ROOT)), "extra_evidence": [], "work": work, "title": name})
    calculus = standard_calculus()
    for rule in calculus.rules.values():
        rows.append({"name": f"T149Interaction{rule.name}", "arity": rule.arity,
            "input_sorts": list(rule.input_sorts), "output_sort": rule.output_sort,
            "guards": list(rule.guards) + GUARDS, "guard": ", ".join((*rule.guards, *GUARDS)),
            "lane": "theory149-interaction", "status": "typed-schema-native-fixtures",
            "semantic_executable": False, "rank_effect": rule.residual_effect,
            "residual": rule.residual_effect, "evidence": "theory149-interaction-calculus-panel.json",
            "extra_evidence": [], "work": 6591, "title": rule.name})
    for relation in calculus.relations:
        rows.append({"name": f"T149Relation{relation.relation}-{relation.left}-{relation.right}", "arity": 2,
            "input_sorts": [relation.left, relation.right], "output_sort": "HigherInteraction",
            "guards": GUARDS + [relation.witness], "guard": ", ".join((*GUARDS, relation.witness)),
            "lane": "theory149-higher-interaction", "status": "witnessed-scoped",
            "semantic_executable": False, "rank_effect": relation.relation,
            "residual": relation.residual.kind if relation.residual else "none",
            "evidence": "theory149-interaction-calculus-panel.json", "extra_evidence": [],
            "work": 6591, "title": relation.relation})
    for name, inputs, output in PROMOTIONS:
        rows.append({"name": f"T149{name}", "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "guards": GUARDS + ["native client adjudication retained"],
            "guard": ", ".join((*GUARDS, "native client adjudication retained")),
            "lane": "theory149-reflection", "status": "native-promoted-schema",
            "semantic_executable": False, "rank_effect": "adds one certified or residual-producing adapter",
            "residual": "typed by client", "evidence": "theory149-reflection-panel.json",
            "extra_evidence": [], "work": 6690, "title": name})
    for name, inputs, output, missing in OPEN:
        rows.append({"name": f"T149Open{name}", "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "guards": GUARDS + ["construction absent"],
            "guard": ", ".join((*GUARDS, "construction absent")), "lane": "theory149-successor",
            "status": "open-no-filler", "semantic_executable": False,
            "rank_effect": "retains unresolved output port", "residual": missing,
            "evidence": str(evidence[6691].relative_to(ROOT)), "extra_evidence": [],
            "work": 6691, "title": name})
    return rows


def write_grammar(write=False):
    parent, rows = reconstruct_grammar(PARENT_GRAMMAR), grammar_rows()
    for index, row in enumerate(rows):
        row["id"] = f"P{len(parent) + index + 1}"
    DIRECTORY.mkdir(parents=True, exist_ok=True)
    path = DIRECTORY / "grammar.jsonl"
    raw = "".join(canonical({"ordinal": len(parent) + i, "payload": row}) + "\n" for i, row in enumerate(rows))
    manifest = {"format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR), "parent_length": len(parent),
        "parent_target_digest": digest_value(parent), "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "delta_length": len(rows),
        "target_length": len(parent) + len(rows), "target_digest": digest_value(parent + rows)}
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        path.write_text(raw)
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, manifest_path


def additions():
    evidence = receipts()
    prospective = [json.loads(x) for x in (ROOT / "theory149-prospective-outcomes.jsonl").read_text().splitlines()]
    hostiles = json.loads((ROOT / "theory149-hostile-outcomes.json").read_text())
    independent = json.loads((ROOT / "theory149-independent-reconstruction.json").read_text())
    formal = json.loads((ROOT / "theory149-formal-panel.json").read_text())
    corpus = json.loads((ROOT / "theory149-proof-skeleton-corpus.json").read_text())
    fermat = json.loads((ROOT / "theory149-Fermat-family-panel.json").read_text())
    nodes = [{"id": "t149-theory", "rank": len(RESULTS), "lineage": "Theory149",
              "status": "independent-formal-scoped", "carrier": "lazy atlas, interactions, proof synthesis, Fermat family, mixed K2, metric comparison"}]
    edges = [{"id": "t149-e-parent", "source": "t148-theory", "target": "t149-theory",
              "kind": "guarded-refinement", "strength": "native-independent-formal-scoped",
              "lossy": False, "open_frontier": False, "reflects": True, "guards": GUARDS,
              "evidence": str(evidence[6695].relative_to(ROOT))}]
    for work in range(6502, 6696):
        nodes.append({"id": f"t149-work-{work}", "rank": 1, "lineage": f"Theory149-{phase(work)}",
                      "status": "evidence-backed", "carrier": title(work)})
        edges.append({"id": f"t149-e-work-{work}", "source": "t149-theory", "target": f"t149-work-{work}",
                      "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
                      "open_frontier": False, "reflects": False, "guards": GUARDS,
                      "evidence": str(evidence[work].relative_to(ROOT))})
    result_ids = {}
    for index, (name, lineage, status, work, carrier, features) in enumerate(RESULTS):
        node = f"t149-result-{index:02d}"
        result_ids[name] = node
        nodes.append({"id": node, "name": name, "rank": len(features), "lineage": lineage,
                      "status": status, "carrier": carrier, "features": list(features)})
        edges.append({"id": f"t149-e-result-{index:02d}", "source": "t149-theory", "target": node,
                      "kind": "native-result-or-separator", "strength": status, "lossy": "residual" in status,
                      "open_frontier": False, "reflects": True, "guards": GUARDS,
                      "evidence": str(evidence[work].relative_to(ROOT))})
    cross = (
        ("fixed-to-family", "t148-result-30", result_ids["FermatRelativeFamily"], "relative-base-change", False),
        ("family-to-invariant", result_ids["FermatRelativeFamily"], result_ids["FermatInvariantRank216"], "monodromy-invariants", False),
        ("family-to-cover", result_ids["FermatRelativeFamily"], result_ids["KummerCoveredFermat"], "Kummer-relift", False),
        ("family-to-obstruction", result_ids["FermatRelativeFamily"], result_ids["FermatMonodromyRank1644"], "creates-residual", True),
        ("K2-to-exactness", result_ids["MixedSupportBlochCycle"], result_ids["GlobalTameSymbolBoundary"], "Gersten-sieve", False),
        ("K2-to-corner", result_ids["MixedSupportBlochCycle"], result_ids["LambdaInfinityCorner"], "parameter-boundary", True),
        ("cover-to-period", result_ids["MetricAlgebraicCommonCover"], result_ids["ResiduePeriodCell"], "restriction-comparison", False),
        ("cover-to-Euclidean", result_ids["MetricAlgebraicCommonCover"], result_ids["EuclideanDistortionFour"], "metric-residual", True),
        ("cover-to-FS", result_ids["MetricAlgebraicCommonCover"], result_ids["FubiniStudyIsometry"], "metric-choice", False),
        ("search-to-family", result_ids["ResidualProofSynthesizer"], result_ids["FermatRelativeFamily"], "skeleton-native-discharge", False),
        ("search-to-K2", result_ids["ResidualProofSynthesizer"], result_ids["GlobalTameSymbolBoundary"], "skeleton-sharp-separator", True),
        ("search-to-metric", result_ids["ResidualProofSynthesizer"], result_ids["ResiduePeriodCell"], "skeleton-native-discharge", False),
    )
    for name, source, target, kind, lossy in cross:
        edges.append({"id": f"t149-x-{name}", "source": source, "target": target, "kind": kind,
                      "strength": "native-scoped", "lossy": lossy, "open_frontier": lossy,
                      "reflects": True, "guards": GUARDS, "evidence": "theory149-reflection-panel.json"})
    cells = []
    for name, first, last in PHASES:
        cells.append({"id": f"t149-h-phase-{name}", "name": f"Theory149 {name} coherence", "rank": 3,
                      "status": "proved-scoped", "incidence": [f"t149-e-work-{w}" for w in range(first, last + 1)]})
    calculus = standard_calculus()
    for number, relation in enumerate(calculus.relations):
        cells.append({"id": f"t149-h-interaction-{number:02d}", "name": f"{relation.left} {relation.relation} {relation.right}",
                      "rank": 3, "status": "witnessed-scoped", "incidence": ["t149-e-result-04"],
                      "relation": relation.relation, "witness": relation.witness})
    cells.extend((
        {"id": "t149-h-Fermat-monodromy", "name": "covered/invariant/obstructed transport triangle", "rank": 3,
         "status": "native-scoped", "incidence": ["t149-x-family-to-invariant", "t149-x-family-to-cover", "t149-x-family-to-obstruction"]},
        {"id": "t149-h-K2-exact-corner", "name": "closed/exact/parameter-corner triangle", "rank": 3,
         "status": "native-scoped-separator", "incidence": ["t149-x-K2-to-exactness", "t149-x-K2-to-corner"]},
        {"id": "t149-h-metric-choice", "name": "common-cover metric-choice triangle", "rank": 3,
         "status": "native-exact", "incidence": ["t149-x-cover-to-period", "t149-x-cover-to-Euclidean", "t149-x-cover-to-FS"]},
    ))
    routes = []
    for work in range(6502, 6696):
        routes.append({"id": f"T149-WORK-{work}", "role": "campaign receipt", "status": "evidence-backed",
                       "evidence": str(evidence[work].relative_to(ROOT)), "route": [f"Theory149Work{work}"],
                       "authority": "declared scope"})
    for name, _lineage, status, work, _carrier, features in RESULTS:
        routes.append({"id": f"T149-PROMOTION-{name}", "role": "native result or separator", "status": status,
                       "evidence": str(evidence[work].relative_to(ROOT)), "route": [*features, name],
                       "authority": "native scoped"})
    for rule in calculus.rules.values():
        routes.append({"id": f"T149-INTERACTION-{rule.name}", "role": "typed interaction schema",
                       "status": "schema-with-native-fixtures", "evidence": "theory149-interaction-calculus-panel.json",
                       "route": [*rule.input_sorts, rule.output_sort], "authority": "schema; witness required"})
    for number, relation in enumerate(calculus.relations):
        routes.append({"id": f"T149-RELATION-{number:02d}", "role": "higher rule relation", "status": "witnessed-scoped",
                       "evidence": "theory149-interaction-calculus-panel.json",
                       "route": [relation.left, relation.relation, relation.right], "authority": relation.witness})
    for index, row in enumerate(corpus["skeletons"]):
        routes.append({"id": f"T149-SKELETON-{index:03d}", "role": "retained proof skeleton",
                       "status": "candidate", "evidence": "theory149-proof-skeleton-corpus.json",
                       "route": [x["constructor"] for x in row["steps"]] + [x["sort"] for x in row["open_leaves"]],
                       "authority": row["authority"], "guard_debt": row["guard_debt"], "skeleton_digest": row["digest"]})
    for index, row in enumerate(prospective):
        routes.append({"id": f"T149-PROSPECTIVE-{index:03d}", "role": "prospective outcome", "status": row["verdict"],
                       "evidence": "theory149-prospective-outcomes.jsonl", "route": [row["packet"], row["verdict"]],
                       "authority": "commitment-integrity-only"})
    for index, row in enumerate(hostiles):
        routes.append({"id": f"T149-HOSTILE-{index:03d}", "role": "hostile control", "status": "rejected",
                       "evidence": "theory149-hostile-outcomes.json", "route": [row["kind"], row["facet"]],
                       "authority": "prospective-negative"})
    for index, (name, value) in enumerate(sorted(independent["checks"].items())):
        routes.append({"id": f"T149-INDEPENDENT-{index:03d}", "role": "read-free independent check",
                       "status": "passed" if value else "failed", "evidence": "theory149-independent-reconstruction.json",
                       "route": [name], "authority": "independent finite reconstruction"})
    for index, name in enumerate(formal["theorems"]):
        routes.append({"id": f"T149-FORMAL-{index:03d}", "role": "warning-free formal shadow", "status": "passed",
                       "evidence": "theory149-formal-panel.json", "route": [name], "authority": "Lean scoped shadow"})
    for row in fermat["matching_monodromy"]:
        routes.append({"id": f"T149-FERMAT-MONODROMY-{row['number']:02d}", "role": "retained matching monodromy route",
                       "status": "native-exact", "evidence": "theory149-Fermat-family-panel.json",
                       "route": [f"Matching{row['number']}", f"deltaB={row['delta_B']}", f"deltaC={row['delta_C']}",
                                 f"invariant-rank={row['route_invariant_rank']}"], "authority": "exact finite character calculation"})
    residuals = []
    for index, (name, inputs, output, missing) in enumerate(OPEN, 1):
        routes.append({"id": f"T149-OPEN-ROUTE-{index:02d}", "role": "open frontier", "status": "no-filler",
                       "evidence": str(evidence[6691].relative_to(ROOT)), "route": [*inputs, output], "authority": "open"})
        residuals.append({"id": f"T149-OPEN-{index:02d}", "carrier": "Theory149", "observer": output,
                          "kernel": name, "zero_means": missing, "status": "open-frontier", "guards": GUARDS})
    return {"nodes": nodes, "edges": edges, "higher_cells": cells,
            "proof_routes": routes, "residual_signatures": residuals}


def write_atlas(write=False):
    parent, new = reconstruct(PARENT_ATLAS), additions()
    overlay = {k: v for k, v in parent.items() if k not in new}
    counts = {k: len(parent[k]) + len(v) for k, v in new.items()}
    overlay.update({"format_version": 2, "identifier": "Coh_poly/Theory149-global-relation-atlas/v1",
        "work": 6697, "parent": PARENT_ATLAS, "grammar": "atlas-deltas/theory149/grammar-manifest.json",
        "global_counts": counts, "new_counts": {k: len(v) for k, v in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [x["id"] for x in new["residual_signatures"]],
        "resolved_parent_frontiers": [],
        "partially_resolved_parent_frontiers": ["T148-OPEN-03", "T148-OPEN-04", "T148-OPEN-09"],
        "aggregate_theorem": "lazy typed federation plus witnessed interaction calculus and residual-directed skeleton search produces controlled Fermat family transport, a Gersten-exact K2 separator, and an exact residue-period metric comparison without crossing global Hodge guards",
        "authority": "append-only typed atlas; native, formal, heuristic, negative, partial, and open layers separated"})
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
        collections[name] = {"parent_length": start, "delta_length": len(rows),
                             "target_length": start + len(rows),
                             "target_collection_digest": digest_value(parent[name] + rows)}
        deltas[name] = {"path": str(path.relative_to(ROOT)),
                        "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
                        "record_count": len(rows)}
    manifest = {"format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS),
        "parent_semantic_digest": digest_value(parent), "collections": collections, "deltas": deltas,
        "top_level_overlay": overlay, "target_semantic_digest": digest_value(target)}
    path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, new, manifest, path


def sqlite_report(atlas):
    connection = sqlite3.connect(":memory:")
    populate_sqlite(connection, atlas, (ROOT / "apoly/theory110_atlas.sql").read_text())
    tables = ("nodes", "edges", "higher_cells", "routes", "residual_signatures")
    counts = {table: connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0] for table in tables}
    queries = {
        "works": connection.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't149-work-%'").fetchone()[0],
        "results": connection.execute("SELECT COUNT(*) FROM nodes WHERE id LIKE 't149-result-%'").fetchone()[0],
        "skeletons": connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T149-SKELETON-%'").fetchone()[0],
        "prospective": connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T149-PROSPECTIVE-%'").fetchone()[0],
        "hostile": connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T149-HOSTILE-%'").fetchone()[0],
        "independent": connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T149-INDEPENDENT-%'").fetchone()[0],
        "formal": connection.execute("SELECT COUNT(*) FROM routes WHERE id LIKE 'T149-FORMAL-%'").fetchone()[0],
        "open": connection.execute("SELECT COUNT(*) FROM residual_signatures WHERE id LIKE 'T149-OPEN-%'").fetchone()[0],
        "unresolved_incidence": connection.execute("SELECT COUNT(*) FROM incidence WHERE resolved=0").fetchone()[0],
    }
    semantic = connection.execute("SELECT value FROM atlas_meta WHERE key='semantic_digest'").fetchone()[0]
    connection.close()
    return {"counts": counts, "queries": queries, "semantic_digest": semantic}


def grammar_compute(write=False):
    parent, rows, manifest, path = write_grammar(write)
    rebuilt = reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent + rows
    return {"parent": len(parent), "delta": len(rows), "target": len(rebuilt),
            "digest": manifest["target_digest"], "path": str(path.relative_to(ROOT)),
            "recursive_exact": digest_value(rebuilt) == manifest["target_digest"]}


def atlas_compute(write=False):
    parent, target, new, manifest, path = write_atlas(write)
    rebuilt = reconstruct(str(path.relative_to(ROOT))) if write else target
    sql = sqlite_report(rebuilt)
    lazy = FederatedAtlas(ROOT, latest=str(path.relative_to(ROOT))).summary() if write else None
    return {"parent_counts": {k: len(parent[k]) for k in new}, "new_counts": {k: len(v) for k, v in new.items()},
            "global_counts": manifest["top_level_overlay"]["global_counts"],
            "digest": manifest["target_semantic_digest"], "path": str(path.relative_to(ROOT)),
            "prefix_exact": all(target[k][:len(parent[k])] == parent[k] for k in new),
            "recursive_exact": digest_value(rebuilt) == manifest["target_semantic_digest"],
            "SQLite": sql, "lazy": lazy}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    if work == 6696:
        grammar = grammar_compute(write)
        data = {"grammar": grammar, "historical_work_replays": 0}
        if write:
            GRAMMAR_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        checks = {**phase_common(work, ENTRIES[work][0]), "parent5997": grammar["parent"] == 5997,
                  "delta_exact": grammar["delta"] == 194 + len(RESULTS) + 15 + 6 + 6 + 10,
                  "recursive": grammar["recursive_exact"]}
    else:
        grammar = json.loads(GRAMMAR_PANEL.read_text())["grammar"]
        atlas = atlas_compute(write)
        q = atlas["SQLite"]["queries"]
        sql_counts = {("proof_routes" if k == "routes" else k): v for k, v in atlas["SQLite"]["counts"].items()}
        data = {"grammar": grammar, "atlas": atlas, "historical_work_replays": 0}
        if write:
            ATLAS_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
        checks = {**phase_common(work, ENTRIES[work][0]), "prefix": atlas["prefix_exact"],
                  "recursive": atlas["recursive_exact"], "SQLite_counts": sql_counts == atlas["global_counts"],
                  "SQLite_digest": atlas["SQLite"]["semantic_digest"] == atlas["digest"],
                  "lazy_counts": atlas["lazy"]["counts"] == atlas["global_counts"],
                  "lazy_no_payload_copy": atlas["lazy"]["semantic_payloads_copied"] == 0,
                  "works194": q["works"] == 194, "results": q["results"] == len(RESULTS),
                  "skeletons9": q["skeletons"] == 9, "prospective100": q["prospective"] == 100,
                  "hostile144": q["hostile"] == 144, "independent94": q["independent"] == 94,
                  "formal77": q["formal"] == 77, "open10": q["open"] == 10,
                  "incidence_resolved": q["unresolved_incidence"] == 0,
                  "grammar_recursive": grammar["recursive_exact"]}
    result = emit(work, SLUGS[work], data, checks, write=write)
    if result["failures"]:
        raise SystemExit({"work": work, "checks": result["checks"]})
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(6696, 6697), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
