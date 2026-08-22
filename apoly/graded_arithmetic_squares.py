"""Path lifting and support-disjoint arithmetic squares on the graded torus.

Work 2-32 constructed the complete degree-correct arithmetic/homological
interface on the frozen 3x3 torus, but deliberately omitted the
arithmetic/arithmetic peak family.  This module supplies the first bounded
piece of that family and extracts the reusable path identity behind it.

For any composable arithmetic path ``p`` with measured defects ``Delta_i``,

    Delta(p) = XOR_i Delta_i = Phi(end(p)) + Phi(start(p)),
    Z |-> Z + PD(Delta(p)).

The equality is checked from the path certificates and both endpoint values;
it is not an invariance claim for ``Phi``.  Consequently the full graded
residual is preserved at every intermediate carrier.

The finite square census uses exactly the 315 forward descriptors of Work
2-31/2-32.  An unordered pair generates a square only when its closed old-
vertex supports are disjoint and both two-move orders replay.  Fresh stellar
vertices are identified by their creating move.  Every square is lifted over
all sixteen residuals, and every lift is commuted with all 45 degree-correct
homological rules.

Stopping rule: root carrier, forward descriptors, two move orders, disjoint
closed supports.  Overlapping pairs, inverse-root pairs, deeper paths,
termination, completion and global confluence remain outside this module.
"""

from __future__ import annotations

import json
import struct
from collections import Counter
from dataclasses import dataclass, replace
from functools import lru_cache
from hashlib import sha256
from itertools import combinations

from apoly import combined_rewrite as cr
from apoly import graded_combined_rewrite as gr
from apoly import phi_m as pm

__all__ = [
    "GradedSquareError",
    "GradedArithmeticPath",
    "GradedPathLift",
    "SquareResidualWitness",
    "ArithmeticSquareRow",
    "GradedArithmeticSquareCertificate",
    "arithmetic_descriptors",
    "apply_descriptor",
    "descriptor_support",
    "certify_arithmetic_path",
    "lift_arithmetic_path",
    "measure_arithmetic_square",
    "certify_graded_arithmetic_squares",
    "graded_arithmetic_square_table",
    "verifies_graded_arithmetic_square_table",
]


class GradedSquareError(ValueError):
    """Fail-closed guard for graded path and square certificates."""


def _digest(payload) -> str:
    return sha256(
        json.dumps(payload, sort_keys=True, default=list).encode("utf-8")
    ).hexdigest()


def _xor4(*payloads) -> tuple[int, int, int, int]:
    out = [0, 0, 0, 0]
    for payload in payloads:
        if len(payload) != 4 or any(bit not in (0, 1) for bit in payload):
            raise GradedSquareError("a torus payload needs four F_2 bits")
        out = [left ^ right for left, right in zip(out, payload)]
    return tuple(out)


def _payload(carrier: pm.CupCarrier) -> tuple[int, int, int, int]:
    value = tuple(carrier.algebra.payload(carrier.phi_m()))
    if value not in gr.FULL_RESIDUALS:
        raise GradedSquareError("the carrier value left the pinned torus ring")
    return value


def _move_before(algebra, move: pm.MoveCertificate) -> pm.CupCarrier:
    return pm.CupCarrier(
        algebra, move.name, move.vertices_before, move.faces_before,
        move.labels_before, move.closed,
    )


def _move_after(algebra, move: pm.MoveCertificate) -> pm.CupCarrier:
    return pm.CupCarrier(
        algebra, move.name + "'", move.vertices_after, move.faces_after,
        move.labels_after, move.closed,
    )


def _carrier_digest(carrier: pm.CupCarrier) -> str:
    return _digest(cr.carrier_key(carrier))


def _cycle_tuple(cycle: gr.GradedCycle) -> tuple[int, int, int]:
    return cycle.as_tuple()


def _cycle_from_tuple(payload) -> gr.GradedCycle:
    try:
        return gr.GradedCycle(*tuple(payload))
    except (TypeError, ValueError):
        raise GradedSquareError("a graded cycle payload needs three masks") from None


def arithmetic_descriptors(
    parent: cr.CombinedRewriteCertificate | None = None,
) -> tuple[tuple, ...]:
    """Return the exact 315 Work-2-32 forward descriptors.

    Stellar descriptors intentionally omit the root-only fresh vertex id;
    applying the descriptor after another move allocates the next legal id.
    """
    parent = cr.certify_combined_rewrite() if parent is None else parent
    descriptors = []
    for pair in parent.arithmetic_pairs:
        move = pair.forward
        if move.kind == "1-3":
            descriptors.append(
                ("1-3", tuple(move.descriptor[1]), tuple(move.descriptor[3]))
            )
        elif move.kind == "2-2":
            descriptors.append(("2-2", tuple(move.descriptor[1])))
        else:
            raise GradedSquareError("the forward root menu contains another move kind")
    if len(descriptors) != 315 or len(set(descriptors)) != 315:
        raise GradedSquareError("the forward descriptor menu drifted")
    return tuple(descriptors)


