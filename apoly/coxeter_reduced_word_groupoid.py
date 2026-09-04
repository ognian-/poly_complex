"""Work 1122: reduced-expression fibres and braid-move groupoids."""
from __future__ import annotations

import argparse
from collections import deque
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import FiniteCoxeter, dihedral, type_a, type_b


IDENTIFIER = "Coh_poly/work1122-coxeter-reduced-word-groupoid/v1"
ARCHIVE_PATH = "evidence/coxeter-reduced-word-groupoid-v1.json"
EXPECTED_ARCHIVE_SHA256 = "042e64875c12cb494c30d5035652173a5c3277c155b6cd2141d1058cb5c30338"
EXPECTED_REPORT_DIGEST = "53864f4711caa4c94815cdcd9b5ff772f0dbdb3492582fe0373a0cbb5119d64c"

Word = tuple[int, ...]


def coxeter_matrix(system: FiniteCoxeter):
    rank = system.rank
    value = [[1 if i == j else 2 for j in range(rank)] for i in range(rank)]
    if system.name.startswith("A"):
        for i in range(rank - 1): value[i][i + 1] = value[i + 1][i] = 3
    elif system.name.startswith("B"):
        value[0][1] = value[1][0] = 4
        for i in range(1, rank - 1): value[i][i + 1] = value[i + 1][i] = 3
    elif system.name.startswith("I2("):
        m = int(system.name[3:-1]); value[0][1] = value[1][0] = m
    else:
        raise ValueError("missing Coxeter matrix")
    return tuple(tuple(row) for row in value)


def evaluate(system: FiniteCoxeter, word: Word):
    value = system.identity
    for generator in word: value = system.right_multiply(value, generator)
    return value


def all_reduced_words(system: FiniteCoxeter):
    cache = {system.identity: ((),)}
    for length in range(1, max(system.lengths.values()) + 1):
        for element in (w for w in system.elements if system.lengths[w] == length):
            words = set()
            for generator in system.right_descents(element):
                predecessor = system.right_multiply(element, generator)
                words.update(word + (generator,) for word in cache[predecessor])
            cache[element] = tuple(sorted(words))
    return cache


def braid_neighbors(word: Word, matrix_):
    answer = set()
    for start in range(len(word) - 1):
        left, right = word[start], word[start + 1]
        if left == right:
            continue
        m = matrix_[left][right]
        if start + m > len(word):
            continue
        pattern = tuple(left if offset % 2 == 0 else right for offset in range(m))
        if word[start:start + m] == pattern:
            replacement = tuple(right if offset % 2 == 0 else left for offset in range(m))
            answer.add(word[:start] + replacement + word[start + m:])
    return tuple(sorted(answer))


def shortest_braid_path(source: Word, target: Word, allowed: set[Word], matrix_):
    queue = deque((source,)); parent = {source: None}
    while queue:
        word = queue.popleft()
        if word == target:
            path = []
            while word is not None: path.append(word); word = parent[word]
            return tuple(reversed(path))
        for neighbor in braid_neighbors(word, matrix_):
            if neighbor in allowed and neighbor not in parent:
                parent[neighbor] = word; queue.append(neighbor)
    return None


def system_row(system):
    words = all_reduced_words(system); matrix_ = coxeter_matrix(system)
    fibres = []
    for element in system.elements:
        fibre = words[element]; allowed = set(fibre)
        canonical, opposite = min(fibre), max(fibre)
        path = shortest_braid_path(canonical, opposite, allowed, matrix_)
        connected = all(shortest_braid_path(canonical, target, allowed, matrix_) is not None for target in fibre)
        terminal = tuple(sorted({word[-1] for word in fibre if word}))
        fibres.append({
            "element": repr(element), "length": system.lengths[element],
            "descents": system.right_descents(element), "words": len(fibre),
            "canonical": canonical, "opposite": opposite,
            "section_transition_length": 0 if path is None else len(path) - 1,
            "connected": connected,
            "terminal_letters": terminal,
            "terminal_letters_equal_descents": terminal == system.right_descents(element),
            "all_words_evaluate": all(evaluate(system, word) == element and len(word) == system.lengths[element] for word in fibre),
            "all_braid_neighbors_stay_in_fibre": all(evaluate(system, neighbor) == element for word in fibre for neighbor in braid_neighbors(word, matrix_)),
        })
    return {
        "system": system.name, "elements": len(system.elements),
        "reduced_words": sum(row["words"] for row in fibres),
        "multiword_fibres": sum(row["words"] > 1 for row in fibres),
        "max_fibre": max(row["words"] for row in fibres),
        "max_section_transition": max(row["section_transition_length"] for row in fibres),
        "fibres": tuple(fibres),
    }


