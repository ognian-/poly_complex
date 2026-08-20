"""The even part of the ``Z`` correction as a standalone object
(lineage 2, Work 2-22; the continuation named in ``work2-21.md``
section 8: the ``P6`` move-invariance probe of the *interaction* the
``Z`` layer exposes — where does the ``F_2``-blind even burden carry
topological information?).

Work 2-21 left the even burden as *measured mass*: every ``Z`` defect
splits as ``defect = Theta_Z - 2 * killed`` (Work 2-20), the universal
tetrahedron patch alone over-corrects by exactly ``2 * star``, and the
even correction always costs ``l^1``-mass ``>= 2``.  This module makes
the even part a standalone object and measures it at TWO levels:

* **the transport level** (the Work-2-20 cap/pairing machinery): the
  canonical even/odd split of every defect transports to the frozen
  oriented fixtures (grid torus, ``Sigma_2``, ``S^2``) as integral
  chains — degree-1 monomials along the frozen dual cocycles (capped
  to a 1-cycle, class coordinates ``<dual_i, c cap [M]>``), degree-2
  monomials along the declared top representative (capped to a
  0-chain).  Measured per quadruple: the class of the even part ``E``
  (when is the even burden class-visible?), the class shift
  ``2 * class(killed)`` (the correction's integral class information —
  invisible mod 2, screened by the parity bridge
  ``class(defect) == class(Theta) mod 2``), the transport-linearity
  screen ``transport(2k) == 2 transport(k)``, and the cup-matrix
  identity ``class(x) == cup_matrix^T x_1`` screened against the
  frozen Work-2-20 duality tables;
* **the boundary question** (the ``work2-21.md`` section 8 question,
  answered at both levels): a transported 1-cycle is measured for
  boundary membership by an exact rational solve of ``d2 x = z``
  (deterministic lexicographic pivots), with the canonical solution's
  integrality recorded and the agreement screen ``solvable <=> class
  coordinates vanish`` enforced fail-closed on every solved cycle
  (free ``H_1`` measured on the declared fixtures); the 0-chain
  reading gets the mirrored ``d1 y = w`` verdict with its own
  agreement screen.  On the CARRIER the literal section-8 phrasing is
  measured and FALSIFIED: the even chain ``2 * (born faces)`` on a
  real after-carrier is NOT closed — its boundary is ``2 * link``,
  where the link cycle is the killed face's would-be boundary; the
  link cycle itself bounds the born chain (``n = 1``: no torsion
  obstruction), so the even burden has NO chain-level shadow on any
  declared carrier — it is a value-level (ring-level) phenomenon.
  The before/after propagated orientations agree up to one measured
  global sign on the common subcomplex, and the link identity
  ``d(born) = t * d(killed)`` holds with one measured global sign.

``M = pt`` is the honest degeneration: the point ring's even burdens
are pure constants, the transport declares no reading for them (the
Work-2-3 ``M = pt`` shadow, now phrased as transport resolution), and
the census records every even defect as class-invisible by
construction — fail-closed if a non-constant even part ever appears.

Anti-forgery discipline (Work 79, verbatim): no certificate consults
``Phi`` or any polynomial-equality oracle; canonical witnesses are
lexicographic over payload tuples alone; every row replays its full
measurement; every tampered row, non-cycle "verdict", or forged chain
identity fails closed with :class:`PhiEvenError`.  The census's fast
transport path is screened against the frozen public transport
(:func:`transport_split` — ``cap_z_1``/``cap_z_2``/``solve_dual_cocycles``
called directly) on deterministic strided witnesses.  This module only
reads the frozen layers (``apoly.phi_m``, ``apoly.phi_z``) and never
mutates them; the fixture modules
(``homology_labels``, ``algebra_comparison``, ``gauge_intersection``)
are imported lazily inside the menu/table functions, exactly as in
Work 2-20.

Scope guards (honoured): no move-invariance claim of any kind (the
Work-2-3/2-20 verdicts stand); the censuses are box-scoped over the
Work-2-20 generator boxes; the boundary verdicts are the canonical
solver's verdicts plus explicit witnesses — no lattice/saturation
claim (a fractional canonical solution does not decide integral
boundary membership in general); the boundary/class agreement screens
are fixture-scoped (free ``H_1`` measured on the declared fixtures);
no ``Z`` labels on non-orientable carriers; no state sums, no covers,
no rewrite systems, no dimension 3; constructor stance throughout.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Sequence

from apoly import phi_m as pm
from apoly import phi_z as pz

__all__ = [
    "PhiEvenError",
    "EvenSplit",
    "even_odd_split",
    "killed_value",
    "born_value",
    "fixture_menu",
    "top_representative",
    "TransportedReading",
    "transport_split",
    "BoundaryVerdict",
    "boundary_verdict",
    "zero_boundary_verdict",
    "FixtureContext",
    "EvenCensusRow",
    "classify_even_parts",
    "carrier_oriented_triangles",
    "carrier_chain_complex",
    "rank_over_q",
    "carrier_betti1",
    "carrier_from_fixture",
    "EvenChainRow",
    "measure_even_chain",
    "even_part_table",
]


class PhiEvenError(ValueError):
    """Fail-closed error raised before any even-part fact is advertised."""


def _require_ring(algebra) -> pz.GradedZRing:
    if type(algebra) is not pz.GradedZRing:
        raise PhiEvenError("the even-part contract needs an exact GradedZRing")
    return algebra


# ---------------------------------------------------------------------------
# The canonical even/odd split
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class EvenSplit:
    """``element = even + odd`` with ``odd`` the ``{0,1}``-lift of the
    mod-2 reduction (canonical) and ``even`` coefficient-wise even.

    ``even`` is the canonical even part: ``element - lift(element
    mod 2)`` — every coefficient reduced to the nearest even integer
    below it (``-1 -> -2 + 1``).  ``nonzero_even`` is ``even != 0``,
    i.e. SOME coefficient lies outside ``{0,1}`` — a strictly larger
    census than Work 2-20's ``even_nonzero`` (nonzero over ``Z`` AND
    zero mod 2): the all-even defects split to ``even == element !=
    0``, but a ``-1`` coefficient also contributes ``-2`` to the even
    part while remaining mod-2 visible.  Both counts are recorded and
    cross-checked in :func:`classify_even_parts`."""

    even: object
    odd: object
    nonzero_even: bool

    def verifies(self, ring, element) -> bool:
        _require_ring(ring)
        if self.even.ring != ring or self.odd.ring != ring:
            return False
        if ring.add(self.even, self.odd) != element:
            return False
        if not all(c % 2 == 0 for c in self.even.coefficients):
            return False
        if not all(c in (0, 1) for c in self.odd.coefficients):
            return False
        return self.nonzero_even == any(self.even.coefficients)


def even_odd_split(ring, element) -> EvenSplit:
    """The canonical split, screened: ``even + odd == element``, ``odd``
    coefficients in ``{0,1}``, ``even`` coefficients even."""
    _require_ring(ring)
    odd = []
    even = []
    for c in element.coefficients:
        o = c % 2
        odd.append(o)
        even.append(c - o)
    split = EvenSplit(
        even=type(element)(ring, tuple(even)),
        odd=type(element)(ring, tuple(odd)),
        nonzero_even=any(even),
    )
    if not split.verifies(ring, element):
        raise PhiEvenError("the canonical split failed its screens")
    return split


# ---------------------------------------------------------------------------
# killed / born values with the Work-2-20/2-21 identities re-measured
# ---------------------------------------------------------------------------

def _fold3(ring, a, b, c):
    return ring.multiply(ring.multiply(a, b), c)


def killed_value(ring, move: str, args):
    """The killed faces' value: 1-3 ``fold(a,b,c)``; 2-2 ``fold(a,b,c)
    + fold(a,b,d)`` (the Work-2-21 ``killed``)."""
    _require_ring(ring)
    if move == "1-3":
        a, b, c, _ = args
        return _fold3(ring, a, b, c)
    if move == "2-2":
        a, b, c, d = args
        return ring.add(_fold3(ring, a, b, c), _fold3(ring, a, b, d))
    raise PhiEvenError(f"unknown move kind {move!r}")


def born_value(ring, move: str, args):
    """The born faces' value (the Work-2-21 ``star``)."""
    _require_ring(ring)
    if move == "1-3":
        a, b, c, u = args
        return ring.add(
            ring.add(_fold3(ring, a, b, u), _fold3(ring, a, c, u)), _fold3(ring, b, c, u)
        )
    if move == "2-2":
        a, b, c, d = args
        return ring.add(_fold3(ring, a, c, d), _fold3(ring, b, c, d))
    raise PhiEvenError(f"unknown move kind {move!r}")