def apply_descriptor(interface: gr.GradedInterface, carrier: pm.CupCarrier,
                     descriptor) -> pm.MoveCertificate:
    """Apply one semantic descriptor through the frozen guarded constructor."""
    descriptor = tuple(descriptor)
    try:
        if descriptor[0] == "1-3" and len(descriptor) == 3:
            face = tuple(descriptor[1])
            payload = tuple(descriptor[2])
            if payload not in gr.FULL_RESIDUALS:
                raise GradedSquareError("a stellar descriptor has another label")
            label = interface.parent.algebra.from_payload(payload)
            return pm.stellar_subdivide(carrier, face, label)
        if descriptor[0] == "2-2" and len(descriptor) == 2:
            return pm.edge_flip(carrier, tuple(descriptor[1]))
    except (IndexError, TypeError, pm.PhiMError) as exc:
        raise GradedSquareError("the descriptor failed its guarded move") from exc
    raise GradedSquareError("unknown arithmetic descriptor")


def descriptor_support(interface: gr.GradedInterface,
                       carrier: pm.CupCarrier, descriptor) -> tuple[int, ...]:
    """Closed old-vertex support of a legal arithmetic descriptor."""
    apply_descriptor(interface, carrier, descriptor)
    kind = descriptor[0]
    if kind == "1-3":
        support = set(descriptor[1])
    elif kind == "2-2":
        edge = set(descriptor[1])
        incident = [face for face in carrier.face_tuple if edge <= set(face)]
        support = {vertex for face in incident for vertex in face}
    else:
        raise GradedSquareError("unknown support kind")
    # The public move constructor already builds and replays its certificate.
    if not support:
        raise GradedSquareError("a support descriptor failed replay")
    return tuple(sorted(support))


@dataclass(frozen=True)
class GradedArithmeticPath:
    """A composable arithmetic path with its telescoping full-PD transport."""

    source: pm.CupCarrier
    moves: tuple[pm.MoveCertificate, ...]
    endpoint: pm.CupCarrier
    defects: tuple[tuple[int, int, int, int], ...]
    total_defect: tuple[int, int, int, int]
    total_transport: gr.GradedCycle
    digest: str

    def _payload(self) -> tuple:
        return (
            _carrier_digest(self.source),
            tuple(move.digest for move in self.moves),
            _carrier_digest(self.endpoint), self.defects, self.total_defect,
            _cycle_tuple(self.total_transport),
        )

    def verifies(self, interface: gr.GradedInterface) -> bool:
        try:
            if (not self.moves or self.digest != _digest(self._payload())
                    or any(not move.verifies(interface.parent.algebra)
                           for move in self.moves)):
                return False
            carriers = [_move_before(interface.parent.algebra, self.moves[0])]
            if cr.carrier_key(carriers[0]) != cr.carrier_key(self.source):
                return False
            for position, move in enumerate(self.moves):
                before = _move_before(interface.parent.algebra, move)
                after = _move_after(interface.parent.algebra, move)
                if cr.carrier_key(before) != cr.carrier_key(carriers[-1]):
                    return False
                if position and cr.carrier_key(before) != cr.carrier_key(
                        _move_after(interface.parent.algebra,
                                    self.moves[position - 1])):
                    return False
                carriers.append(after)
            if cr.carrier_key(carriers[-1]) != cr.carrier_key(self.endpoint):
                return False
            defects = tuple(tuple(move.defect) for move in self.moves)
            if self.defects != defects:
                return False
            total = _xor4(*defects)
            if self.total_defect != total:
                return False
            if _payload(self.endpoint) != _xor4(_payload(self.source), total):
                return False
            if self.total_transport != gr.pd_transport_cycle(interface, total):
                return False
            return gr.graded_class_coordinates(
                interface, self.total_transport
            ) == total
        except (GradedSquareError, gr.GradedCombinedError,
                cr.CombinedRewriteError, pm.PhiMError, TypeError, ValueError):
            return False


def _summarize_arithmetic_path(
    interface: gr.GradedInterface,
    source: pm.CupCarrier,
    moves,
) -> GradedArithmeticPath:
    """Build a path summary after its move constructors have replayed.

    The square census uses this form to avoid replaying both fresh move
    certificates once inside every row and then once again during the full
    certificate reconstruction.  Composition, endpoints, telescoping and PD
    transport are still checked here; the public constructor below adds the
    independent per-move semantic replay.
    """
    moves = tuple(moves)
    if not moves:
        raise GradedSquareError("an arithmetic path must contain a move")
    if cr.carrier_key(_move_before(interface.parent.algebra, moves[0])) != \
            cr.carrier_key(source):
        raise GradedSquareError("the first path move has another source")
    for first, second in zip(moves, moves[1:]):
        if cr.carrier_key(_move_after(interface.parent.algebra, first)) != \
                cr.carrier_key(_move_before(interface.parent.algebra, second)):
            raise GradedSquareError("the arithmetic path is not composable")
    defects = tuple(tuple(move.defect) for move in moves)
    total = _xor4(*defects)
    path = GradedArithmeticPath(
        source=source, moves=moves,
        endpoint=_move_after(interface.parent.algebra, moves[-1]),
        defects=defects, total_defect=total,
        total_transport=gr.pd_transport_cycle(interface, total),
        digest="pending",
    )
    path = replace(path, digest=_digest(path._payload()))
    if (_payload(path.endpoint) != _xor4(_payload(source), total)
            or path.total_transport != gr.pd_transport_cycle(interface, total)):
        raise GradedSquareError("the arithmetic path failed fast telescoping")
    return path


