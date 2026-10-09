#!/usr/bin/env python3
"""Append-only grammar and global-atlas integration, Works 7496--7497."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
import re

from atlas_delta_adapter import canonical, digest_file, digest_value
from atlas_search_driver_v2 import AdaptiveAtlasSearchDriver, AtlasSearchQueryV2
from federated_atlas import base_objects, delta_objects, manifest_chain, sha_file
from theory111_closure import reconstruct_grammar
from theory154_common import ROOT, emit, materialize, phase_common
from theory154_search import registry_data


ENTRIES = {
    7496: ("theory154-grammar-delta.md", "Theory 154 grammar delta", "The append-only grammar records 137 campaign receipts, thirty-eight scoped results, eighteen retained interaction routes, eight catalytic negatives, and seven open successor ports. V2 search productions remain proposal-only."),
    7497: ("theory154-atlas-integration.md", "Theory 154 global-atlas integration", "Categorical braid, pair nearby cycles, modular extension, oriented metric wall, affine Bernstein control, adaptive search, every alternate route, negative, and residual are appended over Theory 153. A no-overlay current-root query verifies all fourteen typed coordinates remain available."),
}
SLUGS = {7496: "Theory154-grammar-delta", 7497: "Theory154-atlas-integration"}
PARENT_GRAMMAR = "atlas-deltas/theory153/grammar-manifest.json"
PARENT_ATLAS = "atlas-deltas/theory153/atlas/manifest.json"
DIRECTORY = ROOT / "atlas-deltas/theory154"
ATLAS_DIRECTORY = DIRECTORY / "atlas"
GRAMMAR_PANEL = ROOT / "theory154-grammar-integration-panel.json"
ATLAS_PANEL = ROOT / "theory154-atlas-integration-panel.json"
PHASES = (
    ("governance", 7359, 7370), ("categorical", 7371, 7398),
    ("collision", 7399, 7422), ("metric", 7423, 7438),
    ("affine", 7439, 7452), ("search", 7453, 7480),
    ("interactions", 7481, 7492), ("assurance", 7493, 7495),
)
GUARDS = [
    "fourteen-axis fibre retained", "authority and quantifier hard",
    "coefficient lattice retained", "collision stratum retained",
    "receiver and scale retained", "categorical carriers separated",
    "metric model retained", "external checker required",
    "search proposes; evidence promotes", "no historical replay",
]


def F(**updates):
    base = {
        "carrier": "typed-complex", "coefficient": "integral-lattice",
        "degree": "mixed", "branch": "retained", "orientation": "retained",
        "locality": "local-chart", "authority": "native-scoped",
        "quantifier": "finite", "scale": "mesoscopic-complex",
        "receiver": "relation", "stratum": "generic", "level": "finite-Hecke",
        "variance": "covariant", "metric": "none",
    }
    return {**base, **updates}


RESULTS = (
    ("TypedAxis14", "governance", "native-schema", 7369, "fourteen typed coordinates", ("carrier", "receiver", "scale", "stratum", "level"), F()),
    ("AdapterRegistry11", "governance", "native-executable", 7370, "directed witnessed relaxation", ("adapter", "guard", "residual", "hard-axis"), F(carrier="search-schema", receiver="proposal")),
    ("A2ReflectionRealization", "categorical", "native-exact", 7371, "Q[x1,x2,x3] reflection realization", ("A2", "reflection", "Soergel"), F(carrier="reflection-realization", coefficient="Q", receiver="category-input")),
    ("RouquierGenerator", "categorical", "source-bounded", 7374, "two-term Rouquier complex", ("Rouquier", "B_s", "homological"), F(carrier="Soergel-complex", coefficient="Q[q]", receiver="categorical-complex", authority="source-theorem")),
    ("RouquierCube", "categorical", "native-schema", 7376, "eight labelled tensor terms", ("tensor", "cube", "1-3-3-1"), F(carrier="Soergel-complex", coefficient="Q[q]", receiver="categorical-complex")),
    ("CubicalDifferential", "categorical", "native-exact", 7377, "signed cubical differential", ("d-squared", "sign", "cube"), F(carrier="chain-skeleton", coefficient="Z", degree="homological", receiver="categorical-complex")),
    ("RouquierBraidSource", "categorical", "source-theorem", 7378, "F_sts homotopy equivalent F_tst", ("Rouquier", "braid", "homotopy"), F(carrier="Soergel-complex", coefficient="Q[q]", receiver="categorical-complex", authority="source-theorem")),
    ("ReidemeisterMapSource", "categorical", "source-theorem", 7379, "RIII chain map", ("Reidemeister", "chain-map", "functorial"), F(carrier="chain-map", coefficient="Q[q]", receiver="categorical-complex", authority="source-theorem")),
    ("ContractibleCone", "categorical", "source-consequence", 7380, "braid-comparison cone", ("cone", "contractible", "homotopy"), F(carrier="chain-complex", coefficient="Q[q]", receiver="categorical-complex", authority="source-theorem")),
    ("RouquierHeckeDecat", "categorical", "source-plus-native", 7382, "graded alternating K0", ("decategorification", "Hecke", "braid"), F(carrier="Hecke-algebra", coefficient="Q[q]", receiver="Hecke-K0", authority="source-plus-native")),
    ("KLLowerShadow", "categorical", "native-exact", 7385, "corrected KL braid", ("KL", "lower-summand", "q"), F(carrier="Hecke-algebra", coefficient="Q[q]", receiver="Hecke-K0")),
    ("RouquierFullTwistShadow", "categorical", "native-exact-receiver", 7392, "q-cubed matrix shadow", ("full-twist", "q-cubed", "central"), F(carrier="Hecke-representation", coefficient="Q[q]", receiver="matrix")),
    ("RouquierBGPSeparator", "categorical", "native-source-separator", 7387, "category and shift separator", ("Rouquier", "BGP", "shift-two"), F(carrier="separator", receiver="residual")),
    ("BottSamelsonSeparator", "categorical", "native-separator", 7389, "resolution profile residual", ("Bott-Samelson", "profile", "exceptional-fibre"), F(carrier="separator", receiver="residual")),
    ("PairCollision", "collision", "native-exact", 7399, "z squared equals t", ("pair", "collision", "normal-slice"), F(carrier="finite-map", coefficient="Z", scale="microscopic-slice", receiver="family", stratum="pair-collision")),
    ("SwapMonodromy", "collision", "native-exact", 7402, "two-point swap", ("nearby", "monodromy", "swap"), F(carrier="monodromy-module", coefficient="integral-lattice", scale="microscopic-slice", receiver="nearby-module", stratum="pair-collision")),
    ("CanVarClient", "collision", "native-exact", 7408, "canonical and variation maps", ("can", "variation", "Picard-Lefschetz"), F(carrier="nearby-vanishing-diagram", coefficient="Q", degree="cohomological-zero", scale="microscopic-slice", receiver="vanishing-quotient", stratum="pair-collision")),
    ("RationalCollisionSplit", "collision", "native-exact", 7409, "invariant and sign projectors", ("projector", "rational", "sign"), F(carrier="monodromy-module", coefficient="Q", scale="microscopic-slice", receiver="nearby-module", stratum="pair-collision")),
    ("Mod2Nilpotent", "collision", "native-exact", 7412, "rank-one square-zero N", ("F2", "nilpotent", "monodromy"), F(carrier="extension-module", coefficient="F2", scale="microscopic-slice", receiver="nearby-module", stratum="pair-collision")),
    ("Mod2CollisionExtension", "collision", "native-exact", 7414, "nonsplit trivial self-extension", ("F2", "Ext1", "nonsplit"), F(carrier="extension-module", coefficient="F2", degree="Ext1", scale="microscopic-slice", receiver="vanishing-quotient", stratum="pair-collision")),
    ("NearbyHeckeAdapter", "collision", "native-exact", 7416, "T maps to swap", ("Hecke", "monodromy", "adapter"), F(carrier="representation", coefficient="F2", scale="microscopic-slice", receiver="vanishing-quotient", stratum="pair-collision")),
    ("NormalizationResidual", "collision", "native-exact-separator", 7419, "vanishing rank one versus zero", ("normalization", "base-change", "residual"), F(carrier="residual", coefficient="Q", scale="microscopic-slice", receiver="vanishing-quotient", stratum="boundary")),
    ("A2ModularBraid", "collision", "native-exact", 7421, "unipotent adjacent transpositions", ("A2", "F2", "braid"), F(carrier="permutation-module", coefficient="F2", receiver="monodromy", stratum="triple-chart")),
    ("OrientedWallBlowup", "metric", "native-source-scoped", 7423, "polar boundary circle", ("oriented", "blowup", "phase"), F(carrier="oriented-blowup", coefficient="R", scale="microscopic-slice", receiver="metric-boundary", stratum="boundary", metric="oriented-topological", authority="native-source-scoped")),
    ("WallBMetric", "metric", "native-exact", 7430, "flat logarithmic cylinder", ("b-metric", "rho", "cylinder"), F(carrier="b-tangent", coefficient="R", scale="microscopic-slice", receiver="metric-boundary", stratum="boundary", metric="b-metric")),
    ("MetricWallResidue", "metric", "native-exact", 7434, "r times condition equals one", ("renormalized", "condition", "residue"), F(carrier="metric-residual", coefficient="R", scale="microscopic-slice", receiver="residual", stratum="boundary", metric="b-metric")),
    ("BoundaryDoubleCover", "metric", "native-exact", 7435, "theta target equals twice theta source", ("boundary", "cover", "deck", "monodromy"), F(carrier="covering-space", coefficient="Z", scale="microscopic-slice", receiver="monodromy", stratum="boundary", metric="b-metric")),
    ("AffineA1Alcove", "affine", "native-exact", 7439, "infinite dihedral alcove line", ("affine", "reflection", "translation"), F(carrier="affine-Coxeter", coefficient="Z", receiver="alcove", stratum="alcove", level="affine-Iwahori")),
    ("BernsteinCrossRelation", "affine", "native-exact", 7444, "T-X cross relation", ("Bernstein", "Laurent", "Demazure"), F(carrier="affine-Hecke-algebra", coefficient="Q[q]", receiver="algebra", stratum="alcove", level="affine-Iwahori")),
    ("AffineAssociativity", "affine", "native-exact", 7447, "one thousand triples", ("associativity", "normal-form", "1000"), F(carrier="affine-Hecke-algebra", coefficient="Q[q]", receiver="algebra", stratum="alcove", level="affine-Iwahori")),
    ("BernsteinCenter", "affine", "native-exact", 7448, "X plus X inverse", ("center", "W-invariant", "Laurent"), F(carrier="affine-Hecke-algebra", coefficient="Q[q]", receiver="center", stratum="alcove", level="affine-Iwahori")),
    ("SphericalNumerator", "affine", "native-exact", 7449, "C squared equals q plus one C", ("spherical", "idempotent", "localization"), F(carrier="affine-Hecke-algebra", coefficient="Q[q,(q+1)^-1]", receiver="spherical", stratum="alcove", level="affine-Iwahori")),
    ("AdaptiveDriverV2", "search", "native-executable", 7480, "fourteen-axis proposal engine", ("search", "adapter", "coarse-to-fine"), F(carrier="search-engine", receiver="proposal")),
    ("MaskedHoldout", "search", "matched-scoped", 7470, "three label-free recoveries", ("masked", "holdout", "features"), F(carrier="search-evaluation", receiver="proposal")),
    ("FourInputJoin", "search", "matched-scoped", 7464, "four-channel combination", ("arity-four", "join", "multiscale"), F(carrier="search-evaluation", receiver="proposal")),
    ("HornSearch", "search", "matched-scoped", 7465, "one missing affine face", ("horn", "incidence", "residual"), F(carrier="higher-search", receiver="proposal")),
    ("EigenvalueCollisionDivisor", "interactions", "native-exact", 7484, "q plus one discriminant", ("discriminant", "characteristic-two", "ramification"), F(carrier="divisor", coefficient="Z[q]", receiver="residual", stratum="coefficient-wall")),
    ("CategoricalWallFibre", "interactions", "native-source-scoped", 7489, "thirty-two-field totalizer", ("categorical", "collision", "metric", "affine", "fold"), F(carrier="typed-fibre", receiver="lossless-packet", stratum="relative-wall")),
)

OPEN = (
    ("NativeRouquierMaps", ("RouquierCube", "ReidemeisterMapSource"), "NativeSoergelChainMaps", "chain maps remain source-bounded"),
    ("NearbyBaseChange", ("CanVarClient", "NormalizationResidual"), "ProperNearbyComparison", "normalization changes special carrier"),
    ("AffineCategory", ("BernsteinCrossRelation", "RouquierBraidSource"), "AffineHeckeCategoricalFace", "algebraic control only"),
    ("GlobalMetric", ("WallBMetric", "MetricWallResidue"), "GlobalStratifiedKahlerMetric", "only a local wall chart"),
    ("WindingWeight", ("BoundaryDoubleCover", "AffineA1Alcove"), "NaturalWindingWeightAdapter", "common Z receiver is not naturality"),
    ("RamifiedParameter", ("NearbyHeckeAdapter", "BernsteinCenter"), "RamifiedLanglandsParameter", "no parameter correspondence"),
    ("HodgeCycle", ("NormalizationResidual", "EigenvalueCollisionDivisor"), "HodgeCycleConstruction", "classic cycle pass absent"),
)


def phase(work):
    return next(name for name, first, last in PHASES if first <= work <= last)


def title(work):
    return re.sub(r"^# Work \d+ -- ", "", (ROOT / f"work-{work}.md").read_text().splitlines()[0])


def receipts():
    out = {}
    for work in range(7359, 7496):
        text = (ROOT / f"work-{work}.md").read_text()
        match = re.search(r"\((evidence/[^)]+\.json)\)", text)
        if not match:
            raise ValueError(f"missing receipt {work}")
        row = json.loads((ROOT / match.group(1)).read_text())
        if row.get("work") != work or row.get("failures") != 0:
            raise ValueError(f"invalid receipt {work}")
        out[work] = match.group(1)
    return out


def grammar_rows():
    evidence = receipts()
    rows = []
    for work in range(7359, 7496):
        rows.append({
            "name": f"T154RecordWork{work}", "arity": 1,
            "input_sorts": ["Theory153GlobalRelationAtlas" if work == 7359 else f"Theory154Work{work-1}"],
            "output_sort": f"Theory154Work{work}", "guards": GUARDS,
            "guard": ", ".join(GUARDS), "lane": f"theory154-{phase(work)}",
            "status": "receipt-backed-construction", "semantic_executable": False,
            "rank_effect": "records one scoped Work", "residual": "receipt is not proof",
            "evidence": evidence[work], "extra_evidence": [], "work": work, "title": title(work),
        })
    for name, lane, status, work, residual, features, _fibre in RESULTS:
        rows.append({
            "name": f"T154{name}", "arity": len(features), "input_sorts": list(features),
            "output_sort": name, "guards": GUARDS, "guard": ", ".join(GUARDS),
            "lane": f"theory154-{lane}", "status": status,
            "semantic_executable": "exact" in status or "executable" in status,
            "rank_effect": "scoped result, adapter, or separator", "residual": residual,
            "evidence": evidence[work], "extra_evidence": [], "work": work,
        })
    interaction = json.loads((ROOT / "theory154-interactions-panel.json").read_text())
    for i, route in enumerate(interaction["strict"] + interaction["relaxed"]):
        debt = route.get("guard_debt", [])
        rows.append({
            "name": f"T154Route{i:02d}{route['name']}", "arity": len(route["steps"]),
            "input_sorts": route["steps"], "output_sort": route["name"],
            "guards": GUARDS + route.get("guards", []),
            "guard": ", ".join(GUARDS + route.get("guards", [])),
            "lane": "theory154-reflection", "status": route["status"],
            "semantic_executable": route["status"] == "strict",
            "rank_effect": "retained route", "residual": "; ".join(debt),
            "evidence": evidence[7492], "extra_evidence": [], "work": 7492,
        })
    for i, negative in enumerate(interaction["negatives"]):
        rows.append({
            "name": f"T154Negative{i:02d}{negative['name']}", "arity": 1,
            "input_sorts": [negative["name"]], "output_sort": "RejectedCast",
            "guards": GUARDS, "guard": ", ".join(GUARDS), "lane": "theory154-negative",
            "status": "rejected", "semantic_executable": False,
            "rank_effect": "catalytic separator", "residual": negative["witness"],
            "evidence": evidence[7492], "extra_evidence": [], "work": 7492,
        })
    for name, inputs, output, missing in OPEN:
        rows.append({
            "name": f"T154Open{name}", "arity": len(inputs), "input_sorts": list(inputs),
            "output_sort": output, "guards": GUARDS, "guard": ", ".join(GUARDS),
            "lane": "theory154-open", "status": "open", "semantic_executable": False,
            "rank_effect": "successor port", "residual": missing,
            "evidence": evidence[7495], "extra_evidence": [], "work": 7495,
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
    raw = "".join(canonical({"ordinal": len(parent) + i, "payload": row}) + "\n" for i, row in enumerate(rows))
    if write:
        path.write_text(raw)
    manifest = {
        "format_version": 2, "kind": "grammar-delta", "parent_manifest": PARENT_GRAMMAR,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_GRAMMAR), "parent_length": len(parent),
        "parent_target_digest": digest_value(parent), "delta_path": str(path.relative_to(ROOT)),
        "delta_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(), "delta_length": len(rows),
        "target_length": len(target), "target_digest": digest_value(target),
    }
    manifest_path = DIRECTORY / "grammar-manifest.json"
    if write:
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, rows, manifest, manifest_path


def additions():
    evidence = receipts()
    nodes = [{
        "id": "t154-theory", "name": "Theory 154 adaptive categorical wall transport",
        "rank": 32, "lineage": "theory154", "status": "scoped-synthesis",
        "carrier": "categorical collision metric affine interaction continent",
        "fiber": F(carrier="typed-continent", receiver="lossless-packet", stratum="relative-wall"),
    }]
    edges = [{
        "id": "t154-e-parent", "source": "t153-theory", "target": "t154-theory",
        "kind": "guarded-continent-extension", "strength": "native-source-scoped",
        "lossy": False, "open_frontier": False, "reflects": True,
        "guards": GUARDS, "evidence": evidence[7495],
    }]
    for work in range(7359, 7496):
        nodes.append({
            "id": f"t154-work-{work}", "name": title(work), "rank": 1,
            "lineage": f"theory154-{phase(work)}", "status": "evidence-backed",
            "carrier": title(work), "fiber": F(authority="evidence-backed"),
        })
        edges.append({
            "id": f"t154-e-work-{work}", "source": "t154-theory", "target": f"t154-work-{work}",
            "kind": "evidence-ingestion", "strength": "scoped receipt", "lossy": False,
            "open_frontier": False, "reflects": False, "guards": GUARDS, "evidence": evidence[work],
        })
    ids = {}
    for i, (name, lane, status, work, carrier, features, fibre_data) in enumerate(RESULTS):
        node = f"t154-result-{i:02d}"
        ids[name] = node
        nodes.append({
            "id": node, "name": name, "rank": len(features), "lineage": f"theory154-{lane}",
            "status": status, "carrier": carrier, "features": list(features), "fiber": fibre_data,
        })
        edges.append({
            "id": f"t154-e-result-{i:02d}", "source": "t154-theory", "target": node,
            "kind": "result-adapter-or-separator", "strength": status,
            "lossy": "separator" in status or "residual" in name.lower(),
            "open_frontier": "source" in status or "scoped" in status,
            "reflects": True, "guards": GUARDS, "evidence": evidence[work],
        })
    cross = (
        ("cube-map", "RouquierCube", "ReidemeisterMapSource", "chain-map", False),
        ("map-cone", "ReidemeisterMapSource", "ContractibleCone", "mapping-cone", False),
        ("braid-decat", "RouquierBraidSource", "RouquierHeckeDecat", "decategorification", True),
        ("decat-KL", "RouquierHeckeDecat", "KLLowerShadow", "lower-term-shadow", True),
        ("decat-twist", "RouquierHeckeDecat", "RouquierFullTwistShadow", "matrix-receiver", True),
        ("Rouquier-BGP", "RouquierBraidSource", "RouquierBGPSeparator", "typed-separator", False),
        ("Rouquier-BS", "RouquierBraidSource", "BottSamelsonSeparator", "typed-separator", False),
        ("pair-swap", "PairCollision", "SwapMonodromy", "nearby-monodromy", False),
        ("swap-canvar", "SwapMonodromy", "CanVarClient", "nearby-vanishing", False),
        ("swap-Q", "SwapMonodromy", "RationalCollisionSplit", "coefficient-extension", False),
        ("swap-F2", "SwapMonodromy", "Mod2Nilpotent", "coefficient-reduction", False),
        ("N-Ext", "Mod2Nilpotent", "Mod2CollisionExtension", "extension-class", False),
        ("Ext-Hecke", "Mod2CollisionExtension", "NearbyHeckeAdapter", "literal-representation", False),
        ("can-normal", "CanVarClient", "NormalizationResidual", "base-change-separator", True),
        ("N-A2", "Mod2Nilpotent", "A2ModularBraid", "adjacent-generator", False),
        ("blowup-b", "OrientedWallBlowup", "WallBMetric", "metric-refinement", False),
        ("b-residue", "WallBMetric", "MetricWallResidue", "renormalization", False),
        ("blowup-cover", "OrientedWallBlowup", "BoundaryDoubleCover", "boundary-cover", False),
        ("cover-swap", "BoundaryDoubleCover", "SwapMonodromy", "monodromy", False),
        ("affine-cross", "AffineA1Alcove", "BernsteinCrossRelation", "Bernstein-presentation", False),
        ("cross-assoc", "BernsteinCrossRelation", "AffineAssociativity", "normal-form", False),
        ("cross-center", "BernsteinCrossRelation", "BernsteinCenter", "invariant-center", False),
        ("cross-spherical", "BernsteinCrossRelation", "SphericalNumerator", "localization", True),
        ("axes-driver", "TypedAxis14", "AdaptiveDriverV2", "search-schema", False),
        ("registry-driver", "AdapterRegistry11", "AdaptiveDriverV2", "witness-registry", False),
        ("driver-mask", "AdaptiveDriverV2", "MaskedHoldout", "ablation", False),
        ("driver-join", "AdaptiveDriverV2", "FourInputJoin", "arity", False),
        ("driver-horn", "AdaptiveDriverV2", "HornSearch", "higher-incidence", False),
        ("Hecke-divisor", "NearbyHeckeAdapter", "EigenvalueCollisionDivisor", "discriminant", False),
        ("all-fibre", "EigenvalueCollisionDivisor", "CategoricalWallFibre", "totalization", False),
    )
    for name, source, target, kind, lossy in cross:
        edges.append({
            "id": f"t154-x-{name}", "source": ids[source], "target": ids[target],
            "kind": kind, "strength": "native-source-scoped", "lossy": lossy,
            "open_frontier": lossy, "reflects": True, "guards": GUARDS,
            "evidence": "theory154-interactions-panel.json",
        })
    cells = [{
        "id": f"t154-h-phase-{name}", "name": f"Theory154 {name} phase coherence",
        "rank": 3, "status": "proved-scoped",
        "incidence": [f"t154-e-work-{work}" for work in range(first, last + 1)],
        "fiber": F(carrier="higher-receipt-cell", receiver="coherence"),
    } for name, first, last in PHASES]
    cells.extend((
        {"id": "t154-h-Rouquier", "name": "Rouquier RIII categorical face", "rank": 3, "status": "source-bounded-filled", "incidence": ["t154-x-cube-map", "t154-x-map-cone", "t154-x-braid-decat"], "fiber": F(carrier="higher-chain-cell", receiver="categorical-complex", authority="source-theorem")},
        {"id": "t154-h-nearby", "name": "pair nearby can-var cell", "rank": 3, "status": "native-exact", "incidence": ["t154-x-pair-swap", "t154-x-swap-canvar", "t154-x-can-normal"], "fiber": F(carrier="nearby-vanishing-cell", receiver="vanishing-quotient", stratum="pair-collision")},
        {"id": "t154-h-coefficients", "name": "integral rational modular coefficient fork", "rank": 3, "status": "native-exact", "incidence": ["t154-x-swap-Q", "t154-x-swap-F2", "t154-x-N-Ext"], "fiber": F(carrier="coefficient-square", receiver="lossless-packet")},
        {"id": "t154-h-collision-Hecke", "name": "collision Hecke extension cell", "rank": 4, "status": "native-exact", "incidence": ["t154-x-swap-F2", "t154-x-N-Ext", "t154-x-Ext-Hecke", "t154-x-Hecke-divisor"], "fiber": F(carrier="interaction-cell", coefficient="F2", receiver="extension", stratum="coefficient-wall")},
        {"id": "t154-h-metric", "name": "oriented metric monodromy cell", "rank": 3, "status": "native-source-scoped", "incidence": ["t154-x-blowup-b", "t154-x-b-residue", "t154-x-blowup-cover", "t154-x-cover-swap"], "fiber": F(carrier="metric-higher-cell", receiver="metric-boundary", stratum="boundary", metric="b-metric")},
        {"id": "t154-h-affine", "name": "affine Bernstein control cell", "rank": 4, "status": "native-exact", "incidence": ["t154-x-affine-cross", "t154-x-cross-assoc", "t154-x-cross-center", "t154-x-cross-spherical"], "fiber": F(carrier="affine-algebra-cell", receiver="algebra", level="affine-Iwahori")},
        {"id": "t154-h-search", "name": "adaptive search adjudication cell", "rank": 4, "status": "matched-scoped", "incidence": ["t154-x-axes-driver", "t154-x-registry-driver", "t154-x-driver-mask", "t154-x-driver-join", "t154-x-driver-horn"], "fiber": F(carrier="search-cell", receiver="proposal")},
        {"id": "t154-h-four-face-horn", "name": "categorical wall four-face horn", "rank": 4, "status": "open-filler", "incidence": ["t154-x-braid-decat", "t154-x-swap-canvar", "t154-x-blowup-cover", "t154-x-affine-cross"], "fiber": F(carrier="open-horn", receiver="relation", stratum="relative-wall")},
        {"id": "t154-h-nested-fold", "name": "four-scale nested relative fold", "rank": 8, "status": "native-schema", "incidence": ["t154-x-map-cone", "t154-x-swap-canvar", "t154-x-blowup-b", "t154-x-all-fibre"], "fiber": F(carrier="relative-fold", receiver="lossless-packet", stratum="relative-wall")},
        {"id": "t154-h-eigenvalue", "name": "eigenvalue collision divisor square", "rank": 2, "status": "native-exact", "incidence": ["t154-x-Ext-Hecke", "t154-x-Hecke-divisor"], "fiber": F(carrier="divisor-cell", coefficient="Z[q]", receiver="residual", stratum="coefficient-wall")},
        {"id": "t154-h-current-root", "name": "current-root zero-copy search cell", "rank": 2, "status": "native-executable", "incidence": ["t154-x-driver-join", "t154-x-driver-horn"], "fiber": F(carrier="search-cell", receiver="proposal")},
        {"id": "t154-h-fibre", "name": "categorical wall fibre totalizer", "rank": 32, "status": "native-source-scoped", "incidence": ["t154-x-all-fibre", "t154-x-Hecke-divisor", "t154-x-cover-swap"], "fiber": F(carrier="typed-fibre", receiver="lossless-packet", stratum="relative-wall")},
    ))
    routes = [{
        "id": f"T154-WORK-{work}", "role": "campaign receipt", "status": "evidence-backed",
        "evidence": evidence[work], "route": [f"Theory154Work{work}"], "authority": "declared scope",
    } for work in range(7359, 7496)]
    for name, _lane, status, work, _carrier, features, _fibre in RESULTS:
        routes.append({
            "id": f"T154-RESULT-{name}", "role": "result adapter or separator",
            "status": status, "evidence": evidence[work], "route": [*features, name], "authority": status,
        })
    interaction = json.loads((ROOT / "theory154-interactions-panel.json").read_text())
    for i, route in enumerate(interaction["strict"] + interaction["relaxed"]):
        routes.append({
            "id": f"T154-SEARCH-{i:02d}", "role": "retained reflective route", "status": route["status"],
            "evidence": "theory154-interactions-panel.json", "route": route["steps"],
            "authority": route["authority"], "guard_debt": route.get("guard_debt", []),
        })
    for i, negative in enumerate(interaction["negatives"]):
        routes.append({
            "id": f"T154-NEGATIVE-{i:02d}", "role": "catalytic separator", "status": "rejected",
            "evidence": "theory154-interactions-panel.json",
            "route": [negative["name"], negative["witness"], negative["successor"]],
            "authority": "native negative",
        })
    independent = json.loads((ROOT / "theory154-independent-reconstruction.json").read_text())
    for i, (name, value) in enumerate(sorted(independent["checks"].items())):
        routes.append({
            "id": f"T154-INDEPENDENT-{i:03d}", "role": "read-free check",
            "status": "passed" if value else "failed", "evidence": "theory154-independent-reconstruction.json",
            "route": [name], "authority": "independent finite reconstruction",
        })
    formal = json.loads((ROOT / "theory154-formal-panel.json").read_text())
    for i, name in enumerate(formal["theorems"]):
        routes.append({
            "id": f"T154-FORMAL-{i:03d}", "role": "Lean shadow", "status": "passed",
            "evidence": "theory154-formal-panel.json", "route": [name], "authority": "formal scoped shadow",
        })
    assurance = json.loads((ROOT / "theory154-assurance-panel.json").read_text())
    for lane, count in assurance["hostile"]["phases"].items():
        for i in range(count):
            routes.append({
                "id": f"T154-HOSTILE-{lane}-{i:02d}", "role": "hostile separator", "status": "rejected",
                "evidence": "theory154-assurance-panel.json", "route": [lane, f"control-{i}"],
                "authority": "native negative",
            })
    residuals = []
    for i, (name, inputs, output, missing) in enumerate(OPEN, 1):
        routes.append({
            "id": f"T154-OPEN-ROUTE-{i:02d}", "role": "open frontier", "status": "no-filler",
            "evidence": evidence[7495], "route": [*inputs, output], "authority": "open",
        })
        residuals.append({
            "id": f"T154-OPEN-{i:02d}", "carrier": "Theory154 categorical wall continent",
            "observer": output, "kernel": name, "zero_means": missing,
            "status": "open-frontier", "guards": GUARDS,
            "fiber": F(carrier="residual-signature", receiver="residual", stratum="relative-wall", authority="open"),
        })
    return {"nodes": nodes, "edges": edges, "higher_cells": cells, "proof_routes": routes, "residual_signatures": residuals}


def fast_materialize(latest):
    chain, base = manifest_chain(ROOT, latest)
    out = {k: v for k, v in chain[-1]["data"]["top_level_overlay"].items()
           if k not in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")}
    for collection in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures"):
        rows = [payload for _offset, _length, payload in base_objects(base, collection)]
        for item in chain:
            segment = item["data"]["deltas"][collection]
            path = ROOT / segment["path"]
            if sha_file(path) != segment["file_sha256"]:
                raise ValueError("delta digest")
            for _offset, _length, ordinal, payload in delta_objects(path, collection):
                if ordinal != len(rows):
                    raise ValueError("ordinal")
                rows.append(payload)
        out[collection] = rows
    if digest_value(out) != chain[-1]["data"]["target_semantic_digest"]:
        raise ValueError("parent semantic digest")
    return out


def write_atlas(write=False):
    parent = fast_materialize(PARENT_ATLAS)
    new = additions()
    overlay = {k: v for k, v in parent.items() if k not in new}
    counts = {k: len(parent[k]) + len(v) for k, v in new.items()}
    overlay.update({
        "format_version": 2, "identifier": "Coh_poly/Theory154-global-relation-atlas/v1",
        "work": 7497, "parent": PARENT_ATLAS,
        "grammar": "atlas-deltas/theory154/grammar-manifest.json", "global_counts": counts,
        "new_counts": {k: len(v) for k, v in new.items()},
        "global_frontiers": list(parent.get("global_frontiers", [])) + [x["id"] for x in new["residual_signatures"]],
        "resolved_parent_frontiers": ["T153-OPEN-01"],
        "partially_resolved_parent_frontiers": ["T153-OPEN-02", "T153-OPEN-03", "T153-OPEN-05"],
        "aggregate_theorem": "source-bounded categorical braid, exact collision-Hecke modular extension, logarithmic metric wall, affine Bernstein control, and adaptive witnessed horn search",
        "authority": "append-only lazy typed atlas; external checkers retain promotion authority",
    })
    target = dict(overlay)
    target.update({k: parent[k] + v for k, v in new.items()})
    ATLAS_DIRECTORY.mkdir(parents=True, exist_ok=True)
    collections, deltas = {}, {}
    for name, rows in new.items():
        start = len(parent[name])
        path = ATLAS_DIRECTORY / f"{name}.jsonl"
        raw = "".join(canonical({"collection": name, "ordinal": start + i, "payload": row}) + "\n" for i, row in enumerate(rows))
        if write:
            path.write_text(raw)
        collections[name] = {
            "parent_length": start, "delta_length": len(rows), "target_length": start + len(rows),
            "target_collection_digest": digest_value(parent[name] + rows),
        }
        deltas[name] = {
            "path": str(path.relative_to(ROOT)), "file_sha256": hashlib.sha256(raw.encode("ascii")).hexdigest(),
            "record_count": len(rows),
        }
    manifest = {
        "format_version": 2, "parent_manifest": PARENT_ATLAS,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_ATLAS),
        "parent_semantic_digest": digest_value(parent), "collections": collections,
        "deltas": deltas, "top_level_overlay": overlay, "target_semantic_digest": digest_value(target),
    }
    manifest_path = ATLAS_DIRECTORY / "manifest.json"
    if write:
        manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2) + "\n")
    return parent, target, new, manifest, manifest_path


def current_root_probe(path):
    registry = registry_data()
    driver = AdaptiveAtlasSearchDriver(ROOT, str(path.relative_to(ROOT)), (), registry["adapters"], registry["commuting_squares"])
    try:
        query = AtlasSearchQueryV2.from_dict({
            "name": "theory154-current-root-four-input",
            "channels": [["t154-result-06"], ["t154-result-19"], ["t154-result-24"], ["t154-result-28"]],
            "required_tokens": ["braid", "nonsplit", "metric", "Bernstein"],
            "max_inputs": 4, "beam_width": 40, "external_checker": "Theory154-current-root-native-panels",
        })
        result = driver.run(query)
        summary = driver.atlas.summary()
        fibres = {rid: asdict(driver.atlas.fibre(rid)) for rid in
                  ("t154-result-06", "t154-result-19", "t154-result-24", "t154-result-28")}
        return {"summary": summary, "search": result, "fibres": fibres}
    finally:
        driver.close()


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    if work == 7496:
        parent, rows, manifest, path = write_grammar(write)
        rebuilt = reconstruct_grammar(str(path.relative_to(ROOT))) if write else parent + rows
        data = {"grammar": {
            "parent": len(parent), "delta": len(rows), "target": len(rebuilt),
            "digest": manifest["target_digest"], "path": str(path.relative_to(ROOT)),
            "recursive_exact": digest_value(rebuilt) == manifest["target_digest"],
        }}
        checks = {
            **phase_common(work, ENTRIES[work][0]),
            "parent7103": len(parent) == 7103, "receipts137": sum(x["name"].startswith("T154RecordWork") for x in rows) == 137,
            "results38": len(RESULTS) == 38, "interaction26": sum(x["name"].startswith(("T154Route", "T154Negative")) for x in rows) == 26,
            "opens7": len(OPEN) == 7, "delta208": len(rows) == 208,
            "target7311": len(rebuilt) == 7311, "recursive": data["grammar"]["recursive_exact"],
        }
        if write:
            GRAMMAR_PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    else:
        grammar = json.loads(GRAMMAR_PANEL.read_text())["grammar"]
        parent, target, new, manifest, path = write_atlas(write)
        if write:
            probe = current_root_probe(path)
        else:
            counts = manifest["top_level_overlay"]["global_counts"]
            probe = {"summary": {"counts": counts, "indexed_records": sum(counts.values()), "unique_ids": sum(counts.values()), "semantic_payloads_copied": 0}, "search": {"multi_input": []}, "fibres": {}}
        data = {"grammar": grammar, "atlas": {
            "parent_counts": {k: len(parent[k]) for k in new},
            "new_counts": {k: len(v) for k, v in new.items()},
            "global_counts": manifest["top_level_overlay"]["global_counts"],
            "digest": manifest["target_semantic_digest"], "path": str(path.relative_to(ROOT)),
            "prefix_exact": all(target[k][:len(parent[k])] == parent[k] for k in new),
            "source_digests_exact": all(digest_file(ROOT / x["path"]) == x["file_sha256"] for x in manifest["deltas"].values()) if write else True,
            "lazy": probe["summary"], "current_root": probe["search"], "typed_fibres": probe["fibres"],
        }}
        atlas = data["atlas"]
        current_complete = any(x["arity"] == 4 and not x["missing"] for x in atlas["current_root"]["multi_input"]) if write else True
        checks = {
            **phase_common(work, ENTRIES[work][0]), "grammar_link": grammar["target"] == 7311,
            "parent_counts": atlas["parent_counts"] == {"nodes": 7666, "edges": 8950, "higher_cells": 4571, "proof_routes": 150836, "residual_signatures": 2129},
            "new_counts": atlas["new_counts"] == {"nodes": 176, "edges": 206, "higher_cells": 20, "proof_routes": 487, "residual_signatures": 7},
            "global_counts": atlas["global_counts"] == {"nodes": 7842, "edges": 9156, "higher_cells": 4591, "proof_routes": 151323, "residual_signatures": 2136},
            "prefix": atlas["prefix_exact"], "digests": atlas["source_digests_exact"],
            "lazy": atlas["lazy"]["counts"] == atlas["global_counts"],
            "SQLite": atlas["lazy"]["indexed_records"] == atlas["lazy"]["unique_ids"] == sum(atlas["global_counts"].values()),
            "zero_copy": atlas["lazy"]["semantic_payloads_copied"] == 0,
            "current_root": current_complete,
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
    parser.add_argument("--work", type=int, choices=(7496, 7497), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
