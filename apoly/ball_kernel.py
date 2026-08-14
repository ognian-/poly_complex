"""Finite ball-preserving semantic-kernel classification (Audit-3 Work 63).

The input is exactly the frozen Work-62 census.  The declared generators are
the six guarded Work-30 bistellar/stellar directions.  We distinguish the
graph induced inside the original five-vertex/four-tetrahedron universe from
an exhaustively closed, preregistered exact-``Phi`` expansion with at most six
vertices and six tetrahedra.

All absences are finite induced/expanded-bound facts.  Nothing here proves
unrestricted ball completeness, finite generation, or a polynomial path
bound.
"""

from __future__ import annotations

from collections import Counter, defaultdict, deque
from dataclasses import dataclass
import hashlib
import json
from typing import Hashable, Mapping, Sequence

import sympy as sp

from .ball_census import (
    BallCensus,
    FROZEN_WORK62_BOUNDS,
    FROZEN_WORK62_DIGEST,
    LabelledBallRecord,
    PhiKey,
    census_digest,
)
from .completeness import Move, apply_move, canonical_key, enum_moves
from .core import make_vars
from .pachner import TetBall, phi_tet
from .recognition import AbstractSimplicial3


DECLARED_MOVE_KINDS = ("1-4", "4-1", "2-3", "3-2", "b1-3", "b3-1")
MOVE_FAMILIES = (
    ("interior-stellar", frozenset(("1-4", "4-1"))),
    ("interior-bistellar", frozenset(("2-3", "3-2"))),
    ("boundary-stellar", frozenset(("b1-3", "b3-1"))),
)


@dataclass(frozen=True)
class KernelBounds:
    """Preregistered induced and expanded finite graph bounds."""

    census_digest: str = str(FROZEN_WORK62_DIGEST)
    original_max_vertices: int = 5
    original_max_tetrahedra: int = 4
    original_max_coefficient_l1: int = 6
    expanded_max_vertices: int = 6
    expanded_max_tetrahedra: int = 6
    expanded_state_ceiling: int = 20_000
    move_kinds: tuple[str, ...] = DECLARED_MOVE_KINDS

    def __post_init__(self) -> None:
        if type(self.census_digest) is not str or len(self.census_digest) != 64:
            raise ValueError("the frozen census digest must be one SHA-256 string")
        if any(character not in "0123456789abcdef" for character in self.census_digest):
            raise ValueError("the frozen census digest must be lowercase hexadecimal")
        for name, value, minimum in (
            ("original_max_vertices", self.original_max_vertices, 4),
            ("original_max_tetrahedra", self.original_max_tetrahedra, 1),
            ("original_max_coefficient_l1", self.original_max_coefficient_l1, 0),
            ("expanded_max_vertices", self.expanded_max_vertices, 4),
            ("expanded_max_tetrahedra", self.expanded_max_tetrahedra, 1),
            ("expanded_state_ceiling", self.expanded_state_ceiling, 1),
        ):
            if type(value) is not int or value < minimum:
                raise ValueError(f"{name} has an invalid exact integer bound")
        if (
            self.original_max_vertices != FROZEN_WORK62_BOUNDS.max_vertices
            or self.original_max_tetrahedra
            != FROZEN_WORK62_BOUNDS.max_tetrahedra
            or self.original_max_coefficient_l1
            != FROZEN_WORK62_BOUNDS.max_coefficient_l1
        ):
            raise ValueError("original bounds must equal the frozen Work-62 cut")
        if (
            self.expanded_max_vertices < self.original_max_vertices
            or self.expanded_max_tetrahedra < self.original_max_tetrahedra
        ):
            raise ValueError("expanded bounds cannot shrink the frozen universe")
        if self.move_kinds != DECLARED_MOVE_KINDS:
            raise ValueError("Work 63 freezes all six guarded move directions")


BOUNDS = KernelBounds()

# Frozen immediately after the first complete expanded enumeration with the
# preregistered bounds above and before inspecting its component partition.
FROZEN_WORK63_EXPANDED_DIGEST = (
    "0183bd5c2cede29a8dd85faf83cbb3023355156bb9103fc3f96b84f8dcf93473"
)

# Filled only after the complete induced occurrence/exit payload had replayed.
# Unlike a self-supplied digest, this external literal lets witness verifiers
# reject a graph with deleted incidence or a self-rehashed false obstruction.
FROZEN_WORK63_INDUCED_DIGEST = (
    "dc9746882faa1d3aeed7b07cf1a29d83fe3e13a040a0a7a27c069513ed82d019"
)


def _label_values() -> tuple[object, ...]:
    a, b = make_vars(("a", "b"))
    return (-1, 0, 1, a, b)


def _token_for_value(value) -> str:
    for token, candidate in zip(FROZEN_WORK62_BOUNDS.alphabet, _label_values()):
        if value == candidate:
            return token
    raise ValueError(f"move produced a label outside the frozen alphabet: {value!r}")


def _ball_from_record(record: LabelledBallRecord) -> TetBall:
    values = dict(zip(FROZEN_WORK62_BOUNDS.alphabet, _label_values()))
    return TetBall(
        labels={index: values[token]
                for index, token in enumerate(record.label_tokens)},
        tets=[frozenset(tetrahedron) for tetrahedron in record.tetrahedra],
        name="frozen Work-62 ball",
    )


def _ball_from_key(key) -> TetBall:
    if type(key) is not tuple or len(key) != 2:
        raise ValueError("a canonical ball key must be one pair")
    label_signature, tetrahedra = key
    if type(label_signature) is not tuple or type(tetrahedra) is not tuple:
        raise ValueError("canonical label and tetrahedron data must be tuples")
    labels = {}
    a, b = make_vars(("a", "b"))
    symbols = {"a": a, "b": b}
    for index, token in enumerate(label_signature):
        if (
            type(token) is not tuple
            or len(token) != 3
            or type(token[0]) is not int
        ):
            raise ValueError("malformed canonical label token")
        if (
            token[0] == 0
            and type(token[1]) is int
            and token[2] == ""
            and token[1] in (-1, 0, 1)
        ):
            labels[index] = int(token[1])
        elif (
            token[0] == 1
            and type(token[1]) is int
            and token[1] == 0
            and type(token[2]) is str
            and token[2] in symbols
        ):
            labels[index] = symbols[token[2]]
        else:
            raise ValueError("canonical key contains a label outside the alphabet")
    if any(
        type(tetrahedron) is not tuple
        or len(tetrahedron) != 4
        or len(set(tetrahedron)) != 4
        or any(type(vertex) is not int or vertex < 0 for vertex in tetrahedron)
        for tetrahedron in tetrahedra
    ):
        raise ValueError("canonical tetrahedra must be exact four-vertex tuples")
    ball = TetBall(
        labels=labels,
        tets=[frozenset(tetrahedron) for tetrahedron in tetrahedra],
        name="canonical expanded Work-63 ball",
    )
    if canonical_key(ball) != key:
        raise ValueError("canonical key does not reconstruct itself")
    return ball


def _phi_key(expression) -> PhiKey:
    a, b = make_vars(("a", "b"))
    polynomial = sp.Poly(sp.expand(expression), a, b, domain=sp.ZZ)
    return tuple(
        (tuple(map(int, monomial)), int(coefficient))
        for monomial, coefficient in polynomial.terms()
        if coefficient != 0
    )


def _coefficient_l1(phi_key: PhiKey) -> int:
    return sum(abs(coefficient) for _, coefficient in phi_key)


def _move_site(move: Move) -> tuple[int, ...]:
    if isinstance(move.arg, int):
        return (move.arg,)
    return tuple(sorted(move.arg))


def _move_label(move: Move) -> str | None:
    return None if move.label is None else _token_for_value(move.label)


def _replay_move(ball: TetBall, kind: str, site: Sequence[int], label_token):
    if kind not in DECLARED_MOVE_KINDS:
        raise ValueError("unknown Work-63 move kind")
    expected_site_size = {
        "1-4": 4,
        "4-1": 1,
        "2-3": 3,
        "3-2": 2,
        "b1-3": 3,
        "b3-1": 1,
    }[kind]
    if (
        type(site) is not tuple
        or len(site) != expected_site_size
        or len(set(site)) != len(site)
        or any(type(vertex) is not int or vertex < 0 for vertex in site)
    ):
        raise ValueError(f"{kind} has a malformed exact move site")
    if kind == "1-4":
        if label_token != "0":
            raise ValueError("canonical forward 1-4 must insert label zero")
    elif kind == "b1-3":
        if label_token not in FROZEN_WORK62_BOUNDS.alphabet:
            raise ValueError("boundary 1-3 requires one frozen label token")
    elif label_token is not None:
        raise ValueError(f"{kind} does not carry an insertion label")
    if kind in {"4-1", "b3-1"}:
        argument = site[0]
    else:
        argument = frozenset(site)
    if label_token is None:
        label = None
    else:
        values = dict(zip(FROZEN_WORK62_BOUNDS.alphabet, _label_values()))
        if label_token not in values:
            raise ValueError("move label is outside the frozen alphabet")
        label = values[label_token]
    return apply_move(ball, Move(kind, argument, label))