def _defect(ring, move: str, args):
    if move == "1-3":
        return pz.stellar_defect_z(ring, *args)
    if move == "2-2":
        return pz.flip_defect_z(ring, *args)
    raise PhiEvenError(f"unknown move kind {move!r}")


def _screen_move_identities(ring, move: str, args) -> None:
    """The Work-2-20/2-21 identities, re-measured fail-closed:
    ``defect = born - killed = Theta_Z - 2 * killed`` and
    ``Theta_Z = born + killed``."""
    defect = _defect(ring, move, args)
    killed = killed_value(ring, move, args)
    born = born_value(ring, move, args)
    if ring.add(defect, killed) != born:
        raise PhiEvenError("defect + killed != born (identity screen failed)")
    theta = pz.theta_z(ring, *args)
    if theta != ring.add(born, killed):
        raise PhiEvenError("Theta != born + killed (identity screen failed)")
    if ring.add(defect, ring.add(killed, killed)) != theta:
        raise PhiEvenError("defect + 2*killed != Theta (identity screen failed)")


# ---------------------------------------------------------------------------
# The frozen fixture menu, the top representative, the transport
# ---------------------------------------------------------------------------

def fixture_menu() -> dict:
    """The frozen fixture menu (Work 2-20's choices, verbatim): the
    grid torus with its row/column cycles, ``Sigma_2`` with the frozen
    named cycles (generator order), the tetrahedron ``S^2`` with no
    1-cycles.  ``M = pt`` declares NO fixture (the reading degenerates
    — recorded honestly by the census)."""
    from apoly import algebra_comparison as ac
    from apoly import gauge_intersection as gl

    return {
        "torus": (hl_torus(), [("a", hl_row()), ("b", hl_col())]),
        "sigma2": (ac.genus_two_surface(3)[0], list(gl.sigma2_named_cycles())),
        "s2": (pm.s2_boundary(), []),
    }


def hl_torus():
    from apoly import homology_labels as hl

    return hl.torus_grid(3)


def hl_row():
    from apoly import homology_labels as hl

    return hl.row_loop(3, 0)


def hl_col():
    from apoly import homology_labels as hl

    return hl.col_loop(3, 0)


def _degree_profile(ring):
    """``(degree-1 monomial positions with their generator slot,
    degree-2 monomial positions, degree-0 position)`` — by the WEIGHTED
    degree (``sum e_i deg_i`` — ``S^2``'s generator has exponent 1 but
    degree 2); fail-closed if the transport would need a degree it
    does not declare."""
    one_slots = []
    two_slots = []
    zero_slot = None
    for position, mono in enumerate(ring.basis):
        total = sum(e * d for e, d in zip(mono, ring.degrees))
        if total == 1:
            one_slots.append((position, mono.index(1)))
        elif total == 2:
            two_slots.append(position)
        elif total == 0:
            zero_slot = position
        else:
            raise PhiEvenError(
                "the declared transport covers degrees 0/1/2 only "
                f"(basis monomial {mono!r} has degree {total})"
            )
    return tuple(one_slots), tuple(two_slots), zero_slot


def top_representative(fixture) -> tuple[int, ...]:
    """The declared top 2-cochain: unit on the lex-first triangle with
    the orientation sign pairing ``+1`` with ``[M]`` (the Work-2-20
    declaration, rebuilt from public pieces and screened)."""
    signs = pz.orientation_signs(fixture)
    values = [0] * len(fixture.triangles)
    values[0] = signs[0]
    if pz.fundamental_pairing(values, fixture) != 1:
        raise PhiEvenError("the declared top representative must pair +1 with [M]")
    return tuple(values)


@dataclass(frozen=True)
class TransportedReading:
    """The split transport of ONE ring element on ONE fixture.

    ``one_chain``: the capped 1-cycle of the degree-1 part (edge
    coordinates).  ``class_coords``: ``<dual_i, one_chain>`` — the
    well-defined class coordinates.  ``zero_chain``/``top_total``: the
    capped 0-chain of the degree-2 part and its total (the well-
    defined part of the top reading).  ``degree0_coefficient``: the
    raw constant coefficient — the transport declares no reading for
    it (recorded, the ``M = pt`` shadow)."""

    ring_name: str
    fixture_name: str
    degree0_coefficient: int
    one_chain: tuple[int, ...]
    zero_chain: tuple[int, ...]
    class_coords: tuple[int, ...]
    top_total: int

    def verifies(self, ring, element, fixture, named_cycles) -> bool:
        if ring.name != self.ring_name or fixture.name != self.fixture_name:
            return False
        replay = _measure_transport(ring, element, fixture, named_cycles)
        return (
            replay.degree0_coefficient == self.degree0_coefficient
            and replay.one_chain == self.one_chain
            and replay.zero_chain == self.zero_chain
            and replay.class_coords == self.class_coords
            and replay.top_total == self.top_total
        )


def _measure_transport(ring, element, fixture, named_cycles) -> TransportedReading:
    """The frozen-path transport (public ``phi_z`` calls only)."""
    _require_ring(ring)
    one_slots, two_slots, zero_slot = _degree_profile(ring)
    if len(one_slots) != len(named_cycles):
        raise PhiEvenError(
            "one named cycle per degree-1 ring generator (the frozen transport): "
            f"{len(one_slots)} generators vs {len(named_cycles)} cycles"
        )
    duals = pz.solve_dual_cocycles(fixture, named_cycles)
    coefficients = element.coefficients
    cochain1 = [0] * len(fixture.edges)
    for position, slot in one_slots:
        c = coefficients[position]
        if c:
            for e, value in enumerate(duals[slot]):
                cochain1[e] += c * value
    if any(
        sum(row[e] * cochain1[e] for e in range(len(cochain1)))
        for row in pz.d2_z(fixture)
    ):
        raise PhiEvenError("the transported 1-cochain failed its cocycle screen")
    one_chain = pz.cap_z_1(cochain1, fixture)
    d1 = pz.d1_z(fixture)
    if any(
        sum(one_chain[e] * d1[e][v] for e in range(len(one_chain)))
        for v in range(len(fixture.vertices))
    ):
        raise PhiEvenError("the transported 1-chain failed its cycle screen")
    class_coords = tuple(
        sum(dual[e] * one_chain[e] for e in range(len(one_chain))) for dual in duals
    )
    top = top_representative(fixture)
    cochain2 = [0] * len(fixture.triangles)
    for position in two_slots:
        c = coefficients[position]
        if c:
            for t, value in enumerate(top):
                cochain2[t] += c * value
    zero_chain = pz.cap_z_2(cochain2, fixture)
    return TransportedReading(
        ring_name=ring.name,
        fixture_name=fixture.name,
        degree0_coefficient=coefficients[zero_slot] if zero_slot is not None else 0,
        one_chain=tuple(one_chain),
        zero_chain=tuple(zero_chain),
        class_coords=class_coords,
        top_total=sum(zero_chain),
    )


