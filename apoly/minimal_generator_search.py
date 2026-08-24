"""Exhaustive candidate classification and minimal frontier (Work 101).

The Work-99 universe contains sixteen reversible ground generators and hence
65,536 candidate presentations.  Work 100 proved every generator semantic
and carrier sound.  This module classifies every subset for those two gates
and for exact ``K0``-to-``G(empty)`` connectivity.

Connectivity is recomputed in two independent ways: breadth-first closure and
disjoint-set union.  The complete reachable-component table and connected
bitset are retained.  Per-candidate path or cut certificates are derived on
demand from that table and their complete 65,536-row digest is frozen.
"""

from __future__ import annotations

from collections import Counter, deque
from dataclasses import dataclass
from enum import Enum
from functools import lru_cache
import hashlib
import json
from pathlib import Path

from . import post_audit4_contracts as pc
from . import tetra_generator_validation as tv


__all__ = [
    "WORK100_REPORT_DIGEST",
    "WORK100_SOURCE_SHA256",
    "ConnectivityStatus",
    "ConnectivityPathWitness",
    "ConnectivityCutWitness",
    "CandidatePresentationClassification",
    "ExhaustiveConnectivityCensus",
    "MinimalSuccessFrontier",
    "MinimalGeneratorSearchReport",
    "classify_candidate_presentation",
    "build_exhaustive_connectivity_census",
    "build_minimal_success_frontier",
    "build_minimal_generator_search",
]


WORK100_REPORT_DIGEST = (
    "d5fc7583ad17eced3a692b7ea8c302da65c4d2e3edee95eb243f34306d9637e3"
)
WORK100_SOURCE_SHA256 = (
    "ad5e6ef5b62e5e16ae85703ba4ec31fc3f35658f5094c1a675ece74e3560a880"
)

EXPECTED_CONNECTED_COUNT = 35082
EXPECTED_DISCONNECTED_COUNT = 30454
EXPECTED_SUCCESS_HISTOGRAM = (
    0, 0, 2, 28, 185, 760, 2160, 4464, 6851,
    7810, 6508, 3912, 1720, 546, 119, 16, 1,
)
EXPECTED_MINIMAL_MASKS = (0x0011, 0x0082)
EXPECTED_SELECTED_MASK = 0x0011


def _sha256(payload: object) -> str:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


def _source_sha256() -> str:
    path = Path(__file__).resolve().with_name("tetra_generator_validation.py")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _state_index(universe: pc.CandidateUniverse) -> dict[str, int]:
    return {row.identifier: index for index, row in enumerate(universe.states)}


def _edge_indices(
    universe: pc.CandidateUniverse,
) -> tuple[tuple[int, int], ...]:
    lookup = _state_index(universe)
    return tuple(
        (lookup[row.lower_state_identifier], lookup[row.upper_state_identifier])
        for row in universe.generators
    )


def _bfs_data(
    mask: int,
    universe: pc.CandidateUniverse,
) -> tuple[int, tuple[int | None, ...], tuple[int | None, ...]]:
    """Return reachable bitset, parent state, and parent generator."""

    if type(mask) is not int or not 0 <= mask < universe.presentation_count:
        raise ValueError("connectivity masks lie in the exact Work-99 range")
    states = _state_index(universe)
    source = states[universe.source_state_identifier]
    edges = _edge_indices(universe)
    adjacency: list[list[tuple[int, int]]] = [[] for _ in universe.states]
    for generator_index, (left, right) in enumerate(edges):
        if mask & (1 << generator_index):
            adjacency[left].append((generator_index, right))
            adjacency[right].append((generator_index, left))
    for rows in adjacency:
        rows.sort()
    parent_state: list[int | None] = [None] * len(universe.states)
    parent_generator: list[int | None] = [None] * len(universe.states)
    parent_state[source] = source
    queue = deque([source])
    while queue:
        cursor = queue.popleft()
        for generator_index, target in adjacency[cursor]:
            if parent_state[target] is None:
                parent_state[target] = cursor
                parent_generator[target] = generator_index
                queue.append(target)
    reachable = sum(
        1 << index for index, parent in enumerate(parent_state) if parent is not None
    )
    return reachable, tuple(parent_state), tuple(parent_generator)