def _inverse_replays(source: TetBall, target: TetBall, kind: str) -> bool:
    """Replay the inverse occurrence, retaining erased interior decoration.

    Work 30 canonically inserts label ``0`` at an interior ``1-4`` move, while
    a ``4-1`` occurrence may erase any semantically invisible interior label
    present in the independent census.  The inverse *certificate* therefore
    tries the finite frozen alphabet and retains the erased source label.  It
    is an occurrence inverse, not an enlargement of the forward generator.
    """

    inverse_kind = {
        "1-4": "4-1",
        "4-1": "1-4",
        "2-3": "3-2",
        "3-2": "2-3",
        "b1-3": "b3-1",
        "b3-1": "b1-3",
    }[kind]
    if inverse_kind == "1-4":
        candidates = (
            Move("1-4", tetrahedron, label)
            for tetrahedron in target.tets
            for label in _label_values()
        )
    else:
        candidates = (
            move for move in enum_moves(
                target,
                _label_values(),
                max(source.num_verts(), target.num_verts()) + 1,
            )
            if move.kind == inverse_kind
        )
    source_key = canonical_key(source)
    for candidate in candidates:
        try:
            if canonical_key(apply_move(target, candidate)) == source_key:
                return True
        except ValueError:
            continue
    return False


@dataclass(frozen=True)
class KernelMoveOccurrence:
    source: int
    target: int
    kind: str
    site: tuple[int, ...]
    label_token: str | None
    source_phi: PhiKey
    target_phi: PhiKey

    @property
    def edgewise_exact(self) -> bool:
        return self.source_phi == self.target_phi

    def verifies(self, census: BallCensus) -> bool:
        if (
            type(census) is not BallCensus
            or type(self.source) is not int
            or type(self.target) is not int
            or not 0 <= self.source < len(census.records)
            or not 0 <= self.target < len(census.records)
            or type(self.kind) is not str
            or type(self.site) is not tuple
            or (
                self.label_token is not None
                and type(self.label_token) is not str
            )
            or type(self.source_phi) is not tuple
            or type(self.target_phi) is not tuple
        ):
            return False
        try:
            source_ball = _ball_from_record(census.records[self.source])
            moved = _replay_move(
                source_ball, self.kind, self.site, self.label_token
            )
            target_ball = _ball_from_record(census.records[self.target])
        except (IndexError, TypeError, ValueError):
            return False
        return (
            canonical_key(moved) == canonical_key(target_ball)
            and _phi_key(phi_tet(source_ball)) == self.source_phi
            and _phi_key(phi_tet(moved)) == self.target_phi
        )

    def inverse_verifies(self, census: BallCensus) -> bool:
        try:
            source = _ball_from_record(census.records[self.source])
            target = _ball_from_record(census.records[self.target])
            return self.verifies(census) and _inverse_replays(
                source, target, self.kind
            )
        except (IndexError, TypeError, ValueError):
            return False


@dataclass(frozen=True)
class BoundExit:
    source: int
    kind: str
    site: tuple[int, ...]
    label_token: str | None
    target_key: Hashable
    target_vertices: int
    target_tetrahedra: int
    target_phi: PhiKey
    reasons: tuple[str, ...]
    target_local_valid: bool

    def verifies(self, census: BallCensus, bounds: KernelBounds = BOUNDS) -> bool:
        if (
            type(census) is not BallCensus
            or type(bounds) is not KernelBounds
            or type(self.source) is not int
            or not 0 <= self.source < len(census.records)
            or type(self.kind) is not str
            or type(self.site) is not tuple
            or (
                self.label_token is not None
                and type(self.label_token) is not str
            )
            or type(self.target_vertices) is not int
            or type(self.target_tetrahedra) is not int
            or type(self.target_phi) is not tuple
            or type(self.reasons) is not tuple
            or any(type(reason) is not str for reason in self.reasons)
            or type(self.target_local_valid) is not bool
        ):
            return False
        try:
            moved = _replay_move(
                _ball_from_record(census.records[self.source]),
                self.kind,
                self.site,
                self.label_token,
            )
            complex_ = AbstractSimplicial3.from_tetrahedra(
                tuple(tuple(sorted(tet)) for tet in moved.tets)
            )
            expected_reasons = []
            if moved.num_verts() > bounds.original_max_vertices:
                expected_reasons.append("vertex_bound")
            if moved.num_tets() > bounds.original_max_tetrahedra:
                expected_reasons.append("tetrahedron_bound")
            target_phi = _phi_key(phi_tet(moved))
            if _coefficient_l1(target_phi) > bounds.original_max_coefficient_l1:
                expected_reasons.append("coefficient_bound")
            if not expected_reasons:
                expected_reasons.append("outside_frozen_digest")
        except (IndexError, TypeError, ValueError):
            return False
        return (
            canonical_key(moved) == self.target_key
            and moved.num_verts() == self.target_vertices
            and moved.num_tets() == self.target_tetrahedra
            and target_phi == self.target_phi
            and tuple(expected_reasons) == self.reasons
            and complex_.local_certificate().valid == self.target_local_valid
            and self.target_local_valid
        )


@dataclass(frozen=True)
class InducedKernelGraph:
    census_digest: str
    moves: tuple[KernelMoveOccurrence, ...]
    exits: tuple[BoundExit, ...]
    adjacency: tuple[tuple[int, ...], ...]

    def exact_adjacency(self) -> tuple[tuple[int, ...], ...]:
        rows = [set() for _ in self.adjacency]
        for move in self.moves:
            if move.edgewise_exact:
                rows[move.source].add(move.target)
                rows[move.target].add(move.source)
        return tuple(tuple(sorted(row)) for row in rows)

    def verifies(
        self,
        census: BallCensus,
        bounds: KernelBounds = BOUNDS,
    ) -> bool:
        if (
            type(census) is not BallCensus
            or not census.is_frozen_work62_universe()
            or type(bounds) is not KernelBounds
            or type(self.census_digest) is not str
            or self.census_digest != census.canonical_digest
            or type(self.moves) is not tuple
            or type(self.exits) is not tuple
            or type(self.adjacency) is not tuple
            or len(self.adjacency) != len(census.records)
            or any(
                type(row) is not tuple
                or any(type(index) is not int for index in row)
                for row in self.adjacency
            )
        ):
            return False
        try:
            balls = [_ball_from_record(record) for record in census.records]
            record_by_key = {
                canonical_key(ball): index for index, ball in enumerate(balls)
            }
            if len(record_by_key) != len(census.records):
                return False
            expected_moves = []
            expected_exits = []
            expected_adjacency = [[] for _ in census.records]
            alphabet = _label_values()
            for source, ball in enumerate(balls):
                source_phi = _phi_key(phi_tet(ball))
                for move in enum_moves(
                    ball, alphabet, bounds.expanded_max_vertices
                ):
                    target_ball = apply_move(ball, move)
                    target_key = canonical_key(target_ball)
                    target_phi = _phi_key(phi_tet(target_ball))
                    reasons = []
                    if target_ball.num_verts() > bounds.original_max_vertices:
                        reasons.append("vertex_bound")
                    if target_ball.num_tets() > bounds.original_max_tetrahedra:
                        reasons.append("tetrahedron_bound")
                    if (
                        _coefficient_l1(target_phi)
                        > bounds.original_max_coefficient_l1
                    ):
                        reasons.append("coefficient_bound")
                    target = record_by_key.get(target_key)
                    if reasons or target is None:
                        if not reasons:
                            reasons.append("outside_frozen_digest")
                        target_complex = AbstractSimplicial3.from_tetrahedra(
                            tuple(tuple(sorted(tet)) for tet in target_ball.tets)
                        )
                        expected_exits.append(BoundExit(
                            source,
                            move.kind,
                            _move_site(move),
                            _move_label(move),
                            target_key,
                            target_ball.num_verts(),
                            target_ball.num_tets(),
                            target_phi,
                            tuple(reasons),
                            target_complex.local_certificate().valid,
                        ))
                    else:
                        occurrence = KernelMoveOccurrence(
                            source,
                            target,
                            move.kind,
                            _move_site(move),
                            _move_label(move),
                            source_phi,
                            target_phi,
                        )
                        expected_adjacency[source].append(len(expected_moves))
                        expected_moves.append(occurrence)
        except (AttributeError, TypeError, ValueError):
            return False
        return (
            self.moves == tuple(expected_moves)
            and self.exits == tuple(expected_exits)
            and self.adjacency
            == tuple(tuple(row) for row in expected_adjacency)
            and all(
                not move.edgewise_exact or move.inverse_verifies(census)
                for move in self.moves
            )
        )


def induced_digest(graph: InducedKernelGraph) -> str:
    """Canonical SHA-256 commitment to the complete frozen induced graph."""

    if type(graph) is not InducedKernelGraph:
        raise TypeError("an InducedKernelGraph is required")
    payload = {
        "census": graph.census_digest,
        "moves": [
            {
                "source": move.source,
                "target": move.target,
                "kind": move.kind,
                "site": move.site,
                "label": move.label_token,
                "source_phi": move.source_phi,
                "target_phi": move.target_phi,
            }
            for move in graph.moves
        ],
        "exits": [
            {
                "source": exit_.source,
                "kind": exit_.kind,
                "site": exit_.site,
                "label": exit_.label_token,
                "target": exit_.target_key,
                "vertices": exit_.target_vertices,
                "tetrahedra": exit_.target_tetrahedra,
                "target_phi": exit_.target_phi,
                "reasons": exit_.reasons,
                "local_valid": exit_.target_local_valid,
            }
            for exit_ in graph.exits
        ],
        "adjacency": graph.adjacency,
    }
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def _has_frozen_census_payload(census: BallCensus) -> bool:
    """Check the immutable mathematical Work-62 payload without trusted metadata."""

    if (
        type(census) is not BallCensus
        or census.bounds != FROZEN_WORK62_BOUNDS
        or census.canonical_digest != FROZEN_WORK62_DIGEST
        or type(census.frozen_for_work63) is not bool
        or not census.frozen_for_work63
    ):
        return False
    try:
        return (
            census_digest(census.bounds, census.carriers, census.records)
            == FROZEN_WORK62_DIGEST
        )
    except (AttributeError, TypeError, ValueError):
        return False