def transport_split(ring, element, fixture, named_cycles) -> TransportedReading:
    """Measure the split transport of one element on the frozen path
    (with full replay)."""
    reading = _measure_transport(ring, element, fixture, named_cycles)
    if not reading.verifies(ring, element, fixture, named_cycles):
        raise PhiEvenError("the transported reading failed replay")
    return reading


# ---------------------------------------------------------------------------
# Boundary verdicts: exact rational solves with integrality data
# ---------------------------------------------------------------------------

def _solve_exact_local(
    matrix: Sequence[Sequence[int]], rhs: Sequence[int], columns: int
):
    """Deterministic exact solve (lexicographic pivots, free variables
    zero); ``None`` when inconsistent.  Independent of ``phi_z``'s
    solver (cross-screened in the experiment on the dual system)."""
    rows = [list(map(Fraction, row)) + [Fraction(rhs[i])] for i, row in enumerate(matrix)]
    pivot_columns: list[int] = []
    row_index = 0
    for column in range(columns):
        pivot = next((r for r in range(row_index, len(rows)) if rows[r][column] != 0), None)
        if pivot is None:
            continue
        rows[row_index], rows[pivot] = rows[pivot], rows[row_index]
        factor = rows[row_index][column]
        rows[row_index] = [value / factor for value in rows[row_index]]
        for r in range(len(rows)):
            if r != row_index and rows[r][column] != 0:
                scale = rows[r][column]
                rows[r] = [
                    value - scale * pivot_value
                    for value, pivot_value in zip(rows[r], rows[row_index])
                ]
        pivot_columns.append(column)
        row_index += 1
        if row_index == len(rows):
            break
    for row in rows:
        if all(value == 0 for value in row[:-1]) and row[-1] != 0:
            return None
    solution = [Fraction(0)] * columns
    for r, column in enumerate(pivot_columns):
        solution[column] = rows[r][-1]
    return solution


def _boundary_apply(columns, chain):
    width = len(columns[0]) if columns else 0
    result = [0] * width
    for coefficient, column in zip(chain, columns):
        if coefficient:
            for i in range(width):
                result[i] += coefficient * column[i]
    return tuple(result)


def _gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return a


@dataclass(frozen=True)
class BoundaryVerdict:
    """The measured boundary verdict for ONE integral 1-cycle.

    ``solvable``: the exact rational solve of ``d2 x = z`` succeeds.
    ``canonical_integral``: the CANONICAL solution (lexicographic
    pivots, free variables zero) is integral — a witness that ``z`` is
    an integral boundary; a fractional canonical solution does NOT
    decide integral boundary membership in general (no saturation
    claim — nonclaims).  ``denominator_lcm``: the canonical solution's
    denominator lcm (``0`` when unsolvable).  ``agreement``: the
    measured agreement ``solvable <=> class coordinates vanish``
    (screened fail-closed on every verdict — free ``H_1`` measured on
    the declared fixtures)."""

    fixture_name: str
    cycle: tuple[int, ...]
    class_coords: tuple[int, ...]
    solvable: bool
    canonical_integral: bool
    denominator_lcm: int
    agreement: bool

    def verifies(self, fixture, duals) -> bool:
        if fixture.name != self.fixture_name:
            return False
        d2 = pz.d2_z(fixture)
        d1 = pz.d1_z(fixture)
        if any(
            sum(self.cycle[e] * d1[e][v] for e in range(len(self.cycle))) != 0
            for v in range(len(fixture.vertices))
        ):
            return False
        coords = tuple(
            sum(dual[e] * self.cycle[e] for e in range(len(self.cycle))) for dual in duals
        )
        if coords != self.class_coords:
            return False
        n_triangles = len(fixture.triangles)
        matrix = [
            [d2[t][e] for t in range(n_triangles)] for e in range(len(fixture.edges))
        ]
        solution = _solve_exact_local(matrix, list(self.cycle), n_triangles)
        if solution is None:
            return (
                not self.solvable
                and self.denominator_lcm == 0
                and not self.canonical_integral
                and self.agreement == any(self.class_coords)
                and self.agreement
            )
        lcm = 1
        for value in solution:
            lcm = lcm * value.denominator // _gcd(lcm, value.denominator)
        integral = all(value.denominator == 1 for value in solution)
        if integral:
            witness = _boundary_apply(d2, [int(v) for v in solution])
            if witness != self.cycle:
                return False
        return (
            self.solvable
            and self.canonical_integral == integral
            and self.denominator_lcm == lcm
            and self.agreement == (not any(self.class_coords))
            and self.agreement
        )


def boundary_verdict(fixture, cycle, duals) -> BoundaryVerdict:
    """Measure the boundary verdict of one integral 1-cycle (fail-closed:
    the input must be a cycle; the class/boundary agreement is screened;
    an integral canonical solution is applied to ``d2`` as a witness)."""
    d1 = pz.d1_z(fixture)
    if any(
        sum(cycle[e] * d1[e][v] for e in range(len(cycle))) != 0
        for v in range(len(fixture.vertices))
    ):
        raise PhiEvenError("the boundary verdict needs a cycle (d1 z != 0)")
    d2 = pz.d2_z(fixture)
    coords = tuple(
        sum(dual[e] * cycle[e] for e in range(len(cycle))) for dual in duals
    )
    n_triangles = len(fixture.triangles)
    matrix = [
        [d2[t][e] for t in range(n_triangles)] for e in range(len(fixture.edges))
    ]
    solution = _solve_exact_local(matrix, list(cycle), n_triangles)
    if solution is None:
        verdict = BoundaryVerdict(
            fixture_name=fixture.name,
            cycle=tuple(cycle),
            class_coords=coords,
            solvable=False,
            canonical_integral=False,
            denominator_lcm=0,
            agreement=any(coords),
        )
        if not verdict.agreement:
            raise PhiEvenError(
                "an unsolvable cycle with vanishing class coordinates "
                "(the boundary/class agreement failed)"
            )
        if not verdict.verifies(fixture, duals):
            raise PhiEvenError("the unsolvable boundary verdict failed replay")
        return verdict
    lcm = 1
    for value in solution:
        lcm = lcm * value.denominator // _gcd(lcm, value.denominator)
    integral = all(value.denominator == 1 for value in solution)
    if integral:
        witness = _boundary_apply(d2, [int(v) for v in solution])
        if witness != tuple(cycle):
            raise PhiEvenError("the canonical integral solution failed its d2 screen")
    verdict = BoundaryVerdict(
        fixture_name=fixture.name,
        cycle=tuple(cycle),
        class_coords=coords,
        solvable=True,
        canonical_integral=integral,
        denominator_lcm=lcm,
        agreement=not any(coords),
    )
    if not verdict.agreement:
        raise PhiEvenError(
            "a solvable cycle with nonvanishing class coordinates "
            "(the boundary/class agreement failed)"
        )
    if not verdict.verifies(fixture, duals):
        raise PhiEvenError("the boundary verdict failed replay")
    return verdict


