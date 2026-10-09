"""Exact finite circulation/2-cell receivers and guarded Hilbert folds.

Native means supplied admitted CW cells, not a provenance theorem. Signed
chain fillers are weaker than directed pastings. No automatic promotions.
Run this module to emit its reproducible advisory receipt on stdout.
"""
from __future__ import annotations

import json
from hashlib import sha256
from pathlib import Path

import sympy as s

from theory293_circulation import graph, path_lifting_condition


BASELINE = "096b55280bbcbda2765acd6cb04b03d8f07b446e"


def _zero(matrix):
    return all(s.simplify(x) == 0 for x in matrix)


def exact_matrix(value):
    if not isinstance(value, s.MatrixBase) or value.free_symbols or value.atoms(s.Float):
        raise ValueError("an exact numeric matrix is required")
    if any(x.is_real is not True for x in value):
        raise ValueError("this finite receiver uses real coefficients")
    return s.ImmutableMatrix(value)


def selfadjoint(value):
    value = exact_matrix(value)
    if value.rows != value.cols or not _zero(value - value.T):
        raise ValueError("selfadjoint Hilbert operator required")
    return value


def spectrum(value):
    value = selfadjoint(value)
    return {str(s.simplify(e)): int(m) for e, m in value.eigenvals().items()}


def polygon(n, cell="none", multiple=1, cell_weight=1):
    """Two forward routes, not a directed loop; optionally attach a CW disk.

    multiple > 1 is a degree-m cellular attachment, not an ordinary directed
    comparison. Weight is the squared norm of the integral 2-cell basis.
    """
    if type(n) is not int or n not in (4, 5):
        raise ValueError("square or pentagon only")
    if cell not in ("none", "native", "formal"):
        raise ValueError("cell must be none, native or formal")
    if type(multiple) is not int or multiple < 1:
        raise ValueError("positive integral attaching degree")
    weight = s.sympify(cell_weight)
    if weight.is_Rational is not True or weight <= 0:
        raise ValueError("positive rational 2-cell metric")
    edges = [(0, 1), (1, n - 1), (0, 2)] + [(k, k + 1) for k in range(2, n - 1)]
    d1 = s.zeros(n, n)
    for k, (a, b) in enumerate(edges):
        d1[a, k], d1[b, k] = -1, 1
    boundary = s.Matrix([1, 1] + [-1] * (n - 2))
    # A proposal is never installed into the native chain differential.
    d2 = multiple * boundary if cell == "native" else s.zeros(n, 0)
    d2_adjoint = d2.T / weight if d2.cols else s.zeros(0, n)
    assert _zero(d1 * d2)
    return {"n": n, "edges": edges, "routes": [[0, 1], list(range(2, n))],
            "boundary": boundary, "d1": d1, "d2": d2,
            "L0": d1 * d1.T, "L1": d1.T * d1 + d2 * d2_adjoint,
            "L2": d2_adjoint * d2, "cell_status": cell,
            "attaching_degree": multiple, "cell_weight": weight,
            "integral_H1": ("Z" if cell != "native" else
                            ("0" if multiple == 1 else f"Z/{multiple}")),
            "native_comparison": cell == "native" and multiple == 1}


def _incidence(vertices, edges):
    indices = {v: i for i, v in enumerate(vertices)}
    out = s.zeros(len(vertices), len(edges))
    for j, edge in enumerate(edges.values()):
        out[indices[edge["source"]], j] -= 1
        out[indices[edge["target"]], j] += 1
    return out


def _history(word, edges):
    if type(word) is not list or not word or any(type(e) is not str or e not in edges for e in word):
        raise ValueError("a nonempty addressed native history is required")
    for left, right in zip(word, word[1:]):
        if edges[left]["target"] != edges[right]["source"]:
            raise ValueError("history is not composable")
    return edges[word[0]]["source"], edges[word[-1]]["target"]


def _word_chain(word, edge_ids):
    index = {edge: i for i, edge in enumerate(edge_ids)}
    out = s.zeros(len(index), 1)
    for edge in word:
        out[index[edge]] += 1
    return out


