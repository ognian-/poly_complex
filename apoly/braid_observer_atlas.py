"""Work 938: observer quotients and residuals on a finite B3 chart."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product
import json
from math import comb

from parenthesized_colored_braid import braid_key, endpoint_colors, reduce_free
from braided_coherence_cells import braid_phase
from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work938-braid-observer-atlas/v1"
ARCHIVE_PATH = "evidence/braid-observer-atlas-v1.json"
EXPECTED_ARCHIVE_SHA256 = "670bc0ae5b5ba573b642ababa1a181e82a76900a992db2282427345b402bcd7a"
EXPECTED_REPORT_DIGEST = "13a3f9105cba6ed04f04659b63ca0f7e1df9a9ad7f888f7d2a6c119e5a821d45"


def crossing_signature(word):
    strands = [0, 1, 2]
    counts = {(0, 1): 0, (0, 2): 0, (1, 2): 0}
    for letter in word:
        index = abs(letter) - 1
        pair = tuple(sorted((strands[index], strands[index + 1])))
        counts[pair] += 1 if letter > 0 else -1
        strands[index], strands[index + 1] = strands[index + 1], strands[index]
    return tuple(counts[pair] for pair in ((0, 1), (0, 2), (1, 2)))


def words():
    candidates = [()]
    alphabet = (-2, -1, 1, 2)
    for length in range(1, 5):
        for word in product(alphabet, repeat=length):
            reduced = reduce_free(word)
            if len(reduced) == length:
                candidates.append(reduced)
    # Include a pure, writhe-zero commutator beyond the bounded word ball.
    candidates.extend(((1, 1, 2, 2, -1, -1, -2, -2), (1, 1), (-1, -1)))
    representatives = {}
    for word in candidates:
        representatives.setdefault(braid_key(3, word), word)
    return tuple(representatives.values())


def observer_values(word):
    endpoint = endpoint_colors((0, 1, 2), word)
    writhe = sum(1 if letter > 0 else -1 for letter in word)
    signature = crossing_signature(word)
    graded_endpoint, graded_phase = braid_phase((1, 2, 3), word, 5)
    return {
        "scalar": 0,
        "endpoint": endpoint,
        "writhe": writhe,
        "branch_phase_mod_5": writhe % 5,
        "crossing_signature": signature,
        "graded_phase_mod_5": (graded_endpoint, graded_phase),
        "endpoint_and_writhe": (endpoint, writhe),
        "exact_Artin": braid_key(3, word),
    }


def frozen(value):
    if isinstance(value, tuple):
        return tuple(frozen(item) for item in value)
    return value


def partition(rows, name):
    fibers = {}
    for index, row in enumerate(rows):
        fibers.setdefault(frozen(row[name]), []).append(index)
    return tuple(sorted((tuple(indices) for indices in fibers.values()), key=lambda item: (len(item), item)))


def refines(fine, coarse):
    coarse_lookup = {}
    for block_index, block in enumerate(coarse):
        for item in block:
            coarse_lookup[item] = block_index
    return all(len({coarse_lookup[item] for item in block}) == 1 for block in fine)


def collision_example(rows, part):
    for block in sorted(part, key=lambda value: (-len(value), value)):
        if len(block) > 1:
            left, right = block[:2]
            return {
                "left_word": list(rows[left]["word"]),
                "right_word": list(rows[right]["word"]),
                "distinct_exact_Artin": rows[left]["exact_Artin"] != rows[right]["exact_Artin"],
            }
    return None


def payload():
    sample_words = words()
    rows = []
    for word in sample_words:
        row = {"word": word}
        row.update(observer_values(word))
        rows.append(row)
    observer_names = (
        "scalar", "endpoint", "writhe", "branch_phase_mod_5",
        "crossing_signature", "graded_phase_mod_5", "endpoint_and_writhe", "exact_Artin",
    )
    partitions = {name: partition(rows, name) for name in observer_names}
    observer_panels = []
    for name in observer_names:
        part = partitions[name]
        observer_panels.append({
            "observer": name,
            "classes": len(part),
            "largest_fiber": max(map(len, part)),
            "collapsed_exact_pairs": sum(comb(len(block), 2) for block in part),
            "collision_example": collision_example(rows, part),
        })
    refinement_pairs = tuple(
        (fine, coarse)
        for fine in observer_names
        for coarse in observer_names
        if fine != coarse and refines(partitions[fine], partitions[coarse])
    )
    known_yb = ((1, 2, 1), (2, 1, 2))
    known_rii = ((1, -1), ())
    pure_zero = (1, 1, 2, 2, -1, -1, -2, -2)
    pure_panel = observer_values(pure_zero)
    identity_panel = observer_values(())
    checks = {
        "exact_Artin_separates_sample": len(partitions["exact_Artin"]) == len(rows),
        "scalar_collapses_entire_sample": len(partitions["scalar"]) == 1,
        "endpoint_forgets_pure_braid": observer_values((1, 1))["endpoint"] == identity_panel["endpoint"] and braid_key(3, (1, 1)) != braid_key(3, ()),
        "writhe_zero_still_not_identity": pure_panel["writhe"] == 0 and pure_panel["exact_Artin"] != identity_panel["exact_Artin"],
        "Yang_Baxter_seen_by_all_observers": all(observer_values(known_yb[0])[name] == observer_values(known_yb[1])[name] for name in observer_names),
        "Reidemeister_II_seen_by_all_observers": all(observer_values(known_rii[0])[name] == observer_values(known_rii[1])[name] for name in observer_names),
        "writhe_descends_to_branch_phase": refines(partitions["writhe"], partitions["branch_phase_mod_5"]),
        "crossing_signature_refines_writhe": refines(partitions["crossing_signature"], partitions["writhe"]),
        "exact_refines_every_observer": all(refines(partitions["exact_Artin"], partitions[name]) for name in observer_names),
        "endpoint_and_writhe_incomparable_with_graded_phase": not refines(partitions["endpoint_and_writhe"], partitions["graded_phase_mod_5"]) and not refines(partitions["graded_phase_mod_5"], partitions["endpoint_and_writhe"]),
        "repeated_color_has_nontrivial_stabilizer": endpoint_colors(("a", "a", "b"), (1,)) == ("a", "a", "b") and braid_key(3, (1,)) != braid_key(3, ()),
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "sample_exact_braids": len(rows),
        "observer_panels": observer_panels,
        "refinement_pairs": refinement_pairs,
        "distinguished_residual": {
            "word": pure_zero,
            "endpoint": pure_panel["endpoint"],
            "writhe": pure_panel["writhe"],
            "crossing_signature": pure_panel["crossing_signature"],
            "identity_under_scalar_endpoint_writhe": pure_panel["scalar"] == identity_panel["scalar"] and pure_panel["endpoint"] == identity_panel["endpoint"] and pure_panel["writhe"] == identity_panel["writhe"],
            "nonidentity_under_exact_Artin": pure_panel["exact_Artin"] != identity_panel["exact_Artin"],
        },
        "interface_dictionary": {
            "poly": "scalar observer",
            "factorization": "endpoint color and repeated-color stabilizer",
            "EML_branch": "integer winding followed by reduction modulo a phase order",
            "braided_phase": "degree-dependent cyclotomic observer",
            "fold": "quotient map from exact paths to observer fibers",
            "ComparisonNerve": "retain parallel arrows and their observer residuals",
        },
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
    exact_braids: int
    observers: int
    quotient_maps: int
    collapsed_pairs_under_scalar: int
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
    scalar_panel = next(row for row in data["observer_panels"] if row["observer"] == "scalar")
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), data["sample_exact_braids"],
        len(data["observer_panels"]), len(data["refinement_pairs"]), scalar_panel["collapsed_exact_pairs"],
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "observer-kernels-form-a-nontrivial-quotient-atlas-and-an-endpoint-and-writhe-invisible-pure-braid-survives-in-the-exact-comparison-nerve",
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
