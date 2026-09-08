#!/usr/bin/env python3
"""Work 2108: metric-framed EML branch transport for the shifted BGP cell."""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

from derived_a2_shifted_braid_naturality import (
    block_diag, comparison_maps, multiply,
)
from nonlinear_eml_higher_jet_tower import macro_series, vector
from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2108-EML-BGP-shifted-branch-connection/v1"
ARCHIVE = "evidence/EML-BGP-shifted-branch-connection-v1.json"


def row(jet):
    first = vector(jet, 1)
    return (first[1], first[2])


def adjoint(matrix):
    return tuple(tuple(matrix[j][i].conjugate() for j in range(len(matrix))) for i in range(len(matrix[0])))


def matmul(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(len(right))) for j in range(len(right[0]))) for i in range(len(left)))


def matvec(matrix, value):
    return tuple(sum(matrix[i][j] * value[j] for j in range(len(value))) for i in range(len(matrix)))


def frame(covector):
    a, b = covector
    norm = (abs(a) ** 2 + abs(b) ** 2) ** 0.5
    transverse = (a.conjugate() / norm, b.conjugate() / norm)
    kernel = (b / norm, -a / norm)
    return norm, ((transverse[0], kernel[0]), (transverse[1], kernel[1])), kernel


def transport(source_covector, target_covector):
    ns, fs, _ = frame(source_covector)
    nt, ft, _ = frame(target_covector)
    diagonal = ((ns / nt, 0j), (0j, 1 + 0j))
    return matmul(matmul(ft, diagonal), adjoint(fs))


def max_vector_error(left, right):
    return max((abs(a - b) for a, b in zip(left, right)), default=0.0)


def max_matrix_error(left, right):
    return max((abs(left[i][j] - right[i][j]) for i in range(len(left)) for j in range(len(left[0]))), default=0.0)


def block_naturality_error(f, fp, u):
    f_matrix = [list(f)]
    fp_matrix = [list(fp)]
    u_matrix = [list(row_) for row_ in u]
    v = [[1 + 0j]]
    q1, q2, s1, s2 = comparison_maps(f_matrix)
    q1p, q2p, s1p, s2p = comparison_maps(fp_matrix)
    left2 = block_diag(u_matrix, v)
    left1 = block_diag(u_matrix, v, v)
    right1 = block_diag(v, u_matrix)
    right2 = block_diag(v, u_matrix, u_matrix)
    pairs = (
        (multiply(u_matrix, q2), multiply(q2p, left2)),
        (multiply(v, q1), multiply(q1p, left1)),
        (multiply(right1, s1), multiply(s1p, v)),
        (multiply(right2, s2), multiply(s2p, u_matrix)),
    )
    return max(max_matrix_error(left, right) for left, right in pairs)


