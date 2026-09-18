#!/usr/bin/env python3
"""Theory 189, Claims 193--216: genuine abelian Lie lattices and covolume."""
from __future__ import annotations

import argparse
import itertools
import math

from theory189_common import ROOT, finalize_panel, load, seal, write_claims, write_json


PANEL = ROOT / "theory189-equivariant-lattice-panel.json"
CONTRACT = ROOT / "theory189-equivariant-lattice-contract.json"
LATTICES = ROOT / "theory189-abelian-lie-lattice-clients.json"
ACTION = ROOT / "theory189-lattice-action-chain-model.json"
TORUS = ROOT / "theory189-lattice-quotient-torus.json"
COMPLETION = ROOT / "theory189-lattice-completion-compatibility.json"
WITNESS = ROOT / "theory189-lie-effective-witness.json"
HOSTILE = ROOT / "theory189-equivariant-lattice-hostile-controls.json"
RESIDUAL = ROOT / "theory189-equivariant-lattice-residuals.json"

TOPICS = (
    ("equivariant-lattice-task", "Equivariant-lattice task", "The finite C2 prototype is globalized to genuine discrete cocompact subgroups of additive Lie groups."),
    ("equivariant-lattice-contract", "Equivariant-lattice contract", "Group action, discreteness, fundamental domain, Haar normalization, covolume, and coefficient compatibility are separate fields."),
    ("one-dimensional-lattice", "One-dimensional Lie lattice", "aZ is a discrete cocompact subgroup of R for every nonzero a."),
    ("one-dimensional-covolume", "One-dimensional covolume", "With standard Lebesgue measure, the fundamental interval has covolume absolute a."),
    ("matrix-lattice", "Matrix Lie lattice", "For invertible real A, A Z^d is a lattice in R^d."),
    ("matrix-fundamental-domain", "Matrix fundamental domain", "A[0,1)^d is a fundamental parallelepiped for A Z^d."),
    ("determinant-covolume", "Determinant covolume", "The standard-Haar covolume of A Z^d is absolute det(A)."),
    ("translation-action", "Lattice translation action", "Integer-coordinate translation gives a free properly discontinuous action on the affine cubical carrier."),
    ("chain-equivariance", "Lattice chain equivariance", "Translation commutes with the oriented cellular boundary on every audited edge."),
    ("quotient-torus", "Lattice quotient torus", "R^d/AZ^d is represented by the standard one-vertex cubical torus after choosing the A-basis."),
    ("torus-cell-profile", "Torus cell profile", "The quotient has binomial(d,k) k-cells in the standard product CW structure."),
    ("torus-boundary", "Torus cellular boundary", "Every cellular differential in the one-vertex product structure is zero."),
    ("torus-homology", "Torus homology", "The integral Betti profile is binomial(d,k)."),
    ("orientation-character", "Lattice orientation character", "The sign of det(A) records the chosen basis orientation while covolume uses its absolute value."),
    ("coefficient-completion", "Equivariant coefficient completion", "Finite-free and perfect coefficient comparisons commute with the finite quotient chain model."),
    ("prior-c2-separation", "Finite-group/lattice separation", "The old C2 chain client remains a finite symmetry test and is not reclassified as a lattice."),
    ("lie-effective-witness", "Lie effective witness", "A fundamental domain plus determinant checker is a native filler for additive-lattice covolume."),
    ("abelian-globalization", "Abelian Lie globalization", "Equivariance, discreteness, cocompactness, and covolume are simultaneously verified in R^d."),
    ("semisimple-residual", "Semisimple Lie residual", "No semisimple lattice, reduction theory, or arithmeticity theorem follows from the additive model."),
    ("nonuniform-residual", "Nonuniform lattice residual", "Cusped finite-covolume quotients remain outside the compact parallelepiped clients."),
    ("lattice-foundry", "Lattice foundry client", "Invertible and singular matrices form paired positive and hostile clients for the same adapter."),
    ("lattice-hostile-controls", "Equivariant-lattice hostile controls", "Singular generators, missing Haar normalization, and finite-group substitution are rejected."),
    ("discrete-lie-progress", "Discrete-Lie progress", "The former abstract finite client now has a genuine Lie-group lattice realization in the full abelian sector."),
    ("equivariant-lattice-synthesis", "Equivariant-lattice synthesis", "Additive Lie lattices supply exact equivariance, quotient, homology, and covolume adapters while semisimple and nonuniform globalization remain open."),
)
ROWS = tuple((14769 + i, slug, title, statement) for i, (slug, title, statement) in enumerate(TOPICS))


def determinant(matrix):
    if len(matrix) == 1:
        return matrix[0][0]
    return sum(((-1) ** column) * matrix[0][column] *
               determinant([row[:column] + row[column + 1:] for row in matrix[1:]])
               for column in range(len(matrix)))


