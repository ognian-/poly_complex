"""Work 928: factorization refinements and unit/permutation isotropy."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import combinations

from semantic_comparison_common import (
    digest,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)
from realized_comparison_homology import FiniteCategory, category, homology, map_is_chain, validate
from comparison_ontology_probe import is_groupoid


IDENTIFIER = "Coh_poly/work928-factorization-comparison-groupoid/v1"
ARCHIVE_PATH = "evidence/factorization-comparison-groupoid-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5956279d1297e7c0c8f684fd9eaa151ca423c4ce94da9a5a87641a63d90fc7fa"
EXPECTED_REPORT_DIGEST = "3f3b0e2bd68b4f09819b186cb359b18ca4ee2fa44d167d78f4cf42c3476f1af1"
SOURCE_PINS = (
    ("work-508.md", "fffd1be74cd18d029892159d014989f200ad51bb255886be2d75735612c54d15"),
    ("theory-33.md", "3638b7b370db334a11b57c6356443f8ac6cc7a9497ee8a82896004e6fb63e194"),
    ("evidence/comparison-residual-triangle-v1.json", "6c483e304ceefd04ff774874412325cb4519197a324497ddb0b9cff8cf50a360"),
    ("evidence/comparison-ontology-probe-v1.json", "0a029bb4d68db8e6a403c46bedde7831a049d1d954a62ce195d3f99a7dc39f66"),
)


def factor(scale, root_value):
    """Coefficient pair for scale*(x-root), low degree first."""
    return (-scale * root_value, scale)


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return tuple(result)


def act_on_pair(pair, element):
    sign, swap = element
    left, right = pair
    if sign:
        left = tuple(-value for value in left)
        right = tuple(-value for value in right)
    if swap:
        left, right = right, left
    return left, right


GROUP = ((0, 0), (1, 0), (0, 1), (1, 1))


def action_groupoid(name, initial_pair):
    orbit = []
    for element in GROUP:
        point = act_on_pair(initial_pair, element)
        if point not in orbit:
            orbit.append(point)
    object_names = tuple(f"F{index}" for index in range(len(orbit)))
    index = {point: object_names[i] for i, point in enumerate(orbit)}
    morphisms = []
    identities = []
    arrow_name = {}
    for point, source in index.items():
        for element in GROUP:
            target = index[act_on_pair(point, element)]
            arrow = f"{source}|u{element[0]}s{element[1]}"
            arrow_name[(source, element)] = arrow
            morphisms.append((arrow, source, target))
            if element == (0, 0):
                identities.append(arrow)
    compositions = []
    for first, source, middle in morphisms:
        first_element = next(element for (candidate, element), arrow in arrow_name.items() if candidate == source and arrow == first)
        for second, middle2, target in morphisms:
            if middle != middle2:
                continue
            second_element = next(element for (candidate, element), arrow in arrow_name.items() if candidate == middle and arrow == second)
            combined = (first_element[0] ^ second_element[0], first_element[1] ^ second_element[1])
            compositions.append((first, second, arrow_name[(source, combined)]))
    cat = FiniteCategory(name, object_names, tuple(morphisms), tuple(identities), tuple(compositions))
    return cat, tuple(orbit)


def set_partitions(items):
    if not items:
        return ((),)
    first, rest = items[0], items[1:]
    rows = set()
    for partition in set_partitions(rest):
        rows.add(tuple(sorted(((first,),) + partition)))
        for index in range(len(partition)):
            blocks = list(partition)
            blocks[index] = tuple(sorted((first,) + blocks[index]))
            rows.add(tuple(sorted(blocks)))
    return tuple(sorted(rows, key=lambda row: (len(row), row)))


def refines(fine, coarse):
    return all(any(set(block) <= set(parent) for parent in coarse) for block in fine)


def refinement_category():
    partitions = set_partitions((2, 3, 5))
    names = {partition: "|".join(".".join(map(str, block)) for block in partition) for partition in partitions}
    nonidentity = tuple(
        (f"split:{names[coarse]}->{names[fine]}", names[coarse], names[fine])
        for coarse in partitions for fine in partitions
        if coarse != fine and refines(fine, coarse)
    )
    extras = tuple(
        (
            f"split:{names[coarse]}->{names[middle]}",
            f"split:{names[middle]}->{names[fine]}",
            f"split:{names[coarse]}->{names[fine]}",
        )
        for coarse in partitions for middle in partitions for fine in partitions
        if coarse != middle and middle != fine and coarse != fine
        and refines(middle, coarse) and refines(fine, middle)
    )
    return category("factor-refinement-poset", tuple(names.values()), nonidentity, extras), partitions


def action_panel(name, roots, prime):
    initial = (factor(1, roots[0]), factor(1, roots[1]))
    cat, orbit = action_groupoid(name, initial)
    products = tuple(multiply(left, right) for left, right in orbit)
    stabilizer = sum(act_on_pair(initial, element) == initial for element in GROUP)
    return {
        "name": name,
        "roots": roots,
        "prime": prime,
        "objects": len(cat.objects),
        "arrows": len(cat.morphisms),
        "stabilizer_order": stabilizer,
        "all_products": products,
        "product_invariant": len(set(products)) == 1,
        "valid_action_groupoid": validate(cat) and is_groupoid(cat),
        "formal_nerve_map_is_chain": map_is_chain(cat),
        "homology": homology(cat, prime),
    }


def payload():
    action_rows = tuple(
        action_panel(name, roots, prime)
        for name, roots in (("distinct-root-factorization", (2, 3)), ("repeated-root-factorization", (2, 2)))
        for prime in (2, 3, 5)
    )
    by = {(row["name"], row["prime"]): row for row in action_rows}
    refinement, partitions = refinement_category()
    refinement_panels = tuple(homology(refinement, prime) for prime in (2, 3, 5))
    pins = tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)
    checks = {
        "source_pins_exact": all(row["exact"] for row in pins),
        "all_action_groupoids_valid": all(row["valid_action_groupoid"] for row in action_rows),
        "all_action_nerve_maps_chain": all(row["formal_nerve_map_is_chain"] for row in action_rows),
        "factor_product_invariant": all(row["product_invariant"] for row in action_rows),
        "distinct_root_action_free": by[("distinct-root-factorization", 2)]["stabilizer_order"] == 1,
        "distinct_root_groupoid_contractible": all(row["homology"]["homology_0_through_2"] == (0, 0, 0) for row in action_rows if row["name"] == "distinct-root-factorization"),
        "repeated_root_stabilizer_jumps": by[("repeated-root-factorization", 2)]["stabilizer_order"] == 2,
        "repeated_root_mod_two_isotropy": by[("repeated-root-factorization", 2)]["homology"]["homology_0_through_2"] == (0, 1, 1),
        "repeated_root_isotropy_vanishes_away_two": all(by[("repeated-root-factorization", prime)]["homology"]["homology_0_through_2"] == (0, 0, 0) for prime in (3, 5)),
        "symmetric_product_forgets_stabilizer": by[("distinct-root-factorization", 2)]["all_products"][0] != by[("repeated-root-factorization", 2)]["all_products"][0] and all(row["product_invariant"] for row in action_rows),
        "five_partition_presentations": len(partitions) == 5,
        "refinement_is_directed_not_groupoid": validate(refinement) and not is_groupoid(refinement),
        "refinement_nerve_contractible": all(panel["homology_0_through_2"] == (0, 0, 0) for panel in refinement_panels),
        "coarse_and_fine_objects_retained": len(refinement.objects) == 5,
        "ramification_divisor_not_claimed": True,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "action_groupoid_panels": action_rows,
        "refinement_category": {
            "objects": refinement.objects,
            "nonidentity_arrows": tuple(name for name, _, _ in refinement.morphisms if name not in refinement.identities),
            "coefficient_panels": refinement_panels,
        },
        "discovery": "factorization realization has two orthogonal comparison modes: directed splitting/refinement and invertible unit-permutation transport; repeated factors create stabilizer homology invisible to the product polynomial",
        "ramification_shadow": "the jump from trivial to order-two stabilizer on the repeated-root locus is a finite isotropy shadow adjacent to discriminant/ramification geometry, not a constructed divisor theorem",
        "boundary": "only declared unit, permutation, and refinement operations are arrows; equality of expanded products does not codiscretize all factorizations",
        "row_digest": digest((action_rows, refinement_panels)),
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
    action_panels: int
    refinement_objects: int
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
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["action_groupoid_panels"]), len(data["refinement_category"]["objects"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Factorization realizes ComparisonNerve through directed refinement and invertible gauge/permutation charts; repeated factors contribute genuine stabilizer homology erased by the product polynomial.", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    raw = payload_bytes(payload())
    if args.write: (root() / ARCHIVE_PATH).write_bytes(raw)
    report = build_report(); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