def certify_arithmetic_path(
    interface: gr.GradedInterface,
    source: pm.CupCarrier,
    moves,
) -> GradedArithmeticPath:
    path = _summarize_arithmetic_path(interface, source, moves)
    if not path.verifies(interface):
        raise GradedSquareError("the arithmetic path failed telescoping replay")
    return path


@dataclass(frozen=True)
class GradedPathLift:
    """One path acting on a graded cycle, retaining every intermediate."""

    path: GradedArithmeticPath
    start: gr.GradedCycle
    intermediates: tuple[gr.GradedCycle, ...]
    end: gr.GradedCycle
    residual: tuple[int, int, int, int]
    digest: str

    def _payload(self) -> tuple:
        return (
            self.path.digest, _cycle_tuple(self.start),
            tuple(_cycle_tuple(cycle) for cycle in self.intermediates),
            _cycle_tuple(self.end), self.residual,
        )

    def verifies(self, interface: gr.GradedInterface) -> bool:
        try:
            if (not self.path.verifies(interface)
                    or self.residual not in gr.FULL_RESIDUALS
                    or self.digest != _digest(self._payload())
                    or len(self.intermediates) != len(self.path.moves) + 1
                    or self.intermediates[0] != self.start
                    or self.intermediates[-1] != self.end):
                return False
            carriers = [self.path.source]
            running = self.start
            for index, move in enumerate(self.path.moves):
                running = running.xor(
                    gr.pd_transport_cycle(interface, tuple(move.defect))
                )
                if running != self.intermediates[index + 1]:
                    return False
                carriers.append(_move_after(interface.parent.algebra, move))
            if self.end != self.start.xor(self.path.total_transport):
                return False
            return all(
                gr.graded_residual(interface, carrier, cycle) == self.residual
                for carrier, cycle in zip(carriers, self.intermediates)
            )
        except (GradedSquareError, gr.GradedCombinedError,
                cr.CombinedRewriteError, pm.PhiMError, TypeError, ValueError):
            return False


def lift_arithmetic_path(interface: gr.GradedInterface,
                         path: GradedArithmeticPath,
                         start: gr.GradedCycle) -> GradedPathLift:
    if not path.verifies(interface) or not gr.graded_cycle_is_valid(interface, start):
        raise GradedSquareError("a path lift needs a certified path and cycle")
    residual = gr.graded_residual(interface, path.source, start)
    intermediates = [start]
    running = start
    for move in path.moves:
        running = running.xor(
            gr.pd_transport_cycle(interface, tuple(move.defect))
        )
        intermediates.append(running)
    lift = GradedPathLift(
        path, start, tuple(intermediates), running, residual, "pending"
    )
    lift = replace(lift, digest=_digest(lift._payload()))
    if not lift.verifies(interface):
        raise GradedSquareError("the graded path lift failed replay")
    return lift


def _endpoint_interchange(source, after_a, final_ab, after_b, final_ba) -> tuple:
    """Map AB to BA, fixing old vertices and matching births by creator."""
    old = set(source.vertices)
    surviving_ab = old & set(final_ab.vertices)
    surviving_ba = old & set(final_ba.vertices)
    if surviving_ab != surviving_ba:
        raise GradedSquareError("the branches retain different old vertices")
    mapping = {vertex: vertex for vertex in surviving_ab}
    born_a_ab = sorted(set(after_a.vertices) - old)
    born_b_ab = sorted(set(final_ab.vertices) - set(after_a.vertices))
    born_b_ba = sorted(set(after_b.vertices) - old)
    born_a_ba = sorted(set(final_ba.vertices) - set(after_b.vertices))
    if (len(born_a_ab) != len(born_a_ba)
            or len(born_b_ab) != len(born_b_ba)):
        raise GradedSquareError("the branches disagree on move births")
    mapping.update(zip(born_a_ab, born_a_ba))
    mapping.update(zip(born_b_ab, born_b_ba))
    if (set(mapping) != set(final_ab.vertices)
            or set(mapping.values()) != set(final_ba.vertices)):
        raise GradedSquareError("the endpoint interchange is not a bijection")
    return tuple(mapping[vertex] for vertex in final_ab.vertices)