def zero_boundary_verdict(fixture, zero_chain) -> bool:
    """The 0-chain boundary verdict: an exact solve of ``d1 y = w``
    (the canonical solution screened when integral)."""
    d1 = pz.d1_z(fixture)
    matrix = [
        [d1[e][v] for e in range(len(fixture.edges))]
        for v in range(len(fixture.vertices))
    ]
    solution = _solve_exact_local(matrix, list(zero_chain), len(fixture.edges))
    if solution is None:
        return False
    if all(value.denominator == 1 for value in solution):
        witness = _boundary_apply(d1, [int(v) for v in solution])
        if witness != tuple(zero_chain):
            raise PhiEvenError("the 0-chain canonical solution failed its d1 screen")
    return True


# ---------------------------------------------------------------------------
# The fixture context: the census's fast path, screened against the
# frozen public transport on deterministic strided witnesses
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class FixtureContext:
    """Precomputed per-fixture data for the census: duals, orientation
    signs, edge/vertex tables, boundary matrices, the top
    representative, and the frozen cup matrix.  The fast transport
    reimplements the declared transport with these tables and is
    screened against :func:`transport_split` (the frozen path) on
    every ``screen_stride``-th quadruple by the census."""

    fixture: object
    named_cycles: tuple
    duals: tuple
    signs: tuple
    edges: tuple
    edge_index: dict
    n_vertices: int
    d1_columns: tuple          # per edge: vertex vector
    d2_rows: tuple             # per triangle: edge vector (rows of the cocycle screen)
    top: tuple
    cup_matrix: tuple

    def fast_transport(self, ring, element) -> TransportedReading:
        _require_ring(ring)
        one_slots, two_slots, zero_slot = _degree_profile(ring)
        if len(one_slots) != len(self.duals):
            raise PhiEvenError("the context's dual count does not match the ring")
        coefficients = element.coefficients
        cochain1 = [0] * len(self.edges)
        for position, slot in one_slots:
            c = coefficients[position]
            if c:
                dual = self.duals[slot]
                for e in range(len(self.edges)):
                    if dual[e]:
                        cochain1[e] += c * dual[e]
        # the duals are coclosed by construction (screened at the solve);
        # the fast path re-screens the cocycle condition only through the
        # strided frozen-path witness screen (transport_split), which runs
        # the full per-call cocycle screen
        # cap: sum_i sign_i * c(s0->s1) * [s1->s2] over the sorted triangles
        one_chain = [0] * len(self.edges)
        for triangle, sign in zip(self.fixture.triangles, self.signs):
            s0, s1, s2 = triangle
            value = cochain1[self.edge_index[(s0, s1)]] if s0 < s1 else (
                -cochain1[self.edge_index[(s1, s0)]] if cochain1[self.edge_index[(s1, s0)]] else 0
            )
            if value:
                coefficient = sign * value
                if s1 < s2:
                    one_chain[self.edge_index[(s1, s2)]] += coefficient
                else:
                    one_chain[self.edge_index[(s2, s1)]] -= coefficient
        for v in range(self.n_vertices):
            if sum(
                one_chain[e] * self.d1_columns[e][v]
                for e in range(len(one_chain))
            ):
                raise PhiEvenError("the fast transport failed its cycle screen")
        class_coords = tuple(
            sum(dual[e] * one_chain[e] for e in range(len(one_chain)))
            for dual in self.duals
        )
        cochain2 = [0] * len(self.fixture.triangles)
        top_coefficient = 0
        for position in two_slots:
            top_coefficient += coefficients[position]
        if top_coefficient:
            for t, value in enumerate(self.top):
                if value:
                    cochain2[t] += top_coefficient * value
        zero_chain = [0] * self.n_vertices
        for triangle, value, sign in zip(
            self.fixture.triangles, cochain2, self.signs
        ):
            if value:
                zero_chain[triangle[2]] += sign * value
        return TransportedReading(
            ring_name=ring.name,
            fixture_name=self.fixture.name,
            degree0_coefficient=(
                coefficients[zero_slot] if zero_slot is not None else 0
            ),
            one_chain=tuple(one_chain),
            zero_chain=tuple(zero_chain),
            class_coords=class_coords,
            top_total=sum(zero_chain),
        )

    def fast_boundary_verdict(self, cycle) -> BoundaryVerdict:
        coords = tuple(
            sum(dual[e] * cycle[e] for e in range(len(cycle))) for dual in self.duals
        )
        matrix = [
            [self.d2_rows[t][e] for t in range(len(self.fixture.triangles))]
            for e in range(len(self.edges))
        ]
        solution = _solve_exact_local(matrix, list(cycle), len(self.fixture.triangles))
        if solution is None:
            verdict = BoundaryVerdict(
                fixture_name=self.fixture.name,
                cycle=tuple(cycle),
                class_coords=coords,
                solvable=False,
                canonical_integral=False,
                denominator_lcm=0,
                agreement=any(coords),
            )
            if not verdict.agreement:
                raise PhiEvenError(
                    "an unsolvable census cycle with vanishing class coordinates"
                )
            return verdict
        lcm = 1
        for value in solution:
            lcm = lcm * value.denominator // _gcd(lcm, value.denominator)
        integral = all(value.denominator == 1 for value in solution)
        verdict = BoundaryVerdict(
            fixture_name=self.fixture.name,
            cycle=tuple(cycle),
            class_coords=coords,
            solvable=True,
            canonical_integral=integral,
            denominator_lcm=lcm,
            agreement=not any(coords),
        )
        if not verdict.agreement:
            raise PhiEvenError(
                "a solvable census cycle with nonvanishing class coordinates"
            )
        return verdict


def build_context(fixture, named_cycles) -> FixtureContext:
    """Measure the context from the frozen public pieces (duals solved
    exactly; orientation signs propagated; the cup matrix from the
    Work-2-20 duality table when at least two cycles are named)."""
    duals = pz.solve_dual_cocycles(fixture, named_cycles)
    signs = pz.orientation_signs(fixture)
    edge_index = {tuple(e): i for i, e in enumerate(fixture.edges)}
    d1_columns = tuple(tuple(column) for column in pz.d1_z(fixture))
    d2_rows = tuple(tuple(row) for row in pz.d2_z(fixture))
    cup_matrix = ()
    if len(named_cycles) >= 2:
        cup_matrix = pz.integral_duality(fixture, named_cycles).cup_matrix
    elif len(named_cycles) != 0:
        raise PhiEvenError("the cup identity screen needs 0 or >=2 named cycles")
    return FixtureContext(
        fixture=fixture,
        named_cycles=tuple(tuple(c) for c in named_cycles),
        duals=duals,
        signs=signs,
        edges=tuple(tuple(e) for e in fixture.edges),
        edge_index=edge_index,
        n_vertices=len(fixture.vertices),
        d1_columns=d1_columns,
        d2_rows=d2_rows,
        top=top_representative(fixture),
        cup_matrix=cup_matrix,
    )


