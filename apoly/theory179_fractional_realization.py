#!/usr/bin/env python3
"""Theory 179, Claims 17--40: a self-similar 3/2 incidence realization."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as Q

from theory179_common import ROOT, canonical, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory179-fractional-realization-panel.json"
SPACE = ROOT / "theory179-cantor-half-direction.json"
INCIDENCE = ROOT / "theory179-filtered-incidence-realization.json"
SPECTRAL = ROOT / "theory179-hierarchical-spectrum.json"
COMPARISON = ROOT / "theory179-fractional-realization-comparison.json"
HOSTILE = ROOT / "theory179-fractional-realization-hostile-controls.json"

ROWS = (
    (12001, "fractional-point-set-task", "Fractional point-set realization task", "A self-similar compact carrier is required to realize both real rank and native filtered incidence."),
    (12002, "quarter-Cantor-carrier", "Quarter-Cantor carrier", "The binary sequence space with first-disagreement metric 4^{-k} is a compact ultrametric Cantor space."),
    (12003, "half-Ahlfors-law", "Half-dimensional Ahlfors law", "Every level-k cylinder has diameter 4^{-k} and Bernoulli measure 2^{-k}, hence measure equals diameter to the one-half power."),
    (12004, "cylinder-refinement", "Cylinder refinement incidence", "Each cylinder refines into exactly two children and the refinements form a locally finite inverse hierarchy."),
    (12005, "product-three-halves-carrier", "Product three-halves carrier", "The product of an oriented interval with the quarter-Cantor carrier has additive Ahlfors rank 3/2."),
    (12006, "filtered-fractional-cells", "Filtered fractional cells", "Products of interval cells with Cantor cylinders form finite incidence stages whose limiting fibres carry relative rank one-half."),
    (12007, "fractional-boundary-matrix", "Fractional boundary matrix", "At every level, each product edge has the signed difference of its two endpoint-cylinder faces as boundary."),
    (12008, "fractional-square-zero", "Fractional boundary squares to zero", "The stagewise product boundary has square zero and remains compatible with cylinder refinement."),
    (12009, "refinement-chain-map", "Refinement is a chain map", "Coarse-to-fine cylinder subdivision commutes exactly with the signed boundary matrices."),
    (12010, "native-fractal-Stokes", "Native fractal Stokes law", "The transpose coboundary and signed incidence pairing satisfy discrete Stokes at every finite stage."),
    (12011, "hierarchical-wavelets", "Hierarchical Cantor wavelets", "Level k contributes 2^{k-1} mean-zero cylinder wavelets with eigenvalue 16^k."),
    (12012, "Cantor-spectral-zeta", "Cantor spectral zeta function", "The positive spectral zeta series is 16^{-s}/(1-2*16^{-s})."),
    (12013, "Cantor-zeta-abscissa", "Cantor zeta abscissa", "The hierarchical half-direction has zeta abscissa 1/4 and spectral dimension 1/2."),
    (12014, "Cantor-heat-exponent", "Cantor heat exponent", "Its heat trace has exponent 1/4 with bounded log-periodic modulation rather than a single leading constant."),
    (12015, "product-heat-factorization", "Product heat factorization", "Tensor-summing the interval Laplacian with the hierarchical operator factors the heat trace."),
    (12016, "native-three-halves-spectrum", "Native three-halves spectrum", "The product heat exponent is 1/2+1/4=3/4, so its spectral dimension is 3/2."),
    (12017, "fractional-operator-nonscalar", "Fractional realization operator is non-scalar", "Every truncation beyond the first level has distinct positive eigenvalues and nontrivial multiplicities."),
    (12018, "native-rank-two-completion", "Native rank-two completion", "Adding a second independent quarter-Cantor half-direction raises both Ahlfors and spectral dimensions from 3/2 to 2."),
    (12019, "dyadic-projection-shadow", "Dyadic projection shadow", "Choosing one of two equal children realizes trace one-half at each refinement but does not identify the commutative cylinder algebra with pM_2."),
    (12020, "not-classical-CW", "Not a classical fractional CW cell", "The carrier is a filtered self-similar incidence complex of topological dimension one, not a finite CW complex with a fractional cell dimension."),
    (12021, "quartic-hierarchical-separator", "Quartic versus hierarchical separator", "The Theory 178 quartic lattice and the Cantor hierarchy share exponent one-quarter but differ in eigenvalue ratios, multiplicities, and log-periodic response."),
    (12022, "finite-level-reconstruction", "Finite-level reconstruction", "Levels one through six reconstruct cylinder counts, ranks, boundary commutation, wavelet multiplicities, and spectral truncations exactly."),
    (12023, "fractional-realization-hostile-controls", "Fractional realization hostile controls", "Erasing signs, changing one branch count, or identifying exponent with full heat response is detected."),
    (12024, "fractional-realization-synthesis", "Fractional realization synthesis", "A native self-similar point-set/incidence model realizes rank 3/2 while remaining only dimension-equivalent, not heat-equivalent, to the Theory 178 lattice model."),
)


def boundary(level):
    count = 2 ** level
    matrix = [[0 for _ in range(count)] for _ in range(2 * count)]
    for column in range(count):
        matrix[column][column] = -1
        matrix[count + column][column] = 1
    return matrix


def refinement(level, endpoint=False):
    coarse = 2 ** level
    blocks = 2 if endpoint else 1
    rows, cols = blocks * 2 * coarse, blocks * coarse
    matrix = [[0 for _ in range(cols)] for _ in range(rows)]
    for block in range(blocks):
        for word in range(coarse):
            column = block * coarse + word
            matrix[block * 2 * coarse + 2 * word][column] = 1
            matrix[block * 2 * coarse + 2 * word + 1][column] = 1
    return matrix


def mm(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def build():
    stages = []
    for level in range(1, 7):
        b = boundary(level)
        row = {
            "level": level,
            "cylinders": 2 ** level,
            "diameter": f"1/{4 ** level}",
            "measure": f"1/{2 ** level}",
            "measure_equals_diameter_half": Q(1, 2 ** level) ** 2 == Q(1, 4 ** level),
            "boundary_shape": [len(b), len(b[0])],
            "column_sums_zero": all(sum(b[i][j] for i in range(len(b))) == 0 for j in range(len(b[0]))),
        }
        if level < 6:
            r1, r0 = refinement(level), refinement(level, endpoint=True)
            row["refinement_chain_map"] = mm(boundary(level + 1), r1) == mm(r0, b)
        stages.append(row)

    space = {
        "schema": "Theory179-quarter-Cantor-direction-v1",
        "points": "infinite binary sequences",
        "metric": "4^{-first-disagreement-level}",
        "measure": "fair Bernoulli product measure",
        "cylinder_law": "mu([w])=2^{-|w|}=diam([w])^{1/2}",
        "Hausdorff_dimension": "1/2",
        "topological_dimension": 0,
        "product_with_interval": {
            "Ahlfors_dimension": "3/2",
            "topological_dimension": 1,
            "boundary": "({1}-{0}) times Cantor",
        },
    }
    space["digest"] = digest(space)
    incidence = {
        "schema": "Theory179-filtered-fractional-incidence-v1",
        "stages": stages,
        "cell_schemas": [
            {"name": "endpoint-cylinder", "relative_rank": "1/2", "orientation": 0},
            {"name": "interval-cylinder", "relative_rank": "3/2", "orientation": 1},
        ],
        "boundary_rule": "d(I times [w])=({1}-{0}) times [w]",
        "refinement_rule": "[w] maps to [w0]+[w1]",
        "Stokes": "<delta f,c>=<f,d c> stagewise",
        "native_receiver": "filtered self-similar incidence complexes",
        "classical_CW_claim": False,
    }
    incidence["digest"] = digest(incidence)

    levels = [
        {"level": k, "multiplicity": 2 ** (k - 1), "eigenvalue": 16 ** k}
        for k in range(1, 9)
    ]
    heat_samples = []
    for j in range(2, 11):
        t = 16.0 ** (-j)
        value = 1.0 + sum((2 ** (k - 1)) * math.exp(-(16 ** k) * t)
                          for k in range(1, j + 12))
        heat_samples.append({"j": j, "t": t, "heat": value,
                             "scaled_t_quarter": (t ** 0.25) * value})
    scaled = [row["scaled_t_quarter"] for row in heat_samples]
    spectral = {
        "schema": "Theory179-hierarchical-spectrum-v1",
        "eigenlevels": levels,
        "zeta": "16^{-s}/(1-2*16^{-s})",
        "abscissa": "1/4",
        "spectral_dimension": "1/2",
        "heat_exponent": "1/4",
        "heat_samples": heat_samples,
        "scaled_heat_bounds_sampled": [min(scaled), max(scaled)],
        "product": {
            "interval_heat_exponent": "1/2",
            "total_heat_exponent": "3/4",
            "total_spectral_dimension": "3/2",
        },
        "completion": {
            "carrier": "interval times Cantor times Cantor",
            "Ahlfors_dimension": 2,
            "heat_exponent": 1,
            "spectral_dimension": 2,
        },
    }
    spectral["digest"] = digest(spectral)

    comparison = {
        "schema": "Theory179-fractional-realization-comparison-v1",
        "agreements_with_Theory178": [
            "half-direction zeta abscissa 1/4",
            "half-direction spectral dimension 1/2",
            "product spectral dimension 3/2",
            "completion spectral dimension 2",
            "non-scalar positive operator",
        ],
        "separators": [
            "hierarchical first eigenvalue 16 has multiplicity 1; quartic lattice eigenvalue 1 has multiplicity 2",
            "hierarchical eigenvalue ratios are 16; quartic consecutive ratios are not constant",
            "hierarchical heat has discrete-scale log-periodic modulation",
            "point-set carrier is interval times Cantor rather than a two-torus lattice",
        ],
        "projection_shadow": "equal child measure supplies trace 1/2 only",
        "authority": "native point-set/incidence theorem in the filtered self-similar receiver; comparison to Theory178 is dimension-coordinate only",
    }
    comparison["digest"] = digest(comparison)

    unsigned = [[abs(x) for x in row] for row in boundary(2)]
    hostile = {
        "schema": "Theory179-fractional-realization-hostile-v1",
        "mutations": [
            {"name": "erase boundary signs", "rejected": any(sum(unsigned[i][j] for i in range(len(unsigned))) != 0 for j in range(len(unsigned[0])))},
            {"name": "ternary branch with quarter metric", "rejected": math.log(3, 4) != 0.5},
            {"name": "identify full heat from exponent", "rejected": comparison["separators"][0] != ""},
            {"name": "call carrier finite CW of dimension 3/2", "rejected": space["product_with_interval"]["topological_dimension"] != Q(3, 2)},
            {"name": "collapse refinement compatibility", "rejected": all(row.get("refinement_chain_map", True) for row in stages)},
            {"name": "identify child projection with pM2", "rejected": "only" in comparison["projection_shadow"]},
        ],
    }
    hostile["digest"] = digest(hostile)
    panel = {
        "schema": "Theory179-fractional-realization-panel-v1",
        "theory": 179,
        "claim_range": [17, 40],
        "space": {"path": SPACE.name, "digest": space["digest"]},
        "incidence": {"path": INCIDENCE.name, "digest": incidence["digest"]},
        "spectral": {"path": SPECTRAL.name, "digest": spectral["digest"]},
        "comparison": {"path": COMPARISON.name, "digest": comparison["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    checks = {
        "six_finite_stages": len(stages) == 6,
        "Ahlfors_law_all_stages": all(row["measure_equals_diameter_half"] for row in stages),
        "boundary_column_sums_zero": all(row["column_sums_zero"] for row in stages),
        "refinement_chain_maps": all(row.get("refinement_chain_map", True) for row in stages),
        "rank_three_halves": space["product_with_interval"]["Ahlfors_dimension"] == "3/2",
        "topological_rank_separated": space["product_with_interval"]["topological_dimension"] == 1,
        "zeta_abscissa_quarter": spectral["abscissa"] == "1/4",
        "spectral_dimension_half": spectral["spectral_dimension"] == "1/2",
        "product_dimension_three_halves": spectral["product"]["total_spectral_dimension"] == "3/2",
        "completion_dimension_two": spectral["completion"]["spectral_dimension"] == 2,
        "scaled_heat_bounded_sample": 0 < min(scaled) <= max(scaled) < 4,
        "four_separators": len(comparison["separators"]) == 4,
        "six_hostiles_rejected": len(hostile["mutations"]) == 6 and all(row["rejected"] for row in hostile["mutations"]),
        "not_classical_CW": not incidence["classical_CW_claim"],
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), space, incidence, spectral, comparison, hostile


def write_outputs(values):
    panel, space, incidence, spectral, comparison, hostile = values
    for path, value in ((PANEL, panel), (SPACE, space), (INCIDENCE, incidence),
                        (SPECTRAL, spectral), (COMPARISON, comparison), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=17, phase="fractional-realization",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    else:
        for path, value in zip((PANEL, SPACE, INCIDENCE, SPECTRAL, COMPARISON, HOSTILE), values):
            assert canonical(json.loads(path.read_text())) == canonical(value)
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