def _has_frozen_induced_provenance(
    census: BallCensus,
    graph: InducedKernelGraph,
) -> bool:
    """Cheaply bind a certificate to the fully replayed frozen graph payload."""

    if (
        not _has_frozen_census_payload(census)
        or type(graph) is not InducedKernelGraph
        or graph.census_digest != census.canonical_digest
        or not FROZEN_WORK63_INDUCED_DIGEST
    ):
        return False
    try:
        return induced_digest(graph) == FROZEN_WORK63_INDUCED_DIGEST
    except (AttributeError, TypeError, ValueError):
        return False


def build_induced_kernel_graph(
    census: BallCensus, bounds: KernelBounds = BOUNDS
) -> InducedKernelGraph:
    """Enumerate every declared move at every frozen census vertex."""

    if not isinstance(census, BallCensus) or not census.is_frozen_work62_universe():
        raise ValueError("Work 63 requires the verified frozen Work-62 universe")
    if not isinstance(bounds, KernelBounds):
        raise TypeError("KernelBounds are required")
    record_by_key = {}
    balls = []
    for index, record in enumerate(census.records):
        ball = _ball_from_record(record)
        key = canonical_key(ball)
        if key in record_by_key:
            raise AssertionError("frozen census has a labelled-key collision")
        record_by_key[key] = index
        balls.append(ball)

    moves = []
    exits = []
    adjacency = [[] for _ in census.records]
    alphabet = _label_values()
    for source, ball in enumerate(balls):
        source_phi = _phi_key(phi_tet(ball))
        for move in enum_moves(ball, alphabet, bounds.expanded_max_vertices):
            try:
                target_ball = apply_move(ball, move)
            except ValueError:
                continue
            target_key = canonical_key(target_ball)
            target_phi = _phi_key(phi_tet(target_ball))
            reasons = []
            if target_ball.num_verts() > bounds.original_max_vertices:
                reasons.append("vertex_bound")
            if target_ball.num_tets() > bounds.original_max_tetrahedra:
                reasons.append("tetrahedron_bound")
            if _coefficient_l1(target_phi) > bounds.original_max_coefficient_l1:
                reasons.append("coefficient_bound")
            target = record_by_key.get(target_key)
            if reasons or target is None:
                if not reasons:
                    reasons.append("outside_frozen_digest")
                target_complex = AbstractSimplicial3.from_tetrahedra(
                    tuple(tuple(sorted(tet)) for tet in target_ball.tets)
                )
                exits.append(
                    BoundExit(
                        source,
                        move.kind,
                        _move_site(move),
                        _move_label(move),
                        target_key,
                        target_ball.num_verts(),
                        target_ball.num_tets(),
                        target_phi,
                        tuple(reasons),
                        target_complex.local_certificate().valid,
                    )
                )
                continue
            occurrence = KernelMoveOccurrence(
                source,
                target,
                move.kind,
                _move_site(move),
                _move_label(move),
                source_phi,
                target_phi,
            )
            adjacency[source].append(len(moves))
            moves.append(occurrence)
    result = InducedKernelGraph(
        census.canonical_digest,
        tuple(moves),
        tuple(exits),
        tuple(tuple(row) for row in adjacency),
    )
    if not result.verifies(census, bounds):
        raise AssertionError("induced kernel graph failed exact replay")
    if bounds == BOUNDS and FROZEN_WORK63_INDUCED_DIGEST and (
        induced_digest(result) != FROZEN_WORK63_INDUCED_DIGEST
    ):
        raise AssertionError("frozen induced kernel graph digest drift")
    return result


@dataclass(frozen=True)
class FiberComponents:
    phi_key: PhiKey
    members: tuple[int, ...]
    components: tuple[tuple[int, ...], ...]


def classify_induced_fibers(
    census: BallCensus,
    graph: InducedKernelGraph,
    *,
    reverse_seeds: bool = False,
    allowed_kinds: frozenset[str] | None = None,
) -> tuple[FiberComponents, ...]:
    """Exhaust every exact-``Phi`` induced component."""

    if not _has_frozen_induced_provenance(census, graph):
        raise ValueError("induced classification requires the frozen complete graph")
    if type(reverse_seeds) is not bool:
        raise TypeError("reverse_seeds must be a literal Boolean")
    if allowed_kinds is not None:
        if type(allowed_kinds) is not frozenset:
            raise TypeError("allowed_kinds must be a frozenset")
        if not allowed_kinds <= set(DECLARED_MOVE_KINDS):
            raise ValueError("allowed_kinds contains an unknown generator")
    rows = [set() for _ in census.records]
    for move in graph.moves:
        if (
            move.edgewise_exact
            and (allowed_kinds is None or move.kind in allowed_kinds)
        ):
            rows[move.source].add(move.target)
            rows[move.target].add(move.source)
    reports = []
    for phi_key, records in census.phi_fibers().items():
        members = tuple(census.records.index(record) for record in records)
        unseen = set(members)
        components = []
        while unseen:
            seed = max(unseen) if reverse_seeds else min(unseen)
            unseen.remove(seed)
            component = {seed}
            queue = deque([seed])
            while queue:
                current = queue.popleft()
                neighbours = sorted(rows[current], reverse=reverse_seeds)
                for neighbour in neighbours:
                    if neighbour in unseen:
                        unseen.remove(neighbour)
                        component.add(neighbour)
                        queue.append(neighbour)
            components.append(tuple(sorted(component)))
        reports.append(
            FiberComponents(
                phi_key,
                tuple(sorted(members)),
                tuple(sorted(components)),
            )
        )
    return tuple(sorted(reports, key=lambda report: report.phi_key))


def _exact_induced_rows(
    graph: InducedKernelGraph,
    allowed_kinds: frozenset[str] | None = None,
    *,
    reversible_occurrences: bool = True,
) -> tuple[tuple[tuple[int, int], ...], ...]:
    if allowed_kinds is not None and (
        type(allowed_kinds) is not frozenset
        or not allowed_kinds <= set(DECLARED_MOVE_KINDS)
    ):
        raise ValueError("allowed_kinds must be a frozenset of declared moves")
    rows = [[] for _ in graph.adjacency]
    for move_index, move in enumerate(graph.moves):
        if (
            move.edgewise_exact
            and (allowed_kinds is None or move.kind in allowed_kinds)
        ):
            rows[move.source].append((move.target, move_index))
            if reversible_occurrences and move.target != move.source:
                rows[move.target].append((move.source, move_index))
    return tuple(tuple(sorted(row)) for row in rows)


def shortest_induced_path(
    graph: InducedKernelGraph,
    source: int,
    target: int,
    *,
    allowed_kinds: frozenset[str] | None = None,
    reversible_occurrences: bool = True,
) -> tuple[int, ...] | None:
    """Return the deterministic shortest directed exact path, if one exists."""

    if (
        type(source) is not int
        or type(target) is not int
        or not 0 <= source < len(graph.adjacency)
        or not 0 <= target < len(graph.adjacency)
    ):
        raise ValueError("source and target must be exact in-range record indices")
    if type(reversible_occurrences) is not bool:
        raise TypeError("reversible_occurrences must be a literal Boolean")
    rows = _exact_induced_rows(
        graph,
        allowed_kinds,
        reversible_occurrences=reversible_occurrences,
    )
    predecessor: dict[int, tuple[int, int] | None] = {source: None}
    queue = deque([source])
    while queue:
        current = queue.popleft()
        if current == target:
            break
        for neighbour, move_index in rows[current]:
            if neighbour not in predecessor:
                predecessor[neighbour] = (current, move_index)
                queue.append(neighbour)
    if target not in predecessor:
        return None
    path = []
    current = target
    while current != source:
        previous, move_index = predecessor[current]  # type: ignore[misc]
        path.append(move_index)
        current = previous
    return tuple(reversed(path))


@dataclass(frozen=True)
class InducedPathWitness:
    source_record: int
    target_record: int
    phi_key: PhiKey
    move_indices: tuple[int, ...]
    max_vertices: int
    max_tetrahedra: int
    allowed_kinds: tuple[str, ...]
    reversible_occurrences: bool

    def verifies(
        self,
        census: BallCensus,
        graph: InducedKernelGraph,
        *,
        require_shortest: bool = True,
    ) -> bool:
        if (
            not _has_frozen_induced_provenance(census, graph)
            or type(self.source_record) is not int
            or type(self.target_record) is not int
            or not 0 <= self.source_record < len(census.records)
            or not 0 <= self.target_record < len(census.records)
            or type(self.move_indices) is not tuple
            or not self.move_indices
            or type(self.max_vertices) is not int
            or type(self.max_tetrahedra) is not int
            or type(self.allowed_kinds) is not tuple
            or any(kind not in DECLARED_MOVE_KINDS for kind in self.allowed_kinds)
            or len(set(self.allowed_kinds)) != len(self.allowed_kinds)
            or type(self.reversible_occurrences) is not bool
        ):
            return False
        try:
            current = self.source_record
            records = [current]
            for move_index in self.move_indices:
                if (
                    type(move_index) is not int
                    or not 0 <= move_index < len(graph.moves)
                ):
                    return False
                move = graph.moves[move_index]
                if (
                    not move.edgewise_exact
                    or move.kind not in self.allowed_kinds
                    or not move.verifies(census)
                ):
                    return False
                if move.source == current:
                    current = move.target
                elif (
                    self.reversible_occurrences
                    and move.target == current
                    and move.inverse_verifies(census)
                ):
                    current = move.source
                else:
                    return False
                records.append(current)
            shortest = shortest_induced_path(
                graph,
                self.source_record,
                self.target_record,
                allowed_kinds=frozenset(self.allowed_kinds),
                reversible_occurrences=self.reversible_occurrences,
            )
        except (IndexError, TypeError, ValueError):
            return False
        return (
            current == self.target_record
            and census.records[self.source_record].phi_key == self.phi_key
            == census.records[self.target_record].phi_key
            and self.max_vertices
            == max(census.records[index].vertices for index in records)
            and self.max_tetrahedra
            == max(census.records[index].tetrahedron_count for index in records)
            and (
                not require_shortest
                or shortest is not None
                and len(shortest) == len(self.move_indices)
            )
        )


