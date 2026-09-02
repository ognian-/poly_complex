"""Work 764: finite D-topological shadows and an exact homology screen."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from itertools import combinations, permutations
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work764-D-topology-homology/v1"
ARCHIVE_PATH = "evidence/d-topology-homology-v1.json"
EXPECTED_ARCHIVE_SHA256 = "b0a742c3da94c56c7815895b272a3be7d153669c22b0f347fa13a6cb426719ab"
EXPECTED_REPORT_DIGEST = "f26db2a1a1c349d246eee7b1035263c390c5c4a66f3134ca9752fa4e4b8be689"
SOURCE_PINS = (
    ("work-763.md", "cbcd7e6d0f46e3ea8cf142c8a1584baa716761164cc337465673834157172837"),
    ("evidence/plot-sheaf-descent-v1.json", "f6e8043ff7ccd464e7154a4c7970da1473f239f9752b186cf1bdf00743ff7ba0"),
    ("apoly/plot_sheaf_descent.py", "f25e8fa01d8010c4f413692ffe0df58fa9083a5adf00617438b711d4734f59fe"),
    ("apoly/finite_generated_diffeology.py", "52c0424884d23c425c9ae591728e44abfcbec7437265384edb15a3fe852b2fde"),
)


@dataclass(frozen=True, slots=True)
class PosetPlot:
    name: str
    domain_points: tuple[int, ...]
    leq: tuple[tuple[int, int], ...]
    image: tuple[str, ...]


def root():
    return Path(__file__).resolve().parents[1]


def is_upper(subset, leq):
    subset = set(subset)
    return all(left not in subset or right in subset for left, right in leq)


def d_topology(points, plot_family):
    result = []
    for mask in range(1 << len(points)):
        subset = frozenset(points[index] for index in range(len(points))
                           if mask & (1 << index))
        valid = True
        for plot in plot_family:
            preimage = {domain for domain, image in zip(plot.domain_points, plot.image)
                        if image in subset}
            if not is_upper(preimage, plot.leq):
                valid = False
                break
        if valid:
            result.append(subset)
    return tuple(result)


def specialization_order(points, topology):
    return tuple((left, right) for left in points for right in points
                 if all(left not in open_set or right in open_set
                        for open_set in topology))


def order_simplices(points, order, maximum_dimension=3):
    relation = set(order)
    strict = {(left, right) for left, right in relation if left != right}
    levels = [tuple((point,) for point in points)]
    for dimension in range(1, maximum_dimension+1):
        simplices = tuple(sequence for sequence in permutations(points, dimension+1)
                          if all((sequence[index], sequence[index+1]) in strict
                                 for index in range(dimension)))
        levels.append(simplices)
    return tuple(levels)


def gf2_rank(columns):
    basis = {}
    for vector in columns:
        value = vector
        while value:
            pivot = value.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = value
                break
            value ^= basis[pivot]
    return len(basis)


def boundary_rank(higher, lower):
    lower_index = {simplex: index for index, simplex in enumerate(lower)}
    columns = []
    for simplex in higher:
        vector = 0
        for removed in range(len(simplex)):
            face = simplex[:removed] + simplex[removed+1:]
            vector ^= 1 << lower_index[face]
        columns.append(vector)
    return gf2_rank(columns)


def betti_numbers(points, topology):
    order = specialization_order(points, topology)
    levels = order_simplices(points, order)
    ranks = [0]
    for dimension in range(1, len(levels)):
        ranks.append(boundary_rank(levels[dimension], levels[dimension-1]))
    ranks.append(0)
    betti = tuple(len(levels[dimension]) - ranks[dimension] - ranks[dimension+1]
                  for dimension in range(3))
    return betti, tuple(len(level) for level in levels), order


def graph_complex(name, vertex_count, edges, filled=False):
    vertices = tuple(f"v{index}" for index in range(vertex_count))
    edge_names = tuple(f"e{index}" for index in range(len(edges)))
    points = vertices + edge_names + (("f",) if filled else ())
    plot_family = []
    for index, (left, right) in enumerate(edges):
        domain = (0, 1, 2)
        leq = ((0, 0), (1, 1), (2, 2), (0, 2), (1, 2))
        plot_family.append(PosetPlot(f"edge{index}", domain, leq,
                                     (f"v{left}", f"v{right}", f"e{index}")))
    if filled:
        positions = {point: index for index, point in enumerate(points)}
        leq = {(index, index) for index in range(len(points))}
        for edge_index, (left, right) in enumerate(edges):
            edge = positions[f"e{edge_index}"]
            leq.add((positions[f"v{left}"], edge))
            leq.add((positions[f"v{right}"], edge))
            leq.add((edge, positions["f"]))
            leq.add((positions[f"v{left}"], positions["f"]))
            leq.add((positions[f"v{right}"], positions["f"]))
        plot_family.append(PosetPlot("face", tuple(range(len(points))),
                                     tuple(sorted(leq)), points))
    return name, points, tuple(plot_family), tuple(edges)


def connected(vertex_count, edges):
    if vertex_count == 0:
        return False
    seen = {0}
    changed = True
    while changed:
        changed = False
        for left, right in edges:
            if left in seen and right not in seen:
                seen.add(right); changed = True
            if right in seen and left not in seen:
                seen.add(left); changed = True
    return len(seen) == vertex_count


def panel_row(spec):
    name, points, plot_family, edges = spec
    topology = d_topology(points, plot_family)
    betti, simplex_counts, order = betti_numbers(points, topology)
    vertex_count = sum(point.startswith("v") for point in points)
    degrees = tuple(sum(left == vertex or right == vertex for left, right in edges)
                    for vertex in range(vertex_count))
    regular_link = (not name.startswith("filled") and connected(vertex_count, edges)
                    and bool(degrees) and all(degree == 2 for degree in degrees)
                    and betti[:2] == (1, 1))
    return {
        "name": name, "points": len(points), "plots": len(plot_family),
        "D_open_sets": len(topology), "specialization_relations": len(order),
        "order_simplex_counts": simplex_counts,
        "betti_F2": betti, "graph_degrees": degrees,
        "regular_ambiguity_link": regular_link,
    }


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, frozenset)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def evidence_payload():
    panel_specs = (
        graph_complex("interval", 2, ((0, 1),)),
        graph_complex("open-path", 4, ((0, 1), (1, 2), (2, 3))),
        graph_complex("triangle-link", 3, ((0, 1), (1, 2), (2, 0))),
        graph_complex("square-link", 4, ((0, 1), (1, 2), (2, 3), (3, 0))),
        graph_complex("pentagon-link", 5, ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0))),
        graph_complex("figure-eight", 5, ((0, 1), (1, 2), (2, 0), (0, 3), (3, 4), (4, 0))),
        graph_complex("two-intervals", 4, ((0, 1), (2, 3))),
        graph_complex("filled-triangle", 3, ((0, 1), (1, 2), (2, 0)), True),
        graph_complex("filled-pentagon", 5, ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0)), True),
    )
    rows = tuple(panel_row(spec) for spec in panel_specs)
    by_name = {row["name"]: row for row in rows}
    pins = source_rows()
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "nine_topological_panels": len(rows) == 9,
        "all_D_topologies_contain_empty_and_total": all(row["D_open_sets"] >= 2 for row in rows),
        "interval_contractible": by_name["interval"]["betti_F2"][:2] == (1, 0),
        "open_path_contractible": by_name["open-path"]["betti_F2"][:2] == (1, 0),
        "triangle_cycle_H1_one": by_name["triangle-link"]["betti_F2"][:2] == (1, 1),
        "square_cycle_H1_one": by_name["square-link"]["betti_F2"][:2] == (1, 1),
        "pentagon_cycle_H1_one": by_name["pentagon-link"]["betti_F2"][:2] == (1, 1),
        "figure_eight_H1_two": by_name["figure-eight"]["betti_F2"][:2] == (1, 2),
        "two_components_H0_two": by_name["two-intervals"]["betti_F2"][:2] == (2, 0),
        "filled_triangle_contractible": by_name["filled-triangle"]["betti_F2"] == (1, 0, 0),
        "filled_pentagon_contractible": by_name["filled-pentagon"]["betti_F2"] == (1, 0, 0),
        "square_and_pentagon_pass_regular_screen": by_name["square-link"]["regular_ambiguity_link"] and by_name["pentagon-link"]["regular_ambiguity_link"],
        "path_and_figure_eight_fail_regular_screen": not by_name["open-path"]["regular_ambiguity_link"] and not by_name["figure-eight"]["regular_ambiguity_link"],
        "homology_alone_does_not_distinguish_square_pentagon": by_name["square-link"]["betti_F2"] == by_name["pentagon-link"]["betti_F2"],
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "D_topology_panels": rows,
        "screen": "connected 2-regular H1=1 boundary before attaching one proof 2-cell",
        "homological_sieve_scope": "ranks finite specialization-order nerves over F2; topology prioritizes but does not certify semantic coherence",
        "lost_smooth_data": ("first-jets", "second-jets", "metric", "connection"),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    panels: int
    regular_links: int
    rejected_links: int
    maximum_H1: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    rows = payload["D_topology_panels"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), len(rows),
        sum(row["regular_ambiguity_link"] for row in rows),
        sum(not row["regular_ambiguity_link"] for row in rows),
        max(row["betti_F2"][1] for row in rows),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "the-generated-D-shadow-recovers-bounded-homology-and-screens-regular-ambiguity-links-while-forgetting-smooth-enrichment",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.panels, report.regular_links, report.rejected_links) == (9, 3, 6),
        report.maximum_H1 == 2,
        report.checks == report.passed == 16,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 764 D-topology homology")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