def _union_find_reachable(mask: int, universe: pc.CandidateUniverse) -> int:
    parent = list(range(len(universe.states)))

    def find(value: int) -> int:
        while parent[value] != value:
            parent[value] = parent[parent[value]]
            value = parent[value]
        return value

    def union(left: int, right: int) -> None:
        a, b = find(left), find(right)
        if a != b:
            if a > b:
                a, b = b, a
            parent[b] = a

    for index, (left, right) in enumerate(_edge_indices(universe)):
        if mask & (1 << index):
            union(left, right)
    source = _state_index(universe)[universe.source_state_identifier]
    root = find(source)
    return sum(1 << index for index in range(len(parent)) if find(index) == root)


def _connected_bitset_hex(reachable: tuple[int, ...], target_index: int) -> str:
    values = bytearray(len(reachable) // 8)
    for mask, component in enumerate(reachable):
        if component & (1 << target_index):
            values[mask // 8] |= 1 << (mask % 8)
    return bytes(values).hex()


def _path_payload(
    mask: int,
    universe: pc.CandidateUniverse,
) -> tuple[tuple[str, ...], tuple[str, ...]] | None:
    reachable, parents, generators = _bfs_data(mask, universe)
    lookup = _state_index(universe)
    source = lookup[universe.source_state_identifier]
    target = lookup[universe.target_state_identifier]
    if not reachable & (1 << target):
        return None
    reverse_states = [target]
    reverse_generators = []
    cursor = target
    while cursor != source:
        parent = parents[cursor]
        generator = generators[cursor]
        if parent is None or generator is None:
            raise AssertionError("a reachable target lost its BFS predecessor")
        reverse_generators.append(generator)
        reverse_states.append(parent)
        cursor = parent
    state_ids = tuple(universe.states[index].identifier for index in reversed(reverse_states))
    generator_ids = tuple(
        universe.generators[index].identifier for index in reversed(reverse_generators)
    )
    return state_ids, generator_ids


def _cut_payload(
    mask: int,
    reachable: int,
    universe: pc.CandidateUniverse,
) -> tuple[tuple[str, ...], tuple[str, ...], tuple[str, ...]]:
    state_ids = tuple(
        row.identifier for index, row in enumerate(universe.states)
        if reachable & (1 << index)
    )
    selected_crossing = []
    unselected_crossing = []
    for index, (left, right) in enumerate(_edge_indices(universe)):
        crosses = bool(reachable & (1 << left)) != bool(reachable & (1 << right))
        if crosses:
            if mask & (1 << index):
                selected_crossing.append(universe.generators[index].identifier)
            else:
                unselected_crossing.append(universe.generators[index].identifier)
    return state_ids, tuple(selected_crossing), tuple(unselected_crossing)


def _classification_primitive(
    mask: int,
    reachable: int,
    universe: pc.CandidateUniverse,
) -> tuple[object, ...]:
    candidate = pc.candidate_from_mask(mask, universe)
    target = _state_index(universe)[universe.target_state_identifier]
    connected = bool(reachable & (1 << target))
    if connected:
        witness: object = ("path", _path_payload(mask, universe))
    else:
        witness = ("cut", _cut_payload(mask, reachable, universe))
    return (
        mask,
        candidate.identifier,
        candidate.generator_identifiers,
        True,
        True,
        reachable,
        connected,
        witness,
    )


@lru_cache(maxsize=1)
def _recomputed_census_reference() -> tuple[
    tuple[int, ...],
    tuple[int, ...],
    str,
    tuple[int, ...],
    str,
]:
    """Compute both exhaustive references once for repeated tamper checks."""

    universe = pc.build_candidate_universe()
    bfs_rows = tuple(
        _bfs_data(mask, universe)[0] for mask in range(universe.presentation_count)
    )
    union_rows = tuple(
        _union_find_reachable(mask, universe)
        for mask in range(universe.presentation_count)
    )
    target = _state_index(universe)[universe.target_state_identifier]
    connected = tuple(bool(row & (1 << target)) for row in bfs_rows)
    histogram = Counter(
        mask.bit_count() for mask, verdict in enumerate(connected) if verdict
    )
    connected_hex = _connected_bitset_hex(bfs_rows, target)
    stream_hasher = hashlib.sha256()
    for mask, reachable in enumerate(bfs_rows):
        stream_hasher.update(json.dumps(
            _classification_primitive(mask, reachable, universe),
            separators=(",", ":"),
        ).encode("ascii"))
    return (
        bfs_rows,
        union_rows,
        connected_hex,
        tuple(histogram[index] for index in range(17)),
        stream_hasher.hexdigest(),
    )


class ConnectivityStatus(str, Enum):
    CONNECTED = "connected"
    DISCONNECTED = "disconnected"


@dataclass(frozen=True)
class ConnectivityPathWitness:
    state_identifiers: tuple[str, ...]
    generator_identifiers: tuple[str, ...]
    path_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return self.state_identifiers, self.generator_identifiers

    def verifies(self, mask: int, universe: pc.CandidateUniverse) -> bool:
        expected = _path_payload(mask, universe)
        return (
            expected is not None
            and self.canonical_payload == expected
            and len(self.state_identifiers) == len(self.generator_identifiers) + 1
            and self.state_identifiers[0] == universe.source_state_identifier
            and self.state_identifiers[-1] == universe.target_state_identifier
            and set(self.generator_identifiers)
            <= set(pc.candidate_from_mask(mask, universe).generator_identifiers)
            and self.path_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True)
class ConnectivityCutWitness:
    reachable_state_identifiers: tuple[str, ...]
    selected_crossing_generators: tuple[str, ...]
    unselected_crossing_generators: tuple[str, ...]
    cut_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            self.reachable_state_identifiers,
            self.selected_crossing_generators,
            self.unselected_crossing_generators,
        )

    def verifies(
        self,
        mask: int,
        reachable: int,
        universe: pc.CandidateUniverse,
    ) -> bool:
        expected = _cut_payload(mask, reachable, universe)
        return (
            self.canonical_payload == expected
            and universe.source_state_identifier in self.reachable_state_identifiers
            and universe.target_state_identifier not in self.reachable_state_identifiers
            and self.selected_crossing_generators == ()
            and bool(self.unselected_crossing_generators)
            and self.cut_digest == _sha256(self.canonical_payload)
        )


@dataclass(frozen=True)
class CandidatePresentationClassification:
    candidate: pc.CandidatePresentation
    semantic_phi_preserving: bool
    certified_carrier_sound: bool
    reachable_state_bitset: int
    connectivity_status: ConnectivityStatus
    path_witness: ConnectivityPathWitness | None
    cut_witness: ConnectivityCutWitness | None
    classification_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work101-candidate-classification-v1",
            self.candidate.canonical_payload,
            self.semantic_phi_preserving,
            self.certified_carrier_sound,
            self.reachable_state_bitset,
            self.connectivity_status.value,
            None if self.path_witness is None else self.path_witness.path_digest,
            None if self.cut_witness is None else self.cut_witness.cut_digest,
        )

    def verifies(self) -> bool:
        try:
            universe = pc.build_candidate_universe()
            atomic = tv.build_atomic_generator_validation()
            reachable, _, _ = _bfs_data(self.candidate.mask, universe)
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        target = _state_index(universe)[universe.target_state_identifier]
        connected = bool(reachable & (1 << target))
        selected = set(self.candidate.generator_identifiers)
        accepted = set(atomic.accepted_generator_identifiers)
        if connected:
            witness_ok = (
                type(self.path_witness) is ConnectivityPathWitness
                and self.path_witness.verifies(self.candidate.mask, universe)
                and self.cut_witness is None
            )
        else:
            witness_ok = (
                self.path_witness is None
                and type(self.cut_witness) is ConnectivityCutWitness
                and self.cut_witness.verifies(
                    self.candidate.mask, reachable, universe
                )
            )
        return (
            self.candidate.verifies(universe)
            and self.semantic_phi_preserving is (selected <= accepted) is True
            and self.certified_carrier_sound is (selected <= accepted) is True
            and self.reachable_state_bitset == reachable == _union_find_reachable(
                self.candidate.mask, universe
            )
            and self.connectivity_status
            is (ConnectivityStatus.CONNECTED if connected else ConnectivityStatus.DISCONNECTED)
            and witness_ok
            and self.classification_digest == _sha256(self.canonical_payload)
        )


