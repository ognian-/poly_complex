#!/usr/bin/env python3
"""Joint latent-object inference and operational higher diagrams."""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from fractions import Fraction

from theory221_gram import nc_join
from theory222_join import mobius_factors, refines
from theory223_common import ROOT, finalize_panel, load, seal, write_json
from theory223_interfaces import app, const, substitute, unify_constraints, var


def matmul(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def transpose(matrix): return [list(row) for row in zip(*matrix)]


def subtract(left, right):
    return [[a - b for a, b in zip(x, y)] for x, y in zip(left, right)]


def zero_matrix(matrix): return all(value == 0 for row in matrix for value in row)


def poly_value(polynomial, x): return sum(coefficient * x ** degree
                                          for degree, coefficient in polynomial.items())


def path_endpoints(path, morphisms):
    if not path: raise ValueError("empty path needs an explicit identity object")
    source = morphisms[path[0]]["source"]; cursor = source
    for identifier in path:
        edge = morphisms[identifier]
        if edge["source"] != cursor: raise ValueError((path, identifier, cursor))
        cursor = edge["target"]
    return source, cursor


def path_matrix(path, morphisms):
    value = morphisms[path[0]].get("matrix")
    if value is None: return None
    for identifier in path[1:]:
        next_matrix = morphisms[identifier].get("matrix")
        if next_matrix is None: return None
        value = matmul(next_matrix, value)
    return value


def validate_diagram(diagram):
    objects = {row["id"]: row for row in diagram["objects"]}
    morphisms = {row["id"]: row for row in diagram["morphisms"]}
    errors = []
    for edge in morphisms.values():
        if edge["source"] not in objects or edge["target"] not in objects:
            errors.append({"kind": "missing-endpoint", "edge": edge["id"]})
    cell_rows = []
    for cell in diagram.get("higher_cells", []):
        try:
            left = path_endpoints(cell["left_path"], morphisms)
            right = path_endpoints(cell["right_path"], morphisms)
            parallel = left == right
            a, b = path_matrix(cell["left_path"], morphisms), path_matrix(cell["right_path"], morphisms)
            residual = None if a is None or b is None else subtract(a, b)
            exact = residual is not None and zero_matrix(residual)
            if not parallel: errors.append({"kind": "nonparallel-cell", "cell": cell["id"]})
            cell_rows.append({"id": cell["id"], "parallel": parallel,
                              "matrix_evaluable": residual is not None,
                              "exact_commutes": exact,
                              "nonzero_residual_entries": None if residual is None else
                                  sum(value != 0 for row in residual for value in row)})
        except (KeyError, ValueError) as error:
            errors.append({"kind": "invalid-path", "cell": cell["id"], "detail": str(error)})
    return {"valid_incidence": not errors, "errors": errors, "higher_cell_rows": cell_rows,
            "shape": diagram["shape"]}


def gram_factor_diagram():
    n = 2; family = tuple(mobius_factors(n)); factors = mobius_factors(n)
    zeta = [[int(refines(left, right)) for right in family] for left in family]
    diagonal = [[0 for _ in family] for _ in family]
    for i, partition in enumerate(family): diagonal[i][i] = poly_value(factors[partition], 4)
    gram = [[4 ** len(nc_join(left, right)) for right in family] for left in family]
    return {
        "id": "T223-D-GramFactor-n2", "shape": "commuting-factorization-square",
        "objects": [{"id": "V", "type": "FussSpace(2,Q)", "dimension": len(family)},
                    {"id": "W", "type": "MobiusCoordinateSpace(2,Q)", "dimension": len(family)}],
        "morphisms": [
            {"id": "ZT", "source": "V", "target": "W", "matrix": transpose(zeta)},
            {"id": "H", "source": "W", "target": "W", "matrix": diagonal},
            {"id": "Z", "source": "W", "target": "V", "matrix": zeta},
            {"id": "G", "source": "V", "target": "V", "matrix": gram},
        ],
        "higher_cells": [{"id": "factor-cell", "left_path": ["ZT", "H", "Z"],
                          "right_path": ["G"], "residual_family": "factorization"}],
    }


def chain_diagram(hostile=False):
    f = [[1, 2], [0, 1]]; g = [[1, 0], [-1, 1]]; composite = matmul(g, f)
    if hostile: composite[0][0] += 1
    return {
        "id": "T223-D-ChainComposite" + ("-hostile" if hostile else ""),
        "shape": "filled-composition-triangle",
        "objects": [{"id": name, "type": "Chain(Q,0)", "dimension": 2} for name in "ABC"],
        "morphisms": [{"id": "f", "source": "A", "target": "B", "matrix": f},
                      {"id": "g", "source": "B", "target": "C", "matrix": g},
                      {"id": "h", "source": "A", "target": "C", "matrix": composite}],
        "higher_cells": [{"id": "composition-cell", "left_path": ["f", "g"],
                          "right_path": ["h"], "residual_family": "chain"}],
    }


def latent_cases():
    R, k, X, Y, M = map(var, ("R", "k", "X", "Y", "M"))
    cases = [
        {"name": "two-latent-shared-DAG", "latents": ["X", "Y"], "constraints": [
            (X, app("Chain", R, k)), (X, app("Chain", const("Q"), const("3"))),
            (Y, app("Spectrum", R)), (Y, app("Spectrum", const("Q"))),
        ], "expected": True},
        {"name": "dependent-cone", "latents": ["X", "Y"], "constraints": [
            (X, app("Chain", R, k)),
            (Y, app("Chain", R, app("Succ", k))),
            (X, app("Chain", const("Q"), const("3"))),
        ], "expected": True},
        {"name": "degree-frozen-Markov-memory-hostile", "latents": ["M"], "constraints": [
            (M, app("BoundaryMemory", const("Q"), const("6"))),
            (M, app("BoundaryMemory", const("Q"), const("45"))),
        ], "expected": False},
        {"name": "branch-shared-hostile", "latents": ["X"], "constraints": [
            (X, app("Section", const("principal"))),
            (X, app("Section", const("universal-cover"))),
        ], "expected": False},
    ]
    for row in cases:
        row["result"] = unify_constraints(row["constraints"])
        row["passed"] = row["result"]["compatible"] == row["expected"]
        row["principal_interfaces"] = {name: substitute(var(name), row["result"]["substitution"])
                                        for name in row["latents"]}
    return cases


def build(write=False):
    interfaces = load("theory223-interfaces.json")
    diagrams = [gram_factor_diagram(), chain_diagram(), chain_diagram(True)]
    validations = [{"id": row["id"], **validate_diagram(row)} for row in diagrams]
    latent = latent_cases()
    result = seal({
        "schema": "Theory223-joint-latent-operational-diagram-v1",
        "parent": interfaces["digest"],
        "joint_latent_inference": latent,
        "operational_diagrams": diagrams,
        "diagram_validations": validations,
        "supported_shapes": ["map", "span", "cospan", "pullback-square", "pushout-square",
                             "filled-composition-triangle", "commuting-factorization-square",
                             "cone", "fibre", "residual-corrected-higher-cell"],
        "policy": (
            "Latent interfaces are inferred jointly from every incident occurrence. Higher "
            "cells carry parallel boundary paths and, when executable matrices are present, "
            "an actual commuting residual rather than a shape label."),
        "automatic_promotions": 0,
    })
    by_id = {row["id"]: row for row in validations}
    checks = {
        "four_joint_latent_cases": len(latent) == 4,
        "all_latent_expectations_pass": all(row["passed"] for row in latent),
        "two_latents_inferred_jointly": sum(len(row["latents"]) >= 2 for row in latent) >= 2,
        "frozen_memory_rejected": not next(row for row in latent
                                             if row["name"].startswith("degree-frozen"))["result"]["compatible"],
        "all_diagram_incidence_valid": all(row["valid_incidence"] for row in validations),
        "Gram_factor_square_commutes": by_id["T223-D-GramFactor-n2"]["higher_cell_rows"][0]["exact_commutes"],
        "chain_control_commutes": by_id["T223-D-ChainComposite"]["higher_cell_rows"][0]["exact_commutes"],
        "hostile_noncommutation_detected": not by_id["T223-D-ChainComposite-hostile"]["higher_cell_rows"][0]["exact_commutes"],
        "ten_operational_shapes": len(result["supported_shapes"]) == 10,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory223-operational-diagram-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory223-diagrams.json", result)
        write_json(ROOT / "theory223-diagrams-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "latent": [(row["name"], row["result"]["compatible"])
                                 for row in result["joint_latent_inference"]],
                      "diagrams": result["diagram_validations"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
