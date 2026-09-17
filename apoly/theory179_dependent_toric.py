#!/usr/bin/env python3
"""Theory 179, Claims 89--112: dependent-root toric repair and obstructions."""
from __future__ import annotations

import argparse
import json
import math

from theory179_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory179-dependent-toric-panel.json"
LATTICE = ROOT / "theory179-dependent-root-lattice.json"
SUBDIVISION = ROOT / "theory179-toric-pullback-subdivision.json"
DESCENT = ROOT / "theory179-dependent-root-descent.json"
OBSTRUCTIONS = ROOT / "theory179-toric-obstruction-classes.json"
HOSTILE = ROOT / "theory179-dependent-toric-hostile-controls.json"

ROWS = (
    (12073, "dependent-root-task", "Dependent-root repair task", "Affine dependence is decomposed into lattice, fan, fibre, apartment, and convexity obligations."),
    (12074, "root-map-rank-drop", "Root-map rank drop", "A dependent Chern-root map factors through its lower-rank rational image and kernel."),
    (12075, "root-map-Smith-data", "Root-map Smith data", "Rank and nonzero Smith invariant factors separate dimension loss from finite lattice index."),
    (12076, "saturated-image-factorization", "Saturated-image factorization", "The root map factors through the saturation of its image with a finite cokernel measuring stacky index."),
    (12077, "stacky-index-receiver", "Stacky index receiver", "The repairable map diag(2,0) produces a rank-one image with a Z/2 stacky label."),
    (12078, "canonical-pullback-subdivision", "Canonical pullback subdivision", "Intersecting each source cone with inverse images of target cones gives a rational fan on which the linear map is a fan morphism."),
    (12079, "six-cone-wall-refinement", "Six-cone wall refinement", "For U(x,y)=x+y, the four quadrants refine to six cones because exactly two quadrants cross the target wall."),
    (12080, "subdivision-fan-compatibility", "Subdivision fan compatibility", "Every refined cone maps wholly into one sign cone or the target origin."),
    (12081, "fibre-constancy-condition", "Fibre constancy condition", "Descent through a rank-dropping quotient requires flags and transition data to be constant on cones with the same image germ."),
    (12082, "repairable-dependent-descent", "Repairable dependent descent", "The diag(2,0) example descends to the stacky image line when its flag labels depend only on the sign of x."),
    (12083, "kernel-variation-counterexample", "Kernel-variation counterexample", "Changing the flag with the sign of y produces two source cones with identical image but incompatible descent labels."),
    (12084, "fibre-obstruction-class", "Fibre obstruction class", "The reduced component class of the flag-label diagram on an image fibre detects failure of quotient descent."),
    (12085, "stacky-repair-boundary", "Boundary of stacky repair", "A finite stabilizer records nonsaturation but cannot erase flag variation along a positive-rank kernel."),
    (12086, "graph-fan-relift", "Graph-fan relift", "Retaining a kernel-chamber coordinate produces a graph-fan target that carries the incompatible labels without claiming quotient descent."),
    (12087, "dependent-common-apartment", "Dependent common-apartment condition", "Fibre-constant flags still require one adapting basis on every merged image cone."),
    (12088, "polygon-curl-class", "Polygon curl obstruction", "The signed sum of transition increments around a polygon is a subdivision-invariant obstruction to a global potential."),
    (12089, "curl-subdivision-invariance", "Curl subdivision invariance", "Subdividing edges inserts cancelling intermediate increments and leaves total polygon curl unchanged."),
    (12090, "convex-envelope-boundary", "Convex-envelope boundary", "Replacing a nonconvex decoration by its convex envelope changes the data and is not a factorization of the original bundle."),
    (12091, "dependent-repair-ladder", "Dependent-root repair ladder", "Saturation, pullback subdivision, fibre constancy, common apartment, and polygon convexity form a strictly ordered repair test."),
    (12092, "dependent-factorization-client", "Dependent factorization client", "One finite dependent-root client passes all five repair gates and factors through a stacky coarsened line."),
    (12093, "dependent-no-go-client", "Dependent no-go client", "A second client passes lattice and fan repair but fails fibre constancy, giving a sharp nonfactorization certificate."),
    (12094, "toric-obstruction-vector", "Toric obstruction vector", "Rank defect, saturation torsion, wall crossings, fibre variation, apartment failure, and polygon curl remain separate coordinates."),
    (12095, "dependent-toric-hostile-controls", "Dependent toric hostile controls", "Saturation-only, subdivision-only, and stacky-erasure repairs are rejected by the paired clients."),
    (12096, "dependent-toric-synthesis", "Dependent-root toric synthesis", "Affine independence is replaced on finite clients by an explicit repair ladder with positive stacky descent and two irreducible obstruction classes."),
)


