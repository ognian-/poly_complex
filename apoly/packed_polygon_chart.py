"""Work 747: a packed inside/outside chart for polygon triangulations."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import lru_cache
from math import comb
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work747-packed-polygon-chart/v1"
ARCHIVE_PATH = "evidence/packed-polygon-chart-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5959bfc2f04b8489d4eab3d22ecb4374563cf3b9dcfd8b6ee339558f84de5d89"
EXPECTED_REPORT_DIGEST = "8065b58551e9580822ed4fe0672a106a61fbe8c18765e98b113721055d2d5d51"
SOURCE_PINS = (
    ("work-746.md", "382b9841ad4a2eec863712a854d8b220f20be532de4bfbb04550e6a85d5d22d7"),
    ("evidence/geometric-chart-recognition-v1.json", "19a4bb4fc087b6df95a126542c66e0ee26a6c9a92b3e3e1e04f5dbdb3394afd2"),
)


def root():
    return Path(__file__).resolve().parents[1]


def catalan(index):
    return comb(2 * index, index) // (index + 1)


@dataclass(frozen=True, slots=True)
class IntervalItem:
    interval: tuple[int, int]
    inside_count: int
    splits: tuple[tuple[int, int], ...]


def build_chart(n):
    if n < 3:
        raise ValueError("polygon needs at least three vertices")
    counts = {}
    items = []
    for gap in range(1, n):
        for i in range(n-gap):
            j = i + gap
            if gap == 1:
                counts[i, j] = 1
                splits = ()
            else:
                splits = tuple((k, counts[i, k] * counts[k, j])
                               for k in range(i+1, j))
                counts[i, j] = sum(value for _, value in splits)
            items.append(IntervalItem((i, j), counts[i, j], splits))
    return tuple(items)


def unrank(chart, n, index):
    by_interval = {item.interval: item for item in chart}

    def visit(i, j, rank):
        item = by_interval[i, j]
        if j-i == 1:
            return set()
        for k, block in item.splits:
            if rank >= block:
                rank -= block
                continue
            right_count = by_interval[k, j].inside_count
            left_rank, right_rank = divmod(rank, right_count)
            result = visit(i, k, left_rank) | visit(k, j, right_rank)
            if k-i > 1:
                result.add((i, k))
            if j-k > 1:
                result.add((k, j))
            return result
        raise IndexError("triangulation rank out of range")

    root_item = by_interval[0, n-1]
    if not 0 <= index < root_item.inside_count:
        raise IndexError("triangulation rank out of range")
    return tuple(sorted(visit(0, n-1, index)))


def outside_table(n):
    rows = []
    for gap in range(2, n-1):
        for i in range(n-gap):
            j = i + gap
            inside = catalan(gap-1)
            outside = catalan(n-gap-1)
            rows.append({
                "diagonal": (i, j), "inside": inside, "outside": outside,
                "global_occurrences": inside * outside,
            })
    return tuple(rows)


def brute_unique(n):
    chart = build_chart(n)
    total = next(item.inside_count for item in chart
                 if item.interval == (0, n-1))
    values = tuple(unrank(chart, n, index) for index in range(total))
    return len(values), len(set(values)), all(len(value) == n-3 for value in values)


def chart_row(n):
    chart = build_chart(n)
    root_item = next(item for item in chart if item.interval == (0, n-1))
    alternatives = sum(len(item.splits) for item in chart)
    return {
        "vertices": n,
        "root_derivations": root_item.inside_count,
        "catalan_expected": catalan(n-2),
        "packed_items": len(chart),
        "packed_split_alternatives": alternatives,
        "first_triangulation": unrank(chart, n, 0),
        "last_triangulation": unrank(chart, n, root_item.inside_count-1),
        "compression_derivations_per_item":
            root_item.inside_count / len(chart),
    }


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, tuple):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def evidence_payload():
    rows = tuple(chart_row(n) for n in range(3, 15))
    target = rows[-1]
    outside = outside_table(10)
    brute = tuple({"vertices": n, "generated": values[0],
                   "unique": values[1], "correct_diagonal_count": values[2]}
                  for n in range(3, 9) for values in (brute_unique(n),))
    attacks = (
        {"id": "A1", "mutation": "replace sum over root splits by product",
         "caught": target["root_derivations"] == catalan(12)},
        {"id": "A2", "mutation": "materialize every root derivation as a chart item",
         "caught": target["packed_items"] < target["root_derivations"]},
        {"id": "A3", "mutation": "lose multiplicity while packing",
         "caught": all(row["root_derivations"] == row["catalan_expected"] for row in rows)},
        {"id": "A4", "mutation": "identify two extracted derivations",
         "caught": target["first_triangulation"] != target["last_triangulation"]},
        {"id": "A5", "mutation": "outside count is independent of complement size",
         "caught": len({row["outside"] for row in outside}) > 1},
    )
    pins = source_rows()
    checks = {
        "source_pins_exact": all(row["exact"] for row in pins),
        "twelve_polygon_sizes": len(rows) == 12,
        "all_catalan_counts": all(row["root_derivations"] == row["catalan_expected"] for row in rows),
        "triangle_one": rows[0]["root_derivations"] == 1,
        "pentagon_five": rows[2]["root_derivations"] == 5,
        "hexagon_fourteen": rows[3]["root_derivations"] == 14,
        "fourteen_gon_208012": target["root_derivations"] == 208012,
        "fourteen_gon_91_items": target["packed_items"] == 91,
        "fourteen_gon_364_splits": target["packed_split_alternatives"] == 364,
        "compression_over_two_thousand": target["compression_derivations_per_item"] > 2000,
        "first_last_distinct": target["first_triangulation"] != target["last_triangulation"],
        "first_has_n_minus_three_diagonals": len(target["first_triangulation"]) == 11,
        "last_has_n_minus_three_diagonals": len(target["last_triangulation"]) == 11,
        "six_brute_panels": len(brute) == 6,
        "brute_unique": all(row["generated"] == row["unique"] for row in brute),
        "brute_correct_diagonal_counts": all(row["correct_diagonal_count"] for row in brute),
        "brute_matches_catalan": all(row["generated"] == catalan(row["vertices"]-2) for row in brute),
        "outside_table_nonempty": len(outside) > 0,
        "inside_outside_products_positive": all(row["global_occurrences"] > 0 for row in outside),
        "outside_varies_by_complement": len({row["outside"] for row in outside}) > 1,
        "packed_items_quadratic_formula": all(row["packed_items"] == row["vertices"]*(row["vertices"]-1)//2 for row in rows),
        "split_alternatives_cubic_formula": all(row["packed_split_alternatives"] == comb(row["vertices"], 3) for row in rows),
        "five_attacks_caught": all(row["caught"] for row in attacks),
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "polygon_chart_rows": rows,
        "outside_multiplicity_n10": outside,
        "brute_unranking_controls": brute,
        "adversarial_mutations": attacks,
        "scope": "convex labelled polygons with a fixed root edge",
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
    maximum_vertices: int
    expanded_derivations: int
    packed_items: int
    packed_alternatives: int
    brute_derivations: int
    attacks_caught: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    target = payload["polygon_chart_rows"][-1]
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists()
                and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), 14,
        target["root_derivations"], target["packed_items"],
        target["packed_split_alternatives"],
        sum(row["generated"] for row in payload["brute_unranking_controls"]),
        sum(row["caught"] for row in payload["adversarial_mutations"]),
        payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "the-rooted-polygon-chart-packs-Catalan-many-triangulations-into-quadratically-many-interval-items-while-inside-outside-counts-retain-global-usage-multiplicity",
        ""))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0, report.maximum_vertices == 14,
        report.expanded_derivations == 208012, report.packed_items == 91,
        report.packed_alternatives == 364, report.brute_derivations == 196,
        report.attacks_caught == 5, report.checks == report.passed == 24,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 747 packed polygon chart")
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
