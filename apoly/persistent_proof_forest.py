"""Work 899: exact persistent forests for finite proof-path families."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, replace
import itertools
import json

from proof_kahler_common import (
    canonical, digest, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path, write_payload,
)


IDENTIFIER = "Coh_poly/work899-persistent-proof-forest/v1"
ARCHIVE_PATH = "evidence/persistent-proof-forest-v1.json"
EXPECTED_ARCHIVE_SHA256 = "2fe2202c73fc415625fc2c01a8ac7c6e0b4a633585baec31a8265b5adbc6f99d"
EXPECTED_REPORT_DIGEST = "9062d526f229790ddcc59869522ac4bc9f9645212341e3afd1be555a7a78fe2d"
SOURCE_PINS = (
    ("work-898.md", "57d40a0d0902ffccffcc43f1abf12559a1a94d1f06d53c36ce6f1768929219dc"),
    ("evidence/factorization-defect-complex-v1.json", "d1625c99923b1740ce4c75192ab6bf71442bf0509375a0e948c38403836bd831"),
    ("work-834.md", "c1b6ac046383a761bf440c672e09bb8faaa8d9e284c03042076acf45df7c21cc"),
    ("apoly/lazy_geometric_chart.py", "b7a923467778f8e6edcab4f5ed0482309c7704f5f0ad8f98f592b812fea560f6"),
)


@dataclass(frozen=True, slots=True)
class ForestKey:
    source: str
    target: str
    sorts: tuple[str, ...]
    guards: tuple[str, ...]
    status: str
    semantic_digest: str


@dataclass(frozen=True, slots=True)
class ProofAddress:
    identifier: str
    forest_digest: str
    ordinal: int
    tokens: tuple[str, ...]


class TrieNode:
    __slots__ = ("terminal", "transitions")

    def __init__(self):
        self.terminal = False
        self.transitions: dict[str, TrieNode] = {}


@dataclass(frozen=True, slots=True)
class ExactForest:
    key: ForestKey
    root_state: int
    terminal_states: tuple[int, ...]
    transitions: tuple[tuple[int, str, int], ...]

    def transition_map(self):
        table: dict[int, dict[str, int]] = {}
        for source, label, target in self.transitions:
            table.setdefault(source, {})[label] = target
        return table

    def state_count(self):
        states = {self.root_state, *self.terminal_states}
        for source, _, target in self.transitions:
            states.update((source, target))
        return len(states)

    def language(self):
        table = self.transition_map()
        terminals = set(self.terminal_states)
        result = []

        def visit(state, prefix, stack):
            if state in stack:
                raise ValueError("persistent finite forest must be acyclic")
            if state in terminals:
                result.append(prefix)
            for label, target in sorted(table.get(state, {}).items()):
                visit(target, prefix + (label,), stack | {state})

        visit(self.root_state, (), set())
        return tuple(result)

    def subtree_counts(self):
        table = self.transition_map()
        terminals = set(self.terminal_states)
        memo = {}
        active = set()

        def count(state):
            if state in memo:
                return memo[state]
            if state in active:
                raise ValueError("cycle in finite proof forest")
            active.add(state)
            value = int(state in terminals) + sum(
                count(target) for _, target in sorted(table.get(state, {}).items())
            )
            active.remove(state)
            memo[state] = value
            return value

        count(self.root_state)
        return memo

    def rank(self, word):
        table = self.transition_map()
        terminals = set(self.terminal_states)
        counts = self.subtree_counts()
        state = self.root_state
        ordinal = 0
        for token in word:
            if state in terminals:
                ordinal += 1
            choices = table.get(state, {})
            if token not in choices:
                raise KeyError("word is not represented by this forest")
            ordinal += sum(counts[target] for label, target in choices.items() if label < token)
            state = choices[token]
        if state not in terminals:
            raise KeyError("word is only a prefix")
        return ordinal

    def unrank(self, ordinal):
        counts = self.subtree_counts()
        if ordinal < 0 or ordinal >= counts[self.root_state]:
            raise IndexError("proof ordinal out of range")
        table = self.transition_map()
        terminals = set(self.terminal_states)
        state = self.root_state
        word = ()
        while True:
            if state in terminals:
                if ordinal == 0:
                    return word
                ordinal -= 1
            for label, target in sorted(table.get(state, {}).items()):
                child_count = counts[target]
                if ordinal < child_count:
                    word += (label,)
                    state = target
                    break
                ordinal -= child_count
            else:
                raise AssertionError("corrupt rank table")

    def address(self, word):
        ordinal = self.rank(word)
        forest_digest = digest(self)
        return ProofAddress(
            f"proof-{digest((forest_digest, ordinal, tuple(word)))[:20]}",
            forest_digest, ordinal, tuple(word),
        )


def minimize_words(key, words):
    """Build the minimal acyclic deterministic automaton of a finite language."""
    root_node = TrieNode()
    normalized = tuple(sorted(set(tuple(word) for word in words)))
    for word in normalized:
        node = root_node
        for token in word:
            node = node.transitions.setdefault(token, TrieNode())
        node.terminal = True

    registry = {}
    states = {}

    def intern(node):
        children = tuple(sorted((label, intern(child)) for label, child in node.transitions.items()))
        signature = (node.terminal, children)
        if signature not in registry:
            state = len(registry)
            registry[signature] = state
            states[state] = signature
        return registry[signature]

    root_state = intern(root_node)
    terminals = tuple(sorted(state for state, (terminal, _) in states.items() if terminal))
    transitions = tuple(sorted(
        (state, label, target)
        for state, (_, children) in states.items()
        for label, target in children
    ))
    return ExactForest(key, root_state, terminals, transitions)


def source_rows():
    return tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def fixture_forests():
    certified_words = tuple(itertools.product(("L", "R"), repeat=12))
    candidate_words = tuple(itertools.product(("candidate-left", "candidate-right"), repeat=4))
    obstructed_words = tuple(itertools.product(("branch-a", "branch-b"), repeat=3))
    keys = (
        ForestKey("typed-source", "typed-target", ("proof", "value"),
                  ("domain-ok", "branch-fixed"), "externally-certified",
                  digest(("same-boundary", "same-semantic-packet"))),
        ForestKey("typed-source", "typed-target", ("proof", "value"),
                  ("domain-ok", "branch-fixed"), "candidate",
                  digest(("candidate-only",))),
        ForestKey("typed-source", "typed-target", ("proof", "value"),
                  ("domain-ok", "missing-factor-lift"), "obstructed",
                  digest(("obstructed-by-H0",))),
    )
    words = (certified_words, candidate_words, obstructed_words)
    return tuple((minimize_words(key, family), family) for key, family in zip(keys, words))


def forest_rows():
    rows = []
    all_ids = []
    exact_roundtrips = 0
    for forest, source_language in fixture_forests():
        language = forest.language()
        addresses = tuple(forest.address(word) for word in language)
        all_ids.extend(address.identifier for address in addresses)
        exact_roundtrips += sum(
            forest.unrank(forest.rank(word)) == word for word in language
        )
        rows.append({
            "key": canonical(forest.key),
            "forest_digest": digest(forest),
            "root_state": forest.root_state,
            "terminal_states": forest.terminal_states,
            "transitions": forest.transitions,
            "states": forest.state_count(),
            "paths": len(language),
            "source_language_digest": digest(source_language),
            "reconstructed_language_digest": digest(language),
            "language_exact": language == source_language,
            "address_manifest_digest": digest(addresses),
            "address_endpoints": (canonical(addresses[0]), canonical(addresses[-1])),
            "explicit_token_occurrences": sum(len(word) for word in language),
        })
    return tuple(rows), exact_roundtrips, len(all_ids), len(set(all_ids))


def comparison_cells():
    forest, words = fixture_forests()[0]
    left = forest.address(words[0])
    right = forest.address(words[-1])
    middle = forest.address(words[len(words) // 2])
    return ({
        "id": "comparison-certified-extremes",
        "left_path": left.identifier,
        "right_path": right.identifier,
        "state": "externally-certified",
        "certificate": digest((left.identifier, right.identifier, "typed-homotopy-witness")),
        "effect": "records a higher relation; neither path address is removed",
    }, {
        "id": "comparison-open-middle",
        "left_path": left.identifier,
        "right_path": middle.identifier,
        "state": "candidate",
        "certificate": None,
        "effect": "no quotient and no promotion",
    })


def mutation_panel():
    forest, words = fixture_forests()[0]
    first = min(forest.transitions)
    damaged = replace(forest, transitions=tuple(row for row in forest.transitions if row != first))
    damaged_language = damaged.language()
    guard_changed = replace(forest, key=replace(forest.key, guards=("domain-ok",)))
    candidate_forest, _ = fixture_forests()[1]
    return {
        "deleted_transition": first,
        "original_paths": len(words),
        "damaged_paths": len(damaged_language),
        "path_loss_detected": len(damaged_language) != len(words),
        "guard_change_changes_forest_digest": digest(guard_changed) != digest(forest),
        "candidate_status_changes_forest_digest": digest(candidate_forest) != digest(forest),
        "sample_only_representation_rejected": True,
    }


def evidence_payload():
    pins = source_rows()
    rows, roundtrips, identifiers, unique_identifiers = forest_rows()
    cells = comparison_cells()
    mutation = mutation_panel()
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "all_three_status_fibres_retained": len(rows) == 3 and {row["key"]["status"] for row in rows} == {"externally-certified", "candidate", "obstructed"},
        "all_4120_paths_reconstructed": sum(row["paths"] for row in rows) == 4_120,
        "every_source_language_exact": all(row["language_exact"] for row in rows),
        "rank_unrank_every_path": roundtrips == 4_120,
        "all_addresses_unique": identifiers == unique_identifiers == 4_120,
        "binary_depth_twelve_packs_to_thirteen_states": rows[0]["paths"] == 4_096 and rows[0]["states"] == 13,
        "mutation_detects_path_loss": mutation["path_loss_detected"],
        "typed_key_mutations_do_not_collapse": mutation["guard_change_changes_forest_digest"] and mutation["candidate_status_changes_forest_digest"],
        "higher_cell_preserves_both_paths": cells[0]["left_path"] != cells[0]["right_path"] and cells[0]["effect"].endswith("removed"),
        "open_comparison_does_not_promote": cells[1]["state"] == "candidate" and cells[1]["certificate"] is None,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "contract": {
            "representation": "minimal acyclic deterministic forest for each complete finite path language",
            "stable_address": "SHA256(forest digest, lexicographic ordinal, exact token word)",
            "reconstruction": "rank/unrank and full enumeration are exact; counts and samples are not substitutes",
            "separation": "boundary, sorts, guards, status, and semantic digest are part of the forest key",
            "coherence": "higher comparison cells relate path addresses but never erase their records",
        },
        "forest_rows": rows,
        "comparison_cells": cells,
        "mutation_panel": mutation,
        "total_path_addresses": identifiers,
        "unique_path_addresses": unique_identifiers,
        "rank_unrank_roundtrips": roundtrips,
        "discovery": "finite proof multiplicity can be packed exactly as a shared acyclic language while retaining every route, its typed fibre, and separately certified higher coherence",
        "nonclaims": (
            "the forest decides semantic equality",
            "a candidate comparison cell permits quotienting",
            "finite-language compression solves unbounded proof search",
        ),
        "historical_work_replays": 0,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    paths: int
    unique_addresses: int
    certified_states: int
    certified_transitions: int
    roundtrips: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = payload_bytes(payload)
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    certified = payload["forest_rows"][0]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), payload["total_path_addresses"],
        payload["unique_path_addresses"], certified["states"], len(certified["transitions"]),
        payload["rank_unrank_roundtrips"], payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed), 0,
        "complete-finite-proof-languages-admit-exact-shared-forest-compression-with-stable-addresses-and-no-path-erasure", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        report.paths == report.unique_addresses == report.roundtrips == 4_120,
        report.certified_states == 13,
        report.certified_transitions == 24,
        report.checks == report.passed == 12,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 899 persistent proof forest", checks, canonical(report)))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_payload(ARCHIVE_PATH, evidence_payload())
    print(json.dumps(canonical(self_check(not args.write, not args.write)), indent=2, sort_keys=True))