def comparison_fold(n=4, repair=False):
    """Two sheets with bidirectional vertical fibres, but only one face.

    This is deliberately stronger than a disconnected-sheet counterexample:
    native edge transport and one native preimage of the quotient cell exist.
    They still cannot fill the prescribed second-sheet boundary.
    """
    p = polygon(n)
    vertices = [f"{i}:{sheet}" for sheet in range(2) for i in range(n)]
    qedges = [{"id": f"e{k}", "source": str(a), "target": str(b)}
              for k, (a, b) in enumerate(p["edges"])]
    edges = [{"id": f"e{k}:{sheet}", "source": f"{a}:{sheet}",
              "target": f"{b}:{sheet}", "image": f"e{k}", "authority": "native"}
             for sheet in range(2) for k, (a, b) in enumerate(p["edges"])]
    edges += [{"id": f"v{i}:{sheet}", "source": f"{i}:{sheet}",
               "target": f"{i}:{1-sheet}", "image": None, "authority": "native"}
              for i in range(n) for sheet in range(2)]
    folds = {v: v.split(":")[0] for v in vertices}
    qcell = {"id": "alpha", "upper": [f"e{k}" for k in p["routes"][0]],
             "lower": [f"e{k}" for k in p["routes"][1]]}
    cells = [{"id": f"alpha:{sheet}", "upper": [f"{e}:{sheet}" for e in qcell["upper"]],
              "lower": [f"{e}:{sheet}" for e in qcell["lower"]],
              "image": "alpha", "authority": "native"}
             for sheet in range(2 if repair else 1)]
    return {"graph": {"vertices": vertices, "edges": edges, "fibres": folds,
                       "quotient_edges": qedges}, "quotient_cells": [qcell], "cells": cells}


def checked_cells(value):
    if type(value) is not dict or set(value) != {"graph", "quotient_cells", "cells"}:
        raise ValueError("exact supplied comparison-fold fields required")
    vertices, edges, fibres, qedges = graph(value["graph"])
    if type(value["cells"]) is not list or type(value["quotient_cells"]) is not list:
        raise ValueError("explicit cell lists required")
    if len(value["cells"]) > 128 or len(value["quotient_cells"]) > 64:
        raise ValueError("finite 2-cell receiver bounds")
    qcells = {}
    for cell in value["quotient_cells"]:
        if type(cell) is not dict or set(cell) != {"id", "upper", "lower"}:
            raise ValueError("quotient comparison shape")
        if type(cell["id"]) is not str or cell["id"] in qcells:
            raise ValueError("unique quotient comparison IDs")
        if _history(cell["upper"], qedges) != _history(cell["lower"], qedges):
            raise ValueError("quotient comparison requires parallel histories")
        qcells[cell["id"]] = cell
    columns, images, ids = [], [], []
    for cell in value["cells"]:
        if type(cell) is not dict or set(cell) != {"id", "upper", "lower", "image", "authority"}:
            raise ValueError("native comparison shape")
        if cell["authority"] != "native" or type(cell["id"]) is not str or cell["id"] in ids:
            raise ValueError("distinct supplied native cells only; formal proposals rejected")
        if type(cell["image"]) is not str or cell["image"] not in qcells:
            raise ValueError("missing quotient cell image")
        if _history(cell["upper"], edges) != _history(cell["lower"], edges):
            raise ValueError("native comparison requires parallel histories")
        for side in ("upper", "lower"):
            image = [edges[e]["image"] for e in cell[side] if edges[e]["image"] is not None]
            if image != qcells[cell["image"]][side]:
                raise ValueError("comparison image changes addressed boundary history")
        columns.append(_word_chain(cell["upper"], edges) - _word_chain(cell["lower"], edges))
        images.append(_word_chain([cell["image"]], qcells))
        ids.append(cell["id"])
    d2 = s.Matrix.hstack(*columns) if columns else s.zeros(len(edges), 0)
    p2 = s.Matrix.hstack(*images) if images else s.zeros(len(qcells), 0)
    assert _zero(_incidence(vertices, edges) * d2)
    return edges, qcells, ids, d2, p2


