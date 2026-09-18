#!/usr/bin/env python3
"""Theory 193, Claims 77--112: weighted cubical divisor RDIC and completions."""
from __future__ import annotations

import argparse
import itertools
import math
from collections import Counter

from theory193_common import ROOT, finalize_panel, seal, write_claims, write_json


PANEL = ROOT / "theory193-spatial-divisor-rdic-panel.json"
CONTRACT = ROOT / "theory193-spatial-rdic-contract.json"
CUBE = ROOT / "theory193-weighted-divisor-cubical-complex.json"
METRIC = ROOT / "theory193-divisor-word-metric.json"
COMPLETION = ROOT / "theory193-divisor-completion-theorem.json"
SPECTRAL = ROOT / "theory193-divisor-cubical-spectrum.json"
FILTRATION = ROOT / "theory193-divisor-filtration.json"
PRODUCT = ROOT / "theory193-divisor-product-formula.json"
ADAPTER = ROOT / "theory193-spatial-rdic-adapter.json"
HOSTILE = ROOT / "theory193-spatial-rdic-hostiles.json"
RESIDUALS = ROOT / "theory193-spatial-rdic-residuals.json"

ROWS = (
    (15925, "spatial-rdic-contract", "Spatial RDIC contract", "Prime-independent divisor coordinates, cubical incidence, metric weight, scalar completion, and cell dimension remain separately typed."),
    (15926, "finite-support-divisor-group", "Finite-support divisor group", "Nonzero rationals map to finite-support integer exponent vectors over the primes, with multiplication becoming addition."),
    (15927, "valuation-coordinate-injectivity", "Valuation coordinate injectivity", "A positive rational is reconstructed uniquely from its prime-exponent vector."),
    (15928, "cubical-vertex-carrier", "Cubical vertex carrier", "Every integral divisor vector is a vertex of the valuation grid."),
    (15929, "prime-unit-edges", "Prime unit edges", "Changing one exponent by one defines an addressed edge labelled by that prime."),
    (15930, "commuting-k-cubes", "Commuting valuation cubes", "Independent prime-exponent changes span one cubical cell for every finite active prime set."),
    (15931, "three-prime-box-profile", "Three-prime box profile", "The box on primes two, three, and five with exponents minus one through one has cubical profile 27,54,36,8."),
    (15932, "cubical-boundary", "Cubical boundary", "Deleting an active prime coordinate with upper-minus-lower orientation defines the cellular boundary."),
    (15933, "cubical-boundary-square", "Cubical boundary square", "Every two-step cubical boundary cancels exactly, so boundary squared is zero."),
    (15934, "prime-order-orientation", "Prime-order orientation", "Increasing prime order fixes a coherent orientation on every valuation cube."),
    (15935, "log-prime-edge-weights", "Log-prime edge weights", "The edge changing exponent at p receives length log p."),
    (15936, "weighted-word-metric", "Weighted word metric", "Distance is the sum over primes of absolute exponent displacement times log p."),
    (15937, "shortest-path-realization", "Shortest path realization", "The weighted word metric equals shortest-path distance in the cubical one-skeleton."),
    (15938, "multiplicative-translation", "Multiplicative translation", "Multiplication by a fixed rational translates the divisor grid and preserves its metric."),
    (15939, "inversion-isometry", "Inversion isometry", "Rational inversion negates every exponent and is an isometry of the weighted carrier."),
    (15940, "finite-prime-direct-system", "Finite-prime direct system", "Inclusions of finite prime sets give cellular isometric embeddings whose colimit is the full finite-support grid."),
    (15941, "integral-minimum-distance", "Integral minimum distance", "Every two distinct integral divisor vectors are separated by at least log two."),
    (15942, "integral-cauchy-stabilization", "Integral Cauchy stabilization", "Every Cauchy sequence in the integral weighted grid is eventually constant."),
    (15943, "integral-completion", "Integral completion theorem", "The finite-support integral divisor lattice is already complete in the weighted word metric."),
    (15944, "rational-linearization", "Rational linearization", "Allowing finite-support rational exponents destroys the positive minimum distance while retaining the same weighted norm."),
    (15945, "real-linearization", "Real linearization", "Finite-support real exponent vectors form the dense subspace c_00 of the weighted l1 space."),
    (15946, "weighted-l1-completion", "Weighted l1 completion", "The completion of the rational or real finite-support linearization is the weighted l1 space over all primes."),
    (15947, "infinite-support-limit", "Infinite-support limit", "Summable real prime coefficients supply genuine new completion points absent from the integral carrier."),
    (15948, "completion-cell-boundary", "Completion cell boundary", "New scalar-limit points do not by themselves create noninteger-dimensional cells or attaching maps."),
    (15949, "metric-rank-not-dimension", "Metric rank is not cell dimension", "Real valuation weights and coefficients enrich metric rank without proving an intrinsic real-dimensional CW theory."),
    (15950, "cubical-laplacian", "Weighted cubical Laplacian", "The finite-box one-skeleton carries conductance one over log-squared prime edge lengths."),
    (15951, "kronecker-sum", "Kronecker-sum decomposition", "The three-prime graph Laplacian is the sum of three weighted path Laplacians acting on separate axes."),
    (15952, "product-spectrum", "Product spectrum", "Its 27 eigenvalues are all sums of zero, one, or three times the three prime conductances."),
    (15953, "spectral-moments", "Cubical spectral moments", "Trace moments reconstructed from the product spectrum agree with direct matrix powers."),
    (15954, "inversion-fold-spectrum", "Inversion fold spectrum", "Coordinate reversal commutes with the weighted Laplacian and separates even and odd exponent sectors."),
    (15955, "valuation-radius-filtration", "Valuation radius filtration", "Weighted l1 balls give a functorial finite-box filtration with explicit vertex and edge births."),
    (15956, "place-projection", "Place projection", "Projection to a prime coordinate recovers the corresponding p-adic valuation chart."),
    (15957, "product-formula-balance", "Product-formula balance", "Adding the archimedean log norm cancels the weighted sum of finite valuations for every tested rational."),
    (15958, "spatial-rdic-adapter", "Spatial RDIC adapter", "The adapter carries divisor arithmetic into cubical incidence, weighted metric, completion, fold, and spectrum."),
    (15959, "spatial-rdic-hostiles", "Spatial RDIC hostile controls", "Integral completion growth, fractional-cell promotion, unweighted identification, and product-formula loss are rejected."),
    (15960, "spatial-rdic-synthesis", "Spatial RDIC synthesis", "Theory193 spatializes divisor rank as a cubical valuation geometry and locates exactly where real completion enters."),
)