def _is_labelled_isomorphism(source, target, mapping) -> bool:
    try:
        table = dict(zip(source.vertices, tuple(mapping)))
        if set(table.values()) != set(target.vertices):
            return False
        mapped_faces = tuple(sorted(
            pm.canonical_face(tuple(table[vertex] for vertex in face))
            for face in source.face_tuple
        ))
        if mapped_faces != target.face_tuple:
            return False
        source_labels = dict(source.labels)
        target_labels = dict(target.labels)
        return all(
            tuple(source_labels[vertex]) == tuple(target_labels[table[vertex]])
            for vertex in source.vertices
        )
    except (KeyError, TypeError, pm.PhiMError):
        return False


def _gamma_masks(interface: gr.GradedInterface) -> tuple[int, int]:
    masks = []
    for cocycle in interface.parent.dual_cocycles.cocycles:
        value = 0
        for index, bit in enumerate(cocycle):
            if bit:
                value |= 1 << index
        masks.append(value)
    if len(masks) != 2:
        raise GradedSquareError("the torus needs two dual cocycles")
    return tuple(masks)


def _fast_class(interface: gr.GradedInterface, cycle: gr.GradedCycle,
                gamma_masks) -> tuple[int, int, int, int]:
    if cycle.c2_mask == 0:
        h2 = 0
    elif cycle.c2_mask == interface.fundamental_mask:
        h2 = 1
    else:
        raise GradedSquareError("a lifted path produced another two-cycle")
    return (
        h2,
        (cycle.c1_mask & gamma_masks[0]).bit_count() & 1,
        (cycle.c1_mask & gamma_masks[1]).bit_count() & 1,
        cycle.c0_mask.bit_count() & 1,
    )


@dataclass(frozen=True)
class SquareResidualWitness:
    """Both path lifts plus explicit degree-wise branch normalization."""

    residual: tuple[int, int, int, int]
    start: gr.GradedCycle
    endpoint_ab: gr.GradedCycle
    endpoint_ba: gr.GradedCycle
    zero_edges: tuple[int, ...]
    one_faces: tuple[int, ...]
    two_equal: bool

    def as_tuple(self) -> tuple:
        return (
            self.residual, _cycle_tuple(self.start),
            _cycle_tuple(self.endpoint_ab), _cycle_tuple(self.endpoint_ba),
            self.zero_edges, self.one_faces, self.two_equal,
        )


@dataclass(frozen=True)
class ArithmeticSquareRow:
    """One compact, reconstructible arithmetic 2-cell over all residuals."""

    index: int
    move_indices: tuple[int, int]
    descriptors: tuple[tuple, tuple]
    supports: tuple[tuple[int, ...], tuple[int, ...]]
    kind: str
    path_ab_move_digests: tuple[str, str]
    path_ba_move_digests: tuple[str, str]
    path_ab_digest: str
    path_ba_digest: str
    source_digest: str
    endpoint_ab_digest: str
    endpoint_ba_digest: str
    endpoint_interchange: tuple[int, ...]
    endpoint_interchange_identity: bool
    branch_defects: tuple[tuple[int, int, int, int], ...]
    branch_transports: tuple[tuple[int, int, int], ...]
    total_defect_ab: tuple[int, int, int, int]
    total_defect_ba: tuple[int, int, int, int]
    total_transport: tuple[int, int, int]
    phi_nodes: tuple[tuple[int, int, int, int], ...]
    residual_witnesses: tuple[SquareResidualWitness, ...]
    digest: str

    def _payload(self) -> tuple:
        return (
            self.index, self.move_indices, self.descriptors, self.supports,
            self.kind, self.path_ab_move_digests,
            self.path_ba_move_digests, self.path_ab_digest,
            self.path_ba_digest, self.source_digest,
            self.endpoint_ab_digest, self.endpoint_ba_digest,
            self.endpoint_interchange, self.endpoint_interchange_identity,
            self.branch_defects, self.branch_transports,
            self.total_defect_ab, self.total_defect_ba,
            self.total_transport, self.phi_nodes,
            tuple(witness.as_tuple() for witness in self.residual_witnesses),
        )

    def verifies(self, interface: gr.GradedInterface,
                 parent: cr.CombinedRewriteCertificate) -> bool:
        try:
            if self.digest != _digest(self._payload()):
                return False
            descriptors = arithmetic_descriptors(parent)
            starts = _canonical_starts(interface)
            row = _measure_square(
                interface, parent, descriptors, self.index,
                self.move_indices[0], self.move_indices[1], starts,
                _gamma_masks(interface),
            )
            return row.digest == self.digest
        except (GradedSquareError, gr.GradedCombinedError,
                cr.CombinedRewriteError, pm.PhiMError, TypeError, ValueError):
            return False


@lru_cache(maxsize=1)
def _canonical_starts(interface: gr.GradedInterface | None = None) -> tuple:
    interface = gr.graded_interface() if interface is None else interface
    base = cr.combined_base_carrier(interface.parent)
    phi_base = _payload(base)
    return tuple(
        gr.canonical_cycle(interface, _xor4(residual, phi_base))
        for residual in gr.FULL_RESIDUALS
    )