def relative_comparison(value, cell_id, upper, lower):
    """Decide direct registered fillers; rational chains give only obstructions.

    If no rational cellular chain exists then no integral native pasting exists.
    A successful rational solve is NOT promoted to a directed or integral fill.
    """
    edges, qcells, ids, d2, p2 = checked_cells(value)
    if cell_id not in qcells or _history(upper, edges) != _history(lower, edges):
        raise ValueError("named quotient comparison and parallel lifted histories required")
    for history, side in ((upper, "upper"), (lower, "lower")):
        if [edges[e]["image"] for e in history if edges[e]["image"] is not None] != qcells[cell_id][side]:
            raise ValueError("relative lift has the wrong addressed quotient boundary")
    b = _word_chain(upper, edges) - _word_chain(lower, edges)
    target = _word_chain([cell_id], qcells)
    operator, rhs = d2.col_join(p2), b.col_join(target)
    rank, augmented = operator.rank(), operator.row_join(rhs).rank()
    direct = [c["id"] for c in value["cells"]
              if c["image"] == cell_id and c["upper"] == upper and c["lower"] == lower]
    return {"native_direct_fillers": direct, "rational_chain_possible": rank == augmented,
            "native_pasting_obstructed": rank != augmented,
            "relative_operator_rank": rank, "relative_augmented_rank": augmented,
            "scope": "prescribed addressed boundary; rational feasibility alone is not a native filler",
            "automatic_promotions": 0}


def registered_relative_fibres(value):
    """Check the two registered sheet boundaries, not infinitely many histories."""
    cell = value["quotient_cells"][0]
    rows = []
    for sheet in range(2):
        rows.append(relative_comparison(value, cell["id"],
                    [f"{e}:{sheet}" for e in cell["upper"]],
                    [f"{e}:{sheet}" for e in cell["lower"]]))
    return {"all_registered_relative_fibres_inhabited": all(r["native_direct_fillers"] for r in rows),
            "fibres": rows, "scope": "two registered sheet boundaries only"}


def fold_spectral(operator, inclusion, receiver=None):
    """Exact selfadjoint intertwining and visible/fibre leakage certificate."""
    operator, inclusion = selfadjoint(operator), exact_matrix(inclusion)
    if inclusion.rows != operator.rows or not _zero(inclusion.T * inclusion - s.eye(inclusion.cols)):
        raise ValueError("isometric inclusion with compatible dimensions required")
    compression = s.simplify(inclusion.T * operator * inclusion)
    receiver = compression if receiver is None else selfadjoint(receiver)
    if receiver.shape != compression.shape:
        raise ValueError("receiver dimension mismatch")
    leakage = s.simplify((s.eye(operator.rows) - inclusion * inclusion.T) * operator * inclusion)
    defect = s.simplify(inclusion.T * operator * operator * inclusion - compression * compression)
    assert _zero(defect - leakage.T * leakage)
    return {"compression": compression, "receiver": receiver, "leakage": leakage,
            "second_moment_defect": defect,
            "compression_matches_receiver": _zero(compression - receiver),
            "exact_heat_intertwining": _zero(leakage) and _zero(compression - receiver),
            "retained_dimension": inclusion.cols,
            "discarded_dimension": operator.rows - inclusion.cols}


def chain_compression(down, up, Jdown, J, Jup):
    """Separate differential leakage from generator invariance at one degree."""
    down, up, Jdown, J, Jup = map(exact_matrix, (down, up, Jdown, J, Jup))
    if down.cols != up.rows or not _zero(down * up):
        raise ValueError("actual finite Hilbert chain complex required")
    if Jdown.rows != down.rows or J.rows != down.cols or Jup.rows != up.cols:
        raise ValueError("degree dimensions do not match")
    for inclusion in (Jdown, J, Jup):
        if not _zero(inclusion.T * inclusion - s.eye(inclusion.cols)):
            raise ValueError("each degree inclusion must be isometric")
    qdown, qup = Jdown.T * down * J, J.T * up * Jup
    if not _zero(qdown * qup):
        raise ValueError("compressed differentials do not form a chain complex")
    L = down.T * down + up * up.T
    Lq = qdown.T * qdown + qup * qup.T
    lower = (s.eye(down.rows) - Jdown * Jdown.T) * down * J
    upper = (s.eye(up.cols) - Jup * Jup.T) * up.T * J
    defect = s.simplify(J.T * L * J - Lq)
    assert _zero(defect - lower.T * lower - upper.T * upper)
    return {"lower_differential_leakage": lower, "upper_adjoint_leakage": upper,
            "compression_Hodge_defect": defect,
            "exact_compressed_Hodge": _zero(lower) and _zero(upper),
            "spectral": fold_spectral(L, J, Lq)}


