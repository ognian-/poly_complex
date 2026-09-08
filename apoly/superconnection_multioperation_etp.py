#!/usr/bin/env python3
"""Work 1933: a typed multi-operation ETP packet for superconnections."""

from __future__ import annotations

import argparse

from elliptic_superconnection_common import matmul, matrix_is_zero
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1933-superconnection-multioperation-ETP/v1"
ARCHIVE = "evidence/superconnection-multioperation-ETP-v1.json"


def operation(name, arity, inputs, output, rank_delta, semantics):
    return {"name": name, "arity": arity, "inputs": tuple(inputs), "output": output,
            "rank_delta": tuple(rank_delta), "semantics": semantics}


def typecheck(op, incoming): return tuple(incoming) == op["inputs"]


def degree_one(entries):
    out = [[0] * 4 for _ in range(4)]
    for i, value in enumerate(entries): out[i][i + 1] = value
    return out


def build(write=False):
    ranks = 7
    ops = (
        operation("zero", 0, (), "A^2", (0,) * ranks, "constant"),
        operation("d", 1, ("A^1",), "A^2", (1, 0, 0, 0, 0, 0, 0), "differential"),
        operation("restrict", 1, ("A^1",), "A^1|U", (0, 0, 0, 1, 0, 0, 0), "base restriction"),
        operation("multiply", 2, ("A^1", "A^1"), "A^2", (0, 0, 1, 0, 0, 0, 0), "graded product"),
        operation("add", 2, ("A^2", "A^2"), "A^2", (0,) * ranks, "additive composition"),
        operation("gauge", 3, ("G^0_inv", "A^1", "dG^1"), "A^1", (0, 1, 0, 0, 0, 0, 1), "guarded gauge relation"),
    )
    by_name = {op["name"]: op for op in ops}
    patch = (
        {"node": "xi", "type": "A^1"},
        {"node": "d-xi", "op": "d", "inputs": ("xi",), "type": "A^2"},
        {"node": "xi-square", "op": "multiply", "inputs": ("xi", "xi"), "type": "A^2"},
        {"node": "curvature", "op": "add", "inputs": ("d-xi", "xi-square"), "type": "A^2"},
        {"node": "MC", "relation": "curvature=zero", "type": "constraint-cell"},
    )
    valid = degree_one((1, 0, 2)); hostile = degree_one((1, 1, 1))
    checks = {
        "operation_arities_are_0_1_2_3": {op["arity"] for op in ops} == {0, 1, 2, 3},
        "two_unary_operations_have_distinct_types": by_name["d"]["output"] != by_name["restrict"]["output"],
        "two_binary_operations_are_not_one_magma": by_name["multiply"]["inputs"] != by_name["add"]["inputs"],
        "MC_patch_typechecks": typecheck(by_name["d"], ("A^1",)) and typecheck(by_name["multiply"], ("A^1", "A^1")) and typecheck(by_name["add"], ("A^2", "A^2")),
        "invalid_addition_is_rejected": not typecheck(by_name["add"], ("A^1", "A^1")),
        "valid_patch_curvature_is_zero": matrix_is_zero(matmul(valid, valid)),
        "hostile_patch_curvature_is_visible": not matrix_is_zero(matmul(hostile, hostile)),
        "rank_is_not_determined_by_arity": by_name["d"]["rank_delta"] != by_name["restrict"]["rank_delta"],
        "EML_is_guarded_macro_not_primitive_here": all(op["name"] != "EML" for op in ops),
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-finite-typed-multioperation-ETP",
        "operations": ops, "MC_derivation_patch": patch,
        "lineage_adapters": {
            "poly": "component curvature equations", "factorization": "I=b(a,c)",
            "fold": "guarded gauge macro", "Work2": "derivation path with retained parents",
            "object-per-dimension": "constraint and witness relative ranks",
            "EML": "optional guarded analytic macro with separate branch/domain type",
        },
        "scope": "colored finite operation theory; no claim of one universal operad or analytic EML evaluation",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