def _residual_witnesses(interface, starts, gamma_masks, phi_final,
                        transport_ab, transport_ba):
    witnesses = []
    for residual, start in zip(gr.FULL_RESIDUALS, starts):
        endpoint_ab = start.xor(transport_ab)
        endpoint_ba = start.xor(transport_ba)
        difference = endpoint_ab.xor(endpoint_ba)
        # Equal total defect on the support-disjoint square makes every
        # normalization empty.  The three degree fields are still explicit.
        witness = SquareResidualWitness(
            residual=residual, start=start, endpoint_ab=endpoint_ab,
            endpoint_ba=endpoint_ba, zero_edges=(), one_faces=(),
            two_equal=endpoint_ab.c2_mask == endpoint_ba.c2_mask,
        )
        if (difference != gr.GradedCycle(0, 0, 0)
                or not witness.two_equal
                or _xor4(_fast_class(interface, endpoint_ab, gamma_masks),
                         phi_final) != residual
                or _xor4(_fast_class(interface, endpoint_ba, gamma_masks),
                         phi_final) != residual):
            raise GradedSquareError("a residual square lift failed normalization")
        witnesses.append(witness)
    return tuple(witnesses)


def _measure_square(interface, parent, descriptors, square_index,
                    index_a, index_b, starts, gamma_masks,
                    support_pair=None) -> ArithmeticSquareRow:
    if (type(index_a) is not int or type(index_b) is not int
            or not 0 <= index_a < index_b < len(descriptors)):
        raise GradedSquareError("a square needs ordered distinct move indices")
    base = cr.combined_base_carrier(interface.parent)
    descriptor_a, descriptor_b = descriptors[index_a], descriptors[index_b]
    if support_pair is None:
        support_a = descriptor_support(interface, base, descriptor_a)
        support_b = descriptor_support(interface, base, descriptor_b)
    else:
        support_a, support_b = support_pair
    if not set(support_a).isdisjoint(support_b):
        raise GradedSquareError("an arithmetic square needs disjoint supports")

    move_a = parent.arithmetic_pairs[index_a].forward
    move_b = parent.arithmetic_pairs[index_b].forward
    after_a = _move_after(interface.parent.algebra, move_a)
    after_b = _move_after(interface.parent.algebra, move_b)
    move_b_after_a = apply_descriptor(interface, after_a, descriptor_b)
    move_a_after_b = apply_descriptor(interface, after_b, descriptor_a)
    path_ab = _summarize_arithmetic_path(
        interface, base, (move_a, move_b_after_a)
    )
    path_ba = _summarize_arithmetic_path(
        interface, base, (move_b, move_a_after_b)
    )
    final_ab, final_ba = path_ab.endpoint, path_ba.endpoint
    interchange = _endpoint_interchange(
        base, after_a, final_ab, after_b, final_ba
    )
    if not _is_labelled_isomorphism(final_ab, final_ba, interchange):
        raise GradedSquareError("the two arithmetic branches lack an endpoint isomorphism")
    if _payload(final_ab) != _payload(final_ba):
        raise GradedSquareError("isomorphic square endpoints have different Phi")
    if path_ab.total_defect != path_ba.total_defect:
        raise GradedSquareError("the square branches have different total defects")
    if path_ab.total_transport != path_ba.total_transport:
        raise GradedSquareError("the square branches have different PD transports")

    branch_defects = (
        tuple(move_a.defect), tuple(move_b_after_a.defect),
        tuple(move_b.defect), tuple(move_a_after_b.defect),
    )
    branch_transports = tuple(
        _cycle_tuple(gr.pd_transport_cycle(interface, defect))
        for defect in branch_defects
    )
    witnesses = _residual_witnesses(
        interface, starts, gamma_masks, _payload(final_ab),
        path_ab.total_transport, path_ba.total_transport,
    )
    row = ArithmeticSquareRow(
        index=square_index, move_indices=(index_a, index_b),
        descriptors=(descriptor_a, descriptor_b),
        supports=(support_a, support_b),
        kind=f"{descriptor_a[0]}/{descriptor_b[0]}",
        path_ab_move_digests=(move_a.digest, move_b_after_a.digest),
        path_ba_move_digests=(move_b.digest, move_a_after_b.digest),
        path_ab_digest=path_ab.digest, path_ba_digest=path_ba.digest,
        source_digest=_carrier_digest(base),
        endpoint_ab_digest=_carrier_digest(final_ab),
        endpoint_ba_digest=_carrier_digest(final_ba),
        endpoint_interchange=interchange,
        endpoint_interchange_identity=interchange == final_ab.vertices,
        branch_defects=branch_defects,
        branch_transports=branch_transports,
        total_defect_ab=path_ab.total_defect,
        total_defect_ba=path_ba.total_defect,
        total_transport=_cycle_tuple(path_ab.total_transport),
        phi_nodes=(_payload(base), _payload(after_a), _payload(after_b),
                   _payload(final_ab)),
        residual_witnesses=witnesses, digest="pending",
    )
    return replace(row, digest=_digest(row._payload()))