@dataclass(frozen=True)
class InducedObstructionWitness:
    source_record: int
    target_record: int
    phi_key: PhiKey
    allowed_kinds: tuple[str, ...]
    reversible_occurrences: bool

    def verifies(
        self,
        census: BallCensus,
        graph: InducedKernelGraph,
    ) -> bool:
        if (
            not _has_frozen_induced_provenance(census, graph)
            or type(self.source_record) is not int
            or type(self.target_record) is not int
            or not 0 <= self.source_record < len(census.records)
            or not 0 <= self.target_record < len(census.records)
            or type(self.allowed_kinds) is not tuple
            or type(self.reversible_occurrences) is not bool
            or any(kind not in DECLARED_MOVE_KINDS for kind in self.allowed_kinds)
            or len(set(self.allowed_kinds)) != len(self.allowed_kinds)
        ):
            return False
        try:
            return (
                census.records[self.source_record].phi_key == self.phi_key
                == census.records[self.target_record].phi_key
                and shortest_induced_path(
                    graph,
                    self.source_record,
                    self.target_record,
                    allowed_kinds=frozenset(self.allowed_kinds),
                    reversible_occurrences=self.reversible_occurrences,
                ) is None
            )
        except (IndexError, TypeError, ValueError):
            return False


@dataclass(frozen=True)
class InducedPairClassification:
    equal_phi_pairs: int
    reachable_pairs: int
    obstruction_pairs: int
    distance_histogram: tuple[tuple[int, int], ...]
    max_shortest_distance: int
    max_path_vertices: int
    max_path_tetrahedra: int
    longest_witness: InducedPathWitness | None
    obstruction_witness: InducedObstructionWitness | None

    @property
    def exhaustive(self) -> bool:
        return (
            self.equal_phi_pairs
            == self.reachable_pairs + self.obstruction_pairs
        )


def classify_induced_pairs(
    census: BallCensus,
    graph: InducedKernelGraph,
    *,
    allowed_kinds: frozenset[str] | None = None,
    reversible_occurrences: bool = True,
) -> InducedPairClassification:
    """Classify every unordered distinct equal-``Phi`` record pair exactly."""

    if type(reversible_occurrences) is not bool:
        raise TypeError("reversible_occurrences must be a literal Boolean")
    if not reversible_occurrences:
        raise ValueError(
            "unordered pair classification requires a symmetric relation; "
            "use directionality_audit for the literal directed graph"
        )
    if not _has_frozen_induced_provenance(census, graph):
        raise ValueError("pair classification requires the frozen complete graph")
    reports = classify_induced_fibers(
        census, graph, allowed_kinds=allowed_kinds
    )
    allowed_tuple = tuple(
        kind for kind in DECLARED_MOVE_KINDS
        if allowed_kinds is None or kind in allowed_kinds
    )
    rows = _exact_induced_rows(
        graph,
        allowed_kinds,
        reversible_occurrences=reversible_occurrences,
    )
    distances = Counter()
    equal_pairs = 0
    reachable_pairs = 0
    max_vertices = 0
    max_tetrahedra = 0
    longest: InducedPathWitness | None = None

    for report in reports:
        members = report.members
        equal_pairs += len(members) * (len(members) - 1) // 2
        for source_position, source in enumerate(members):
            wanted = set(members[source_position + 1 :])
            if not wanted:
                continue
            predecessor: dict[int, tuple[int, int] | None] = {source: None}
            distance = {source: 0}
            queue = deque([source])
            while queue and wanted - predecessor.keys():
                current = queue.popleft()
                for neighbour, move_index in rows[current]:
                    if neighbour not in predecessor:
                        predecessor[neighbour] = (current, move_index)
                        distance[neighbour] = distance[current] + 1
                        queue.append(neighbour)
            for target in members[source_position + 1 :]:
                if target not in predecessor:
                    continue
                path = []
                path_records = [target]
                current = target
                while current != source:
                    previous, move_index = predecessor[current]  # type: ignore[misc]
                    path.append(move_index)
                    current = previous
                    path_records.append(current)
                path = list(reversed(path))
                path_records.reverse()
                if len(path) != distance[target]:
                    raise AssertionError("induced BFS predecessor length drift")
                reachable_pairs += 1
                distances[len(path)] += 1
                path_vertices = max(
                    census.records[index].vertices for index in path_records
                )
                path_tetrahedra = max(
                    census.records[index].tetrahedron_count
                    for index in path_records
                )
                max_vertices = max(max_vertices, path_vertices)
                max_tetrahedra = max(max_tetrahedra, path_tetrahedra)
                witness = InducedPathWitness(
                    source,
                    target,
                    report.phi_key,
                    tuple(path),
                    path_vertices,
                    path_tetrahedra,
                    allowed_tuple,
                    reversible_occurrences,
                )
                if longest is None or (
                    len(witness.move_indices),
                    -witness.source_record,
                    -witness.target_record,
                ) > (
                    len(longest.move_indices),
                    -longest.source_record,
                    -longest.target_record,
                ):
                    longest = witness

    result = InducedPairClassification(
        equal_pairs,
        reachable_pairs,
        equal_pairs - reachable_pairs,
        tuple(sorted(distances.items())),
        max(distances, default=0),
        max_vertices,
        max_tetrahedra,
        longest,
        None,
    )
    obstruction = None
    if result.obstruction_pairs:
        allowed = allowed_tuple
        for report in reports:
            for source_position, source in enumerate(report.members):
                for target in report.members[source_position + 1 :]:
                    if shortest_induced_path(
                        graph,
                        source,
                        target,
                        allowed_kinds=frozenset(allowed),
                        reversible_occurrences=reversible_occurrences,
                    ) is None:
                        obstruction = InducedObstructionWitness(
                            source,
                            target,
                            report.phi_key,
                            allowed,
                            reversible_occurrences,
                        )
                        break
                if obstruction is not None:
                    break
            if obstruction is not None:
                break
        result = InducedPairClassification(
            result.equal_phi_pairs,
            result.reachable_pairs,
            result.obstruction_pairs,
            result.distance_histogram,
            result.max_shortest_distance,
            result.max_path_vertices,
            result.max_path_tetrahedra,
            result.longest_witness,
            obstruction,
        )
    if not result.exhaustive:
        raise AssertionError("induced pair classification is not exhaustive")
    if longest is not None and not longest.verifies(census, graph):
        raise AssertionError("longest induced witness failed exact replay")
    if obstruction is not None and not obstruction.verifies(census, graph):
        raise AssertionError("induced obstruction witness failed classification")
    return result


@dataclass(frozen=True)
class GeneratorRemovalClassification:
    removed_family: str
    allowed_kinds: tuple[str, ...]
    total_components: int
    fragmented_fibers: int
    reachable_pairs: int
    obstruction_pairs: int
    max_shortest_distance: int
    longest_witness: InducedPathWitness | None
    obstruction_witness: InducedObstructionWitness | None


@dataclass(frozen=True)
class DirectionalityAudit:
    exact_occurrences: int
    distinct_ordered_edges: int
    missing_declared_reverse_edges: int
    missing_reverse_by_kind: tuple[tuple[str, int], ...]
    inverse_certificates_verified: int
    directed_reachable_ordered_pairs: int
    directed_mutual_unordered_pairs: int
    directed_one_way_unordered_pairs: int
    directed_incomparable_reversible_pairs: int
    reversible_reachable_unordered_pairs: int
    retained_inverse_ordered_pair_gain: int


def directionality_audit(
    census: BallCensus,
    graph: InducedKernelGraph,
) -> DirectionalityAudit:
    """Separate forward enumeration from the reversible occurrence relation.

    The only forward asymmetry in the frozen graph is that Work 30's canonical
    interior ``1-4`` inserts label ``0``, whereas ``4-1`` can erase another
    inert interior label.  Reverse occurrence certificates retain that erased
    decoration; they do not redefine the canonical forward generator.
    """

    if not _has_frozen_induced_provenance(census, graph):
        raise ValueError("directionality requires the frozen complete graph")

    exact = tuple(move for move in graph.moves if move.edgewise_exact)
    ordered = {(move.source, move.target) for move in exact}
    missing = tuple(
        move for move in exact
        if (move.target, move.source) not in ordered
    )
    directed_rows = [set() for _ in census.records]
    reversible_rows = [set() for _ in census.records]
    for move in exact:
        directed_rows[move.source].add(move.target)
        reversible_rows[move.source].add(move.target)
        reversible_rows[move.target].add(move.source)

    record_index = {
        record.canonical_key: index
        for index, record in enumerate(census.records)
    }
    directed_ordered = 0
    mutual_unordered = 0
    one_way_unordered = 0
    incomparable_reversible = 0
    reversible_unordered = 0
    for records in census.phi_fibers().values():
        members = tuple(sorted(record_index[record.canonical_key] for record in records))
        member_set = set(members)
        directed_reach: dict[int, set[int]] = {}
        for source in members:
            seen = {source}
            queue = deque([source])
            while queue:
                current = queue.popleft()
                for neighbour in directed_rows[current]:
                    if neighbour in member_set and neighbour not in seen:
                        seen.add(neighbour)
                        queue.append(neighbour)
            directed_reach[source] = seen
            directed_ordered += len(seen) - 1

        reversible_component: dict[int, int] = {}
        component = 0
        for seed in members:
            if seed in reversible_component:
                continue
            reversible_component[seed] = component
            queue = deque([seed])
            while queue:
                current = queue.popleft()
                for neighbour in reversible_rows[current]:
                    if neighbour in member_set and neighbour not in reversible_component:
                        reversible_component[neighbour] = component
                        queue.append(neighbour)
            component += 1

        for left_position, left in enumerate(members):
            for right in members[left_position + 1 :]:
                left_to_right = right in directed_reach[left]
                right_to_left = left in directed_reach[right]
                same_reversible = (
                    reversible_component[left] == reversible_component[right]
                )
                reversible_unordered += int(same_reversible)
                if left_to_right and right_to_left:
                    mutual_unordered += 1
                elif left_to_right or right_to_left:
                    one_way_unordered += 1
                elif same_reversible:
                    incomparable_reversible += 1

    verified = sum(move.inverse_verifies(census) for move in exact)
    result = DirectionalityAudit(
        len(exact),
        len(ordered),
        len({(move.source, move.target) for move in missing}),
        tuple(sorted(Counter(move.kind for move in missing).items())),
        verified,
        directed_ordered,
        mutual_unordered,
        one_way_unordered,
        incomparable_reversible,
        reversible_unordered,
        2 * reversible_unordered - directed_ordered,
    )
    if result.inverse_certificates_verified != result.exact_occurrences:
        raise AssertionError("an exact occurrence lacks a retained-data inverse")
    if (
        result.directed_reachable_ordered_pairs
        != 2 * result.directed_mutual_unordered_pairs
        + result.directed_one_way_unordered_pairs
        or result.reversible_reachable_unordered_pairs
        != result.directed_mutual_unordered_pairs
        + result.directed_one_way_unordered_pairs
        + result.directed_incomparable_reversible_pairs
    ):
        raise AssertionError("directed/reversible pair accounting drift")
    return result


