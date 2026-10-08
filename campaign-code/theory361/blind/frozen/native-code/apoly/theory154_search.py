#!/usr/bin/env python3
"""Adaptive common-atlas search campaign, Works 7453--7480."""
from __future__ import annotations

import argparse
import json

from atlas_search_driver_v2 import AdaptiveAtlasSearchDriver, AXES, HARD_AXES
from theory154_common import ROOT, digest, emit, materialize, phase_common


ROWS = [
    ("search-v2-schema", "Common atlas search v2 schema", "The common proposal driver adds scale, receiver, stratum, level, variance, and metric to the eight inherited typing axes while preserving immutable atlas handles."),
    ("fourteen-axis-index", "Fourteen-axis search index", "All fourteen axes are first-class metadata coordinates. Missing coordinates remain unspecified rather than silently matching every query."),
    ("adapter-registry", "Directed adapter registry", "Eleven finite adapters record source, target, axis, guard, integer cost, residual, and authority."),
    ("adapter-witnesses", "Witnessed relaxation", "Every admitted mismatch carries the complete directed adapter path; no raw mismatch count can waive a type guard."),
    ("hard-search-axes", "Hard authority and quantifier axes", "Authority and quantifier cannot be relaxed by the search driver, even when a candidate has maximal lexical score."),
    ("commuting-repair-squares", "Commuting repair squares", "A two-axis relaxation is admitted only when the registry explicitly declares the two first-step adapters independent."),
    ("zero-copy-v2", "Zero-copy v2 search", "The driver reads SQLite metadata and content-addressed pointers but copies no semantic atlas payload."),
    ("finite-current-overlay", "Finite current-campaign overlay", "The immutable Theory 153 root is searched together with a finite Theory 154 overlay containing categorical, collision, metric, affine, interaction, horn, and residual records."),
    ("coarse-index-stage", "Adaptive coarse index stage", "The first stage retrieves typed feature, route, guard, and optional label matches plus local neighborhoods of explicit anchors."),
    ("fine-chart-stage", "Adaptive fine chart stage", "The second stage expands one local incidence neighborhood around the coarse beam before re-ranking."),
    ("adaptive-beam", "Adaptive deterministic beam", "The beam orders admissibility, missing features, adapter cost, seeding, score, and identifier deterministically."),
    ("four-input-join", "Bounded four-input join", "The driver composes at most four channel representatives and finds a categorical--collision--metric--affine candidate without materializing the atlas."),
    ("horn-search", "Rank-skipping horn search", "Higher-cell incidence is queried directly; a three-of-four boundary returns the missing face rather than pretending the horn is filled."),
    ("residual-search", "Residual-guided continuation", "Open, rejected, partial, and residual-signature records adjacent to retained candidates become explicit follow-up obligations."),
    ("masked-label-mode", "Masked-label search mode", "Holdout mode removes name, lineage, and carrier tokens from ranking while retaining typed features, routes, guards, and incidence."),
    ("masked-categorical-holdout", "Masked categorical holdout", "A hidden Rouquier braid target is recovered from tensor-cube, homotopy, cone, and Hecke-shadow features without its label."),
    ("masked-collision-holdout", "Masked collision holdout", "A hidden characteristic-two bridge is recovered from nilpotent, nonsplit extension, monodromy, and Hecke features."),
    ("masked-metric-holdout", "Masked metric holdout", "A hidden oriented-wall target is recovered from boundary phase, deck action, b-metric, and renormalized residue features."),
    ("strict-search-baseline", "Strict search baseline", "Exact-axis queries recover native categorical, collision, metric, and affine controls without adapter debt."),
    ("one-axis-search", "One-axis witnessed relaxation", "Categorical-complex to Hecke-K0 receiver change is admitted only through the decategorification witness."),
    ("two-axis-search", "Two-axis witnessed relaxation", "Integral nearby states reach the modular vanishing receiver through commuting coefficient-reduction and vanishing-quotient witnesses."),
    ("current-root-interface", "Current-root search interface", "The same driver accepts any append-only atlas manifest; Theory 154 publication will be followed by an actual current-root smoke query."),
    ("deterministic-reconstruction", "Deterministic search reconstruction", "Two fresh runs over the same root, overlay, registry, and query manifest have identical digests."),
    ("hostile-authority-ablation", "Hostile authority ablation", "A query demanding native-exact authority rejects a source-plus-native candidate; score cannot repair the hard axis."),
    ("negative-path-retention", "Negative path retention", "Rejected casts and residual neighbors remain visible with reason and successor disposition."),
    ("matched-search-ablation", "Matched v2 search ablation", "Masked recovery, four-input composition, one-face horn discovery, witnessed two-axis repair, zero-copy behavior, determinism, and hard-axis rejection all pass together."),
    ("default-search-v2", "Default proposal driver v2 decision", "The matched ablation promotes v2 only as the default proposal interface; v1 remains reproducible and external checkers retain all proof authority."),
    ("adaptive-horn-search-theorem", "Theory 154 adaptive horn-search theorem", "A zero-copy fourteen-axis driver performs deterministic coarse-to-fine strict, witnessed-relaxed, four-input, residual, and horn search with masked-label and hostile controls, but cannot promote a candidate."),
]
ENTRIES = {7453 + i: (f"theory154-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7453 + i: f"Theory154-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory154-search-panel.json"
OVERLAY_PATH = ROOT / "theory154-search-overlay.json"
REGISTRY_PATH = ROOT / "theory154-adapter-registry.json"
QUERY_PATH = ROOT / "theory154-search-queries.json"
PARENT_MANIFEST = "atlas-deltas/theory153/atlas/manifest.json"


BASE_FIBRE = {
    "degree": "mixed", "branch": "none", "orientation": "retained",
    "locality": "local-chart", "quantifier": "finite", "variance": "covariant",
}


def fibre(**updates):
    return {**BASE_FIBRE, **updates}


def overlay_rows():
    rows = [
        {"id": "t154-hidden-categorical", "collection": "nodes", "name": "Hidden categorical target", "lineage": "theory154-categorical", "features": ["tensor cube", "Reidemeister homotopy", "contractible cone", "Hecke shadow", "A2 braid"], "fiber": fibre(carrier="Soergel-complex", coefficient="Q[q]", authority="source-plus-native", scale="mesoscopic-complex", receiver="categorical-complex", stratum="generic", level="finite-Hecke", metric="none")},
        {"id": "t154-hecke-shadow", "collection": "nodes", "name": "Hecke decategorified shadow", "lineage": "theory154-categorical", "features": ["Hecke shadow", "A2 braid", "q cubed", "six basis", "decategorification"], "fiber": fibre(carrier="Hecke-algebra", coefficient="Q[q]", authority="native-exact", scale="mesoscopic-complex", receiver="Hecke-K0", stratum="generic", level="finite-Hecke", metric="none")},
        {"id": "t154-collision-integral", "collection": "nodes", "name": "Integral pair nearby lattice", "lineage": "theory154-collision", "features": ["pair collision", "nearby module", "swap monodromy", "integral lattice", "vanishing quotient"], "fiber": fibre(carrier="monodromy-module", coefficient="integral-lattice", authority="native-exact", scale="microscopic-slice", receiver="nearby-module", stratum="pair-collision", level="finite-Hecke", metric="none")},
        {"id": "t154-hidden-char2-bridge", "collection": "nodes", "name": "Hidden modular target", "lineage": "theory154-collision", "features": ["nilpotent radical", "nonsplit extension", "modular collision", "Hecke adapter", "monodromy", "vanishing"], "fiber": fibre(carrier="extension-module", coefficient="F2", authority="native-exact", scale="microscopic-slice", receiver="vanishing-quotient", stratum="pair-collision", level="finite-Hecke", metric="none")},
        {"id": "t154-hidden-metric-wall", "collection": "nodes", "name": "Hidden wall metric target", "lineage": "theory154-metric", "features": ["oriented boundary", "phase", "deck action", "b metric", "renormalized residue", "infinite distance"], "fiber": fibre(carrier="oriented-blowup", coefficient="R", authority="native-source-scoped", scale="microscopic-slice", receiver="metric-boundary", stratum="boundary", level="none", metric="b-metric")},
        {"id": "t154-affine-control", "collection": "nodes", "name": "Affine Bernstein control", "lineage": "theory154-affine", "features": ["affine translation", "Bernstein center", "spherical numerator", "Iwahori", "Laurent weight"], "fiber": fibre(carrier="affine-Hecke-algebra", coefficient="Q[q]", authority="native-exact", scale="mesoscopic-complex", receiver="algebra", stratum="alcove", level="affine-Iwahori", metric="none")},
        {"id": "t154-macro-family", "collection": "nodes", "name": "Macroscopic collision family", "lineage": "theory154-factorization", "features": ["three point family", "factorization", "Ran collision", "pair normal slice"], "fiber": fibre(carrier="factorization-family", coefficient="integral-lattice", authority="source-bounded", scale="macroscopic-family", receiver="family", stratum="disjoint", level="none", metric="Euclidean-degenerate")},
    ]
    edge_specs = (
        ("t154-face-braid", "categorical braid face", ["tensor homotopy", "braid face", "interaction horn"], "native-exact"),
        ("t154-face-nearby", "nearby collision face", ["nearby cycle", "collision face", "interaction horn"], "native-exact"),
        ("t154-face-metric", "metric boundary face", ["b metric", "boundary face", "interaction horn"], "native-exact"),
        ("t154-face-affine", "affine categorical filler", ["affine category", "missing face", "interaction horn"], "heuristic"),
    )
    for rid, name, features, authority in edge_specs:
        rows.append({"id": rid, "collection": "edges", "name": name, "lineage": "theory154-interaction", "features": features, "fiber": fibre(carrier="typed-morphism", coefficient="integral-lattice", authority=authority, scale="mesoscopic-complex", receiver="relation", stratum="pair-collision", level="finite-Hecke", metric="none")})
    rows.extend([
        {"id": "t154-horn-four-face", "collection": "higher_cells", "name": "Four-face categorical wall horn", "lineage": "theory154-interaction", "features": ["rank skipping", "interaction horn", "four faces"], "incidence": ["t154-face-braid", "t154-face-nearby", "t154-face-metric", "t154-face-affine"], "status": "open-filler", "residual": "affine categorical face absent", "fiber": fibre(carrier="typed-morphism", coefficient="integral-lattice", authority="native-exact", scale="mesoscopic-complex", receiver="relation", stratum="pair-collision", level="finite-Hecke", metric="none")},
        {"id": "t154-residual-normalization", "collection": "residual_signatures", "name": "Normalization nearby residual", "lineage": "theory154-collision", "features": ["normalization", "vanishing rank", "base change debt"], "status": "open-frontier", "zero_means": "comparison theorem still required", "incidence": ["t154-face-nearby"], "fiber": fibre(carrier="residual", coefficient="integral-lattice", authority="native-exact", scale="microscopic-slice", receiver="vanishing-quotient", stratum="pair-collision", level="finite-Hecke", metric="none")},
        {"id": "t154-residual-category", "collection": "residual_signatures", "name": "Affine category residual", "lineage": "theory154-affine", "features": ["affine category", "Iwahori", "categorical debt"], "status": "open-frontier", "zero_means": "affine Hecke category not constructed", "incidence": ["t154-face-affine"], "fiber": fibre(carrier="residual", coefficient="Q[q]", authority="native-exact", scale="mesoscopic-complex", receiver="relation", stratum="alcove", level="affine-Iwahori", metric="none")},
    ])
    return rows


def registry_data():
    adapters = [
        {"name": "T154Decategorify", "axis": "receiver", "source": "categorical-complex", "target": "Hecke-K0", "guard": "fixed grading and alternating K0 convention", "cost": 1, "residual": "extension and homotopy data forgotten", "authority": "source-plus-native"},
        {"name": "T154TraceReceiver", "axis": "receiver", "source": "categorical-complex", "target": "trace", "guard": "trace functor and finiteness fixed", "cost": 1, "residual": "trace is not faithful", "authority": "source-bounded"},
        {"name": "T154VanishingQuotient", "axis": "receiver", "source": "nearby-module", "target": "vanishing-quotient", "guard": "specialization line retained", "cost": 1, "residual": "invariant nearby line forgotten", "authority": "native-exact"},
        {"name": "T154ReduceMod2", "axis": "coefficient", "source": "integral-lattice", "target": "F2", "guard": "integral swap lattice fixed before reduction", "cost": 1, "residual": "rational eigensplitting collapses", "authority": "native-exact"},
        {"name": "T154NormalSlice", "axis": "scale", "source": "macroscopic-family", "target": "microscopic-slice", "guard": "smooth pairwise diagonal and chosen transverse coordinate", "cost": 2, "residual": "triple-collision compatibility omitted", "authority": "source-plus-native"},
        {"name": "T154ScaleFold", "axis": "scale", "source": "microscopic-slice", "target": "mesoscopic-complex", "guard": "relative boundary packet retained", "cost": 1, "residual": "pointwise placement folded", "authority": "native-scoped"},
        {"name": "T154ScaleCoarsen", "axis": "scale", "source": "mesoscopic-complex", "target": "macroscopic-family", "guard": "schema incidence retained", "cost": 1, "residual": "local homotopies folded", "authority": "native-scoped"},
        {"name": "T154BoundarySpecialize", "axis": "stratum", "source": "disjoint", "target": "pair-collision", "guard": "nearby specialization and normal direction fixed", "cost": 2, "residual": "vanishing cycle", "authority": "source-bounded"},
        {"name": "T154RealBlowup", "axis": "metric", "source": "Euclidean-degenerate", "target": "b-metric", "guard": "oriented boundary defining function chosen", "cost": 1, "residual": "ordinary Euclidean completion changed", "authority": "source-plus-native"},
        {"name": "T154LevelInclusion", "axis": "level", "source": "finite-Hecke", "target": "affine-Iwahori", "guard": "Bernstein rank-one control only", "cost": 2, "residual": "affine categorical lift absent", "authority": "native-scoped"},
        {"name": "T154BranchLift", "axis": "branch", "source": "principal", "target": "logarithm-cover", "guard": "path and base point fixed", "cost": 1, "residual": "deck integer retained", "authority": "native-source-scoped"},
    ]
    squares = [
        ["T154Decategorify", "T154ReduceMod2"],
        ["T154ReduceMod2", "T154VanishingQuotient"],
        ["T154NormalSlice", "T154VanishingQuotient"],
        ["T154NormalSlice", "T154RealBlowup"],
        ["T154BoundarySpecialize", "T154RealBlowup"],
        ["T154Decategorify", "T154LevelInclusion"],
    ]
    return {"adapters": adapters, "commuting_squares": squares}


def queries():
    return [
        {"name": "strict-categorical", "channels": [["t154-hidden-categorical"]], "required_tokens": ["tensor", "homotopy", "Hecke"], "axes": {"authority": "source-plus-native", "quantifier": "finite", "receiver": "categorical-complex"}, "external_checker": "Rouquier-Elias-Krasner-source-plus-native-Hecke"},
        {"name": "strict-collision", "channels": [["t154-hidden-char2-bridge"]], "required_tokens": ["nilpotent", "extension", "monodromy"], "axes": {"authority": "native-exact", "quantifier": "finite", "coefficient": "F2"}, "external_checker": "finite-F2-matrix-and-module-checker"},
        {"name": "strict-metric", "channels": [["t154-hidden-metric-wall"]], "required_tokens": ["phase", "metric", "residue"], "axes": {"authority": "native-source-scoped", "quantifier": "finite", "metric": "b-metric"}, "external_checker": "polar-and-b-metric-checker"},
        {"name": "strict-affine", "channels": [["t154-affine-control"]], "required_tokens": ["affine", "Bernstein", "spherical"], "axes": {"authority": "native-exact", "quantifier": "finite", "level": "affine-Iwahori"}, "external_checker": "Bernstein-normal-form-checker"},
        {"name": "receiver-relaxation", "channels": [["t154-hidden-categorical"]], "required_tokens": ["tensor", "Hecke"], "axes": {"authority": "source-plus-native", "quantifier": "finite", "receiver": "Hecke-K0"}, "relaxable_axes": ["receiver"], "max_adapter_cost": 1, "external_checker": "graded-K0-checker"},
        {"name": "coefficient-relaxation", "channels": [["t154-collision-integral"]], "required_tokens": ["collision", "monodromy"], "axes": {"authority": "native-exact", "quantifier": "finite", "coefficient": "F2"}, "relaxable_axes": ["coefficient"], "max_adapter_cost": 1, "external_checker": "integral-lattice-reduction-checker"},
        {"name": "two-axis-modular-vanishing", "channels": [["t154-collision-integral"]], "required_tokens": ["nearby", "vanishing", "collision"], "axes": {"authority": "native-exact", "quantifier": "finite", "coefficient": "F2", "receiver": "vanishing-quotient"}, "relaxable_axes": ["coefficient", "receiver"], "max_adapter_cost": 2, "external_checker": "mod2-can-var-checker"},
        {"name": "normal-slice-relaxation", "channels": [["t154-macro-family"]], "required_tokens": ["factorization", "collision", "normal"], "axes": {"authority": "source-bounded", "quantifier": "finite", "scale": "microscopic-slice"}, "relaxable_axes": ["scale"], "max_adapter_cost": 2, "external_checker": "transverse-normal-slice-checker"},
        {"name": "four-input-wall", "channels": [["t154-hidden-categorical"], ["t154-hidden-char2-bridge"], ["t154-hidden-metric-wall"], ["t154-affine-control"]], "required_tokens": ["homotopy", "nilpotent", "residue", "Bernstein"], "max_inputs": 4, "beam_width": 40, "external_checker": "four-client-totalizer"},
        {"name": "one-face-horn", "channels": [["t154-face-braid"], ["t154-face-nearby"], ["t154-face-metric"]], "required_tokens": ["interaction", "horn", "face"], "axes": {"authority": "native-exact", "quantifier": "finite"}, "max_inputs": 3, "external_checker": "higher-incidence-boundary-checker"},
        {"name": "masked-categorical", "channels": [], "required_tokens": ["tensor", "Reidemeister", "contractible", "Hecke"], "mask_labels": True, "expected_targets": ["t154-hidden-categorical"], "external_checker": "masked-holdout-adjudicator"},
        {"name": "masked-char2", "channels": [], "required_tokens": ["nilpotent", "nonsplit", "Hecke", "monodromy"], "mask_labels": True, "expected_targets": ["t154-hidden-char2-bridge"], "external_checker": "masked-holdout-adjudicator"},
        {"name": "masked-metric", "channels": [], "required_tokens": ["phase", "deck", "metric", "residue"], "mask_labels": True, "expected_targets": ["t154-hidden-metric-wall"], "external_checker": "masked-holdout-adjudicator"},
        {"name": "hostile-authority", "channels": [["t154-hidden-categorical"]], "required_tokens": ["tensor", "homotopy", "Hecke"], "axes": {"authority": "native-exact", "quantifier": "finite"}, "relaxable_axes": ["authority"], "max_adapter_cost": 99, "external_checker": "hard-axis-rejection-checker"},
    ]


def execute():
    overlay = overlay_rows()
    registry = registry_data()
    query_rows = queries()
    driver = AdaptiveAtlasSearchDriver(ROOT, PARENT_MANIFEST, overlay, registry["adapters"], registry["commuting_squares"])
    try:
        first = driver.run_manifest(query_rows)
        # A second complete query pass over the same immutable metadata index
        # checks determinism without rebuilding the 174k-record disposable
        # index.  No result cache is consulted by run_manifest.
        second = driver.run_manifest(query_rows)
    finally:
        driver.close()
    by_name = {x["query"]["name"]: x for x in first["queries"]}
    four = by_name["four-input-wall"]
    horn = by_name["one-face-horn"]
    two = by_name["two-axis-modular-vanishing"]
    hostile = by_name["hostile-authority"]
    masked = [by_name[x] for x in ("masked-categorical", "masked-char2", "masked-metric")]
    acceptance = {
        "axes14": len(first["axes"]) == 14 and tuple(first["hard_axes"]) == HARD_AXES,
        "registry11": len(first["registry"]["adapters"]) == 11,
        "zero_copy": first["payloads_copied"] == second["payloads_copied"] == 0,
        "deterministic": first["digest"] == second["digest"],
        "masked_three": all(x["holdout"]["complete"] for x in masked),
        "four_input": any(x["arity"] == 4 and not x["missing"] for x in four["multi_input"]),
        "horn_one_missing": any(x["missing_faces"] == ["t154-face-affine"] for x in horn["horns"]),
        "two_axis_witnessed": any({w["name"] for w in x["adapter_witnesses"]} == {"T154ReduceMod2", "T154VanishingQuotient"} for x in two["adapter_relaxed"]),
        "hard_authority_rejected": any(any(y.get("axis") == "authority" for y in x["forbidden"]) for x in hostile["rejected"]),
        "residual_followups": sum(len(x["residual_followups"]) for x in first["queries"]) > 0,
        "proposal_only": first["promotion"] == "external-checker-only" and all(x["promotion"] == "forbidden-to-driver" for x in first["queries"]),
        "current_root_interface": "manifest" in first and first["manifest"] == PARENT_MANIFEST,
    }
    return {
        "run": first, "repeat_digest": second["digest"], "overlay_count": len(overlay),
        "query_count": len(query_rows), "acceptance": acceptance,
        "default_driver": all(acceptance.values()),
        "current_root_smoke_pending": "atlas-deltas/theory154/atlas/manifest.json",
        "historical_work_replays": 0,
    }


def checks(work, data):
    a = data["acceptance"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "axes14": a["axes14"], "registry11": a["registry11"],
        "overlay14": data["overlay_count"] == 14,
        "queries14": data["query_count"] == 14,
        "zero_copy": a["zero_copy"], "deterministic": a["deterministic"],
        "masked3": a["masked_three"], "arity4": a["four_input"],
        "horn": a["horn_one_missing"], "two_axis": a["two_axis_witnessed"],
        "authority": a["hard_authority_rejected"], "residuals": a["residual_followups"],
        "proposal": a["proposal_only"], "interface": a["current_root_interface"],
        "default": data["default_driver"], "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    if work == min(ENTRIES) or not PANEL.exists():
        data = execute()
    else:
        data = json.loads(PANEL.read_text())
    if write:
        if work == min(ENTRIES):
            OVERLAY_PATH.write_text(json.dumps(overlay_rows(), sort_keys=True, indent=2) + "\n")
            REGISTRY_PATH.write_text(json.dumps(registry_data(), sort_keys=True, indent=2) + "\n")
            QUERY_PATH.write_text(json.dumps(queries(), sort_keys=True, indent=2) + "\n")
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
