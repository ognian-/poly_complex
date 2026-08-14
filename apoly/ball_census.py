"""Independent finite abstract-simplicial ball census (Audit-3 Work 62).

Unlike :mod:`apoly.completeness`, this module does not start from a seed and
follow moves.  It enumerates every pure tetrahedral facet subset inside fixed
numerical bounds, quotients by all vertex permutations, applies Work 46's
local gate and Work 61's total ``B3`` recognizer, and only then enumerates all
label assignments modulo label-preserving combinatorial isomorphism.

The frozen first cut is intentionally small enough for independent recounts:
at most five used vertices and four tetrahedra, label alphabet
``{-1,0,1,a,b}``, and signed-signature coefficient ``l1`` at most six.  This is
a complete finite census, not a global enumeration or connectivity theorem.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
import hashlib
import itertools
import json
import math
import tracemalloc
from typing import Iterable, Mapping, Sequence

import sympy as sp

from .core import make_vars, phi as phi_from_signature, signature
from .global_recognition import recognize_b3
from .pachner import TetBall, boundary_triangles, phi_tet
from .recognition import AbstractSimplicial3, simplicial_to_regina


ALLOWED_LABEL_TOKENS = ("-1", "0", "1", "a", "b")


@dataclass(frozen=True)
class CensusBounds:
    """All preregistered numerical and resource bounds for one census."""

    alphabet: tuple[str, ...]
    max_vertices: int
    max_tetrahedra: int
    max_coefficient_l1: int
    memory_ceiling_bytes: int
    max_raw_carrier_candidates: int
    max_raw_label_assignments: int

    def __post_init__(self) -> None:
        if (
            type(self.alphabet) is not tuple
            or not self.alphabet
            or len(set(self.alphabet)) != len(self.alphabet)
            or any(type(token) is not str or token not in ALLOWED_LABEL_TOKENS
                   for token in self.alphabet)
        ):
            raise ValueError("alphabet must be a nonempty exact tuple of allowed tokens")
        for name, value, minimum in (
            ("max_vertices", self.max_vertices, 4),
            ("max_tetrahedra", self.max_tetrahedra, 1),
            ("max_coefficient_l1", self.max_coefficient_l1, 0),
            ("memory_ceiling_bytes", self.memory_ceiling_bytes, 1),
            ("max_raw_carrier_candidates", self.max_raw_carrier_candidates, 1),
            ("max_raw_label_assignments", self.max_raw_label_assignments, 1),
        ):
            if type(value) is not int or value < minimum:
                raise ValueError(f"{name} must be an exact integer >= {minimum}")

    def stable_payload(self) -> dict[str, object]:
        return {
            "alphabet": list(self.alphabet),
            "max_coefficient_l1": self.max_coefficient_l1,
            "max_raw_carrier_candidates": self.max_raw_carrier_candidates,
            "max_raw_label_assignments": self.max_raw_label_assignments,
            "max_tetrahedra": self.max_tetrahedra,
            "max_vertices": self.max_vertices,
            "memory_ceiling_bytes": self.memory_ceiling_bytes,
        }


FROZEN_WORK62_BOUNDS = CensusBounds(
    alphabet=("-1", "0", "1", "a", "b"),
    max_vertices=5,
    max_tetrahedra=4,
    max_coefficient_l1=6,
    memory_ceiling_bytes=256 * 1024 * 1024,
    max_raw_carrier_candidates=1_000,
    max_raw_label_assignments=20_000,
)

# Patched to the independently recounted value after the Work-62 first run,
# before any Work-63 connectivity graph is inspected.
FROZEN_WORK62_DIGEST: str | None = (
    "601c3a79e5201b9c5e19419315a9059512c07d2e7ec736b2c14fd10af37d1073"
)

_STATISTIC_NAMES = (
    "canonical_carrier_candidates",
    "carrier_isomorphism_duplicates",
    "coefficient_bound_pruned",
    "label_isomorphism_duplicates",
    "local_gate_pruned",
    "local_manifold_carriers",
    "raw_carrier_subsets",
    "raw_label_assignments",
    "recognized_balls",
    "recognized_nonballs",
    "recognizer_disagreements",
    "retained_labelled_balls",
    "triangle_incidence_pruned",
    "unused_vertex_pruned",
)

_FROZEN_WORK62_STATISTICS = {
    "canonical_carrier_candidates": 4,
    "carrier_isomorphism_duplicates": 22,
    "coefficient_bound_pruned": 0,
    "label_isomorphism_duplicates": 8_530,
    "local_gate_pruned": 0,
    "local_manifold_carriers": 4,
    "raw_carrier_subsets": 31,
    "raw_label_assignments": 10_000,
    "recognized_balls": 4,
    "recognized_nonballs": 0,
    "recognizer_disagreements": 0,
    "retained_labelled_balls": 1_470,
    "triangle_incidence_pruned": 0,
    "unused_vertex_pruned": 5,
}


@dataclass(frozen=True)
class CarrierRecord:
    """One unlabelled canonical carrier retained by total recognition."""

    tetrahedra: tuple[tuple[int, int, int, int], ...]
    vertices: int
    tetrahedron_count: int
    boundary_triangle_count: int
    local_kind: str
    recognized_b3: bool
    direct_backend_b3: bool


SignatureKey = tuple[tuple[tuple[tuple[str, int], ...], int], ...]
PhiKey = tuple[tuple[tuple[int, int], int], ...]
LabelledCanonicalKey = tuple[
    tuple[int, ...], tuple[tuple[int, int, int, int], ...]
]


@dataclass(frozen=True)
class LabelledBallRecord:
    """One label-preserving isomorphism class in the retained ball census."""

    canonical_key: LabelledCanonicalKey
    tetrahedra: tuple[tuple[int, int, int, int], ...]
    label_tokens: tuple[str, ...]
    signature_key: SignatureKey
    phi_key: PhiKey
    coefficient_l1: int
    boundary_triangle_count: int

    @property
    def vertices(self) -> int:
        return len(self.label_tokens)

    @property
    def tetrahedron_count(self) -> int:
        return len(self.tetrahedra)


def _bounds_verifies(bounds: CensusBounds) -> bool:
    if type(bounds) is not CensusBounds:
        return False
    try:
        rebuilt = CensusBounds(
            bounds.alphabet,
            bounds.max_vertices,
            bounds.max_tetrahedra,
            bounds.max_coefficient_l1,
            bounds.memory_ceiling_bytes,
            bounds.max_raw_carrier_candidates,
            bounds.max_raw_label_assignments,
        )
    except (TypeError, ValueError):
        return False
    return rebuilt == bounds


def _carrier_record_verifies(record: CarrierRecord, bounds: CensusBounds) -> bool:
    if (
        type(record) is not CarrierRecord
        or type(record.tetrahedra) is not tuple
        or type(record.vertices) is not int
        or type(record.tetrahedron_count) is not int
        or type(record.boundary_triangle_count) is not int
        or type(record.local_kind) is not str
        or type(record.recognized_b3) is not bool
        or type(record.direct_backend_b3) is not bool
    ):
        return False
    try:
        complex_ = AbstractSimplicial3.from_tetrahedra(record.tetrahedra)
        local = complex_.advertised_input_certificate()
        total_answer = recognize_b3(complex_)
        direct_answer = bool(simplicial_to_regina(complex_).isBall())
        canonical = _canonical_unlabelled(record.tetrahedra)
    except (TypeError, ValueError, RuntimeError):
        return False
    return (
        complex_.tetrahedra == record.tetrahedra == canonical
        and record.vertices == len(complex_.vertices) <= bounds.max_vertices
        and record.tetrahedron_count
        == len(complex_.tetrahedra)
        <= bounds.max_tetrahedra
        and record.boundary_triangle_count == len(local.boundary_triangles)
        and record.local_kind == local.kind == "3_manifold_with_boundary"
        and record.recognized_b3 is total_answer is True
        and record.direct_backend_b3 is direct_answer is True
    )


def _independent_semantic_keys(
    tetrahedra: tuple[tuple[int, int, int, int], ...],
    tokens: tuple[str, ...],
) -> tuple[SignatureKey, PhiKey, int, int]:
    """Reconstruct signed coefficients without the production Phi helpers."""

    incidence = Counter(
        tuple(sorted(face))
        for tetrahedron in tetrahedra
        for face in itertools.combinations(tetrahedron, 3)
    )
    boundary = tuple(sorted(face for face, count in incidence.items() if count == 1))
    coefficients: Counter[tuple[int, int]] = Counter()
    for face in boundary:
        sign = 1
        exponents = [0, 0]
        killed = False
        for vertex in face:
            token = tokens[vertex]
            if token == "0":
                killed = True
                break
            if token == "-1":
                sign = -sign
            elif token == "a":
                exponents[0] += 1
            elif token == "b":
                exponents[1] += 1
            elif token != "1":
                raise ValueError("record contains a token outside the declared alphabet")
        if not killed:
            coefficients[tuple(exponents)] += sign
    coefficients = Counter({key: value for key, value in coefficients.items() if value})
    signature_terms = []
    for (a_exponent, b_exponent), coefficient in coefficients.items():
        monomial = tuple(
            (name, exponent)
            for name, exponent in (("a", a_exponent), ("b", b_exponent))
            if exponent
        )
        signature_terms.append((monomial, int(coefficient)))
    signature_key: SignatureKey = tuple(sorted(signature_terms))
    phi_key: PhiKey = tuple(
        (tuple(map(int, exponents)), int(coefficient))
        for exponents, coefficient in sorted(
            coefficients.items(),
            key=lambda item: item[0],
            reverse=True,
        )
    )
    coefficient_l1 = sum(abs(coefficient) for coefficient in coefficients.values())
    return signature_key, phi_key, coefficient_l1, len(boundary)


def _labelled_record_verifies(
    record: LabelledBallRecord,
    bounds: CensusBounds,
    carrier_keys: set[tuple[tuple[int, int, int, int], ...]],
) -> bool:
    if (
        type(record) is not LabelledBallRecord
        or type(record.canonical_key) is not tuple
        or len(record.canonical_key) != 2
        or type(record.tetrahedra) is not tuple
        or type(record.label_tokens) is not tuple
        or any(type(token) is not str for token in record.label_tokens)
        or type(record.signature_key) is not tuple
        or type(record.phi_key) is not tuple
        or type(record.coefficient_l1) is not int
        or type(record.boundary_triangle_count) is not int
    ):
        return False
    label_indices, key_tetrahedra = record.canonical_key
    if (
        type(label_indices) is not tuple
        or any(type(index) is not int for index in label_indices)
        or type(key_tetrahedra) is not tuple
        or key_tetrahedra != record.tetrahedra
        or len(label_indices) != len(record.label_tokens)
    ):
        return False
    try:
        indices_from_tokens = tuple(
            bounds.alphabet.index(token) for token in record.label_tokens
        )
        canonical_key = canonical_labelled_key(
            record.tetrahedra,
            indices_from_tokens,
        )
        carrier_key = _canonical_unlabelled(record.tetrahedra)
        semantic = _independent_semantic_keys(
            record.tetrahedra,
            record.label_tokens,
        )
    except (IndexError, TypeError, ValueError):
        return False
    return (
        label_indices == indices_from_tokens
        and canonical_key == record.canonical_key
        and carrier_key in carrier_keys
        and semantic
        == (
            record.signature_key,
            record.phi_key,
            record.coefficient_l1,
            record.boundary_triangle_count,
        )
        and record.coefficient_l1 <= bounds.max_coefficient_l1
    )


def _statistics_verify(
    statistics: tuple[tuple[str, int], ...],
    bounds: CensusBounds,
    carriers: tuple[CarrierRecord, ...],
    records: tuple[LabelledBallRecord, ...],
) -> bool:
    if (
        type(statistics) is not tuple
        or any(
            type(item) is not tuple
            or len(item) != 2
            or type(item[0]) is not str
            or type(item[1]) is not int
            or item[1] < 0
            for item in statistics
        )
        or statistics != tuple(sorted(statistics))
    ):
        return False
    values = dict(statistics)
    if len(values) != len(statistics) or tuple(sorted(values)) != _STATISTIC_NAMES:
        return False
    expected_raw_carriers = sum(
        math.comb(math.comb(vertex_count, 4), tetrahedron_count)
        for vertex_count in range(4, bounds.max_vertices + 1)
        for tetrahedron_count in range(
            1,
            min(bounds.max_tetrahedra, math.comb(vertex_count, 4)) + 1,
        )
    )
    expected_raw_labels = sum(
        len(bounds.alphabet) ** carrier.vertices for carrier in carriers
    )
    return (
        values["raw_carrier_subsets"] == expected_raw_carriers
        and values["raw_carrier_subsets"]
        == values["unused_vertex_pruned"]
        + values["triangle_incidence_pruned"]
        + values["carrier_isomorphism_duplicates"]
        + values["canonical_carrier_candidates"]
        and values["canonical_carrier_candidates"]
        == values["local_gate_pruned"] + values["local_manifold_carriers"]
        and values["local_manifold_carriers"]
        == values["recognized_nonballs"] + values["recognized_balls"]
        and values["recognized_balls"] == len(carriers)
        and values["recognizer_disagreements"] == 0
        and values["raw_label_assignments"] == expected_raw_labels
        and values["raw_label_assignments"]
        == values["label_isomorphism_duplicates"]
        + values["coefficient_bound_pruned"]
        + values["retained_labelled_balls"]
        and values["retained_labelled_balls"] == len(records)
        and (
            bounds != FROZEN_WORK62_BOUNDS
            or values == _FROZEN_WORK62_STATISTICS
        )
    )


@dataclass(frozen=True)
class BallCensus:
    """Complete result and deterministic provenance for fixed bounds."""

    bounds: CensusBounds
    enumeration_order: str
    carriers: tuple[CarrierRecord, ...]
    records: tuple[LabelledBallRecord, ...]
    statistics: tuple[tuple[str, int], ...]
    canonical_digest: str
    measured_peak_bytes: int
    frozen_for_work63: bool

    def statistic(self, name: str) -> int:
        values = dict(self.statistics)
        if name not in values:
            raise KeyError(name)
        return values[name]

    def signature_fibers(self) -> Mapping[SignatureKey, tuple[LabelledBallRecord, ...]]:
        fibers: dict[SignatureKey, list[LabelledBallRecord]] = {}
        for record in self.records:
            fibers.setdefault(record.signature_key, []).append(record)
        return {
            key: tuple(values)
            for key, values in sorted(fibers.items(), key=lambda item: item[0])
        }

    def phi_fibers(self) -> Mapping[PhiKey, tuple[LabelledBallRecord, ...]]:
        fibers: dict[PhiKey, list[LabelledBallRecord]] = {}
        for record in self.records:
            fibers.setdefault(record.phi_key, []).append(record)
        return {
            key: tuple(values)
            for key, values in sorted(fibers.items(), key=lambda item: item[0])
        }

    def payload_verifies(self) -> bool:
        """Replay exact carrier, semantic, statistic, and digest provenance."""

        if (
            not _bounds_verifies(self.bounds)
            or type(self.enumeration_order) is not str
            or self.enumeration_order not in {"lex", "reverse"}
            or type(self.carriers) is not tuple
            or type(self.records) is not tuple
            or type(self.statistics) is not tuple
            or type(self.canonical_digest) is not str
            or len(self.canonical_digest) != 64
            or any(character not in "0123456789abcdef"
                   for character in self.canonical_digest)
            or type(self.measured_peak_bytes) is not int
            or not 0 < self.measured_peak_bytes <= self.bounds.memory_ceiling_bytes
            or type(self.frozen_for_work63) is not bool
        ):
            return False
        if not all(
            _carrier_record_verifies(carrier, self.bounds)
            for carrier in self.carriers
        ):
            return False
        carrier_keys = {carrier.tetrahedra for carrier in self.carriers}
        if not all(
            _labelled_record_verifies(record, self.bounds, carrier_keys)
            for record in self.records
        ):
            return False
        if (
            tuple(sorted(self.carriers, key=lambda item: item.tetrahedra))
            != self.carriers
            or tuple(sorted(self.records, key=lambda item: item.canonical_key))
            != self.records
            or len(carrier_keys) != len(self.carriers)
            or len({record.canonical_key for record in self.records})
            != len(self.records)
        ):
            return False
        if not _statistics_verify(
            self.statistics,
            self.bounds,
            self.carriers,
            self.records,
        ):
            return False
        try:
            recomputed = census_digest(self.bounds, self.carriers, self.records)
        except (AttributeError, TypeError, ValueError):
            return False
        return recomputed == self.canonical_digest

    def is_frozen_work62_universe(self) -> bool:
        return (
            self.frozen_for_work63
            and self.bounds == FROZEN_WORK62_BOUNDS
            and self.canonical_digest == FROZEN_WORK62_DIGEST
            and self.payload_verifies()
        )


def _normalize_pure_tetrahedra(
    tetrahedra: Iterable[Sequence[int]],
) -> tuple[tuple[int, int, int, int], ...]:
    if isinstance(tetrahedra, (str, bytes)):
        raise TypeError("tetrahedra must be a finite iterable")
    try:
        raw = tuple(tetrahedra)
    except TypeError as exc:
        raise TypeError("tetrahedra must be a finite iterable") from exc
    normalized = []
    for index, tetrahedron in enumerate(raw):
        if isinstance(tetrahedron, (str, bytes)):
            raise ValueError(f"tetrahedron {index} is not a vertex sequence")
        try:
            vertices = tuple(tetrahedron)
        except TypeError as exc:
            raise ValueError(f"tetrahedron {index} is not iterable") from exc
        if len(vertices) != 4:
            raise ValueError(f"tetrahedron {index} must have exactly four vertices")
        if any(type(vertex) is not int for vertex in vertices):
            raise ValueError("vertex names must be exact integers")
        if len(set(vertices)) != 4:
            raise ValueError(f"tetrahedron {index} repeats a vertex")
        normalized.append(tuple(sorted(vertices)))
    if not normalized:
        raise ValueError("a pure carrier must contain at least one tetrahedron")
    if len(set(normalized)) != len(normalized):
        raise ValueError("duplicate tetrahedral facet")
    return tuple(sorted(normalized))


def _canonical_unlabelled(
    tetrahedra: Iterable[Sequence[int]],
) -> tuple[tuple[int, int, int, int], ...]:
    normalized = _normalize_pure_tetrahedra(tetrahedra)
    vertices = tuple(sorted({vertex for tet in normalized for vertex in tet}))
    if vertices != tuple(range(len(vertices))):
        reindex = {vertex: index for index, vertex in enumerate(vertices)}
        normalized = tuple(
            sorted(tuple(sorted(reindex[vertex] for vertex in tet))
                   for tet in normalized)
        )
        vertices = tuple(range(len(vertices)))
    best = None
    for new_order in itertools.permutations(vertices):
        old_to_new = {old: new for new, old in enumerate(new_order)}
        candidate = tuple(
            sorted(tuple(sorted(old_to_new[vertex] for vertex in tet))
                   for tet in normalized)
        )
        if best is None or candidate < best:
            best = candidate
    if best is None:  # pragma: no cover - nonempty normalization above
        raise AssertionError("nonempty carrier had no vertex permutation")
    return best


def canonical_labelled_key(
    tetrahedra: Iterable[Sequence[int]],
    label_indices: Sequence[int],
) -> LabelledCanonicalKey:
    """Complete labelled isomorphism key by all vertex permutations."""

    normalized = _canonical_vertex_names(tetrahedra)
    vertex_count = len({vertex for tet in normalized for vertex in tet})
    if type(label_indices) not in (tuple, list) or len(label_indices) != vertex_count:
        raise ValueError("one exact label index is required for every used vertex")
    if any(type(index) is not int or index < 0 for index in label_indices):
        raise ValueError("label indices must be exact nonnegative integers")
    vertices = tuple(range(vertex_count))
    best = None
    for new_order in itertools.permutations(vertices):
        old_to_new = {old: new for new, old in enumerate(new_order)}
        labels_at_new_vertices = tuple(label_indices[old] for old in new_order)
        mapped_tetrahedra = tuple(
            sorted(tuple(sorted(old_to_new[vertex] for vertex in tet))
                   for tet in normalized)
        )
        candidate = (labels_at_new_vertices, mapped_tetrahedra)
        if best is None or candidate < best:
            best = candidate
    if best is None:
        raise ValueError("a labelled pure carrier must be nonempty")
    return best


def _canonical_vertex_names(
    tetrahedra: Iterable[Sequence[int]],
) -> tuple[tuple[int, int, int, int], ...]:
    normalized = _normalize_pure_tetrahedra(tetrahedra)
    vertices = tuple(sorted({vertex for tet in normalized for vertex in tet}))
    reindex = {vertex: index for index, vertex in enumerate(vertices)}
    return tuple(
        sorted(tuple(sorted(reindex[vertex] for vertex in tet))
               for tet in normalized)
    )


def relabel_labelled_key(
    tetrahedra: Iterable[Sequence[int]],
    label_indices: Sequence[int],
    permutation: Sequence[int],
) -> LabelledCanonicalKey:
    """Adversarial helper: relabel vertices and recompute the complete key."""

    normalized = _canonical_vertex_names(tetrahedra)
    vertex_count = len({vertex for tet in normalized for vertex in tet})
    if (
        type(label_indices) not in (tuple, list)
        or len(label_indices) != vertex_count
        or any(type(index) is not int or index < 0 for index in label_indices)
    ):
        raise ValueError("one exact nonnegative label index is required per vertex")
    if (
        type(permutation) not in (tuple, list)
        or len(permutation) != vertex_count
        or any(type(vertex) is not int for vertex in permutation)
        or tuple(sorted(permutation)) != tuple(range(vertex_count))
    ):
        raise ValueError("permutation must contain every vertex exactly once")
    mapping = {old: permutation[old] for old in range(vertex_count)}
    relabelled_tetrahedra = tuple(
        tuple(mapping[vertex] for vertex in tet) for tet in normalized
    )
    relabelled_labels = [0] * vertex_count
    for old, new in mapping.items():
        relabelled_labels[new] = label_indices[old]
    return canonical_labelled_key(relabelled_tetrahedra, relabelled_labels)


def _label_values(alphabet: Sequence[str]) -> tuple[object, ...]:
    a, b = make_vars(("a", "b"))
    values = {"-1": -1, "0": 0, "1": 1, "a": a, "b": b}
    return tuple(values[token] for token in alphabet)


def _signature_key(raw_signature) -> SignatureKey:
    return tuple(
        sorted(
            (
                tuple((symbol.name, int(exponent))
                      for symbol, exponent in monomial.exps),
                int(coefficient),
            )
            for monomial, coefficient in raw_signature.items()
        )
    )


def _phi_key(expression: sp.Expr) -> PhiKey:
    a, b = make_vars(("a", "b"))
    polynomial = sp.Poly(sp.expand(expression), a, b, domain=sp.ZZ)
    return tuple(
        (tuple(map(int, monomial)), int(coefficient))
        for monomial, coefficient in polynomial.terms()
        if coefficient != 0
    )


def _labelled_record(
    key: LabelledCanonicalKey,
    bounds: CensusBounds,
) -> LabelledBallRecord:
    label_indices, tetrahedra = key
    if any(index >= len(bounds.alphabet) for index in label_indices):
        raise ValueError("canonical key contains an index outside the alphabet")
    tokens = tuple(bounds.alphabet[index] for index in label_indices)
    values = _label_values(bounds.alphabet)
    labels = {vertex: values[index] for vertex, index in enumerate(label_indices)}
    ball = TetBall(
        labels=labels,
        tets=[frozenset(tet) for tet in tetrahedra],
        name="independently enumerated Work-62 ball",
    )
    faces = [tuple(labels[vertex] for vertex in sorted(face))
             for face in boundary_triangles(ball)]
    raw_signature = signature(faces)
    reconstructed_phi = phi_from_signature(raw_signature)
    direct_phi = phi_tet(ball)
    if sp.expand(reconstructed_phi - direct_phi) != 0:
        raise AssertionError("signed signature and direct Phi disagree")
    sig_key = _signature_key(raw_signature)
    p_key = _phi_key(direct_phi)
    coefficient_l1 = sum(abs(coefficient) for _, coefficient in sig_key)
    return LabelledBallRecord(
        key,
        tetrahedra,
        tokens,
        sig_key,
        p_key,
        coefficient_l1,
        len(boundary_triangles(ball)),
    )


def _triangle_incidence_ok(tetrahedra) -> bool:
    counts = Counter(
        tuple(sorted(face))
        for tetrahedron in tetrahedra
        for face in itertools.combinations(tetrahedron, 3)
    )
    return all(count <= 2 for count in counts.values())


def _carrier_candidates(bounds: CensusBounds, order: str, statistics: Counter):
    canonical = set()
    vertex_counts = range(4, bounds.max_vertices + 1)
    if order == "reverse":
        vertex_counts = reversed(tuple(vertex_counts))
    for vertex_count in vertex_counts:
        facets = tuple(itertools.combinations(range(vertex_count), 4))
        tetrahedron_counts = range(1, min(bounds.max_tetrahedra, len(facets)) + 1)
        if order == "reverse":
            tetrahedron_counts = reversed(tuple(tetrahedron_counts))
        for tetrahedron_count in tetrahedron_counts:
            facet_source = facets if order == "lex" else tuple(reversed(facets))
            for raw_tetrahedra in itertools.combinations(
                facet_source,
                tetrahedron_count,
            ):
                tetrahedra = tuple(sorted(raw_tetrahedra))
                statistics["raw_carrier_subsets"] += 1
                if statistics["raw_carrier_subsets"] > bounds.max_raw_carrier_candidates:
                    raise RuntimeError("preregistered raw carrier stop threshold exceeded")
                used = {vertex for tet in tetrahedra for vertex in tet}
                if used != set(range(vertex_count)):
                    statistics["unused_vertex_pruned"] += 1
                    continue
                if not _triangle_incidence_ok(tetrahedra):
                    statistics["triangle_incidence_pruned"] += 1
                    continue
                key = _canonical_unlabelled(tetrahedra)
                if key in canonical:
                    statistics["carrier_isomorphism_duplicates"] += 1
                    continue
                canonical.add(key)
    return tuple(sorted(canonical))


def _stable_payload(
    bounds: CensusBounds,
    carriers: Sequence[CarrierRecord],
    records: Sequence[LabelledBallRecord],
) -> dict[str, object]:
    return {
        "bounds": bounds.stable_payload(),
        "carriers": [
            {
                "boundary_triangles": carrier.boundary_triangle_count,
                "tetrahedra": [list(tet) for tet in carrier.tetrahedra],
            }
            for carrier in carriers
        ],
        "records": [
            {
                "labels": list(record.label_tokens),
                "phi": [[list(monomial), coefficient]
                        for monomial, coefficient in record.phi_key],
                "signature": [
                    [[[name, exponent] for name, exponent in monomial], coefficient]
                    for monomial, coefficient in record.signature_key
                ],
                "tetrahedra": [list(tet) for tet in record.tetrahedra],
            }
            for record in records
        ],
    }


def census_digest(
    bounds: CensusBounds,
    carriers: Sequence[CarrierRecord],
    records: Sequence[LabelledBallRecord],
) -> str:
    payload = json.dumps(
        _stable_payload(bounds, carriers, records),
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def enumerate_ball_census(
    bounds: CensusBounds = FROZEN_WORK62_BOUNDS,
    *,
    order: str = "lex",
    freeze_for_work63: bool = False,
) -> BallCensus:
    """Exhaust the declared finite universe independently of any move graph."""

    if type(bounds) is not CensusBounds:
        raise TypeError("a CensusBounds value is required")
    if type(order) is not str or order not in {"lex", "reverse"}:
        raise ValueError("enumeration order must be 'lex' or 'reverse'")
    if type(freeze_for_work63) is not bool:
        raise TypeError("freeze_for_work63 must be a literal Boolean")
    if freeze_for_work63 and bounds != FROZEN_WORK62_BOUNDS:
        raise ValueError("only the preregistered Work-62 bounds may be frozen")

    tracing_here = not tracemalloc.is_tracing()
    if tracing_here:
        tracemalloc.start()
    statistics: Counter = Counter()
    try:
        if tracemalloc.get_traced_memory()[1] > bounds.memory_ceiling_bytes:
            raise MemoryError("memory ceiling exceeded before carrier enumeration")
        candidates = _carrier_candidates(bounds, order, statistics)
        if tracemalloc.get_traced_memory()[1] > bounds.memory_ceiling_bytes:
            raise MemoryError("memory ceiling exceeded during carrier enumeration")
        statistics["canonical_carrier_candidates"] = len(candidates)
        carriers = []
        retained_carriers = []
        for tetrahedra in candidates:
            complex_ = AbstractSimplicial3.from_tetrahedra(tetrahedra)
            local = complex_.local_certificate()
            if not local.valid:
                statistics["local_gate_pruned"] += 1
                continue
            statistics["local_manifold_carriers"] += 1
            total_answer = bool(recognize_b3(complex_))
            direct_answer = bool(simplicial_to_regina(complex_).isBall())
            if total_answer != direct_answer:
                statistics["recognizer_disagreements"] += 1
                raise AssertionError("Work-61 capping recognizer disagrees with Regina isBall")
            if not total_answer:
                statistics["recognized_nonballs"] += 1
                continue
            statistics["recognized_balls"] += 1
            carrier = CarrierRecord(
                complex_.tetrahedra,
                len(complex_.vertices),
                len(complex_.tetrahedra),
                len(local.boundary_triangles),
                local.kind,
                total_answer,
                direct_answer,
            )
            carriers.append(carrier)
            retained_carriers.append(complex_)

        labelled_keys = set()
        records = []
        carrier_iterable = list(zip(carriers, retained_carriers))
        if order == "reverse":
            carrier_iterable.reverse()
        for _, complex_ in carrier_iterable:
            label_range = range(len(bounds.alphabet))
            if order == "reverse":
                label_range = reversed(tuple(label_range))
            assignments = itertools.product(
                label_range,
                repeat=len(complex_.vertices),
            )
            for label_indices in assignments:
                statistics["raw_label_assignments"] += 1
                if statistics["raw_label_assignments"] > bounds.max_raw_label_assignments:
                    raise RuntimeError("preregistered raw label stop threshold exceeded")
                if tracemalloc.get_traced_memory()[1] > bounds.memory_ceiling_bytes:
                    raise MemoryError("memory ceiling exceeded during label enumeration")
                key = canonical_labelled_key(complex_.tetrahedra, label_indices)
                if key in labelled_keys:
                    statistics["label_isomorphism_duplicates"] += 1
                    continue
                labelled_keys.add(key)
                record = _labelled_record(key, bounds)
                if record.coefficient_l1 > bounds.max_coefficient_l1:
                    statistics["coefficient_bound_pruned"] += 1
                    continue
                records.append(record)

        carriers = sorted(carriers, key=lambda carrier: carrier.tetrahedra)
        records = sorted(records, key=lambda record: record.canonical_key)
        statistics["retained_labelled_balls"] = len(records)
        for name in _STATISTIC_NAMES:
            statistics[name] += 0
        _, measured_peak = tracemalloc.get_traced_memory()
        if measured_peak > bounds.memory_ceiling_bytes:
            raise MemoryError(
                f"measured peak {measured_peak} exceeds ceiling "
                f"{bounds.memory_ceiling_bytes}"
            )
        digest = census_digest(bounds, carriers, records)
        if (
            freeze_for_work63
            and FROZEN_WORK62_DIGEST is not None
            and digest != FROZEN_WORK62_DIGEST
        ):
            raise AssertionError("frozen Work-62 census digest drift")
        result = BallCensus(
            bounds,
            order,
            tuple(carriers),
            tuple(records),
            tuple(sorted((str(key), int(value))
                         for key, value in statistics.items())),
            digest,
            int(measured_peak),
            freeze_for_work63,
        )
        if freeze_for_work63 and not result.is_frozen_work62_universe():
            raise AssertionError("frozen Work-62 census failed exact payload replay")
        return result
    finally:
        if tracing_here:
            tracemalloc.stop()


def next_vertex_bound_raw_upper_estimate(bounds: CensusBounds) -> int:
    """Conservative raw workload estimate before raising the vertex bound."""

    if type(bounds) is not CensusBounds:
        raise TypeError("a CensusBounds value is required")
    next_vertices = bounds.max_vertices + 1
    facets = math.comb(next_vertices, 4)
    carrier_subsets = sum(
        math.comb(facets, count)
        for count in range(1, min(bounds.max_tetrahedra, facets) + 1)
    )
    return carrier_subsets * len(bounds.alphabet) ** next_vertices


__all__ = [
    "ALLOWED_LABEL_TOKENS",
    "CensusBounds",
    "FROZEN_WORK62_BOUNDS",
    "FROZEN_WORK62_DIGEST",
    "CarrierRecord",
    "LabelledBallRecord",
    "BallCensus",
    "canonical_labelled_key",
    "relabel_labelled_key",
    "census_digest",
    "enumerate_ball_census",
    "next_vertex_bound_raw_upper_estimate",
]