def square_fold(cell="none"):
    p = polygon(4, cell)
    J0 = s.Matrix([[1, 0, 0], [0, 1 / s.sqrt(2), 0],
                   [0, 1 / s.sqrt(2), 0], [0, 0, 1]])
    J1 = s.Matrix([[1, 0], [0, 1], [1, 0], [0, 1]]) / s.sqrt(2)
    result = chain_compression(p["d1"], p["d2"], J0, J1, s.zeros(p["d2"].cols, 0))
    assert _zero(J1.T * p["boundary"])
    result["forgotten_boundary_mode"] = p["boundary"]
    result["coarse_L1"] = result["spectral"]["compression"]
    result["source_spectrum"] = spectrum(p["L1"])
    result["coarse_spectrum"] = spectrum(result["coarse_L1"])
    result["ordinary_unweighted_quotient_incidence_assumed"] = False
    return result


def memory_example():
    # Actual directed V graph 0 -> 1 <- 2, so this is an edge Hodge Laplacian.
    d1 = s.Matrix([[-1, 0], [1, 1], [0, -1]])
    L = d1.T * d1
    z, t = s.symbols("z t")
    schur = 2 - z - 1 / (2 - z)
    resolvent = ((L - z * s.eye(2)).inv())[0, 0]
    assert s.simplify(resolvent - 1 / schur) == 0
    assert s.simplify((2 - z) * schur - (L - z * s.eye(2)).det()) == 0
    fold = fold_spectral(L, s.Matrix([1, 0]))
    hidden = fold_spectral(s.diag(1, 3), s.Matrix([1, 0]))
    return {"d1": d1, "L1": L, "fold": fold,
            "visible_heat": s.exp(-2*t) * s.cosh(t), "naive_heat": s.exp(-2*t),
            "Schur_effective_operator": schur, "visible_resolvent": s.factor(resolvent),
            "retained_poles": [1, 3], "memory_kernel": s.exp(-2*t),
            "domain": "z != 2 and z outside {1,3}; rational continuation separate",
            "uncoupled_hidden_mode_control": hidden,
            "uncoupled_hidden_eigenvalue_not_recoverable_from_visible_resolvent": 3}


def common_refinement(left, right):
    """Exact subdivision of one fixed history; no higher cosheaf claim."""
    for cuts in (left, right):
        if type(cuts) not in (tuple, list) or any(s.sympify(x).is_Rational is not True for x in cuts):
            raise ValueError("exact rational subdivision required")
        if not cuts or cuts[0] != 0 or cuts[-1] != 1 or any(a >= b for a, b in zip(cuts, cuts[1:])):
            raise ValueError("strict subdivision of the unit interval required")
    return sorted(set(map(s.sympify, left)) | set(map(s.sympify, right)))


def open_star_history():
    """One actual square route, covered by radius-2/3 open vertex stars.

    Intervals are pullbacks along the unit-speed two-edge parametrization.
    The first and final endpoints are relatively open in [0,1].
    """
    R = s.Rational
    stars = {"0": (0, R(1, 3)), "1": (R(1, 6), R(5, 6)), "3": (R(2, 3), 1)}
    covers = [[0, R(1, 4), R(3, 4), 1], [0, R(1, 5), R(4, 5), 1]]
    for cuts in covers:
        for (a, b), label in zip(zip(cuts, cuts[1:]), ("0", "1", "3")):
            lower, upper = stars[label]
            assert (a > lower or a == lower == 0) and (b < upper or b == upper == 1)
    refinement = common_refinement(*covers)
    owners = []
    for a, b in zip(refinement, refinement[1:]):
        owners.append([next(i for i, (u, v) in enumerate(zip(cuts, cuts[1:])) if u <= a < b <= v)
                       for cuts in covers])
    return {"native_history": ["0->1", "1->3"], "star_radius": R(2, 3),
            "star_pullbacks": stars, "subordinate_subdivisions": covers,
            "common_refinement": refinement, "parent_interval_indices": owners,
            "scope": "same addressed parametrized path; subdivision equivalence only"}


