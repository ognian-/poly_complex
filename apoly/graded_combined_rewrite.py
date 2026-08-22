"""Full graded surface-chain arithmetic/homological rewrite interface.

Work 2-31 composed arithmetic moves with ambient torus *one*-cycles by
transporting only the degree-one part of a cup-face defect.  This module
extends that interface to the complete Poincare-dual surface chain

    C_2(T^2; F_2) + C_1(T^2; F_2) + C_0(T^2; F_2).

Coordinates are PD-aligned with the frozen torus-ring payload order
``(1, beta, alpha, alpha*beta)``::

    PD(1)          = [T^2]   in H_2,
    PD(beta)       = z_a     in H_1,
    PD(alpha)      = z_b     in H_1,
    PD(alpha*beta) = [pt]    in H_0.

Thus an arithmetic move transports the whole graded cycle by the explicit
PD chain of its measured defect.  Homological rules are degree-correct:
edge boundaries act on 0-chains, face boundaries act on 1-chains, and a
surface has no 3-cells, so there is no primitive rule on 2-cycles.

The preserved residual is the four-bit value

    class_PD(Z_2,Z_1,Z_0) + Phi_M(K).

The exhaustive claims are deliberately factorized.  The 0-chain factor is
enumerated completely (512 states), the 1-cycle factor is the exhaustive
Work-2-4 certificate (2^19 states), and the 2-cycle factor has two states.
Their product has 2^29 states and is not materialized.  The declared
316-carrier arithmetic one-move quotient *is* enumerated explicitly over
all sixteen residual classes, as are all degree-correct mixed peaks.

Arithmetic/arithmetic peaks remain outside this module, exactly as in Work
2-31; no global combined confluence or normalizing strategy is claimed.
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product

from apoly import combined_rewrite as cr
from apoly import homology_labels as hl
from apoly import homology_rewrite as hr
from apoly import phi_m as pm

__all__ = [
    "GradedCombinedError",
    "GradedCycle",
    "GradedInterface",
    "ZeroBoundaryWitness",
    "GradedStep",
    "GradedTransportWitness",
    "GradedCombinedCertificate",
    "FULL_RESIDUALS",
    "graded_interface",
    "graded_cycle_is_valid",
    "graded_class_coordinates",
    "canonical_cycle",
    "pd_transport_cycle",
    "graded_residual",
    "apply_arithmetic_move",
    "apply_homological_move",
    "certify_graded_combined",
    "graded_combined_table",
    "verifies_graded_combined_table",
]


class GradedCombinedError(ValueError):
    """Fail-closed guard for the full graded combined interface."""


FULL_RESIDUALS = tuple(product((0, 1), repeat=4))


def _digest(payload) -> str:
    return sha256(
        json.dumps(payload, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def _xor4(left, right) -> tuple[int, int, int, int]:
    if len(left) != 4 or len(right) != 4:
        raise GradedCombinedError("graded coordinates need four bits")
    return tuple(a ^ b for a, b in zip(left, right))


def _mask(vector) -> int:
    value = 0
    for index, bit in enumerate(vector):
        if bit:
            value |= 1 << index
    return value


def _vector(width: int, mask: int) -> tuple[int, ...]:
    if type(mask) is not int or not 0 <= mask < (1 << width):
        raise GradedCombinedError("chain mask is out of range")
    return tuple(1 if mask & (1 << index) else 0 for index in range(width))


def _move_before(algebra, move) -> pm.CupCarrier:
    return pm.CupCarrier(
        algebra, move.name, move.vertices_before, move.faces_before,
        move.labels_before, move.closed,
    )


def _move_after(algebra, move) -> pm.CupCarrier:
    return pm.CupCarrier(
        algebra, move.name + "'", move.vertices_after, move.faces_after,
        move.labels_after, move.closed,
    )


def _payload(carrier: pm.CupCarrier) -> tuple[int, int, int, int]:
    value = tuple(carrier.algebra.payload(carrier.phi_m()))
    if len(value) != 4 or any(bit not in (0, 1) for bit in value):
        raise GradedCombinedError("the torus cup-face value needs four F_2 bits")
    return value


@dataclass(frozen=True)
class GradedCycle:
    """A typed element of ``C_2 + C_1 + C_0`` represented by bitmasks."""

    c2_mask: int
    c1_mask: int
    c0_mask: int

    def xor(self, other: "GradedCycle") -> "GradedCycle":
        if type(other) is not GradedCycle:
            raise GradedCombinedError("graded XOR needs another GradedCycle")
        return GradedCycle(
            self.c2_mask ^ other.c2_mask,
            self.c1_mask ^ other.c1_mask,
            self.c0_mask ^ other.c0_mask,
        )

    def as_tuple(self) -> tuple[int, int, int]:
        return (self.c2_mask, self.c1_mask, self.c0_mask)


@dataclass(frozen=True)
class GradedInterface:
    """Frozen torus data for all three chain degrees."""

    parent: cr.CombinedInterface
    fundamental_mask: int
    point_mask: int
    zero_boundary_masks: tuple[int, ...]
    one_boundary_masks: tuple[int, ...]

    def verifies(self) -> bool:
        try:
            if not self.parent.verifies():
                return False
            fixture = self.parent.fixture
            expected_fundamental = (1 << len(fixture.triangles)) - 1
            if self.fundamental_mask != expected_fundamental:
                return False
            if self.point_mask != _mask(self.parent.duality.pd_top):
                return False
            if self.point_mask.bit_count() % 2 != 1:
                return False
            if self.zero_boundary_masks != _zero_boundary_masks(fixture):
                return False
            if self.one_boundary_masks != hr.boundary_masks(fixture):
                return False
            if len(self.zero_boundary_masks) != 27:
                return False
            if len(self.one_boundary_masks) != 18:
                return False
            return graded_cycle_is_valid(
                self, GradedCycle(self.fundamental_mask, 0, 0)
            )
        except (GradedCombinedError, cr.CombinedRewriteError,
                hl.HomologyLabelError, hr.HomologyRewriteError,
                pm.PhiMError, TypeError, ValueError):
            return False


def _zero_boundary_masks(fixture) -> tuple[int, ...]:
    masks = []
    vertex_index = {vertex: index for index, vertex in enumerate(fixture.vertices)}
    for left, right in fixture.edges:
        masks.append((1 << vertex_index[left]) | (1 << vertex_index[right]))
    return tuple(masks)


@lru_cache(maxsize=1)
def graded_interface() -> GradedInterface:
    parent = cr.torus_combined_interface()
    interface = GradedInterface(
        parent=parent,
        fundamental_mask=(1 << len(parent.fixture.triangles)) - 1,
        point_mask=_mask(parent.duality.pd_top),
        zero_boundary_masks=_zero_boundary_masks(parent.fixture),
        one_boundary_masks=hr.boundary_masks(parent.fixture),
    )
    if not interface.verifies():
        raise GradedCombinedError("the graded torus interface failed replay")
    return interface


def graded_cycle_is_valid(interface: GradedInterface, cycle: GradedCycle) -> bool:
    try:
        if type(cycle) is not GradedCycle:
            return False
        fixture = interface.parent.fixture
        vector2 = _vector(len(fixture.triangles), cycle.c2_mask)
        _vector(len(fixture.edges), cycle.c1_mask)
        _vector(len(fixture.vertices), cycle.c0_mask)
        _, columns2 = fixture.as_chain_lists_f2()
        if any(hl._f2_matvec(columns2, vector2)):
            return False
        return hr.chain_is_cycle(fixture, cycle.c1_mask)
    except (GradedCombinedError, hl.HomologyLabelError,
            hr.HomologyRewriteError, TypeError, ValueError):
        return False


def graded_class_coordinates(
    interface: GradedInterface, cycle: GradedCycle
) -> tuple[int, int, int, int]:
    """PD-aligned coordinates ``(H2, H1[z_a], H1[z_b], H0)``."""
    if not graded_cycle_is_valid(interface, cycle):
        raise GradedCombinedError("graded class coordinates need a graded cycle")
    if cycle.c2_mask == 0:
        h2 = 0
    elif cycle.c2_mask == interface.fundamental_mask:
        h2 = 1
    else:
        raise GradedCombinedError("unexpected surface 2-cycle")
    h1 = hr.class_coordinates(
        interface.parent.fixture, interface.parent.dual_cocycles, cycle.c1_mask
    )
    h0 = cycle.c0_mask.bit_count() & 1
    return (h2, h1[0], h1[1], h0)


def canonical_cycle(interface: GradedInterface, coordinates) -> GradedCycle:
    coordinates = tuple(coordinates)
    if coordinates not in FULL_RESIDUALS:
        raise GradedCombinedError(f"unknown graded coordinates {coordinates!r}")
    c2 = interface.fundamental_mask if coordinates[0] else 0
    c1 = interface.parent.canonical_mask((coordinates[1], coordinates[2]))
    c0 = 1 if coordinates[3] else 0
    cycle = GradedCycle(c2, c1, c0)
    if graded_class_coordinates(interface, cycle) != coordinates:
        raise GradedCombinedError("the canonical graded cycle failed replay")
    return cycle


def pd_transport_cycle(interface: GradedInterface, payload) -> GradedCycle:
    payload = tuple(payload)
    if payload not in FULL_RESIDUALS:
        raise GradedCombinedError("PD transport needs a four-bit torus payload")
    c2 = interface.fundamental_mask if payload[0] else 0
    c1 = 0
    if payload[1]:
        c1 ^= _mask(interface.parent.duality.pd_beta)
    if payload[2]:
        c1 ^= _mask(interface.parent.duality.pd_alpha)
    c0 = interface.point_mask if payload[3] else 0
    cycle = GradedCycle(c2, c1, c0)
    if not graded_cycle_is_valid(interface, cycle):
        raise GradedCombinedError("the full Poincare-dual transport is not a cycle")
    if graded_class_coordinates(interface, cycle) != payload:
        raise GradedCombinedError("the full Poincare-dual class table drifted")
    return cycle


def _require_carrier(interface: GradedInterface, carrier: pm.CupCarrier) -> None:
    if (type(carrier) is not pm.CupCarrier
            or type(carrier.algebra) is not pm.PresentedRingF2
            or carrier.algebra.ring != interface.parent.algebra.ring):
        raise GradedCombinedError("the carrier needs the pinned torus algebra")


def graded_residual(interface: GradedInterface, carrier: pm.CupCarrier,
                    cycle: GradedCycle) -> tuple[int, int, int, int]:
    _require_carrier(interface, carrier)
    return _xor4(graded_class_coordinates(interface, cycle), _payload(carrier))


@dataclass(frozen=True)
class ZeroBoundaryWitness:
    """A 0-chain derivation by explicit boundaries of ambient edges."""

    fixture_name: str
    start_mask: int
    edges: tuple[int, ...]
    end_mask: int

    def verifies(self, interface: GradedInterface) -> bool:
        try:
            if self.fixture_name != interface.parent.fixture.name:
                return False
            width = len(interface.parent.fixture.vertices)
            _vector(width, self.start_mask)
            _vector(width, self.end_mask)
            if (tuple(sorted(set(self.edges))) != self.edges
                    or any(not 0 <= edge < len(interface.zero_boundary_masks)
                           for edge in self.edges)):
                return False
            running = self.start_mask
            for edge in self.edges:
                running ^= interface.zero_boundary_masks[edge]
            return running == self.end_mask
        except (GradedCombinedError, TypeError, ValueError):
            return False


def _zero_witness(interface: GradedInterface, start: int,
                  edges: tuple[int, ...]) -> ZeroBoundaryWitness:
    end = start
    for edge in edges:
        end ^= interface.zero_boundary_masks[edge]
    witness = ZeroBoundaryWitness(
        interface.parent.fixture.name, start, tuple(edges), end
    )
    if not witness.verifies(interface):
        raise GradedCombinedError("the zero-boundary witness failed replay")
    return witness


@dataclass(frozen=True)
class GradedStep:
    """One public arithmetic or degree-correct homological step."""

    kind: str
    carrier_before: pm.CupCarrier
    carrier_after: pm.CupCarrier
    start: GradedCycle
    end: GradedCycle
    arithmetic_move: pm.MoveCertificate | None
    degree: int | None
    rule_index: int | None
    residual: tuple[int, int, int, int]
    digest: str

    def _payload(self) -> tuple:
        return (
            self.kind, cr.carrier_key(self.carrier_before),
            cr.carrier_key(self.carrier_after), self.start.as_tuple(),
            self.end.as_tuple(),
            None if self.arithmetic_move is None else self.arithmetic_move.digest,
            self.degree, self.rule_index, self.residual,
        )

    def verifies(self, interface: GradedInterface) -> bool:
        try:
            _require_carrier(interface, self.carrier_before)
            _require_carrier(interface, self.carrier_after)
            if self.residual not in FULL_RESIDUALS:
                return False
            if self.kind == "arithmetic":
                if (self.arithmetic_move is None or self.degree is not None
                        or self.rule_index is not None):
                    return False
                move = self.arithmetic_move
                if not move.verifies(interface.parent.algebra):
                    return False
                if cr.carrier_key(self.carrier_before) != cr.carrier_key(
                        _move_before(interface.parent.algebra, move)):
                    return False
                if cr.carrier_key(self.carrier_after) != cr.carrier_key(
                        _move_after(interface.parent.algebra, move)):
                    return False
                if self.end != self.start.xor(
                        pd_transport_cycle(interface, move.defect)):
                    return False
            elif self.kind == "homological":
                if self.arithmetic_move is not None:
                    return False
                if cr.carrier_key(self.carrier_before) != cr.carrier_key(
                        self.carrier_after):
                    return False
                if self.degree == 0:
                    masks = interface.zero_boundary_masks
                    if (type(self.rule_index) is not int
                            or not 0 <= self.rule_index < len(masks)):
                        return False
                    expected = GradedCycle(
                        self.start.c2_mask, self.start.c1_mask,
                        self.start.c0_mask ^ masks[self.rule_index],
                    )
                elif self.degree == 1:
                    masks = interface.one_boundary_masks
                    if (type(self.rule_index) is not int
                            or not 0 <= self.rule_index < len(masks)):
                        return False
                    expected = GradedCycle(
                        self.start.c2_mask,
                        self.start.c1_mask ^ masks[self.rule_index],
                        self.start.c0_mask,
                    )
                else:
                    return False
                if self.end != expected:
                    return False
            else:
                return False
            if not graded_cycle_is_valid(interface, self.start):
                return False
            if not graded_cycle_is_valid(interface, self.end):
                return False
            if graded_residual(
                    interface, self.carrier_before, self.start) != self.residual:
                return False
            if graded_residual(
                    interface, self.carrier_after, self.end) != self.residual:
                return False
            return _digest(self._payload()) == self.digest
        except (GradedCombinedError, cr.CombinedRewriteError,
                hl.HomologyLabelError, hr.HomologyRewriteError,
                pm.PhiMError, TypeError, ValueError):
            return False


def apply_arithmetic_move(interface: GradedInterface, carrier: pm.CupCarrier,
                          cycle: GradedCycle,
                          move: pm.MoveCertificate) -> GradedStep:
    _require_carrier(interface, carrier)
    if not move.verifies(interface.parent.algebra):
        raise GradedCombinedError("the arithmetic certificate does not replay")
    if cr.carrier_key(carrier) != cr.carrier_key(
            _move_before(interface.parent.algebra, move)):
        raise GradedCombinedError("the arithmetic move has another source")
    if not graded_cycle_is_valid(interface, cycle):
        raise GradedCombinedError("the arithmetic move needs a graded cycle")
    after = _move_after(interface.parent.algebra, move)
    step = GradedStep(
        kind="arithmetic", carrier_before=carrier, carrier_after=after,
        start=cycle, end=cycle.xor(pd_transport_cycle(interface, move.defect)),
        arithmetic_move=move, degree=None, rule_index=None,
        residual=graded_residual(interface, carrier, cycle), digest="pending",
    )
    step = replace(step, digest=_digest(step._payload()))
    if not step.verifies(interface):
        raise GradedCombinedError("the graded arithmetic step failed replay")
    return step


def apply_homological_move(interface: GradedInterface, carrier: pm.CupCarrier,
                           cycle: GradedCycle, degree: int,
                           rule_index: int) -> GradedStep:
    _require_carrier(interface, carrier)
    if not graded_cycle_is_valid(interface, cycle):
        raise GradedCombinedError("a homological move needs a graded cycle")
    if degree == 0:
        if type(rule_index) is not int or not 0 <= rule_index < 27:
            raise GradedCombinedError("unknown degree-zero edge rule")
        end = GradedCycle(
            cycle.c2_mask, cycle.c1_mask,
            cycle.c0_mask ^ interface.zero_boundary_masks[rule_index],
        )
    elif degree == 1:
        if type(rule_index) is not int or not 0 <= rule_index < 18:
            raise GradedCombinedError("unknown degree-one face rule")
        end = GradedCycle(
            cycle.c2_mask,
            cycle.c1_mask ^ interface.one_boundary_masks[rule_index],
            cycle.c0_mask,
        )
    elif degree == 2:
        raise GradedCombinedError(
            "a surface has no 3-cell boundary rule on 2-cycles"
        )
    else:
        raise GradedCombinedError("homological degree must be 0, 1, or 2")
    step = GradedStep(
        kind="homological", carrier_before=carrier, carrier_after=carrier,
        start=cycle, end=end, arithmetic_move=None, degree=degree,
        rule_index=rule_index,
        residual=graded_residual(interface, carrier, cycle), digest="pending",
    )
    step = replace(step, digest=_digest(step._payload()))
    if not step.verifies(interface):
        raise GradedCombinedError("the graded homological step failed replay")
    return step


@dataclass(frozen=True)
class GradedTransportWitness:
    """Full PD transport followed by explicit normalization in every degree."""

    move_index: int
    direction: str
    residual: tuple[int, int, int, int]
    start: GradedCycle
    transported: GradedCycle
    target: GradedCycle
    zero_witness: ZeroBoundaryWitness
    one_witness: hr.DerivationCertificate
    digest: str

    def _payload(self) -> tuple:
        return (
            self.move_index, self.direction, self.residual,
            self.start.as_tuple(), self.transported.as_tuple(),
            self.target.as_tuple(),
            self.zero_witness.fixture_name, self.zero_witness.start_mask,
            self.zero_witness.edges, self.zero_witness.end_mask,
            self.one_witness.fixture_name, self.one_witness.d1_digest,
            self.one_witness.start_mask, self.one_witness.faces,
            self.one_witness.end_mask,
        )

    def verifies(self, interface: GradedInterface,
                 parent_certificate: cr.CombinedRewriteCertificate) -> bool:
        try:
            facts = _oriented_facts(interface, parent_certificate)
            return _witness_verifies_fast(
                self, interface, parent_certificate, facts
            )
        except (GradedCombinedError, cr.CombinedRewriteError,
                hl.HomologyLabelError, hr.HomologyRewriteError,
                pm.PhiMError, TypeError, ValueError):
            return False


def _oriented_facts(interface: GradedInterface,
                    parent_certificate: cr.CombinedRewriteCertificate) -> dict:
    facts = {}
    fixture = interface.parent.fixture
    columns1, columns2 = fixture.as_chain_lists_f2()
    for pair in parent_certificate.arithmetic_pairs:
        for direction, move in (("forward", pair.forward),
                                ("reverse", pair.reverse)):
            before = _move_before(interface.parent.algebra, move)
            after = _move_after(interface.parent.algebra, move)
            phi_before = _payload(before)
            phi_after = _payload(after)
            defect = tuple(move.defect)
            if phi_after != _xor4(phi_before, defect):
                raise GradedCombinedError("the full arithmetic defect did not telescope")
            transport = pd_transport_cycle(interface, defect)
            canonical_defect = canonical_cycle(interface, defect)
            difference = transport.xor(canonical_defect)
            if difference.c2_mask != 0:
                raise GradedCombinedError("degree-two PD normalization needs a 3-cell")
            zero_solution = hl._f2_solve(
                columns1,
                _vector(len(fixture.vertices), difference.c0_mask),
            )
            one_solution = hl._f2_solve(
                columns2,
                _vector(len(fixture.edges), difference.c1_mask),
            )
            if zero_solution is None or one_solution is None:
                raise GradedCombinedError("a PD transport lacks a boundary normalization")
            zero_edges = tuple(i for i, bit in enumerate(zero_solution) if bit)
            one_faces = tuple(i for i, bit in enumerate(one_solution) if bit)
            facts[(pair.index, direction)] = (
                before, after, phi_before, phi_after, transport,
                zero_edges, one_faces,
            )
    return facts


def _witness_verifies_fast(witness: GradedTransportWitness,
                           interface: GradedInterface,
                           parent_certificate: cr.CombinedRewriteCertificate,
                           facts: dict) -> bool:
    try:
        if (not 0 <= witness.move_index < len(parent_certificate.arithmetic_pairs)
                or witness.direction not in ("forward", "reverse")
                or witness.residual not in FULL_RESIDUALS):
            return False
        before, after, phi_before, phi_after, transport, zero_edges, one_faces = (
            facts[(witness.move_index, witness.direction)]
        )
        expected_start = canonical_cycle(
            interface, _xor4(witness.residual, phi_before)
        )
        expected_target = canonical_cycle(
            interface, _xor4(witness.residual, phi_after)
        )
        if witness.start != expected_start or witness.target != expected_target:
            return False
        if witness.transported != witness.start.xor(transport):
            return False
        if witness.transported.c2_mask != witness.target.c2_mask:
            return False
        if not witness.zero_witness.verifies(interface):
            return False
        if (witness.zero_witness.start_mask != witness.transported.c0_mask
                or witness.zero_witness.end_mask != witness.target.c0_mask
                or witness.zero_witness.edges != zero_edges):
            return False
        if not witness.one_witness.verifies(interface.parent.fixture):
            return False
        if (witness.one_witness.start_mask != witness.transported.c1_mask
                or witness.one_witness.end_mask != witness.target.c1_mask
                or witness.one_witness.faces != one_faces):
            return False
        if graded_residual(interface, before, witness.start) != witness.residual:
            return False
        if graded_residual(
                interface, after, witness.transported) != witness.residual:
            return False
        return _digest(witness._payload()) == witness.digest
    except (GradedCombinedError, cr.CombinedRewriteError,
            hl.HomologyLabelError, hr.HomologyRewriteError,
            pm.PhiMError, KeyError, TypeError, ValueError):
        return False


def _transport_witness(interface, parent_certificate, facts, pair,
                       direction, residual) -> GradedTransportWitness:
    _, _, phi_before, phi_after, transport, zero_edges, one_faces = facts[
        (pair.index, direction)
    ]
    start = canonical_cycle(interface, _xor4(residual, phi_before))
    transported = start.xor(transport)
    target = canonical_cycle(interface, _xor4(residual, phi_after))
    zero_witness = _zero_witness(interface, transported.c0_mask, zero_edges)
    one_witness = hr.derive(
        interface.parent.fixture, transported.c1_mask, one_faces
    )
    witness = GradedTransportWitness(
        pair.index, direction, residual, start, transported, target,
        zero_witness, one_witness, "pending",
    )
    witness = replace(witness, digest=_digest(witness._payload()))
    if not _witness_verifies_fast(
            witness, interface, parent_certificate, facts):
        raise GradedCombinedError("a graded transport witness failed replay")
    return witness


def _zero_rewrite_profile(interface: GradedInterface) -> tuple:
    masks = interface.zero_boundary_masks
    states = tuple(range(1 << len(interface.parent.fixture.vertices)))
    transitions = involutions = peaks = joined = 0
    for state in states:
        for mask in masks:
            transitions += 1
            if state ^ mask ^ mask == state:
                involutions += 1
        for left, right in combinations(masks, 2):
            peaks += 1
            if state ^ left ^ right == state ^ right ^ left:
                joined += 1
    adjacency = {state: tuple(state ^ mask for mask in masks) for state in states}
    unseen = set(states)
    components = []
    while unseen:
        seed = min(unseen)
        unseen.remove(seed)
        frontier = [seed]
        members = []
        while frontier:
            state = frontier.pop()
            members.append(state)
            for neighbor in adjacency[state]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    frontier.append(neighbor)
        components.append(tuple(sorted(members)))
    components.sort()
    return (
        len(states), len(masks), transitions, involutions, peaks, joined,
        len(components), tuple(sorted(len(c) for c in components)),
        tuple(min(c) for c in components), _digest(components),
    )


def _quotient_profile(parent_certificate) -> tuple:
    carrier_count = parent_certificate.distinct_carriers
    adjacency = {
        (carrier, residual): set()
        for carrier in range(carrier_count) for residual in FULL_RESIDUALS
    }
    edges = 0
    for pair in parent_certificate.arithmetic_pairs:
        endpoint = pair.index + 1
        for residual in FULL_RESIDUALS:
            left, right = (0, residual), (endpoint, residual)
            adjacency[left].add(right)
            adjacency[right].add(left)
            edges += 1
    unseen = set(adjacency)
    components = []
    while unseen:
        seed = min(unseen)
        unseen.remove(seed)
        frontier = [seed]
        members = []
        while frontier:
            node = frontier.pop()
            members.append(node)
            for neighbor in adjacency[node]:
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    frontier.append(neighbor)
        components.append(tuple(sorted(members)))
    components.sort()
    return (
        len(adjacency), edges, len(components),
        tuple(sorted(len(component) for component in components)),
        _digest(components),
    )


def _rule_menu(interface: GradedInterface) -> tuple[tuple[int, int, GradedCycle], ...]:
    zero = tuple(
        (0, index, GradedCycle(0, 0, mask))
        for index, mask in enumerate(interface.zero_boundary_masks)
    )
    one = tuple(
        (1, index, GradedCycle(0, mask, 0))
        for index, mask in enumerate(interface.one_boundary_masks)
    )
    return zero + one


def _fast_class(interface: GradedInterface, cycle: GradedCycle,
                gamma_masks: tuple[int, int]) -> tuple[int, int, int, int]:
    """Class coordinates after closure and mask bounds were prevalidated.

    This is used only inside the exhaustive peak loop.  Rebuilding the two
    boundary matrices 453,600 times made the first correct implementation
    need minutes; linearity lets closure be checked once on the start,
    transport and rule generators, after which every XOR endpoint is a
    cycle.  The class itself is then two parity pairings plus H2/H0 parity.
    """
    if cycle.c2_mask == 0:
        h2 = 0
    elif cycle.c2_mask == interface.fundamental_mask:
        h2 = 1
    else:
        raise GradedCombinedError("prevalidated peak produced another 2-cycle")
    return (
        h2,
        (cycle.c1_mask & gamma_masks[0]).bit_count() & 1,
        (cycle.c1_mask & gamma_masks[1]).bit_count() & 1,
        cycle.c0_mask.bit_count() & 1,
    )


def _peak_profile(interface, parent_certificate, facts) -> tuple:
    rules = _rule_menu(interface)
    base = cr.combined_base_carrier(interface.parent)
    phi_base = _payload(base)
    gamma_masks = tuple(_mask(gamma)
                        for gamma in interface.parent.dual_cocycles.cocycles)
    if len(gamma_masks) != 2:
        raise GradedCombinedError("the torus needs two dual H1 cocycles")
    if any(not graded_cycle_is_valid(interface, rule) for _, _, rule in rules):
        raise GradedCombinedError("a homological rule vector is not a cycle")
    homology_count = homology_joined = 0
    type_counts = Counter()
    homology_hasher = sha256()
    for residual in FULL_RESIDUALS:
        start = canonical_cycle(interface, _xor4(residual, phi_base))
        if not graded_cycle_is_valid(interface, start):
            raise GradedCombinedError("a homology-peak start is not a cycle")
        for first, second in combinations(rules, 2):
            degree_pair = (first[0], second[0])
            type_counts[degree_pair] += 1
            homology_count += 1
            left = start.xor(first[2]).xor(second[2])
            right = start.xor(second[2]).xor(first[2])
            ok = (
                left == right
                and _xor4(_fast_class(interface, left, gamma_masks), phi_base)
                == residual
            )
            if ok:
                homology_joined += 1
            homology_hasher.update(
                repr((residual, first[:2], second[:2], left.as_tuple(), ok)).encode()
            )

    mixed_count = mixed_joined = 0
    mixed_hasher = sha256()
    for pair in parent_certificate.arithmetic_pairs:
        for direction in ("forward", "reverse"):
            _, _after, phi_before, phi_after, transport, _, _ = facts[
                (pair.index, direction)
            ]
            if not graded_cycle_is_valid(interface, transport):
                raise GradedCombinedError("an arithmetic transport is not a cycle")
            for residual in FULL_RESIDUALS:
                start = canonical_cycle(interface, _xor4(residual, phi_before))
                for degree, index, rule in rules:
                    mixed_count += 1
                    left = start.xor(rule).xor(transport)
                    right = start.xor(transport).xor(rule)
                    ok = (
                        left == right
                        and _xor4(
                            _fast_class(interface, left, gamma_masks), phi_after
                        ) == residual
                    )
                    if ok:
                        mixed_joined += 1
                    mixed_hasher.update(
                        repr((pair.index, direction, residual, degree, index,
                              left.as_tuple(), ok)).encode()
                    )
    return (
        homology_count, homology_joined, tuple(sorted(type_counts.items())),
        homology_hasher.hexdigest(), mixed_count, mixed_joined,
        mixed_hasher.hexdigest(),
    )


@dataclass(frozen=True)
class GradedCombinedCertificate:
    """Sealed finite certificate for the full graded surface interface."""

    parent_digest: str
    zero_profile: tuple
    two_state_count: int
    two_rule_count: int
    two_component_sizes: tuple[int, ...]
    factor_state_counts: tuple[int, int, int]
    factor_component_counts: tuple[int, int, int]
    factor_component_sizes: tuple[int, int, int]
    full_cycle_state_count: int
    full_residual_count: int
    witnesses: tuple[GradedTransportWitness, ...]
    nontrivial_zero_normalizations: int
    nontrivial_one_normalizations: int
    nontrivial_two_normalizations: int
    quotient_nodes: int
    quotient_edges: int
    quotient_components: int
    quotient_component_sizes: tuple[int, ...]
    quotient_digest: str
    homology_peak_count: int
    homology_peak_joined: int
    homology_peak_types: tuple
    homology_peak_digest: str
    mixed_peak_count: int
    mixed_peak_joined: int
    mixed_peak_digest: str
    digest: str

    def _payload(self) -> tuple:
        return (
            self.parent_digest, self.zero_profile, self.two_state_count,
            self.two_rule_count, self.two_component_sizes,
            self.factor_state_counts, self.factor_component_counts,
            self.factor_component_sizes, self.full_cycle_state_count,
            self.full_residual_count,
            tuple(witness.digest for witness in self.witnesses),
            self.nontrivial_zero_normalizations,
            self.nontrivial_one_normalizations,
            self.nontrivial_two_normalizations,
            self.quotient_nodes, self.quotient_edges,
            self.quotient_components, self.quotient_component_sizes,
            self.quotient_digest, self.homology_peak_count,
            self.homology_peak_joined, self.homology_peak_types,
            self.homology_peak_digest, self.mixed_peak_count,
            self.mixed_peak_joined, self.mixed_peak_digest,
        )

    def verifies(self, interface: GradedInterface) -> bool:
        try:
            if not interface.verifies() or _digest(self._payload()) != self.digest:
                return False
            parent = cr.certify_combined_rewrite()
            if self.parent_digest != parent.digest:
                return False
            expected_keys = {
                (index, direction, residual)
                for index in range(315)
                for direction in ("forward", "reverse")
                for residual in FULL_RESIDUALS
            }
            keys = {
                (w.move_index, w.direction, w.residual) for w in self.witnesses
            }
            if len(self.witnesses) != 10080 or keys != expected_keys:
                return False
            facts = _oriented_facts(interface, parent)
            if any(not _witness_verifies_fast(w, interface, parent, facts)
                   for w in self.witnesses):
                return False
            zero = _zero_rewrite_profile(interface)
            quotient = _quotient_profile(parent)
            peaks = _peak_profile(interface, parent, facts)
            return (
                self.zero_profile == zero
                and (self.two_state_count, self.two_rule_count,
                     self.two_component_sizes) == (2, 0, (1, 1))
                and self.factor_state_counts == (2, 1 << 19, 1 << 9)
                and self.factor_component_counts == (2, 4, 2)
                and self.factor_component_sizes == (1, 1 << 17, 1 << 8)
                and self.full_cycle_state_count == 1 << 29
                and self.full_residual_count == 16
                and self.nontrivial_zero_normalizations
                == sum(bool(w.zero_witness.edges) for w in self.witnesses)
                and self.nontrivial_one_normalizations
                == sum(bool(w.one_witness.faces) for w in self.witnesses)
                and self.nontrivial_two_normalizations == 0
                and (self.quotient_nodes, self.quotient_edges,
                     self.quotient_components, self.quotient_component_sizes,
                     self.quotient_digest) == quotient
                and (self.homology_peak_count, self.homology_peak_joined,
                     self.homology_peak_types, self.homology_peak_digest,
                     self.mixed_peak_count, self.mixed_peak_joined,
                     self.mixed_peak_digest) == peaks
                and (self.quotient_nodes, self.quotient_edges,
                     self.quotient_components, self.quotient_component_sizes)
                == (5056, 5040, 16, (316,) * 16)
                and (self.homology_peak_count, self.homology_peak_joined)
                == (15840, 15840)
                and (self.mixed_peak_count, self.mixed_peak_joined)
                == (453600, 453600)
            )
        except (GradedCombinedError, cr.CombinedRewriteError,
                hl.HomologyLabelError, hr.HomologyRewriteError,
                pm.PhiMError, TypeError, ValueError):
            return False


def _build_certificate(interface: GradedInterface) -> GradedCombinedCertificate:
    parent = cr.certify_combined_rewrite()
    facts = _oriented_facts(interface, parent)
    witnesses = tuple(
        _transport_witness(
            interface, parent, facts, pair, direction, residual
        )
        for pair in parent.arithmetic_pairs
        for direction in ("forward", "reverse")
        for residual in FULL_RESIDUALS
    )
    zero = _zero_rewrite_profile(interface)
    quotient = _quotient_profile(parent)
    peaks = _peak_profile(interface, parent, facts)
    certificate = GradedCombinedCertificate(
        parent_digest=parent.digest,
        zero_profile=zero,
        two_state_count=2,
        two_rule_count=0,
        two_component_sizes=(1, 1),
        factor_state_counts=(2, 1 << 19, 1 << 9),
        factor_component_counts=(2, 4, 2),
        factor_component_sizes=(1, 1 << 17, 1 << 8),
        full_cycle_state_count=1 << 29,
        full_residual_count=16,
        witnesses=witnesses,
        nontrivial_zero_normalizations=sum(
            bool(w.zero_witness.edges) for w in witnesses
        ),
        nontrivial_one_normalizations=sum(
            bool(w.one_witness.faces) for w in witnesses
        ),
        nontrivial_two_normalizations=0,
        quotient_nodes=quotient[0], quotient_edges=quotient[1],
        quotient_components=quotient[2], quotient_component_sizes=quotient[3],
        quotient_digest=quotient[4],
        homology_peak_count=peaks[0], homology_peak_joined=peaks[1],
        homology_peak_types=peaks[2], homology_peak_digest=peaks[3],
        mixed_peak_count=peaks[4], mixed_peak_joined=peaks[5],
        mixed_peak_digest=peaks[6], digest="pending",
    )
    return replace(certificate, digest=_digest(certificate._payload()))


@lru_cache(maxsize=1)
def certify_graded_combined() -> GradedCombinedCertificate:
    interface = graded_interface()
    certificate = _build_certificate(interface)
    if not certificate.verifies(interface):
        raise GradedCombinedError("the graded combined certificate failed replay")
    return certificate


def graded_combined_table() -> dict:
    certificate = certify_graded_combined()
    return {
        "parent_digest": certificate.parent_digest,
        "homological_rule_counts_by_degree": (27, 18, 0),
        "factor_state_counts": certificate.factor_state_counts,
        "factor_component_counts": certificate.factor_component_counts,
        "factor_component_sizes": certificate.factor_component_sizes,
        "full_cycle_state_count": certificate.full_cycle_state_count,
        "full_residual_count": certificate.full_residual_count,
        "zero_profile": certificate.zero_profile,
        "two_state_count": certificate.two_state_count,
        "two_rule_count": certificate.two_rule_count,
        "transport_witnesses": len(certificate.witnesses),
        "nontrivial_zero_normalizations":
            certificate.nontrivial_zero_normalizations,
        "nontrivial_one_normalizations":
            certificate.nontrivial_one_normalizations,
        "nontrivial_two_normalizations":
            certificate.nontrivial_two_normalizations,
        "quotient_nodes": certificate.quotient_nodes,
        "quotient_edges": certificate.quotient_edges,
        "quotient_components": certificate.quotient_components,
        "quotient_component_sizes": certificate.quotient_component_sizes,
        "homology_peaks": certificate.homology_peak_count,
        "homology_peaks_joined": certificate.homology_peak_joined,
        "homology_peak_types": certificate.homology_peak_types,
        "mixed_peaks": certificate.mixed_peak_count,
        "mixed_peaks_joined": certificate.mixed_peak_joined,
        "quotient_digest": certificate.quotient_digest,
        "homology_peak_digest": certificate.homology_peak_digest,
        "mixed_peak_digest": certificate.mixed_peak_digest,
        "digest": certificate.digest,
    }


def verifies_graded_combined_table(table: dict) -> bool:
    try:
        return type(table) is dict and table == graded_combined_table()
    except (GradedCombinedError, TypeError, ValueError):
        return False
