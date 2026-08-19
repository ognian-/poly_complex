"""Work 2-17: the P12 fourth front -- Theta as a K^vee-valued cochain.

Work 2-3 section 7 measured the untwisted label-sum remark on the three
presented rings: ``sum_{(a,b,c)} a*b*c = (sum a)(sum b)(sum c) = 0`` --
an untwisted state sum over the label algebra carries no information
(W43's ``Z_epsilon`` separates through its twist, cited, never
re-implemented).  This module re-measures that remark under the
Work-2-14 crossing (K^vee-valued) labels -- the Klein bottle included,
which has no presented ring at all -- and promotes the defect cochain
itself:

* ``Theta(w,x,y,z) = wxy + wxz + wyz + xyz`` is the tetrahedron-boundary
  state sum (the triangle state ``abc`` summed over the four faces);
* the TRIANGLE level: ``sum over all triples of abc`` (the Work-2-3
  remark, re-measured per crossing algebra) and the element sum;
* the TETRAHEDRON level: ``sum over all quadruples of Theta`` -- both
  untwisted state sums measured to vanish on every fixture;
* the COCHAIN level: Theta is S_4-symmetric (measured on every
  quadruple against all 24 permutations) and CLOSED under the
  4-simplex boundary: the sum of Theta over the five tetrahedra of
  every ordered quintuple vanishes (measured exhaustively).  The
  closure is structural for tetrahedron-BOUNDARY state sums -- every
  triangle term appears exactly twice on the 4-simplex boundary --
  and NOT for arbitrary tetra-functions: a wrong grouping and a
  twisted pseudo-state both fail closure (measured as controls in
  the experiment), so the closure sweep is a genuine detector, and
  every measurement is triangulated by route agreement with the
  frozen engines (``pm.theta`` and the Work-2-15 expansion) and by
  move unification rows: one frozen guarded 1-3 and one frozen
  guarded 2-2 per fixture, each defect equal to Theta of the four
  labels, read off replayable certificates;
* the VALUE level: the full K^vee value distribution of Theta over all
  quadruples (the Work-2-15 zero bin extended to every value; ring-blind
  count-multiplicity comparisons only).

Constructor stance throughout: fail-closed screens, replayable
records, payloads never identified across rings.
"""

from __future__ import annotations

from dataclasses import dataclass
from itertools import permutations, product
from typing import Dict, Tuple

from apoly import label_crossing as lc
from apoly import label_moves as lm
from apoly import phi_m as pm


class ThetaStateError(ValueError):
    """Fail-closed screen for the Theta state measurements."""


NAIVE_SAMPLE_SIZE = 512
ROUTE_SAMPLE_STRIDE = 1024

#: the unification quadruple per fixture (abstract label names over
#: (unit, g0[, g1], top)); each is chosen to have a NONZERO defect so
#: the equality it witnesses is non-vacuous.
UNIFICATION_QUADS = {
    "torus": ("1", "g0", "g1", "g0+g1"),
    "sigma": ("1", "g0", "g1", "g0+g1"),
    "klein": ("1", "g1", "g1", "g1"),
    "rp2": ("1", "g0", "g0", "g0"),
    "s2": ("1", "1", "top", "1"),
}


def _algebra(fixture_name: str) -> lc.CrossingLabelAlgebra:
    try:
        return lc.algebra_by_name(fixture_name)
    except lc.LabelCrossingError as exc:
        raise ThetaStateError(
            f"unknown fixture name {fixture_name!r}") from exc


def _check_fixture(fixture_name: str) -> None:
    if fixture_name not in lc.FIXTURE_ORDER:
        raise ThetaStateError(
            f"unknown fixture name {fixture_name!r}")


def _xor(p: Tuple[int, ...], q: Tuple[int, ...]) -> Tuple[int, ...]:
    return tuple(a ^ b for a, b in zip(p, q))


def _xor3(p, q, r):
    return _xor(_xor(p, q), r)


def e3_payload(algebra: lc.CrossingLabelAlgebra, quad) -> Tuple[int, ...]:
    """ROUTE EXPANSION: Theta by the frozen Work-2-15 term expansion."""
    elements = tuple(algebra.from_payload(p) for p in quad)
    return algebra.payload(lm.theta_expansion(algebra, *elements))


def _mul_table(algebra) -> Dict[Tuple[int, ...], Dict[Tuple[int, ...], Tuple[int, ...]]]:
    """The full multiplication table over payload tuples (fresh)."""
    elements = sorted(algebra.payload(x) for x in algebra.all_elements())
    table = {}
    for p in elements:
        fp = algebra.from_payload(p)
        table[p] = {
            q: algebra.payload(algebra.multiply(fp, algebra.from_payload(q)))
            for q in elements
        }
    return table