def _serial(value):
    if isinstance(value, s.MatrixBase):
        return [[str(s.simplify(x)) for x in row] for row in value.tolist()]
    if isinstance(value, s.Basic):
        return str(value)
    if isinstance(value, dict):
        return {str(k): _serial(v) for k, v in value.items()}
    if isinstance(value, (tuple, list)):
        return [_serial(x) for x in value]
    return value


def receipt():
    polygons, comparisons = {}, {}
    for n in (4, 5):
        polygons[str(n)] = {}
        for status in ("none", "formal", "native"):
            p = polygon(n, status)
            polygons[str(n)][status] = {k: p[k] for k in
                 ("edges", "routes", "boundary", "d1", "d2", "L1", "integral_H1", "native_comparison")}
            polygons[str(n)][status]["spectrum_L1"] = spectrum(p["L1"])
        bad, good = comparison_fold(n), comparison_fold(n, True)
        comparisons[str(n)] = {"path_lifting": path_lifting_condition(bad["graph"]),
             "native_fold": bad, "missing_relative_fibre": registered_relative_fibres(bad),
             "actual_cell_repair": registered_relative_fibres(good)}
    primitive, torsion = polygon(4, "native"), polygon(4, "native", 2, 4)
    assert primitive["L1"] == torsion["L1"] and primitive["L2"] == torsion["L2"]
    down, J = s.Matrix([[1, 1]]), s.Matrix([1, 0])
    compression_only = chain_compression(down, s.zeros(2, 0), s.eye(1), J, s.zeros(0, 0))
    lower_leak = chain_compression(s.Matrix([[1], [1]]), s.zeros(1, 0), J, s.eye(1), s.zeros(0, 0))
    upper_leak = chain_compression(s.zeros(0, 1), s.Matrix([[1, 1]]), s.zeros(0, 0), s.eye(1), J)
    directed = s.Matrix([[1, -1], [0, 0]])
    here = Path(__file__).resolve().parents[1]
    pins = [{"path": path, "sha256": sha256((here / path).read_bytes()).hexdigest()}
            for path in ("apoly/theory293_circulation.py", "theory293-circulation.md",
                         "theory293-successor-seed.md", "apoly/theory294_circulation.py")]
    return _serial({"schema": "Theory294Circulation-v1", "baseline_commit": BASELINE,
        "pins": pins, "automatic_promotions": 0,
        "authority": "exact finite examples plus separately written proofs; no Lean or external-provenance promotion",
        "polygons": polygons, "higher_lifting": comparisons,
        "fold_before_cell": square_fold(), "fold_after_actual_cell": square_fold("native"),
        "compression_without_reducing_subspace": compression_only,
        "lower_differential_leakage_control": lower_leak, "upper_adjoint_leakage_control": upper_leak,
        "torsion_hostile": {"primitive_H1": primitive["integral_H1"], "degree_two_H1": torsion["integral_H1"],
           "degree_two_cell_weight": 4, "identical_real_Hodge_operators": True,
           "mod2_Betti_degree_two": [1, 1, 1], "mod2_Betti_primitive": [1, 0, 0],
           "integral_primitive_filler_obstruction": "2*a = 1 has no integer solution"},
        "directed_nonnormal_hostile": {"outdegree_L": directed,
           "normality_commutator": directed * directed.T - directed.T * directed,
           "symmetric_part_determinant": ((directed + directed.T) / 2).det(),
           "Hodge_L0": s.Matrix([[1, -1], [-1, 1]])},
        "Schur_memory_receiver": memory_example(),
        "common_history_refinement": common_refinement([0, s.Rational(1, 3), 1], [0, s.Rational(1, 2), 1]),
        "actual_open_star_history": open_star_history(),
        "residuals": ["No topologically intrinsic metric or algebraicity consequence",
          "External authority of supplied cells is not inferred from a native tag",
          "Registered two-sheet repair is not all-relative-boundaries fullness",
          "Rational chain feasibility is not directed pasting or integral feasibility",
          "Decoupled fibre modes are invisible even to exact visible memory",
          "No all-arity enriched atlas or categorical cosheaf constructed"]})


if __name__ == "__main__":
    print(json.dumps(receipt(), indent=2, sort_keys=True))
