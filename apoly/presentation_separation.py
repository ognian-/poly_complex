"""Work 2-16: the P11 fixture table for the K^vee label layer.

The charter's P11 first step asks, for each adjacent pair of levels in
the presentation hierarchy, for one certified pair of labelled carriers
that AGREE at the weaker level and are SEPARATED at the stronger.  This
module instantiates the three measured levels of the Work-2-13/2-14/2-15
layer stack on one abstract carrier menu:

* level PHI (weakest): the Phi_M evaluation of the fully labelled closed
  carrier, compared by zero-flag only (never by payload across rings);
* level RING: the carrier-visible multiplication table -- the zero-flags
  of the products of the carrier's own abstract H^1 labels;
* level FIXTURE (strongest): the ambient surface fixture itself
  (vertex/triangle data, b_1, the combinatorial triangulation).

Everything is measured through the frozen engines: Phi_M through the
untouched ``phi_m`` evaluator, products through the crossing algebra
(Work-2-14, built on the Work-2-13 crossing ring), and every trajectory
through the frozen guarded move harness of Work-2-3.

Constructor stance throughout: every screen is fail-closed, every record
replays from raw payloads, and cross-fixture comparisons are flags keyed
by abstract labels -- payload tuples are never identified across rings.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import combinations_with_replacement
from typing import Optional

from apoly import label_crossing as lc
from apoly import phi_m as pm


class PresentationSeparationError(ValueError):
    """Fail-closed screen for the separation table."""


# ---------------------------------------------------------------------------
# The abstract carrier menu
# ---------------------------------------------------------------------------

#: abstract labels are F_2 coefficient vectors over (unit, g1, g2) in the
#: abstract span of two generators; the instantiation sends g1, g2 to the
#: fixture's own generators, collapsing them when b_1 < 2 and sending both
#: to top when b_1 = 0 (every collapse is recorded, never interpreted).
ABSTRACT_LABELS = {
    "1": (1, 0, 0),
    "g1": (0, 1, 0),
    "g2": (0, 0, 1),
    "g1+g2": (0, 1, 1),
    "0": (0, 0, 0),
}

#: three closed tetrahedron-boundary carriers over the abstract labels.
ABSTRACT_CARRIERS = {
    "delta": ("1", "g1", "g2", "g1+g2"),
    "square": ("1", "g1", "g1", "g2"),
    "odd": ("1", "g2", "g2", "g2"),
}
CARRIER_ORDER = ("delta", "square", "odd")

TETRA_VERTICES = (0, 1, 2, 3)
TETRA_FACES = ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))


def _check_carrier_name(carrier_name: str) -> None:
    if carrier_name not in ABSTRACT_CARRIERS:
        raise PresentationSeparationError(
            f"unknown abstract carrier name {carrier_name!r}")


def _check_label_name(label_name: str) -> None:
    if label_name not in ABSTRACT_LABELS:
        raise PresentationSeparationError(
            f"unknown abstract label name {label_name!r}")


def _algebra(fixture_name: str) -> lc.CrossingLabelAlgebra:
    try:
        return lc.algebra_by_name(fixture_name)
    except lc.LabelCrossingError as exc:
        raise PresentationSeparationError(
            f"unknown fixture name {fixture_name!r}") from exc


def _concretize(algebra: lc.CrossingLabelAlgebra, vec) -> tuple:
    """The concrete crossing payload of an abstract coefficient vector."""
    gen1 = algebra.generator("g0") if algebra.b1 >= 1 else algebra.generator("top")
    gen2 = algebra.generator("g1") if algebra.b1 >= 2 else gen1
    elem = algebra.zero()
    if vec[0]:
        elem = algebra.add(elem, algebra.unit())
    if vec[1]:
        elem = algebra.add(elem, gen1)
    if vec[2]:
        elem = algebra.add(elem, gen2)
    return algebra.payload(elem)


def label_payload(fixture_name: str, label_name: str) -> tuple:
    """The concrete payload of one abstract label under one fixture."""
    _check_label_name(label_name)
    return _concretize(_algebra(fixture_name), ABSTRACT_LABELS[label_name])


def carrier_labels(fixture_name: str, carrier_name: str) -> tuple:
    """The concrete payload tuple of the whole abstract carrier."""
    _check_carrier_name(carrier_name)
    algebra = _algebra(fixture_name)
    return tuple(
        _concretize(algebra, ABSTRACT_LABELS[name])
        for name in ABSTRACT_CARRIERS[carrier_name])


def instantiate(fixture_name: str, carrier_name: str) -> pm.CupCarrier:
    """The abstract carrier as a frozen fully labelled closed CupCarrier."""
    _check_carrier_name(carrier_name)
    algebra = _algebra(fixture_name)
    payloads = carrier_labels(fixture_name, carrier_name)
    labels = tuple((v, payload) for v, payload in enumerate(payloads))
    return pm.CupCarrier(
        algebra=algebra, name=carrier_name, vertices=TETRA_VERTICES,
        faces=TETRA_FACES, labels=labels, closed=True)


def identified_pairs(fixture_name: str, carrier_name: str) -> tuple:
    """Distinct abstract label pairs the ambient identifies (b_1 < 2).

    A carrier repeating one label at several vertices is NOT an ambient
    identification; only distinct names collapsed to one payload count.
    """
    _check_carrier_name(carrier_name)
    payloads = carrier_labels(fixture_name, carrier_name)
    names = ABSTRACT_CARRIERS[carrier_name]
    seen = []
    out = []
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            if names[i] != names[j] and payloads[i] == payloads[j]:
                pair = (names[i], names[j])
                if pair not in seen:
                    seen.append(pair)
                    out.append(pair)
    return tuple(out)


def carrier_h1_labels(carrier_name: str) -> tuple:
    """The carrier's abstract labels with an H^1 coefficient, in order."""
    _check_carrier_name(carrier_name)
    out = []
    for name in ABSTRACT_CARRIERS[carrier_name]:
        vec = ABSTRACT_LABELS[name]
        if vec[1] or vec[2]:
            if name not in out:
                out.append(name)
    return tuple(out)


