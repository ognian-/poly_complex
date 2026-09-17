#!/usr/bin/env python3
"""Theory 179, Claims 201--224: spectral fold and adaptive search.

This phase builds a campaign-local typed relation complex.  Its graph and
higher cells are exact data; graph spectra and candidate rankings are search
heuristics only.  The leading proposal is then decided by an independent
symbolic checker on the already-published m3 table.
"""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as Q

from theory178_closure import pp
from theory179_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory179-spectral-fold-search-panel.json"
COMPLEX = ROOT / "theory179-enriched-relation-complex.json"
FOLD = ROOT / "theory179-typed-fold.json"
SPECTRUM = ROOT / "theory179-relation-spectral-probe.json"
SEARCH = ROOT / "theory179-adaptive-search-portfolio.json"
WALL = ROOT / "theory179-transfer-wall-subdivision.json"
ABLATION = ROOT / "theory179-spectral-search-ablations.json"

ROWS = (
    (12185, "spectral-fold-search-task", "Spectral fold/search task", "The new fractional, heat, Morita, toric, automata, transfer, and Koszul results are assembled, folded, spectrally probed, and searched."),
    (12186, "enriched-relation-vertices", "Enriched relation vertices", "Thirty-three typed vertices retain lineage, role, receiver, law, relative rank, authority, and residual coordinates."),
    (12187, "enriched-relation-edges", "Enriched relation edges", "Typed intralineage and cross-lineage edges distinguish theorem, adapter, separator, residual, and proposal relations."),
    (12188, "enriched-relation-higher-cells", "Enriched relation higher cells", "Eleven oriented triangles record commuting or comparison coherences without identifying their vertices."),
    (12189, "enriched-boundary-square", "Enriched boundary square", "The exact incidence matrices satisfy boundary-one composed with boundary-two equals zero."),
    (12190, "enriched-Hodge-ranks", "Enriched Hodge ranks", "Exact boundary ranks and Betti numbers give a reproducible Hodge-style baseline for the campaign-local relation complex."),
    (12191, "typed-fold-key", "Typed fold key", "Safe folding requires equality of role, law, receiver, relative rank, authority, and residual sort."),
    (12192, "typed-fold-fibres", "Typed fold fibres", "The safe fold merges only the duplicated spectral-dimension and fibre-constancy charts while retaining their provenance fibres."),
    (12193, "typed-fold-chain-map", "Typed fold chain map", "The vertex, edge, and triangle quotient maps commute with both incidence boundaries."),
    (12194, "coarse-fold-control", "Coarse-fold hostile control", "Dropping relative rank falsely merges the binary and ternary comparison homotopies."),
    (12195, "raw-relation-spectrum", "Raw relation spectrum", "The zero-Laplacian multiplicity and algebraic connectivity reconstruct the connected raw relation graph."),
    (12196, "folded-relation-spectrum", "Folded relation spectrum", "The folded graph spectrum is computed independently on the quotient adjacency."),
    (12197, "fold-spectral-distortion", "Fold spectral distortion", "Safe folding preserves connectedness but records nonzero spectral distortion rather than claiming isometry."),
    (12198, "spectral-tension-ranking", "Spectral tension ranking", "Fiedler-coordinate edge tension highlights weak cross-lineage bridges as heuristic refinement targets."),
    (12199, "adaptive-search-policy", "Adaptive spectral-search policy", "Structural compatibility, residual closure, checker readiness, novelty, spectral tension, and proof debt form the declared ranking vector."),
    (12200, "adaptive-candidate-portfolio", "Adaptive candidate portfolio", "Nine positive, negative, partial, and open candidates are retained before exact adjudication."),
    (12201, "transfer-toric-top-candidate", "Transfer-toric top candidate", "The leading proposal sends the regular m3 support family to a rational parameter-wall subdivision."),
    (12202, "m3-wall-root-theorem", "Ternary wall-root theorem", "All nonconstant coefficients in the 76-entry m3 table have roots only at zero or one half, and both walls occur."),
    (12203, "m3-affine-subdivision", "Ternary affine subdivision", "The points zero and one half cut the real parameter line into three open chambers and two wall strata."),
    (12204, "m3-chamber-support", "Ternary chamber support", "The m3 support set is constant on each open chamber and has the full 76 entries away from the two walls."),
    (12205, "m3-homogenized-fan", "Homogenized transfer fan", "Homogenizing t and 1-2t gives a rational central two-line arrangement whose affine chart recovers the support subdivision."),
    (12206, "spectral-search-authority", "Spectral search authority firewall", "Spectra and rankings propose the wall adapter; only the exact coefficient checker certifies it."),
    (12207, "spectral-search-ablations", "Spectral-search ablations", "Untyped folding, residual erasure, spectral erasure, and automatic promotion each lose a declared capability or violate authority."),
    (12208, "spectral-fold-search-synthesis", "Spectral fold/search synthesis", "Typed folding and spectral prioritization expose and certify a new transfer-support subdivision while preserving open curved, mixed, and filtered residuals."),
)