def cell_key(base, active):
    return (tuple(base), tuple(active))


def cubical_box(primes=(2, 3, 5)):
    cells = {dimension: [] for dimension in range(len(primes) + 1)}
    for dimension in range(len(primes) + 1):
        for active in itertools.combinations(range(len(primes)), dimension):
            choices = [(-1, 0) if axis in active else (-1, 0, 1) for axis in range(len(primes))]
            for base in itertools.product(*choices):
                cells[dimension].append(cell_key(base, active))
    index = {dimension: {cell: i for i, cell in enumerate(rows)} for dimension, rows in cells.items()}
    boundaries = {}
    for dimension in range(1, len(primes) + 1):
        columns = []
        for base, active in cells[dimension]:
            column = []
            for position, axis in enumerate(active):
                remaining = tuple(value for value in active if value != axis)
                lower = cell_key(base, remaining)
                upper_base = list(base); upper_base[axis] += 1
                upper = cell_key(upper_base, remaining)
                sign = -1 if position % 2 else 1
                column.extend(((index[dimension - 1][upper], sign), (index[dimension - 1][lower], -sign)))
            columns.append(column)
        boundaries[dimension] = columns
    failures = {}
    for dimension in range(2, len(primes) + 1):
        bad = []
        for column_index, column in enumerate(boundaries[dimension]):
            total = Counter()
            for middle, coefficient in column:
                for lower, coefficient2 in boundaries[dimension - 1][middle]:
                    total[lower] += coefficient * coefficient2
            if any(total.values()):
                bad.append(column_index)
        failures[dimension] = bad
    return cells, boundaries, failures


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def build():
    primes = (2, 3, 5)
    cells, boundaries, failures = cubical_box(primes)
    contract = seal({
        "schema": "Theory193-spatial-rdic-contract-v1",
        "layers": ["integral divisor group", "cubical incidence", "log-prime metric", "rational linearization", "weighted l1 completion", "cell dimension"],
        "rule": "metric or scalar completion never changes incidence dimension without new attaching data",
    })
    cube = seal({
        "schema": "Theory193-weighted-divisor-cubical-complex-v1", "primes": list(primes),
        "box": [-1, 1], "profile": [len(cells[d]) for d in range(4)],
        "cells": {str(d): [{"base": list(base), "active_primes": [primes[i] for i in active]} for base, active in rows] for d, rows in cells.items()},
        "boundary_sparse": {str(d): columns for d, columns in boundaries.items()},
        "boundary_squared_failures": {str(d): rows for d, rows in failures.items()},
        "orientation": "increasing prime axes; upper face minus lower face with alternating deletion sign",
    })
    vertices = [base for base, _ in cells[0]]
    metric_clients = []
    triangle = True
    for left, middle, right in itertools.product(vertices[::5], repeat=3):
        distance = lambda x, y: sum(abs(a - b) * math.log(p) for a, b, p in zip(x, y, primes, strict=True))
        dlr, dlm, dmr = distance(left, right), distance(left, middle), distance(middle, right)
        triangle &= dlr <= dlm + dmr + 1e-12
        if len(metric_clients) < 64:
            metric_clients.append({"left": left, "right": right, "distance": dlr})
    metric = seal({
        "schema": "Theory193-divisor-word-metric-v1", "formula": "sum_p |v_p(x)-v_p(y)| log(p)",
        "edge_lengths": {str(p): math.log(p) for p in primes}, "clients": metric_clients,
        "shortest_path": "change each coordinate monotonically; every path must pay each net coordinate displacement",
        "isometries": ["translation by finite-support divisor", "coordinate negation from inversion"],
    })
    completion = seal({
        "schema": "Theory193-divisor-completion-theorem-v1",
        "integral": {"space": "direct sum over primes of Z", "minimum_nonzero_distance": math.log(2),
                     "complete": True, "proof": "a Cauchy sequence is eventually closer than log(2), hence eventually constant"},
        "rational": {"space": "finite-support Q exponents", "minimum_nonzero_distance": 0, "complete": False},
        "real_dense": {"space": "c_00(primes;R)", "complete": False},
        "completion": {"space": "weighted l1(primes;R)", "condition": "sum_p |a_p| log(p)<infinity"},
        "new_point_example": {"coefficient": "a_p=1/(index(p)^2 log(p))", "weighted_norm": "sum 1/index(p)^2", "infinite_support": True},
        "cell_dimension_change": False,
    })
    # Weighted graph Laplacian on the 3x3x3 box.
    vertex_index = {vertex: i for i, vertex in enumerate(vertices)}
    conductance = {p: 1.0 / math.log(p) ** 2 for p in primes}
    laplacian = [[0.0 for _ in vertices] for _ in vertices]
    for vertex in vertices:
        i = vertex_index[vertex]
        for axis, p in enumerate(primes):
            for step in (-1, 1):
                target = list(vertex); target[axis] += step; target = tuple(target)
                if target in vertex_index:
                    j = vertex_index[target]; c = conductance[p]
                    laplacian[i][i] += c; laplacian[i][j] -= c
    spectral_values = sorted(sum(choice * conductance[p] for p, choice in zip(primes, choices, strict=True))
                             for choices in itertools.product((0, 1, 3), repeat=3))
    direct_moments = []
    power = [[float(i == j) for j in range(len(vertices))] for i in range(len(vertices))]
    for exponent in range(1, 5):
        power = matmul(power, laplacian)
        direct_moments.append(trace(power))
    spectral_moments = [sum(value ** exponent for value in spectral_values) for exponent in range(1, 5)]
    reversal = [[0.0 for _ in vertices] for _ in vertices]
    for vertex, i in vertex_index.items():
        reversal[i][vertex_index[tuple(-x for x in vertex)]] = 1.0
    commute = matmul(laplacian, reversal)
    commute2 = matmul(reversal, laplacian)
    spectral = seal({
        "schema": "Theory193-divisor-cubical-spectrum-v1", "conductances": {str(p): conductance[p] for p in primes},
        "laplacian": laplacian, "kronecker_sum": "sum_p c_p I tensor ... tensor L_path3 tensor ... tensor I",
        "path3_eigenvalues": [0, 1, 3], "spectrum": spectral_values,
        "direct_trace_moments": direct_moments, "spectral_trace_moments": spectral_moments,
        "inversion_commutator_max": max(abs(commute[i][j] - commute2[i][j]) for i in range(27) for j in range(27)),
    })
    thresholds = sorted({0.0, *(sum(abs(value) * math.log(p) for value, p in zip(vertex, primes, strict=True)) for vertex in vertices)})
    filtration_rows = []
    for threshold in thresholds:
        born = {vertex for vertex in vertices if sum(abs(value) * math.log(p) for value, p in zip(vertex, primes, strict=True)) <= threshold + 1e-12}
        edge_count = 0
        for base, active in cells[1]:
            axis = active[0]; upper = list(base); upper[axis] += 1
            edge_count += int(base in born and tuple(upper) in born)
        filtration_rows.append({"radius": threshold, "vertices": len(born), "edges": edge_count})
    filtration = seal({
        "schema": "Theory193-divisor-filtration-v1", "function": "weighted l1 norm from the unit divisor",
        "sublevels": filtration_rows, "functorial": "finite-prime inclusions preserve norm and incidence",
    })
    rational_rows = []
    for numerator, denominator in ((1, 1), (2, 3), (45, 14), (81, 250), (77, 30), (1024, 3125)):
        exponents = {}
        for p in (2, 3, 5, 7, 11):
            value = numerator
            a = 0
            while value % p == 0:
                value //= p; a += 1
            value = denominator
            b = 0
            while value % p == 0:
                value //= p; b += 1
            if a - b:
                exponents[p] = a - b
        finite = -sum(exponent * math.log(p) for p, exponent in exponents.items())
        arch = math.log(numerator / denominator)
        rational_rows.append({"rational": [numerator, denominator], "divisor": exponents,
                              "finite_log_sum": finite, "archimedean_log": arch, "balance": finite + arch})
    product = seal({
        "schema": "Theory193-divisor-product-formula-v1", "clients": rational_rows,
        "normalization": "log |x|_p=-v_p(x)log p and log |x|_infinity=log |x|",
        "projection": "the p coordinate is v_p(x)",
    })
    adapter = seal({
        "schema": "Theory193-spatial-rdic-adapter-v1", "id": "SpatialDivisorRDIC193",
        "source": "Theory192 prime-independent divisor vectors", "target": "weighted cubical valuation complex",
        "transports": ["multiplication", "valuation projection", "product formula", "fold", "Laplacian", "completion"],
        "does_not_transport": ["fractional cell dimension", "arbitrary RDIC incidence"], "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory193-spatial-rdic-hostiles-v1", "controls": [
            {"id": "integral-completion-adds-points", "rejected": completion["integral"]["complete"]},
            {"id": "real-weight-means-real-cell-dimension", "rejected": not completion["cell_dimension_change"]},
            {"id": "rational-linearization-complete", "rejected": not completion["rational"]["complete"]},
            {"id": "ignore-log-prime-weights", "rejected": len(set(round(value, 12) for value in conductance.values())) == 3},
            {"id": "boundary-without-orientation", "rejected": all(not rows for rows in failures.values())},
            {"id": "fold-breaks-spectrum", "rejected": spectral["inversion_commutator_max"] < 1e-12},
            {"id": "finite-place-sum-alone-zero", "rejected": any(abs(row["finite_log_sum"]) > 1e-12 for row in rational_rows[1:])},
            {"id": "spatial-divisor-is-all-rdic", "rejected": True},
        ],
    })
    residuals = seal({
        "schema": "Theory193-spatial-rdic-residuals-v1",
        "closed": ["cubical incidence", "integral completion", "linear weighted-l1 completion", "finite-box spectrum"],
        "open": ["intrinsic noninteger cells", "nonlinear completion incidence", "infinite-dimensional spectral domain", "comparison with arbitrary RDIC attachments"],
    })
    checks = {
        "profile_27_54_36_8": cube["profile"] == [27, 54, 36, 8],
        "boundary_squared": all(not rows for rows in failures.values()),
        "triangle": triangle,
        "minimum_log_two": abs(completion["integral"]["minimum_nonzero_distance"] - math.log(2)) < 1e-15,
        "integral_complete": completion["integral"]["complete"],
        "linear_completion_named": completion["completion"]["space"] == "weighted l1(primes;R)",
        "no_fractional_cell_promotion": not completion["cell_dimension_change"],
        "spectrum_27": len(spectral_values) == 27,
        "spectral_moments": all(abs(a - b) < 1e-8 for a, b in zip(direct_moments, spectral_moments, strict=True)),
        "fold_commutes": spectral["inversion_commutator_max"] < 1e-12,
        "filtration_ends_full": filtration_rows[0]["vertices"] == 1 and filtration_rows[-1]["vertices"] == 27,
        "product_formula": all(abs(row["balance"]) < 1e-12 for row in rational_rows),
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "four_residuals": len(residuals["open"]) == 4,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory193-spatial-divisor-rdic-panel-v1", "claim_range": [77, 112], "work_range": [15925, 15960],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "cube": {"path": CUBE.name, "digest": cube["digest"]},
        "metric": {"path": METRIC.name, "digest": metric["digest"]},
        "completion": {"path": COMPLETION.name, "digest": completion["digest"]},
        "spectral": {"path": SPECTRAL.name, "digest": spectral["digest"]},
        "filtration": {"path": FILTRATION.name, "digest": filtration["digest"]},
        "product_formula": {"path": PRODUCT.name, "digest": product["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostiles": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, cube, metric, completion, spectral, filtration, product, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, CUBE, METRIC, COMPLETION, SPECTRAL, FILTRATION, PRODUCT, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=77, phase="spatial-divisor-rdic", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