# ---------------------------------------------------------------------------
# The even-part census over the generator boxes
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class EvenCensusRow:
    """The even-part classification over one generator box (all
    measured, full replay).

    ``e_nonzero``: the CANONICAL even part is nonzero (some defect
    coefficient outside ``{0,1}`` — includes the ``-1`` cases).
    ``f2_blind_nonzero``: Work 2-20's ``even_nonzero`` recomputed
    independently here (``defect != 0`` and ``defect == 0 mod 2``) and
    cross-screened against ``classify_z_defects``.  ``e_with_odd_defect``:
    the even part is nonzero while the defect is mod-2 visible (the
    ``-1``-coefficient part of the even burden).  ``e_class_visible`` /
    ``e_invisible`` / ``e_pure_constant``: the even burdens split by
    transport visibility (``e_invisible`` splits further into pure
    constants — the ``M = pt`` shadow — and mixed-degree invisible
    parts, the declared transport's kernel, e.g. ``Sigma_2``'s two
    top monomials mapping to one top representative).
    ``killed_class_nonzero`` / ``killed_top_nonzero``: the even
    correction ``2 * killed`` shifts the integral class.  Boundary
    counts: 1-cycle verdicts (``solvable <=> class vanishes``
    agreement), canonical-integral census, and the 0-chain verdicts'
    agreement.  Every category carries its lexicographic-first
    payload witness."""

    ring_name: str
    move: str
    box_size: int
    total: int
    defect_zero: int
    e_nonzero: int
    f2_blind_nonzero: int
    e_with_odd_defect: int
    e_class_visible: int
    e_invisible: int
    e_pure_constant: int
    killed_class_nonzero: int
    killed_top_nonzero: int
    transport_declared: bool
    identity_screens_passed: bool
    parity_screens_passed: bool
    cup_identity_screens_passed: bool
    fast_path_screen_passed: bool
    boundary_checked: int
    boundary_agreement: bool
    canonical_integral_count: int
    zero_boundary_checked: int
    zero_boundary_agreement: bool
    witnesses: dict

    def verifies(
        self, ring, move, fixture, named_cycles, verdict_stride, screen_stride
    ) -> bool:
        replay = _measure_even_census(
            ring, move, fixture, named_cycles, verdict_stride, screen_stride, False
        )
        return replay == self


def _witness_key(payloads):
    return tuple(tuple(p) for p in payloads)


def _measure_even_census(
    ring, move, fixture, named_cycles, verdict_stride, screen_stride, build
) -> EvenCensusRow:
    _require_ring(ring)
    box = ring.generator_box()
    one_slots, two_slots, zero_slot = _degree_profile(ring)
    transport_declared = fixture is not None
    context = None
    if transport_declared:
        context = build_context(fixture, named_cycles)
    total = 0
    defect_zero = 0
    e_nonzero = 0
    f2_blind_nonzero = 0
    e_with_odd_defect = 0
    e_class_visible = 0
    e_invisible = 0
    e_pure_constant = 0
    killed_class_nonzero = 0
    killed_top_nonzero = 0
    boundary_checked = 0
    canonical_integral_count = 0
    boundary_agreement = True
    zero_boundary_checked = 0
    zero_boundary_agreement = True
    identities = True
    parities = True
    cup_identities = True
    fast_path_ok = True
    witnesses: dict = {}
    for w in box:
        for x in box:
            for y in box:
                for z in box:
                    args = (w, x, y, z)
                    total += 1
                    _screen_move_identities(ring, move, args)
                    defect = _defect(ring, move, args)
                    if defect.is_zero:
                        defect_zero += 1
                    split = even_odd_split(ring, defect)
                    if split.nonzero_even:
                        e_nonzero += 1
                    defect_f2_blind = (
                        not defect.is_zero
                        and all(c % 2 == 0 for c in defect.coefficients)
                    )
                    if defect_f2_blind:
                        f2_blind_nonzero += 1
                    elif split.nonzero_even:
                        e_with_odd_defect += 1
                    killed = killed_value(ring, move, args)
                    if not transport_declared:
                        # M = pt: no reading declared; the even burden is a
                        # constant by construction of the point ring
                        if any(
                            ring.basis[p] != () and c
                            for p, c in enumerate(split.even.coefficients)
                        ):
                            raise PhiEvenError(
                                "the point ring admits only constant even parts"
                            )
                        if split.nonzero_even:
                            e_pure_constant += 1
                            e_invisible += 1  # no reading declared: invisible by construction
                            if "e_pure_constant" not in witnesses:
                                witnesses["e_pure_constant"] = _witness_key(
                                    ring.payload(a) for a in args
                                )
                        continue
                    theta = pz.theta_z(ring, *args)
                    r_defect = context.fast_transport(ring, defect)
                    r_even = context.fast_transport(ring, split.even)
                    r_killed = context.fast_transport(ring, killed)
                    r_theta = context.fast_transport(ring, theta)
                    r_two_killed = context.fast_transport(
                        ring, ring.add(killed, killed)
                    )
                    # the frozen-path screen on deterministic strided witnesses
                    if screen_stride and (total % screen_stride == 0 or total == 1):
                        for element, reading in (
                            (defect, r_defect),
                            (split.even, r_even),
                            (killed, r_killed),
                            (theta, r_theta),
                        ):
                            frozen_reading = _measure_transport(
                                ring, element, fixture, named_cycles
                            )
                            if (
                                frozen_reading.one_chain != reading.one_chain
                                or frozen_reading.zero_chain != reading.zero_chain
                                or frozen_reading.class_coords != reading.class_coords
                                or frozen_reading.top_total != reading.top_total
                            ):
                                fast_path_ok = False
                    # class-linearity: class(defect) = class(Theta) - 2 class(killed)
                    if tuple(
                        a - b for a, b in zip(r_defect.class_coords, r_theta.class_coords)
                    ) != tuple(-2 * c for c in r_killed.class_coords):
                        identities = False
                    if r_defect.top_total - r_theta.top_total != -2 * r_killed.top_total:
                        identities = False
                    # transport linearity: transport(2k) == 2 transport(k)
                    if r_two_killed.class_coords != tuple(
                        2 * c for c in r_killed.class_coords
                    ) or r_two_killed.top_total != 2 * r_killed.top_total:
                        identities = False
                    # parity bridge: class(defect) == class(Theta) mod 2
                    if any(
                        (a - b) % 2
                        for a, b in zip(r_defect.class_coords, r_theta.class_coords)
                    ) or (r_defect.top_total - r_theta.top_total) % 2:
                        parities = False
                    # the cup-matrix identity: class(x) = cup_matrix^T x_1
                    if context.cup_matrix:
                        for reading, element in (
                            (r_defect, defect),
                            (r_even, split.even),
                            (r_killed, killed),
                            (r_theta, theta),
                        ):
                            x1 = [0] * len(named_cycles)
                            for position, slot in one_slots:
                                x1[slot] = element.coefficients[position]
                            expected = tuple(
                                sum(
                                    context.cup_matrix[j][i] * x1[j]
                                    for j in range(len(x1))
                                )
                                for i in range(len(x1))
                            )
                            if tuple(reading.class_coords) != expected:
                                cup_identities = False
                    class_visible = any(r_even.class_coords) or r_even.top_total != 0
                    if split.nonzero_even:
                        if class_visible:
                            e_class_visible += 1
                            if "e_class_visible" not in witnesses:
                                witnesses["e_class_visible"] = _witness_key(
                                    ring.payload(a) for a in args
                                )
                        else:
                            e_invisible += 1
                            has_higher = any(
                                c
                                for p, c in enumerate(split.even.coefficients)
                                if sum(
                                    e * d
                                    for e, d in zip(ring.basis[p], ring.degrees)
                                )
                                > 0
                            )
                            if has_higher:
                                if "e_invisible_mixed" not in witnesses:
                                    witnesses["e_invisible_mixed"] = _witness_key(
                                        ring.payload(a) for a in args
                                    )
                            else:
                                e_pure_constant += 1
                                if "e_pure_constant" not in witnesses:
                                    witnesses["e_pure_constant"] = _witness_key(
                                        ring.payload(a) for a in args
                                    )
                    if any(r_killed.class_coords):
                        killed_class_nonzero += 1
                        if "killed_class" not in witnesses:
                            witnesses["killed_class"] = _witness_key(
                                ring.payload(a) for a in args
                            )
                    if r_killed.top_total != 0:
                        killed_top_nonzero += 1
                        if "killed_top" not in witnesses:
                            witnesses["killed_top"] = _witness_key(
                                ring.payload(a) for a in args
                            )
                    # boundary verdicts (strided) on the even part
                    if verdict_stride and total % verdict_stride == 0:
                        verdict = context.fast_boundary_verdict(r_even.one_chain)
                        boundary_checked += 1
                        boundary_agreement = boundary_agreement and verdict.agreement
                        if verdict.solvable and verdict.canonical_integral:
                            canonical_integral_count += 1
                        # the mirrored 0-chain verdict on the same quadruple
                        zero_boundary_checked += 1
                        measured = zero_boundary_verdict(fixture, r_even.zero_chain)
                        expected_agreement = r_even.top_total == 0
                        if measured != expected_agreement:
                            zero_boundary_agreement = False
    row = EvenCensusRow(
        ring_name=ring.name,
        move=move,
        box_size=len(box),
        total=total,
        defect_zero=defect_zero,
        e_nonzero=e_nonzero,
        f2_blind_nonzero=f2_blind_nonzero,
        e_with_odd_defect=e_with_odd_defect,
        e_class_visible=e_class_visible,
        e_invisible=e_invisible,
        e_pure_constant=e_pure_constant,
        killed_class_nonzero=killed_class_nonzero,
        killed_top_nonzero=killed_top_nonzero,
        transport_declared=transport_declared,
        identity_screens_passed=identities,
        parity_screens_passed=parities,
        cup_identity_screens_passed=cup_identities,
        fast_path_screen_passed=fast_path_ok,
        boundary_checked=boundary_checked,
        boundary_agreement=boundary_agreement,
        canonical_integral_count=canonical_integral_count,
        zero_boundary_checked=zero_boundary_checked,
        zero_boundary_agreement=zero_boundary_agreement,
        witnesses={k: v for k, v in sorted(witnesses.items())},
    )
    if build:
        _screen_census_row(row, ring, move)
    return row