def classify_candidate_presentation(
    mask: int,
    census: "ExhaustiveConnectivityCensus | None" = None,
) -> CandidatePresentationClassification:
    universe = pc.build_candidate_universe()
    atomic = tv.build_atomic_generator_validation()
    if census is None:
        census = build_exhaustive_connectivity_census()
    if (
        type(census) is not ExhaustiveConnectivityCensus
        or census.universe_digest != universe.universe_digest
        or type(mask) is not int
        or not 0 <= mask < universe.presentation_count
    ):
        raise ValueError("classification needs one exact Work-101 census mask")
    candidate = pc.candidate_from_mask(mask, universe)
    reachable = census.reachable_state_bitsets[mask]
    target = _state_index(universe)[universe.target_state_identifier]
    connected = bool(reachable & (1 << target))
    selected = set(candidate.generator_identifiers)
    accepted = set(atomic.accepted_generator_identifiers)
    if connected:
        payload = _path_payload(mask, universe)
        if payload is None:
            raise AssertionError("connected census row lacks a path")
        provisional_path = ConnectivityPathWitness(payload[0], payload[1], "")
        path = ConnectivityPathWitness(
            provisional_path.state_identifiers,
            provisional_path.generator_identifiers,
            _sha256(provisional_path.canonical_payload),
        )
        cut = None
        status = ConnectivityStatus.CONNECTED
    else:
        payload = _cut_payload(mask, reachable, universe)
        provisional_cut = ConnectivityCutWitness(*payload, "")
        cut = ConnectivityCutWitness(
            provisional_cut.reachable_state_identifiers,
            provisional_cut.selected_crossing_generators,
            provisional_cut.unselected_crossing_generators,
            _sha256(provisional_cut.canonical_payload),
        )
        path = None
        status = ConnectivityStatus.DISCONNECTED
    provisional = CandidatePresentationClassification(
        candidate,
        selected <= accepted,
        selected <= accepted,
        reachable,
        status,
        path,
        cut,
        "",
    )
    result = CandidatePresentationClassification(
        provisional.candidate,
        provisional.semantic_phi_preserving,
        provisional.certified_carrier_sound,
        provisional.reachable_state_bitset,
        provisional.connectivity_status,
        provisional.path_witness,
        provisional.cut_witness,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("a Work-101 candidate classification failed replay")
    return result


@dataclass(frozen=True)
class ExhaustiveConnectivityCensus:
    universe_digest: str
    atomic_report_digest: str
    reachable_state_bitsets: tuple[int, ...]
    reachable_table_digest: str
    connected_bitset_hex: str
    connected_bitset_digest: str
    classification_stream_digest: str
    semantic_sound_count: int
    carrier_sound_count: int
    connected_count: int
    disconnected_count: int
    connected_size_histogram: tuple[int, ...]
    bfs_union_find_agree: bool
    census_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work101-exhaustive-connectivity-census-v1",
            self.universe_digest,
            self.atomic_report_digest,
            self.reachable_table_digest,
            self.connected_bitset_digest,
            self.classification_stream_digest,
            self.semantic_sound_count,
            self.carrier_sound_count,
            self.connected_count,
            self.disconnected_count,
            self.connected_size_histogram,
            self.bfs_union_find_agree,
        )

    def verifies(self) -> bool:
        try:
            universe = pc.build_candidate_universe()
            atomic = tv.build_atomic_generator_validation()
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        if (
            self.universe_digest != universe.universe_digest
            or self.atomic_report_digest != atomic.report_digest
            or len(self.reachable_state_bitsets) != universe.presentation_count
            or any(type(row) is not int or not 0 < row < 1 << len(universe.states)
                   for row in self.reachable_state_bitsets)
        ):
            return False
        bfs_rows, union_rows, connected_hex, expected_histogram, stream_digest = (
            _recomputed_census_reference()
        )
        if bfs_rows != union_rows or self.reachable_state_bitsets != bfs_rows:
            return False
        target = _state_index(universe)[universe.target_state_identifier]
        connected = tuple(
            bool(row & (1 << target)) for row in self.reachable_state_bitsets
        )
        histogram = Counter(
            mask.bit_count() for mask, verdict in enumerate(connected) if verdict
        )
        return (
            self.reachable_table_digest == _sha256(self.reachable_state_bitsets)
            and self.connected_bitset_hex == connected_hex
            and len(bytes.fromhex(self.connected_bitset_hex)) == 8192
            and self.connected_bitset_digest
            == hashlib.sha256(bytes.fromhex(connected_hex)).hexdigest()
            and self.classification_stream_digest == stream_digest
            and self.semantic_sound_count == universe.presentation_count == 65536
            and self.carrier_sound_count == universe.presentation_count == 65536
            and self.connected_count == sum(connected) == EXPECTED_CONNECTED_COUNT
            and self.disconnected_count
            == len(connected) - sum(connected) == EXPECTED_DISCONNECTED_COUNT
            and self.connected_size_histogram
            == tuple(histogram[index] for index in range(17))
            == expected_histogram
            == EXPECTED_SUCCESS_HISTOGRAM
            and self.bfs_union_find_agree is True
            and self.census_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_exhaustive_connectivity_census() -> ExhaustiveConnectivityCensus:
    universe = pc.build_candidate_universe()
    atomic = tv.build_atomic_generator_validation()
    bfs_rows, union_rows, connected_hex, expected_histogram, stream_digest = (
        _recomputed_census_reference()
    )
    if bfs_rows != union_rows:
        raise AssertionError("the Work-101 BFS and union-find censuses disagree")
    target = _state_index(universe)[universe.target_state_identifier]
    connected = tuple(bool(row & (1 << target)) for row in bfs_rows)
    histogram = Counter(mask.bit_count() for mask, value in enumerate(connected) if value)
    provisional = ExhaustiveConnectivityCensus(
        universe.universe_digest,
        atomic.report_digest,
        bfs_rows,
        _sha256(bfs_rows),
        connected_hex,
        hashlib.sha256(bytes.fromhex(connected_hex)).hexdigest(),
        stream_digest,
        universe.presentation_count,
        universe.presentation_count,
        sum(connected),
        len(connected) - sum(connected),
        expected_histogram,
        bfs_rows == union_rows,
        "",
    )
    result = ExhaustiveConnectivityCensus(
        provisional.universe_digest,
        provisional.atomic_report_digest,
        provisional.reachable_state_bitsets,
        provisional.reachable_table_digest,
        provisional.connected_bitset_hex,
        provisional.connected_bitset_digest,
        provisional.classification_stream_digest,
        provisional.semantic_sound_count,
        provisional.carrier_sound_count,
        provisional.connected_count,
        provisional.disconnected_count,
        provisional.connected_size_histogram,
        provisional.bfs_union_find_agree,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-101 exhaustive census failed exact replay")
    return result


@dataclass(frozen=True)
class MinimalSuccessFrontier:
    census_digest: str
    endpoint_hamming_distance: int
    maximum_bit_change_per_generator: int
    derived_generator_lower_bound: int
    minimum_successful_generator_count: int
    lower_rank_failure_masks: tuple[int, ...]
    co_minimal_success_masks: tuple[int, ...]
    co_minimal_classifications: tuple[CandidatePresentationClassification, ...]
    selected_mask: int
    selected_classification: CandidatePresentationClassification
    selection_rule: str
    frontier_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work101-minimal-success-frontier-v1",
            self.census_digest,
            self.endpoint_hamming_distance,
            self.maximum_bit_change_per_generator,
            self.derived_generator_lower_bound,
            self.minimum_successful_generator_count,
            self.lower_rank_failure_masks,
            self.co_minimal_success_masks,
            tuple(row.classification_digest for row in self.co_minimal_classifications),
            self.selected_mask,
            self.selected_classification.classification_digest,
            self.selection_rule,
        )

    def verifies(self, census: ExhaustiveConnectivityCensus | None = None) -> bool:
        if census is None:
            census = build_exhaustive_connectivity_census()
        if type(census) is not ExhaustiveConnectivityCensus:
            return False
        try:
            universe = pc.build_candidate_universe()
            source = next(row.bits for row in universe.states
                          if row.identifier == universe.source_state_identifier)
            target = next(row.bits for row in universe.states
                          if row.identifier == universe.target_state_identifier)
            lower_masks = tuple(
                row.mask
                for row in pc.iter_presentations_by_combinations(universe)
                if row.generator_count < 2
            )
            minimal_masks = tuple(
                row.mask
                for row in pc.iter_presentations_by_combinations(universe)
                if row.generator_count == 2
                and census.reachable_state_bitsets[row.mask]
                & (1 << _state_index(universe)[universe.target_state_identifier])
            )
            expected_classifications = tuple(
                classify_candidate_presentation(mask, census) for mask in minimal_masks
            )
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        lower_disconnected = all(
            not census.reachable_state_bitsets[mask]
            & (1 << _state_index(universe)[universe.target_state_identifier])
            for mask in lower_masks
        )
        return (
            census.verifies()
            and self.census_digest == census.census_digest
            and self.endpoint_hamming_distance
            == sum(left != right for left, right in zip(source, target)) == 2
            and self.maximum_bit_change_per_generator
            == max(sum(left != right for left, right in zip(row.lower_bits, row.upper_bits))
                   for row in universe.generators) == 1
            and self.derived_generator_lower_bound == 2
            and self.minimum_successful_generator_count == 2
            and self.lower_rank_failure_masks == lower_masks
            and len(lower_masks) == 17
            and lower_disconnected
            and self.co_minimal_success_masks
            == minimal_masks == EXPECTED_MINIMAL_MASKS
            and self.co_minimal_classifications == expected_classifications
            and all(
                row.verifies()
                and row.connectivity_status is ConnectivityStatus.CONNECTED
                and row.candidate.generator_count == 2
                for row in self.co_minimal_classifications
            )
            and self.selected_mask == minimal_masks[0] == EXPECTED_SELECTED_MASK
            and self.selected_classification == expected_classifications[0]
            and self.selection_rule
            == "select the lexicographically first generator-ID tuple only after retaining every cardinality-minimal success"
            and self.frontier_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_minimal_success_frontier() -> MinimalSuccessFrontier:
    universe = pc.build_candidate_universe()
    census = build_exhaustive_connectivity_census()
    target_index = _state_index(universe)[universe.target_state_identifier]
    lower = tuple(
        row.mask
        for row in pc.iter_presentations_by_combinations(universe)
        if row.generator_count < 2
    )
    minimal = tuple(
        row.mask
        for row in pc.iter_presentations_by_combinations(universe)
        if row.generator_count == 2
        and census.reachable_state_bitsets[row.mask] & (1 << target_index)
    )
    classifications = tuple(
        classify_candidate_presentation(mask, census) for mask in minimal
    )
    provisional = MinimalSuccessFrontier(
        census.census_digest,
        2,
        1,
        2,
        2,
        lower,
        minimal,
        classifications,
        minimal[0],
        classifications[0],
        "select the lexicographically first generator-ID tuple only after retaining every cardinality-minimal success",
        "",
    )
    result = MinimalSuccessFrontier(
        provisional.census_digest,
        provisional.endpoint_hamming_distance,
        provisional.maximum_bit_change_per_generator,
        provisional.derived_generator_lower_bound,
        provisional.minimum_successful_generator_count,
        provisional.lower_rank_failure_masks,
        provisional.co_minimal_success_masks,
        provisional.co_minimal_classifications,
        provisional.selected_mask,
        provisional.selected_classification,
        provisional.selection_rule,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies(census):
        raise AssertionError("the Work-101 minimal-success frontier failed replay")
    return result


@dataclass(frozen=True)
class MinimalGeneratorSearchReport:
    work100_report_digest: str
    work100_source_sha256: str
    census: ExhaustiveConnectivityCensus
    frontier: MinimalSuccessFrontier
    candidate_count: int
    semantic_sound_count: int
    carrier_sound_count: int
    connected_count: int
    disconnected_count: int
    work99_obligations_discharged: tuple[str, ...]
    selected_for_work102: pc.CandidatePresentation
    nonclaims: tuple[str, ...]
    report_digest: str

    @property
    def canonical_payload(self) -> tuple[object, ...]:
        return (
            "work101-minimal-generator-search-v1",
            self.work100_report_digest,
            self.work100_source_sha256,
            self.census.census_digest,
            self.frontier.frontier_digest,
            self.candidate_count,
            self.semantic_sound_count,
            self.carrier_sound_count,
            self.connected_count,
            self.disconnected_count,
            self.work99_obligations_discharged,
            self.selected_for_work102.canonical_payload,
            self.nonclaims,
        )

    def verifies(self) -> bool:
        try:
            atomic = tv.build_atomic_generator_validation()
            contract = pc.build_post_audit4_contract()
        except (TypeError, ValueError, AssertionError, AttributeError, KeyError):
            return False
        universe = contract.universe
        return (
            atomic.verifies()
            and self.work100_report_digest == atomic.report_digest
            == WORK100_REPORT_DIGEST
            and self.work100_source_sha256 == _source_sha256()
            == WORK100_SOURCE_SHA256
            and self.census.verifies()
            and self.census.atomic_report_digest == atomic.report_digest
            and self.frontier.verifies(self.census)
            and self.frontier.census_digest == self.census.census_digest
            and self.candidate_count == universe.presentation_count == 65536
            and self.semantic_sound_count
            == self.census.semantic_sound_count == 65536
            and self.carrier_sound_count
            == self.census.carrier_sound_count == 65536
            and self.connected_count
            == self.census.connected_count == EXPECTED_CONNECTED_COUNT
            and self.disconnected_count
            == self.census.disconnected_count == EXPECTED_DISCONNECTED_COUNT
            and self.work99_obligations_discharged
            == contract.universe.downstream_obligations[2:]
            and self.selected_for_work102
            == self.frontier.selected_classification.candidate
            == pc.candidate_from_mask(EXPECTED_SELECTED_MASK, universe)
            and self.nonclaims == (
                "the selected two-generator ground presentation repairs only the certified K0-to-G(empty) witness",
                "exhaustion of this finite universe is not nonexistence or minimality among all finite local presentations",
                "Work101 does not yet construct the versioned computad or admit its generators into M_total",
                "connectivity of one endpoint pair does not prove universal normalization, component-map injectivity, coherence, or FDT",
            )
            and self.report_digest == _sha256(self.canonical_payload)
        )


@lru_cache(maxsize=1)
def build_minimal_generator_search() -> MinimalGeneratorSearchReport:
    atomic = tv.build_atomic_generator_validation()
    contract = pc.build_post_audit4_contract()
    census = build_exhaustive_connectivity_census()
    frontier = build_minimal_success_frontier()
    selected = pc.candidate_from_mask(frontier.selected_mask, contract.universe)
    nonclaims = (
        "the selected two-generator ground presentation repairs only the certified K0-to-G(empty) witness",
        "exhaustion of this finite universe is not nonexistence or minimality among all finite local presentations",
        "Work101 does not yet construct the versioned computad or admit its generators into M_total",
        "connectivity of one endpoint pair does not prove universal normalization, component-map injectivity, coherence, or FDT",
    )
    provisional = MinimalGeneratorSearchReport(
        atomic.report_digest,
        _source_sha256(),
        census,
        frontier,
        contract.universe.presentation_count,
        census.semantic_sound_count,
        census.carrier_sound_count,
        census.connected_count,
        census.disconnected_count,
        contract.universe.downstream_obligations[2:],
        selected,
        nonclaims,
        "",
    )
    result = MinimalGeneratorSearchReport(
        provisional.work100_report_digest,
        provisional.work100_source_sha256,
        provisional.census,
        provisional.frontier,
        provisional.candidate_count,
        provisional.semantic_sound_count,
        provisional.carrier_sound_count,
        provisional.connected_count,
        provisional.disconnected_count,
        provisional.work99_obligations_discharged,
        provisional.selected_for_work102,
        provisional.nonclaims,
        _sha256(provisional.canonical_payload),
    )
    if not result.verifies():
        raise AssertionError("the Work-101 minimal-generator search failed exact replay")
    return result
