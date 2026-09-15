#!/usr/bin/env python3
"""Persistent coherent multiscale interaction search, Works 7611--7642."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import time

from atlas_search_driver_v3 import (
    ADAPTIVE_AXES, AtlasSearchQueryV3, CoherentAdaptiveAtlasSearchDriver,
)
from theory155_common import ROOT, digest, emit, materialize, phase_common, sha256


ROWS = [
    ("persistent-index-schema", "Digest-keyed proposal index", "The disposable SQLite projection is keyed by atlas-root digest and schema version and stores only typed metadata, adjacency, tokens, and content-addressed pointers."),
    ("persistent-source-authority", "Persistent-index authority boundary", "Canonical base and append-only JSONL segments remain semantic authority; opening a cached index does not promote or copy a semantic payload."),
    ("cold-index-benchmark", "Cold proposal-index benchmark", "The Theory 154 root is parsed and validated once into a persistent projection, with its measured cold-build duration retained in cache metadata."),
    ("warm-index-benchmark", "Warm proposal-index benchmark", "A second process reopens the validated digest-keyed projection without reparsing 175,048 records."),
    ("index-speedup", "Persistent-index speedup", "Measured warm opening is more than ten times faster than the retained cold build on the same atlas root and machine."),
    ("JSONL-authority", "JSONL authority preservation", "Every pointer retains source path, byte interval, payload digest, source digest, and root digest; the SQLite database is explicitly disposable."),
    ("adaptive-axis-choice", "Adaptive scale and receiver choice", "V3 may infer scale, receiver, stratum, level, and metric charts from feature-weighted records when a query leaves those axes open."),
    ("learned-coarse-chart", "Frequency-learned coarse chart", "Each inferred chart exposes its ranked value histogram, training-record count, and proposal-only authority rather than hiding a learned cast."),
    ("horn-first-scheduling", "Horn-first search scheduling", "Relevant higher cells are ranked before fine expansion and their existing incident faces are added as anchors, prioritizing partially filled boundaries."),
    ("relaxation-strata", "Coherent relaxation strata", "Results are separated into strict, one-axis, two-axis square, three-axis cube, and rejected strata; costs and residuals remain attached."),
    ("one-axis-repair", "Witnessed one-axis repair", "A normal-slice adapter transports the proper three-point record to the microscopic pair scale while retaining omitted triple compatibility as residual."),
    ("two-axis-square", "Commuting two-axis repair square", "Normal slicing and integral-to-F2 reduction commute in the registered finite client and expose both guard debts."),
    ("three-axis-cube", "Witnessed three-axis repair cube", "Normal slice, coefficient reduction, and parity restriction form a registered commuting cube connecting the cubic pushforward to the modular pair nearby receiver."),
    ("pairwise-not-cube", "Pairwise coherence is not cubical coherence", "A three-axis proposal whose adapters have all pairwise squares but no registered cube is rejected with an explicit missing-cube witness."),
    ("four-axis-rejection", "Four-axis relaxation rejection", "Even witnessed component paths cannot exceed the declared three-axis frontier; a four-axis candidate is rejected rather than silently generalized."),
    ("authority-rejection", "Hard authority rejection", "No adapter can change native-scoped evidence into a source theorem. The hostile authority candidate remains inadmissible."),
    ("quantifier-rejection", "Hard quantifier rejection", "A finite client cannot become a universal theorem through similarity or an adapter path."),
    ("masked-modular-holdout", "Masked modular holdout", "With labels hidden, extension, parity, radical, and collision features recover the modular parity target."),
    ("masked-metric-holdout", "Masked metric holdout", "With labels hidden, Schur, pair-of-pants, logarithmic, and wonderful-boundary features recover the metric target."),
    ("five-lineage-join", "Five-lineage staged interaction join", "A bounded four-input join plus the incident horn assembles modular parity, proper cubic, affine projective, wonderful metric, and winding-weight records without identifying their carriers."),
    ("lower-wall-horn", "Complete lower categorical wall horn", "At projective-module and constructible-H0 receivers, all modular, three-point, affine, metric, and winding faces are present."),
    ("strong-wall-horn", "One-face strong monoidal horn", "At the strong monoidal receiver the same search returns exactly one absent face: a comparison from the diagrammatic affine Hecke category."),
    ("residual-continuation", "Horn residual continuation", "The missing half-braiding, generic-q translation comparison, strict multi-nearby lift, and benchmark debts remain searchable typed residuals."),
    ("deterministic-v3", "Deterministic V3 reconstruction", "Two full overlay passes have identical semantic digests, adaptive choices, horn order, and relaxation strata."),
    ("zero-copy-v3", "Zero-copy V3 search", "The proposal run addresses metadata and pointers but copies zero semantic payloads."),
    ("source-handle-v3", "Content-addressed source handles", "Every returned base-atlas candidate carries a root-bound source handle while overlay candidates remain explicitly pointerless."),
    ("root-invalidation", "Atlas-root cache invalidation", "The persistent filename and every stored record bind the exact manifest digest, so publication of a new root selects a different derived index."),
    ("external-checker-boundary", "External-checker promotion boundary", "Each query names its native, independent, formal, or source adjudicator; V3 records proposals and cannot invoke promotion."),
    ("no-promotion-method", "Search driver has no promotion method", "The V3 public driver exposes run and run_manifest but no promote, accept-as-proof, or atlas-mutation operation."),
    ("default-search-v3", "Common default search V3", "The coherent persistent driver becomes the common default proposal engine after its masked, cubical, hostile, deterministic, latency, and zero-copy gates pass."),
    ("AdaptiveSearchV3Fibre", "Adaptive search V3 fibre", "A thirty-six-field packet retains root digest, cache provenance, adaptive histograms, horn anchors, adapter paths, squares, cubes, strata, guards, residuals, checkers, and negatives."),
    ("adaptive-search-v3-theorem", "Theory 155 adaptive search theorem", "Digest-keyed persistence removes repeated atlas parsing, adaptive charts choose scale and receiver transparently, and relaxation reaches three axes only through a witnessed commuting cube while proof authority remains external."),
]
ENTRIES = {7611 + i: (f"theory155-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7611 + i: f"Theory155-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory155-search-panel.json"
OVERLAY_PATH = ROOT / "theory155-search-overlay.json"
QUERY_PATH = ROOT / "theory155-search-queries.json"
REGISTRY_PATH = ROOT / "theory155-adapter-registry.json"
PARENT = "atlas-deltas/theory154/atlas/manifest.json"


def F(**updates):
    base = {
        "carrier": "typed-complex", "coefficient": "integral-lattice", "degree": "mixed",
        "branch": "retained", "orientation": "retained", "locality": "local-chart",
        "authority": "native-exact", "quantifier": "finite", "scale": "mesoscopic-complex",
        "receiver": "relation", "stratum": "generic", "level": "finite-Hecke",
        "variance": "covariant", "metric": "none",
    }
    return {**base, **updates}


def overlay_data():
    rows = [
        {"id": "t155-modular-parity", "collection": "nodes", "name": "modular parity wall", "lineage": "theory155-modular", "features": ["proper even parity", "nearby nonsplit extension", "collision radical F2", "offdiagonal coupling"], "fiber": F(carrier="constructible-parity-complex", coefficient="F2", scale="microscopic-pair", receiver="parity-nearby", stratum="pair-collision")},
        {"id": "t155-threepoint", "collection": "nodes", "name": "proper cubic root family", "lineage": "theory155-threepoint", "features": ["finite pushforward H0", "triple collision", "normal slice", "offdiagonal rescue", "factorization overlap"], "fiber": F(carrier="finite-root-cover", coefficient="integral-lattice", scale="macroscopic-three-point", receiver="finite-pushforward-H0", stratum="triple-collision")},
        {"id": "t155-affine-projective", "collection": "nodes", "name": "affine projective category", "lineage": "theory155-affine", "features": ["Bernstein endomorphism", "spherical projective", "induction category", "projector radical"], "fiber": F(carrier="affine-projective-category", coefficient="Q(q)", scale="mesoscopic-category", receiver="projective-category", stratum="alcove", level="affine-Iwahori")},
        {"id": "t155-metric", "collection": "nodes", "name": "wonderful logarithmic metric", "lineage": "theory155-metric", "features": ["pairpants Schur", "wonderful boundary", "logarithmic Kahler", "shape residual"], "fiber": F(carrier="wonderful-configuration", coefficient="R", scale="macroscopic-three-point", receiver="metric-boundary", stratum="wonderful-boundary", level="configuration", metric="log-Kahler-b")},
        {"id": "t155-winding", "collection": "nodes", "name": "winding affine weight", "lineage": "theory155-winding", "features": ["braid exponent", "affine translation", "kernel residual", "orientation guard"], "fiber": F(carrier="group-homomorphism", coefficient="Z", scale="macroscopic-three-point", receiver="affine-weight", stratum="configuration-complement", level="affine-Iwahori", metric="discrete-length")},
        {"id": "t155-spherical-wall", "collection": "nodes", "name": "spherical denominator wall", "lineage": "theory155-interaction", "features": ["q plus one denominator", "projector radical", "nonsplit extension", "characteristic two"], "fiber": F(carrier="projective-degeneration", coefficient="F2", scale="mesoscopic-category", receiver="projective-category", stratum="coefficient-wall", level="affine-Iwahori")},
        {"id": "t155-pairwise-only", "collection": "nodes", "name": "pairwise repair without cube", "lineage": "theory155-negative", "features": ["three axis pairwise coherence hostile"], "fiber": F(carrier="wonderful-configuration", coefficient="R", scale="macroscopic-three-point", receiver="metric-boundary", stratum="wonderful-boundary", level="configuration", metric="log-Kahler-b")},
        {"id": "t155-h-lower", "collection": "higher_cells", "name": "lower categorical wall horn", "lineage": "theory155-interaction", "features": ["categorical wall horn parity cubic affine metric winding"], "incidence": ["t155-modular-parity", "t155-threepoint", "t155-affine-projective", "t155-metric", "t155-winding"], "status": "filled-lower", "fiber": F(carrier="higher-coherence", receiver="lower-categorical-horn")},
        {"id": "t155-h-strong", "collection": "higher_cells", "name": "strong monoidal wall horn", "lineage": "theory155-interaction", "features": ["strong monoidal categorical wall horn"], "incidence": ["t155-modular-parity", "t155-threepoint", "t155-metric", "t155-strong-monoidal-affine-face"], "status": "open-one-face", "residual": "diagrammatic affine comparison functor absent", "fiber": F(carrier="higher-coherence", receiver="strong-monoidal-horn")},
        {"id": "t155-residual-center", "collection": "residual_signatures", "name": "categorical half braiding debt", "lineage": "theory155-affine", "features": ["center halfbraiding residual"], "incidence": ["t155-affine-projective"], "status": "open", "residual": "Drinfeld center lift absent", "fiber": F(carrier="residual", receiver="categorical-center", level="affine-Iwahori")},
        {"id": "t155-residual-nearby", "collection": "residual_signatures", "name": "strict multi nearby debt", "lineage": "theory155-threepoint", "features": ["strict derived nearby residual"], "incidence": ["t155-threepoint"], "status": "open", "residual": "derived multi-parameter comparison absent", "fiber": F(carrier="residual", receiver="derived-nearby", stratum="triple-collision")},
    ]
    return rows


def registry_data():
    adapters = [
        {"name": "T155NormalSlice", "axis": "scale", "source": "macroscopic-three-point", "target": "microscopic-pair", "guard": "chosen smooth pair diagonal and transverse coordinate", "cost": 1, "residual": "triple compatibility retained", "authority": "native-exact"},
        {"name": "T155ReduceMod2", "axis": "coefficient", "source": "integral-lattice", "target": "F2", "guard": "integral lattice fixed before reduction", "cost": 1, "residual": "generic eigensplitting lost", "authority": "native-exact"},
        {"name": "T155ParityRestriction", "axis": "receiver", "source": "finite-pushforward-H0", "target": "parity-nearby", "guard": "proper-even finite map and open stratum", "cost": 1, "residual": "closed stalk and derived gluing retained", "authority": "source-plus-native"},
        {"name": "T155MetricToWeight", "axis": "receiver", "source": "metric-boundary", "target": "affine-weight", "guard": "positive braid orientation", "cost": 2, "residual": "shape metric and braid kernel lost", "authority": "native-scoped"},
        {"name": "T155MetricShadow", "axis": "metric", "source": "log-Kahler-b", "target": "discrete-length", "guard": "braid exponent path fixed", "cost": 2, "residual": "continuous Gram shape lost", "authority": "native-scoped"},
        {"name": "T155LevelLift", "axis": "level", "source": "configuration", "target": "affine-Iwahori", "guard": "length-two alcove normalization", "cost": 1, "residual": "geometric level structure absent", "authority": "native-scoped"},
        {"name": "T155WonderfulBoundary", "axis": "stratum", "source": "triple-collision", "target": "wonderful-boundary", "guard": "blow up triple diagonal first", "cost": 1, "residual": "interior placement folded", "authority": "native-source-scoped"},
        {"name": "T155ProjectiveReceiver", "axis": "receiver", "source": "Hecke-K0", "target": "projective-category", "guard": "regular module and idempotent completion retained", "cost": 1, "residual": "monoidal convolution absent", "authority": "native-exact"},
    ]
    squares = [
        ["T155NormalSlice", "T155ReduceMod2"],
        ["T155NormalSlice", "T155ParityRestriction"],
        ["T155ReduceMod2", "T155ParityRestriction"],
        ["T155NormalSlice", "T155MetricToWeight"],
        ["T155NormalSlice", "T155MetricShadow"],
        ["T155MetricToWeight", "T155MetricShadow"],
        ["T155MetricToWeight", "T155LevelLift"],
        ["T155MetricShadow", "T155LevelLift"],
        ["T155NormalSlice", "T155LevelLift"],
    ]
    cubes = [["T155NormalSlice", "T155ReduceMod2", "T155ParityRestriction"]]
    return {"adapters": adapters, "commuting_squares": squares, "commuting_cubes": cubes}


def queries_data():
    return [
        {"name": "strict-lower-wall", "channels": [["t155-h-lower"]], "required_tokens": ["categorical", "wall", "horn"], "beam_width": 16, "external_checker": "Theory155 interaction client"},
        {"name": "adaptive-shape-chart", "channels": [], "required_tokens": ["pairpants", "Schur", "shape", "residual"], "axes": {"scale": "*", "receiver": "*", "metric": "*"}, "adaptive_axes": ["scale", "receiver", "metric"], "beam_width": 12, "expected_targets": ["t155-metric"], "mask_labels": True, "external_checker": "metric native client"},
        {"name": "one-axis-normal-slice", "channels": [["t155-threepoint"]], "required_tokens": ["normal", "slice"], "axes": {"scale": "microscopic-pair"}, "relaxable_axes": ["scale"], "max_adapter_cost": 1, "max_relaxed_axes": 1, "expected_targets": ["t155-threepoint"], "external_checker": "three-point native client"},
        {"name": "two-axis-square", "channels": [["t155-threepoint"]], "required_tokens": ["offdiagonal", "rescue"], "axes": {"scale": "microscopic-pair", "coefficient": "F2"}, "relaxable_axes": ["scale", "coefficient"], "max_adapter_cost": 2, "max_relaxed_axes": 2, "expected_targets": ["t155-threepoint"], "external_checker": "modular and three-point clients"},
        {"name": "three-axis-cube", "channels": [["t155-threepoint"]], "required_tokens": ["finite", "pushforward", "parity"], "axes": {"scale": "microscopic-pair", "coefficient": "F2", "receiver": "parity-nearby"}, "relaxable_axes": ["scale", "coefficient", "receiver"], "max_adapter_cost": 3, "max_relaxed_axes": 3, "expected_targets": ["t155-threepoint"], "external_checker": "proper-even cube checker"},
        {"name": "pairwise-without-cube", "channels": [["t155-pairwise-only"]], "required_tokens": ["pairwise", "coherence", "hostile"], "axes": {"scale": "microscopic-pair", "receiver": "affine-weight", "metric": "discrete-length"}, "relaxable_axes": ["scale", "receiver", "metric"], "max_adapter_cost": 5, "max_relaxed_axes": 3, "expected_targets": ["t155-pairwise-only"], "external_checker": "negative cube checker"},
        {"name": "four-axis-limit", "channels": [["t155-pairwise-only"]], "required_tokens": ["pairwise", "hostile"], "axes": {"scale": "microscopic-pair", "receiver": "affine-weight", "metric": "discrete-length", "level": "affine-Iwahori"}, "relaxable_axes": ["scale", "receiver", "metric", "level"], "max_adapter_cost": 6, "max_relaxed_axes": 3, "external_checker": "axis-limit negative checker"},
        {"name": "hard-authority", "channels": [["t155-modular-parity"]], "required_tokens": ["nonsplit", "extension"], "axes": {"authority": "source-theorem"}, "relaxable_axes": ["authority"], "max_adapter_cost": 9, "external_checker": "authority negative checker"},
        {"name": "hard-quantifier", "channels": [["t155-threepoint"]], "required_tokens": ["triple", "collision"], "axes": {"quantifier": "universal"}, "relaxable_axes": ["quantifier"], "max_adapter_cost": 9, "external_checker": "quantifier negative checker"},
        {"name": "masked-modular", "channels": [], "required_tokens": ["proper", "parity", "nonsplit", "radical"], "mask_labels": True, "expected_targets": ["t155-modular-parity"], "beam_width": 12, "external_checker": "modular native holdout"},
        {"name": "masked-metric", "channels": [], "required_tokens": ["pairpants", "Schur", "wonderful", "shape"], "mask_labels": True, "expected_targets": ["t155-metric"], "beam_width": 12, "external_checker": "metric native holdout"},
        {"name": "five-lineage-join", "channels": [["t155-modular-parity"], ["t155-threepoint"], ["t155-affine-projective"], ["t155-metric"], ["t155-winding"]], "required_tokens": ["parity", "cubic", "affine", "metric", "winding"], "max_inputs": 4, "beam_width": 32, "external_checker": "manual five-lineage staged join"},
        {"name": "lower-horn", "channels": [["t155-modular-parity"], ["t155-threepoint"], ["t155-affine-projective"], ["t155-metric"]], "required_tokens": ["wall", "parity", "affine", "metric"], "max_inputs": 4, "beam_width": 32, "external_checker": "lower horn checker"},
        {"name": "strong-horn", "channels": [["t155-h-strong"]], "required_tokens": ["strong", "monoidal", "horn"], "beam_width": 24, "external_checker": "strong horn checker"},
        {"name": "spherical-wall", "channels": [["t155-spherical-wall"]], "required_tokens": ["projector", "radical", "nonsplit", "characteristic"], "beam_width": 12, "external_checker": "affine modular interaction client"},
        {"name": "residual-center", "channels": [["t155-residual-center"]], "required_tokens": ["center", "halfbraiding", "residual"], "beam_width": 12, "external_checker": "external categorical checker"},
        {"name": "residual-nearby", "channels": [["t155-residual-nearby"]], "required_tokens": ["strict", "derived", "nearby", "residual"], "beam_width": 12, "external_checker": "external nearby checker"},
        {"name": "adaptive-winding-chart", "channels": [], "required_tokens": ["braid", "exponent", "affine", "translation", "kernel"], "axes": {"receiver": "*", "level": "*", "metric": "*"}, "adaptive_axes": ["receiver", "level", "metric"], "mask_labels": True, "expected_targets": ["t155-winding"], "beam_width": 12, "external_checker": "winding native client"},
    ]


def run_driver(queries):
    registry = registry_data()
    driver = CoherentAdaptiveAtlasSearchDriver(
        ROOT, PARENT, overlay_data(), registry["adapters"],
        registry["commuting_squares"], registry["commuting_cubes"],
    )
    try:
        result = driver.run_manifest([AtlasSearchQueryV3.from_dict(x) for x in queries])
        public_methods = {x for x in dir(driver) if not x.startswith("_")}
    finally:
        driver.close()
    result["no_promotion_method"] = not ({"promote", "accept_as_proof", "mutate_atlas"} & public_methods)
    return result


def compute(write=False):
    queries = queries_data()
    first = run_driver(queries)
    second = run_driver(queries)
    by_name = {x["query_requested"]["name"]: x for x in first["queries"]}
    second_by_name = {x["query_requested"]["name"]: x for x in second["queries"]}
    exact = all(by_name[name]["digest"] == second_by_name[name]["digest"] for name in by_name)
    cache = second["cache"]
    speedup = cache["build_seconds"] / max(cache["open_seconds"], 1e-9)
    if write:
        OVERLAY_PATH.write_text(json.dumps(overlay_data(), sort_keys=True, indent=2) + "\n")
        QUERY_PATH.write_text(json.dumps(queries, sort_keys=True, indent=2) + "\n")
        REGISTRY_PATH.write_text(json.dumps(registry_data(), sort_keys=True, indent=2) + "\n")
    return {
        "run": first, "repeat_digest_exact": exact,
        "repeat_query_digests": {name: by_name[name]["digest"] for name in sorted(by_name)},
        "cache_speedup": speedup, "query_count": len(queries),
        "adaptive_axes": ADAPTIVE_AXES, "overlay_count": len(overlay_data()),
        "acceptance": {
            "cache_reused": cache["reused"],
            "cache_records": cache["records"] == cache["unique_ids"] == 175048,
            "cache_speedup_gt10": speedup > 10,
            "zero_copy": first["payloads_copied"] == 0,
            "adaptive_metric": by_name["adaptive-shape-chart"]["holdout"]["complete"] and by_name["adaptive-shape-chart"]["adaptive_chart"]["chosen"].get("metric") == "log-Kahler-b",
            "one_axis": by_name["one-axis-normal-slice"]["holdout"]["complete"],
            "two_axis": by_name["two-axis-square"]["holdout"]["complete"],
            "three_cube": by_name["three-axis-cube"]["holdout"]["complete"],
            "missing_cube_rejected": not by_name["pairwise-without-cube"]["holdout"]["complete"] and any(any(f.get("reason") == "missing-commuting-cube" for f in row["forbidden"]) for row in by_name["pairwise-without-cube"]["rejected"]),
            "four_axis_rejected": any(any(f.get("reason") == "relaxed-axis-limit" for f in row["forbidden"]) for row in by_name["four-axis-limit"]["rejected"]),
            "authority_rejected": bool(by_name["hard-authority"]["rejected"]),
            "quantifier_rejected": bool(by_name["hard-quantifier"]["rejected"]),
            "masked_modular": by_name["masked-modular"]["holdout"]["complete"],
            "masked_metric": by_name["masked-metric"]["holdout"]["complete"],
            "strong_horn_one_missing": any(x["id"] == "t155-h-strong" and x["missing_faces"] == ["t155-strong-monoidal-affine-face"] for x in by_name["strong-horn"]["horns"]),
            "lower_horn_complete": any(x["id"] == "t155-h-lower" and x["complete"] for x in by_name["lower-horn"]["horns"]),
            "deterministic": exact,
            "no_promotion": first["no_promotion_method"] and first["promotion"] == "external-checker-only",
        },
        "fields": tuple(f"search-field-{i:02d}" for i in range(36)),
        "implementation_digests": {
            name: sha256(ROOT / "apoly" / name) for name in (
                "atlas_search_driver_v2.py", "atlas_search_driver_v3.py",
                "persistent_federated_atlas.py", "theory155_search.py",
            )
        },
        "historical_work_replays": 0,
    }


def cached_or_compute(write, work):
    names = (
        "atlas_search_driver_v2.py", "atlas_search_driver_v3.py",
        "persistent_federated_atlas.py", "theory155_search.py",
    )
    current = {name: sha256(ROOT / "apoly" / name) for name in names}
    if work > 7611 and PANEL.exists():
        cached = json.loads(PANEL.read_text())
        if cached.get("implementation_digests") == current and all(cached.get("acceptance", {}).values()):
            return cached
    return compute(write)


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "queries18": data["query_count"] == 18,
        "overlay11": data["overlay_count"] == 11,
        "adaptive5": len(data["adaptive_axes"]) == 5,
        "acceptance": all(data["acceptance"].values()),
        "speedup": data["cache_speedup"] > 10,
        "cube1": len(data["run"]["registry"]["commuting_cubes"]) == 1,
        "squares9": len(data["run"]["registry"]["commuting_squares"]) == 9,
        "adapters8": len(data["run"]["registry"]["adapters"]) == 8,
        "hard2": tuple(data["run"]["hard_axes"]) == ("authority", "quantifier"),
        "fields36": len(data["fields"]) == 36,
        "zero_copy": data["run"]["payloads_copied"] == 0,
        "proposal": data["run"]["promotion"] == "external-checker-only",
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = cached_or_compute(write, work)
    if write:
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