def _screen_census_row(row: EvenCensusRow, ring, move: str) -> None:
    if not row.identity_screens_passed:
        raise PhiEvenError("the class-linearity identities failed on the box")
    if not row.parity_screens_passed:
        raise PhiEvenError("the parity bridge failed on the box")
    if not row.fast_path_screen_passed:
        raise PhiEvenError("the fast transport drifted from the frozen path")
    if row.transport_declared:
        if not row.cup_identity_screens_passed:
            raise PhiEvenError("the cup-matrix class identity failed on the box")
        if not row.boundary_agreement:
            raise PhiEvenError("the boundary/class agreement failed on the box")
        if not row.zero_boundary_agreement:
            raise PhiEvenError(
                "the 0-chain boundary/total agreement failed on the box"
            )
    frozen = pz.classify_z_defects(ring, move)
    if row.defect_zero != frozen.zero_count:
        raise PhiEvenError("the zero count drifted from Work 2-20's classification")
    if row.f2_blind_nonzero != frozen.even_nonzero:
        raise PhiEvenError(
            "f2_blind_nonzero != even_nonzero (the Work-2-20 cross-check failed)"
        )
    if row.e_nonzero != row.f2_blind_nonzero + row.e_with_odd_defect:
        raise PhiEvenError("the even-part census does not split into its two parts")
    if row.total != frozen.total:
        raise PhiEvenError("the box total drifted from Work 2-20's classification")


def classify_even_parts(
    ring,
    move: str,
    fixture=None,
    named_cycles=(),
    verdict_stride: int = 0,
    screen_stride: int = 256,
) -> EvenCensusRow:
    """Measure the even-part census (full replay + cross-screens)."""
    row = _measure_even_census(
        ring, move, fixture, named_cycles, verdict_stride, screen_stride, True
    )
    if not row.verifies(
        ring, move, fixture, named_cycles, verdict_stride, screen_stride
    ):
        raise PhiEvenError("the even-part census failed replay")
    return row


# ---------------------------------------------------------------------------
# Carriers as chain complexes: orientation, boundaries, Betti numbers
# ---------------------------------------------------------------------------

def carrier_oriented_triangles(
    faces: Sequence[Sequence[int]],
) -> tuple[tuple[int, int, int], ...]:
    """A deterministic consistent orientation of a closed triangular
    carrier (seed: face 0 in stored order; DFS propagation in face
    order; fail-closed on the opposite-direction screen)."""
    triangles = [tuple(f) for f in faces]
    if any(len(t) != 3 for t in triangles):
        raise PhiEvenError("carrier orientation needs triangular faces")
    edge_to_faces: dict[tuple[int, int], list[int]] = {}
    for index, t in enumerate(triangles):
        for i in range(3):
            key = tuple(sorted((t[i], t[(i + 1) % 3])))
            edge_to_faces.setdefault(key, []).append(index)
    if any(len(v) != 2 for v in edge_to_faces.values()):
        raise PhiEvenError("carrier orientation needs a closed carrier (edges in 2 faces)")
    orientations: dict[int, tuple[int, int, int]] = {0: triangles[0]}
    stack = [0]
    while stack:
        current = stack.pop()
        t = orientations[current]
        for i in range(3):
            a, b = t[i], t[(i + 1) % 3]
            for other in edge_to_faces[tuple(sorted((a, b)))]:
                if other == current or other in orientations:
                    continue
                w = next(v for v in triangles[other] if v not in (a, b))
                orientations[other] = (b, a, w)
                stack.append(other)
    if len(orientations) != len(triangles):
        raise PhiEvenError("carrier orientation propagation failed")
    result = tuple(orientations[i] for i in range(len(triangles)))
    balance: dict[tuple[int, int], int] = {}
    for v0, v1, v2 in result:
        for a, b in ((v0, v1), (v1, v2), (v2, v0)):
            key = (a, b) if a < b else (b, a)
            balance[key] = balance.get(key, 0) + (1 if a < b else -1)
    if any(value != 0 for value in balance.values()):
        raise PhiEvenError("the carrier orientation failed the opposite-direction screen")
    return result