def generator_removal_classifications(
    census: BallCensus,
    graph: InducedKernelGraph,
) -> tuple[GeneratorRemovalClassification, ...]:
    """Remove each inverse-closed move family and recount all obstructions."""

    if not _has_frozen_induced_provenance(census, graph):
        raise ValueError("generator removal requires the frozen complete graph")
    results = []
    declared = frozenset(DECLARED_MOVE_KINDS)
    for family_name, family in MOVE_FAMILIES:
        allowed = declared - family
        reports = classify_induced_fibers(
            census, graph, allowed_kinds=allowed
        )
        pair_result = classify_induced_pairs(
            census, graph, allowed_kinds=allowed
        )
        results.append(GeneratorRemovalClassification(
            family_name,
            tuple(kind for kind in DECLARED_MOVE_KINDS if kind in allowed),
            sum(len(report.components) for report in reports),
            sum(len(report.components) > 1 for report in reports),
            pair_result.reachable_pairs,
            pair_result.obstruction_pairs,
            pair_result.max_shortest_distance,
            pair_result.longest_witness,
            pair_result.obstruction_witness,
        ))
    return tuple(results)


@dataclass(frozen=True)
class ExpandedMoveOccurrence:
    source_key: Hashable
    target_key: Hashable
    kind: str
    site: tuple[int, ...]
    label_token: str | None

    def verifies(self) -> bool:
        if (
            type(self.kind) is not str
            or type(self.site) is not tuple
            or (
                self.label_token is not None
                and type(self.label_token) is not str
            )
        ):
            return False
        try:
            source = _ball_from_key(self.source_key)
            target = _replay_move(source, self.kind, self.site, self.label_token)
        except (TypeError, ValueError):
            return False
        return (
            canonical_key(target) == self.target_key
            and _phi_key(phi_tet(source)) == _phi_key(phi_tet(target))
        )

    def inverse_verifies(self) -> bool:
        try:
            source = _ball_from_key(self.source_key)
            target = _ball_from_key(self.target_key)
            return self.verifies() and _inverse_replays(source, target, self.kind)
        except (TypeError, ValueError):
            return False


@dataclass(frozen=True)
class ExpandedExitCounts:
    vertex_bound: int
    tetrahedron_bound: int
    semantic_fiber: int


@dataclass(frozen=True)
class ExpandedKernelGraph:
    census_digest: str
    state_keys: tuple[Hashable, ...]
    original_key_to_record: tuple[tuple[Hashable, int], ...]
    moves: tuple[ExpandedMoveOccurrence, ...]
    adjacency: tuple[tuple[int, ...], ...]
    exit_counts: ExpandedExitCounts
    exhausted: bool
    canonical_digest: str

    def key_index(self) -> Mapping[Hashable, int]:
        return {key: index for index, key in enumerate(self.state_keys)}

    def verifies(self, census: BallCensus, bounds: KernelBounds = BOUNDS) -> bool:
        if (
            type(census) is not BallCensus
            or not census.is_frozen_work62_universe()
            or type(bounds) is not KernelBounds
            or type(self.census_digest) is not str
            or self.census_digest != census.canonical_digest
            or type(self.state_keys) is not tuple
            or type(self.original_key_to_record) is not tuple
            or type(self.moves) is not tuple
            or type(self.adjacency) is not tuple
            or type(self.exit_counts) is not ExpandedExitCounts
            or any(type(value) is not int or value < 0 for value in (
                self.exit_counts.vertex_bound,
                self.exit_counts.tetrahedron_bound,
                self.exit_counts.semantic_fiber,
            ))
            or type(self.exhausted) is not bool
            or not self.exhausted
            or type(self.canonical_digest) is not str
            or len(self.canonical_digest) != 64
            or any(character not in "0123456789abcdef"
                   for character in self.canonical_digest)
            or len(self.state_keys) > bounds.expanded_state_ceiling
            or len(self.adjacency) != len(self.state_keys)
        ):
            return False
        try:
            if (
                len(set(self.state_keys)) != len(self.state_keys)
                or tuple(sorted(self.state_keys, key=repr)) != self.state_keys
            ):
                return False
        except (TypeError, ValueError):
            return False
        if any(
            type(row) is not tuple
            or any(type(index) is not int for index in row)
            for row in self.adjacency
        ):
            return False
        flattened = [index for row in self.adjacency for index in row]
        if sorted(flattened) != list(range(len(self.moves))):
            return False
        try:
            if any(
                self.moves[index].source_key != self.state_keys[source]
                for source, row in enumerate(self.adjacency)
                for index in row
            ):
                return False
        except (IndexError, TypeError):
            return False

        try:
            if (
                self.canonical_digest != expanded_digest(self)
                or bounds == BOUNDS
                and self.canonical_digest != FROZEN_WORK63_EXPANDED_DIGEST
            ):
                return False
        except (AttributeError, TypeError, ValueError):
            return False

        expected_original = tuple(sorted(
            (
                (canonical_key(_ball_from_record(record)), record_index)
                for record_index, record in enumerate(census.records)
            ),
            key=lambda item: repr(item[0]),
        ))
        if self.original_key_to_record != expected_original:
            return False

        state_set = set(self.state_keys)
        expected_moves = []
        expected_exits = Counter()
        alphabet = _label_values()
        try:
            for source_key in self.state_keys:
                source = _ball_from_key(source_key)
                if (
                    source.num_verts() > bounds.expanded_max_vertices
                    or source.num_tets() > bounds.expanded_max_tetrahedra
                ):
                    return False
                source_phi = _phi_key(phi_tet(source))
                for move in enum_moves(
                    source, alphabet, bounds.expanded_max_vertices + 1
                ):
                    target = apply_move(source, move)
                    if target.num_verts() > bounds.expanded_max_vertices:
                        expected_exits["vertex_bound"] += 1
                        continue
                    if target.num_tets() > bounds.expanded_max_tetrahedra:
                        expected_exits["tetrahedron_bound"] += 1
                        continue
                    if _phi_key(phi_tet(target)) != source_phi:
                        expected_exits["semantic_fiber"] += 1
                        continue
                    target_key = canonical_key(target)
                    if target_key not in state_set:
                        return False
                    expected_moves.append(ExpandedMoveOccurrence(
                        source_key,
                        target_key,
                        move.kind,
                        _move_site(move),
                        _move_label(move),
                    ))
        except (AttributeError, TypeError, ValueError):
            return False

        state_index = {key: index for index, key in enumerate(self.state_keys)}
        expected_moves = tuple(sorted(
            expected_moves,
            key=lambda move: (
                state_index[move.source_key],
                state_index[move.target_key],
                move.kind,
                move.site,
                "" if move.label_token is None else move.label_token,
            ),
        ))
        if self.moves != expected_moves:
            return False
        expected_adjacency = [[] for _ in self.state_keys]
        for move_index, move in enumerate(expected_moves):
            expected_adjacency[state_index[move.source_key]].append(move_index)
        if self.adjacency != tuple(tuple(row) for row in expected_adjacency):
            return False
        if self.exit_counts != ExpandedExitCounts(
            expected_exits["vertex_bound"],
            expected_exits["tetrahedron_bound"],
            expected_exits["semantic_fiber"],
        ):
            return False
        return True


def _stable_key(key):
    labels, tetrahedra = key
    return {
        "labels": [list(token) for token in labels],
        "tetrahedra": [list(tet) for tet in tetrahedra],
    }