def measure_arithmetic_square(interface: gr.GradedInterface,
                              index_a: int, index_b: int) -> ArithmeticSquareRow:
    parent = cr.certify_combined_rewrite()
    descriptors = arithmetic_descriptors(parent)
    independent = _independent_pairs(interface, parent, descriptors)
    try:
        square_index = independent.index((index_a, index_b))
    except ValueError:
        raise GradedSquareError("the requested root pair is not support-disjoint") \
            from None
    return _measure_square(
        interface, parent, descriptors, square_index, index_a, index_b,
        _canonical_starts(interface), _gamma_masks(interface),
    )


def _independent_pairs(interface, parent, descriptors) -> tuple[tuple[int, int], ...]:
    base = cr.combined_base_carrier(interface.parent)
    supports = tuple(
        descriptor_support(interface, base, descriptor)
        for descriptor in descriptors
    )
    return tuple(
        (left, right) for left, right in combinations(range(len(descriptors)), 2)
        if set(supports[left]).isdisjoint(supports[right])
    )


def _enumerate_rows(interface, parent, descriptors):
    base = cr.combined_base_carrier(interface.parent)
    supports = tuple(
        descriptor_support(interface, base, descriptor)
        for descriptor in descriptors
    )
    independent = tuple(
        (left, right) for left, right in combinations(range(len(descriptors)), 2)
        if set(supports[left]).isdisjoint(supports[right])
    )
    starts = _canonical_starts(interface)
    gamma_masks = _gamma_masks(interface)
    rows = tuple(
        _measure_square(
            interface, parent, descriptors, square_index, left, right,
            starts, gamma_masks, (supports[left], supports[right]),
        )
        for square_index, (left, right) in enumerate(independent)
    )
    return independent, rows


def _rule_menu(interface) -> tuple[tuple[int, int, gr.GradedCycle], ...]:
    zero = tuple(
        (0, index, gr.GradedCycle(0, 0, mask))
        for index, mask in enumerate(interface.zero_boundary_masks)
    )
    one = tuple(
        (1, index, gr.GradedCycle(0, mask, 0))
        for index, mask in enumerate(interface.one_boundary_masks)
    )
    rules = zero + one
    if len(rules) != 45 or any(
            not gr.graded_cycle_is_valid(interface, rule)
            for _, _, rule in rules):
        raise GradedSquareError("the degree-correct rule menu drifted")
    return rules


def _interaction_profile(interface, rows) -> tuple:
    rules = _rule_menu(interface)
    gamma_masks = _gamma_masks(interface)
    count = joined = 0
    type_counts = Counter()
    hasher = sha256()
    for row in rows:
        transports = tuple(_cycle_from_tuple(value)
                           for value in row.branch_transports)
        transport_a, transport_b_after_a, transport_b, transport_a_after_b = (
            transports
        )
        phi_source, phi_a, phi_b, phi_final = row.phi_nodes
        for residual_index, witness in enumerate(row.residual_witnesses):
            start = witness.start
            residual = witness.residual
            if residual != residual_index_to_value(residual_index):
                raise GradedSquareError("a square witness changed residual order")
            for degree, rule_index, rule in rules:
                count += 1
                type_counts[(row.kind, degree)] += 1
                source_top = start.xor(rule)
                a_left = source_top.xor(transport_a)
                a_right = start.xor(transport_a).xor(rule)
                b_left = source_top.xor(transport_b)
                b_right = start.xor(transport_b).xor(rule)
                final_ab = a_left.xor(transport_b_after_a)
                final_ba = b_left.xor(transport_a_after_b)
                final_right = witness.endpoint_ab.xor(rule)
                ok = (
                    a_left == a_right and b_left == b_right
                    and final_ab == final_ba == final_right
                    and _xor4(_fast_class(interface, source_top, gamma_masks),
                              phi_source) == residual
                    and _xor4(_fast_class(interface, a_left, gamma_masks),
                              phi_a) == residual
                    and _xor4(_fast_class(interface, b_left, gamma_masks),
                              phi_b) == residual
                    and _xor4(_fast_class(interface, final_ab, gamma_masks),
                              phi_final) == residual
                )
                if ok:
                    joined += 1
                hasher.update(struct.pack(
                    ">HBBBBIII?", row.index, residual_index, degree,
                    rule_index, 0, final_ab.c2_mask, final_ab.c1_mask,
                    final_ab.c0_mask, ok,
                ))
    return count, joined, tuple(sorted(type_counts.items())), hasher.hexdigest()


def residual_index_to_value(index: int) -> tuple[int, int, int, int]:
    if type(index) is not int or not 0 <= index < len(gr.FULL_RESIDUALS):
        raise GradedSquareError("unknown residual index")
    return gr.FULL_RESIDUALS[index]


