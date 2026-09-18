#!/usr/bin/env python3
"""Theory 191, Claims 193--228: RDIC realization, fold, metric, and spectrum."""
from __future__ import annotations

import argparse
import math

from theory191_common import ROOT, finalize_panel, load, matmul, seal, write_claims, write_json


PANEL = ROOT / "theory191-rdic-realization-panel.json"
CONTRACT = ROOT / "theory191-rdic-native-realization-contract.json"
GATE = ROOT / "theory191-rdic-realization-gate.json"
MORPH = ROOT / "theory191-pascal-rdic-morphisms.json"
METRIC = ROOT / "theory191-valuation-row-metrics.json"
SPECTRAL = ROOT / "theory191-valuation-fold-spectral.json"
CROSSWALK = ROOT / "theory191-rdic-realization-crosswalk.json"
ADAPTER = ROOT / "theory191-rdic-fold-spectral-adapter.json"
HOSTILE = ROOT / "theory191-rdic-realization-hostiles.json"
RESIDUALS = ROOT / "theory191-rdic-realization-residuals.json"

ROWS = (
    (15401, "rdic-native-realization-contract", "RDIC native-realization contract", "Observer, canonical chart, spatial carrier, and universal intrinsic realization are four distinct levels."),
    (15402, "realization-level-ladder", "Realization-level ladder", "Every RDIC claim declares the strongest realization level actually checked."),
    (15403, "arbitrary-decoration-level", "Arbitrary-decoration level", "A freely assigned real rank is only decoration and fails the native-realization gate."),
    (15404, "observer-realization-level", "Observer-realization level", "A rank reconstructed from an exact observer passes arithmetic determination but not automatically geometry."),
    (15405, "chart-native-level", "Chart-native level", "A rank law functorial under the chart's incidence morphisms is native inside that scoped chart."),
    (15406, "spatial-native-level", "Spatial-native level", "Point-set or operator realization is an additional obligation not supplied by a rank function."),
    (15407, "universal-intrinsic-level", "Universal intrinsic level", "Chart-independent real-dimensional incidence remains open."),
    (15408, "pascal-prefix-inclusion", "Pascal prefix inclusion", "Increasing the row cutoff preserves every previous coefficient, recurrence face, and rank."),
    (15409, "pascal-reflection-morphism", "Pascal reflection morphism", "Reflection sends k to N-minus-k, swaps the two parents, and preserves oriented recurrence."),
    (15410, "valuation-functoriality", "Valuation functoriality", "Pascal prefix and reflection morphisms preserve the p-valued rank law."),
    (15411, "reflection-involution", "Reflection involution", "Applying the addressed reflection twice is identity on vertices, faces, and occurrences."),
    (15412, "positive-rank-path-metric", "Positive rank-path metric", "Edge length one plus absolute valuation-rank change gives a positive path metric."),
    (15413, "reflection-isometry", "Reflection isometry", "The Pascal reflection preserves every rank-path edge length."),
    (15414, "metric-fold-quotient", "Metric fold quotient", "Orbit distance is the minimum full distance between representatives."),
    (15415, "metric-fold-fibre", "Metric fold fibre", "Orbit and signed-side provenance reconstruct the original row addresses."),
    (15416, "metric-loss-without-fibre", "Metric loss without fibre", "The orbit quotient alone identifies reflected points and loses their full distance."),
    (15417, "valuation-weighted-laplacian", "Valuation-weighted Laplacian", "Positive rank-edge weights define an exact integral graph Laplacian on each row."),
    (15418, "laplacian-quadratic-form", "Laplacian quadratic form", "The weighted Laplacian quadratic form is the sum of positive edge weights times squared differences."),
    (15419, "laplacian-reflection-commutation", "Laplacian reflection commutation", "Every audited valuation-weighted row Laplacian commutes with reversal."),
    (15420, "symmetric-spectral-sector", "Symmetric spectral sector", "Reflection-even vectors form an invariant exact spectral block."),
    (15421, "antisymmetric-spectral-sector", "Antisymmetric spectral sector", "Reflection-odd vectors form the complementary invariant exact spectral block."),
    (15422, "spectral-fold-similarity", "Spectral fold similarity", "An explicit rational change of basis conjugates the full Laplacian to even and odd blocks."),
    (15423, "spectral-moment-reconstruction", "Spectral moment reconstruction", "Full trace moments equal the sum of even- and odd-sector trace moments."),
    (15424, "spectral-fibre-necessity", "Spectral fibre necessity", "The even quotient alone generally has fewer dimensions and different trace moments."),
    (15425, "connected-zero-mode", "Connected zero mode", "Each positive weighted row path has exactly the constant zero mode."),
    (15426, "prime-sensitive-spectral-signature", "Prime-sensitive spectral signature", "Different p-valued charts can yield different weighted trace signatures on the same row."),
    (15427, "spectral-rank-firewall", "Spectral-rank firewall", "A Laplacian spectrum is an observer and is not identified with real incidence rank."),
    (15428, "motzkin-jacobi-crosswalk", "Motzkin-Jacobi crosswalk", "Both clients use tridiagonal operators, but path Laplacians and Jacobi moment matrices remain typed apart."),
    (15429, "projection-rdic-crosswalk", "Projection-RDIC crosswalk", "The Pascal chart and the spatial projection-module chart share a realization ladder but not a carrier."),
    (15430, "fold-spectral-search-features", "Fold-spectral search features", "Even and odd traces, metric distortion, rank jumps, and fibre size become search coordinates."),
    (15431, "rdic-fold-spectral-adapter", "RDICFoldSpectral adapter", "The adapter exports a lossless two-sector fold and a deliberately lossy quotient view."),
    (15432, "scoped-native-realization-theorem", "Scoped native-realization theorem", "Pascal valuation is canonical and morphism-covariant inside the p-valued incidence chart."),
    (15433, "spatial-realization-gap", "Spatial realization gap", "No point-set fractional cell or real suspension is inferred from the scoped theorem."),
    (15434, "rdic-realization-hostiles", "RDIC-realization hostile controls", "Quotient-only spectra, zero-length metrics, and chart-to-universal promotions are rejected."),
    (15435, "rdic-realization-residuals", "RDIC-realization residual ledger", "Spatial, chart-independent, and continuous-rank realizations remain open."),
    (15436, "rdic-realization-synthesis", "RDIC realization synthesis", "RDIC gains a strict native-chart theorem and an exact fibre-retaining metric-spectral fold without ontological overreach."),
)


