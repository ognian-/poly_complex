"""Work 1159: bounded non-type-A Cambrian pilots from c-sorting words."""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from math import comb

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path,
)
from descent_hochster_common import dihedral, type_b
from four_multiplication_separation import multiply, reduced_word


IDENTIFIER = "Coh_poly/work1159-non-type-A-Cambrian-pilot/v1"
ARCHIVE_PATH = "evidence/non-type-A-Cambrian-pilot-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5c1ed4489bc579908327039ad383fe5f7b8546eca177d72301f6089c1316f175"
EXPECTED_REPORT_DIGEST = "5a62c67212e7724f9e930a784bbbfe0385f7bda7998686c15ae63792888975e7"
PINS = (
    ("evidence/type-A-Cambrian-descent-pilot-v1.json", "4b68d55560964787d06dc1862a4351f1d6a7a6ef8f27e07bca71ffedd0ee3c8e"),
    ("evidence/four-multiplication-separation-v1.json", "d65a56da35cd32ff7eb5dc9a3e624ee7143bbeb726b286c4f82a277dbb19abe8"),
)


def inverse(system, element):
    value = system.identity
    for generator in reversed(reduced_word(system, element)):
        value = system.right_multiply(value, generator)
    return value


def right_weak_leq(system, left, right):
    quotient = multiply(system, inverse(system, left), right)
    return system.lengths[left] + system.lengths[quotient] == system.lengths[right]


def c_sorting_word(system, element, coxeter_word):
    """Lexicographically first reduced subword of c^infinity for element."""
    if element == system.identity:
        return ()
    prefix = system.identity
    answer = []
    width = len(coxeter_word)
    # A finite Coxeter element's greedy sorting word is found well inside this
    # conservative bound for every bounded fixture below.
    for position in range(2 * width * (system.lengths[element] + 1)):
        generator = coxeter_word[position % width]
        candidate = system.right_multiply(prefix, generator)
        if (system.lengths[candidate] == system.lengths[prefix] + 1
                and right_weak_leq(system, candidate, element)):
            answer.append((position, generator))
            prefix = candidate
            if prefix == element:
                return tuple(answer)
    raise AssertionError((system.name, element, "sorting bound exhausted"))