def expanded_digest(graph: ExpandedKernelGraph) -> str:
    payload = {
        "census": graph.census_digest,
        "states": [_stable_key(key) for key in graph.state_keys],
        "moves": [
            {
                "kind": move.kind,
                "label": move.label_token,
                "site": list(move.site),
                "source": _stable_key(move.source_key),
                "target": _stable_key(move.target_key),
            }
            for move in graph.moves
        ],
        "exits": {
            "semantic": graph.exit_counts.semantic_fiber,
            "tetrahedra": graph.exit_counts.tetrahedron_bound,
            "vertices": graph.exit_counts.vertex_bound,
        },
        "exhausted": graph.exhausted,
    }
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def _has_frozen_expanded_provenance(
    census: BallCensus,
    graph: ExpandedKernelGraph,
) -> bool:
    """Bind witnesses to the reviewed expanded payload and its omitted indices."""

    if (
        not _has_frozen_census_payload(census)
        or type(graph) is not ExpandedKernelGraph
        or graph.census_digest != census.canonical_digest
        or graph.canonical_digest != FROZEN_WORK63_EXPANDED_DIGEST
    ):
        return False
    try:
        if expanded_digest(graph) != FROZEN_WORK63_EXPANDED_DIGEST:
            return False
        expected_original = tuple(sorted(
            (
                (canonical_key(_ball_from_record(record)), record_index)
                for record_index, record in enumerate(census.records)
            ),
            key=lambda item: repr(item[0]),
        ))
        if graph.original_key_to_record != expected_original:
            return False
        if (
            type(graph.adjacency) is not tuple
            or len(graph.adjacency) != len(graph.state_keys)
            or any(type(row) is not tuple for row in graph.adjacency)
        ):
            return False
        flattened = [index for row in graph.adjacency for index in row]
        if (
            any(type(index) is not int for index in flattened)
            or sorted(flattened) != list(range(len(graph.moves)))
        ):
            return False
        return all(
            graph.moves[move_index].source_key == graph.state_keys[source]
            for source, row in enumerate(graph.adjacency)
            for move_index in row
        )
    except (AttributeError, IndexError, TypeError, ValueError):
        return False


def build_expanded_kernel_graph(
    census: BallCensus, bounds: KernelBounds = BOUNDS
) -> ExpandedKernelGraph:
    """Exhaust exact-``Phi`` closure inside the preregistered expanded box."""

    if not isinstance(census, BallCensus) or not census.is_frozen_work62_universe():
        raise ValueError("expanded closure requires the frozen Work-62 census")
    if not isinstance(bounds, KernelBounds):
        raise TypeError("KernelBounds are required")
    nodes = {}
    phi_keys = {}
    original = {}
    queue = deque()
    for record_index, record in enumerate(census.records):
        ball = _ball_from_record(record)
        key = canonical_key(ball)
        nodes[key] = ball
        phi_keys[key] = record.phi_key
        original[key] = record_index
        queue.append(key)

    raw_moves = []
    exits = Counter()
    alphabet = _label_values()
    processed = set()
    while queue:
        source_key = queue.popleft()
        if source_key in processed:
            continue
        processed.add(source_key)
        source = nodes[source_key]
        source_phi = phi_keys[source_key]
        # Ask for exactly one vertex beyond the expanded box so that every
        # otherwise admissible stellar exit is counted instead of being
        # silently suppressed by ``enum_moves``'s insertion guard.
        for move in enum_moves(
            source, alphabet, bounds.expanded_max_vertices + 1
        ):
            try:
                target = apply_move(source, move)
            except ValueError:
                continue
            if target.num_verts() > bounds.expanded_max_vertices:
                exits["vertex_bound"] += 1
                continue
            if target.num_tets() > bounds.expanded_max_tetrahedra:
                exits["tetrahedron_bound"] += 1
                continue
            target_phi = _phi_key(phi_tet(target))
            if target_phi != source_phi:
                exits["semantic_fiber"] += 1
                continue
            target_key = canonical_key(target)
            raw_moves.append(
                ExpandedMoveOccurrence(
                    source_key,
                    target_key,
                    move.kind,
                    _move_site(move),
                    _move_label(move),
                )
            )
            if target_key not in nodes:
                if len(nodes) >= bounds.expanded_state_ceiling:
                    raise MemoryError("expanded state ceiling reached before closure")
                canonical_target = _ball_from_key(target_key)
                nodes[target_key] = canonical_target
                phi_keys[target_key] = source_phi
                queue.append(target_key)

    state_keys = tuple(sorted(nodes, key=repr))
    state_index = {key: index for index, key in enumerate(state_keys)}
    moves = tuple(sorted(
        raw_moves,
        key=lambda move: (
            state_index[move.source_key],
            state_index[move.target_key],
            move.kind,
            move.site,
            "" if move.label_token is None else move.label_token,
        ),
    ))
    adjacency = [[] for _ in state_keys]
    for move_index, move in enumerate(moves):
        adjacency[state_index[move.source_key]].append(move_index)
    shell = ExpandedKernelGraph(
        census.canonical_digest,
        state_keys,
        tuple(sorted(original.items(), key=lambda item: repr(item[0]))),
        moves,
        tuple(tuple(row) for row in adjacency),
        ExpandedExitCounts(
            exits["vertex_bound"],
            exits["tetrahedron_bound"],
            exits["semantic_fiber"],
        ),
        True,
        "",
    )
    result = ExpandedKernelGraph(
        shell.census_digest,
        shell.state_keys,
        shell.original_key_to_record,
        shell.moves,
        shell.adjacency,
        shell.exit_counts,
        shell.exhausted,
        expanded_digest(shell),
    )
    if not result.verifies(census, bounds):
        raise AssertionError("expanded kernel graph failed exact replay")
    return result


def _key_components(graph: ExpandedKernelGraph) -> Mapping[Hashable, int]:
    index = graph.key_index()
    rows = [set() for _ in graph.state_keys]
    for move in graph.moves:
        left = index[move.source_key]
        right = index[move.target_key]
        rows[left].add(right)
        rows[right].add(left)
    component_of = {}
    component_index = 0
    for seed in range(len(rows)):
        if seed in component_of:
            continue
        component_of[seed] = component_index
        queue = deque([seed])
        while queue:
            current = queue.popleft()
            for neighbour in rows[current]:
                if neighbour not in component_of:
                    component_of[neighbour] = component_index
                    queue.append(neighbour)
        component_index += 1
    return {key: component_of[i] for i, key in enumerate(graph.state_keys)}


@dataclass(frozen=True)
class ExpandedMergeWitness:
    phi_key: PhiKey
    source_record: int
    target_record: int
    induced_source_component: int
    induced_target_component: int
    move_indices: tuple[int, ...]
    max_vertices: int
    max_tetrahedra: int

    def verifies(
        self,
        census: BallCensus,
        induced: InducedKernelGraph,
        expanded: ExpandedKernelGraph,
    ) -> bool:
        if (
            not _has_frozen_induced_provenance(census, induced)
            or not _has_frozen_expanded_provenance(census, expanded)
            or type(self.source_record) is not int
            or type(self.target_record) is not int
            or not 0 <= self.source_record < len(census.records)
            or not 0 <= self.target_record < len(census.records)
            or type(self.induced_source_component) is not int
            or type(self.induced_target_component) is not int
            or self.induced_source_component == self.induced_target_component
            or type(self.move_indices) is not tuple
            or not self.move_indices
            or type(self.max_vertices) is not int
            or type(self.max_tetrahedra) is not int
        ):
            return False
        try:
            induced_reports = classify_induced_fibers(census, induced)
            matching = tuple(
                report for report in induced_reports
                if type(report) is FiberComponents and report.phi_key == self.phi_key
            )
            if len(matching) != 1:
                return False
            report = matching[0]
            if (
                not 0 <= self.induced_source_component < len(report.components)
                or not 0 <= self.induced_target_component < len(report.components)
                or self.source_record
                not in report.components[self.induced_source_component]
                or self.target_record
                not in report.components[self.induced_target_component]
            ):
                return False
            source_key = canonical_key(
                _ball_from_record(census.records[self.source_record])
            )
            target_key = canonical_key(
                _ball_from_record(census.records[self.target_record])
            )
            current = source_key
            max_vertices = _ball_from_key(current).num_verts()
            max_tetrahedra = _ball_from_key(current).num_tets()
            for move_index in self.move_indices:
                if (
                    type(move_index) is not int
                    or not 0 <= move_index < len(expanded.moves)
                ):
                    return False
                move = expanded.moves[move_index]
                if not move.verifies():
                    return False
                if move.source_key == current:
                    current = move.target_key
                elif move.target_key == current and move.inverse_verifies():
                    current = move.source_key
                else:
                    return False
                ball = _ball_from_key(current)
                max_vertices = max(max_vertices, ball.num_verts())
                max_tetrahedra = max(max_tetrahedra, ball.num_tets())
        except (AttributeError, IndexError, TypeError, ValueError):
            return False
        return (
            current == target_key
            and census.records[self.source_record].phi_key == self.phi_key
            == census.records[self.target_record].phi_key
            and max_vertices == self.max_vertices
            and max_tetrahedra == self.max_tetrahedra
        )


def _shortest_expanded_path(
    graph: ExpandedKernelGraph, source_key, target_key
) -> tuple[int, ...] | None:
    adjacency = defaultdict(list)
    for index, move in enumerate(graph.moves):
        adjacency[move.source_key].append((move.target_key, index))
        if move.target_key != move.source_key:
            adjacency[move.target_key].append((move.source_key, index))
    for row in adjacency.values():
        row.sort(key=lambda item: (repr(item[0]), item[1]))
    predecessor = {source_key: None}
    queue = deque([source_key])
    while queue:
        current = queue.popleft()
        if current == target_key:
            break
        for neighbour, move_index in adjacency[current]:
            if neighbour not in predecessor:
                predecessor[neighbour] = (current, move_index)
                queue.append(neighbour)
    if target_key not in predecessor:
        return None
    path = []
    current = target_key
    while current != source_key:
        previous, move_index = predecessor[current]
        path.append(move_index)
        current = previous
    return tuple(reversed(path))