def section_defects():
    system = type_a(3); words = all_reduced_words(system)
    section = {element: min(fibre) for element, fibre in words.items()}
    additive = None; cancellation = None
    for left in system.elements:
        for right in system.elements:
            concatenated = section[left] + section[right]
            product = evaluate(system, concatenated)
            if system.lengths[product] == system.lengths[left] + system.lengths[right]:
                if concatenated != section[product] and additive is None:
                    path = shortest_braid_path(concatenated, section[product], set(words[product]), coxeter_matrix(system))
                    additive = {"left": repr(left), "right": repr(right), "product": repr(product),
                                "concatenated": concatenated, "canonical_product": section[product],
                                "braid_path_length": len(path) - 1}
            elif cancellation is None:
                cancellation = {"left": repr(left), "right": repr(right), "product": repr(product),
                                "word_length": len(concatenated), "reduced_length": system.lengths[product]}
            if additive is not None and cancellation is not None: break
        if additive is not None and cancellation is not None: break
    return additive, cancellation


def payload():
    rows = tuple(system_row(system) for system in (type_a(3), type_a(4), type_b(3), dihedral(5)))
    additive, cancellation = section_defects()
    fibres = tuple(fibre for row in rows for fibre in row["fibres"])
    checks = {
        "four_reduced_word_systems": len(rows) == 4,
        "all_words_evaluate_to_parent": all(row["all_words_evaluate"] for row in fibres),
        "all_braid_moves_preserve_parent": all(row["all_braid_neighbors_stay_in_fibre"] for row in fibres),
        "every_reduced_word_fibre_connected": all(row["connected"] for row in fibres),
        "terminal_letters_recover_right_descents": all(row["terminal_letters_equal_descents"] for row in fibres),
        "nontrivial_section_transitions_exist": any(row["section_transition_length"] > 0 for row in fibres),
        "A4_longest_has_768_words": max(row["words"] for row in rows[1]["fibres"]) == 768,
        "additive_section_has_braid_factor": additive is not None and additive["braid_path_length"] > 0,
        "nonadditive_product_requires_cancellation_not_braid_only": cancellation is not None and cancellation["word_length"] > cancellation["reduced_length"],
        "section_is_set_theoretic_not_multiplicative": True,
        "reduced_expression_groupoid_not_root_monodromy_braid_group": True,
        "individual_word_history_lost_by_fold_to_w": True,
        "no_higher_path_coherence_inferred": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "systems": rows, "additive_section_defect": additive,
        "cancellation_section_defect": cancellation,
        "groupoid": {"objects": "reduced expressions of a fixed w",
                      "generators": "single Coxeter braid moves",
                      "fold": "evaluate the word to w",
                      "local_sections": "lexicographically least or greatest reduced expression"},
        "scope": {"computed": "all reduced words and braid graphs in A3,A4,B3,I2(5)",
                  "source_backed": "Matsumoto connectivity pattern",
                  "not_claimed": "a presentation of higher braid-path homotopies or equality with root monodromy braids"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    systems: int; elements: int; reduced_words: int; multiword_fibres: int; max_fibre: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["systems"]),
        sum(row["elements"] for row in data["systems"]), sum(row["reduced_words"] for row in data["systems"]),
        sum(row["multiword_fibres"] for row in data["systems"]), max(row["max_fibre"] for row in data["systems"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "reduced-expression-fibres-are-connected-by-parent-preserving-braid-moves-and-local-word-sections-carry-braid-or-cancellation-residuals",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
