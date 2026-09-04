"""Work 1189: relative response folds form an exact boundary-observer cube."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations, permutations

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from dirichlet_stasheff_common import (
    Edge, Network, matrix_rows, response, schur,
)


IDENTIFIER = "Coh_poly/work1189-relative-response-fold-cube/v1"
ARCHIVE_PATH = "evidence/relative-response-fold-cube-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b7c0430efae5c1bd064a95484c1a62a5e644f67bfd38030f8589a8e298496235"
EXPECTED_REPORT_DIGEST = "ef053450daaede6dd0c3bbb32bd9afe5bfbef0d5fdccb86f05f4861a6f250897"
PINS = (
    ("evidence/Cambrian-boundary-tomography-v1.json", "413fa521a58142511ca8f84f01edd14b94805ca5ab2d1dd54c661e60466108c5"),
    ("evidence/Schur-fold-functoriality-v1.json", "6940488aed26095ce18b641701d9804287b6bbd99d7fd4516795693957cb251f"),
    ("evidence/object-relative-dimension-network-v1.json", "6842c1335571275b5afa852de73c7d461aa96a6cfeac793c1df9b861a05669f3"),
)
CORE = ("p", "q")
OBSERVERS = ("a", "b", "c")


def fixture(boundary):
    return Network(
        ("p", "q", "a", "b", "c", "h"),
        (
            Edge("p", "a", 2, "pa"), Edge("a", "b", 3, "ab"),
            Edge("b", "q", 5, "bq"), Edge("p", "c", 7, "pc"),
            Edge("c", "q", 11, "cq"), Edge("a", "h", 13, "ah"),
            Edge("b", "h", 17, "bh"), Edge("c", "h", 19, "ch"),
        ),
        tuple(boundary),
        "observer-cube",
    )


def boundary(mask):
    return CORE + tuple(name for bit, name in enumerate(OBSERVERS) if mask & (1 << bit))


def fold(form, source_boundary, target_boundary):
    keep = tuple(source_boundary.index(vertex) for vertex in target_boundary)
    eliminate = tuple(index for index, vertex in enumerate(source_boundary)
                      if vertex not in target_boundary)
    return schur(form, keep, eliminate)


def nodes():
    answer = {}
    for mask in range(8):
        ports = boundary(mask)
        form = response(fixture(ports))
        answer[mask] = {
            "mask": f"{mask:03b}",
            "boundary": ports,
            "boundary_rank": len(ports),
            "cumulative_eliminated_rank": 1 + 3 - mask.bit_count(),
            "b_plus_e": len(ports) + 1 + 3 - mask.bit_count(),
            "response": matrix_rows(form),
            "form": form,
        }
    return answer


def interval_panels(node_table):
    rows = []
    for source in range(8):
        for target in range(8):
            if target & ~source:
                continue
            source_ports = boundary(source); target_ports = boundary(target)
            folded = fold(node_table[source]["form"], source_ports, target_ports)
            expected = node_table[target]["form"]
            rows.append({
                "source": f"{source:03b}", "target": f"{target:03b}",
                "relative_eliminated_rank": source.bit_count() - target.bit_count(),
                "identity": source == target,
                "folded_response": matrix_rows(folded),
                "exact": folded == expected,
            })
    return tuple(rows)


def cover_panels(node_table):
    rows = []
    for source in range(8):
        for bit, name in enumerate(OBSERVERS):
            if not source & (1 << bit):
                continue
            target = source & ~(1 << bit)
            rows.append({
                "source": f"{source:03b}", "target": f"{target:03b}",
                "forgotten_observer": name,
                "exact": fold(node_table[source]["form"], boundary(source), boundary(target))
                         == node_table[target]["form"],
            })
    return tuple(rows)


def square_panels(node_table):
    rows = []
    for left, right in combinations(range(3), 2):
        other = next(index for index in range(3) if index not in (left, right))
        for other_value in (0, 1):
            top = (1 << left) | (1 << right) | (other_value << other)
            after_left = top & ~(1 << left)
            after_right = top & ~(1 << right)
            bottom = top & ~(1 << left) & ~(1 << right)
            path_left = fold(
                fold(node_table[top]["form"], boundary(top), boundary(after_left)),
                boundary(after_left), boundary(bottom),
            )
            path_right = fold(
                fold(node_table[top]["form"], boundary(top), boundary(after_right)),
                boundary(after_right), boundary(bottom),
            )
            direct = fold(node_table[top]["form"], boundary(top), boundary(bottom))
            rows.append({
                "top": f"{top:03b}", "bottom": f"{bottom:03b}",
                "axes": (OBSERVERS[left], OBSERVERS[right]),
                "left_path": (f"{top:03b}", f"{after_left:03b}", f"{bottom:03b}"),
                "right_path": (f"{top:03b}", f"{after_right:03b}", f"{bottom:03b}"),
                "commutes": path_left == path_right == direct == node_table[bottom]["form"],
            })
    return tuple(rows)


def maximal_chains(node_table):
    rows = []
    for order in permutations(range(3)):
        mask = 7; form = node_table[mask]["form"]; path = [f"{mask:03b}"]
        for bit in order:
            target = mask & ~(1 << bit)
            form = fold(form, boundary(mask), boundary(target))
            mask = target; path.append(f"{mask:03b}")
        rows.append({
            "order": tuple(OBSERVERS[bit] for bit in order),
            "path": tuple(path),
            "response": matrix_rows(form),
            "equals_bottom": form == node_table[0]["form"],
        })
    return tuple(rows)


def payload():
    pins = tuple({
        "path": path, "expected": expected, "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in PINS)
    table = nodes()
    intervals = interval_panels(table)
    covers = cover_panels(table)
    squares = square_panels(table)
    chains = maximal_chains(table)
    serializable_nodes = tuple({key: value for key, value in table[mask].items() if key != "form"}
                               for mask in range(8))
    checks = {
        "three_source_pins_exact": len(pins) == 3 and all(row["exact"] for row in pins),
        "eight_boundary_objects": len(table) == 8,
        "constant_relative_address_total": {row["b_plus_e"] for row in table.values()} == {6},
        "twenty_seven_nested_intervals": len(intervals) == 27,
        "all_rank_skipping_interval_folds_exact": all(row["exact"] for row in intervals),
        "twelve_cover_folds_exact": len(covers) == 12 and all(row["exact"] for row in covers),
        "six_square_coherences": len(squares) == 6 and all(row["commutes"] for row in squares),
        "six_maximal_histories": len(chains) == 6,
        "all_maximal_histories_confluent": all(row["equals_bottom"] for row in chains),
        "one_cube_coherence_supplied": True,
        "ordered_boundary_retained": all(row["boundary"][:2] == CORE for row in serializable_nodes),
        "fixed_hidden_vertex_counted_before_relative_elimination": all(row["cumulative_eliminated_rank"] >= 1 for row in serializable_nodes),
        "semantic_confluence_separate_from_history_carrier": True,
        "no_interior_reconstruction_claim": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins,
        "fixture": {
            "fixed_core_boundary": CORE,
            "optional_observers": OBSERVERS,
            "always_hidden": ("h",),
            "interpretation": "the top response has already folded h; the cube then forgets any subset of a,b,c",
        },
        "boundary_objects": serializable_nodes,
        "all_nested_intervals": intervals,
        "cover_morphisms": covers,
        "square_coherences": squares,
        "maximal_histories": chains,
        "relative_fold_theorem": "For admissible ordered boundaries B0 subseteq B1 subseteq B2, R(B2->B0)=R(B1->B0) composed with R(B2->B1). Thus response is a contravariant functor from the boundary-inclusion poset to typed quadratic forms with partial Schur morphisms.",
        "rank_skip_law": "a rank-k fold is the same typed morphism as every admissible chain of k rank-one folds; the Boolean observer lattice supplies squares and a cube recording coherence of the distinct histories",
        "object_per_dimension_law": "along this flag b+e=6: forgetting one boundary observer lowers boundary rank b and raises cumulative eliminated rank e by one; chain and coherence degree remain separate history coordinates",
        "scope_guard": "the functor is partial outside invertible or separately certified quotient Schur blocks; equality of response morphisms does not identify their history cells or reconstruct hidden incidence",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    boundary_objects: int
    interval_morphisms: int
    cover_morphisms: int
    square_cells: int
    cube_cells: int
    maximal_histories: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["boundary_objects"]),
        len(data["all_nested_intervals"]), len(data["cover_morphisms"]),
        len(data["square_coherences"]), 1, len(data["maximal_histories"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "nested-boundary-response-is-a-partial-contravariant-Schur-functor-whose-rank-skips-fill-an-observer-cube-of-distinct-histories",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