def carrier_chain_complex(faces: Sequence[Sequence[int]]):
    """The carrier's integral chain complex: canonical edges, vertices,
    per-edge ``d1`` columns (vertex vectors), per-triangle ``d2``
    columns (edge vectors) with the propagated orientation signs."""
    edges = tuple(sorted(
        {tuple(sorted((t[i], t[(i + 1) % 3]))) for t in faces for i in range(3)}
    ))
    edge_index = {e: i for i, e in enumerate(edges)}
    vertices = tuple(sorted({v for f in faces for v in f}))
    vertex_index = {v: i for i, v in enumerate(vertices)}
    d1_columns = []
    for a, b in edges:
        column = [0] * len(vertices)
        column[vertex_index[b]] += 1
        column[vertex_index[a]] -= 1
        d1_columns.append(tuple(column))
    d2_columns = []
    for v0, v1, v2 in carrier_oriented_triangles(faces):
        column = [0] * len(edges)
        for a, b, factor in ((v1, v2, 1), (v0, v2, -1), (v0, v1, 1)):
            column[edge_index[tuple(sorted((a, b)))]] += factor * (1 if a < b else -1)
        d2_columns.append(tuple(column))
    return edges, vertices, tuple(d1_columns), tuple(d2_columns)


def rank_over_q(matrix, columns: int) -> int:
    """Deterministic rank over ``Q`` (lexicographic RREF)."""
    rows = [list(map(Fraction, row)) for row in matrix]
    row_index = 0
    rank = 0
    for column in range(columns):
        pivot = next(
            (r for r in range(row_index, len(rows)) if rows[r][column] != 0), None
        )
        if pivot is None:
            continue
        rows[row_index], rows[pivot] = rows[pivot], rows[row_index]
        factor = rows[row_index][column]
        rows[row_index] = [value / factor for value in rows[row_index]]
        for r in range(len(rows)):
            if r != row_index and rows[r][column] != 0:
                scale = rows[r][column]
                rows[r] = [v - scale * q for v, q in zip(rows[r], rows[row_index])]
        row_index += 1
        rank += 1
        if row_index == len(rows):
            break
    return rank


def carrier_betti1(faces: Sequence[Sequence[int]]) -> int:
    """``beta_1 = dim ker d1 - rank d2`` measured over ``Q``."""
    edges, vertices, d1, d2 = carrier_chain_complex(faces)
    m1 = [[d1[e][v] for e in range(len(edges))] for v in range(len(vertices))]
    m2 = [[d2[t][e] for t in range(len(faces))] for e in range(len(edges))]
    return (len(edges) - rank_over_q(m1, len(edges))) - rank_over_q(m2, len(faces))


def carrier_from_fixture(fixture, ring, name: str, label_of_vertex=None):
    """A labelled ``pm.CupCarrier`` from a fixture (deterministic labels:
    all units unless ``label_of_vertex`` is given — fail-closed)."""
    faces = tuple(pm.canonical_face(tuple(t)) for t in fixture.triangles)
    labels = []
    for v in fixture.vertices:
        label = ring.unit() if label_of_vertex is None else label_of_vertex(v)
        labels.append((v, ring.payload(label)))
    return pm.CupCarrier(
        ring, name, tuple(fixture.vertices), faces, tuple(sorted(labels)), closed=True
    )


# ---------------------------------------------------------------------------
# The on-carrier even chain: the section-8 question made honest
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class EvenChainRow:
    """The measured on-carrier even chain of ONE real guarded move.

    ``orientation_sign``: the propagated before/after orientations
    agree up to ONE global sign on the common faces (screened
    constant).  ``link_identity_sign``: ``d(born) = t * d(killed)``
    with one global sign (screened; both boundaries live on the common
    edges and vanish elsewhere).  ``even_chain_closed``: measured
    False — the literal section-8 phrasing ("the ``(-2) x star`` chain
    is a closed-even 2-chain") is falsified on every declared carrier.
    ``link_bounds``: the link cycle is a boundary of the after-carrier
    (the born chain itself is an integral witness; the canonical solve
    is recorded), so the even correction has NO chain-level
    obstruction — the even burden is a value-level phenomenon.
    ``defect_payload``/``even_defect_nonzero``: the move's signed
    defect and its even split (the all-unit carriers exhibit the
    constant even defect ``2`` — class-invisible by transport)."""

    name: str
    move_kind: str
    born_count: int
    killed_count: int
    orientation_sign: int
    link_identity_sign: int
    even_chain_closed: bool
    link_bounds: bool
    link_canonical_integral: bool
    killed_link_bounds: bool
    born_mass: int
    killed_mass: int
    betti1_before: int
    betti1_after: int
    defect_payload: tuple
    even_defect_nonzero: bool
    identity_screens_passed: bool

    def verifies(self, ring, carrier, spec) -> bool:
        replay = _measure_even_chain(self.name, ring, carrier, spec, False)
        return replay == self


def _sorted_face_key(face):
    return tuple(sorted(face))


def _cyclic_orientation_sign(t1, t2) -> int:
    """``+1`` when two oriented triples define the same cyclic
    orientation (equal up to rotation), ``-1`` when reversed."""
    if t1 in (t2, (t2[1], t2[2], t2[0]), (t2[2], t2[0], t2[1])):
        return 1
    return -1