def matrix_rank(matrix):
    work = [[Q(value) for value in row] for row in matrix]
    if not work:
        return 0
    row = 0
    columns = len(work[0])
    for column in range(columns):
        pivot = next((index for index in range(row, len(work)) if work[index][column]), None)
        if pivot is None:
            continue
        work[row], work[pivot] = work[pivot], work[row]
        value = work[row][column]
        work[row] = [entry / value for entry in work[row]]
        for index in range(len(work)):
            if index != row and work[index][column]:
                multiple = work[index][column]
                work[index] = [left - multiple * right for left, right in zip(work[index], work[row])]
        row += 1
        if row == len(work):
            break
    return row


def matmul(left, right):
    if not left or not right:
        return []
    return [[sum((left[i][k] * right[k][j] for k in range(len(right))), Q(0))
             for j in range(len(right[0]))] for i in range(len(left))]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)] if matrix else []


def jacobi_symmetric(matrix, tolerance=1e-12, sweeps=200):
    """Deterministic Jacobi eigensolver for the small symmetric graph matrices."""
    size = len(matrix)
    a = [[float(value) for value in row] for row in matrix]
    vectors = [[1.0 if i == j else 0.0 for j in range(size)] for i in range(size)]
    for _ in range(sweeps * max(1, size * size)):
        p = q = 0
        largest = 0.0
        for i in range(size):
            for j in range(i + 1, size):
                if abs(a[i][j]) > largest:
                    largest, p, q = abs(a[i][j]), i, j
        if largest < tolerance:
            break
        phi = 0.5 * math.atan2(2.0 * a[p][q], a[q][q] - a[p][p])
        cosine, sine = math.cos(phi), math.sin(phi)
        app, aqq, apq = a[p][p], a[q][q], a[p][q]
        a[p][p] = cosine * cosine * app - 2 * sine * cosine * apq + sine * sine * aqq
        a[q][q] = sine * sine * app + 2 * sine * cosine * apq + cosine * cosine * aqq
        a[p][q] = a[q][p] = 0.0
        for k in range(size):
            if k in (p, q):
                continue
            akp, akq = a[k][p], a[k][q]
            a[k][p] = a[p][k] = cosine * akp - sine * akq
            a[k][q] = a[q][k] = sine * akp + cosine * akq
        for k in range(size):
            vkp, vkq = vectors[k][p], vectors[k][q]
            vectors[k][p] = cosine * vkp - sine * vkq
            vectors[k][q] = sine * vkp + cosine * vkq
    order = sorted(range(size), key=lambda index: a[index][index])
    return [a[index][index] for index in order], [[vectors[row][index] for row in range(size)] for index in order]


def node(identifier, lineage, role, law, receiver, relative_rank, authority="certified", residual="closed"):
    return {"id": identifier, "lineage": lineage, "role": role, "law": law,
            "receiver": receiver, "relative_rank": relative_rank,
            "authority": authority, "residual": residual}


def boundary_data(node_ids, edge_pairs, triangles):
    vertex_index = {identifier: index for index, identifier in enumerate(node_ids)}
    canonical_edges = sorted({tuple(sorted(pair)) for pair in edge_pairs})
    edge_index = {edge: index for index, edge in enumerate(canonical_edges)}
    b1 = [[Q(0) for _ in canonical_edges] for _ in node_ids]
    for column, (left, right) in enumerate(canonical_edges):
        b1[vertex_index[left]][column] = -1
        b1[vertex_index[right]][column] = 1
    canonical_triangles = sorted({tuple(sorted(triangle)) for triangle in triangles})
    b2 = [[Q(0) for _ in canonical_triangles] for _ in canonical_edges]
    for column, (a, b, c) in enumerate(canonical_triangles):
        for pair, coefficient in (((b, c), 1), ((a, c), -1), ((a, b), 1)):
            b2[edge_index[tuple(sorted(pair))]][column] = coefficient
    return canonical_edges, canonical_triangles, b1, b2


def laplacian_zero(b1):
    return matmul(b1, transpose(b1))