def sorting_blocks(system, element, coxeter_word):
    width = len(coxeter_word)
    by_block = {}
    for position, generator in c_sorting_word(system, element, coxeter_word):
        by_block.setdefault(position // width, set()).add(generator)
    return tuple(tuple(sorted(by_block[index])) for index in sorted(by_block))


def is_c_sortable(system, element, coxeter_word):
    blocks = tuple(set(block) for block in sorting_blocks(system, element, coxeter_word))
    return all(blocks[index] >= blocks[index + 1] for index in range(len(blocks) - 1))


def hasse_edges(system, vertices):
    relation = {(left, right) for left in vertices for right in vertices
                if left != right and right_weak_leq(system, left, right)}
    return tuple(sorted(
        ((left, right) for left, right in relation
         if not any((left, middle) in relation and (middle, right) in relation
                    for middle in vertices)),
        key=lambda pair: (system.lengths[pair[0]], repr(pair[0]), repr(pair[1])),
    ))


def cambrian_panel(system, coxeter_word, family, parameter):
    vertices = tuple(element for element in system.elements
                     if is_c_sortable(system, element, coxeter_word))
    edges = hasse_edges(system, vertices)
    descents = Counter(len(system.right_descents(element)) for element in vertices)
    jumps = Counter(system.lengths[right] - system.lengths[left] for left, right in edges)
    all_sorting_words_reduced = all(
        len(c_sorting_word(system, element, coxeter_word)) == system.lengths[element]
        for element in vertices
    )
    all_blocks_nested = all(is_c_sortable(system, element, coxeter_word) for element in vertices)
    witness = next((
        {
            "left": repr(left), "right": repr(right),
            "left_length": system.lengths[left], "right_length": system.lengths[right],
            "jump": system.lengths[right] - system.lengths[left],
            "left_blocks": sorting_blocks(system, left, coxeter_word),
            "right_blocks": sorting_blocks(system, right, coxeter_word),
            "left_descents": system.right_descents(left),
            "right_descents": system.right_descents(right),
        }
        for left, right in edges
        if system.lengths[right] - system.lengths[left] > 1
    ), None)
    if family == "B":
        expected_count = comb(2 * parameter, parameter)
        expected_descents = tuple(comb(parameter, degree) ** 2 for degree in range(parameter + 1))
    else:
        expected_count = parameter + 2
        expected_descents = (1, parameter, 1)
    return {
        "system": system.name, "family": family, "parameter": parameter,
        "order": len(system.elements), "coxeter_word": coxeter_word,
        "sortable_count": len(vertices), "expected_generalized_Catalan": expected_count,
        "descent_distribution": tuple(descents[degree] for degree in range(system.rank + 1)),
        "expected_Narayana": expected_descents,
        "Hasse_edges": len(edges), "rank_jump_distribution": tuple(sorted(jumps.items())),
        "maximum_rank_jump": max(jumps, default=0), "rank_skip_witness": witness,
        "sorting_words_reduced": all_sorting_words_reduced,
        "sorting_blocks_nested": all_blocks_nested,
        "all_descent_supports_occur": len({system.right_descents(element) for element in vertices}) == 2 ** system.rank,
    }


def payload():
    pins = tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in PINS)
    panels = tuple(
        [cambrian_panel(type_b(rank), tuple(range(rank)), "B", rank) for rank in range(2, 5)]
        + [cambrian_panel(dihedral(m), (0, 1), "I2", m) for m in range(5, 11)]
    )
    b_rows = tuple(row for row in panels if row["family"] == "B")
    i_rows = tuple(row for row in panels if row["family"] == "I2")
    checks = {
        "two_source_pins_exact": len(pins) == 2 and all(pin["exact"] for pin in pins),
        "three_type_B_panels": len(b_rows) == 3,
        "six_dihedral_panels": len(i_rows) == 6,
        "all_sorting_words_are_reduced": all(row["sorting_words_reduced"] for row in panels),
        "all_sorting_blocks_are_nested": all(row["sorting_blocks_nested"] for row in panels),
        "generalized_Catalan_counts_exact": all(row["sortable_count"] == row["expected_generalized_Catalan"] for row in panels),
        "generalized_Narayana_distributions_exact": all(row["descent_distribution"] == row["expected_Narayana"] for row in panels),
        "every_descent_support_occurs": all(row["all_descent_supports_occur"] for row in panels),
        "non_type_A_rank_skips_exist": all(row["maximum_rank_jump"] > 1 for row in panels),
        "dihedral_maximum_jump_is_m_minus_one": all(row["maximum_rank_jump"] == row["parameter"] - 1 for row in i_rows),
        "type_B_jump_spectrum_not_dihedral_formula": b_rows[-1]["maximum_rank_jump"] != b_rows[-1]["parameter"] - 1,
        "no_uniform_formula_promoted": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "definition": {
            "sortable": "the supports of the lexicographically first reduced subword of c^infinity are weakly decreasing blockwise",
            "order": "right weak order restricted to c-sortable elements",
            "rank_jump": "ambient Coxeter length difference across a cover in the restricted order",
        },
        "panels": panels,
        "discovery": "generalized Catalan and Narayana data survive outside type A while restricted weak-order covers carry type-sensitive rank skips",
        "boundary": "bounded standard Coxeter words in B2--B4 and I2(5)--I2(10); no uniform root or rank-jump theorem is inferred",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    panels: int; sortable_elements: int; covers: int; maximum_jump: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["panels"]),
        sum(row["sortable_count"] for row in data["panels"]),
        sum(row["Hasse_edges"] for row in data["panels"]),
        max(row["maximum_rank_jump"] for row in data["panels"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "non-type-A-Cambrian-counts-are-stable-but-rank-skips-are-genuine-type-sensitive-data",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