def _table_e3(table, w, x, y, z):
    """ROUTE TABLE: Theta via the table -- w(xy+xz+yz) + x(yz)."""
    xy = table[x][y]
    xz = table[x][z]
    yz = table[y][z]
    return _xor(table[w][_xor3(xy, xz, yz)], table[x][yz])


def _table_triangle(table, a, b, c):
    return table[table[a][b]][c]


def _annihilators(table, elements, zero):
    return tuple(
        p for p in elements
        if all(table[p][u] == zero for u in elements)
    )


# ---------------------------------------------------------------------------
# The per-fixture state record
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class ThetaStateRecord:
    """Every untwisted state measurement for one fixture.

    All sums are measured through the table engine and cross-checked
    against the frozen engines on deterministic samples
    (``route_samples`` quadruples agree with ``pm.theta`` AND the
    Work-2-15 expansion); ``naive_sample_size`` ordered quintuples are
    additionally checked through the plain five-tetrahedron loop, the
    un-regrouped form of the cocycle sweep.
    """

    fixture: str
    element_count: int
    element_sum: Tuple[int, ...]
    triangle_sum: Tuple[int, ...]
    triangle_count: int
    tetra_sum: Tuple[int, ...]
    quadruple_count: int
    histogram: Tuple[Tuple[Tuple[int, ...], int], ...]
    zero_count: int
    distinct_values: int
    symmetry_violations: int
    symmetry_checks: int
    cocycle_violations: int
    quintuple_count: int
    naive_sample_size: int
    rich_naive_size: int
    annihilators: Tuple[Tuple[int, ...], ...]
    route_samples: int
    samples: Tuple[Tuple[str, Tuple[Tuple[int, ...], ...], Tuple[int, ...]], ...]

    def verifies(self) -> bool:
        try:
            fresh = _compute_record(self.fixture)
        except (ThetaStateError, lc.LabelCrossingError, pm.PhiMError):
            return False
        return fresh == self