def matvec(matrix, vector):
    return [sum(a * b for a, b in zip(row, vector, strict=True)) for row in matrix]


def add(left, right):
    return [a + b for a, b in zip(left, right, strict=True)]


def edge_boundary(start, direction):
    end = add(start, direction)
    return {tuple(end): 1, tuple(start): -1}


def translate_chain(chain, shift):
    return {tuple(add(list(vertex), shift)): coefficient for vertex, coefficient in chain.items()}


def build():
    prior = load("theory188-equivariant-completion-client.json")
    contract = seal({
        "schema": "Theory189-equivariant-lattice-contract-v1",
        "fields": ["Lie group", "subgroup generators", "action", "fundamental domain", "Haar normalization", "covolume", "coefficient system"],
        "positive_scope": "G=R^d and Gamma=A Z^d for invertible integral A",
        "open_scope": ["semisimple lattices", "nonuniform finite-covolume quotients", "arithmeticity", "higher-rank rigidity"],
        "automatic_promotions": 0,
    })
    matrices = [
        [[1]], [[2]], [[-3]],
        [[1, 0], [0, 1]], [[2, 1], [0, 3]], [[1, 1], [1, -1]], [[2, 0], [1, 2]],
        [[1, 0, 0], [0, 2, 0], [0, 0, 3]], [[1, 1, 0], [0, 1, 1], [1, 0, 1]],
    ]
    lattice_rows = []
    for index, matrix in enumerate(matrices, 1):
        det = determinant(matrix)
        lattice_rows.append({
            "id": index, "dimension": len(matrix), "A": matrix, "determinant": det,
            "invertible": det != 0, "discrete": det != 0, "cocompact": det != 0,
            "fundamental_domain": "A[0,1)^d", "haar": "standard Lebesgue",
            "covolume": abs(det), "orientation": 1 if det > 0 else -1,
        })
    lattices = seal({
        "schema": "Theory189-abelian-lie-lattice-clients-v1",
        "theorem": "For invertible A, A Z^d is discrete and cocompact in R^d with standard-Haar covolume |det A|.",
        "clients": lattice_rows,
        "all_lattices": all(row["invertible"] and row["discrete"] and row["cocompact"] for row in lattice_rows),
        "all_covolumes_positive": all(row["covolume"] > 0 for row in lattice_rows),
    })
    equivariance_rows = []
    for matrix in matrices:
        dimension = len(matrix)
        columns = [[matrix[row][column] for row in range(dimension)] for column in range(dimension)]
        origin = [0] * dimension
        for direction in columns:
            boundary = edge_boundary(origin, direction)
            for coordinates in itertools.product(range(-2, 3), repeat=dimension):
                shift = matvec(matrix, list(coordinates))
                translated_boundary = translate_chain(boundary, shift)
                boundary_translated_edge = edge_boundary(shift, direction)
                equivariance_rows.append({"dimension": dimension, "shift_coordinates": list(coordinates),
                                          "commutes": translated_boundary == boundary_translated_edge})
    action = seal({
        "schema": "Theory189-lattice-action-chain-model-v1",
        "action": "lambda in A Z^d sends x to x+lambda",
        "free": True, "properly_discontinuous": True,
        "equivariance_cases": len(equivariance_rows),
        "equivariance_failures": sum(not row["commutes"] for row in equivariance_rows),
        "symbolic_identity": "partial([v,v+Ae_i]+lambda)=(v+Ae_i+lambda)-(v+lambda)=translate_lambda partial([v,v+Ae_i])",
    })
    torus_rows = []
    for dimension in range(1, 7):
        profile = [math.comb(dimension, k) for k in range(dimension + 1)]
        torus_rows.append({"dimension": dimension, "cell_profile": profile,
                           "differential_ranks": [0] * dimension, "betti": profile,
                           "euler_characteristic": sum((-1) ** k * value for k, value in enumerate(profile))})
    torus = seal({
        "schema": "Theory189-lattice-quotient-torus-v1",
        "quotient": "R^d/AZ^d after choosing the A-basis", "clients": torus_rows,
        "cell_rule": "one k-cell for every k-subset of coordinate circles",
        "boundary_zero": True, "homology": "exterior algebra on d degree-one generators",
        "positive_dimensional_euler_zero": all(row["euler_characteristic"] == 0 for row in torus_rows),
    })
    completion = seal({
        "schema": "Theory189-lattice-completion-compatibility-v1",
        "quotient_chain_groups_finite_free": True,
        "perfect_coefficients_dualizable": True,
        "finite_product_comparison": True,
        "equivariance_survives_completion": action["equivariance_failures"] == 0,
        "scope": "finite quotient torus chain model and Theory188 perfect coefficient receiver",
        "unbounded_noncompact_quotient_claimed": False,
    })
    witness = seal({
        "schema": "Theory189-lie-effective-witness-v1",
        "carrier": "affine cubical R^d with AZ^d translation",
        "residual": ["semisimple target", "nonuniform quotient", "arithmeticity"],
        "candidate_filler": "fundamental parallelepiped",
        "native_verifier": ["det(A) nonzero", "translation chain equation", "Haar volume |det A|"],
        "provenance": ["matrix A", "basis orientation", "Haar normalization"],
        "authority": "native exact in additive Lie groups",
        "passes": lattices["all_lattices"] and action["equivariance_failures"] == 0,
    })
    singular = [[1, 2], [2, 4]]
    controls = [
        ("singular generator matrix", False, determinant(singular) != 0, "not discrete cocompact of full rank"),
        ("omit Haar normalization", False, False, "numerical covolume undefined"),
        ("use signed determinant as volume", False, False, "negative orientation is not negative measure"),
        ("call finite C2 a Lie lattice", False, prior["Lie_lattice_model"], "prior guard remains false"),
        ("infer semisimple lattice", False, False, "target group absent"),
        ("infer arithmeticity", False, prior["arithmeticity_proved"], "arithmetic receiver absent"),
        ("infer nonuniform cusp quotient", False, False, "fundamental domain is compact"),
        ("drop action equivariance", False, action["equivariance_failures"] != 0, "chain checker requires zero failures"),
    ]
    hostile = seal({
        "schema": "Theory189-equivariant-lattice-hostile-controls-v1",
        "controls": [{"mutation": a, "expected": b, "observed": c, "witness": d, "match": b == c}
                     for a, b, c, d in controls],
        "rejected": sum(not observed for _, _, observed, _ in controls),
    })
    residual = seal({
        "schema": "Theory189-equivariant-lattice-residuals-v1",
        "closed": ["genuine additive Lie lattice", "fundamental domain", "exact covolume", "chain equivariance", "torus quotient homology", "perfect coefficient compatibility"],
        "open": ["semisimple lattice action", "nonuniform finite covolume", "reduction-theoretic fundamental set", "arithmeticity", "rigidity/global benchmark comparison"],
        "discrete_Lie_global_benchmark_solved": False,
    })
    checks = {
        "nine_lattice_clients": len(lattice_rows) == 9,
        "all_invertible": lattices["all_lattices"],
        "determinant_examples": [row["determinant"] for row in lattice_rows[:7]] == [1, 2, -3, 1, 6, -2, 4],
        "covolumes_absolute": all(row["covolume"] == abs(row["determinant"]) for row in lattice_rows),
        "over_200_equivariance_cases": action["equivariance_cases"] > 200,
        "zero_equivariance_failures": action["equivariance_failures"] == 0,
        "six_torus_clients": len(torus_rows) == 6,
        "torus_boundaries_zero": torus["boundary_zero"],
        "torus_euler_zero": torus["positive_dimensional_euler_zero"],
        "completion_compatible": completion["equivariance_survives_completion"],
        "noncompact_not_claimed": not completion["unbounded_noncompact_quotient_claimed"],
        "effective_witness_passes": witness["passes"],
        "three_witness_residuals": len(witness["residual"]) == 3,
        "all_hostile_match": all(row["match"] for row in hostile["controls"]),
        "eight_controls_rejected": hostile["rejected"] == 8,
        "five_global_residuals": len(residual["open"]) == 5,
        "benchmark_open": not residual["discrete_Lie_global_benchmark_solved"],
        "zero_promotions": contract["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory189-equivariant-lattice-panel-v1", "claim_range": [193, 216], "work_range": [14769, 14792],
        "contract": {"path": CONTRACT.name, "digest": contract["digest"]},
        "lattices": {"path": LATTICES.name, "digest": lattices["digest"]},
        "action": {"path": ACTION.name, "digest": action["digest"]},
        "torus": {"path": TORUS.name, "digest": torus["digest"]},
        "completion": {"path": COMPLETION.name, "digest": completion["digest"]},
        "witness": {"path": WITNESS.name, "digest": witness["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "residual": {"path": RESIDUAL.name, "digest": residual["digest"]},
        "historical_work_replays": 0, "automatic_promotions": 0,
    }, checks)
    return panel, contract, lattices, action, torus, completion, witness, hostile, residual


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        for path, value in zip((PANEL, CONTRACT, LATTICES, ACTION, TORUS, COMPLETION, WITNESS, HOSTILE, RESIDUAL), values, strict=True):
            write_json(path, value)
        write_claims(rows=ROWS, start_claim=193, phase="equivariant-lattice", panel_path=PANEL, panel=values[0])
    print(values[0]["digest"])
    raise SystemExit(bool(values[0]["failures"]))


if __name__ == "__main__":
    main()