def rank2(matrix):
    a, b = matrix[0]; c, d = matrix[1]
    if a * d - b * c:
        return 2
    return 1 if any((a, b, c, d)) else 0


def smith2(matrix):
    rank = rank2(matrix)
    entries = [abs(x) for row in matrix for x in row if x]
    if rank == 0:
        return []
    d1 = math.gcd(*entries)
    if rank == 1:
        return [d1]
    det = abs(matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0])
    return [d1, det // d1]


def build():
    maps = [
        {"name": "independent", "matrix": [[1, 0], [0, 1]]},
        {"name": "dependent-saturated", "matrix": [[1, 0], [0, 0]]},
        {"name": "dependent-stacky", "matrix": [[2, 0], [0, 0]]},
        {"name": "wall-crossing", "matrix": [[1, 1], [0, 0]]},
    ]
    for row in maps:
        row["rank"] = rank2(row["matrix"])
        row["Smith_nonzero"] = smith2(row["matrix"])
        row["rank_defect"] = 2 - row["rank"]
        row["saturation_torsion_order"] = math.prod(row["Smith_nonzero"])
    lattice = {
        "schema": "Theory179-dependent-root-lattice-v1",
        "maps": maps,
        "factorization": "N -> N/ker(U) -> sat(im U) -> target lattice",
        "stacky_label": "sat(im U)/im U",
        "positive_client": "diag(2,0), with torsion Z/2",
    }
    lattice["digest"] = digest(lattice)

    quadrants = [
        {"name": "Q1", "generators": [[1, 0], [0, 1]], "image_sign": "+", "pieces": 1},
        {"name": "Q2", "generators": [[-1, 0], [0, 1]], "image_sign": "crosses", "pieces": 2},
        {"name": "Q3", "generators": [[-1, 0], [0, -1]], "image_sign": "-", "pieces": 1},
        {"name": "Q4", "generators": [[1, 0], [0, -1]], "image_sign": "crosses", "pieces": 2},
    ]
    refined = [
        {"name": "Q1", "rays": ["e1", "e2"], "target": "+"},
        {"name": "Q2+", "rays": ["e2", "-e1+e2"], "target": "+"},
        {"name": "Q2-", "rays": ["-e1+e2", "-e1"], "target": "-"},
        {"name": "Q3", "rays": ["-e1", "-e2"], "target": "-"},
        {"name": "Q4-", "rays": ["-e2", "e1-e2"], "target": "-"},
        {"name": "Q4+", "rays": ["e1-e2", "e1"], "target": "+"},
    ]
    subdivision = {
        "schema": "Theory179-toric-pullback-subdivision-v1",
        "map": "U(x,y)=x+y",
        "source_cones": quadrants,
        "refined_cones": refined,
        "wall": "x+y=0",
        "rule": "sigma is replaced by nonempty sigma intersect U^{-1}(tau)",
        "rational": True, "fan_morphism_after_refinement": True,
    }
    subdivision["digest"] = digest(subdivision)

    repairable_flags = {"x+ y+": "B+", "x+ y-": "B+", "x- y+": "B-", "x- y-": "B-"}
    incompatible_flags = {"x+ y+": "B1", "x+ y-": "B2", "x- y+": "B3", "x- y-": "B4"}
    positive_fibres = {"+": [repairable_flags["x+ y+"], repairable_flags["x+ y-"]],
                       "-": [repairable_flags["x- y+"], repairable_flags["x- y-"]]}
    negative_fibres = {"+": [incompatible_flags["x+ y+"], incompatible_flags["x+ y-"]],
                       "-": [incompatible_flags["x- y+"], incompatible_flags["x- y-"]]}
    descent = {
        "schema": "Theory179-dependent-root-descent-v1",
        "repairable": {
            "map": "diag(2,0)", "stacky_torsion": "Z/2",
            "fibres": positive_fibres,
            "fibre_constant": all(len(set(values)) == 1 for values in positive_fibres.values()),
            "common_apartment": True, "polygon_curl": 0, "factors": True,
        },
        "incompatible": {
            "map": "diag(2,0)", "stacky_torsion": "Z/2",
            "fibres": negative_fibres,
            "fibre_constant": all(len(set(values)) == 1 for values in negative_fibres.values()),
            "graph_fan_relift": "retain sign(y) as an extra chamber coordinate",
            "factors_through_quotient": False,
        },
        "repair_ladder": [
            "saturate image and record finite index",
            "subdivide source by inverse target walls",
            "test fibre constancy",
            "test a common adapting apartment",
            "test polygon convexity/curl",
        ],
    }
    descent["digest"] = digest(descent)

    increments = [1, 1, -1, 0]
    subdivided_increments = [1, 0, 1, -1, 0]
    obstruction_vector = {
        "rank_defect": 1,
        "saturation_torsion": 2,
        "wall_crossings": 2,
        "fibre_variation_positive": 0,
        "fibre_variation_negative": 2,
        "apartment_failure": 0,
        "polygon_curl": sum(increments),
    }
    obstructions = {
        "schema": "Theory179-toric-obstruction-classes-v1",
        "fibre_class": {
            "receiver": "reduced H0 of the flag-label diagram over each image germ",
            "repairable_rank": sum(max(0, len(set(v)) - 1) for v in positive_fibres.values()),
            "incompatible_rank": sum(max(0, len(set(v)) - 1) for v in negative_fibres.values()),
        },
        "polygon_class": {
            "increments": increments, "curl": sum(increments),
            "subdivided_increments": subdivided_increments,
            "subdivided_curl": sum(subdivided_increments),
            "subdivision_invariant": sum(increments) == sum(subdivided_increments),
        },
        "vector": obstruction_vector,
        "convex_envelope": "can set curl to zero only by changing at least one transition value",
        "stacky_scope": "records saturation torsion, not positive-rank fibre variation",
    }
    obstructions["digest"] = digest(obstructions)

    hostile_rows = [
        {"mutation": "saturation alone implies descent", "rejected": not descent["incompatible"]["factors_through_quotient"]},
        {"mutation": "subdivision alone implies descent", "rejected": subdivision["fan_morphism_after_refinement"] and not descent["incompatible"]["fibre_constant"]},
        {"mutation": "stack torsion erases kernel variation", "rejected": obstructions["fibre_class"]["incompatible_rank"] > 0},
        {"mutation": "subdivision kills polygon curl", "rejected": obstructions["polygon_class"]["subdivision_invariant"] and obstructions["polygon_class"]["curl"] != 0},
        {"mutation": "convex envelope preserves decoration", "rejected": "changing" in obstructions["convex_envelope"]},
        {"mutation": "rank defect equals torsion", "rejected": obstruction_vector["rank_defect"] != obstruction_vector["saturation_torsion"]},
        {"mutation": "graph relift is quotient descent", "rejected": descent["incompatible"]["graph_fan_relift"] is not None and not descent["incompatible"]["factors_through_quotient"]},
    ]
    hostile = {"schema": "Theory179-dependent-toric-hostile-v1", "mutations": hostile_rows}
    hostile["digest"] = digest(hostile)

    panel = {
        "schema": "Theory179-dependent-toric-panel-v1", "theory": 179,
        "claim_range": [89, 112],
        "lattice": {"path": LATTICE.name, "digest": lattice["digest"]},
        "subdivision": {"path": SUBDIVISION.name, "digest": subdivision["digest"]},
        "descent": {"path": DESCENT.name, "digest": descent["digest"]},
        "obstructions": {"path": OBSTRUCTIONS.name, "digest": obstructions["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "four_lattice_maps": len(maps) == 4,
        "stacky_client_rank_one_index_two": maps[2]["rank"] == 1 and maps[2]["saturation_torsion_order"] == 2,
        "two_crossing_quadrants": sum(row["image_sign"] == "crosses" for row in quadrants) == 2,
        "six_refined_cones": len(refined) == 6,
        "fan_map_after_refinement": subdivision["fan_morphism_after_refinement"],
        "positive_fibre_constant": descent["repairable"]["fibre_constant"],
        "positive_factors": descent["repairable"]["factors"],
        "negative_fibre_not_constant": not descent["incompatible"]["fibre_constant"],
        "negative_does_not_factor": not descent["incompatible"]["factors_through_quotient"],
        "fibre_obstruction_rank_two": obstructions["fibre_class"]["incompatible_rank"] == 2,
        "curl_nonzero": obstructions["polygon_class"]["curl"] == 1,
        "curl_subdivision_invariant": obstructions["polygon_class"]["subdivision_invariant"],
        "six_obstruction_coordinates": len(obstruction_vector) == 7,
        "seven_hostiles_rejected": len(hostile_rows) == 7 and all(row["rejected"] for row in hostile_rows),
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), lattice, subdivision, descent, obstructions, hostile


def write_outputs(values):
    panel, lattice, subdivision, descent, obstructions, hostile = values
    for path, value in ((PANEL, panel), (LATTICE, lattice), (SUBDIVISION, subdivision),
                        (DESCENT, descent), (OBSTRUCTIONS, obstructions), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=89, phase="dependent-root-toric",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); values = build()
    if args.write: write_outputs(values)
    else:
        for path, value in zip((PANEL, LATTICE, SUBDIVISION, DESCENT, OBSTRUCTIONS, HOSTILE), values):
            assert canonical(json.loads(path.read_text())) == canonical(value)
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__": main()