def build():
    nodes = [
        node("F1-cantor-carrier", "fractional", "carrier", "product-Cantor", "metric", Q(1, 2)),
        node("F2-cantor-incidence", "fractional", "boundary", "refinement-chain", "incidence", 1),
        node("F3-hierarchical-dimension", "fractional", "observer", "spectral-dimension", "spectral", 0),
        node("F4-quartic-dimension", "fractional", "observer", "spectral-dimension", "operator", 0),
        node("H1-quartic-kernel", "heat", "observer", "offdiagonal-kernel", "spatial", 0),
        node("H2-hierarchical-kernel", "heat", "observer", "offdiagonal-kernel", "hierarchical", 0),
        node("H3-heat-dimension", "heat", "observer", "spectral-dimension", "spectral", 0),
        node("H4-positivity-guard", "heat", "guard", "kernel-positivity", "spatial", 0),
        node("M1-marked-projection", "Morita", "carrier", "K0-class", "coefficient", 0),
        node("M2-normalized-trace", "Morita", "observer", "normalized-trace", "coefficient", 0),
        node("M3-common-amplification", "Morita", "adapter", "common-amplification", "coefficient", 1),
        node("M4-spatial-separator", "Morita", "guard", "spatial-coefficient-split", "spatial", 0),
        node("T1-quotient-lattice", "toric", "carrier", "lattice-quotient", "toric", 0),
        node("T2-stacky-torsion", "toric", "residual", "Smith-torsion", "stacky", 0, residual="torsion"),
        node("T3-wall-subdivision", "toric", "adapter", "rational-wall-subdivision", "parameter", 1),
        node("T4-fibre-constancy", "toric", "guard", "fibre-constancy", "quotient", 0),
        node("T5-graph-fan", "toric", "adapter", "kernel-chamber-relift", "parameter", 1),
        node("A1-partial-automaton", "automata", "search", "partial-transition", "proposal", 0, authority="heuristic"),
        node("A2-local-checker", "automata", "authority", "exact-local-checker", "checker", 0),
        node("A3-residual-coordinate", "automata", "guard", "residual-retention", "proposal", 0),
        node("A4-fibre-checker", "automata", "guard", "fibre-constancy", "quotient", 0),
        node("X1-m2", "transfer", "operation", "binary-product", "cohomology", 2),
        node("X2-F2", "transfer", "adapter", "homotopy-comparison", "chain", 2),
        node("X3-R3", "transfer", "boundary", "path-cycle", "chain", 3),
        node("X4-m3-wall", "transfer", "observer", "support-wall", "parameter", 3),
        node("X5-F3", "transfer", "adapter", "homotopy-comparison", "chain", 3),
        node("K1-loop-exterior", "Koszul", "carrier", "symmetric-loop", "IndCoh", 0),
        node("K2-tangent-polynomial", "Koszul", "carrier", "symmetric-tangent", "module", 0),
        node("K3-formal-stack", "Koszul", "receiver", "formal-moduli", "IndCoh", 1),
        node("K4-full-bar", "Koszul", "carrier", "full-bar", "presentable", 1),
        node("K5-curved-residual", "Koszul", "residual", "curvature", "second-kind", 1, residual="curved-lift"),
        node("K6-mixed-residual", "Koszul", "residual", "Connes-lift", "mixed", 1, residual="mixed-lift"),
        node("K7-Hodge-residual", "Koszul", "residual", "filtered-lift", "filtered", 1, residual="Hodge-lift"),
    ]
    edge_rows = [
        ("F1-cantor-carrier", "F2-cantor-incidence", "realizes"),
        ("F1-cantor-carrier", "F3-hierarchical-dimension", "spectralizes"),
        ("F3-hierarchical-dimension", "H2-hierarchical-kernel", "kernel-lift"),
        ("F3-hierarchical-dimension", "H3-heat-dimension", "same-observer"),
        ("F4-quartic-dimension", "H1-quartic-kernel", "kernel-lift"),
        ("F4-quartic-dimension", "H3-heat-dimension", "same-observer"),
        ("H1-quartic-kernel", "H3-heat-dimension", "trace"),
        ("H2-hierarchical-kernel", "H3-heat-dimension", "trace"),
        ("H1-quartic-kernel", "H4-positivity-guard", "violates"),
        ("H2-hierarchical-kernel", "H4-positivity-guard", "satisfies"),
        ("H3-heat-dimension", "M2-normalized-trace", "trace-analogy"),
        ("M1-marked-projection", "M2-normalized-trace", "observed-by"),
        ("M1-marked-projection", "M3-common-amplification", "repaired-by"),
        ("M2-normalized-trace", "M3-common-amplification", "refined-by"),
        ("M3-common-amplification", "M4-spatial-separator", "guarded-by"),
        ("M3-common-amplification", "T1-quotient-lattice", "integral-index"),
        ("T1-quotient-lattice", "T2-stacky-torsion", "cokernel"),
        ("T1-quotient-lattice", "T3-wall-subdivision", "pullback"),
        ("T2-stacky-torsion", "T3-wall-subdivision", "decorates"),
        ("T3-wall-subdivision", "T4-fibre-constancy", "tests"),
        ("T3-wall-subdivision", "T5-graph-fan", "relifts"),
        ("T4-fibre-constancy", "T5-graph-fan", "failure-relift"),
        ("T4-fibre-constancy", "A4-fibre-checker", "same-guard"),
        ("A1-partial-automaton", "A2-local-checker", "requests"),
        ("A1-partial-automaton", "A3-residual-coordinate", "retains"),
        ("A2-local-checker", "A3-residual-coordinate", "adjudicates"),
        ("A2-local-checker", "A4-fibre-checker", "implements"),
        ("X1-m2", "X2-F2", "compared-by"),
        ("X1-m2", "X3-R3", "associativity-endpoint"),
        ("X2-F2", "X3-R3", "builds"),
        ("X2-F2", "X5-F3", "higher-comparison"),
        ("X3-R3", "X4-m3-wall", "projects-to"),
        ("X3-R3", "X5-F3", "contracts-to"),
        ("X4-m3-wall", "X5-F3", "wall-response"),
        ("X4-m3-wall", "T3-wall-subdivision", "candidate-subdivision"),
        ("X4-m3-wall", "A4-fibre-checker", "candidate-check"),
        ("T3-wall-subdivision", "A4-fibre-checker", "checker-plan"),
        ("K1-loop-exterior", "K2-tangent-polynomial", "Koszul-dual"),
        ("K1-loop-exterior", "K4-full-bar", "bar-of"),
        ("K2-tangent-polynomial", "K3-formal-stack", "formalizes"),
        ("K2-tangent-polynomial", "K4-full-bar", "degree-profile"),
        ("K3-formal-stack", "K4-full-bar", "presentable-receiver"),
        ("K1-loop-exterior", "K5-curved-residual", "linear-curved-separator"),
        ("K3-formal-stack", "K6-mixed-residual", "missing-lift"),
        ("K3-formal-stack", "K7-Hodge-residual", "missing-lift"),
        ("K4-full-bar", "X2-F2", "comparison-history"),
        ("K5-curved-residual", "X3-R3", "curved-higher-question"),
        ("K6-mixed-residual", "A3-residual-coordinate", "search-residual"),
        ("M3-common-amplification", "K4-full-bar", "base-coefficient"),
    ]
    triangles = [
        ("F3-hierarchical-dimension", "H2-hierarchical-kernel", "H3-heat-dimension"),
        ("F4-quartic-dimension", "H1-quartic-kernel", "H3-heat-dimension"),
        ("M1-marked-projection", "M2-normalized-trace", "M3-common-amplification"),
        ("T1-quotient-lattice", "T2-stacky-torsion", "T3-wall-subdivision"),
        ("T3-wall-subdivision", "T4-fibre-constancy", "T5-graph-fan"),
        ("A1-partial-automaton", "A2-local-checker", "A3-residual-coordinate"),
        ("X1-m2", "X2-F2", "X3-R3"),
        ("X2-F2", "X3-R3", "X5-F3"),
        ("K1-loop-exterior", "K2-tangent-polynomial", "K4-full-bar"),
        ("K2-tangent-polynomial", "K3-formal-stack", "K4-full-bar"),
        ("X4-m3-wall", "T3-wall-subdivision", "A4-fibre-checker"),
    ]
    node_ids = [row["id"] for row in nodes]
    edges, triangle_rows, b1, b2 = boundary_data(node_ids, [(a, b) for a, b, _ in edge_rows], triangles)
    edge_kind = {tuple(sorted((a, b))): kind for a, b, kind in edge_rows}
    boundary_composite = matmul(b1, b2)
    rank_b1, rank_b2 = matrix_rank(b1), matrix_rank(b2)
    betti = {"b0": len(nodes) - rank_b1,
             "b1": len(edges) - rank_b1 - rank_b2,
             "b2": len(triangle_rows) - rank_b2}
    complex_packet = {
        "schema": "Theory179-enriched-relation-complex-v1",
        "vertices": nodes,
        "edges": [{"vertices": list(edge), "kind": edge_kind[edge]} for edge in edges],
        "triangles": [list(row) for row in triangle_rows],
        "boundary_shapes": {"B1": [len(b1), len(b1[0])], "B2": [len(b2), len(b2[0])]},
        "boundary_ranks": {"B1": rank_b1, "B2": rank_b2},
        "betti": betti,
        "boundary_square_zero": all(not value for row in boundary_composite for value in row),
        "authority": "campaign-local certified incidence; graph spectrum is not proof authority",
    }
    complex_packet["digest"] = digest(complex_packet)

    def safe_key(row):
        return (row["role"], row["law"], row["receiver"], str(row["relative_rank"]),
                row["authority"], row["residual"])

    groups = {}
    for row in nodes:
        groups.setdefault(safe_key(row), []).append(row["id"])
    fold_groups = sorted((sorted(values) for values in groups.values()), key=lambda values: values[0])
    old_to_new = {identifier: f"Q{index:02d}" for index, values in enumerate(fold_groups)
                  for identifier in values}
    quotient_nodes = sorted(set(old_to_new.values()))
    quotient_edge_set = set()
    for left, right in edges:
        qleft, qright = old_to_new[left], old_to_new[right]
        if qleft != qright:
            quotient_edge_set.add(tuple(sorted((qleft, qright))))
    quotient_edges = sorted(quotient_edge_set)
    quotient_triangles = sorted({tuple(sorted(old_to_new[value] for value in triangle))
                                 for triangle in triangle_rows
                                 if len({old_to_new[value] for value in triangle}) == 3})
    qedges, qtriangles, qb1, qb2 = boundary_data(quotient_nodes, quotient_edges, quotient_triangles)

    # Build explicit quotient maps and check q0 B1=B1' q1 and q1 B2=B2' q2.
    qnode_index = {identifier: index for index, identifier in enumerate(quotient_nodes)}
    old_node_index = {identifier: index for index, identifier in enumerate(node_ids)}
    qedge_index = {edge: index for index, edge in enumerate(qedges)}
    old_edge_index = {edge: index for index, edge in enumerate(edges)}
    qtriangle_index = {triangle: index for index, triangle in enumerate(qtriangles)}
    q0 = [[Q(0) for _ in node_ids] for _ in quotient_nodes]
    for identifier in node_ids:
        q0[qnode_index[old_to_new[identifier]]][old_node_index[identifier]] = 1
    q1 = [[Q(0) for _ in edges] for _ in qedges]
    for edge, column in old_edge_index.items():
        left, right = edge
        qleft, qright = old_to_new[left], old_to_new[right]
        if qleft == qright:
            continue
        canonical = tuple(sorted((qleft, qright)))
        sign = 1 if (qleft, qright) == canonical else -1
        q1[qedge_index[canonical]][column] = sign
    q2 = [[Q(0) for _ in triangle_rows] for _ in qtriangles]
    for column, triangle in enumerate(triangle_rows):
        mapped = [old_to_new[value] for value in triangle]
        if len(set(mapped)) < 3:
            continue
        canonical = tuple(sorted(mapped))
        inversions = sum(mapped[i] > mapped[j] for i in range(3) for j in range(i + 1, 3))
        q2[qtriangle_index[canonical]][column] = -1 if inversions % 2 else 1
    chain_map_1 = matmul(q0, b1) == matmul(qb1, q1)
    chain_map_2 = matmul(q1, b2) == matmul(qb2, q2)
    qrank_b1, qrank_b2 = matrix_rank(qb1), matrix_rank(qb2)
    qbetti = {"b0": len(quotient_nodes) - qrank_b1,
              "b1": len(qedges) - qrank_b1 - qrank_b2,
              "b2": len(qtriangles) - qrank_b2}
    nontrivial_fibres = [values for values in fold_groups if len(values) > 1]
    coarse_groups = {}
    for row in nodes:
        coarse_groups.setdefault((row["role"], row["law"]), []).append(row)
    coarse_rank_collisions = [
        {"members": [row["id"] for row in values],
         "relative_ranks": sorted({str(row["relative_rank"]) for row in values})}
        for values in coarse_groups.values() if len({str(row["relative_rank"]) for row in values}) > 1
    ]
    fold = {
        "schema": "Theory179-typed-fold-v1",
        "safe_key": ["role", "law", "receiver", "relative_rank", "authority", "residual"],
        "fibres": [{"quotient": old_to_new[values[0]], "members": values} for values in fold_groups],
        "nontrivial_fibres": nontrivial_fibres,
        "old_counts": {"vertices": len(nodes), "edges": len(edges), "triangles": len(triangle_rows)},
        "new_counts": {"vertices": len(quotient_nodes), "edges": len(qedges), "triangles": len(qtriangles)},
        "chain_maps": {"degree_1": chain_map_1, "degree_2": chain_map_2},
        "quotient_boundary_square_zero": all(not value for row in matmul(qb1, qb2) for value in row),
        "quotient_betti": qbetti,
        "coarse_fold_rank_collisions": coarse_rank_collisions,
        "provenance_retained": True,
    }
    fold["digest"] = digest(fold)

    raw_l0 = laplacian_zero(b1)
    folded_l0 = laplacian_zero(qb1)
    raw_eigenvalues, raw_vectors = jacobi_symmetric(raw_l0)
    folded_eigenvalues, _fold_vectors = jacobi_symmetric(folded_l0)
    raw_zero = sum(abs(value) < 1e-8 for value in raw_eigenvalues)
    folded_zero = sum(abs(value) < 1e-8 for value in folded_eigenvalues)
    fiedler = raw_vectors[raw_zero] if raw_zero < len(raw_vectors) else [0.0] * len(nodes)
    tensions = []
    node_tension = {identifier: 0.0 for identifier in node_ids}
    for left, right in edges:
        value = abs(fiedler[old_node_index[left]] - fiedler[old_node_index[right]])
        tensions.append({"edge": [left, right], "kind": edge_kind[(left, right)], "tension": round(value, 12)})
        node_tension[left] += value
        node_tension[right] += value
    tensions.sort(key=lambda row: (-row["tension"], row["edge"]))
    comparable = min(len(raw_eigenvalues), len(folded_eigenvalues))
    spectral_distortion = math.sqrt(sum((raw_eigenvalues[i] - folded_eigenvalues[i]) ** 2
                                        for i in range(comparable)))
    spectrum = {
        "schema": "Theory179-relation-spectral-probe-v1",
        "raw": {"vertex_count": len(nodes), "zero_multiplicity": raw_zero,
                "algebraic_connectivity": raw_eigenvalues[raw_zero] if raw_zero < len(raw_eigenvalues) else 0,
                "eigenvalues": [round(value, 12) for value in raw_eigenvalues]},
        "folded": {"vertex_count": len(quotient_nodes), "zero_multiplicity": folded_zero,
                   "algebraic_connectivity": folded_eigenvalues[folded_zero] if folded_zero < len(folded_eigenvalues) else 0,
                   "eigenvalues": [round(value, 12) for value in folded_eigenvalues]},
        "spectral_distortion_l2_prefix": spectral_distortion,
        "top_tension_edges": tensions[:12],
        "authority": "heuristic prioritization only",
    }
    spectrum["digest"] = digest(spectrum)

    candidates = [
        {"id": "C1-transfer-wall-subdivision", "nodes": ["X4-m3-wall", "T3-wall-subdivision", "A4-fibre-checker"],
         "structural": 9, "closure": 8, "checker": 8, "novelty": 6, "debt": 0,
         "expected": "positive", "claim": "m3 support is constructible on a rational affine subdivision"},
        {"id": "C2-bar-tangent-profile", "nodes": ["K4-full-bar", "K2-tangent-polynomial"],
         "structural": 9, "closure": 4, "checker": 8, "novelty": 2, "debt": 0,
         "expected": "positive", "claim": "degree profiles agree"},
        {"id": "C3-F2-full-bar-recursion", "nodes": ["X2-F2", "K4-full-bar"],
         "structural": 6, "closure": 6, "checker": 2, "novelty": 7, "debt": 5,
         "expected": "open", "claim": "comparison homotopies extend to a full bar morphism"},
        {"id": "C4-trace-implies-kernel", "nodes": ["F4-quartic-dimension", "F3-hierarchical-dimension", "H1-quartic-kernel", "H2-hierarchical-kernel"],
         "structural": 8, "closure": 2, "checker": 8, "novelty": 3, "debt": 0,
         "expected": "negative", "claim": "equal trace dimension implies equal off-diagonal kernel"},
        {"id": "C5-direct-marked-Morita", "nodes": ["M1-marked-projection", "M2-normalized-trace"],
         "structural": 7, "closure": 3, "checker": 8, "novelty": 2, "debt": 0,
         "expected": "negative", "claim": "normalized trace classifies marked positive Morita equivalence"},
        {"id": "C6-curved-linear-import", "nodes": ["K5-curved-residual", "K1-loop-exterior"],
         "structural": 5, "closure": 5, "checker": 8, "novelty": 4, "debt": 3,
         "expected": "negative", "claim": "linear Koszul duality accepts nonzero curvature"},
        {"id": "C7-formal-mixed-lift", "nodes": ["K3-formal-stack", "K6-mixed-residual"],
         "structural": 5, "closure": 7, "checker": 1, "novelty": 6, "debt": 6,
         "expected": "open", "claim": "formal-stack equivalence is S1-equivariant"},
        {"id": "C8-formal-Hodge-lift", "nodes": ["K3-formal-stack", "K7-Hodge-residual"],
         "structural": 5, "closure": 7, "checker": 1, "novelty": 6, "debt": 6,
         "expected": "open", "claim": "internal regrading lifts to Hodge filtration"},
        {"id": "C9-amplified-bar-coefficients", "nodes": ["M3-common-amplification", "K4-full-bar"],
         "structural": 6, "closure": 4, "checker": 4, "novelty": 5, "debt": 2,
         "expected": "partial", "claim": "common amplification preserves bar degree profiles but not spatial data"},
    ]
    for row in candidates:
        row["spectral"] = round(sum(node_tension[value] for value in row["nodes"]) / len(row["nodes"]), 12)
        row["score"] = (3 * row["structural"] + 3 * row["closure"] + 2 * row["checker"]
                        + row["novelty"] + 4 * row["spectral"] - 2 * row["debt"])
        row["authority"] = "proposal before checker"
    candidates.sort(key=lambda row: (-row["score"], row["id"]))
    for index, row in enumerate(candidates, 1):
        row["rank"] = index

    # Exact checker for the top proposal, reading only the published m3 table.
    m3_table = json.loads((ROOT / "theory179-m3-table.json").read_text())
    roots = set()
    coefficient_polynomials = set()
    entry_polynomials = []
    for row in m3_table["entries"]:
        polynomials = []
        for output in row["output"]:
            value = pp(output["coefficient"])
            coefficient_polynomials.add(value)
            polynomials.append(value)
            if len(value) == 2 and value[1]:
                roots.add(-value[0] / value[1])
        entry_polynomials.append((tuple(row["inputs"]), polynomials))

    def evaluate(poly, point):
        return sum((coefficient * point ** power for power, coefficient in enumerate(poly)), Q(0))

    def support(point):
        return sorted(inputs for inputs, polynomials in entry_polynomials
                      if any(evaluate(poly, point) for poly in polynomials))

    chamber_samples = [
        {"chamber": "(-infinity,0)", "samples": [Q(-2), Q(-1)]},
        {"chamber": "(0,1/2)", "samples": [Q(1, 4), Q(1, 3)]},
        {"chamber": "(1/2,infinity)", "samples": [Q(1), Q(2)]},
    ]
    for row in chamber_samples:
        supports = [support(point) for point in row["samples"]]
        row["support_count"] = len(supports[0])
        row["supports_equal"] = supports[0] == supports[1]
    wall_supports = {str(point): len(support(point)) for point in sorted(roots)}
    wall = {
        "schema": "Theory179-transfer-wall-subdivision-v1",
        "source_table": "theory179-m3-table.json",
        "nonzero_entry_count": len(entry_polynomials),
        "distinct_coefficient_polynomials": len(coefficient_polynomials),
        "roots": [str(value) for value in sorted(roots)],
        "strata": ["(-infinity,0)", "{0}", "(0,1/2)", "{1/2}", "(1/2,infinity)"],
        "chamber_checks": chamber_samples,
        "wall_support_counts": wall_supports,
        "homogenization": {
            "coordinates": ["T", "S"], "linear_forms": ["T", "S-2T"],
            "central": True, "rational": True, "affine_chart": "S=1",
            "dehomogenized_walls": ["t=0", "t=1/2"],
        },
        "verdict": "certified rational affine support subdivision; homogenization is a central rational fan arrangement",
    }
    wall["digest"] = digest(wall)

    adjudication = {
        "C1-transfer-wall-subdivision": "positive-exact",
        "C2-bar-tangent-profile": "positive-scoped",
        "C3-F2-full-bar-recursion": "open-comparison-map",
        "C4-trace-implies-kernel": "negative-kernel-sign-separator",
        "C5-direct-marked-Morita": "negative-K0-separator",
        "C6-curved-linear-import": "negative-square-potential",
        "C7-formal-mixed-lift": "open-missing-Connes-intertwiner",
        "C8-formal-Hodge-lift": "open-missing-filtered-equivalence",
        "C9-amplified-bar-coefficients": "partial-coefficient-only",
    }
    portfolio = {
        "schema": "Theory179-adaptive-search-portfolio-v1",
        "ranking_vector": ["structural", "closure", "checker", "novelty", "spectral", "debt"],
        "score_formula": "3 structural + 3 closure + 2 checker + novelty + 4 spectral - 2 debt",
        "candidates": candidates,
        "top_candidate": candidates[0]["id"],
        "adjudication": adjudication,
        "certified_by_search": False,
        "certified_by_exact_checker": ["C1-transfer-wall-subdivision"],
        "open_candidates_retained": [key for key, value in adjudication.items() if value.startswith("open")],
    }
    portfolio["digest"] = digest(portfolio)

    without_spectral = sorted(candidates, key=lambda row: (-(row["score"] - 4 * row["spectral"]), row["id"]))
    without_residual = sorted(candidates, key=lambda row: (-(3 * row["structural"] + 2 * row["checker"]
                                                              + row["novelty"] + 4 * row["spectral"]
                                                              - 2 * row["debt"]), row["id"]))
    ablation = {
        "schema": "Theory179-spectral-search-ablations-v1",
        "full_top": candidates[0]["id"],
        "without_spectral_top": without_spectral[0]["id"],
        "without_spectral_transfer_rank": next(index for index, row in enumerate(without_spectral, 1)
                                                 if row["id"] == "C1-transfer-wall-subdivision"),
        "without_residual_top": without_residual[0]["id"],
        "without_residual_open_debt_visible": False,
        "untyped_fold_rank_collisions": coarse_rank_collisions,
        "automatic_promotion_false_positives": [key for key, value in adjudication.items()
                                                  if value.startswith("negative") or value.startswith("open")],
        "spectral_role": "priority modulation, not proof",
    }
    ablation["digest"] = digest(ablation)

    panel = {
        "schema": "Theory179-spectral-fold-search-panel-v1", "theory": 179,
        "claim_range": [201, 224],
        "artifacts": {
            "complex": {"path": COMPLEX.name, "digest": complex_packet["digest"]},
            "fold": {"path": FOLD.name, "digest": fold["digest"]},
            "spectrum": {"path": SPECTRUM.name, "digest": spectrum["digest"]},
            "search": {"path": SEARCH.name, "digest": portfolio["digest"]},
            "wall": {"path": WALL.name, "digest": wall["digest"]},
            "ablation": {"path": ABLATION.name, "digest": ablation["digest"]},
        },
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "thirty_three_vertices": len(nodes) == 33,
        "edge_types_retained": len(edges) == len(edge_kind) and len({row[2] for row in edge_rows}) >= 20,
        "eleven_triangles": len(triangle_rows) == 11,
        "raw_boundary_square": complex_packet["boundary_square_zero"],
        "raw_connected": betti["b0"] == 1,
        "safe_fold_two_nontrivial": len(nontrivial_fibres) == 2,
        "safe_fold_expected_pairs": sorted(nontrivial_fibres) == sorted([
            ["F3-hierarchical-dimension", "H3-heat-dimension"],
            ["A4-fibre-checker", "T4-fibre-constancy"],
        ]),
        "fold_chain_maps": chain_map_1 and chain_map_2,
        "fold_boundary_square": fold["quotient_boundary_square_zero"],
        "coarse_rank_collision": any({"2", "3"} <= set(row["relative_ranks"]) for row in coarse_rank_collisions),
        "raw_spectral_connected": raw_zero == 1 and raw_eigenvalues[1] > 0,
        "folded_spectral_connected": folded_zero == 1 and folded_eigenvalues[1] > 0,
        "nonzero_spectral_distortion": spectral_distortion > 0,
        "tension_ranked": len(tensions) == len(edges) and tensions[0]["tension"] >= tensions[-1]["tension"],
        "nine_candidates": len(candidates) == 9,
        "transfer_candidate_top": candidates[0]["id"] == "C1-transfer-wall-subdivision",
        "root_set_exact": roots == {Q(0), Q(1, 2)},
        "three_chambers_stable": all(row["supports_equal"] and row["support_count"] == 76 for row in chamber_samples),
        "wall_counts": wall_supports == {"0": 56, "1/2": 66},
        "homogenized_central_rational": wall["homogenization"]["central"] and wall["homogenization"]["rational"],
        "checker_not_search": not portfolio["certified_by_search"] and portfolio["certified_by_exact_checker"] == ["C1-transfer-wall-subdivision"],
        "open_residuals_retained": len(portfolio["open_candidates_retained"]) == 3,
        "ablations_recorded": bool(ablation["untyped_fold_rank_collisions"]) and bool(ablation["automatic_promotion_false_positives"]),
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), complex_packet, fold, spectrum, portfolio, wall, ablation


def write_outputs(values):
    panel, complex_packet, fold, spectrum, portfolio, wall, ablation = values
    for path, value in ((PANEL, panel), (COMPLEX, complex_packet), (FOLD, fold),
                        (SPECTRUM, spectrum), (SEARCH, portfolio), (WALL, wall),
                        (ABLATION, ablation)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=201, phase="spectral-fold-search",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    else:
        for path, value in zip((PANEL, COMPLEX, FOLD, SPECTRUM, SEARCH, WALL, ABLATION), values):
            assert canonical(json.loads(path.read_text())) == canonical(value)
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