def _xor(p: tuple, q: tuple) -> tuple:
    return tuple(a ^ b for a, b in zip(p, q))


def _flag(payload: tuple) -> int:
    return 1 if any(payload) else 0


# ---------------------------------------------------------------------------
# The two measured layers
# ---------------------------------------------------------------------------

def phim_measurement(fixture_name: str, carrier_name: str) -> tuple:
    """(payload, zero-flag) of Phi_M on the abstract carrier, freshly."""
    carrier = instantiate(fixture_name, carrier_name)
    payload = carrier.phi_m()
    return payload, _flag(payload)


def ring_measurement(fixture_name: str, carrier_name: str) -> tuple:
    """Zero-flags of the products of the carrier's abstract H^1 labels.

    Keyed by abstract label pairs (the cross-fixture comparable form):
    payload tuples are never compared across rings.
    """
    _check_carrier_name(carrier_name)
    algebra = _algebra(fixture_name)
    names = carrier_h1_labels(carrier_name)
    out = []
    for a, b in combinations_with_replacement(names, 2):
        ea = _concretize(algebra, ABSTRACT_LABELS[a])
        eb = _concretize(algebra, ABSTRACT_LABELS[b])
        product = algebra.payload(algebra.multiply(ea, eb))
        out.append(((a, b), _flag(product)))
    return tuple(out)


def fixture_profile(fixture_name: str) -> tuple:
    """(vertices, triangles, b_1, the sorted triangle list) of the fixture."""
    algebra = _algebra(fixture_name)
    triangles = tuple(sorted(tuple(sorted(t)) for t in algebra.fixture.triangles))
    return (len(algebra.fixture.vertices), len(triangles), algebra.b1, triangles)


def fixture_distinction(fa: str, fb: str) -> tuple:
    """(distinct, first_differing_index, triangle_a, triangle_b)."""
    ta = fixture_profile(fa)[3]
    tb = fixture_profile(fb)[3]
    if ta == tb:
        return (False, -1, (), ())
    for k in range(min(len(ta), len(tb))):
        if ta[k] != tb[k]:
            return (True, k, ta[k], tb[k])
    return (True, min(len(ta), len(tb)), (), ())