@dataclass(frozen=True)
class GradedArithmeticSquareCertificate:
    parent_graded_digest: str
    parent_arithmetic_digest: str
    descriptor_count: int
    unordered_pair_count: int
    independent_pair_count: int
    overlapping_pair_count: int
    independent_kind_counts: tuple
    overlapping_kind_counts: tuple
    rows: tuple[ArithmeticSquareRow, ...]
    endpoint_identity_count: int
    endpoint_creator_swap_count: int
    total_defect_profile: tuple
    residual_lift_count: int
    nonempty_zero_normalizations: int
    nonempty_one_normalizations: int
    nontrivial_two_normalizations: int
    interaction_count: int
    interaction_joined: int
    interaction_type_counts: tuple
    interaction_digest: str
    rows_digest: str
    digest: str

    def _payload(self) -> tuple:
        return (
            self.parent_graded_digest, self.parent_arithmetic_digest,
            self.descriptor_count, self.unordered_pair_count,
            self.independent_pair_count, self.overlapping_pair_count,
            self.independent_kind_counts, self.overlapping_kind_counts,
            tuple(row.digest for row in self.rows),
            self.endpoint_identity_count, self.endpoint_creator_swap_count,
            self.total_defect_profile, self.residual_lift_count,
            self.nonempty_zero_normalizations,
            self.nonempty_one_normalizations,
            self.nontrivial_two_normalizations,
            self.interaction_count, self.interaction_joined,
            self.interaction_type_counts, self.interaction_digest,
            self.rows_digest,
        )

    def verifies(self, interface: gr.GradedInterface) -> bool:
        try:
            if self.digest != _digest(self._payload()):
                return False
            graded_parent = gr.certify_graded_combined()
            arithmetic_parent = cr.certify_combined_rewrite()
            if (self.parent_graded_digest != graded_parent.digest
                    or self.parent_arithmetic_digest != arithmetic_parent.digest):
                return False
            descriptors = arithmetic_descriptors(arithmetic_parent)
            base = cr.combined_base_carrier(interface.parent)
            supports = tuple(
                descriptor_support(interface, base, descriptor)
                for descriptor in descriptors
            )
            independent = tuple(
                (left, right)
                for left, right in combinations(range(len(descriptors)), 2)
                if set(supports[left]).isdisjoint(supports[right])
            )
            if len(self.rows) != len(independent):
                return False
            starts = _canonical_starts(interface)
            gamma_masks = _gamma_masks(interface)
            rebuilt_digests = []
            for square_index, (left, right) in enumerate(independent):
                expected = self.rows[square_index]
                if expected.digest != _digest(expected._payload()):
                    return False
                rebuilt = _measure_square(
                    interface, arithmetic_parent, descriptors, square_index,
                    left, right, starts, gamma_masks,
                    (supports[left], supports[right]),
                )
                if expected.digest != rebuilt.digest:
                    return False
                rebuilt_digests.append(rebuilt.digest)
            rows = self.rows
            interactions = _interaction_profile(interface, rows)
            all_pairs = len(descriptors) * (len(descriptors) - 1) // 2
            independent_kinds = Counter(row.kind for row in rows)
            total_pair_kinds = Counter()
            for left, right in combinations(range(len(descriptors)), 2):
                total_pair_kinds[
                    f"{descriptors[left][0]}/{descriptors[right][0]}"
                ] += 1
            overlap_kinds = total_pair_kinds - independent_kinds
            zero_nonempty = sum(
                bool(witness.zero_edges) for row in rows
                for witness in row.residual_witnesses
            )
            one_nonempty = sum(
                bool(witness.one_faces) for row in rows
                for witness in row.residual_witnesses
            )
            two_nontrivial = sum(
                not witness.two_equal for row in rows
                for witness in row.residual_witnesses
            )
            return (
                self.descriptor_count == len(descriptors) == 315
                and self.unordered_pair_count == all_pairs == 49455
                and self.independent_pair_count == len(independent) == len(rows)
                == 12384
                and self.overlapping_pair_count == all_pairs - len(rows) == 37071
                and self.independent_kind_counts
                == tuple(sorted(independent_kinds.items()))
                == (("1-3/1-3", 11520), ("1-3/2-2", 864))
                and self.overlapping_kind_counts
                == tuple(sorted(overlap_kinds.items()))
                == (("1-3/1-3", 29808), ("1-3/2-2", 6912),
                    ("2-2/2-2", 351))
                and tuple(row.digest for row in self.rows)
                == tuple(rebuilt_digests)
                and self.rows_digest == _digest(tuple(rebuilt_digests))
                and self.endpoint_identity_count
                == sum(row.endpoint_interchange_identity for row in rows) == 864
                and self.endpoint_creator_swap_count
                == sum(not row.endpoint_interchange_identity for row in rows)
                == 11520
                and self.total_defect_profile
                == tuple(sorted(Counter(row.total_defect_ab for row in rows).items()))
                and self.residual_lift_count
                == sum(len(row.residual_witnesses) for row in rows) == 198144
                and (self.nonempty_zero_normalizations,
                     self.nonempty_one_normalizations,
                     self.nontrivial_two_normalizations)
                == (zero_nonempty, one_nonempty, two_nontrivial) == (0, 0, 0)
                and (self.interaction_count, self.interaction_joined,
                     self.interaction_type_counts, self.interaction_digest)
                == interactions
                and (self.interaction_count, self.interaction_joined)
                == (8916480, 8916480)
            )
        except (GradedSquareError, gr.GradedCombinedError,
                cr.CombinedRewriteError, pm.PhiMError, TypeError, ValueError):
            return False


