"""Typed composition of arithmetic moves and homological face pushes.

This module is the missing interface between the two previously certified
lineage-2 move families:

* :mod:`apoly.phi_m` changes a fully labelled arithmetic carrier ``K`` and
  records the cup-face defect ``Phi_M(K') + Phi_M(K)``;
* :mod:`apoly.homology_rewrite` changes an ambient ``F_2`` 1-cycle by
  ``Z -> Z + partial F``.

The ambient manifold is the frozen 3-by-3 torus.  A combined state is a
pair ``(K, Z)``.  Only the degree-one part of ``Phi_M`` is type-compatible
with an ambient 1-cycle, so an arithmetic move transports the cycle by

    ``Z' = Z + PD(defect_H1)``.

The preserved, explicitly typed residual is

    ``rho(K, Z) = [Z] + PD(Phi_M(K)_H1) in H_1(T^2; F_2)``.

Homological pushes preserve ``rho`` because they add boundaries; arithmetic
moves preserve it because their measured defect is exactly the change of
``Phi_M``.  The two move kinds commute on the nose.  This is a finite
interface certificate, not a global confluence theorem: arithmetic versus
arithmetic peaks remain the separate bounded P6 problem of Works 2-23--2-30.

The finite measurement uses one closed labelled torus carrier, every one of
its 18 stellar supports with all 16 possible new labels, every guarded edge
flip, and every inverse.  The quotient by face pushes retains an explicit
bounding-face witness for every oriented arithmetic transport and every one
of the four residuals.
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product

from apoly import homology_labels as hl
from apoly import homology_rewrite as hr
from apoly import phi_m as pm

__all__ = [
    "CombinedRewriteError",
    "CombinedInterface",
    "ArithmeticMovePair",
    "CombinedStep",
    "TransportWitness",
    "CombinedRewriteCertificate",
    "torus_combined_interface",
    "combined_base_carrier",
    "carrier_key",
    "h1_coordinates",
    "pd_h1_mask",
    "residual_coordinates",
    "apply_arithmetic_move",
    "apply_face_push",
    "certify_combined_rewrite",
    "combined_rewrite_table",
    "verifies_combined_rewrite_table",
]


class CombinedRewriteError(ValueError):
    """Fail-closed guard for the combined move interface."""


RESIDUALS = tuple(product((0, 1), repeat=2))


def _digest(payload) -> str:
    return sha256(
        json.dumps(payload, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def _xor2(left: tuple[int, int], right: tuple[int, int]) -> tuple[int, int]:
    return (left[0] ^ right[0], left[1] ^ right[1])


def _vector_mask(vector) -> int:
    mask = 0
    for index, bit in enumerate(vector):
        if bit:
            mask |= 1 << index
    return mask


def _mask_vector(width: int, mask: int) -> tuple[int, ...]:
    if type(mask) is not int or not 0 <= mask < (1 << width):
        raise CombinedRewriteError("cycle mask is out of range")
    return tuple(1 if mask & (1 << index) else 0 for index in range(width))


def carrier_key(carrier: pm.CupCarrier) -> tuple:
    """Name-independent identity of a carrier in the pinned torus algebra."""
    if type(carrier) is not pm.CupCarrier:
        raise CombinedRewriteError("a combined carrier must be a CupCarrier")
    return (carrier.vertices, carrier.face_tuple, carrier.labels, carrier.closed)


def _move_before(algebra: pm.PresentedRingF2,
                 move: pm.MoveCertificate) -> pm.CupCarrier:
    return pm.CupCarrier(
        algebra, move.name, move.vertices_before, move.faces_before,
        move.labels_before, move.closed,
    )


def _move_after(algebra: pm.PresentedRingF2,
                move: pm.MoveCertificate) -> pm.CupCarrier:
    return pm.CupCarrier(
        algebra, move.name + "'", move.vertices_after, move.faces_after,
        move.labels_after, move.closed,
    )


@dataclass(frozen=True)
class CombinedInterface:
    """The typed bridge data on the frozen torus fixture."""

    fixture: hl.SimplicialSurfaceFixture
    homology: hl.F2HomologyCertificate
    duality: pm.TorusPoincareDuality
    dual_cocycles: hr.DualCocycles
    algebra: pm.PresentedRingF2
    canonical_masks: tuple[tuple[tuple[int, int], int], ...]

    def verifies(self) -> bool:
        try:
            expected_ring = hl.torus_cohomology_f2()
            if self.fixture != hl.torus_grid(3):
                return False
            if (type(self.algebra) is not pm.PresentedRingF2
                    or self.algebra.ring != expected_ring):
                return False
            if not self.homology.verifies(self.fixture):
                return False
            if tuple(self.homology.betti) != (1, 2, 1):
                return False
            if not self.duality.verifies(self.fixture, self.homology):
                return False
            if not self.dual_cocycles.verifies(self.fixture, self.homology):
                return False
            table = dict(self.canonical_masks)
            if set(table) != set(RESIDUALS) or len(table) != 4:
                return False
            for coordinates, mask in table.items():
                if not hr.chain_is_cycle(self.fixture, mask):
                    return False
                if hr.class_coordinates(
                        self.fixture, self.dual_cocycles, mask) != coordinates:
                    return False
            z_a = hr.mask_of_edges(self.fixture, hl.row_loop(3, 0))
            z_b = hr.mask_of_edges(self.fixture, hl.col_loop(3, 0))
            return table == {
                (0, 0): 0, (1, 0): z_a, (0, 1): z_b,
                (1, 1): z_a ^ z_b,
            }
        except (hl.HomologyLabelError, hr.HomologyRewriteError,
                pm.PhiMError, CombinedRewriteError, TypeError, ValueError):
            return False

    def canonical_mask(self, coordinates: tuple[int, int]) -> int:
        try:
            return dict(self.canonical_masks)[tuple(coordinates)]
        except (KeyError, TypeError):
            raise CombinedRewriteError(
                f"unknown H_1 coordinates {coordinates!r}"
            ) from None


@lru_cache(maxsize=1)
def torus_combined_interface() -> CombinedInterface:
    fixture = hl.torus_grid(3)
    homology = hl.certify_homology_f2(
        fixture,
        (("a", hl.row_loop(3, 0)), ("b", hl.col_loop(3, 0))),
    )
    algebra = pm.torus_label_algebra()
    duality = pm.certify_torus_duality(fixture, 3, homology)
    dual = hr.dual_cocycles(fixture, homology)
    z_a = hr.mask_of_edges(fixture, hl.row_loop(3, 0))
    z_b = hr.mask_of_edges(fixture, hl.col_loop(3, 0))
    interface = CombinedInterface(
        fixture=fixture,
        homology=homology,
        duality=duality,
        dual_cocycles=dual,
        algebra=algebra,
        canonical_masks=(
            ((0, 0), 0), ((0, 1), z_b), ((1, 0), z_a),
            ((1, 1), z_a ^ z_b),
        ),
    )
    if not interface.verifies():
        raise CombinedRewriteError("the torus combined interface failed replay")
    return interface


def combined_base_carrier(
    interface: CombinedInterface | None = None,
) -> pm.CupCarrier:
    """The frozen closed arithmetic carrier used by the finite census.

    The nine labels deliberately include the unit, both degree-one
    generators, their sum, the top class, zero, and three inhomogeneous
    elements.  All sixteen ring elements remain available as stellar labels.
    """
    interface = torus_combined_interface() if interface is None else interface
    if not interface.verifies():
        raise CombinedRewriteError("the interface does not replay")
    labels = (
        (0, (1, 0, 0, 0)),       # 1
        (1, (0, 1, 0, 0)),       # beta
        (2, (0, 0, 1, 0)),       # alpha
        (3, (0, 1, 1, 0)),       # alpha + beta
        (4, (0, 0, 0, 1)),       # alpha beta
        (5, (0, 0, 0, 0)),       # 0
        (6, (1, 1, 0, 0)),       # 1 + beta
        (7, (1, 0, 1, 0)),       # 1 + alpha
        (8, (1, 0, 0, 1)),       # 1 + alpha beta
    )
    return pm.CupCarrier(
        interface.algebra, "combined torus carrier",
        interface.fixture.vertices, interface.fixture.triangles,
        labels, True,
    )


def _require_carrier_algebra(interface: CombinedInterface,
                             carrier: pm.CupCarrier) -> None:
    if (type(carrier.algebra) is not pm.PresentedRingF2
            or carrier.algebra.ring != interface.algebra.ring):
        raise CombinedRewriteError(
            "the carrier must use the pinned H^*(T^2; F_2) algebra"
        )


def h1_coordinates(interface: CombinedInterface, payload) -> tuple[int, int]:
    """Project a torus-ring payload to named ``H_1`` coordinates via PD.

    The frozen monomial order is ``(1, beta, alpha, alpha*beta)`` and the
    crossed duality is ``PD(beta)=z_a``, ``PD(alpha)=z_b``.  Thus entries
    one and two already are coordinates in the named ``(z_a,z_b)`` basis.
    """
    try:
        element = (payload if type(payload) is hl.QuotientMonomialAlgebraF2.Element
                   else interface.algebra.from_payload(tuple(payload)))
        if element.algebra != interface.algebra.ring:
            raise CombinedRewriteError("foreign torus-ring element")
        coefficients = tuple(element.coefficients)
    except (hl.HomologyLabelError, pm.PhiMError, TypeError, ValueError):
        raise CombinedRewriteError("malformed torus-ring payload") from None
    if len(coefficients) != 4:
        raise CombinedRewriteError("the torus-ring payload must have four entries")
    return (coefficients[1], coefficients[2])


def pd_h1_mask(interface: CombinedInterface, payload) -> int:
    """An explicit ambient cycle for ``PD(payload_H1)``."""
    beta, alpha = h1_coordinates(interface, payload)
    mask = 0
    if beta:
        mask ^= _vector_mask(interface.duality.pd_beta)
    if alpha:
        mask ^= _vector_mask(interface.duality.pd_alpha)
    if not hr.chain_is_cycle(interface.fixture, mask):
        raise CombinedRewriteError("the Poincare-dual transport is not a cycle")
    return mask


def residual_coordinates(interface: CombinedInterface, carrier: pm.CupCarrier,
                         cycle_mask: int) -> tuple[int, int]:
    """``[Z] + PD(Phi_M(K)_H1)`` in the named torus basis."""
    _require_carrier_algebra(interface, carrier)
    _mask_vector(len(interface.fixture.edges), cycle_mask)
    if not hr.chain_is_cycle(interface.fixture, cycle_mask):
        raise CombinedRewriteError("a combined state needs an ambient 1-cycle")
    cycle_class = hr.class_coordinates(
        interface.fixture, interface.dual_cocycles, cycle_mask
    )
    phi_class = h1_coordinates(
        interface, carrier.algebra.payload(carrier.phi_m())
    )
    return _xor2(cycle_class, phi_class)


@dataclass(frozen=True)
class CombinedStep:
    """One replayable step in the combined system.

    Exactly one payload is active: ``arithmetic_move`` transports the cycle
    by the Poincare dual of its projected defect, while ``face`` applies one
    ambient boundary push and leaves the arithmetic carrier fixed.
    """

    kind: str
    carrier_before: pm.CupCarrier
    carrier_after: pm.CupCarrier
    start_mask: int
    end_mask: int
    arithmetic_move: pm.MoveCertificate | None
    face: int | None
    residual: tuple[int, int]
    digest: str

    def _payload(self) -> tuple:
        return (
            self.kind, carrier_key(self.carrier_before),
            carrier_key(self.carrier_after), self.start_mask, self.end_mask,
            None if self.arithmetic_move is None else self.arithmetic_move.digest,
            self.face, self.residual,
        )

    def verifies(self, interface: CombinedInterface) -> bool:
        try:
            _require_carrier_algebra(interface, self.carrier_before)
            _require_carrier_algebra(interface, self.carrier_after)
            if self.residual not in RESIDUALS:
                return False
            if self.kind == "arithmetic":
                if self.arithmetic_move is None or self.face is not None:
                    return False
                move = self.arithmetic_move
                if not move.verifies(interface.algebra):
                    return False
                if carrier_key(self.carrier_before) != carrier_key(
                        _move_before(interface.algebra, move)):
                    return False
                if carrier_key(self.carrier_after) != carrier_key(
                        _move_after(interface.algebra, move)):
                    return False
                if self.end_mask != self.start_mask ^ pd_h1_mask(
                        interface, move.defect):
                    return False
            elif self.kind == "homological":
                if self.arithmetic_move is not None or type(self.face) is not int:
                    return False
                boundaries = hr.boundary_masks(interface.fixture)
                if not 0 <= self.face < len(boundaries):
                    return False
                if carrier_key(self.carrier_before) != carrier_key(self.carrier_after):
                    return False
                if self.end_mask != self.start_mask ^ boundaries[self.face]:
                    return False
            else:
                return False
            if not hr.chain_is_cycle(interface.fixture, self.start_mask):
                return False
            if not hr.chain_is_cycle(interface.fixture, self.end_mask):
                return False
            if residual_coordinates(
                    interface, self.carrier_before, self.start_mask
            ) != self.residual:
                return False
            if residual_coordinates(
                    interface, self.carrier_after, self.end_mask
            ) != self.residual:
                return False
            return _digest(self._payload()) == self.digest
        except (CombinedRewriteError, hl.HomologyLabelError,
                hr.HomologyRewriteError, pm.PhiMError,
                TypeError, ValueError):
            return False


def apply_arithmetic_move(
    interface: CombinedInterface, carrier: pm.CupCarrier, cycle_mask: int,
    move: pm.MoveCertificate,
) -> CombinedStep:
    """Apply a guarded arithmetic move with the typed PD transport."""
    _require_carrier_algebra(interface, carrier)
    if not move.verifies(interface.algebra):
        raise CombinedRewriteError("the arithmetic move certificate does not replay")
    if carrier_key(carrier) != carrier_key(_move_before(interface.algebra, move)):
        raise CombinedRewriteError("the arithmetic move has a different source carrier")
    if not hr.chain_is_cycle(interface.fixture, cycle_mask):
        raise CombinedRewriteError("the arithmetic transport must start at a cycle")
    after = _move_after(interface.algebra, move)
    end = cycle_mask ^ pd_h1_mask(interface, move.defect)
    step = CombinedStep(
        kind="arithmetic", carrier_before=carrier, carrier_after=after,
        start_mask=cycle_mask, end_mask=end, arithmetic_move=move, face=None,
        residual=residual_coordinates(interface, carrier, cycle_mask),
        digest="pending",
    )
    step = replace(step, digest=_digest(step._payload()))
    if not step.verifies(interface):
        raise CombinedRewriteError("the combined arithmetic step failed replay")
    return step


def apply_face_push(
    interface: CombinedInterface, carrier: pm.CupCarrier, cycle_mask: int,
    face: int,
) -> CombinedStep:
    """Apply one ambient torus face push while keeping ``K`` fixed."""
    _require_carrier_algebra(interface, carrier)
    boundaries = hr.boundary_masks(interface.fixture)
    if type(face) is not int or not 0 <= face < len(boundaries):
        raise CombinedRewriteError("unknown ambient face index")
    if not hr.chain_is_cycle(interface.fixture, cycle_mask):
        raise CombinedRewriteError("a face push must start at a cycle")
    step = CombinedStep(
        kind="homological", carrier_before=carrier, carrier_after=carrier,
        start_mask=cycle_mask, end_mask=cycle_mask ^ boundaries[face],
        arithmetic_move=None, face=face,
        residual=residual_coordinates(interface, carrier, cycle_mask),
        digest="pending",
    )
    step = replace(step, digest=_digest(step._payload()))
    if not step.verifies(interface):
        raise CombinedRewriteError("the combined homological step failed replay")
    return step


@dataclass(frozen=True)
class ArithmeticMovePair:
    """One arithmetic move and its guarded inverse."""

    index: int
    forward: pm.MoveCertificate
    reverse: pm.MoveCertificate

    def verifies(self, interface: CombinedInterface,
                 base: pm.CupCarrier) -> bool:
        try:
            if type(self.index) is not int or self.index < 0:
                return False
            if not self.forward.verifies(interface.algebra):
                return False
            if not self.reverse.verifies(interface.algebra):
                return False
            before = _move_before(interface.algebra, self.forward)
            middle = _move_after(interface.algebra, self.forward)
            reverse_before = _move_before(interface.algebra, self.reverse)
            reverse_after = _move_after(interface.algebra, self.reverse)
            if carrier_key(before) != carrier_key(base):
                return False
            if carrier_key(middle) != carrier_key(reverse_before):
                return False
            if carrier_key(reverse_after) != carrier_key(base):
                return False
            expected_reverse = "3-1" if self.forward.kind == "1-3" else "2-2"
            if self.reverse.kind != expected_reverse:
                return False
            if tuple(self.forward.defect) != tuple(self.reverse.defect):
                return False
            # Over F_2 the forward and inverse transports cancel exactly.
            return (pd_h1_mask(interface, self.forward.defect)
                    ^ pd_h1_mask(interface, self.reverse.defect)) == 0
        except (CombinedRewriteError, hl.HomologyLabelError,
                hr.HomologyRewriteError, pm.PhiMError, TypeError, ValueError):
            return False


def _arithmetic_pairs(interface: CombinedInterface,
                      base: pm.CupCarrier) -> tuple[ArithmeticMovePair, ...]:
    forward: list[pm.MoveCertificate] = []
    elements = tuple(interface.algebra.all_elements())
    for face in base.face_tuple:
        for new_label in elements:
            forward.append(pm.stellar_subdivide(base, face, new_label))
    for edge in base.edge_set():
        try:
            forward.append(pm.edge_flip(base, edge))
        except pm.PhiMError:
            # Guard refusals are part of enumeration; this fixture happens to
            # accept all 27 edges, a measured result asserted by the census.
            continue

    pairs = []
    for index, move in enumerate(forward):
        endpoint = _move_after(interface.algebra, move)
        if move.kind == "1-3":
            inverse = pm.vertex_remove(endpoint, move.descriptor[2])
        elif move.kind == "2-2":
            before_edges = set(pm.edges_from_faces(move.faces_before))
            after_edges = set(pm.edges_from_faces(move.faces_after))
            new_edges = tuple(sorted(after_edges - before_edges))
            if len(new_edges) != 1:
                raise CombinedRewriteError(
                    "a flip must introduce exactly one inverse diagonal"
                )
            inverse = pm.edge_flip(endpoint, new_edges[0])
        else:
            raise CombinedRewriteError("unexpected forward move kind")
        pair = ArithmeticMovePair(index, move, inverse)
        if not pair.verifies(interface, base):
            raise CombinedRewriteError(
                f"arithmetic move pair {index} failed inverse replay"
            )
        pairs.append(pair)
    return tuple(pairs)


@dataclass(frozen=True)
class TransportWitness:
    """Arithmetic transport followed by an explicit boundary normalization."""

    move_index: int
    direction: str
    residual: tuple[int, int]
    start_mask: int
    transported_mask: int
    target_mask: int
    normalization: hr.DerivationCertificate
    digest: str

    def _payload(self) -> tuple:
        return (
            self.move_index, self.direction, self.residual,
            self.start_mask, self.transported_mask, self.target_mask,
            self.normalization.fixture_name, self.normalization.d1_digest,
            self.normalization.start_mask, self.normalization.faces,
            self.normalization.end_mask,
        )

    def verifies(self, interface: CombinedInterface,
                 pairs: tuple[ArithmeticMovePair, ...]) -> bool:
        try:
            if not 0 <= self.move_index < len(pairs):
                return False
            pair = pairs[self.move_index]
            move = (pair.forward if self.direction == "forward"
                    else pair.reverse if self.direction == "reverse" else None)
            if move is None or self.residual not in RESIDUALS:
                return False
            before = _move_before(interface.algebra, move)
            after = _move_after(interface.algebra, move)
            phi_before = h1_coordinates(
                interface, before.algebra.payload(before.phi_m())
            )
            phi_after = h1_coordinates(
                interface, after.algebra.payload(after.phi_m())
            )
            defect = h1_coordinates(interface, move.defect)
            if phi_after != _xor2(phi_before, defect):
                return False
            expected_start = interface.canonical_mask(
                _xor2(self.residual, phi_before)
            )
            expected_target = interface.canonical_mask(
                _xor2(self.residual, phi_after)
            )
            if self.start_mask != expected_start or self.target_mask != expected_target:
                return False
            if self.transported_mask != self.start_mask ^ pd_h1_mask(
                    interface, move.defect):
                return False
            if not self.normalization.verifies(interface.fixture):
                return False
            if (self.normalization.start_mask != self.transported_mask
                    or self.normalization.end_mask != self.target_mask):
                return False
            if residual_coordinates(interface, before, self.start_mask) != self.residual:
                return False
            if residual_coordinates(interface, after, self.transported_mask) != self.residual:
                return False
            return _digest(self._payload()) == self.digest
        except (CombinedRewriteError, hl.HomologyLabelError,
                hr.HomologyRewriteError, pm.PhiMError, TypeError, ValueError):
            return False


def _oriented_facts(interface: CombinedInterface,
                    pairs: tuple[ArithmeticMovePair, ...]) -> dict:
    """Cache the carrier-level facts shared by four residual witnesses."""
    facts = {}
    for pair in pairs:
        for direction, move in (("forward", pair.forward),
                                ("reverse", pair.reverse)):
            before = _move_before(interface.algebra, move)
            after = _move_after(interface.algebra, move)
            phi_before = h1_coordinates(
                interface, before.algebra.payload(before.phi_m())
            )
            phi_after = h1_coordinates(
                interface, after.algebra.payload(after.phi_m())
            )
            defect = h1_coordinates(interface, move.defect)
            if phi_after != _xor2(phi_before, defect):
                raise CombinedRewriteError(
                    "the projected arithmetic defect failed telescoping"
                )
            facts[(pair.index, direction)] = (
                before, after, phi_before, phi_after,
                pd_h1_mask(interface, move.defect),
            )
    return facts


def _witness_verifies_fast(
    witness: TransportWitness,
    interface: CombinedInterface,
    pairs: tuple[ArithmeticMovePair, ...],
    facts: dict,
) -> bool:
    """Replay one witness with carrier computations shared per move."""
    try:
        if (not 0 <= witness.move_index < len(pairs)
                or witness.direction not in ("forward", "reverse")
                or witness.residual not in RESIDUALS):
            return False
        before, after, phi_before, phi_after, transport = facts[
            (witness.move_index, witness.direction)
        ]
        if witness.start_mask != interface.canonical_mask(
                _xor2(witness.residual, phi_before)):
            return False
        if witness.target_mask != interface.canonical_mask(
                _xor2(witness.residual, phi_after)):
            return False
        if witness.transported_mask != witness.start_mask ^ transport:
            return False
        if (not witness.normalization.verifies(interface.fixture)
                or witness.normalization.start_mask != witness.transported_mask
                or witness.normalization.end_mask != witness.target_mask):
            return False
        cycle_before = hr.class_coordinates(
            interface.fixture, interface.dual_cocycles, witness.start_mask
        )
        cycle_after = hr.class_coordinates(
            interface.fixture, interface.dual_cocycles,
            witness.transported_mask,
        )
        if (_xor2(cycle_before, phi_before) != witness.residual
                or _xor2(cycle_after, phi_after) != witness.residual):
            return False
        return _digest(witness._payload()) == witness.digest
    except (CombinedRewriteError, hl.HomologyLabelError,
            hr.HomologyRewriteError, pm.PhiMError,
            KeyError, TypeError, ValueError):
        return False


def _transport_witness(interface: CombinedInterface,
                       pairs: tuple[ArithmeticMovePair, ...],
                       pair: ArithmeticMovePair, direction: str,
                       residual: tuple[int, int], facts: dict) -> TransportWitness:
    _, _, phi_before, phi_after, transport = facts[(pair.index, direction)]
    start = interface.canonical_mask(_xor2(residual, phi_before))
    transported = start ^ transport
    target = interface.canonical_mask(_xor2(residual, phi_after))
    difference = transported ^ target
    _, columns2 = interface.fixture.as_chain_lists_f2()
    filling = hl._f2_solve(
        columns2, _mask_vector(len(interface.fixture.edges), difference)
    )
    if filling is None:
        raise CombinedRewriteError(
            "transport and target have the same class but no boundary witness"
        )
    faces = tuple(index for index, bit in enumerate(filling) if bit)
    normalization = hr.derive(interface.fixture, transported, faces)
    witness = TransportWitness(
        move_index=pair.index, direction=direction, residual=residual,
        start_mask=start, transported_mask=transported, target_mask=target,
        normalization=normalization, digest="pending",
    )
    witness = replace(witness, digest=_digest(witness._payload()))
    if not _witness_verifies_fast(witness, interface, pairs, facts):
        raise CombinedRewriteError("a transport witness failed replay")
    return witness


@dataclass(frozen=True)
class CombinedRewriteCertificate:
    """Finite quotient and mixed-peak certificate for the combined system."""

    fixture_name: str
    d1_digest: str
    d2_digest: str
    base_phi: tuple[int, ...]
    arithmetic_pairs: tuple[ArithmeticMovePair, ...]
    transport_witnesses: tuple[TransportWitness, ...]
    forward_kind_counts: tuple[tuple[str, int], ...]
    reverse_kind_counts: tuple[tuple[str, int], ...]
    full_defect_histogram: tuple[tuple[tuple[int, ...], int], ...]
    h1_defect_histogram: tuple[tuple[tuple[int, int], int], ...]
    distinct_carriers: int
    quotient_nodes: int
    quotient_edges: int
    quotient_components: int
    quotient_component_sizes: tuple[int, ...]
    quotient_membership_digest: str
    nontrivial_normalizations: int
    homology_peak_count: int
    homology_peak_joined: int
    mixed_peak_count: int
    mixed_peak_joined: int
    mixed_peak_digest: str
    digest: str

    def _payload(self) -> tuple:
        return (
            self.fixture_name, self.d1_digest, self.d2_digest, self.base_phi,
            tuple((pair.index, pair.forward.digest, pair.reverse.digest)
                  for pair in self.arithmetic_pairs),
            tuple(witness.digest for witness in self.transport_witnesses),
            self.forward_kind_counts, self.reverse_kind_counts,
            self.full_defect_histogram, self.h1_defect_histogram,
            self.distinct_carriers, self.quotient_nodes, self.quotient_edges,
            self.quotient_components, self.quotient_component_sizes,
            self.quotient_membership_digest, self.nontrivial_normalizations,
            self.homology_peak_count, self.homology_peak_joined,
            self.mixed_peak_count, self.mixed_peak_joined,
            self.mixed_peak_digest,
        )

    def verifies(self, interface: CombinedInterface) -> bool:
        try:
            if not interface.verifies():
                return False
            if _digest(self._payload()) != self.digest:
                return False
            if (self.fixture_name != interface.fixture.name
                    or self.d1_digest != interface.fixture.boundary1().digest
                    or self.d2_digest != interface.fixture.boundary2().digest):
                return False
            base = combined_base_carrier(interface)
            if self.base_phi != tuple(interface.algebra.payload(base.phi_m())):
                return False
            if (len(self.arithmetic_pairs) != 315
                    or Counter(pair.forward.kind for pair in self.arithmetic_pairs)
                    != Counter({"1-3": 288, "2-2": 27})
                    or Counter(pair.reverse.kind for pair in self.arithmetic_pairs)
                    != Counter({"3-1": 288, "2-2": 27})):
                return False
            witness_keys = {
                (witness.move_index, witness.direction, witness.residual)
                for witness in self.transport_witnesses
            }
            expected_witness_keys = {
                (index, direction, residual)
                for index in range(315)
                for direction in ("forward", "reverse")
                for residual in RESIDUALS
            }
            if (len(self.transport_witnesses) != 2520
                    or witness_keys != expected_witness_keys):
                return False
            if any(pair.index != index
                   or not pair.verifies(interface, base)
                   for index, pair in enumerate(self.arithmetic_pairs)):
                return False
            facts = _oriented_facts(interface, self.arithmetic_pairs)
            if any(not _witness_verifies_fast(
                    witness, interface, self.arithmetic_pairs, facts)
                   for witness in self.transport_witnesses):
                return False
            forward_kinds = Counter(
                pair.forward.kind for pair in self.arithmetic_pairs
            )
            reverse_kinds = Counter(
                pair.reverse.kind for pair in self.arithmetic_pairs
            )
            full_histogram = Counter(
                tuple(pair.forward.defect) for pair in self.arithmetic_pairs
            )
            h1_histogram = Counter(
                h1_coordinates(interface, pair.forward.defect)
                for pair in self.arithmetic_pairs
            )
            quotient = _quotient_profile(base, self.arithmetic_pairs)
            peaks = _peak_profile(interface, self.arithmetic_pairs)
            return (
                self.forward_kind_counts == tuple(sorted(forward_kinds.items()))
                and self.reverse_kind_counts == tuple(sorted(reverse_kinds.items()))
                and self.full_defect_histogram == tuple(sorted(full_histogram.items()))
                and self.h1_defect_histogram == tuple(sorted(h1_histogram.items()))
                and (self.distinct_carriers, self.quotient_nodes,
                     self.quotient_edges, self.quotient_components,
                     self.quotient_component_sizes,
                     self.quotient_membership_digest) == quotient
                and self.nontrivial_normalizations == sum(
                    bool(witness.normalization.faces)
                    for witness in self.transport_witnesses
                )
                and (self.homology_peak_count, self.homology_peak_joined,
                     self.mixed_peak_count, self.mixed_peak_joined,
                     self.mixed_peak_digest) == peaks
                and self.h1_defect_histogram
                == (((0, 0), 155), ((0, 1), 51),
                    ((1, 0), 35), ((1, 1), 74))
                and len(self.full_defect_histogram) == 16
                and self.nontrivial_normalizations == 1280
                and (self.distinct_carriers, self.quotient_nodes,
                     self.quotient_edges, self.quotient_components,
                     self.quotient_component_sizes)
                == (316, 1264, 1260, 4, (316, 316, 316, 316))
                and (self.homology_peak_count, self.homology_peak_joined)
                == (612, 612)
                and (self.mixed_peak_count, self.mixed_peak_joined)
                == (45360, 45360)
            )
        except (CombinedRewriteError, hl.HomologyLabelError,
                hr.HomologyRewriteError, pm.PhiMError, TypeError, ValueError):
            return False


def _quotient_profile(base: pm.CupCarrier,
                      pairs: tuple[ArithmeticMovePair, ...]) -> tuple:
    keys = [carrier_key(base)] + [
        carrier_key(_move_after(base.algebra, pair.forward)) for pair in pairs
    ]
    if len(set(keys)) != len(keys):
        raise CombinedRewriteError("two arithmetic moves share an endpoint")
    # Nodes are (carrier index, residual); each arithmetic pair gives one
    # undirected edge from the base carrier to its endpoint in each layer.
    adjacency = {
        (carrier_index, residual): set()
        for carrier_index in range(len(keys)) for residual in RESIDUALS
    }
    edge_count = 0
    for pair in pairs:
        endpoint = pair.index + 1
        for residual in RESIDUALS:
            left, right = (0, residual), (endpoint, residual)
            adjacency[left].add(right)
            adjacency[right].add(left)
            edge_count += 1
    components = []
    unseen = set(adjacency)
    while unseen:
        seed = min(unseen)
        frontier = [seed]
        members = []
        unseen.remove(seed)
        while frontier:
            node = frontier.pop()
            members.append(node)
            for neighbor in sorted(adjacency[node]):
                if neighbor in unseen:
                    unseen.remove(neighbor)
                    frontier.append(neighbor)
        components.append(tuple(sorted(members)))
    components.sort()
    return (
        len(keys), len(adjacency), edge_count, len(components),
        tuple(sorted(len(component) for component in components)),
        _digest(components),
    )


def _peak_profile(interface: CombinedInterface,
                  pairs: tuple[ArithmeticMovePair, ...]) -> tuple:
    boundaries = hr.boundary_masks(interface.fixture)
    homology_count = homology_joined = 0
    for residual in RESIDUALS:
        start = interface.canonical_mask(residual)
        for first, second in combinations(range(len(boundaries)), 2):
            homology_count += 1
            left = start ^ boundaries[first] ^ boundaries[second]
            right = start ^ boundaries[second] ^ boundaries[first]
            if left == right and hr.chain_is_cycle(interface.fixture, left):
                homology_joined += 1

    rows = []
    mixed_count = mixed_joined = 0
    for pair in pairs:
        for direction, move in (("forward", pair.forward),
                                ("reverse", pair.reverse)):
            before = _move_before(interface.algebra, move)
            phi_before = h1_coordinates(
                interface, before.algebra.payload(before.phi_m())
            )
            phi_after = _xor2(
                phi_before, h1_coordinates(interface, move.defect)
            )
            transport = pd_h1_mask(interface, move.defect)
            for residual in RESIDUALS:
                start = interface.canonical_mask(_xor2(residual, phi_before))
                for face, boundary in enumerate(boundaries):
                    mixed_count += 1
                    # push then arithmetic versus arithmetic then push
                    left = (start ^ boundary) ^ transport
                    right = (start ^ transport) ^ boundary
                    joined = (
                        left == right
                        and hr.chain_is_cycle(interface.fixture, start ^ boundary)
                        and hr.chain_is_cycle(interface.fixture, start ^ transport)
                        and hr.chain_is_cycle(interface.fixture, left)
                        and _xor2(
                            hr.class_coordinates(
                                interface.fixture, interface.dual_cocycles, left
                            ), phi_after
                        ) == residual
                    )
                    if joined:
                        mixed_joined += 1
                    rows.append((pair.index, direction, residual, face, left, joined))
    return (
        homology_count, homology_joined, mixed_count, mixed_joined,
        _digest(rows),
    )


def _build_certificate(interface: CombinedInterface) -> CombinedRewriteCertificate:
    base = combined_base_carrier(interface)
    pairs = _arithmetic_pairs(interface, base)
    facts = _oriented_facts(interface, pairs)
    witnesses = tuple(
        _transport_witness(
            interface, pairs, pair, direction, residual, facts
        )
        for pair in pairs
        for direction in ("forward", "reverse")
        for residual in RESIDUALS
    )
    for expected_index, pair in enumerate(pairs):
        if pair.index != expected_index:
            raise CombinedRewriteError("arithmetic pair indices are not contiguous")
    for witness in witnesses:
        if not _witness_verifies_fast(witness, interface, pairs, facts):
            raise CombinedRewriteError("transport witness replay drifted")

    forward_kinds = Counter(pair.forward.kind for pair in pairs)
    reverse_kinds = Counter(pair.reverse.kind for pair in pairs)
    full_histogram = Counter(tuple(pair.forward.defect) for pair in pairs)
    h1_histogram = Counter(
        h1_coordinates(interface, pair.forward.defect) for pair in pairs
    )
    quotient = _quotient_profile(base, pairs)
    peaks = _peak_profile(interface, pairs)
    certificate = CombinedRewriteCertificate(
        fixture_name=interface.fixture.name,
        d1_digest=interface.fixture.boundary1().digest,
        d2_digest=interface.fixture.boundary2().digest,
        base_phi=tuple(interface.algebra.payload(base.phi_m())),
        arithmetic_pairs=pairs,
        transport_witnesses=witnesses,
        forward_kind_counts=tuple(sorted(forward_kinds.items())),
        reverse_kind_counts=tuple(sorted(reverse_kinds.items())),
        full_defect_histogram=tuple(sorted(full_histogram.items())),
        h1_defect_histogram=tuple(sorted(h1_histogram.items())),
        distinct_carriers=quotient[0],
        quotient_nodes=quotient[1],
        quotient_edges=quotient[2],
        quotient_components=quotient[3],
        quotient_component_sizes=quotient[4],
        quotient_membership_digest=quotient[5],
        nontrivial_normalizations=sum(
            bool(witness.normalization.faces) for witness in witnesses
        ),
        homology_peak_count=peaks[0],
        homology_peak_joined=peaks[1],
        mixed_peak_count=peaks[2],
        mixed_peak_joined=peaks[3],
        mixed_peak_digest=peaks[4],
        digest="pending",
    )
    return replace(certificate, digest=_digest(certificate._payload()))


@lru_cache(maxsize=1)
def certify_combined_rewrite() -> CombinedRewriteCertificate:
    interface = torus_combined_interface()
    certificate = _build_certificate(interface)
    if not certificate.verifies(interface):
        raise CombinedRewriteError("the combined rewrite certificate failed replay")
    return certificate


def combined_rewrite_table() -> dict:
    certificate = certify_combined_rewrite()
    return {
        "fixture": certificate.fixture_name,
        "base_phi": certificate.base_phi,
        "forward_kind_counts": certificate.forward_kind_counts,
        "reverse_kind_counts": certificate.reverse_kind_counts,
        "arithmetic_pairs": len(certificate.arithmetic_pairs),
        "oriented_arithmetic_moves": 2 * len(certificate.arithmetic_pairs),
        "full_defect_histogram": certificate.full_defect_histogram,
        "h1_defect_histogram": certificate.h1_defect_histogram,
        "transport_witnesses": len(certificate.transport_witnesses),
        "nontrivial_normalizations": certificate.nontrivial_normalizations,
        "distinct_carriers": certificate.distinct_carriers,
        "quotient_nodes": certificate.quotient_nodes,
        "quotient_edges": certificate.quotient_edges,
        "quotient_components": certificate.quotient_components,
        "quotient_component_sizes": certificate.quotient_component_sizes,
        "residual_classes": RESIDUALS,
        "homology_peaks": certificate.homology_peak_count,
        "homology_peaks_joined": certificate.homology_peak_joined,
        "mixed_peaks": certificate.mixed_peak_count,
        "mixed_peaks_joined": certificate.mixed_peak_joined,
        "quotient_membership_digest": certificate.quotient_membership_digest,
        "mixed_peak_digest": certificate.mixed_peak_digest,
        "digest": certificate.digest,
    }


def verifies_combined_rewrite_table(table: dict) -> bool:
    try:
        return type(table) is dict and table == combined_rewrite_table()
    except (CombinedRewriteError, TypeError, ValueError):
        return False