# ---------------------------------------------------------------------------
# Level rows: agree weaker, separated stronger
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class SeparationRow:
    """One certified adjacent-level pair on one abstract carrier.

    weaker/stronger name the levels; the stored payloads are per-fixture
    measured data, while ``flags``/``ring`` are the comparable forms.
    ``witness`` carries the separation evidence: for a
    ('Phi_M', 'carrier-ring') row the first abstract label pair whose
    product zero-flags differ; for a ('carrier-ring', 'fixture') row the
    first differing triangle of the two triangulations.
    """

    weaker: str
    stronger: str
    fixture_a: str
    fixture_b: str
    carrier: str
    phim_a: tuple
    phim_b: tuple
    flags: tuple
    ring_a: tuple
    ring_b: tuple
    witness: tuple
    profile_a: tuple
    profile_b: tuple
    identified_a: tuple
    identified_b: tuple

    def verifies(self) -> bool:
        try:
            fresh = _compute_row(
                self.weaker, self.stronger, self.fixture_a, self.fixture_b,
                self.carrier)
        except (PresentationSeparationError, lc.LabelCrossingError, pm.PhiMError):
            return False
        return fresh == self


def _compute_row(weaker: str, stronger: str, fa: str, fb: str,
                 carrier_name: str) -> SeparationRow:
    if weaker == "Phi_M" and stronger != "carrier-ring":
        raise PresentationSeparationError(
            f"unknown level pair ({weaker}, {stronger})")
    if weaker == "carrier-ring" and stronger != "fixture":
        raise PresentationSeparationError(
            f"unknown level pair ({weaker}, {stronger})")
    if fa == fb:
        raise PresentationSeparationError("a level row needs two fixtures")
    if fa > fb:
        fa, fb = fb, fa
    _check_carrier_name(carrier_name)

    phim_a, flag_a = phim_measurement(fa, carrier_name)
    phim_b, flag_b = phim_measurement(fb, carrier_name)
    ring_a = ring_measurement(fa, carrier_name)
    ring_b = ring_measurement(fb, carrier_name)
    flags = (flag_a, flag_b)

    if weaker == "Phi_M":
        if flag_a != flag_b:
            raise PresentationSeparationError(
                f"Phi_M separates {fa}/{fb} on {carrier_name!r} "
                f"(flags {flag_a} vs {flag_b}): this is a level-PHI "
                f"control, not an agreeing row")
        if ring_a == ring_b:
            raise PresentationSeparationError(
                f"the carrier ring agrees on {fa}/{fb} for {carrier_name!r}: "
                f"this pair is fixture-level, not ring-separated")
        witness = _first_ring_difference(ring_a, ring_b)
        if witness is None:
            raise PresentationSeparationError("no ring witness found")
    else:
        if flag_a != flag_b:
            raise PresentationSeparationError(
                f"Phi_M separates {fa}/{fb} on {carrier_name!r}: "
                f"a fixture-level row must agree at both weaker levels")
        if ring_a != ring_b:
            raise PresentationSeparationError(
                f"the carrier ring separates {fa}/{fb} on {carrier_name!r}: "
                f"this pair is ring-separated, not fixture-level")
        distinct, index, tri_a, tri_b = fixture_distinction(fa, fb)
        if not distinct:
            raise PresentationSeparationError(
                f"the fixtures {fa}/{fb} share their triangulation: "
                f"no fixture-level separation exists")
        witness = (index, tri_a, tri_b)

    return SeparationRow(
        weaker=weaker, stronger=stronger, fixture_a=fa, fixture_b=fb,
        carrier=carrier_name, phim_a=phim_a, phim_b=phim_b, flags=flags,
        ring_a=ring_a, ring_b=ring_b, witness=witness,
        profile_a=fixture_profile(fa)[:3], profile_b=fixture_profile(fb)[:3],
        identified_a=identified_pairs(fa, carrier_name),
        identified_b=identified_pairs(fb, carrier_name))


