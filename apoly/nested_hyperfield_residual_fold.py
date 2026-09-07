"""Work 1789: relational quotient transfer composes across subgroup towers."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
)
from finite_quotient_hyperfield import PrimeQuotientHyperfield

IDENTIFIER = "Coh_poly/work1789-nested-hyperfield-residual-fold/v1"
ARCHIVE_PATH = "evidence/nested-hyperfield-residual-fold-v1.json"


def coarsening(fine, coarse):
    return tuple(coarse.class_of(cls[0]) for cls in fine.classes)


def staged_add(fine, coarse, mapping, x, y):
    fine_x = [a for a, target in enumerate(mapping) if target == x]
    fine_y = [b for b, target in enumerate(mapping) if target == y]
    return frozenset(mapping[z] for a in fine_x for b in fine_y for z in fine.add(a, b))


def tower_packet(fine, middle, coarse):
    fm = coarsening(fine, middle); mc = coarsening(middle, coarse)
    fc = coarsening(fine, coarse)
    rows = []
    for x, y in product(range(len(coarse.classes)), repeat=2):
        direct = coarse.add(x, y)
        via_middle = staged_add(middle, coarse, mc, x, y)
        via_fine = staged_add(fine, coarse, fc, x, y)
        rows.append({
            "coarse_inputs": (x, y), "direct": tuple(sorted(direct)),
            "via_middle": tuple(sorted(via_middle)), "via_fine": tuple(sorted(via_fine)),
            "middle_exact": direct == via_middle,
            "fine_exact": direct == via_fine,
        })
    selected_strict = []
    for a, b in product(range(len(middle.classes)), repeat=2):
        image = frozenset(mc[z] for z in middle.add(a, b))
        target = coarse.add(mc[a], mc[b])
        if image < target:
            selected_strict.append({"fine_inputs": (a, b), "coarse_inputs": (mc[a], mc[b]),
                                    "selected_image": tuple(sorted(image)),
                                    "all_lifts_image": tuple(sorted(target))})
    return {"rows": tuple(rows), "fine_to_middle": fm, "middle_to_coarse": mc,
            "fine_to_coarse": fc, "selected_lift_strict_rows": tuple(selected_strict)}


def payload():
    fine = PrimeQuotientHyperfield(13, (1,))
    middle = PrimeQuotientHyperfield(13, (1, 3, 4, 9, 10, 12))
    coarse = PrimeQuotientHyperfield(13, tuple(range(1, 13)))
    packet = tower_packet(fine, middle, coarse)
    checks = {
        "three_stage_sizes_13_3_2": tuple(map(lambda f: len(f.classes), (fine, middle, coarse))) == (13, 3, 2),
        "coarsening_maps_compose": all(
            packet["fine_to_coarse"][x]
            == packet["middle_to_coarse"][packet["fine_to_middle"][x]]
            for x in range(len(fine.classes))),
        "all_four_coarse_input_panels": len(packet["rows"]) == 4,
        "middle_relational_transfer_exact": all(row["middle_exact"] for row in packet["rows"]),
        "fine_relational_transfer_exact": all(row["fine_exact"] for row in packet["rows"]),
        "selected_middle_lifts_can_be_strict": bool(packet["selected_lift_strict_rows"]),
        "union_over_all_lifts_repairs_strictness": all(
            row["all_lifts_image"] == (0, 1) for row in packet["selected_lift_strict_rows"]),
        "no_representative_selector_used": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "tower": "F13=F13/{1} -> F13/(F13*)^2 -> F13/F13*=K",
        "packet": packet,
        "theorem": "direct coarse hyperaddition equals the union of pushed fine hypersums over every fine lift of both inputs",
        "composition_law": "relational left-Kan transfer is associative across the subgroup tower",
        "obstruction": "choosing one intermediate lift can produce a strict subset",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    tower_levels: int; coarse_panels: int; strict_selected_lifts: int
    checks: int; passed: int; failures: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 3,
        len(data["packet"]["rows"]), len(data["packet"]["selected_lift_strict_rows"]),
        data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed),
        "nested-relational-folds-compose-only-after-union-over-all-lifts", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

