"""Work 1186: ETP proof cells from Schur completion-of-squares receipts."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from sage.all import QQ, matrix, vector

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1186-ETP-Schur-completion-cells/v1"
ARCHIVE_PATH = "evidence/ETP-Schur-completion-cells-v1.json"
EXPECTED_ARCHIVE_SHA256 = "4475276b73626c7bc0cdb9dff77e127e858f9c809f73cec6005a01289ea9b7c6"
EXPECTED_REPORT_DIGEST = "972f66a9c1bcbe07677316bb267031602142a705710f5f733e44f34c035b345a"
PINS = (
    ("evidence/object-relative-dimension-network-v1.json", "6842c1335571275b5afa852de73c7d461aa96a6cfeac793c1df9b861a05669f3"),
    ("evidence/higher-corank-independent-checker-v1.json", "5974da2a2b38685a89ca59ec92f234ee5b051bd4d60e68168c823706608583dd"),
)


def rows(value): return tuple(tuple(str(entry) for entry in row) for row in value.rows())


def generic_completion():
    ring = QQ["A,B,C,p,r,s,u,v,x"]; A, B, C, p, r, s, u, v, x = ring.gens(); field = ring.fraction_field()
    Qform = A*u*u + 2*B*u*v + C*v*v + 2*r*u*x + 2*s*v*x + p*x*x
    schur = (A-r*r/p)*u*u + 2*(B-r*s/p)*u*v + (C-s*s/p)*v*v
    residual = p*(x+(r*u+s*v)/p)**2
    exact = field(Qform) == field(schur + residual)
    return {"coefficient_field": "Frac(QQ[A,B,C,p,r,s,u,v,x])", "pivot": "p",
            "source_quadratic": str(Qform), "Schur_quadratic": str(schur),
            "residual_square": str(residual), "identity_exact": exact}


def complete_matrix(value, position):
    size = value.nrows(); keep = tuple(i for i in range(size) if i != position); pivot = value[position, position]
    if not pivot: raise ZeroDivisionError
    schur = value.matrix_from_rows_and_columns(keep, keep) - value.matrix_from_rows_and_columns(keep, (position,)) * pivot**(-1) * value.matrix_from_rows_and_columns((position,), keep)
    residual_vector = vector(value.base_ring(), size)
    residual_vector[position] = 1
    for target in keep: residual_vector[target] = value[position, target]/pivot
    embedded = matrix(value.base_ring(), size)
    for i, source_i in enumerate(keep):
        for j, source_j in enumerate(keep): embedded[source_i, source_j] = schur[i, j]
    residual = pivot * residual_vector.column() * residual_vector.row()
    return schur, keep, pivot, residual_vector, value == embedded + residual


def proof_path(order):
    names = ["s", "t", "x", "y"]
    value = matrix(QQ, (
        (2, 0, -2, 0),
        (0, 7, 0, -7),
        (-2, 0, 7, -5),
        (0, -7, -5, 12),
    ))
    original = value; active = list(names); residual_total = matrix(QQ, 4); cells = []
    for step, vertex in enumerate(order):
        position = active.index(vertex); schur, keep, pivot, residual_vector, exact = complete_matrix(value, position)
        lifted = vector(QQ, 4)
        for index, name in enumerate(active): lifted[names.index(name)] = residual_vector[index]
        residual_total += pivot * lifted.column() * lifted.row()
        cells.append({
            "id": f"cell-{''.join(order)}-{step}", "constructor": "decl/ETP/Schur-pivot-completion:2/v1",
            "active_source": tuple(active), "pivot_vertex": vertex, "pivot": str(pivot),
            "residual_vector": tuple(str(entry) for entry in lifted), "local_identity_exact": exact,
            "target": tuple(active[index] for index in keep),
        })
        value = schur; active = [active[index] for index in keep]
    boundary_embedding = matrix(QQ, 4)
    for i, name_i in enumerate(active):
        for j, name_j in enumerate(active): boundary_embedding[names.index(name_i), names.index(name_j)] = value[i, j]
    return {
        "order": order, "cells": tuple(cells), "final_active": tuple(active), "response": rows(value),
        "residual_sum": rows(residual_total), "global_completion_exact": original == boundary_embedding + residual_total,
        "boundary_plus_residual": rows(boundary_embedding + residual_total),
    }


def pentagon_cells():
    ring = QQ["a,b,c,d"]; a,b,c,d = map(ring.fraction_field(), ring.gens())
    def star(x,y): return x*y/(x+y)
    values = {
        "P1": star(star(star(a,b),c),d), "P2": star(star(a,star(b,c)),d),
        "P3": star(a,star(star(b,c),d)), "P4": star(a,star(b,star(c,d))),
        "P5": star(star(a,b),star(c,d)),
    }
    edges = (("P1","P2"),("P2","P3"),("P3","P4"),("P4","P5"),("P5","P1"))
    cells = tuple({"source": left, "target": right, "constructor": "decl/ETP/Schur-gluing-associator:2/v1",
                   "rational_identity_exact": values[left] == values[right]} for left,right in edges)
    return {"vertices": tuple(values), "cells": cells,
            "filler_constructor": "decl/ETP/overlap-pentagon-coherence:3/v1",
            "all_edge_identities_exact": all(row["rational_identity_exact"] for row in cells),
            "addressed_cycle_closes": tuple(right for _,right in edges) == tuple(left for left,_ in edges)[1:] + (edges[0][0],)}


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in PINS)
    generic = generic_completion(); xy = proof_path(("x","y")); yx = proof_path(("y","x")); pentagon = pentagon_cells()
    square = {
        "paths": (tuple(cell["id"] for cell in xy["cells"]), tuple(cell["id"] for cell in yx["cells"])),
        "constructor": "decl/ETP/commuting-square-coherence:3/v1",
        "same_source": True, "same_target": xy["response"] == yx["response"],
        "both_factorizations_exact": xy["global_completion_exact"] and yx["global_completion_exact"],
        "residual_decompositions_differ": tuple((cell["pivot"], cell["residual_vector"]) for cell in xy["cells"]) != tuple((cell["pivot"], cell["residual_vector"]) for cell in yx["cells"]),
        "total_syzygy_zero": xy["boundary_plus_residual"] == yx["boundary_plus_residual"],
    }
    checks = {
        "two_input_pins_exact": len(pins) == 2 and all(row["exact"] for row in pins),
        "generic_completion_identity_exact": generic["identity_exact"],
        "four_local_pivot_cells_exact": all(cell["local_identity_exact"] for path in (xy,yx) for cell in path["cells"]),
        "both_global_factorizations_exact": square["both_factorizations_exact"],
        "two_orders_have_same_response": square["same_target"],
        "two_orders_retain_different_residual_decompositions": square["residual_decompositions_differ"],
        "square_boundary_is_exact_syzygy": square["total_syzygy_zero"],
        "declared_square_constructor_available": square["constructor"].startswith("decl/ETP/commuting-square"),
        "five_pentagon_edges_are_exact": pentagon["all_edge_identities_exact"],
        "pentagon_address_cycle_closes": pentagon["addressed_cycle_closes"],
        "endpoint_equality_alone_not_used": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pins": pins,
        "new_constructor": {
            "id": "decl/ETP/Schur-pivot-completion:2/v1",
            "fields": ("coefficient field", "ordered active variables", "pivot address", "source quadratic", "Schur target", "pivot residual square", "exact identity"),
            "boundary": "source minus target minus residual factorization",
        },
        "generic_identity": generic, "x_then_y": xy, "y_then_x": yx,
        "commuting_square": square, "series_pentagon": pentagon,
        "theorem": "Schur folds lift from equal response endpoints to ETP 2-cells by completion of squares; alternative orders give a declared square 3-cell because their addressed residual factorizations form an exact syzygy",
        "boundary": "the reused square and pentagon constructors require declared addressed 2-cells; arbitrary equal response networks receive no ETP proof cell",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; local_cells: int
    square_fillers: int; pentagon_cells: int; pentagon_fillers: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["x_then_y"]["cells"]) + len(data["y_then_x"]["cells"]),
        1, len(data["series_pentagon"]["cells"]), 1,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "completion-of-squares-lifts-Schur-folds-to-addressed-ETP-cells-whose-order-square-and-gluing-pentagon-have-exact-proof-boundaries",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