def _build_certificate(interface, seal=True, interactions=None) \
        -> GradedArithmeticSquareCertificate:
    graded_parent = gr.certify_graded_combined()
    arithmetic_parent = cr.certify_combined_rewrite()
    if graded_parent.parent_digest != arithmetic_parent.digest:
        raise GradedSquareError("the graded and arithmetic parent digests disagree")
    descriptors = arithmetic_descriptors(arithmetic_parent)
    independent, rows = _enumerate_rows(interface, arithmetic_parent, descriptors)
    all_pairs = len(descriptors) * (len(descriptors) - 1) // 2
    independent_kinds = Counter(row.kind for row in rows)
    total_pair_kinds = Counter()
    for left, right in combinations(range(len(descriptors)), 2):
        total_pair_kinds[f"{descriptors[left][0]}/{descriptors[right][0]}"] += 1
    overlap_kinds = total_pair_kinds - independent_kinds
    interactions = (
        _interaction_profile(interface, rows)
        if interactions is None else interactions
    )
    certificate = GradedArithmeticSquareCertificate(
        parent_graded_digest=graded_parent.digest,
        parent_arithmetic_digest=arithmetic_parent.digest,
        descriptor_count=len(descriptors), unordered_pair_count=all_pairs,
        independent_pair_count=len(independent),
        overlapping_pair_count=all_pairs - len(independent),
        independent_kind_counts=tuple(sorted(independent_kinds.items())),
        overlapping_kind_counts=tuple(sorted(overlap_kinds.items())),
        rows=rows,
        endpoint_identity_count=sum(
            row.endpoint_interchange_identity for row in rows
        ),
        endpoint_creator_swap_count=sum(
            not row.endpoint_interchange_identity for row in rows
        ),
        total_defect_profile=tuple(sorted(
            Counter(row.total_defect_ab for row in rows).items()
        )),
        residual_lift_count=sum(len(row.residual_witnesses) for row in rows),
        nonempty_zero_normalizations=sum(
            bool(witness.zero_edges) for row in rows
            for witness in row.residual_witnesses
        ),
        nonempty_one_normalizations=sum(
            bool(witness.one_faces) for row in rows
            for witness in row.residual_witnesses
        ),
        nontrivial_two_normalizations=sum(
            not witness.two_equal for row in rows
            for witness in row.residual_witnesses
        ),
        interaction_count=interactions[0], interaction_joined=interactions[1],
        interaction_type_counts=interactions[2],
        interaction_digest=interactions[3],
        rows_digest=_digest(tuple(row.digest for row in rows)), digest="pending",
    )
    certificate = replace(certificate, digest=_digest(certificate._payload()))
    if seal and not certificate.verifies(interface):
        raise GradedSquareError("the graded arithmetic-square certificate failed replay")
    return certificate


@lru_cache(maxsize=1)
def certify_graded_arithmetic_squares() -> GradedArithmeticSquareCertificate:
    return _build_certificate(gr.graded_interface())


def graded_arithmetic_square_table() -> dict:
    certificate = certify_graded_arithmetic_squares()
    return {
        "parent_graded_digest": certificate.parent_graded_digest,
        "parent_arithmetic_digest": certificate.parent_arithmetic_digest,
        "descriptor_count": certificate.descriptor_count,
        "unordered_pair_count": certificate.unordered_pair_count,
        "independent_pair_count": certificate.independent_pair_count,
        "overlapping_pair_count": certificate.overlapping_pair_count,
        "independent_kind_counts": certificate.independent_kind_counts,
        "overlapping_kind_counts": certificate.overlapping_kind_counts,
        "endpoint_identity_count": certificate.endpoint_identity_count,
        "endpoint_creator_swap_count": certificate.endpoint_creator_swap_count,
        "total_defect_profile": certificate.total_defect_profile,
        "residual_lift_count": certificate.residual_lift_count,
        "normalization_profile": (
            certificate.nonempty_zero_normalizations,
            certificate.nonempty_one_normalizations,
            certificate.nontrivial_two_normalizations,
        ),
        "interaction_count": certificate.interaction_count,
        "interaction_joined": certificate.interaction_joined,
        "interaction_type_counts": certificate.interaction_type_counts,
        "interaction_digest": certificate.interaction_digest,
        "rows_digest": certificate.rows_digest,
        "digest": certificate.digest,
    }


def verifies_graded_arithmetic_square_table(table: dict) -> bool:
    try:
        return type(table) is dict and table == graded_arithmetic_square_table()
    except (GradedSquareError, TypeError, ValueError):
        return False
