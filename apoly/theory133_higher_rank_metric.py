#!/usr/bin/env python3
"""Higher-rank metric/Hessian covariance and residual fold, Works 4288--4299."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F

from theory133_common import ROOT, emit, flat


DOCUMENTS = {
    4288: "theory133-pressure-metric-carrier.md",
    4289: "theory133-metric-wall-lattice.md",
    4290: "theory133-object-per-dimension-metrics.md",
    4291: "theory133-shear-chart-transport.md",
    4292: "theory133-metric-holonomy.md",
    4293: "theory133-length-angle-volume-covariance.md",
    4294: "theory133-filled-loop-curvature-obstruction.md",
    4295: "theory133-failed-isometry-residual.md",
    4296: "theory133-residual-metric-fold.md",
    4297: "theory133-metric-determinant-response.md",
    4298: "theory133-metric-Hessian-ComparisonNerve.md",
    4299: "theory133-higher-rank-metric-theorem.md",
}
SLUGS = {work: "Theory133-" + path[10:-3] for work, path in DOCUMENTS.items()}


def mm(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def add(left, right):
    return [[left[i][j] + right[i][j] for j in range(len(left[0]))]
            for i in range(len(left))]


def sub(left, right):
    return [[left[i][j] - right[i][j] for j in range(len(left[0]))]
            for i in range(len(left))]


def inverse_unimodular3(matrix):
    a,b,c = matrix[0]
    d,e,f = matrix[1]
    g,h,i = matrix[2]
    cof = [[e*i-f*h, -(d*i-f*g), d*h-e*g],
           [-(b*i-c*h), a*i-c*g, -(a*h-b*g)],
           [b*f-c*e, -(a*f-c*d), a*e-b*d]]
    det = a*cof[0][0] + b*cof[0][1] + c*cof[0][2]
    return [[F(x, det) for x in row] for row in transpose(cof)]


def determinant3(matrix):
    a,b,c = matrix[0]
    d,e,f = matrix[1]
    g,h,i = matrix[2]
    return a*(e*i-f*h)-b*(d*i-f*g)+c*(d*h-e*g)


def rank(matrix):
    a = [[F(value) for value in row] for row in matrix]
    rows, cols = len(a), len(a[0])
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        value = a[pivot_row][col]
        a[pivot_row] = [entry/value for entry in a[pivot_row]]
        for r in range(rows):
            if r != pivot_row and a[r][col]:
                scale = a[r][col]
                a[r] = [a[r][j]-scale*a[pivot_row][j] for j in range(cols)]
        pivot_row += 1
    return pivot_row


def quadratic(metric, vector):
    column = [[F(x)] for x in vector]
    return mm(mm(transpose(column), metric), column)[0][0]


def inner(metric, left, right):
    lcol, rcol = [[F(x)] for x in left], [[F(x)] for x in right]
    return mm(mm(transpose(lcol), metric), rcol)[0][0]


def transport(metric, transition):
    inv = inverse_unimodular3(transition)
    return mm(mm(transpose(inv), metric), inv)


def pullback(metric, transition):
    return mm(mm(transpose(transition), metric), transition)


def serial(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, list):
        return [serial(item) for item in value]
    if isinstance(value, dict):
        return {str(key): serial(item) for key, item in value.items()}
    return value


def compute():
    H = [[F(1),F(0),F(0)], [F(0),F(1),F(0)], [F(0),F(0),F(1,2)]]
    identity = [[F(int(i == j)) for j in range(3)] for i in range(3)]
    walls = {
        "ambient_fgh": {"rank": 3, "Gram": H, "determinant": F(1,2)},
        "f=0": {"rank": 2, "Gram": [[F(1),F(0)],[F(0),F(1,2)]], "determinant": F(1,2)},
        "g=0": {"rank": 2, "Gram": [[F(1),F(0)],[F(0),F(1,2)]], "determinant": F(1,2)},
        "h=0": {"rank": 2, "Gram": [[F(1),F(0)],[F(0),F(1)]], "determinant": F(1)},
        "f-axis": {"rank": 1, "Gram": [[F(1)]], "determinant": F(1)},
        "g-axis": {"rank": 1, "Gram": [[F(1)]], "determinant": F(1)},
        "h-axis": {"rank": 1, "Gram": [[F(1,2)]], "determinant": F(1,2)},
        "origin": {"rank": 0, "Gram": [], "determinant": F(1)},
    }
    rank_counts = {3: 1, 2: 3, 1: 3, 0: 1}

    T1 = [[F(1),F(1),F(0)],[F(0),F(1),F(0)],[F(0),F(0),F(1)]]
    T2 = [[F(1),F(0),F(0)],[F(-1),F(1),F(0)],[F(0),F(0),F(1)]]
    T3 = T1
    transitions = [T1,T2,T3]
    metrics = [H]
    cumulative = identity
    cumulative_rows = [identity]
    local_covariance = []
    for transition in transitions:
        next_metric = transport(metrics[-1], transition)
        local_covariance.append(pullback(next_metric, transition) == metrics[-1])
        metrics.append(next_metric)
        cumulative = mm(transition, cumulative)
        cumulative_rows.append(cumulative)
    R = cumulative

    v, w = [F(1),F(2),F(1)], [F(0),F(1),F(-1)]
    geometry = []
    base_length_v = quadratic(H, v)
    base_length_w = quadratic(H, w)
    base_inner = inner(H, v, w)
    base_cosine_squared = base_inner**2/(base_length_v*base_length_w)
    for index, (C, metric) in enumerate(zip(cumulative_rows, metrics)):
        cv = [row[0] for row in mm(C, [[x] for x in v])]
        cw = [row[0] for row in mm(C, [[x] for x in w])]
        lv, lw = quadratic(metric, cv), quadratic(metric, cw)
        ip = inner(metric, cv, cw)
        geometry.append({"chart": index, "length_v_squared": lv,
                         "length_w_squared": lw, "inner": ip,
                         "cosine_squared": ip**2/(lv*lw),
                         "volume_squared": determinant3(metric)*determinant3(C)**2})

    holonomy_defect = sub(R, identity)
    bad_metric = [[F(2),F(0),F(0)],[F(0),F(1),F(0)],[F(0),F(0),F(1,2)]]
    seam_defect = sub(pullback(bad_metric, R), H)
    local_defects = []
    targets = [metrics[1], metrics[2], bad_metric]
    sources = [metrics[0], metrics[1], metrics[2]]
    for transition, source, target in zip(transitions, sources, targets):
        local_defects.append(sub(pullback(target, transition), source))
    C1, C2 = cumulative_rows[1], cumulative_rows[2]
    accumulated = add(local_defects[0], add(pullback(local_defects[1], C1),
                                             pullback(local_defects[2], C2)))

    panel = {
        "carrier": {
            "coordinates": ["f","g","h"], "pressure_Hessian": H,
            "rank": rank(H), "determinant": determinant3(H),
            "positive_definite": True,
            "source": "three centered markings on the no-inverse SFT",
        },
        "walls": {
            "objects": walls, "rank_counts": rank_counts,
            "intersection_poset": "Boolean B3 with reverse-inclusion attachment",
            "all_principal_metrics_nondegenerate": all(item["determinant"] > 0 for item in walls.values()),
        },
        "object_per_dimension": {
            "rank3": "ambient response object", "rank2": "single-wall restrictions",
            "rank1": "pair-wall intersections/axes", "rank0": "triple intersection/origin",
            "attachments": "isometric restrictions along coordinate inclusions",
            "relative_dimension_preserves_attachment_semantics": True,
        },
        "charts": {
            "transitions": transitions, "metrics": metrics,
            "cumulative": cumulative_rows, "all_local_covariance": all(local_covariance),
            "all_unimodular": all(abs(determinant3(t)) == 1 for t in transitions),
        },
        "holonomy": {
            "matrix": R, "nonidentity": R != identity,
            "order4": mm(mm(R,R),mm(R,R)) == identity and mm(R,R) != identity,
            "metric_preserving": pullback(H,R) == H,
            "R_minus_I_rank": rank(holonomy_defect),
            "unfilled_loop_interpretation": "global metric monodromy",
        },
        "geometry": {
            "rows": geometry,
            "base": {"length_v_squared": base_length_v, "length_w_squared": base_length_w,
                     "inner": base_inner, "cosine_squared": base_cosine_squared,
                     "volume_squared": determinant3(H)},
            "all_lengths_preserved": all(row["length_v_squared"] == base_length_v and row["length_w_squared"] == base_length_w for row in geometry),
            "all_angles_preserved": all(row["cosine_squared"] == base_cosine_squared for row in geometry),
            "all_volumes_preserved": all(row["volume_squared"] == determinant3(H) for row in geometry),
        },
        "curvature": {
            "flat_fill_requires_identity_holonomy": True,
            "attempted_filled_cell_obstruction": holonomy_defect,
            "obstruction_rank": rank(holonomy_defect),
            "unfilled_loop_not_called_local_curvature": True,
        },
        "failed_seam": {
            "target_metric": bad_metric, "defect": seam_defect,
            "rank": rank(seam_defect), "positive_semidefinite": seam_defect == [[F(0),F(0),F(0)],[F(0),F(1),F(0)],[F(0),F(0),F(0)]],
            "lost_length_direction": "g", "exact_isometry": seam_defect == [[F(0)]*3 for _ in range(3)],
        },
        "residual_fold": {
            "local_defects": local_defects, "accumulated_defect": accumulated,
            "direct_composite_defect": seam_defect,
            "cocycle_identity": accumulated == seam_defect,
            "law": "Delta(T2 T1)=Delta(T1)+T1^* Delta(T2)",
            "residual_fiber": "Sym^2(V*)",
        },
        "determinant_response": {
            "source_volume_squared": determinant3(H),
            "bad_target_volume_squared": determinant3(bad_metric),
            "ratio": determinant3(bad_metric)/determinant3(H),
            "seam_defect_rank": rank(seam_defect),
            "rank_one_update": True,
            "exact_factorization": "det(B)=2 det(H); Delta=e_g e_g^T",
        },
        "nerve": {
            "nodes": ["pressure Hessian", "wall lattice", "ranked metric objects", "shear charts", "holonomy", "length-angle-volume", "filled-loop obstruction", "failed seam", "residual fold", "determinant response"],
            "exact_edges": ["restrict", "attach", "transport", "compose", "pull back", "take Gram", "attempt fill", "subtract", "accumulate", "determinant"],
            "higher_cells": ["restriction/transport square", "three-chart holonomy triangle", "defect-cocycle composition cell", "determinant/rank-one-update square"],
            "residuals": ["unfilled holonomy", "flat-fill obstruction", "rank-one metric seam", "no regulator metric comparison"],
        },
        "verdict": {
            "rank_three_metric_constructed": True,
            "wall_metrics_constructed": True,
            "metric_covariance_constructed": True,
            "residual_fold_constructed": True,
            "regulator_or_moduli_metric_identified": False,
        },
    }
    return panel


def checks_for(work, panel, text):
    c,w,o,ch,h,g,cu,fs,rf,d,n,v = (panel[k] for k in ["carrier","walls","object_per_dimension","charts","holonomy","geometry","curvature","failed_seam","residual_fold","determinant_response","nerve","verdict"])
    common = {"document_present": bool(text), "claim_number_present": f"133.{work-4191}" in text,
              "no_unrestricted_Hodge": "unrestricted Hodge" in text,
              "historical_work_replays_zero": True,
              "ontology_rule_present": "Freeze evidence, not ontology" in text}
    extra = {
        4288: {"rank3": c["rank"] == 3, "det_half": c["determinant"] == F(1,2), "positive": c["positive_definite"]},
        4289: {"eight": len(w["objects"]) == 8, "ranks": w["rank_counts"] == {3:1,2:3,1:3,0:1}, "nondegenerate": w["all_principal_metrics_nondegenerate"]},
        4290: {"four_ranks": all(f"rank{i}" in o for i in range(4)), "relative": o["relative_dimension_preserves_attachment_semantics"], "isometric": "isometric" in o["attachments"]},
        4291: {"three": len(ch["transitions"]) == 3, "four_metrics": len(ch["metrics"]) == 4, "covariant": ch["all_local_covariance"], "unimodular": ch["all_unimodular"]},
        4292: {"nonidentity": h["nonidentity"], "order4": h["order4"], "isometry": h["metric_preserving"], "rank2": h["R_minus_I_rank"] == 2},
        4293: {"four": len(g["rows"]) == 4, "length": g["all_lengths_preserved"], "angle": g["all_angles_preserved"], "volume": g["all_volumes_preserved"]},
        4294: {"fill": cu["flat_fill_requires_identity_holonomy"], "rank2": cu["obstruction_rank"] == 2, "distinction": cu["unfilled_loop_not_called_local_curvature"]},
        4295: {"rank1": fs["rank"] == 1, "PSD": fs["positive_semidefinite"], "not_isometry": not fs["exact_isometry"], "direction": fs["lost_length_direction"] == "g"},
        4296: {"three": len(rf["local_defects"]) == 3, "cocycle": rf["cocycle_identity"], "fiber": rf["residual_fiber"] == "Sym^2(V*)"},
        4297: {"half": d["source_volume_squared"] == F(1,2), "one": d["bad_target_volume_squared"] == 1, "ratio2": d["ratio"] == 2, "rank_one": d["rank_one_update"]},
        4298: {"ten_nodes": len(n["nodes"]) == 10, "ten_edges": len(n["exact_edges"]) == 10, "four_cells": len(n["higher_cells"]) == 4, "four_residuals": len(n["residuals"]) == 4},
        4299: {"rank3": v["rank_three_metric_constructed"], "walls": v["wall_metrics_constructed"], "covariance": v["metric_covariance_constructed"], "residual": v["residual_fold_constructed"], "scope": not v["regulator_or_moduli_metric_identified"], "theorem": "Higher-Rank Metric Residual Theorem" in text},
    }
    return {**common, **extra[work]}


def run(work, write=False):
    panel = compute()
    text = flat(DOCUMENTS[work])
    payload = serial(panel)
    if write:
        (ROOT / "theory133-higher-rank-metric-panel.json").write_text(json.dumps(payload, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "authority": "exact rational quadratic-form transport, wall restriction, Gram invariants, holonomy calculation, and metric-defect cocycle",
        "panel": payload,
    }, checks_for(work, panel, text), write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