def _compute_record(fixture_name: str) -> ThetaStateRecord:
    _check_fixture(fixture_name)
    algebra = _algebra(fixture_name)
    table = _mul_table(algebra)
    elements = sorted(table)
    zero = algebra.payload(algebra.zero())
    unit = algebra.payload(algebra.unit())
    n = len(elements)

    # element sum and the triangle state sum (the Work-2-3 remark)
    element_sum = zero
    for p in elements:
        element_sum = _xor(element_sum, p)
    triangle_sum = zero
    for a in elements:
        for b in elements:
            for c in elements:
                triangle_sum = _xor(
                    triangle_sum, _table_triangle(table, a, b, c))

    # the tetra state sum, the histogram, the symmetry sweep, the samples
    tetra_sum = zero
    counts: Dict[Tuple[int, ...], int] = {}
    perms = tuple(permutations(range(4)))
    symmetry_violations = 0
    first_nonzero = None
    all_ones = (unit, unit, unit, unit)
    if algebra.b1 >= 2:
        inert = (unit, algebra.payload(algebra.generator("g0")),
                 algebra.payload(algebra.generator("g1")),
                 algebra.payload(algebra.generator("g0")))
    elif algebra.b1 == 1:
        g = algebra.payload(algebra.generator("g0"))
        inert = (unit, g, g, g)
    else:
        inert = None
    route_samples = 0
    for i, quad in enumerate(product(elements, repeat=4)):
        value = _table_e3(table, *quad)
        tetra_sum = _xor(tetra_sum, value)
        counts[value] = counts.get(value, 0) + 1
        base = value
        for perm in perms:
            if _table_e3(
                    table, quad[perm[0]], quad[perm[1]],
                    quad[perm[2]], quad[perm[3]]) != base:
                symmetry_violations += 1
                break
        if first_nonzero is None and value != zero:
            first_nonzero = (quad, value)
        if i % ROUTE_SAMPLE_STRIDE == 0:
            elements_ = tuple(algebra.from_payload(p) for p in quad)
            frozen = algebra.payload(pm.theta(algebra, *elements_))
            expansion = e3_payload(algebra, quad)
            if frozen != value or expansion != value:
                raise ThetaStateError(
                    f"route disagreement on {fixture_name} at {quad}")
            route_samples += 1

    # the cocycle sweep, regrouped: for the ordered base quadruple
    # (w,x,y,z) and every u, the five-tetra sum is
    #   C + Q.u   with C, Q built from the four u-free triples;
    # violations are counted per ordered QUINTUPLE.
    ann = _annihilators(table, elements, zero)
    ann_set = set(ann)
    cocycle_violations = 0
    for w in elements:
        for x in elements:
            for y in elements:
                for z in elements:
                    c = _table_e3(table, w, x, y, z)
                    big_c = c
                    big_q = zero
                    for triple in ((x, y, z), (w, y, z), (w, x, z),
                                   (w, x, y)):
                        a, b, d = triple
                        big_c = _xor(
                            big_c, table[a][table[b][d]])
                        big_q = _xor(
                            big_q, _xor3(table[a][b], table[a][d],
                                         table[b][d]))
                    if big_c != zero or big_q not in ann_set:
                        row = table[big_q]
                        for u in elements:
                            if _xor(big_c, row[u]) != zero:
                                cocycle_violations += 1

    # the naive five-tetrahedron witness loops (un-regrouped form):
    # first the leading corner, then a RICH subset containing the unit,
    # the generators, their sum and top (the corner sample alone would
    # be nearly vacuous -- self-caught defect of this work's draft).
    checked = 0
    for quintuple in product(elements, repeat=5):
        if checked >= NAIVE_SAMPLE_SIZE:
            break
        s = zero
        for drop in range(5):
            tetra = quintuple[:drop] + quintuple[drop + 1:]
            s = _xor(s, _table_e3(table, *tetra))
        if s != zero:
            raise ThetaStateError(
                f"the naive pentachoron witness failed on {fixture_name}")
        checked += 1
    rich = {zero, unit, algebra.payload(algebra.generator("top"))}
    if algebra.b1 >= 2:
        rich.add(algebra.payload(algebra.generator("g0")))
        rich.add(algebra.payload(algebra.generator("g1")))
        rich.add(algebra.payload(algebra.add(
            algebra.generator("g0"), algebra.generator("g1"))))
    elif algebra.b1 == 1:
        g = algebra.payload(algebra.generator("g0"))
        rich.add(g)
    rich_checked = 0
    for quintuple in product(sorted(rich), repeat=5):
        s = zero
        for drop in range(5):
            tetra = quintuple[:drop] + quintuple[drop + 1:]
            s = _xor(s, _table_e3(table, *tetra))
        if s != zero:
            raise ThetaStateError(
                f"the rich pentachoron witness failed on {fixture_name}")
        rich_checked += 1

    samples = [("all-ones", all_ones, _table_e3(table, *all_ones))]
    if first_nonzero is not None:
        samples.append(("first-nonzero", first_nonzero[0],
                        first_nonzero[1]))
    if inert is not None:
        samples.append(("inert-mesh", inert, _table_e3(table, *inert)))

    return ThetaStateRecord(
        fixture=fixture_name, element_count=n, element_sum=element_sum,
        triangle_sum=triangle_sum, triangle_count=n ** 3,
        tetra_sum=tetra_sum, quadruple_count=n ** 4,
        histogram=tuple(sorted(counts.items())),
        zero_count=counts.get(zero, 0), distinct_values=len(counts),
        symmetry_violations=symmetry_violations,
        symmetry_checks=(n ** 4) * 24,
        cocycle_violations=cocycle_violations, quintuple_count=n ** 5,
        naive_sample_size=checked, rich_naive_size=rich_checked,
        annihilators=ann,
        route_samples=route_samples, samples=tuple(samples))


def theta_state_record(fixture_name: str) -> ThetaStateRecord:
    """The per-fixture state record; must replay before it is returned."""
    record = _compute_record(fixture_name)
    if not record.verifies():
        raise ThetaStateError(
            f"the {fixture_name} state record failed replay")
    return record


# ---------------------------------------------------------------------------
# Move unification rows (frozen certificates, two groupings of Theta)
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class DefectUnificationRow:
    """One frozen guarded move whose defect equals Theta of its labels.

    The 1-3 row evaluates Theta as the stellar grouping
    ``u(ab+bc+ca)+abc``; the 2-2 row evaluates the SAME quadruple as the
    flip grouping ``(a+b)(cd)+(ab)(c+d)`` -- two different groupings,
    one measured value, read off replayable frozen certificates.
    """

    fixture: str
    kind: str
    quad: Tuple[Tuple[int, ...], ...]
    defect: Tuple[int, ...]
    e3_value: Tuple[int, ...]
    vertices: Tuple[int, ...]
    faces: Tuple[Tuple[int, ...], ...]
    labels: Tuple[Tuple[int, object], ...]
    target: Tuple[int, ...]
    digest: str

    def verifies(self) -> bool:
        try:
            fresh = _compute_unification(self.fixture, self.kind)
        except (ThetaStateError, lc.LabelCrossingError, pm.PhiMError):
            return False
        return fresh == self