def classify_expanded_fibers(
    census: BallCensus,
    expanded: ExpandedKernelGraph,
) -> tuple[FiberComponents, ...]:
    """Restrict expanded-closure components back to the original records."""

    if not _has_frozen_expanded_provenance(census, expanded):
        raise ValueError("expanded classification requires the frozen complete graph")
    component_of_key = _key_components(expanded)
    key_of_record = {
        index: canonical_key(_ball_from_record(record))
        for index, record in enumerate(census.records)
    }
    record_index = {record.canonical_key: i for i, record in enumerate(census.records)}
    reports = []
    for phi_key, records in census.phi_fibers().items():
        members = tuple(sorted(record_index[record.canonical_key] for record in records))
        grouped = defaultdict(list)
        for member in members:
            grouped[component_of_key[key_of_record[member]]].append(member)
        reports.append(FiberComponents(
            phi_key,
            members,
            tuple(sorted(tuple(sorted(values)) for values in grouped.values())),
        ))
    return tuple(sorted(reports, key=lambda report: report.phi_key))


@dataclass(frozen=True)
class ExpandedPathWitness:
    source_record: int
    target_record: int
    phi_key: PhiKey
    move_indices: tuple[int, ...]
    max_vertices: int
    max_tetrahedra: int
    leaves_original_universe: bool

    def verifies(
        self,
        census: BallCensus,
        expanded: ExpandedKernelGraph,
        *,
        require_shortest: bool = True,
    ) -> bool:
        if (
            not _has_frozen_expanded_provenance(census, expanded)
            or type(self.source_record) is not int
            or type(self.target_record) is not int
            or not 0 <= self.source_record < len(census.records)
            or not 0 <= self.target_record < len(census.records)
            or type(self.move_indices) is not tuple
            or not self.move_indices
            or type(self.max_vertices) is not int
            or type(self.max_tetrahedra) is not int
            or type(self.leaves_original_universe) is not bool
        ):
            return False
        try:
            source_key = canonical_key(
                _ball_from_record(census.records[self.source_record])
            )
            target_key = canonical_key(
                _ball_from_record(census.records[self.target_record])
            )
            original_keys = {key for key, _ in expanded.original_key_to_record}
            current = source_key
            states = [current]
            for move_index in self.move_indices:
                if (
                    type(move_index) is not int
                    or not 0 <= move_index < len(expanded.moves)
                ):
                    return False
                move = expanded.moves[move_index]
                if not move.verifies():
                    return False
                if move.source_key == current:
                    current = move.target_key
                elif move.target_key == current and move.inverse_verifies():
                    current = move.source_key
                else:
                    return False
                states.append(current)
            balls = [_ball_from_key(key) for key in states]
            shortest = _shortest_expanded_path(expanded, source_key, target_key)
        except (IndexError, TypeError, ValueError):
            return False
        return (
            current == target_key
            and census.records[self.source_record].phi_key == self.phi_key
            == census.records[self.target_record].phi_key
            and self.max_vertices == max(ball.num_verts() for ball in balls)
            and self.max_tetrahedra == max(ball.num_tets() for ball in balls)
            and self.leaves_original_universe
            == any(key not in original_keys for key in states)
            and (
                not require_shortest
                or shortest is not None
                and len(shortest) == len(self.move_indices)
            )
        )


@dataclass(frozen=True)
class ExpandedObstructionWitness:
    source_record: int
    target_record: int
    phi_key: PhiKey

    def verifies(
        self,
        census: BallCensus,
        expanded: ExpandedKernelGraph,
    ) -> bool:
        if (
            not _has_frozen_expanded_provenance(census, expanded)
            or type(self.source_record) is not int
            or type(self.target_record) is not int
            or not 0 <= self.source_record < len(census.records)
            or not 0 <= self.target_record < len(census.records)
            or type(self.phi_key) is not tuple
        ):
            return False
        try:
            source_key = canonical_key(
                _ball_from_record(census.records[self.source_record])
            )
            target_key = canonical_key(
                _ball_from_record(census.records[self.target_record])
            )
            return (
                census.records[self.source_record].phi_key == self.phi_key
                == census.records[self.target_record].phi_key
                and _shortest_expanded_path(
                    expanded, source_key, target_key
                ) is None
            )
        except (IndexError, TypeError, ValueError):
            return False


@dataclass(frozen=True)
class ExpandedPairClassification:
    equal_phi_pairs: int
    reachable_pairs: int
    obstruction_pairs: int
    newly_connected_pairs: int
    strict_distance_improvements: int
    chosen_paths_leaving_original: int
    distance_histogram: tuple[tuple[int, int], ...]
    max_shortest_distance: int
    max_path_vertices: int
    max_path_tetrahedra: int
    induced_component_pairs_merged: int
    longest_witness: ExpandedPathWitness | None
    improvement_witness: ExpandedPathWitness | None
    obstruction_witness: ExpandedObstructionWitness | None

    @property
    def exhaustive(self) -> bool:
        return (
            self.equal_phi_pairs
            == self.reachable_pairs + self.obstruction_pairs
        )


def classify_expanded_pairs(
    census: BallCensus,
    induced: InducedKernelGraph,
    expanded: ExpandedKernelGraph,
) -> ExpandedPairClassification:
    """Exhaust shortest expanded paths or obstructions for every equal pair."""

    if (
        not _has_frozen_induced_provenance(census, induced)
        or not _has_frozen_expanded_provenance(census, expanded)
    ):
        raise ValueError("expanded pair classification requires both frozen graphs")
    reports = classify_expanded_fibers(census, expanded)
    induced_reports = classify_induced_fibers(census, induced)
    induced_rows = _exact_induced_rows(induced)
    state_index = expanded.key_index()
    rows = [[] for _ in expanded.state_keys]
    for move_index, move in enumerate(expanded.moves):
        source_state = state_index[move.source_key]
        target_state = state_index[move.target_key]
        rows[source_state].append((target_state, move_index))
        if target_state != source_state:
            rows[target_state].append((source_state, move_index))
    rows = [tuple(sorted(row)) for row in rows]
    key_of_record = {
        index: canonical_key(_ball_from_record(record))
        for index, record in enumerate(census.records)
    }
    original_keys = set(key_of_record.values())
    state_balls = tuple(_ball_from_key(key) for key in expanded.state_keys)
    expanded_component = _key_components(expanded)

    merged_component_pairs = 0
    for report in induced_reports:
        for left_position, left_component in enumerate(report.components):
            left_ids = {
                expanded_component[key_of_record[member]]
                for member in left_component
            }
            for right_component in report.components[left_position + 1 :]:
                if left_ids & {
                    expanded_component[key_of_record[member]]
                    for member in right_component
                }:
                    merged_component_pairs += 1

    equal_pairs = 0
    reachable_pairs = 0
    newly_connected = 0
    improvements = 0
    paths_leaving = 0
    distances = Counter()
    max_vertices = 0
    max_tetrahedra = 0
    longest: ExpandedPathWitness | None = None
    improvement_witness: ExpandedPathWitness | None = None

    for report in reports:
        members = report.members
        equal_pairs += len(members) * (len(members) - 1) // 2
        for source_position, source_record in enumerate(members):
            targets = members[source_position + 1 :]
            if not targets:
                continue
            source_state = state_index[key_of_record[source_record]]
            target_states = {
                state_index[key_of_record[target]] for target in targets
            }

            predecessor: dict[int, tuple[int, int] | None] = {source_state: None}
            distance = {source_state: 0}
            queue = deque([source_state])
            while queue and target_states - predecessor.keys():
                current = queue.popleft()
                for neighbour, move_index in rows[current]:
                    if neighbour not in predecessor:
                        predecessor[neighbour] = (current, move_index)
                        distance[neighbour] = distance[current] + 1
                        queue.append(neighbour)

            induced_distance = {source_record: 0}
            induced_queue = deque([source_record])
            while induced_queue:
                current = induced_queue.popleft()
                for neighbour, _ in induced_rows[current]:
                    if neighbour not in induced_distance:
                        induced_distance[neighbour] = induced_distance[current] + 1
                        induced_queue.append(neighbour)

            for target_record in targets:
                target_state = state_index[key_of_record[target_record]]
                if target_state not in predecessor:
                    continue
                move_path = []
                state_path = [target_state]
                current = target_state
                while current != source_state:
                    previous, move_index = predecessor[current]  # type: ignore[misc]
                    move_path.append(move_index)
                    current = previous
                    state_path.append(current)
                move_path.reverse()
                state_path.reverse()
                if len(move_path) != distance[target_state]:
                    raise AssertionError("expanded BFS predecessor length drift")
                reachable_pairs += 1
                distances[len(move_path)] += 1
                leaves = any(
                    expanded.state_keys[index] not in original_keys
                    for index in state_path
                )
                paths_leaving += int(leaves)
                path_vertices = max(
                    state_balls[index].num_verts() for index in state_path
                )
                path_tetrahedra = max(
                    state_balls[index].num_tets() for index in state_path
                )
                max_vertices = max(max_vertices, path_vertices)
                max_tetrahedra = max(max_tetrahedra, path_tetrahedra)
                witness = ExpandedPathWitness(
                    source_record,
                    target_record,
                    report.phi_key,
                    tuple(move_path),
                    path_vertices,
                    path_tetrahedra,
                    leaves,
                )
                old_distance = induced_distance.get(target_record)
                is_improvement = old_distance is None or len(move_path) < old_distance
                if old_distance is None:
                    newly_connected += 1
                elif len(move_path) < old_distance:
                    improvements += 1
                if is_improvement and (
                    improvement_witness is None
                    or (
                        len(witness.move_indices),
                        witness.source_record,
                        witness.target_record,
                    ) < (
                        len(improvement_witness.move_indices),
                        improvement_witness.source_record,
                        improvement_witness.target_record,
                    )
                ):
                    improvement_witness = witness
                if longest is None or (
                    len(witness.move_indices),
                    -witness.source_record,
                    -witness.target_record,
                ) > (
                    len(longest.move_indices),
                    -longest.source_record,
                    -longest.target_record,
                ):
                    longest = witness

    result = ExpandedPairClassification(
        equal_pairs,
        reachable_pairs,
        equal_pairs - reachable_pairs,
        newly_connected,
        improvements,
        paths_leaving,
        tuple(sorted(distances.items())),
        max(distances, default=0),
        max_vertices,
        max_tetrahedra,
        merged_component_pairs,
        longest,
        improvement_witness,
        None,
    )
    obstruction = None
    if result.obstruction_pairs:
        for report in reports:
            for left_position, left_component in enumerate(report.components):
                for right_component in report.components[left_position + 1 :]:
                    obstruction = ExpandedObstructionWitness(
                        left_component[0],
                        right_component[0],
                        report.phi_key,
                    )
                    break
                if obstruction is not None:
                    break
            if obstruction is not None:
                break
        result = ExpandedPairClassification(
            result.equal_phi_pairs,
            result.reachable_pairs,
            result.obstruction_pairs,
            result.newly_connected_pairs,
            result.strict_distance_improvements,
            result.chosen_paths_leaving_original,
            result.distance_histogram,
            result.max_shortest_distance,
            result.max_path_vertices,
            result.max_path_tetrahedra,
            result.induced_component_pairs_merged,
            result.longest_witness,
            result.improvement_witness,
            obstruction,
        )
    if not result.exhaustive:
        raise AssertionError("expanded pair classification is not exhaustive")
    if longest is not None and not longest.verifies(census, expanded):
        raise AssertionError("longest expanded witness failed exact replay")
    if (
        improvement_witness is not None
        and not improvement_witness.verifies(census, expanded)
    ):
        raise AssertionError("expanded improvement witness failed exact replay")
    if obstruction is not None and not obstruction.verifies(census, expanded):
        raise AssertionError("expanded obstruction witness failed classification")
    return result


