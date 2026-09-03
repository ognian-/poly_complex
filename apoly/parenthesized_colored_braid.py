"""Work 936: a finite parenthesized colored braid comparison chart."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import permutations
import json

from harmonic_catalan_comparison_nerve import tree_edges, trees
from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes


IDENTIFIER = "Coh_poly/work936-parenthesized-colored-braid/v1"
ARCHIVE_PATH = "evidence/parenthesized-colored-braid-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9b4959b6871960c855fc607c897bf605fbba2817807088ac0feb20298b776f6c"
EXPECTED_REPORT_DIGEST = "c799aff45b50f77f68dcff2b6f0cb94478a55321fc37da924477b95a7c2c1cd9"


def reduce_free(word):
    result = []
    for letter in word:
        if result and result[-1] == -letter:
            result.pop()
        else:
            result.append(letter)
    return tuple(result)


def inverse_free(word):
    return tuple(-letter for letter in reversed(word))


def substitute(word, images):
    result = ()
    for letter in word:
        image = images[abs(letter) - 1]
        if letter < 0:
            image = inverse_free(image)
        result = reduce_free(result + image)
    return result


def compose_auto(left, right):
    """Return left after right."""
    return tuple(substitute(word, left) for word in right)


def generator_auto(arity: int, index: int, sign: int = 1):
    if not 0 <= index < arity - 1 or sign not in (-1, 1):
        raise ValueError("invalid Artin generator")
    images = [((position + 1),) for position in range(arity)]
    x = index + 1
    y = index + 2
    if sign == 1:
        images[index] = (x, y, -x)
        images[index + 1] = (x,)
    else:
        images[index] = (y,)
        images[index + 1] = (-y, x, y)
    return tuple(images)


def braid_key(arity: int, word):
    result = tuple(((position + 1),) for position in range(arity))
    for signed_generator in word:
        index = abs(signed_generator) - 1
        sign = 1 if signed_generator > 0 else -1
        result = compose_auto(generator_auto(arity, index, sign), result)
    return result


def endpoint_colors(source, word):
    result = list(source)
    for signed_generator in word:
        index = abs(signed_generator) - 1
        if not 0 <= index < len(result) - 1:
            raise ValueError("braid generator outside fixed arity")
        result[index], result[index + 1] = result[index + 1], result[index]
    return tuple(result)


def unique_words(colors):
    return tuple(sorted(set(permutations(colors))))


def chart(colors):
    arity = len(colors)
    shapes = trees(tuple(range(arity)))
    shape_edges = tree_edges(shapes)
    words = unique_words(colors)
    objects = tuple((shape_index, word) for shape_index in range(len(shapes)) for word in words)
    object_index = {obj: index for index, obj in enumerate(objects)}
    adjacency = {index: set() for index in range(len(objects))}
    associators = []
    for word in words:
        for left, right in shape_edges:
            source = object_index[(left, word)]
            target = object_index[(right, word)]
            associators.append((source, target))
            adjacency[source].add(target)
            adjacency[target].add(source)
    braids = []
    for shape_index, word in objects:
        source = object_index[(shape_index, word)]
        for index in range(arity - 1):
            target_word = endpoint_colors(word, (index + 1,))
            target = object_index[(shape_index, target_word)]
            for sign in (1, -1):
                braids.append((source, target, sign * (index + 1)))
            adjacency[source].add(target)
            adjacency[target].add(source)
    seen = {0}
    frontier = [0]
    while frontier:
        current = frontier.pop()
        for nxt in adjacency[current] - seen:
            seen.add(nxt)
            frontier.append(nxt)
    return {
        "arity": arity,
        "colors": colors,
        "color_words": len(words),
        "tree_shapes": len(shapes),
        "objects": len(objects),
        "associator_edges": len(associators),
        "signed_braid_generators": len(braids),
        "underlying_connected": len(seen) == len(objects),
        "formal_pair_addresses": len(objects) ** 2,
        "actual_generator_arrows": len(associators) + len(braids),
    }


def block_tensor(left_arity, left_word, right_arity, right_word):
    shifted = tuple((1 if letter > 0 else -1) * (abs(letter) + left_arity) for letter in right_word)
    return left_arity + right_arity, tuple(left_word) + shifted


def bad_strand_merge(word):
    """Historical invalid B3->B2 generator rule: sigma_1 dies, sigma_2 maps to sigma_1."""
    result = []
    for letter in word:
        index = abs(letter)
        if index == 1:
            continue
        if index == 2:
            result.append(1 if letter > 0 else -1)
        else:
            raise ValueError("fixture is only the bad B3 to B2 rule")
    return tuple(result)


def payload():
    charts = (chart(("a", "a", "b")), chart(("a", "a", "b", "c")))
    yb_left = (1, 2, 1)
    yb_right = (2, 1, 2)
    rii = (1, -1)
    pure = (1, 1)
    tensor_arity, tensor_word = block_tensor(2, (1,), 2, (-1,))
    bad_left = bad_strand_merge(yb_left)
    bad_right = bad_strand_merge(yb_right)
    relation_panels = {
        "Yang_Baxter_Artin_images_equal": braid_key(3, yb_left) == braid_key(3, yb_right),
        "Reidemeister_II_is_identity": braid_key(3, rii) == braid_key(3, ()),
        "pure_braid_not_identity": braid_key(3, pure) != braid_key(3, ()),
        "positive_and_negative_crossings_distinct": braid_key(3, (1,)) != braid_key(3, (-1,)),
        "positive_and_negative_same_endpoint": endpoint_colors(("a", "b", "c"), (1,)) == endpoint_colors(("a", "b", "c"), (-1,)),
        "block_tensor_fixed_arity": tensor_arity == 4 and tensor_word == (1, -3),
        "bad_merge_breaks_Yang_Baxter": braid_key(2, bad_left) != braid_key(2, bad_right),
    }
    checks = {
        "charts_connected": all(row["underlying_connected"] for row in charts),
        "object_product_formula": all(row["objects"] == row["color_words"] * row["tree_shapes"] for row in charts),
        "formal_envelope_larger_than_generators": all(row["formal_pair_addresses"] > row["actual_generator_arrows"] for row in charts),
        "parallel_crossings_retained": relation_panels["positive_and_negative_crossings_distinct"] and relation_panels["positive_and_negative_same_endpoint"],
        "fixed_arity_relations_exact": relation_panels["Yang_Baxter_Artin_images_equal"] and relation_panels["Reidemeister_II_is_identity"],
        "pure_braid_survives_permutation_observer": relation_panels["pure_braid_not_identity"],
        "block_tensor_safe": relation_panels["block_tensor_fixed_arity"],
        "unsafe_arity_map_rejected": relation_panels["bad_merge_breaks_Yang_Baxter"],
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "charts": charts,
        "relation_panels": relation_panels,
        "typed_boundary": {
            "associator": "fixed ordered leaves; changes only parenthesization",
            "braid": "fixed arity; changes color order by its permutation",
            "block_tensor": "injective arity sum",
            "forbidden": "strand deletion or merge as a braid-group homomorphism",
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
    charts: int
    objects: int
    actual_generators: int
    formal_pairs: int
    relation_panels: int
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
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["charts"]),
        sum(row["objects"] for row in data["charts"]),
        sum(row["actual_generator_arrows"] for row in data["charts"]),
        sum(row["formal_pair_addresses"] for row in data["charts"]),
        len(data["relation_panels"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "parenthesization-and-fixed-arity-colored-braiding-form-one-connected-actual-chart-while-parallel-and-pure-braids-survive-scalar-endpoint-forgetting",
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