def _first_ring_difference(ring_a: tuple, ring_b: tuple) -> Optional[tuple]:
    for (pair_a, flag_a), (pair_b, flag_b) in zip(ring_a, ring_b):
        if pair_a != pair_b:
            return None
        if flag_a != flag_b:
            return (pair_a, flag_a, flag_b)
    return None


def phim_ring_row(fa: str, fb: str, carrier_name: str) -> SeparationRow:
    """Agree at Phi_M (flags), separated by the carrier-visible ring."""
    row = _compute_row("Phi_M", "carrier-ring", fa, fb, carrier_name)
    if not row.verifies():
        raise PresentationSeparationError(
            f"the ({fa}, {fb}) row on {carrier_name!r} failed replay")
    return row


def ring_fixture_row(fa: str, fb: str, carrier_name: str) -> SeparationRow:
    """Agree at Phi_M and the carrier ring, separated by the fixture."""
    row = _compute_row("carrier-ring", "fixture", fa, fb, carrier_name)
    if not row.verifies():
        raise PresentationSeparationError(
            f"the ({fa}, {fb}) row on {carrier_name!r} failed replay")
    return row


# ---------------------------------------------------------------------------
# Trajectories: one guarded move, two ambient presentations
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class TrajectoryRow:
    """One frozen guarded 1-3 move on one abstract carrier under two
    fixtures, with every value measured on both sides.

    verdict semantics (checked at construction and at replay):
    * "diverged"    -- the Phi_M flags after the move differ;
    * "convergent"  -- the after-flags agree while the before-flags
      differ (equal Phi_M under the move, different labelled payloads);
    * "inert"       -- before- and after-flags agree on both sides.
    """

    fixture_a: str
    fixture_b: str
    carrier: str
    face: tuple
    u_label: str
    phi_before_a: tuple
    defect_a: tuple
    phi_after_a: tuple
    phi_before_b: tuple
    defect_b: tuple
    phi_after_b: tuple
    before_flags: tuple
    defect_flags: tuple
    after_flags: tuple
    verdict: str
    digests: tuple

    def verifies(self) -> bool:
        try:
            fresh = _compute_trajectory(
                self.fixture_a, self.fixture_b, self.carrier, self.face,
                self.u_label)
        except (PresentationSeparationError, lc.LabelCrossingError, pm.PhiMError):
            return False
        return fresh == self


def _run_stellar(fixture_name: str, carrier_name: str, face, u_label: str):
    algebra = _algebra(fixture_name)
    carrier = instantiate(fixture_name, carrier_name)
    payload = _concretize(algebra, ABSTRACT_LABELS[u_label])
    cert = pm.stellar_subdivide(carrier, tuple(face), payload)
    if not cert.verifies(algebra):
        raise PresentationSeparationError(
            f"the frozen move certificate failed replay on {fixture_name}")
    after = pm.CupCarrier(
        algebra=algebra, name=cert.name, vertices=cert.vertices_after,
        faces=cert.faces_after, labels=cert.labels_after, closed=cert.closed)
    return cert.defect, after.phi_m(), cert.digest


def _compute_trajectory(fa: str, fb: str, carrier_name: str, face,
                        u_label: str) -> TrajectoryRow:
    if fa == fb:
        raise PresentationSeparationError("a trajectory needs two fixtures")
    if fa > fb:
        fa, fb = fb, fa
    _check_carrier_name(carrier_name)
    _check_label_name(u_label)
    if tuple(face) not in TETRA_FACES:
        raise PresentationSeparationError(
            f"a trajectory face must be one of the tetra faces, got {face}")

    phi_before_a = instantiate(fa, carrier_name).phi_m()
    defect_a, phi_after_a, digest_a = _run_stellar(fa, carrier_name, face, u_label)
    phi_before_b = instantiate(fb, carrier_name).phi_m()
    defect_b, phi_after_b, digest_b = _run_stellar(fb, carrier_name, face, u_label)

    if _xor(phi_before_a, defect_a) != phi_after_a:
        raise PresentationSeparationError("Phi_before + defect != Phi_after (a)")
    if _xor(phi_before_b, defect_b) != phi_after_b:
        raise PresentationSeparationError("Phi_before + defect != Phi_after (b)")

    before_flags = (_flag(phi_before_a), _flag(phi_before_b))
    defect_flags = (_flag(defect_a), _flag(defect_b))
    after_flags = (_flag(phi_after_a), _flag(phi_after_b))
    if after_flags[0] != after_flags[1]:
        verdict = "diverged"
    elif before_flags[0] != before_flags[1]:
        verdict = "convergent"
    else:
        verdict = "inert"

    return TrajectoryRow(
        fixture_a=fa, fixture_b=fb, carrier=carrier_name, face=tuple(face),
        u_label=u_label, phi_before_a=phi_before_a, defect_a=defect_a,
        phi_after_a=phi_after_a, phi_before_b=phi_before_b, defect_b=defect_b,
        phi_after_b=phi_after_b, before_flags=before_flags,
        defect_flags=defect_flags, after_flags=after_flags, verdict=verdict,
        digests=(digest_a, digest_b))