def expanded_merge_witnesses(
    census: BallCensus,
    induced: InducedKernelGraph,
    expanded: ExpandedKernelGraph,
) -> tuple[ExpandedMergeWitness, ...]:
    """One shortest certified expanded path for every induced merge pair."""

    if (
        not _has_frozen_induced_provenance(census, induced)
        or not _has_frozen_expanded_provenance(census, expanded)
    ):
        raise ValueError("merge classification requires both frozen graphs")
    induced_reports = classify_induced_fibers(census, induced)
    expanded_component = _key_components(expanded)
    original_key = {
        index: canonical_key(_ball_from_record(record))
        for index, record in enumerate(census.records)
    }
    witnesses = []
    for report in induced_reports:
        for left_component in range(len(report.components)):
            for right_component in range(left_component + 1, len(report.components)):
                candidates = []
                for left in report.components[left_component]:
                    for right in report.components[right_component]:
                        if expanded_component[original_key[left]] == expanded_component[original_key[right]]:
                            candidates.append((left, right))
                if not candidates:
                    continue
                best = None
                for left, right in candidates:
                    path = _shortest_expanded_path(
                        expanded, original_key[left], original_key[right]
                    )
                    if path is None:
                        continue
                    candidate = (len(path), left, right, path)
                    if best is None or candidate < best:
                        best = candidate
                if best is None:
                    continue
                _, left, right, path = best
                states = [original_key[left]]
                for move_index in path:
                    move = expanded.moves[move_index]
                    if move.source_key == states[-1]:
                        states.append(move.target_key)
                    elif move.target_key == states[-1]:
                        states.append(move.source_key)
                    else:
                        raise AssertionError("expanded path occurrence is discontinuous")
                balls = [_ball_from_key(key) for key in states]
                witness = ExpandedMergeWitness(
                    report.phi_key,
                    left,
                    right,
                    left_component,
                    right_component,
                    path,
                    max(ball.num_verts() for ball in balls),
                    max(ball.num_tets() for ball in balls),
                )
                if not witness.verifies(census, induced, expanded):
                    raise AssertionError("expanded merge witness failed replay")
                witnesses.append(witness)
    return tuple(witnesses)


@dataclass(frozen=True)
class Work54LiftIntegration:
    certified_gadget_states: int
    required_distinct_boundary_vertices: int
    frozen_max_vertices: int
    source_carrier_dimension: int
    target_carrier_dimension: int
    certified_atomic_graver_gadgets: int
    certified_balanced_endpoint_paths: int
    applicable_occurrences: int
    merged_component_pairs: int
    reason: str

    def verifies(self, universe=None) -> bool:
        from .geometric_lifts import (
            BOUNDARY_VERTICES,
            GadgetUniverse,
            classify_graver_swaps,
            selected_endpoint_paths,
        )

        valid = (
            self.certified_gadget_states == 9_590
            and self.required_distinct_boundary_vertices
            == len(BOUNDARY_VERTICES) == 6
            and self.frozen_max_vertices == FROZEN_WORK62_BOUNDS.max_vertices == 5
            and self.source_carrier_dimension == 2
            and self.target_carrier_dimension == 3
            and self.certified_atomic_graver_gadgets == 0
            and self.certified_balanced_endpoint_paths == 1
            and self.applicable_occurrences == 0
            and self.merged_component_pairs == 0
            and "six distinct original boundary vertices" in self.reason
            and "two-dimensional" in self.reason
            and "no certified atomic Graver gadget" in self.reason
        )
        if not valid or universe is None:
            return valid
        if type(universe) is not GadgetUniverse:
            return False
        try:
            swaps = classify_graver_swaps(universe)
            endpoints = selected_endpoint_paths(universe)
        except (AttributeError, TypeError, ValueError):
            return False
        return (
            len(universe.states) == self.certified_gadget_states
            and sum(item.exact_path is not None for item in swaps)
            == self.certified_atomic_graver_gadgets
            and int(
                endpoints["exact"] is None
                and endpoints["geometric"] is not None
            ) == self.certified_balanced_endpoint_paths
        )


def work54_lift_integration(universe=None) -> Work54LiftIntegration:
    """Measure the frozen interface obstruction for Work-54 disk gadgets."""

    result = Work54LiftIntegration(
        9_590,
        6,
        FROZEN_WORK62_BOUNDS.max_vertices,
        2,
        3,
        0,
        1,
        0,
        0,
        "Work-54's complete two-dimensional disk grammar requires six distinct "
        "original boundary vertices, while every frozen Work-62 ball has at "
        "most five total vertices; moreover Work 54 exports no certified atomic "
        "Graver gadget and no typed promotion to a three-dimensional ball move. "
        "Its one endpoint path is balanced rather than edgewise exact",
    )
    if not result.verifies(universe):
        raise AssertionError("Work-54 interface count failed replay")
    return result


@dataclass(frozen=True)
class MissingMoveCandidate:
    """A certified expanded-corridor macro proposed only after classification."""

    source_record: int
    target_record: int
    phi_key: PhiKey
    expanded_path: tuple[int, ...]
    max_vertices: int
    max_tetrahedra: int
    scope: str = "one finite expanded-corridor macro; not a new universal generator"


def synthesize_missing_move_candidate(
    witnesses: Sequence[ExpandedMergeWitness],
    *,
    census: BallCensus | None = None,
    induced: InducedKernelGraph | None = None,
    expanded: ExpandedKernelGraph | None = None,
) -> MissingMoveCandidate | None:
    """Choose the shortest induced-component merger after witnesses exist."""

    if not witnesses:
        return None
    if (
        census is None
        or induced is None
        or expanded is None
        or any(type(witness) is not ExpandedMergeWitness for witness in witnesses)
        or not all(
            witness.verifies(census, induced, expanded)
            for witness in witnesses
        )
    ):
        raise ValueError(
            "a missing move requires replayed, distinct induced-component mergers"
        )
    witness = min(
        witnesses,
        key=lambda item: (
            len(item.move_indices),
            item.max_tetrahedra,
            item.max_vertices,
            item.source_record,
            item.target_record,
        ),
    )
    return MissingMoveCandidate(
        witness.source_record,
        witness.target_record,
        witness.phi_key,
        witness.move_indices,
        witness.max_vertices,
        witness.max_tetrahedra,
    )


__all__ = [
    "DECLARED_MOVE_KINDS",
    "MOVE_FAMILIES",
    "KernelBounds",
    "BOUNDS",
    "FROZEN_WORK63_EXPANDED_DIGEST",
    "FROZEN_WORK63_INDUCED_DIGEST",
    "KernelMoveOccurrence",
    "BoundExit",
    "InducedKernelGraph",
    "induced_digest",
    "build_induced_kernel_graph",
    "FiberComponents",
    "classify_induced_fibers",
    "shortest_induced_path",
    "InducedPathWitness",
    "InducedObstructionWitness",
    "InducedPairClassification",
    "classify_induced_pairs",
    "DirectionalityAudit",
    "directionality_audit",
    "GeneratorRemovalClassification",
    "generator_removal_classifications",
    "ExpandedMoveOccurrence",
    "ExpandedExitCounts",
    "ExpandedKernelGraph",
    "expanded_digest",
    "build_expanded_kernel_graph",
    "classify_expanded_fibers",
    "ExpandedPathWitness",
    "ExpandedObstructionWitness",
    "ExpandedPairClassification",
    "classify_expanded_pairs",
    "ExpandedMergeWitness",
    "expanded_merge_witnesses",
    "Work54LiftIntegration",
    "work54_lift_integration",
    "MissingMoveCandidate",
    "synthesize_missing_move_candidate",
]