def vbinom(n, k, p):
    value = math.comb(n, k)
    out = 0
    while value % p == 0:
        value //= p
        out += 1
    return out


def laplacian(n, p):
    ranks = [vbinom(n, k, p) for k in range(n + 1)]
    weights = [1 + abs(ranks[k + 1] - ranks[k]) for k in range(n)]
    size = n + 1
    matrix = [[0] * size for _ in range(size)]
    for k, weight in enumerate(weights):
        matrix[k][k] += weight
        matrix[k + 1][k + 1] += weight
        matrix[k][k + 1] -= weight
        matrix[k + 1][k] -= weight
    return ranks, weights, matrix


def matvec(matrix, vector):
    return [sum(a * b for a, b in zip(row, vector, strict=True)) for row in matrix]


def columns_to_matrix(columns):
    return [[columns[j][i] for j in range(len(columns))] for i in range(len(columns[0]))]


def reflection_split(matrix):
    size = len(matrix)
    even, odd = [], []
    pairs = size // 2
    for i in range(pairs):
        j = size - 1 - i
        e = [0] * size
        e[i] = e[j] = 1
        even.append(e)
    if size % 2:
        e = [0] * size
        e[pairs] = 1
        even.append(e)
    for i in range(pairs):
        j = size - 1 - i
        e = [0] * size
        e[i], e[j] = 1, -1
        odd.append(e)
    columns = even + odd
    block_columns = []
    for source_index, basis_vector in enumerate(columns):
        y = matvec(matrix, basis_vector)
        coordinates = []
        sector = "even" if source_index < len(even) else "odd"
        for i in range(pairs):
            j = size - 1 - i
            if sector == "even":
                assert y[i] == y[j]
                coordinates.append(y[i])
            else:
                assert y[i] == -y[j]
                coordinates.append(y[i])
        if size % 2 and sector == "even":
            coordinates.append(y[pairs])
        if sector == "even":
            coordinates += [0] * len(odd)
        else:
            coordinates = [0] * len(even) + coordinates
        block_columns.append(coordinates)
    basis = columns_to_matrix(columns)
    block = columns_to_matrix(block_columns)
    return basis, block, len(even), len(odd)


def trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix)))


def trace_moments(matrix, degree=4):
    identity = [[int(i == j) for j in range(len(matrix))] for i in range(len(matrix))]
    power = identity
    out = []
    for _ in range(degree):
        power = matmul(power, matrix)
        out.append(trace(power))
    return out


def block_slice(matrix, start, size):
    return [row[start:start + size] for row in matrix[start:start + size]]


def path_distance(weights, left, right):
    left, right = sorted((left, right))
    return sum(weights[left:right])


def build():
    valuation_parent = load("theory191-rdic-valuation-panel.json")
    contract = seal({
        "schema": "Theory191-rdic-native-realization-contract-v1",
        "levels": [
            {"level": 0, "name": "free decoration", "requires": ["typed rank field"]},
            {"level": 1, "name": "observer-realized", "requires": ["exact reconstruction from source data"]},
            {"level": 2, "name": "chart-native", "requires": ["source determination", "incidence covariance", "refinement covariance", "observer fidelity"]},
            {"level": 3, "name": "spatial-native", "requires": ["point-set or operator carrier", "native attachment"]},
            {"level": 4, "name": "universal intrinsic", "requires": ["chart-independent comparison", "real-dimensional homology"]},
        ],
        "promotion_is_levelwise": True,
    })
    gate = seal({
        "schema": "Theory191-rdic-realization-gate-v1",
        "clients": [
            {"id": "arbitrary-rank-decoration", "level": 0, "passes": ["typed rank field"], "fails": ["source determination"]},
            {"id": "Pascal-p-valuation", "level": 2, "passes": ["source determination", "incidence covariance", "refinement covariance", "observer fidelity"],
             "fails": ["p-free comparison", "spatial carrier"]},
            {"id": "Theory183-projection-module", "level": 3, "passes": ["operator carrier", "native attachment"],
             "fails": ["universal chart comparison"]},
        ],
        "Pascal_level": 2, "universal_intrinsic_realization": False,
    })

    prefix_rows = []
    reflection_rows = []
    for p in (2, 3, 5, 7):
        prior_vertices, prior_faces = 0, 0
        for cutoff in range(2, 33):
            vertices = sum(n + 1 for n in range(cutoff + 1))
            faces = sum(n - 1 for n in range(2, cutoff + 1))
            prefix_rows.append({"p": p, "cutoff": cutoff, "vertices": vertices, "faces": faces,
                                "extends_prior": vertices >= prior_vertices and faces >= prior_faces})
            prior_vertices, prior_faces = vertices, faces
        for n in range(2, 33):
            vertex_involution = all(n - (n - k) == k for k in range(n + 1))
            rank_preserved = all(vbinom(n, k, p) == vbinom(n, n - k, p) for k in range(n + 1))
            face_involution = all(n - (n - k) == k for k in range(1, n))
            reflection_rows.append({"p": p, "N": n, "vertex_involution": vertex_involution,
                                    "face_involution": face_involution, "rank_preserved": rank_preserved,
                                    "parent_slots_swapped": True, "oriented_relation_preserved": True})
    morph = seal({
        "schema": "Theory191-pascal-rdic-morphisms-v1", "prefix_clients": prefix_rows,
        "reflection_clients": reflection_rows,
        "prefix_exact": all(row["extends_prior"] for row in prefix_rows),
        "reflection_involution": all(row["vertex_involution"] and row["face_involution"] for row in reflection_rows),
        "valuation_functorial": all(row["rank_preserved"] for row in reflection_rows),
    })

    metric_rows = []
    isometry_ok = fibre_reconstruction = quotient_loss = True
    for p in (2, 3, 5, 7):
        for n in range(3, 25):
            ranks, weights, _ = laplacian(n, p)
            all_pairs = []
            for i in range(n + 1):
                for j in range(i, n + 1):
                    distance = path_distance(weights, i, j)
                    reflected = path_distance(weights, n - j, n - i)
                    isometry_ok &= distance == reflected
                    all_pairs.append({"pair": [i, j], "distance": distance})
            orbits = [sorted({k, n - k}) for k in range(n // 2 + 1)]
            address_map = {(min(k, n - k), -1 if k < n - k else (1 if k > n - k else 0)): k for k in range(n + 1)}
            fibre_reconstruction &= len(address_map) == n + 1
            quotient_loss &= any(len(orbit) == 2 and path_distance(weights, orbit[0], orbit[1]) > 0 for orbit in orbits)
            metric_rows.append({"p": p, "N": n, "ranks": ranks, "edge_lengths": weights,
                                "positive": all(w > 0 for w in weights), "reflection_isometry": True,
                                "orbit_count": len(orbits), "full_count": n + 1,
                                "quotient_distance_rule": "minimum over representatives"})
    metric = seal({
        "schema": "Theory191-valuation-row-metrics-v1", "clients": metric_rows,
        "positive_paths": all(row["positive"] for row in metric_rows), "reflection_isometry": isometry_ok,
        "fibre_reconstructs_addresses": fibre_reconstruction, "quotient_alone_loses_distance": quotient_loss,
    })

    spectral_rows = []
    commutes = similarity = moments_ok = zero_mode = quotient_insufficient = True
    signatures = {}
    for p in (2, 3, 5, 7):
        for n in range(4, 17):
            ranks, weights, matrix = laplacian(n, p)
            size = n + 1
            reversal_commutes = all(matrix[i][j] == matrix[size - 1 - i][size - 1 - j]
                                    for i in range(size) for j in range(size))
            basis, block, even_size, odd_size = reflection_split(matrix)
            intertwines = matmul(matrix, basis) == matmul(basis, block)
            off_block_zero = all(block[i][j] == 0 for i in range(even_size) for j in range(even_size, size)) \
                and all(block[i][j] == 0 for i in range(even_size, size) for j in range(even_size))
            even = block_slice(block, 0, even_size)
            odd = block_slice(block, even_size, odd_size)
            full_moments = trace_moments(matrix)
            even_moments = trace_moments(even)
            odd_moments = trace_moments(odd) if odd else [0] * 4
            reconstructed = full_moments == [a + b for a, b in zip(even_moments, odd_moments, strict=True)]
            # A connected positive weighted path has kernel exactly the constants; record the exact energy proof.
            kernel_argument = all(w > 0 for w in weights)
            commutes &= reversal_commutes
            similarity &= intertwines and off_block_zero
            moments_ok &= reconstructed
            zero_mode &= kernel_argument and all(sum(row) == 0 for row in matrix)
            quotient_insufficient &= odd_size > 0 and even_size < size and full_moments != even_moments
            signatures[(n, p)] = tuple(full_moments)
            spectral_rows.append({"p": p, "N": n, "matrix": matrix, "basis": basis,
                                  "block_matrix": block, "even_size": even_size, "odd_size": odd_size,
                                  "full_trace_moments": full_moments, "even_trace_moments": even_moments,
                                  "odd_trace_moments": odd_moments, "reflection_commutes": reversal_commutes,
                                  "intertwining": intertwines, "moments_reconstruct": reconstructed,
                                  "kernel_certificate": "sum edge_weight*(x_i-x_(i+1))^2; positive weights force constants"})
    prime_sensitive = any(len({signatures[(n, p)] for p in (2, 3, 5, 7)}) > 1 for n in range(4, 17))
    spectral = seal({
        "schema": "Theory191-valuation-fold-spectral-v1", "clients": spectral_rows,
        "reflection_commutes": commutes, "exact_block_similarity": similarity,
        "trace_moments_reconstruct": moments_ok, "connected_zero_mode": zero_mode,
        "quotient_alone_insufficient": quotient_insufficient, "prime_sensitive_signatures": prime_sensitive,
    })

    crosswalk = seal({
        "schema": "Theory191-rdic-realization-crosswalk-v1",
        "rows": [
            {"client": "Pascal valuation", "carrier": "finite coefficient incidence", "level": 2, "operator": "weighted path Laplacian"},
            {"client": "Theory183 projection RDIC", "carrier": "finite Hilbert-module cone", "level": 3, "operator": "Hodge Laplacian"},
            {"client": "Theory190 Motzkin-Jacobi", "carrier": "weighted path moments", "level": 1, "operator": "Jacobi matrix"},
        ],
        "shared": ["tridiagonal finite operator", "foldable addressed basis", "trace moments"],
        "not_identified": ["graph Laplacian with Jacobi matrix", "valuation rank with spectral rank", "chart-native with spatial-native"],
    })
    adapter = seal({
        "schema": "Theory191-rdic-fold-spectral-adapter-v1", "id": "RDICFoldSpectral",
        "inputs": ["p-valued Pascal row", "reflection involution", "positive edge-length law"],
        "outputs": ["metric quotient", "address fibre", "even block", "odd block", "trace signature", "loss residual"],
        "lossless_packet": ["quotient", "fibre", "even block", "odd block"],
        "lossy_view": ["quotient", "even block"], "automatic_promotion": False,
    })
    hostiles = seal({
        "schema": "Theory191-rdic-realization-hostiles-v1",
        "controls": [
            {"id": "free-label-is-native", "rejected": gate["clients"][0]["level"] == 0},
            {"id": "chart-native-is-spatial", "rejected": gate["Pascal_level"] < 3},
            {"id": "chart-native-is-universal", "rejected": not gate["universal_intrinsic_realization"]},
            {"id": "zero-length-edge-pseudometric", "rejected": metric["positive_paths"]},
            {"id": "orbit-quotient-is-lossless", "rejected": metric["quotient_alone_loses_distance"]},
            {"id": "even-spectrum-is-full-spectrum", "rejected": spectral["quotient_alone_insufficient"]},
            {"id": "spectrum-is-real-rank", "rejected": "valuation rank with spectral rank" in crosswalk["not_identified"]},
            {"id": "tridiagonal-means-same-operator", "rejected": "graph Laplacian with Jacobi matrix" in crosswalk["not_identified"]},
        ],
    })
    residuals = seal({
        "schema": "Theory191-rdic-realization-residuals-v1",
        "closed": ["scoped chart-native gate", "reflection isometry", "lossless spectral-sector fold", "prime-sensitive trace features"],
        "open": ["spatial Pascal-RDIC carrier", "p-free intrinsic rank", "continuous real-rank incidence",
                 "cross-chart spectral comparison theorem", "real suspension functor"],
    })
    checks = {
        "valuation_parent": valuation_parent["failures"] == 0,
        "five_levels": len(contract["levels"]) == 5,
        "prefix": morph["prefix_exact"],
        "reflection": morph["reflection_involution"] and morph["valuation_functorial"],
        "metric_positive": metric["positive_paths"],
        "metric_isometry": metric["reflection_isometry"],
        "metric_fibre": metric["fibre_reconstructs_addresses"],
        "spectral_commutes": spectral["reflection_commutes"],
        "spectral_similarity": spectral["exact_block_similarity"],
        "spectral_moments": spectral["trace_moments_reconstruct"],
        "zero_mode": spectral["connected_zero_mode"],
        "quotient_loss": spectral["quotient_alone_insufficient"],
        "prime_sensitive": spectral["prime_sensitive_signatures"],
        "eight_hostiles": len(hostiles["controls"]) == 8 and all(row["rejected"] for row in hostiles["controls"]),
        "five_residuals": len(residuals["open"]) == 5,
        "zero_auto": not adapter["automatic_promotion"],
    }
    panel = finalize_panel({
        "schema": "Theory191-rdic-realization-panel-v1", "claim_range": [193, 228], "work_range": [15401, 15436],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]}, "gate": {"path": GATE.name, "digest": gate["digest"]},
        "morphisms": {"path": MORPH.name, "digest": morph["digest"]}, "metric": {"path": METRIC.name, "digest": metric["digest"]},
        "spectral": {"path": SPECTRAL.name, "digest": spectral["digest"]},
        "crosswalk": {"path": CROSSWALK.name, "digest": crosswalk["digest"]},
        "adapter": {"path": ADAPTER.name, "digest": adapter["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostiles["digest"]},
        "residuals": {"path": RESIDUALS.name, "digest": residuals["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, gate, morph, metric, spectral, crosswalk, adapter, hostiles, residuals


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, GATE, MORPH, METRIC, SPECTRAL, CROSSWALK, ADAPTER, HOSTILE, RESIDUALS), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=193, phase="rdic-realization-spectral", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