def _quad_payloads(algebra, fixture_name: str):
    names = UNIFICATION_QUADS[fixture_name]
    out = []
    for name in names:
        if name == "1":
            out.append(algebra.payload(algebra.unit()))
        elif name == "top":
            out.append(algebra.payload(algebra.generator("top")))
        elif name == "g0+g1":
            out.append(algebra.payload(algebra.add(
                algebra.generator("g0"), algebra.generator("g1"))))
        else:
            out.append(algebra.payload(algebra.generator(name)))
    return tuple(out)


def _compute_unification(fixture_name: str, kind: str) -> DefectUnificationRow:
    _check_fixture(fixture_name)
    if kind not in ("1-3", "2-2"):
        raise ThetaStateError(f"unknown move kind {kind!r}")
    algebra = _algebra(fixture_name)
    quad = _quad_payloads(algebra, fixture_name)

    if kind == "1-3":
        vertices = (0, 1, 2)
        faces = ((0, 1, 2),)
        labels = ((0, quad[1]), (1, quad[2]), (2, quad[3]))
        target = (0, 1, 2)
    else:
        vertices = (0, 1, 2, 3)
        faces = ((0, 1, 2), (0, 1, 3))
        labels = ((0, quad[0]), (1, quad[1]), (2, quad[2]), (3, quad[3]))
        target = (0, 1)
    carrier = pm.CupCarrier(
        algebra=algebra, name=f"theta-unify-{kind}", vertices=vertices,
        faces=faces, labels=labels, closed=False)

    if kind == "1-3":
        cert = pm.stellar_subdivide(carrier, target, quad[0])
    else:
        cert = pm.edge_flip(carrier, target)
    if not cert.verifies(algebra):
        raise ThetaStateError(
            f"the frozen {kind} certificate failed replay on {fixture_name}")
    e3_value = e3_payload(algebra, quad)
    if cert.defect != e3_value:
        raise ThetaStateError(
            f"the {kind} defect is not Theta on {fixture_name}: "
            f"{cert.defect} vs {e3_value}")
    return DefectUnificationRow(
        fixture=fixture_name, kind=kind, quad=quad, defect=cert.defect,
        e3_value=e3_value, vertices=vertices, faces=faces, labels=labels,
        target=tuple(target), digest=cert.digest)


def defect_unification_row(fixture_name: str, kind: str) -> DefectUnificationRow:
    """One unification row; must replay before it is returned."""
    row = _compute_unification(fixture_name, kind)
    if not row.verifies():
        raise ThetaStateError(
            f"the {fixture_name} {kind} unification row failed replay")
    return row


# ---------------------------------------------------------------------------
# The frozen table
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class ThetaStateTable:
    """All state records and unification rows, measured and replayable."""

    records: Tuple[ThetaStateRecord, ...]
    rows: Tuple[DefectUnificationRow, ...]

    def verifies(self) -> bool:
        return all(r.verifies() for r in self.records) and \
            all(r.verifies() for r in self.rows)


def _compute_table() -> ThetaStateTable:
    records = tuple(theta_state_record(name) for name in lc.FIXTURE_ORDER)
    rows = tuple(
        defect_unification_row(name, kind)
        for name in lc.FIXTURE_ORDER for kind in ("1-3", "2-2"))
    for record in records:
        if record.element_sum != _algebra(record.fixture).payload(
                _algebra(record.fixture).zero()):
            raise ThetaStateError("the element sum must vanish")
        if record.triangle_sum != _algebra(record.fixture).payload(
                _algebra(record.fixture).zero()):
            raise ThetaStateError("the triangle state sum must vanish")
        if record.tetra_sum != _algebra(record.fixture).payload(
                _algebra(record.fixture).zero()):
            raise ThetaStateError("the tetra state sum must vanish")
        if record.symmetry_violations or record.cocycle_violations:
            raise ThetaStateError(
                f"Theta is not a measured cocycle on {record.fixture}")
    return ThetaStateTable(records=records, rows=rows)


def theta_state_table() -> ThetaStateTable:
    """The frozen table; every record must replay before it is returned."""
    table = _compute_table()
    if not table.verifies():
        raise ThetaStateError("the Theta state table failed replay")
    return table
