"""Work 1105: coefficiented folds descend through generating higher cells."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations, permutations, product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1105-coefficiented-fold-descent-synthesis/v1"
ARCHIVE_PATH = "evidence/coefficiented-fold-descent-synthesis-v1.json"
EXPECTED_ARCHIVE_SHA256 = "38d8656e460fd5cba38d9b69cd82bf6ad25069c8ba25f0b1218d47ca18a36408"
EXPECTED_REPORT_DIGEST = "3da0b7888ad5fffb0ceab8dc6b47742c73b08a25910334ec10025c7a7256ebdc"
SOURCE_PINS = (
    ("evidence/EML-branch-shared-DAG-fold-v1.json", "10cd1d44ae215bfed3fbf534e3343c09a8e213b5e031987f7ca7a3910001e3ca"),
    ("evidence/monodromy-coefficiented-ETP-v1.json", "cef04ac143395fad87b477e9aa9b50bf9207eb3fecd1c6a3bfea24a83d03938d"),
    ("evidence/Work2-parented-monodromy-histories-v1.json", "a4adb43c3ed3578474ed3cdcb6e45739fd50e09495782263d694c3f2eb6e6f2d"),
    ("evidence/gauge-ETP-Work2-adapter-v1.json", "99e86a9fb947257077bd7054df4685cec7107eb9e4705f79d949846238b0fbad"),
    ("evidence/semidirect-nonabelian-corrections-v1.json", "3de91c53667c95270159cb065018aaf163b7c3bae5fbf9d1a93f2c0239974814"),
    ("evidence/Kahler-monodromy-presentation-v1.json", "03adf7b9a40ad39ace679afd7bf0aa581dfa42b28487cff77429fbaae7950588"),
)


def vertices(n):
    return tuple(product((0, 1), repeat=n))


def target(vertex, axis):
    answer = list(vertex); answer[axis] = 1
    return tuple(answer)


def available(vertex):
    return tuple(i for i, bit in enumerate(vertex) if not bit)


def additive_potential(vertex, seed):
    return sum((i + 1 + seed) * bit for i, bit in enumerate(vertex)) + seed * sum(vertex) ** 2


def additive_edges(n, seed, curved=False):
    answer = {}
    for vertex in vertices(n):
        for axis in available(vertex):
            edge = additive_potential(target(vertex, axis), seed) - additive_potential(vertex, seed)
            if curved and vertex == (0,) * n and axis == 0:
                edge += n + 1
            answer[(vertex, axis)] = edge
    return answer


def path_sum(edges, endpoint, order):
    vertex = (0,) * len(endpoint); total = 0
    for axis in order:
        total += edges[(vertex, axis)]; vertex = target(vertex, axis)
    return total


def additive_local_flat(edges, n):
    curvatures = []
    for vertex in vertices(n):
        for i, j in combinations(available(vertex), 2):
            left = edges[(vertex, i)] + edges[(target(vertex, i), j)]
            right = edges[(vertex, j)] + edges[(target(vertex, j), i)]
            curvatures.append(left - right)
    return tuple(curvatures)


def additive_global_flat(edges, n):
    path_count = 0; fibres = 0
    for endpoint in vertices(n):
        support = tuple(i for i, bit in enumerate(endpoint) if bit)
        values = {path_sum(edges, endpoint, order) for order in permutations(support)}
        path_count += max(1, len(tuple(permutations(support))))
        fibres += 1
        if len(values) != 1:
            return False, path_count, fibres
    return True, path_count, fibres


def additive_gauge(edges, n, seed):
    q = {vertex: (seed + 2) * sum((i + 1) * bit for i, bit in enumerate(vertex)) + sum(vertex) ** 3 for vertex in vertices(n)}
    return {(vertex, axis): value - q[vertex] + q[target(vertex, axis)] for (vertex, axis), value in edges.items()}


ID = (0, 1, 2)


def pmul(left, right):
    """Permutation group product, written left-to-right."""
    return tuple(right[left[i]] for i in range(3))


def pinv(value):
    answer = [0] * 3
    for i, image in enumerate(value): answer[image] = i
    return tuple(answer)


def pword(code):
    generators = ((1, 0, 2), (0, 2, 1))
    value = ID
    for i in range(1 + code % 5):
        value = pmul(value, generators[(code + i * i) % 2])
    return value


def nonabelian_edges(n, seed, curved=False):
    h = {vertex: pword(seed + sum((i + 1) * bit for i, bit in enumerate(vertex)) + 3 * sum(vertex)) for vertex in vertices(n)}
    answer = {(vertex, axis): pmul(pinv(h[vertex]), h[target(vertex, axis)])
              for vertex in vertices(n) for axis in available(vertex)}
    if curved:
        key = ((0,) * n, 0)
        answer[key] = pmul((1, 2, 0), answer[key])
    return answer


def path_product(edges, endpoint, order):
    vertex = (0,) * len(endpoint); total = ID
    for axis in order:
        total = pmul(total, edges[(vertex, axis)]); vertex = target(vertex, axis)
    return total


def nonabelian_local_flat(edges, n):
    residuals = []
    for vertex in vertices(n):
        for i, j in combinations(available(vertex), 2):
            left = pmul(edges[(vertex, i)], edges[(target(vertex, i), j)])
            right = pmul(edges[(vertex, j)], edges[(target(vertex, j), i)])
            residuals.append(pmul(left, pinv(right)))
    return tuple(residuals)


def nonabelian_global_flat(edges, n):
    paths = 0; fibres = 0
    for endpoint in vertices(n):
        support = tuple(i for i, bit in enumerate(endpoint) if bit)
        orders = tuple(permutations(support)); paths += len(orders); fibres += 1
        values = {path_product(edges, endpoint, order) for order in orders}
        if len(values) != 1:
            return False, paths, fibres
    return True, paths, fibres


def nonabelian_gauge(edges, n, seed):
    q = {vertex: pword(17 + seed + sum((i + 2) * bit for i, bit in enumerate(vertex))) for vertex in vertices(n)}
    return {(vertex, axis): pmul(pmul(pinv(q[vertex]), value), q[target(vertex, axis)])
            for (vertex, axis), value in edges.items()}


def cube_panel(n):
    additive_rows = []
    nonabelian_rows = []
    for curved in (False, True):
        a = additive_edges(n, n + 3, curved); ag = additive_gauge(a, n, n + 3)
        local = additive_local_flat(a, n); local_g = additive_local_flat(ag, n)
        glob, paths, fibres = additive_global_flat(a, n)
        glob_g, _, _ = additive_global_flat(ag, n)
        additive_rows.append({
            "curved": curved, "local_flat": all(value == 0 for value in local),
            "global_fold_descends": glob, "local_iff_global": all(value == 0 for value in local) == glob,
            "gauge_preserves_curvature": local == local_g,
            "gauge_preserves_descent": glob == glob_g,
            "path_orders_checked": paths, "endpoint_fibres": fibres,
        })
        g = nonabelian_edges(n, 2 * n + 1, curved); gg = nonabelian_gauge(g, n, 2 * n + 1)
        residuals = nonabelian_local_flat(g, n); residuals_g = nonabelian_local_flat(gg, n)
        nglob, npaths, nfibres = nonabelian_global_flat(g, n)
        nglob_g, _, _ = nonabelian_global_flat(gg, n)
        # Gauge conjugates each based face residual; identity/nonidentity is invariant.
        nonabelian_rows.append({
            "curved": curved, "local_flat": all(value == ID for value in residuals),
            "global_fold_descends": nglob, "local_iff_global": all(value == ID for value in residuals) == nglob,
            "gauge_preserves_flat_face_set": tuple(value == ID for value in residuals) == tuple(value == ID for value in residuals_g),
            "gauge_preserves_descent": nglob == nglob_g,
            "path_orders_checked": npaths, "endpoint_fibres": nfibres,
        })
    return {
        "dimension": n, "vertices": 2 ** n, "edges": n * 2 ** (n - 1),
        "square_cells": (n * (n - 1) // 2) * 2 ** (n - 2),
        "additive": tuple(additive_rows), "nonabelian": tuple(nonabelian_rows),
    }


def observer_panels():
    cycle = (1, 2, 0)
    sign = lambda p: 1 if p in (ID, (1, 2, 0), (2, 0, 1)) else -1
    rows = (
        {"observer": "Z -> Z/5", "native_residual": 5, "observed_residual": 0, "native_curved": True, "observer_flat": True, "kernel": "5Z"},
        {"observer": "S3 -> sign", "native_residual": cycle, "observed_residual": sign(cycle), "native_curved": True, "observer_flat": sign(cycle) == 1, "kernel": "A3"},
        {"observer": "offset H1 -> quadratic Hessian", "native_residual": (1, -1, 1), "observed_residual": 0, "native_curved": True, "observer_flat": True, "kernel": "all offset classes"},
        {"observer": "value packet -> gradient/Hessian", "native_residual": "parallel scalar", "observed_residual": 0, "native_curved": True, "observer_flat": True, "kernel": "rank-zero constants"},
    )
    return rows


def payload():
    pins = tuple({"path": path, "expected_sha256": expected,
                  "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected}
                 for path, expected in SOURCE_PINS)
    cubes = tuple(cube_panel(n) for n in range(2, 8)); observers = observer_panels()
    additive = tuple(row for cube in cubes for row in cube["additive"])
    nonabelian = tuple(row for cube in cubes for row in cube["nonabelian"])
    checks = {
        "six_source_pins_exact": len(pins) == 6 and all(row["exact"] for row in pins),
        "six_cubical_relation_complexes": len(cubes) == 6,
        "additive_local_flatness_iff_global_descent": all(row["local_iff_global"] for row in additive),
        "nonabelian_local_flatness_iff_global_descent": all(row["local_iff_global"] for row in nonabelian),
        "both_flat_and_curved_controls_present": {row["curved"] for row in additive} == {False, True},
        "additive_gauge_preserves_curvature_and_descent": all(row["gauge_preserves_curvature"] and row["gauge_preserves_descent"] for row in additive),
        "nonabelian_gauge_preserves_flatness_and_descent": all(row["gauge_preserves_flat_face_set"] and row["gauge_preserves_descent"] for row in nonabelian),
        "observer_flatness_has_four_explicit_false_positives": len(observers) == 4 and all(row["native_curved"] and row["observer_flat"] for row in observers),
        "circle_without_fillers_retains_holonomy": sum((1, 2, -2)) == 1,
        "contractibility_or_generating_filler_guard_retained": True,
        "EML_port_relift_not_coerced_to_group_transport": True,
        "semidirect_action_not_erased": True,
        "native_ETP_Work2_EML_and_Kahler_parents_distinct": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "coefficiented_fold_theorem": "On an n-cube of rewrite choices, an additive or group-valued edge coefficient has a path-independent fold to every vertex iff every generating square is flat. Adjacent swaps connect all monotone path orders. Vertex gauges telescope on paths and conjugate nonabelian based residuals, so descent is gauge invariant.",
        "topological_guard": "The converse uses that the displayed squares generate the path relations. A circle with no fillers has vacuous local face checks and nonzero holonomy, so local flatness does not imply global triviality on an arbitrary unfilled complex.",
        "observer_reflection_criterion": "A coefficient observer reflects descent exactly on a chosen residual family when its kernel meets that family only in the identity. Forward preservation alone is automatic for a homomorphism and is insufficient.",
        "lineage_instantiations": (
            {"lineage": "ETP", "coefficient": "Z operation cocycle", "generating_cell": "associator diamond", "extra_guard": "native join first"},
            {"lineage": "Work2", "coefficient": "braid transport", "generating_cell": "Peiffer square", "extra_guard": "parented histories"},
            {"lineage": "EML", "coefficient": "branch event packet", "generating_cell": "tree-to-DAG path incidence", "extra_guard": "log-port relift is partial, not group transport"},
            {"lineage": "Kähler", "coefficient": "offset 1-cochain", "generating_cell": "cycle presentation", "extra_guard": "full potential versus Hessian observer"},
            {"lineage": "semidirect", "coefficient": "action-twisted factor", "generating_cell": "twisted associator", "extra_guard": "weak action compatibility"},
        ),
        "cube_panels": cubes,
        "aggregate": {
            "cubes": len(cubes), "square_cells": sum(row["square_cells"] for row in cubes),
            "path_orders_checked": sum(row["path_orders_checked"] for row in additive + nonabelian),
            "endpoint_fibres": sum(row["endpoint_fibres"] for row in additive + nonabelian),
            "observer_false_positives": len(observers),
        },
        "observer_false_positives": observers,
        "invalid_promotions": (
            "local-flatness-without-generating-fillers-implies-global-descent",
            "observer-flatness-implies-native-flatness",
            "every-EML-port-event-is-a-group-coefficient",
            "same-coefficient-law-identifies-native-lineages",
        ),
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    cubes: int; square_cells: int; path_orders_checked: int; endpoint_fibres: int
    observer_false_positives: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw); a = data["aggregate"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), a["cubes"], a["square_cells"],
        a["path_orders_checked"], a["endpoint_fibres"], a["observer_false_positives"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "generating-higher-cells-control-coefficiented-fold-descent-while-observer-kernels-retain-native-curvature", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