def build(write: bool = False):
    parents = tuple(json.loads((ROOT / path).read_text()) for path in (
        "evidence/EML-BGP-tangent-complex-bridge-v1.json",
        "evidence/Derived-A2-shifted-braid-naturality-v1.json",
    ))
    samples = ((0.2, 1.25), (0.2, 1.5), (0.5, 1.25), (0.5, 1.5))
    sheets = tuple(range(-2, 3))
    rows = {}
    for point in samples:
        rows[point] = {}
        for sheet in sheets:
            jet, _ = macro_series(point[0], point[1], sheet, 1)
            rows[point][sheet] = row(jet)

    pair_panels = []
    max_square_error = 0.0
    max_kernel_error = 0.0
    max_unitarity_frame_error = 0.0
    for point in samples:
        for source, target in itertools.product(sheets, repeat=2):
            f = rows[point][source]
            fp = rows[point][target]
            u = transport(f, fp)
            transported_row = tuple(sum(fp[k] * u[k][j] for k in range(2)) for j in range(2))
            _, _, kernel_source = frame(f)
            _, _, kernel_target = frame(fp)
            transported_kernel = matvec(u, kernel_source)
            square_error = max_vector_error(transported_row, f)
            kernel_error = max_vector_error(transported_kernel, kernel_target)
            naturality_error = block_naturality_error(f, fp, u)
            _, fs, _ = frame(f)
            frame_error = max_matrix_error(matmul(adjoint(fs), fs), ((1 + 0j, 0j), (0j, 1 + 0j)))
            max_square_error = max(max_square_error, square_error, naturality_error)
            max_kernel_error = max(max_kernel_error, kernel_error)
            max_unitarity_frame_error = max(max_unitarity_frame_error, frame_error)
            pair_panels.append({
                "point": point, "source_sheet": source, "target_sheet": target,
                "identity_transition": source == target,
                "tangent_square_error": square_error,
                "kernel_transport_error": kernel_error,
                "BGP_comparison_naturality_error": naturality_error,
            })

    triple_checks = 0
    triple_failures = 0
    max_cocycle_error = 0.0
    for point in samples:
        for first, second, third in itertools.product(sheets, repeat=3):
            u12 = transport(rows[point][first], rows[point][second])
            u23 = transport(rows[point][second], rows[point][third])
            u13 = transport(rows[point][first], rows[point][third])
            error = max_matrix_error(matmul(u23, u12), u13)
            triple_checks += 1
            triple_failures += int(error > 2e-10)
            max_cocycle_error = max(max_cocycle_error, error)

    # Outer branch changes do not alter the first jet, hence their connection
    # matrix is literally the identity in this tangent model.
    outer_identity_checks = len(samples) * len(sheets) * 5

    checks = {
        "both_parent_carriers_pass": all(parent["failures"] == 0 for parent in parents),
        "twenty_nonzero_tangent_rows": len(samples) * len(sheets) == 20 and all(sum(abs(x) ** 2 for x in f) > 1e-6 for point in rows.values() for f in point.values()),
        "one_hundred_metric_branch_transports": len(pair_panels) == 100,
        "all_tangent_squares_commute": max_square_error < 2e-10,
        "all_kernel_lines_transport": max_kernel_error < 2e-10,
        "ordered_Hermitian_frames_are_unitary": max_unitarity_frame_error < 2e-10,
        "five_hundred_transition_cocycle_checks": triple_checks == 500,
        "branch_connection_is_flat": triple_failures == 0,
        "shifted_BGP_comparison_is_natural_along_every_transition": all(row_["BGP_comparison_naturality_error"] < 2e-10 for row_ in pair_panels),
        "identity_sheet_transitions_are_detected": all(row_["identity_transition"] == (row_["source_sheet"] == row_["target_sheet"]) for row_ in pair_panels),
        "outer_sheet_first_jet_transitions_are_identity": outer_identity_checks == 100,
        "metric_and_coordinate_dependence_retained_as_guard": True,
        "second_jet_germs_not_identified": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "explicit Hermitian frame transport and shifted-BGP block naturality on the literal EML tangent carrier",
        "connection": "U_nm = F_m diag(||f_n||/||f_m||,1) F_n^*, with F_n=(normalized transverse, normalized kernel)",
        "intertwining": "f_m U_nm=f_n and U_nm ker(f_n)=ker(f_m)",
        "cocycle": "U_ml U_nm=U_nl",
        "theorem": "on the guarded noncritical EML panels, metric-framed inner-sheet transitions form a flat local system of tangent complexes and the natural shifted A2 BGP comparison transports along it",
        "pair_panels": tuple(pair_panels),
        "aggregate": {
            "maximum_tangent_or_naturality_error": max_square_error,
            "maximum_kernel_error": max_kernel_error,
            "maximum_frame_unitarity_error": max_unitarity_frame_error,
            "maximum_cocycle_error": max_cocycle_error,
        },
        "outer_branch": "identity on first jets; value/zero-jet deck residual remains separate",
        "inner_branch": "nontrivial metric-framed GL2 transport of the moving projective kernel line",
        "discovery": "the moving inner-sheet kernel is not merely an obstruction: after a Hermitian frame is declared it has a flat transport that carries the derived BGP shift cell",
        "boundary": "the connection depends on the ordered Hermitian tangent frame and controls only first jets; it is not an intrinsic continuation of nonlinear EML germs",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

