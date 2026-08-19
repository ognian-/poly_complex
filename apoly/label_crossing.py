"""K^vee-evaluated A_cup labels (lineage 2, Work 2-14; charter path P12,
second front; ``work2-13.md`` §6 step 2; the user's original question
"labelled A_cup complexes with K^vee-evaluation" realized as a label
contract extension).

Work 2-13 built the multiplication on the dual-cell chain level: the
product of two H^1 classes is the mod-2 count of crossings of their
pushed dual cycles, equal to the frozen AW cup value entrywise.  Here
that multiplication is promoted into the LABEL layer of the frozen
contract: a fully labelled polygonal carrier
(:class:`apoly.phi_m.CupCarrier`, Work 2-3, untouched) is labelled in a
new label algebra whose ``multiply`` IS the crossing count -- so the
frozen evaluator ::

    m(F)     = smile_{v in vertices(F)} ell(v),
    Phi_M(K) = sum_F m(F)

runs, unmodified, with every H^1 x H^1 product *measured* as literal
transverse intersection on the ambient surface fixture.

Three routes, one answer (measured, fail-closed, row by row):

* ROUTE CROSSING -- :class:`CrossingLabelAlgebra` (this module): labels
  are F_2 vectors over the basis (1, g_0, ..., g_{b1-1}, top); the
  product's H^1 x H^1 part is the measured crossing parity table of
  Work 2-13 (re-measured at construction through
  :func:`apoly.dual_intersection.crossing_ring` with no perturbation
  sweep; routing/role-swap stability checks still run);
* ROUTE PRESENTED -- the frozen presented rings
  (:func:`apoly.phi_m.torus_label_algebra` etc.) reached ONLY through
  an explicit transport certificate with an EXHAUSTIVE multiplicativity
  check over all element pairs (the Work-73 trap: label equality is
  alphabet-relative, and a basis change is a transported certificate,
  never a silent identification -- here the payload tuples would even
  fit syntactically, so the check is the only barrier);
* ROUTE AW -- a cochain-level expansion of Phi_M in which every H^1 x
  H^1 pairing is the frozen Alexander-Whitney cup evaluated on the
  fundamental 2-cycle (:func:`apoly.homology_labels.cup_aw` +
  :func:`apoly.homology_labels.fundamental_evaluation`), never a
  structure constant.

Measured content (all fixtures of the Work-2-13 library plus S^2): the
odd squares surface as LABEL products -- RP^2: m(x, x, 1) = top (the
generator crossed itself 3 times in 2-13); Klein: m(b, b, 1) = top and
m(a+b, a+b, 1) = top while m(a, a, 1) = 0 (the exceptional class
through the label contract); T^2/Sigma: every square 0 (alternating);
and the closed tetrahedron-boundary carrier labelled (1, x, x, x) on
RP^2 evaluates to top -- three odd faces, parity one.  The Klein
bottle carries NO presented ring in the frozen library (its relation
b^2 = a*b is not monomial; grep-verified: only ``torus_cohomology_f2``
and ``rp2_cohomology_f2`` exist) -- its labels exist here by
measurement alone, which is precisely the K^vee selling point:
presentation-free labels.

Nonclaims (honored): F_2 only (the Z-coefficient A_cup of charter §2
stays deferred, repair D2 -- over F_2 every face value is order-free);
surfaces only; no move-invariance of Phi_M is claimed (Work 2-3
measured the opposite: the tetrahedral Theta defect); the crossing
algebra is not claimed to BE the cohomology ring -- it is a measured
multiplication agreeing with AW on the named fixtures; S^2 is the
trivial row (b_1 = 0); no covers (P3), no embeddings (P8), nothing in
dimension 3.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product as _product
from typing import Iterable, Optional

from apoly import dual_intersection as di
from apoly import heegaard_data as hd
from apoly import homology_labels as hl
from apoly import phi_m as pm


class LabelCrossingError(ValueError):
    """Fail-closed error raised before any label-crossing fact is advertised."""


LABEL_CROSSING_STATEMENT = (
    "Phi_M over K^vee labels == Phi_M over presented rings (transported) "
    "== the cochain-AW expansion, on every fixture and every carrier"
)


# ---------------------------------------------------------------------------
# The fixtures (the Work-2-13 library plus the frozen S^2 boundary)
# ---------------------------------------------------------------------------


def _load_fixture(name: str):
    """The five closed fixtures, deterministically, with certificates."""
    if name == "torus":
        fixture = hl.torus_grid(3)
        cert = hl.certify_homology_f2(
            fixture, [("a", hl.row_loop(3, 0)), ("b", hl.col_loop(3, 0))]
        )
    elif name == "rp2":
        from apoly import algebra_comparison as ac

        fixture = hl.rp2_minimal()
        cert = hl.certify_homology_f2(
            fixture, [("x", ac.first_nonbounding_cycle(fixture)[0])]
        )
    elif name == "klein":
        from apoly import algebra_comparison as ac

        fixture = ac.klein_bottle(3)
        cert = hl.certify_homology_f2(
            fixture,
            [("a", ac.klein_row_loop(3)), ("b", ac.klein_column_loop(3))],
        )
    elif name == "sigma":
        fixture = hd.heegaard_splitting().sigma
        cert = hd.sigma_homology_certificate(hd.heegaard_splitting())
    elif name == "s2":
        fixture = pm.s2_boundary()
        cert = hl.certify_homology_f2(fixture, [])
    else:
        raise LabelCrossingError(f"unknown fixture name {name!r}")
    return fixture, cert


#: display names in canonical table order
FIXTURE_ORDER = ("torus", "rp2", "klein", "sigma", "s2")

#: the frozen presented rings, by fixture (None = none in the library)
_PRESENTED = {
    "torus": "H^*(T^2; F_2)",
    "rp2": "H^*(RP^2; F_2)",
    "klein": None,
    "sigma": "H^*(T^2; F_2)",
    "s2": "H^*(S^2; F_2)",
}


# ---------------------------------------------------------------------------
# The label algebra
# ---------------------------------------------------------------------------


class CrossingLabelAlgebra(pm.LabelAlgebra):
    """A_cup labels whose multiplication is the measured crossing count.

    Elements (and payloads) are F_2 coefficient tuples over the basis
    ``(1, g_0, ..., g_{b1-1}, top)``.  The product is bilinear with

    * ``1 . e_k = e_k``;
    * ``g_i . g_j`` = the MEASURED crossing parity of the pushed dual
      cycles of the canonical cocycles i, j (Work 2-13 machinery),
      landing in the top coordinate -- a surface has no degree-3 part,
      so ``H^1 . top = 0`` and ``top . top = 0`` structurally.

    The parities are measured once, at construction, through
    :func:`apoly.dual_intersection.crossing_ring` (no perturbation
    sweep; the routing/role-swap stability screens and the entrywise
    AW table equality still run there, fail-closed).
    """

    finite = True

    def __init__(self, fixture, certificate) -> None:
        record = di.crossing_ring(fixture, certificate, perturbation_limit=0)
        betti = record.betti
        if betti[0] != 1 or len(betti) != 3:
            raise LabelCrossingError(
                "a crossing label algebra needs a connected closed surface"
            )
        self.fixture = fixture
        self.certificate = certificate
        self.record = record
        self.betti = betti
        self.b1 = betti[1]
        self.dimension = self.b1 + 2
        self.name = f"K^vee labels on {fixture.name}"
        self.parities: dict[tuple[int, int], int] = {
            pair.pair: pair.crossings.parity for pair in record.pairs
        }
        self.crossing_totals: dict[tuple[int, int], int] = {
            pair.pair: pair.crossings.total for pair in record.pairs
        }

    # -- the LabelAlgebra protocol (phi_m.CupCarrier runs on exactly this) --
    def _check(self, x) -> tuple[int, ...]:
        if type(x) is not tuple or len(x) != self.dimension:
            raise LabelCrossingError(
                f"a {self.name} payload needs a tuple of length {self.dimension}"
            )
        if any(c not in (0, 1) for c in x):
            raise LabelCrossingError(f"malformed F_2 payload {x!r}")
        return x

    def zero(self):
        return tuple(0 for _ in range(self.dimension))

    def unit(self):
        out = [0] * self.dimension
        out[0] = 1
        return tuple(out)

    def add(self, x, y):
        return tuple(a ^ b for a, b in zip(self._check(x), self._check(y)))

    def multiply(self, x, y):
        x = self._check(x)
        y = self._check(y)
        b1 = self.b1
        top = self.dimension - 1
        out = [0] * self.dimension
        out[0] = x[0] & y[0]
        # H^1 part: unit scalars only (H^1 . H^1 and H^1 . top have degree >= 2)
        for i in range(1, 1 + b1):
            out[i] = (x[0] & y[i]) ^ (y[0] & x[i])
        # top part: scalar tops, plus the measured crossings
        t = (x[0] & y[top]) ^ (y[0] & x[top])
        for i in range(1, 1 + b1):
            if x[i]:
                for j in range(1, 1 + b1):
                    if y[j]:
                        t ^= self.parities[(min(i - 1, j - 1), max(i - 1, j - 1))]
        out[top] = t
        return tuple(out)

    def payload(self, x):
        return self._check(x)

    def from_payload(self, payload):
        return self._check(payload)

    def all_elements(self) -> Iterable:
        return (tuple(bits) for bits in _product((0, 1), repeat=self.dimension))

    def describe(self, x) -> str:
        x = self._check(x)
        names = ["1"] + [f"g{i}" for i in range(self.b1)] + ["top"]
        terms = [name for name, c in zip(names, x) if c]
        return " + ".join(terms) if terms else "0"

    def generator(self, name: str):
        if name == "top":
            out = [0] * self.dimension
            out[self.dimension - 1] = 1
            return tuple(out)
        if name.startswith("g") and name[1:].isdigit():
            i = int(name[1:])
            if 0 <= i < self.b1:
                out = [0] * self.dimension
                out[1 + i] = 1
                return tuple(out)
        raise LabelCrossingError(f"unknown generator {name!r}")

    # -- the AW route (cochain level, structure-constant-free) --------------
    def cup_aw_pairing(self, x, y) -> int:
        """<cup_aw(c_x, c_y), [M]> for the H^1 parts of two labels."""
        fixture = self.fixture
        basis = self._cocycles()
        edge_count = len(fixture.edges)
        c_x = [0] * edge_count
        c_y = [0] * edge_count
        for i in range(self.b1):
            if x[1 + i]:
                c_x = [a ^ b for a, b in zip(c_x, basis[i])]
            if y[1 + i]:
                c_y = [a ^ b for a, b in zip(c_y, basis[i])]
        if not any(c_x) or not any(c_y):
            return 0
        return hl.fundamental_evaluation(hl.cup_aw(fixture, c_x, c_y))

    def _cocycles(self) -> tuple[tuple[int, ...], ...]:
        """The canonical H^1 cocycle vectors (frozen lex basis)."""
        from apoly import algebra_comparison as ac

        ring = ac.cohomology_ring_f2(self.fixture, self.certificate)
        return tuple(tuple(c) for c in ring.h1_cocycles)


_ALGEBRAS: dict[str, CrossingLabelAlgebra] = {}


def algebra_by_name(name: str) -> CrossingLabelAlgebra:
    """Deterministic cached constructor (replay path for every record)."""
    if name not in _ALGEBRAS:
        fixture, cert = _load_fixture(name)
        _ALGEBRAS[name] = CrossingLabelAlgebra(fixture, cert)
    return _ALGEBRAS[name]


# ---------------------------------------------------------------------------
# The transport certificate (Work-73: explicit, never silent)
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class TransportCertificate:
    """An exhaustive-checked algebra map crossing-labels -> presented ring.

    ``images`` are presented-ring payloads for ``(g_0, ..., g_{b1-1},
    top)`` (the unit maps to the unit).  The certificate is the FULL
    multiplicativity check: ``map(x * y) == map(x) * map(y)`` for EVERY
    pair of elements of the crossing algebra (at most 16 x 16 pairs on
    the fixtures here) -- not a generator-pair spot check.
    """

    source_name: str
    target_name: str
    images: tuple[tuple[int, ...], ...]
    checked_pairs: int

    def verifies(self) -> bool:
        algebra = algebra_by_name(self.source_name)
        target = _presented_algebra(self.target_name)
        if len(self.images) != algebra.b1 + 1:
            return False
        try:
            for i in range(algebra.b1):
                target.from_payload(self.images[i])
            target.from_payload(self.images[-1])
        except Exception:
            return False

        def map_element(x):
            out = target.zero()
            if x[0]:
                out = target.add(out, target.unit())
            for i in range(algebra.b1):
                if x[1 + i]:
                    out = target.add(out, target.from_payload(self.images[i]))
            if x[algebra.dimension - 1]:
                out = target.add(out, target.from_payload(self.images[-1]))
            return out

        count = 0
        for x in algebra.all_elements():
            for y in algebra.all_elements():
                count += 1
                if map_element(algebra.multiply(x, y)) != target.multiply(
                    map_element(x), map_element(y)
                ):
                    return False
        return count == self.checked_pairs


def _presented_algebra(name: str) -> pm.PresentedRingF2:
    if name.startswith("H^*(T^2"):
        return pm.torus_label_algebra()
    if name.startswith("H^*(RP^2"):
        return pm.rp2_label_algebra()
    if name.startswith("H^*(S^2"):
        return pm.s2_label_algebra()
    raise LabelCrossingError(f"no presented algebra {name!r} in the frozen library")


def transport_certificate(
    algebra: CrossingLabelAlgebra, presented: pm.PresentedRingF2, images
) -> TransportCertificate:
    """Build and CHECK a transport (fail-closed on any failure)."""
    images = tuple(tuple(img.coefficients) for img in images)
    cert = TransportCertificate(
        source_name=_fixture_key(algebra),
        target_name=presented.ring.name,
        images=images,
        checked_pairs=(2 ** algebra.dimension) ** 2,
    )
    if not cert.verifies():
        raise LabelCrossingError(
            f"transport {algebra.name} -> {presented.ring.name} failed its "
            "exhaustive multiplicativity check (structure constants differ)"
        )
    return cert


def _fixture_key(algebra: CrossingLabelAlgebra) -> str:
    for key in FIXTURE_ORDER:
        if algebra_by_name(key).fixture.name == algebra.fixture.name:
            return key
    raise LabelCrossingError("the algebra's fixture is not in the library")


def standard_transport(name: str) -> Optional[TransportCertificate]:
    """The canonical transport for a fixture, or None (with reason) if the
    frozen library carries no presented ring for it."""
    algebra = algebra_by_name(name)
    presented_name = _PRESENTED[name]
    if presented_name is None:
        return None
    presented = _presented_algebra(presented_name)
    ring = presented.ring
    if name in ("torus", "sigma"):
        images = (ring.generator("alpha"), ring.generator("beta"),
                  ring.multiply(ring.generator("alpha"), ring.generator("beta")))
    elif name == "rp2":
        x = ring.generator("x")
        images = (x, ring.multiply(x, x))
    else:  # s2
        images = (ring.generator("u"),)
    return transport_certificate(algebra, presented, images)


def transport_unavailable_reason(name: str) -> Optional[str]:
    if _PRESENTED[name] is not None:
        return None
    return (
        "no presented Klein ring exists in the frozen modules (the relation "
        "b^2 = a*b is not monomial; grep: only torus_cohomology_f2 and "
        "rp2_cohomology_f2) -- labels here are measured, presentation-free"
    )


# ---------------------------------------------------------------------------
# The carriers and the three routes
# ---------------------------------------------------------------------------


def labelled_carriers(algebra: CrossingLabelAlgebra):
    """Deterministic carrier set: primitives for frozen CupCarriers.

    Returns ``(name, closed, vertices, faces, labels)`` tuples where
    ``labels`` are raw crossing-algebra payloads.
    """
    b1 = algebra.b1
    unit = algebra.unit()
    top = algebra.generator("top")
    out = []
    # C1: the closed tetrahedron boundary, fully labelled
    if b1 == 2:
        c1 = (unit, algebra.generator("g0"), algebra.generator("g1"),
              algebra.add(algebra.generator("g0"), algebra.generator("g1")))
    elif b1 == 1:
        g = algebra.generator("g0")
        c1 = (unit, g, g, g)
    else:
        c1 = (unit, top, top, top)
    out.append((
        "tetra",
        True,
        (0, 1, 2, 3),
        ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)),
        tuple((v, payload) for v, payload in enumerate(c1)),
    ))
    # C2: the square rows (one open triangle each)
    if b1 >= 1:
        out.append((
            "square-g0",
            False,
            (0, 1, 2),
            ((0, 1, 2),),
            ((0, algebra.generator("g0")), (1, algebra.generator("g0")), (2, unit)),
        ))
    if b1 == 2:
        out.append((
            "square-g1",
            False,
            (0, 1, 2),
            ((0, 1, 2),),
            ((0, algebra.generator("g1")), (1, algebra.generator("g1")), (2, unit)),
        ))
        out.append((
            "square-exceptional",
            False,
            (0, 1, 2),
            ((0, 1, 2),),
            (
                (0, algebra.add(algebra.generator("g0"), algebra.generator("g1"))),
                (1, algebra.add(algebra.generator("g0"), algebra.generator("g1"))),
                (2, unit),
            ),
        ))
    # C3: top-mixed labels (the top coordinate as a label)
    out.append((
        "top-mixed",
        False,
        (0, 1, 2),
        ((0, 1, 2),),
        ((0, top), (1, unit), (2, unit)),
    ))
    if b1 >= 1:
        out.append((
            "top-kills",
            False,
            (0, 1, 2),
            ((0, 1, 2),),
            ((0, top), (1, algebra.generator("g0")), (2, algebra.generator("g0"))),
        ))
    # C4: the fixture as its own carrier, vertex 0 labelled unit
    if b1 >= 1:
        fixture = algebra.fixture
        labels = []
        for pos, v in enumerate(fixture.vertices):
            if pos == 0:
                labels.append((v, unit))
            else:
                labels.append((v, algebra.generator(f"g{pos % b1}")))
        out.append((
            "self-carrier",
            True,
            tuple(fixture.vertices),
            tuple(tuple(sorted(t)) for t in fixture.triangles),
            tuple(labels),
        ))
    return tuple(out)


def _carrier(algebra, primitives):
    name, closed, vertices, faces, labels = primitives
    return pm.CupCarrier(
        algebra=algebra,
        name=f"{algebra.fixture.name} / {name}",
        vertices=vertices,
        faces=faces,
        labels=labels,
        closed=closed,
    )


def phi_aw(algebra: CrossingLabelAlgebra, primitives) -> tuple[int, ...]:
    """ROUTE AW: the cochain-level expansion of Phi_M.

    For each face, ``m(F) = prod_v (a0(v) + h_v + t(v).top)`` expands
    (a surface has no degree-3 part; ``top . anything-but-unit = 0``) to

    * unit part   ``prod_v a0(v)``;
    * H^1 part    ``sum_v h_v . prod_{w != v} a0(w)``;
    * top part    ``sum_{u < v} <cup_aw(c_u, c_v)> . prod_{w not in {u,v}} a0(w)
                   + sum_v t(v) . prod_{w != v} a0(w)``,

    where ``c_u`` is the F_2 sum of the canonical cocycles weighted by
    the H^1 label coefficients -- every pairing is the frozen AW cup on
    actual cochains, never a structure constant.
    """
    _, _, _, faces, label_pairs = primitives
    table = dict(label_pairs)
    b1 = algebra.b1
    dim = algebra.dimension
    out = [0] * dim
    for face in faces:
        parts = [table[v] for v in face]
        a0 = [p[0] for p in parts]
        hs = [p[1:1 + b1] for p in parts]
        ts = [p[dim - 1] for p in parts]
        # unit part
        u = 1
        for a in a0:
            u &= a
        out[0] ^= u
        # H^1 part
        for i, h in enumerate(hs):
            scalar = 1
            for k, a in enumerate(a0):
                if k != i:
                    scalar &= a
            if scalar:
                for c in range(b1):
                    out[1 + c] ^= h[c]
        # top part: cup pairings + scalar tops
        for i in range(len(parts)):
            scalar = 1
            for k, a in enumerate(a0):
                if k != i:
                    scalar &= a
            if scalar and ts[i]:
                out[dim - 1] ^= 1
        for i in range(len(parts)):
            for j in range(i + 1, len(parts)):
                scalar = 1
                for k, a in enumerate(a0):
                    if k not in (i, j):
                        scalar &= a
                if scalar:
                    left = (0,) + tuple(hs[i])
                    right = (0,) + tuple(hs[j])
                    out[dim - 1] ^= algebra.cup_aw_pairing(left, right)
    return tuple(out)


@dataclass(frozen=True)
class LabelRow:
    """One measured row: a carrier, its Phi_M under every route."""

    fixture_name: str
    carrier_name: str
    closed: bool
    vertex_count: int
    face_count: int
    labels: tuple[tuple[int, tuple[int, ...]], ...]
    phi_crossing: tuple[int, ...]
    phi_presented: Optional[tuple[int, ...]]
    phi_aw: tuple[int, ...]
    transport_target: Optional[str]

    def verifies(self) -> bool:
        return self == _build_row(self.fixture_name, self.carrier_name)


def _build_row(fixture_name: str, carrier_name: str) -> LabelRow:
    algebra = algebra_by_name(fixture_name)
    primitives = next(
        p for p in labelled_carriers(algebra) if p[0] == carrier_name
    )
    carrier = _carrier(algebra, primitives)
    phi_crossing = algebra.payload(carrier.phi_m())
    phi_aw_value = phi_aw(algebra, primitives)
    transport = standard_transport(fixture_name)
    if transport is not None:
        target = _presented_algebra(transport.target_name)

        def map_payload(p):
            out = target.zero()
            if p[0]:
                out = target.add(out, target.unit())
            for i in range(algebra.b1):
                if p[1 + i]:
                    out = target.add(out, target.from_payload(transport.images[i]))
            if p[algebra.dimension - 1]:
                out = target.add(out, target.from_payload(transport.images[-1]))
            return target.payload(out)

        presented_carrier = pm.CupCarrier(
            algebra=target,
            name=f"{carrier.name} (presented)",
            vertices=primitives[2],
            faces=primitives[3],
            labels=tuple((v, map_payload(p)) for v, p in primitives[4]),
            closed=primitives[1],
        )
        phi_presented = target.payload(presented_carrier.phi_m())
        transport_target = transport.target_name
    else:
        phi_presented = None
        transport_target = None
    if not (phi_crossing == phi_aw_value and (
        phi_presented is None or phi_crossing == phi_presented
    )):
        raise LabelCrossingError(
            f"{fixture_name}/{carrier_name}: the routes disagree"
        )
    return LabelRow(
        fixture_name=fixture_name,
        carrier_name=carrier_name,
        closed=primitives[1],
        vertex_count=len(primitives[2]),
        face_count=len(primitives[3]),
        labels=primitives[4],
        phi_crossing=phi_crossing,
        phi_presented=phi_presented,
        phi_aw=phi_aw_value,
        transport_target=transport_target,
    )


def label_crossing_table() -> tuple[LabelRow, ...]:
    """The full measured table (every fixture, every carrier, three routes)."""
    rows = []
    for fixture_name in FIXTURE_ORDER:
        algebra = algebra_by_name(fixture_name)
        for primitives in labelled_carriers(algebra):
            rows.append(_build_row(fixture_name, primitives[0]))
    return tuple(rows)