def _measure_even_chain(name, ring, carrier, spec, build) -> EvenChainRow:
    _require_ring(ring)
    kind = spec[0]
    if kind == "1-3":
        certificate = pz.z_stellar_subdivide(carrier, spec[1], spec[2])
        expected_born, expected_killed = 3, 1
    elif kind == "2-2":
        certificate = pz.z_edge_flip(carrier, spec[1])
        expected_born, expected_killed = 2, 2
    else:
        raise PhiEvenError(f"unknown move kind {kind!r}")
    faces_before = tuple(pm.canonical_face(tuple(f)) for f in certificate.faces_before)
    faces_after = tuple(pm.canonical_face(tuple(f)) for f in certificate.faces_after)
    born_set = {f for f in faces_after if f not in set(faces_before)}
    killed_set = {f for f in faces_before if f not in set(faces_after)}
    if len(born_set) != expected_born or len(killed_set) != expected_killed:
        raise PhiEvenError("the born/killed face counts drifted from the move contract")
    oriented_before = carrier_oriented_triangles(faces_before)
    oriented_after = carrier_oriented_triangles(faces_after)
    before_map = {_sorted_face_key(t): t for t in oriented_before}
    after_map = {_sorted_face_key(t): t for t in oriented_after}
    common = sorted(set(before_map) & set(after_map))
    if not common:
        raise PhiEvenError("the complexes share no face — the sign screen is vacuous")
    signs = {
        _cyclic_orientation_sign(before_map[c], after_map[c]) for c in common
    }
    if len(signs) != 1:
        raise PhiEvenError(
            "the before/after orientations agree only up to a NON-constant sign"
        )
    orientation_sign = signs.pop()
    edges_b, vertices_b, d1_b, d2_b = carrier_chain_complex(faces_before)
    edges_a, vertices_a, d1_a, d2_a = carrier_chain_complex(faces_after)
    chain_born = tuple(1 if f in born_set else 0 for f in faces_after)
    chain_killed = tuple(1 if f in killed_set else 0 for f in faces_before)
    link_after = _boundary_apply(d2_a, chain_born)
    link_before = _boundary_apply(d2_b, chain_killed)
    common_edges = sorted(set(edges_b) & set(edges_a))
    if any(
        link_after[edges_a.index(e)] for e in edges_a if e not in set(common_edges)
    ) or any(
        link_before[edges_b.index(e)] for e in edges_b if e not in set(common_edges)
    ):
        raise PhiEvenError("a link cycle leaked off the common edges")
    values_after = [link_after[edges_a.index(e)] for e in common_edges]
    values_before = [link_before[edges_b.index(e)] for e in common_edges]
    if not any(values_after) or not any(values_before):
        raise PhiEvenError("the link cycle vanished (the closed screen needs it nonzero)")
    if values_after == values_before:
        link_identity_sign = 1
    elif values_after == [-v for v in values_before]:
        link_identity_sign = -1
    else:
        raise PhiEvenError(
            "d(born) and d(killed) are not proportional by one global sign"
        )
    even_chain_closed = all(v == 0 for v in link_after)
    if even_chain_closed:
        raise PhiEvenError(
            "the even chain measured closed — the falsification row needs it nonzero"
        )
    m2_after = [
        [d2_a[t][e] for t in range(len(faces_after))] for e in range(len(edges_a))
    ]
    solution_after = _solve_exact_local(m2_after, list(link_after), len(faces_after))
    link_bounds = solution_after is not None
    link_canonical_integral = bool(
        solution_after is not None
        and all(value.denominator == 1 for value in solution_after)
    )
    m2_before = [
        [d2_b[t][e] for t in range(len(faces_before))] for e in range(len(edges_b))
    ]
    solution_before = _solve_exact_local(
        m2_before, list(link_before), len(faces_before)
    )
    killed_link_bounds = solution_before is not None
    if link_bounds != killed_link_bounds:
        raise PhiEvenError("the link cycle bounds on one side only (asymmetry)")
    # the value-level identity on the real carrier: defect + killed = born
    defect = ring.from_payload(tuple(certificate.defect))
    split = even_odd_split(ring, defect)
    identities = True
    label_after = {v: p for v, p in certificate.labels_after}
    born_chain_value = ring.zero()
    for face in sorted(born_set):
        fold = _fold3(
            ring,
            ring.from_payload(label_after[face[0]]),
            ring.from_payload(label_after[face[1]]),
            ring.from_payload(label_after[face[2]]),
        )
        born_chain_value = ring.add(born_chain_value, fold)
    label_before = {v: p for v, p in certificate.labels_before}
    killed_chain_value = ring.zero()
    for face in sorted(killed_set):
        fold = _fold3(
            ring,
            ring.from_payload(label_before[face[0]]),
            ring.from_payload(label_before[face[1]]),
            ring.from_payload(label_before[face[2]]),
        )
        killed_chain_value = ring.add(killed_chain_value, fold)
    if ring.add(defect, killed_chain_value) != born_chain_value:
        identities = False
    row = EvenChainRow(
        name=name,
        move_kind=kind,
        born_count=len(born_set),
        killed_count=len(killed_set),
        orientation_sign=orientation_sign,
        link_identity_sign=link_identity_sign,
        even_chain_closed=even_chain_closed,
        link_bounds=link_bounds,
        link_canonical_integral=link_canonical_integral,
        killed_link_bounds=killed_link_bounds,
        born_mass=sum(abs(2 * c) for c in chain_born),
        killed_mass=sum(abs(2 * c) for c in chain_killed),
        betti1_before=carrier_betti1(faces_before),
        betti1_after=carrier_betti1(faces_after),
        defect_payload=tuple(certificate.defect),
        even_defect_nonzero=split.nonzero_even,
        identity_screens_passed=identities,
    )
    if build:
        if not row.identity_screens_passed:
            raise PhiEvenError(
                "the on-carrier value identity failed (defect + killed != born)"
            )
        if not row.link_bounds:
            raise PhiEvenError("the link cycle failed to bound (born chain is a witness)")
    return row


def measure_even_chain(name, ring, carrier, spec) -> EvenChainRow:
    """Measure the on-carrier even chain of one guarded move (full
    replay + screens)."""
    row = _measure_even_chain(name, ring, carrier, spec, True)
    if not row.verifies(ring, carrier, spec):
        raise PhiEvenError("the on-carrier even-chain row failed replay")
    return row


# ---------------------------------------------------------------------------
# The table: every row in one deterministic pass
# ---------------------------------------------------------------------------

def even_part_table() -> dict:
    """Every measurement of this module in one deterministic pass."""
    menu = fixture_menu()
    rings = {
        "point": pz.point_ring_z(),
        "torus": pz.torus_ring_z(),
        "s2": pz.s2_ring_z(),
        "sigma2": pz.sigma2_ring_z(),
    }
    censuses = {}
    for key in ("torus", "sigma2", "s2"):
        fixture, cycles = menu[key]
        for move in ("1-3", "2-2"):
            censuses[(key, move)] = classify_even_parts(
                rings[key], move, fixture, cycles,
                verdict_stride=1 if key == "torus" else (64 if key == "s2" else 512),
            )
    for move in ("1-3", "2-2"):
        censuses[("point", move)] = classify_even_parts(
            rings["point"], move, None, (), verdict_stride=0
        )
    ring = rings["torus"]
    carriers = pz.frozen_carriers(ring)
    unit = ring.unit()
    grid_fixture = menu["torus"][0]
    grid_carrier = carrier_from_fixture(
        grid_fixture, ring, "torus grid carrier (all units)", None
    )
    grid_face = grid_fixture.triangles[0]
    chain_rows = {
        "tetra 1-3": measure_even_chain(
            "tetrahedron boundary, 1-3 on (0,1,2)", ring,
            carriers["tetrahedron"], ("1-3", (0, 1, 2), unit),
        ),
        "octa 1-3": measure_even_chain(
            "octahedron, 1-3 on (0,1,2)", ring,
            carriers["octahedron"], ("1-3", (0, 1, 2), unit),
        ),
        "octa 2-2": measure_even_chain(
            "octahedron, 2-2 on (0,1)", ring,
            carriers["octahedron"], ("2-2", (0, 1)),
        ),
        "grid 1-3 (all units)": measure_even_chain(
            "torus grid carrier, 1-3 on the lex-first face, all-unit labels", ring,
            grid_carrier, ("1-3", grid_face, unit),
        ),
        "grid 2-2 (all units)": measure_even_chain(
            "torus grid carrier, 2-2 on the scan-first legal edge", ring,
            grid_carrier, ("2-2", _first_flippable_edge(grid_carrier)),
        ),
    }
    readings_agree = True
    for name, carrier in carriers.items():
        reading = transport_split(
            ring, carrier.phi_m(), menu["torus"][0], menu["torus"][1]
        )
        frozen = pz.pd_reading_z(ring, carrier, menu["torus"][0], menu["torus"][1])
        if (
            reading.one_chain != frozen.one_chain
            or reading.zero_chain != frozen.zero_chain
            or reading.class_coords != frozen.pairings
            or reading.top_total != frozen.total_zero_weight
        ):
            readings_agree = False
    if not readings_agree:
        raise PhiEvenError("the split transport drifted from Work 2-20's PD reading")
    return {
        "rings": rings,
        "censuses": censuses,
        "chain_rows": chain_rows,
        "grid_carrier": grid_carrier,
        "readings_agree": readings_agree,
    }


def _first_flippable_edge(carrier: pm.CupCarrier):
    """The lexicographically first edge the frozen 2-2 guard accepts."""
    for edge in carrier.edge_set():
        try:
            pz.z_edge_flip(carrier, edge)
        except pz.PhiZError:
            continue
        return edge
    raise PhiEvenError("no flippable edge on the carrier")
