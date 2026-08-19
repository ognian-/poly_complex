"""Bistellar move defects under K^vee labels (lineage 2, Work 2-15;
charter path P12, third front; ``work2-14.md`` section 6 step 1).

Work 2-14 promoted the crossing multiplication into the LABEL layer and
ran the frozen evaluator ``Phi_M`` on crossing-labelled carriers.  Here
the frozen Work-2-3 guarded bistellar move harness is let loose on those
same carriers: the moves are *generic in the label algebra* (they
recompute both ``Phi_M`` values from raw carrier data and never trust a
defect formula), so ``1-3``/``3-1``/``2-2`` run untouched on
``CrossingLabelAlgebra`` -- and every defect becomes a measured fact
about literal transverse intersections on the ambient surface.

Three routes, one answer (per move, fail-closed):

* ROUTE CROSSING -- the frozen move on the crossing carrier, defect =
  ``Phi_after + Phi_before`` recomputed by the frozen certificate;
* ROUTE THETA -- the tetrahedral boundary sum
  ``Theta(w,x,y,z) = wxy + wxz + wyz + xyz`` expanded in the crossing
  algebra by :func:`theta_expansion` (a fresh term expansion; the frozen
  ``pm.theta`` agrees on every sample, but the frozen *formula* engines
  ``pm.defect_stellar``/``pm.defect_flip`` refuse the crossing algebra
  by their presented-ring screen -- honored, never bypassed);
* ROUTE PRESENTED TWIN -- where a transport exists (T^2, RP^2, Sigma,
  S^2), the identical abstract carrier with every label transported
  into the frozen presented ring, the identical move run there, and the
  presented defect compared with the *mapped* crossing defect.  The
  Klein bottle has no presented twin (grep-verified frozen-library
  fact): its defects are measured, presentation-free.

Measured content:

* the exhaustive single-move zero-defect classification on all FIVE
  crossing algebras, both moves -- the Klein bottle's move arithmetic
  exists by measurement alone, and Sigma mirrors T^2 exactly;
  the T^2/RP^2/S^2 counts agree with the frozen Work-2-3 presented
  classifications (counts only; payloads are never identified across
  rings);
* the five-way pattern table: a fixed abstract label pattern's
  zero-defect flag is decided by the ambient crossing ring -- the
  pattern ``(g1, g1, 1 | g1)`` is defect-free on T^2/Sigma/S^2 but
  defects by ``top`` on the Klein bottle AND RP^2 (the odd square
  ``b^2 = top`` surfacing as a move defect: the generator crossed
  itself);
* round trips and histories on crossing carriers: the 1-3/3-1 round
  trip has net defect zero and restores the carrier; multi-move
  histories telescope (recomputed by the frozen ``MoveHistory``).

Anti-forgery discipline (frozen from Work 2-3, honored here): no
certificate trusts a formula; defects are recomputed from carriers; the
inline classification sums are the *definition* (``Phi`` over the moved
star, before and after) anchored to real frozen-move certificates on a
deterministic sample of every classification; new-vertex labels are
move parameters, never selected by this module.

Nonclaims (honored): no move-invariance of ``Phi_M`` is claimed --
Work 2-3 measured the opposite in general, and this module measures it
again through crossings; no correction complex, no ``mu``-transfer, no
"repair" is constructed -- the defects are data, not bugs (measured
defects, no correcting fiction); the classification is single-move on
the five named algebras; ``F_2`` only; surfaces only; nothing in
dimension 3; the Theta identity is *measured* on every recorded move
(and certified-anchored in every classification), not asserted as a
theorem about arbitrary algebras.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product
from typing import Optional

from apoly import label_crossing as lc
from apoly import phi_m as pm

__all__ = [
    "LabelMovesError",
    "theta_expansion",
    "carrier_by_name",
    "run_move",
    "MoveDefectRecord",
    "transport_defect",
    "TransportDefectRecord",
    "classify_crossing_defects",
    "CrossingDefectClassification",
    "crossing_pattern_row",
    "PatternRow",
    "presented_algebra_by_ring_name",
]


class LabelMovesError(ValueError):
    """Fail-closed error raised before any label-move fact is advertised."""


# ---------------------------------------------------------------------------
# Theta, expanded in any label algebra (measured term sum, no formula trust)
# ---------------------------------------------------------------------------


def theta_expansion(algebra: pm.LabelAlgebra, w, x, y, z):
    """``Theta(w,x,y,z) = wxy + wxz + wyz + xyz`` by direct term expansion.

    Written fresh against the :class:`apoly.phi_m.LabelAlgebra` protocol
    only (works on crossing algebras, where the frozen formula engines
    refuse to go by their presented-ring screen).  For every recorded
    move the measured defect equals this expansion -- the identity is
    data here, checked per move, never assumed.
    """
    mul = algebra.multiply
    add = algebra.add
    return add(
        add(add(mul(mul(w, x), y), mul(mul(w, x), z)), mul(mul(w, y), z)),
        mul(mul(x, y), z),
    )


def presented_algebra_by_ring_name(name: str) -> pm.PresentedRingF2:
    """The frozen presented label algebra with this ring name (public pm API)."""
    if name.startswith("H^*(T^2"):
        return pm.torus_label_algebra()
    if name.startswith("H^*(RP^2"):
        return pm.rp2_label_algebra()
    if name.startswith("H^*(S^2"):
        return pm.s2_label_algebra()
    raise LabelMovesError(f"no presented label algebra {name!r} in the frozen library")


def carrier_by_name(algebra, carrier_name: str) -> pm.CupCarrier:
    """The deterministic Work-2-14 carrier, rebuilt from raw payloads."""
    for entry in lc.labelled_carriers(algebra):
        if entry[0] == carrier_name:
            return pm.CupCarrier(
                algebra=algebra, name=entry[0], vertices=entry[2],
                faces=entry[3], labels=entry[4], closed=entry[1],
            )
    raise LabelMovesError(f"unknown carrier name {carrier_name!r}")


# ---------------------------------------------------------------------------
# One guarded move on a crossing-labelled carrier (defect record)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class MoveDefectRecord:
    """Replayable record of one frozen move on one crossing carrier.

    Replay re-runs the frozen move (which re-emits and re-verifies its
    own certificate), recomputes both ``Phi_M`` values, and checks the
    measured defect against the local Theta expansion.  ``move_digest``
    is the frozen certificate's digest; ``target`` is the face (1-3),
    edge (2-2), or vertex id (3-1).
    """

    fixture_name: str
    carrier_name: str
    kind: str
    target: tuple
    new_label: tuple
    phi_before: tuple
    phi_after: tuple
    defect: tuple
    theta: tuple
    move_digest: str

    def verifies(self) -> bool:
        try:
            replay = _execute_move(
                self.fixture_name, self.carrier_name, self.kind,
                self.target, self.new_label,
            )
        except (LabelMovesError, pm.PhiMError, lc.LabelCrossingError):
            return False
        return (
            replay.phi_before == self.phi_before
            and replay.phi_after == self.phi_after
            and replay.defect == self.defect
            and replay.theta == self.theta
            and replay.move_digest == self.move_digest
        )


def _theta_labels_1_3(algebra, carrier: pm.CupCarrier, face, new_label):
    table = carrier.label_table
    return tuple([new_label] + [algebra.payload(table[v]) for v in face])


def _theta_labels_2_2(carrier: pm.CupCarrier, edge, faces):
    table = dict(carrier.labels)
    a, b = edge
    others = [
        tuple(v for v in f if v not in (a, b))[0]
        for f in faces
        if tuple(v for v in f if v not in (a, b))
    ]
    labels = [table[a], table[b]] + [table[v] for v in others]
    return tuple(labels)


def _theta_labels_3_1(algebra, carrier: pm.CupCarrier, vid):
    table = dict(carrier.labels)
    star = [f for f in carrier.face_tuple if vid in f]
    link = sorted({v for f in star for v in f if v != vid})
    return tuple([table[vid]] + [table[v] for v in link])


def _execute_move(fixture_name: str, carrier_name: str, kind: str,
                  target, new_label) -> MoveDefectRecord:
    """Compute one move defect record (no self-check; replayed by verifies).

    ``target`` is the face tuple (1-3), the edge tuple (2-2), or the
    vertex id (3-1); ``new_label`` is the raw crossing payload of the
    stellar parameter (1-3 only).  The frozen move emits its own
    certificate (replayed internally); the defect is then checked
    against :func:`theta_expansion` before the record is built.
    """
    if kind not in ("1-3", "2-2", "3-1"):
        raise LabelMovesError(f"unknown move kind {kind!r}")
    algebra = lc.algebra_by_name(fixture_name)
    carrier = carrier_by_name(algebra, carrier_name)
    if kind == "1-3":
        if not isinstance(new_label, tuple) or not new_label:
            raise LabelMovesError("a 1-3 move needs the new vertex's label payload")
        element = algebra.from_payload(tuple(new_label))
        certificate = pm.stellar_subdivide(carrier, tuple(target), element)
        theta_args = _theta_labels_1_3(
            algebra, carrier, certificate.descriptor[1], tuple(new_label)
        )
    elif kind == "2-2":
        if tuple(new_label) != ():
            raise LabelMovesError("a 2-2 move takes no label parameter")
        edge = tuple(sorted(tuple(target)))
        faces = [f for f in carrier.face_tuple
                 if any(tuple(sorted((f[i], f[(i + 1) % 3]))) == edge for i in range(3))]
        certificate = pm.edge_flip(carrier, edge)
        theta_args = _theta_labels_2_2(carrier, edge, faces)
    else:
        if tuple(new_label) != ():
            raise LabelMovesError("a 3-1 move takes no label parameter")
        vid = target if isinstance(target, int) else target[0]
        certificate = pm.vertex_remove(carrier, vid)
        theta_args = _theta_labels_3_1(algebra, carrier, vid)

    if not certificate.verifies(algebra):
        raise LabelMovesError("the frozen move certificate failed replay")
    after = pm.CupCarrier(
        algebra, carrier.name + "'",
        certificate.vertices_after, certificate.faces_after,
        certificate.labels_after, carrier.closed,
    )
    defect = algebra.from_payload(certificate.defect)
    theta = theta_expansion(
        algebra, *(algebra.from_payload(p) for p in theta_args)
    )
    if defect != theta:
        raise LabelMovesError(
            f"the measured {kind} defect disagrees with the Theta expansion "
            f"on {fixture_name}/{carrier_name}"
        )
    record = MoveDefectRecord(
        fixture_name=fixture_name,
        carrier_name=carrier_name,
        kind=kind,
        target=tuple(target) if kind != "3-1" else (target if isinstance(target, int) else target[0],),
        new_label=tuple(new_label),
        phi_before=algebra.payload(carrier.phi_m()),
        phi_after=algebra.payload(after.phi_m()),
        defect=algebra.payload(defect),
        theta=algebra.payload(theta),
        move_digest=certificate.digest,
    )
    return record


def run_move(fixture_name: str, carrier_name: str, kind: str,
             target, new_label=()) -> MoveDefectRecord:
    """Run one frozen guarded move on a crossing carrier, fail-closed.

    The record must replay (:meth:`MoveDefectRecord.verifies`) before
    it is returned.
    """
    record = _execute_move(fixture_name, carrier_name, kind, target, new_label)
    if not record.verifies():
        raise LabelMovesError(f"the {kind} defect record failed replay")
    return record


# ---------------------------------------------------------------------------
# The presented twin: the same abstract move in the presented ring
# ---------------------------------------------------------------------------


def _map_to_presented(algebra, presented: pm.PresentedRingF2,
                      transport: lc.TransportCertificate, payload) -> tuple:
    """The presented payload of a crossing element (linear in the images)."""
    x = tuple(payload)
    if len(x) != algebra.dimension:
        raise LabelMovesError(f"malformed crossing payload {payload!r}")
    out = presented.zero()
    if x[0]:
        out = presented.add(out, presented.unit())
    for i in range(algebra.b1):
        if x[1 + i]:
            out = presented.add(out, presented.from_payload(transport.images[i]))
    if x[algebra.dimension - 1]:
        out = presented.add(out, presented.from_payload(transport.images[-1]))
    return presented.payload(out)


def _presented_twin(fixture_name: str, carrier_name: str,
                    transport: lc.TransportCertificate):
    """The identical abstract carrier, labels transported into the ring."""
    algebra = lc.algebra_by_name(fixture_name)
    presented = presented_algebra_by_ring_name(transport.target_name)
    entry = next(
        (e for e in lc.labelled_carriers(algebra) if e[0] == carrier_name), None
    )
    if entry is None:
        raise LabelMovesError(f"unknown carrier name {carrier_name!r}")
    labels = tuple(
        (v, _map_to_presented(algebra, presented, transport, payload))
        for v, payload in entry[4]
    )
    return algebra, presented, pm.CupCarrier(
        algebra=presented, name=entry[0] + " (twin)", vertices=entry[2],
        faces=entry[3], labels=labels, closed=entry[1],
    )


@dataclass(frozen=True)
class TransportDefectRecord:
    """The same abstract move measured in two algebras and compared.

    ``defect_crossing``: the frozen move on the crossing carrier;
    ``defect_presented``: the frozen move on the transported twin
    carrier in the presented ring; ``defect_mapped``: the crossing
    defect pushed through the (exhaustively checked) transport.  The
    record is valid iff mapped == presented -- the transport carries
    move defects, measured, not assumed.
    """

    fixture_name: str
    carrier_name: str
    kind: str
    target: tuple
    new_label: tuple
    defect_crossing: tuple
    defect_presented: tuple
    defect_mapped: tuple

    def verifies(self) -> bool:
        try:
            replay = _execute_transport(
                self.fixture_name, self.carrier_name, self.kind,
                self.target, self.new_label,
            )
        except (LabelMovesError, pm.PhiMError, lc.LabelCrossingError):
            return False
        return (
            replay.defect_crossing == self.defect_crossing
            and replay.defect_presented == self.defect_presented
            and replay.defect_mapped == self.defect_mapped
        )


def _execute_transport(fixture_name: str, carrier_name: str, kind: str,
                       target, new_label) -> TransportDefectRecord:
    """Compute one transport defect record (no self-check)."""
    transport = lc.standard_transport(fixture_name)
    if transport is None:
        raise LabelMovesError(
            f"no presented twin for {fixture_name!r}: "
            f"{lc.transport_unavailable_reason(fixture_name)}"
        )
    crossing = _execute_move(fixture_name, carrier_name, kind, target, new_label)
    algebra, presented, twin = _presented_twin(fixture_name, carrier_name, transport)
    if kind == "1-3":
        twin_label = presented.from_payload(
            _map_to_presented(algebra, presented, transport, tuple(new_label))
        )
        twin_cert = pm.stellar_subdivide(twin, tuple(target), twin_label)
    elif kind == "2-2":
        twin_cert = pm.edge_flip(twin, tuple(sorted(tuple(target))))
    else:
        vid = target if isinstance(target, int) else target[0]
        twin_cert = pm.vertex_remove(twin, vid)
    if not twin_cert.verifies(presented):
        raise LabelMovesError("the twin move certificate failed replay")
    record = TransportDefectRecord(
        fixture_name=fixture_name,
        carrier_name=carrier_name,
        kind=kind,
        target=tuple(target) if kind != "3-1" else (target if isinstance(target, int) else target[0],),
        new_label=tuple(new_label),
        defect_crossing=crossing.defect,
        defect_presented=twin_cert.defect,
        defect_mapped=_map_to_presented(
            algebra, presented, transport, crossing.defect
        ),
    )
    if record.defect_mapped != record.defect_presented:
        raise LabelMovesError(
            f"the transport does not carry the {kind} defect on "
            f"{fixture_name}/{carrier_name}: mapped {record.defect_mapped} "
            f"!= presented {record.defect_presented}"
        )
    return record


def transport_defect(fixture_name: str, carrier_name: str, kind: str,
                     target, new_label=()) -> TransportDefectRecord:
    """Measure one move on both sides of a transport and compare (fail-closed)."""
    record = _execute_transport(fixture_name, carrier_name, kind, target, new_label)
    if not record.verifies():
        raise LabelMovesError("the transport defect record failed replay")
    return record


# ---------------------------------------------------------------------------
# Exhaustive single-move classification on the crossing algebras
# ---------------------------------------------------------------------------


def _mul_table(algebra):
    """All payload products, built once from the measured multiply."""
    elements = sorted(algebra.payload(x) for x in algebra.all_elements())
    return {
        (x, y): algebra.payload(
            algebra.multiply(algebra.from_payload(x), algebra.from_payload(y))
        )
        for x in elements
        for y in elements
    }


def _xor(p, q):
    """Componentwise F_2 sum of two payloads."""
    return tuple(a ^ b for a, b in zip(p, q))


def _inline_defect(table, move: str, quad):
    """The defect as its DEFINITION: Phi over the moved star, before+after.

    1-3 (u, a, b, c): before = abc, after = uab + ubc + uca.
    2-2 (a, b, c, d): before = abc + abd, after = acd + bcd.
    Anchored to real frozen-move certificates by the classification.
    """
    if move == "1-3":
        u, a, b, c = quad
        before = table[(table[(a, b)], c)]
        after = _xor(
            _xor(table[(table[(u, a)], b)], table[(table[(u, b)], c)]),
            table[(table[(u, c)], a)],
        )
        return _xor(before, after)
    a, b, c, d = quad
    ab = table[(a, b)]
    before = _xor(table[(ab, c)], table[(ab, d)])
    # the after-faces are (a, c, d) and (b, c, d), evaluated directly
    after = _xor(table[(table[(a, c)], d)], table[(table[(b, c)], d)])
    return _xor(before, after)


def _anchored_defect(algebra, move: str, quad):
    """The same defect through a REAL frozen move on a minimal carrier."""
    elements = [algebra.from_payload(p) for p in quad]
    if move == "1-3":
        u, a, b, c = elements
        carrier = pm.CupCarrier(
            algebra, "anchor", (0, 1, 2), ((0, 1, 2),),
            ((0, algebra.payload(a)), (1, algebra.payload(b)),
             (2, algebra.payload(c))), False,
        )
        return pm.stellar_subdivide(carrier, (0, 1, 2), u).defect
    a, b, c, d = elements
    carrier = pm.CupCarrier(
        algebra, "anchor", (0, 1, 2, 3), ((0, 1, 2), (0, 1, 3)),
        ((0, algebra.payload(a)), (1, algebra.payload(b)),
         (2, algebra.payload(c)), (3, algebra.payload(d))), False,
    )
    return pm.edge_flip(carrier, (0, 1)).defect


@dataclass(frozen=True)
class CrossingDefectClassification:
    """Exhaustive zero-defect statistics of one move on one crossing algebra.

    The ``u0``/``u1`` slices restrict the stellar parameter to the zero
    resp. unit label (the Work-2-3 inert-mesh reading is ``u = 1``).
    Every anchor quadruple is replayed through a REAL frozen move on a
    minimal carrier and must reproduce the inline defect.
    """

    fixture_name: str
    move: str
    total: int
    zero_count: int
    u0_total: int
    u0_zero: int
    u1_total: int
    u1_zero: int
    lex_first_zero: tuple
    lex_first_nonzero: tuple
    anchors: tuple

    @property
    def zero_fraction(self) -> str:
        return f"{self.zero_count}/{self.total}"

    def verifies(self) -> bool:
        try:
            replay = _compute_classification(self.fixture_name, self.move)
        except (LabelMovesError, pm.PhiMError, lc.LabelCrossingError):
            return False
        return (
            replay.total == self.total
            and replay.zero_count == self.zero_count
            and replay.u0_total == self.u0_total
            and replay.u0_zero == self.u0_zero
            and replay.u1_total == self.u1_total
            and replay.u1_zero == self.u1_zero
            and replay.lex_first_zero == self.lex_first_zero
            and replay.lex_first_nonzero == self.lex_first_nonzero
            and replay.anchors == self.anchors
        )


def _compute_classification(fixture_name: str, move: str) -> CrossingDefectClassification:
    """Enumerate and anchor one classification (no self-check)."""
    if move not in ("1-3", "2-2"):
        raise LabelMovesError("classification covers the 1-3 and 2-2 moves")
    algebra = lc.algebra_by_name(fixture_name)
    table = _mul_table(algebra)
    elements = sorted(algebra.payload(x) for x in algebra.all_elements())
    zero = algebra.zero()
    unit = algebra.unit()
    total = zero_count = u0_total = u0_zero = u1_total = u1_zero = 0
    first_zero: Optional[tuple] = None
    first_nonzero: Optional[tuple] = None
    for quad in product(elements, repeat=4):
        defect = _inline_defect(table, move, quad)
        total += 1
        is_zero = defect == zero
        if is_zero:
            zero_count += 1
            if first_zero is None:
                first_zero = quad
        elif first_nonzero is None:
            first_nonzero = quad
        if move == "1-3":
            u = quad[0]
            if u == zero:
                u0_total += 1
                u0_zero += is_zero
            elif u == unit:
                u1_total += 1
                u1_zero += is_zero
    if first_zero is None or first_nonzero is None:
        raise LabelMovesError("classification needs both defect classes present")

    anchors: list = []
    for quad in product(elements, repeat=4):
        if len(anchors) >= 20:
            break
        anchors.append(quad)
    for quad in (first_zero, first_nonzero):
        if quad not in anchors:
            anchors.append(quad)
    extra_zero = extra_nonzero = 0
    for quad in product(elements, repeat=4):
        if extra_zero >= 15 and extra_nonzero >= 15:
            break
        if quad in anchors:
            continue
        if _inline_defect(table, move, quad) == zero:
            if extra_zero < 15:
                anchors.append(quad)
                extra_zero += 1
        elif extra_nonzero < 15:
            anchors.append(quad)
            extra_nonzero += 1

    anchor_records = []
    for quad in anchors:
        inline = _inline_defect(table, move, quad)
        certified = algebra.payload(algebra.from_payload(
            _anchored_defect(algebra, move, quad)
        ))
        if inline != certified:
            raise LabelMovesError(
                f"the inline {move} defect diverged from the frozen-move "
                f"certificate on {fixture_name} at {quad}"
            )
        anchor_records.append((quad, inline))

    classification = CrossingDefectClassification(
        fixture_name=fixture_name,
        move=move,
        total=total,
        zero_count=zero_count,
        u0_total=u0_total,
        u0_zero=u0_zero,
        u1_total=u1_total,
        u1_zero=u1_zero,
        lex_first_zero=tuple(first_zero),
        lex_first_nonzero=tuple(first_nonzero),
        anchors=tuple(anchor_records),
    )
    return classification


def classify_crossing_defects(fixture_name: str, move: str) -> CrossingDefectClassification:
    """Enumerate every label quadruple of one move on one crossing algebra.

    Deterministic order (sorted payloads, ``itertools.product``), the
    Work-2-3 convention.  A deterministic anchor sample (the first 20
    quadruples, the first 15 zero-defect, the first 15 nonzero-defect)
    is measured AGAIN through real frozen-move certificates before the
    record is admitted; the whole enumeration then replays.
    """
    classification = _compute_classification(fixture_name, move)
    if not classification.verifies():
        raise LabelMovesError("the crossing defect classification failed replay")
    return classification


# ---------------------------------------------------------------------------
# The five-way pattern table (zero-flags only across fixtures)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class PatternRow:
    """One abstract label pattern measured in all five crossing algebras.

    ``per_fixture``: ``(fixture, face_payload, defect_payload,
    defect_is_zero, presented_agrees)`` with ``presented_agrees`` None
    exactly when no presented twin exists (the Klein bottle).  Payloads
    are NEVER identified across fixtures; only zero-flags are compared.
    """

    pattern_name: str
    face_monomials: tuple
    new_vertex_monomial: tuple
    per_fixture: tuple

    def verifies(self) -> bool:
        try:
            pattern = pm.MovePattern(self.pattern_name, self.face_monomials,
                                     self.new_vertex_monomial)
            replay = _compute_pattern_row(pattern)
        except (LabelMovesError, pm.PhiMError, lc.LabelCrossingError):
            return False
        return replay.per_fixture == self.per_fixture


def _instantiate_generic(algebra: pm.LabelAlgebra, monomials, mapping):
    """Monomial instantiation through the LabelAlgebra protocol only."""
    gens = {
        key: algebra.unit() if name == "unit"
        else algebra.generator(name)
        for key, name in mapping.items()
    }
    out = []
    for pair in monomials:
        if pair == (-1, -1):
            out.append(algebra.payload(algebra.zero()))
            continue
        value = algebra.unit()
        for exponent, key in zip(pair, ("g1", "g2")):
            for _ in range(exponent):
                value = algebra.multiply(value, gens[key])
        out.append(algebra.payload(value))
    return tuple(out)


_CROSSING_MAPPING = {
    2: {"g1": "g0", "g2": "g1"},
    1: {"g1": "g0", "g2": "g0"},
    0: {"g1": "top", "g2": "top"},
}
# the frozen Work-2-3 presented instantiations (cited data):
_PRESENTED_MAPPING = {
    "torus": {"g1": "alpha", "g2": "beta"},
    "sigma": {"g1": "alpha", "g2": "beta"},
    "rp2": {"g1": "x", "g2": "x"},
    "s2": {"g1": "u", "g2": "u"},
}


def _compute_pattern_row(pattern: pm.MovePattern) -> PatternRow:
    """Compute one pattern row (no self-check)."""
    rows = []
    for fixture_name in lc.FIXTURE_ORDER:
        algebra = lc.algebra_by_name(fixture_name)
        crossing = _instantiate_generic(
            algebra,
            tuple(pattern.face_monomials) + (pattern.new_vertex_monomial,),
            _CROSSING_MAPPING[algebra.b1],
        )
        a, b, c, u = (algebra.from_payload(p) for p in crossing)
        face_value = algebra.payload(algebra.multiply(algebra.multiply(a, b), c))
        defect = algebra.payload(theta_expansion(algebra, u, a, b, c))
        agrees: Optional[bool] = None
        transport = lc.standard_transport(fixture_name)
        if transport is not None and fixture_name in _PRESENTED_MAPPING:
            presented = presented_algebra_by_ring_name(transport.target_name)
            mono = _instantiate_generic(
                presented,
                tuple(pattern.face_monomials) + (pattern.new_vertex_monomial,),
                _PRESENTED_MAPPING[fixture_name],
            )
            pa, pb, pc, pu = (presented.from_payload(p) for p in mono)
            pface = presented.payload(presented.multiply(presented.multiply(pa, pb), pc))
            pdefect = presented.payload(pm.theta(presented, pu, pa, pb, pc))
            agrees = (
                pface == _map_to_presented(algebra, presented, transport, face_value)
                and pdefect == _map_to_presented(algebra, presented, transport, defect)
            )
        rows.append((fixture_name, face_value, defect, defect == algebra.zero(), agrees))
    row = PatternRow(
        pattern_name=pattern.name,
        face_monomials=tuple(pattern.face_monomials),
        new_vertex_monomial=tuple(pattern.new_vertex_monomial),
        per_fixture=tuple(rows),
    )
    return row


def crossing_pattern_row(pattern: pm.MovePattern) -> PatternRow:
    """Measure one pattern's face value and 1-3 defect on all five fixtures."""
    row = _compute_pattern_row(pattern)
    if not row.verifies():
        raise LabelMovesError("the pattern row failed replay")
    return row
