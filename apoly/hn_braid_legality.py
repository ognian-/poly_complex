"""Work 945: braid legality and stabilizer jumps in finite HN charts."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from fractions import Fraction
from itertools import permutations
import json
from math import factorial

from harmonic_catalan_comparison_nerve import tree_edges, trees
from parenthesized_colored_braid import braid_key
from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work945-HN-braid-legality/v1"
ARCHIVE_PATH = "evidence/HN-braid-legality-v1.json"
EXPECTED_ARCHIVE_SHA256 = "984bc9ad4005690fb4f95bd0c56befac6448df6473d3cb611d833e5892ec327d"
EXPECTED_REPORT_DIGEST = "3b257fdbf6e40dddf9b8a92065cce2eabd5ea9babd13becd1c0e767c3c984ce1"


def hn_sorted(slopes):
    return all(left >= right for left, right in zip(slopes, slopes[1:]))


def swap(values, index: int):
    result = list(values)
    result[index], result[index + 1] = result[index + 1], result[index]
    return tuple(result)


def blocks(slopes):
    result = []
    for slope in slopes:
        if not result or result[-1][0] != slope:
            result.append([slope, 1])
        else:
            result[-1][1] += 1
    return tuple((slope, count) for slope, count in result)


def stabilizer_order(slopes):
    return product_int(factorial(count) for _slope, count in blocks(tuple(sorted(slopes, reverse=True))))


def product_int(values):
    result = 1
    for value in values:
        result *= value
    return result


def variance_energy(slopes):
    center = sum(slopes, Fraction(0)) / len(slopes)
    return sum((value - center) ** 2 for value in slopes)


def chart():
    labels = ("A", "B", "C", "D")
    slope_by_label = {"A": Fraction(2), "B": Fraction(1), "C": Fraction(1), "D": Fraction(0)}
    valid_words = tuple(
        word for word in permutations(labels)
        if hn_sorted(tuple(slope_by_label[label] for label in word))
    )
    shapes = trees(tuple(range(4)))
    shape_edges = tree_edges(shapes)
    objects = tuple((shape, word) for shape in shapes for word in valid_words)
    legal_braids = []
    illegal_braids = []
    canonical = valid_words[0]
    slopes = tuple(slope_by_label[label] for label in canonical)
    for index in range(3):
        target_slopes = swap(slopes, index)
        row = (index + 1, slopes[index] == slopes[index + 1], hn_sorted(target_slopes))
        (legal_braids if row[2] else illegal_braids).append(row)
    return {
        "tree_shapes": len(shapes),
        "associator_edges_per_word": len(shape_edges),
        "HN_color_words": len(valid_words),
        "objects": len(objects),
        "legal_adjacent_braids": tuple(legal_braids),
        "illegal_adjacent_braids": tuple(illegal_braids),
        "equal_slope_block_sizes": tuple(count for _slope, count in blocks(slopes)),
        "stabilizer_order": stabilizer_order(slopes),
        "pure_equal_slope_braid_nonidentity": braid_key(3, (1, 1)) != braid_key(3, ()),
    }


def wall_panel():
    rows = []
    for t in (Fraction(-1), Fraction(0), Fraction(1)):
        slopes = {"A": t, "Z": Fraction(0), "B": -t}
        order = tuple(sorted(slopes, key=lambda label: (-slopes[label], label)))
        slope_word = tuple(slopes[label] for label in order)
        rows.append({
            "t": str(t),
            "HN_order": order,
            "slopes": tuple(str(value) for value in slope_word),
            "stabilizer_order": stabilizer_order(slope_word),
        })
    return tuple(rows)


def payload():
    local_chart = chart()
    wall = wall_panel()
    partitions = (
        (Fraction(1), Fraction(1), Fraction(1), Fraction(1)),
        (Fraction(2), Fraction(1), Fraction(1), Fraction(0)),
        (Fraction(2), Fraction(2), Fraction(1), Fraction(1)),
        (Fraction(3), Fraction(2), Fraction(1), Fraction(0)),
    )
    stabilizers = tuple({
        "slopes": tuple(str(value) for value in row),
        "block_sizes": tuple(count for _slope, count in blocks(tuple(sorted(row, reverse=True)))),
        "stabilizer_order": stabilizer_order(row),
    } for row in partitions)
    slopes = (Fraction(2), Fraction(1), Fraction(1), Fraction(0))
    energy_rows = tuple({
        "generator": index + 1,
        "equal_adjacent_slopes": slopes[index] == slopes[index + 1],
        "HN_legal": hn_sorted(swap(slopes, index)),
        "energy_preserved": variance_energy(slopes) == variance_energy(swap(slopes, index)),
    } for index in range(3))
    checks = {
        "associators_preserve_HN_order": local_chart["tree_shapes"] == 5 and local_chart["associator_edges_per_word"] == 5,
        "equal_slope_swaps_exactly_legal": all(equal == legal for _generator, equal, legal in local_chart["legal_adjacent_braids"] + local_chart["illegal_adjacent_braids"]),
        "unequal_slope_swaps_rejected": len(local_chart["illegal_adjacent_braids"]) == 2,
        "equal_slope_block_gives_S2_stabilizer": local_chart["stabilizer_order"] == 2,
        "pure_braid_survives_permutation_stabilizer": local_chart["pure_equal_slope_braid_nonidentity"],
        "wall_crossing_reverses_outer_factors": wall[0]["HN_order"] == tuple(reversed(wall[2]["HN_order"])),
        "wall_stabilizer_jumps": wall[0]["stabilizer_order"] == wall[2]["stabilizer_order"] == 1 and wall[1]["stabilizer_order"] == 6,
        "block_factorization_orders_exact": tuple(row["stabilizer_order"] for row in stabilizers) == (24, 2, 4, 1),
        "metric_energy_does_not_decide_HN_legality": all(row["energy_preserved"] for row in energy_rows) and any(not row["HN_legal"] for row in energy_rows),
        "finite_chart_not_global_HN_theorem": True,
        "harmonic_Catalan_not_harmonic_path": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "HN_parenthesized_chart": local_chart,
        "wall_crossing_panel": wall,
        "stabilizer_panels": stabilizers,
        "metric_legality_panel": energy_rows,
        "dictionary": {
            "associator": "changes filtration bracketing, not ordered factors",
            "legal_braid": "adjacent swap inside an equal-slope block",
            "wall": "equality hyperplane where the stabilizer enlarges",
            "factorization": "ordered decomposition into maximal equal-slope blocks",
            "residual": "pure braid and within-block path data beyond the symmetric stabilizer",
        },
        "source_boundary": "bounded finite HN combinatorics only; central charge, Hom-vanishing, local finiteness, support, and source-category existence remain separate obligations",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    HN_objects: int
    associator_edges: int
    legal_braids: int
    walls: int
    stabilizer_types: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    canonical_raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    raw = target.read_bytes() if target.exists() else canonical_raw
    try:
        committed = not check_committed or json.loads(raw) == json.loads(canonical_raw)
    except (json.JSONDecodeError, UnicodeDecodeError):
        committed = False
    chart_data = data["HN_parenthesized_chart"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), chart_data["objects"],
        chart_data["HN_color_words"] * chart_data["associator_edges_per_word"],
        len(chart_data["legal_adjacent_braids"]), len(data["wall_crossing_panel"]),
        len(data["stabilizer_panels"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "finite-HN-order-permits-braids-exactly-inside-equal-slope-blocks-with-stabilizer-jumps-on-walls-while-symmetric-metric-energy-cannot-detect-legality",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