def trajectory_row(fa: str, fb: str, carrier_name: str, face,
                   u_label: str) -> TrajectoryRow:
    """One frozen 1-3 trajectory on two fixtures, fail-closed."""
    row = _compute_trajectory(fa, fb, carrier_name, face, u_label)
    if not row.verifies():
        raise PresentationSeparationError(
            f"the ({fa}, {fb}) trajectory on {carrier_name!r} failed replay")
    return row


# ---------------------------------------------------------------------------
# The frozen table
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class PhimMatrixEntry:
    carrier: str
    fixture: str
    payload: tuple
    flag: int
    identified: tuple


@dataclass(frozen=True)
class SeparationTable:
    """The frozen P11 fixture table, every entry measured and replayable."""

    matrix: tuple
    rows: tuple
    trajectories: tuple

    def verifies(self) -> bool:
        for entry in self.matrix:
            payload, flag = phim_measurement(entry.fixture, entry.carrier)
            if (payload, flag) != (entry.payload, entry.flag):
                return False
            if identified_pairs(entry.fixture, entry.carrier) != entry.identified:
                return False
        for row in self.rows:
            if not row.verifies():
                return False
        for traj in self.trajectories:
            if not traj.verifies():
                return False
        return True


TRAJECTORY_SPECS = (
    (("klein", "torus"), "delta", (0, 1, 2), "g2"),
    (("klein", "torus"), "odd", (0, 1, 2), "g2"),
    (("klein", "torus"), "odd", (0, 1, 2), "1"),
    (("klein", "torus"), "square", (0, 2, 3), "g2"),
    (("klein", "torus"), "square", (0, 1, 3), "g1"),
    (("sigma", "torus"), "square", (0, 2, 3), "g2"),
)


def _compute_table() -> SeparationTable:
    matrix = []
    for carrier_name in CARRIER_ORDER:
        for fixture_name in lc.FIXTURE_ORDER:
            payload, flag = phim_measurement(fixture_name, carrier_name)
            matrix.append(PhimMatrixEntry(
                carrier=carrier_name, fixture=fixture_name, payload=payload,
                flag=flag, identified=identified_pairs(fixture_name, carrier_name)))

    rows = (
        phim_ring_row("torus", "klein", "square"),
        phim_ring_row("sigma", "klein", "square"),
        phim_ring_row("s2", "torus", "square"),
        ring_fixture_row("sigma", "torus", "delta"),
        ring_fixture_row("sigma", "torus", "square"),
        ring_fixture_row("sigma", "torus", "odd"),
        ring_fixture_row("klein", "rp2", "odd"),
    )
    trajectories = tuple(
        trajectory_row(pair[0], pair[1], carrier_name, face, u_label)
        for pair, carrier_name, face, u_label in TRAJECTORY_SPECS)
    return SeparationTable(
        matrix=tuple(matrix), rows=rows, trajectories=trajectories)


def separation_table() -> SeparationTable:
    """The frozen table; every row must replay before it is returned."""
    table = _compute_table()
    if not table.verifies():
        raise PresentationSeparationError("the separation table failed replay")
    return table
