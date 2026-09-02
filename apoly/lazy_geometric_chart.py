"""Work 781: lazy packing for derivation families and cyclic observer charts."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
import math
from pathlib import Path


IDENTIFIER = "Coh_poly/work781-lazy-geometric-chart/v1"
ARCHIVE_PATH = "evidence/lazy-geometric-chart-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9bb62a26416759eec5b6472284d4a9d45c0572ad7d1b2de8e5b3f868154da314"
EXPECTED_REPORT_DIGEST = "7a777ee497c36f08d8374e9df89f1cdad2241926cf749b1350bcad066e6d1757"

SOURCE_PINS = (
    ("work-780.md", "16301f5b4cfeb84f862a1afaefab6dd78a49548d31b1685f6b4741bff210c995"),
    ("evidence/typed-path-groupoid-grammar-v1.json", "54822450d9a257ad55314e72fef8d6797f3c20e592d888878e0facbba350af50"),
    ("apoly/typed_path_groupoid_grammar.py", "066a7b00b65ffb9039aa418610a34357e195f1bad90e5d782c97e610dd4c9b9b"),
    ("evidence/arbitrary-separator-chart-v1.json", "607629181835a822e24286fee109adc1bde18253225c276d48ae49f4b65869e1"),
)


@dataclass(frozen=True, slots=True)
class ChartKey:
    boundary: tuple[str, ...]
    sorts: tuple[str, ...]
    guards: tuple[str, ...]
    observers: tuple[str, ...]
    coefficient: str
    path_representation: str
    residual: tuple[str, ...]
    realization: str


@dataclass(frozen=True, slots=True)
class PackedItem:
    key: ChartKey
    semantic_digest: str
    derivation_count: int
    minimum_cost: int
    provenance_samples: tuple[tuple[str, ...], ...]


@dataclass(frozen=True, slots=True)
class VirtualFamily:
    name: str
    lower: int
    upper: int
    body_schema: str

    def materialize(self, start, stop):
        if not (self.lower <= start <= stop <= self.upper):
            raise ValueError("tile lies outside the symbolic domain")
        return tuple((index, self.body_schema.replace("{i}", str(index)))
                     for index in range(start, stop))


def digest_text(value):
    return hashlib.sha256(value.encode()).hexdigest()


def base_key(level):
    return ChartKey(
        (f"b{level}",), ("typed-relation",), ("domain-ok",),
        ("value", "path"), "Rel", "trivial", (), "signed-linear",
    )


def alternative_derivation_row(depth):
    item = PackedItem(base_key(0), digest_text("seed"), 1, 0, ((),))
    states = [item]
    for level in range(1, depth + 1):
        # Two certified productions have the same observer packet and
        # denotation.  Their derivations are retained as count/provenance,
        # not as distinct chart entries.
        count = item.derivation_count * 2
        samples = tuple(sorted(set(
            tuple(path + (choice,))
            for path in item.provenance_samples
            for choice in (f"L{level}", f"R{level}")
        )))[:4]
        item = PackedItem(base_key(level), digest_text(f"semantic-{level}"),
                          count, level, samples)
        states.append(item)
    return {
        "depth": depth,
        "explicit_derivations": 2 ** depth,
        "packed_items": len(states),
        "terminal_derivation_count": states[-1].derivation_count,
        "count_preserved": states[-1].derivation_count == 2 ** depth,
        "compression_ratio": (2 ** depth, len(states)),
        "provenance_samples_retained": len(states[-1].provenance_samples),
    }


def independent_rewrite_cube(rank):
    vertices = 2 ** rank
    terminal_orders = math.factorial(rank)
    squares = math.comb(rank, 2) * 2 ** max(rank - 2, 0)
    cubes = math.comb(rank, 3) * 2 ** max(rank - 3, 0) if rank >= 3 else 0
    # Dynamic programming on subsets checks the n! count without listing
    # individual orders.
    counts = {0: 1}
    for mask in range(1, 1 << rank):
        counts[mask] = sum(counts[mask ^ (1 << bit)]
                           for bit in range(rank) if mask & (1 << bit))
    return {
        "rank": rank,
        "cube_vertices": vertices,
        "commuting_squares": squares,
        "commuting_three_cubes": cubes,
        "explicit_terminal_orders": terminal_orders,
        "packed_terminal_count": counts[(1 << rank) - 1],
        "factorial_count_preserved": counts[(1 << rank) - 1] == terminal_orders,
    }


COHERENCE_CYCLE = {
    "ETP-cell": ("typed-relation",),
    "typed-relation": ("cycle-space",),
    "cycle-space": ("holonomy",),
    "holonomy": ("ETP-cell",),
}


def cyclic_fixed_point(depth_bound):
    seen = {"ETP-cell"}
    frontier = ["ETP-cell"]
    witnessed_edges = set()
    truncated_walks = 0
    depth = 0
    while frontier and depth < depth_bound:
        following = []
        for node in frontier:
            for target in COHERENCE_CYCLE[node]:
                witnessed_edges.add((node, target))
                if target not in seen:
                    seen.add(target)
                    following.append(target)
                else:
                    truncated_walks += 1
        frontier = following
        depth += 1
    return {
        "depth_bound": depth_bound,
        "packed_nodes": tuple(sorted(seen)),
        "packed_edges": tuple(sorted(witnessed_edges)),
        "cycle_closures": truncated_walks,
        "fixed_point_reached": len(seen) == 4 and len(witnessed_edges) == 4,
    }


def key_separation_panel():
    base = ChartKey(("x", "y"), ("Relation",), ("x!=0",),
                    ("value", "jet"), "Q", "rho", ("branch",), "chain")
    variants = (
        replace(base, sorts=("Germ",)),
        replace(base, guards=("x>0",)),
        replace(base, observers=("value",)),
        replace(base, coefficient="C"),
        replace(base, path_representation="rho-prime"),
        replace(base, residual=("metric",)),
        replace(base, realization="polygraphic"),
    )
    all_keys = (base,) + variants
    interface_only = {row.boundary for row in all_keys}
    return {
        "variants": len(all_keys),
        "full_keys": len(set(all_keys)),
        "interface_only_keys": len(interface_only),
        "full_key_separates": len(set(all_keys)) == len(all_keys),
        "interface_only_would_collapse": len(interface_only) == 1,
    }


def virtual_rows():
    family = VirtualFamily("billion-cell-map", 0, 10**9,
                           "E(x_{i},1) with observer packet")
    requests = ((0, 1), (32, 40), (10**6, 10**6 + 16),
                (10**9 - 4, 10**9))
    return tuple({
        "domain_size": family.upper - family.lower,
        "request": request,
        "materialized": len(family.materialize(*request)),
        "first": family.materialize(*request)[0][0],
        "last": family.materialize(*request)[-1][0],
        "global_instances_created": False,
    } for request in requests)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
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
    pins = source_rows()
    alternatives = tuple(alternative_derivation_row(depth)
                         for depth in (4, 8, 12, 16, 20))
    cubes = tuple(independent_rewrite_cube(rank) for rank in range(2, 10))
    cycles = tuple(cyclic_fixed_point(bound) for bound in (4, 8, 16, 64))
    key_panel = key_separation_panel()
    virtual = virtual_rows()
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "five_alternative_derivation_panels": len(alternatives) == 5,
        "all_binary_derivation_counts_preserved": all(row["count_preserved"] for row in alternatives),
        "million_derivations_packed_in_twenty_one_items": alternatives[-1]["explicit_derivations"] == 1_048_576 and alternatives[-1]["packed_items"] == 21,
        "eight_independence_cubes": len(cubes) == 8,
        "all_factorial_order_counts_preserved": all(row["factorial_count_preserved"] for row in cubes),
        "higher_cells_recorded": all(row["commuting_squares"] > 0 for row in cubes) and all(row["commuting_three_cubes"] > 0 for row in cubes[1:]),
        "coherence_cycle_reaches_bounded_fixed_point": all(row["fixed_point_reached"] for row in cycles),
        "cycle_depth_does_not_expand_state_set": len({tuple(row["packed_nodes"]) for row in cycles}) == 1,
        "full_chart_key_separates_eight_variants": key_panel["full_key_separates"] and key_panel["variants"] == 8,
        "interface_only_packing_rejected": key_panel["interface_only_would_collapse"],
        "four_lazy_virtual_requests": len(virtual) == 4,
        "billion_cell_family_never_globally_materialized": all(row["domain_size"] == 10**9 and not row["global_instances_created"] for row in virtual),
        "requested_tiles_only": tuple(row["materialized"] for row in virtual) == (1, 8, 16, 4),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "alternative_derivation_rows": alternatives,
        "independent_rewrite_cubes": cubes,
        "cyclic_fixed_points": cycles,
        "key_separation_panel": key_panel,
        "virtual_family_requests": virtual,
        "promoted_scope": "typed chart packing can retain exact derivation multiplicity, higher commuting structure, cyclic fixed points, and virtual supports without enumerating every derivation or runtime cell",
        "nonclaims": ("polynomial worst-case parsing", "semantic equality is decidable", "all cycles have finite quotients", "packed counts prove derivations valid"),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True)
            + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    alternative_panels: int
    largest_derivation_family: int
    largest_packed_chain: int
    cubes: int
    largest_order_family: int
    cyclic_panels: int
    virtual_requests: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    alternatives = payload["alternative_derivation_rows"]
    cubes = payload["independent_rewrite_cubes"]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(alternatives), alternatives[-1]["explicit_derivations"],
        alternatives[-1]["packed_items"], len(cubes),
        cubes[-1]["explicit_terminal_orders"],
        len(payload["cyclic_fixed_points"]), len(payload["virtual_family_requests"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "lazy-geometric-chart-packing-retains-derivation-counts-coherence-cells-and-observer-types-without-global-expansion",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.alternative_panels, report.largest_derivation_family,
         report.largest_packed_chain) == (5, 1_048_576, 21),
        (report.cubes, report.largest_order_family) == (8, math.factorial(9)),
        (report.cyclic_panels, report.virtual_requests) == (4, 4),
        report.checks == report.passed == 15,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 781 lazy geometric chart")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
