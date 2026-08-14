"""Point-incidence geometry (theory-1.md §15, Stage IV; audit-1.md §7 step 3).

The Stage-I/II.5/III layers all reduce polynomial arithmetic to *combinatorial*
data on a polyhedral complex or a circuit DAG.  §15 gives a third, genuinely
geometric semantics: replace every arithmetic operation by a **von Staudt
point-line gadget** in a projective plane, so that a polynomial is encoded by
an incidence configuration and "evaluation" = "the output point lies on the
number line at the right place".  Distributivity then stops being an imposed
rewrite and becomes a *projective incidence theorem* (two constructions of the
same polynomial produce coincident output points).

This module implements the four §15 threads that the audit flagged as the
single most-recommended and most-deferred piece of untouched theory:

* §15.1 — von Staudt ``add`` / ``mul`` / ``neg`` / ``const`` gadgets as pure
  ``join``/``meet`` constructions on a projective plane over
  ``QQ(a, b, c, ...)`` (the field the labels live in).  :func:`realize_incidence`
  composes them to realize an arbitrary integer-coefficient SymPy polynomial;
  :func:`eval_incidence` reads the output value off the number line.
  :func:`distributivity_incidence_theorem` builds ``a*(b+c)`` and ``a*b+a*c`` in
  one plane and checks the two output points *coincide* — distributivity as an
  incidence theorem, not a rewrite.

* §15.2 — the bracket ring ``[ijk] = det(v_i, v_j, v_k)`` and the
  Grassmann–Plücker relations (:func:`bracket`, :func:`grassmann_plucker`),
  plus the incidence ideal ``J_inc`` (eq. 24): two complexes are
  incidence-equivalent when ``Phi(K) - Phi(L) in J_inc``.  The von Staudt add
  gadget realizes the constraint ``c = a + b`` as an incidence, and
  :func:`incidence_equivalent` shows identities that are *not* universally true
  (``c*d == (a+b)*d``) nevertheless hold modulo ``J_inc``.

* §15.3 — oriented-matroid circuits of a point configuration and their
  **arithmetic defect** ``D_C = Phi(C+) - Phi(C-)`` (eq. 25):
  :func:`circuits_affine`, :func:`circuit_triangulations`,
  :func:`arithmetic_defect`.  ``D_C = 0`` (resp. ``D_C in J_inc``) characterizes
  bistellar flips that are universally (resp. incidence-constrained)
  arithmetic-preserving — the §10 subdivision obstruction in circuit language.

* §15.4 — the Orlik–Solomon NBC Betti vector (:func:`orlik_solomon`) of a small
  point/hyperplane configuration, a second invariant alongside ``Phi`` that
  records incidence *dependencies* rather than label products.

Everything is checked exactly over ``QQ`` (Sage) or symbolically over
``QQ(a, b, ...)``; no floating point is used.  The only algebraic identity the
layer rests on (``Phi = sum of face monomials``, theory eq. 3 / 7) is already
certified in ``Certs.lean``.
"""

from __future__ import annotations

from itertools import combinations
from typing import Sequence

import sympy as sp

__all__ = [
    "IncPlane",
    "realize_incidence",
    "eval_incidence",
    "distributivity_incidence_theorem",
    "bracket",
    "grassmann_plucker",
    "incidence_constraint_add",
    "incidence_equivalent",
    "circuits_affine",
    "circuit_triangulations",
    "arithmetic_defect",
    "orlik_solomon",
]


# ---------------------------------------------------------------------------
# §15.1 — the projective plane and the von Staudt gadgets
# ---------------------------------------------------------------------------


def _sage():
    """Lazy Sage import (this module needs QQ / vector / gcd / ideals)."""
    from sage.all import (
        QQ,
        PolynomialRing,
        gcd,
        lcm,
        vector,
        matrix,
    )
    return {
        "QQ": QQ,
        "PolynomialRing": PolynomialRing,
        "gcd": gcd,
        "lcm": lcm,
        "vector": vector,
        "matrix": matrix,
    }


class IncPlane:
    """A projective plane ``P^2`` over ``K = QQ(varsymbols)``.

    Points and lines are stored as canonical homogeneous 3-tuples over ``K``
    (cleared denominators, divided by the polynomial gcd, sign-normalized), so
    equality of tuples *is* projective equality.  The two construction
    primitives are :meth:`join` (line through two points) and :meth:`meet`
    (intersection of two lines); both are cross products, so every construction
    here is manifestly a *straightedge* (incidence) operation.

    The standard frame is fixed once and for all:

    * ``O = [0:0:1]``  — the origin, value 0 on the number line;
    * ``U = [1:0:0]``  — the point at infinity of the number line (value ∞);
    * ``V = [0:1:0]``  — the point at infinity of the vertical direction;
    * ``W = [1:1:1]``  — the unit point off the line.

    These four points are a projective frame (no three collinear).  The number
    line is ``ell = join(O, U)`` (the affine x-axis, ``y = 0``), and the unit
    point on it is ``E = meet(ell, join(V, W)) = [1:0:1]`` (value 1).
    """

    def __init__(self, varsymbols: Sequence[str]):
        S = _sage()
        self.QQ = S["QQ"]
        self._PR = S["PolynomialRing"](self.QQ, list(varsymbols))
        self.K = self._PR.fraction_field()
        self._vector = S["vector"]
        self._gcd = S["gcd"]
        self._lcm = S["lcm"]
        # constructed points: canonical key -> human name (best-effort)
        self.name_of: dict[tuple, str] = {}
        # ordered log of (kind, key, info) for reproducibility / sizing
        self.log: list[tuple] = []
        # the frame
        self.O = self._key([0, 0, 1])
        self.U = self._key([1, 0, 0])
        self.V = self._key([0, 1, 0])
        self.W = self._key([1, 1, 1])
        self.ell = self.join(self.O, self.U)
        self.E = self.meet(self.ell, self.join(self.V, self.W))
        self.name_of[self.O] = "O"
        self.name_of[self.U] = "U"
        self.name_of[self.V] = "V"
        self.name_of[self.W] = "W"
        self.name_of[self.E] = "E"
        self._neg1 = None
        # symbolic gens, for variable introduction
        self.gens = {v: self.K(self._PR.gen(i)) for i, v in enumerate(varsymbols)}

    # -- canonical homogeneous key -----------------------------------------
    def _key(self, coords) -> tuple:
        v = [self.K(c) for c in coords]
        den = self._lcm([c.denominator() for c in v])
        pv = [self._PR(c * den) for c in v]
        g = self._gcd(pv)
        if g != 0:
            pv = [p // g for p in pv]
        for p in pv:
            if p != 0:
                if p.lc() < 0:
                    pv = [-x for x in pv]
                break
        return tuple(pv)

    def _vec(self, key) -> "vector":
        return self._vector(self.K, list(key))

    # -- the two incidence primitives --------------------------------------
    def _cross(self, a, b):
        return self._vector(
            self.K,
            [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]],
        )

    def join(self, pkey, qkey):
        """Line through two points (cross product).  Returns a canonical key."""
        lk = self._key(self._cross(self._vec(pkey), self._vec(qkey)))
        self.log.append(("join", lk, (pkey, qkey)))
        return lk

    def meet(self, lkey, mkey):
        """Intersection of two lines (cross product).  Returns a canonical key."""
        pk = self._key(self._cross(self._vec(lkey), self._vec(mkey)))
        self.log.append(("meet", pk, (lkey, mkey)))
        return pk

    def point(self, name: str, coords) -> tuple:
        """Introduce a named point with explicit coordinates (a variable input)."""
        k = self._key(coords)
        self.name_of[k] = name
        self.log.append(("point", k, name))
        return k

    # -- reading values off the number line --------------------------------
    def on_line(self, pk, line=None) -> bool:
        """Is ``pk`` a finite point of ``line`` (default the number line)?"""
        line = line or self.ell
        # pk on `line` iff dot(pk, line) == 0; finite iff last coord != 0
        dot = pk[0] * line[0] + pk[1] * line[1] + pk[2] * line[2]
        return dot == 0 and pk[2] != 0

    def coord(self, pk) -> "K":
        """The affine x-coordinate of a finite point of the number line."""
        return self.K(pk[0]) / self.K(pk[2])

    # -- the von Staudt gadgets (§15.1) ------------------------------------
    def add(self, A, B):
        """Von Staudt addition: output point with value ``val(A) + val(B)``.

        Geometrically a parallelogram/translation on the auxiliary line
        ``m = join(U, W)`` (the horizontal at height 1):

            P0 = meet(join(V, O), m)            # (0, 1), the auxiliary origin
            B' = meet(join(V, B), m)            # (b, 1), B lifted to height 1
            d  = join(A, P0);  dir = meet(d, join(U, V))   # direction of AP0
            L  = join(B', dir)                  # through B' parallel to AP0
            out = meet(L, ell)                  # = a + b

        Each step is a single join or meet, so the gadget is a pure incidence
        configuration of 7 constructed lines.
        """
        m = self.join(self.U, self.W)
        P0 = self.meet(self.join(self.V, self.O), m)
        Bp = self.meet(self.join(self.V, B), m)
        d = self.join(A, P0)
        dinf = self.meet(d, self.join(self.U, self.V))
        L = self.join(Bp, dinf)
        return self.meet(L, self.ell)

    def mul(self, A, B):
        """Von Staudt multiplication: output point with value ``val(A) * val(B)``.

        Realizes the projectivity ``t -> val(A) * t`` of the number line (which
        fixes O and U and sends E to A) as a vertical projection onto the
        diagonal followed by a perspectivity whose center is the point at
        infinity of ``join(W, A)``:

            D  = join(O, W)                      # the diagonal y = x
            Y  = meet(D, join(V, B))             # (b, b), B projected onto D
            C  = meet(join(W, A), join(U, V))    # [1-a : 1 : 0], the center
            out = meet(ell, join(C, Y))          # = a * b

        Four incidence primitives; verified symbolically.
        """
        D = self.join(self.O, self.W)
        Y = self.meet(D, self.join(self.V, B))
        C = self.meet(self.join(self.W, A), self.join(self.U, self.V))
        return self.meet(self.ell, self.join(C, Y))

    def neg1(self):
        """The point ``-1 = [-1:0:1]`` as a harmonic-conjugate incidence.

        ``-1`` is the harmonic conjugate of ``E`` with respect to ``{O, U}``,
        built as the third diagonal point of the complete quadrangle
        ``{O, U, V, W}`` (whose side ``VW`` passes through ``E``):

            P = meet(join(O, V), join(U, W))    # (0, 1)
            Q = meet(join(O, W), join(U, V))    # [1 : 1 : 0]
            -1 = meet(ell, join(P, Q))          # = [-1 : 0 : 1]
        """
        if self._neg1 is not None:
            return self._neg1
        P = self.meet(self.join(self.O, self.V), self.join(self.U, self.W))
        Q = self.meet(self.join(self.O, self.W), self.join(self.U, self.V))
        self._neg1 = self.meet(self.ell, self.join(P, Q))
        return self._neg1

    def neg(self, A):
        """Negation = multiplication by ``-1`` (which is itself an incidence)."""
        return self.mul(self.neg1(), A)

    def const(self, n: int):
        """The integer ``n`` on the number line, built by repeated addition."""
        n = int(n)
        if n == 0:
            return self.O
        cur = self.E
        for _ in range(abs(n) - 1):
            cur = self.add(cur, self.E)
        return cur if n > 0 else self.neg(cur)

    # -- introspection -----------------------------------------------------
    def n_joins(self) -> int:
        return sum(1 for k, *_ in self.log if k == "join")

    def n_meets(self) -> int:
        return sum(1 for k, *_ in self.log if k == "meet")

    def n_primitives(self) -> int:
        """Total number of join/meet incidence primitives used so far."""
        return self.n_joins() + self.n_meets()


def realize_incidence(expr, plane: IncPlane | None = None):
    """Build a von Staudt incidence configuration realizing a SymPy polynomial.

    Returns ``(plane, output_key)`` where ``output_key`` is the canonical
    projective point on the number line whose coordinate equals ``expr``.
    Integer coefficients and negation are handled (negation via the
    harmonic-conjugate ``-1``).
    """
    if plane is None:
        syms = sorted({str(s) for s in expr.free_symbols})
        plane = IncPlane(syms)
    # integer literal
    if expr.is_Integer:
        return plane, plane.const(int(expr))
    if expr.is_Symbol:
        nm = str(expr)
        return plane, plane.point(nm, [plane.gens[nm], 0, 1])
    if expr.is_Add:
        terms = expr.as_ordered_terms()
        _, cur = realize_incidence(terms[0], plane)
        for t in terms[1:]:
            _, k = realize_incidence(t, plane)
            cur = plane.add(cur, k)
        return plane, cur
    if expr.is_Mul:
        coeff, args = expr.as_coeff_mul()
        if len(args) == 0:
            return plane, plane.const(int(coeff))
        _, cur = realize_incidence(args[0], plane)
        for t in args[1:]:
            _, k = realize_incidence(t, plane)
            cur = plane.mul(cur, k)
        if int(coeff) != 1:
            cur = plane.mul(cur, plane.const(int(coeff)))
        return plane, cur
    if expr.is_Pow:
        base, expo = expr.args
        expo = int(expo)
        _, cur = realize_incidence(base, plane)
        for _ in range(expo - 1):
            _, k = realize_incidence(base, plane)
            cur = plane.mul(cur, k)
        return plane, cur
    if expr.is_Number:
        return plane, plane.const(int(expr))
    raise ValueError(f"realize_incidence: unsupported expression {expr!r}")


def eval_incidence(plane: IncPlane, out_key) -> sp.Expr:
    """Read the output value off the number line, as a SymPy expression."""
    return sp.sympify(str(plane.coord(out_key)))


def distributivity_incidence_theorem(varsymbols=("a", "b", "c")) -> dict:
    """Build ``a*(b+c)`` and ``a*b+a*c`` in one plane; report coincidence.

    This is the §15.1 headline: distributivity is a *projective incidence
    theorem*.  Both constructions share the frame and the variable points
    ``a, b, c``; the theorem is that their output points are the *same*
    projective point (not merely the same scalar value).
    """
    a, b, c = sp.symbols(varsymbols)
    P = IncPlane(varsymbols)
    _, lhs = realize_incidence(a * (b + c), P)
    _, rhs = realize_incidence(a * b + a * c, P)
    return {
        "plane": P,
        "lhs_key": lhs,
        "rhs_key": rhs,
        "lhs_val": eval_incidence(P, lhs),
        "rhs_val": eval_incidence(P, rhs),
        "coincide": lhs == rhs,
        "n_primitives": P.n_primitives(),
    }


# ---------------------------------------------------------------------------
# §15.2 — bracket ring, Grassmann–Plücker relations, the incidence ideal
# ---------------------------------------------------------------------------


def bracket(plane: IncPlane, i, j, k):
    """The bracket ``[i j k] = det(v_i, v_j, v_k)`` (zero iff the three
    constructed points are collinear).  ``i, j, k`` are canonical point keys."""
    from sage.all import matrix

    M = matrix(plane.K, [list(plane._vec(i)), list(plane._vec(j)), list(plane._vec(k))])
    return M.determinant()


def grassmann_plucker(n: int):
    """Return the 3-term Grassmann–Plücker relations for ``n`` generic points.

    Each relation has the form ``[a b c][a d e] - [a b d][a c e] + [a b e][a c d]``
    (for distinct ``a,b,c,d,e``).  The points are generic (indeterminate
    coordinates), so the brackets are determinants of generic 3×3 matrices; the
    Grassmann–Plücker relation is a polynomial identity and every returned
    polynomial is therefore identically zero — this verifies the bracket ring
    is internally consistent (the brackets satisfy the syzygies they must).
    """
    from sage.all import QQ, matrix, vector
    from sage.all import PolynomialRing as PR

    R = PR(QQ, [f"x{i}_{j}" for i in range(n) for j in range(3)])
    vs = [vector(R, [R.gen(3 * i + j) for j in range(3)]) for i in range(n)]

    def brkt(a, b, c):
        return matrix(R, [list(vs[a]), list(vs[b]), list(vs[c])]).determinant()

    rels = []
    for a, b, c, d, e in combinations(range(n), 5):
        rel = brkt(a, b, c) * brkt(a, d, e) - brkt(a, b, d) * brkt(a, c, e) + brkt(a, b, e) * brkt(a, c, d)
        rels.append(rel)
    return rels


def incidence_constraint_add(varsymbols=("a", "b", "c")) -> dict:
    """The add gadget realizes ``c = a + b`` as an incidence constraint.

    Building the von Staudt add of variable points ``a`` and ``b`` and reading
    the output coordinate gives ``a + b`` exactly; equivalently the gadget
    *imposes* the polynomial relation ``c - (a + b) = 0`` on the realization
    space.  This is the seed of the incidence ideal ``J_inc`` (theory eq. 24):
    identities that hold on the realization space but not universally are
    exactly the elements of ``<c - a - b>`` (and its multiplicative closure).
    """
    a, b, c = sp.symbols(varsymbols)
    P = IncPlane(varsymbols)
    _, out = realize_incidence(a + b, P)
    return {
        "plane": P,
        "relation": sp.sympify(str(P.coord(out))) - c,  # == 0  =>  c = a + b
        "n_primitives": P.n_primitives(),
    }


def incidence_equivalent(expr_k, expr_l, relation) -> dict:
    """Check whether ``Phi(K) - Phi(L)`` lies in the incidence ideal (eq. 24).

    ``relation`` is the polynomial relation the incidence imposes (e.g.
    ``c - a - b``).  We test ideal membership of ``expr_k - expr_l`` in the
    principal ideal ``<relation>`` *over QQ[a,b,c,...]* — exactly via Singular's
    reduction.  A positive answer means the two complexes agree *on the
    realization space*, even if their Phi-difference is not universally zero.
    """
    from sage.all import QQ
    from sage.all import PolynomialRing as PR

    syms = sorted({str(s) for s in sp.sympify(expr_k).free_symbols}
                  | {str(s) for s in sp.sympify(expr_l).free_symbols}
                  | {str(s) for s in relation.free_symbols})
    R = PR(QQ, syms)
    K = sp.sympify(expr_k) - sp.sympify(expr_l)
    rel = relation
    gK = R(str(sp.expand(K)))
    gRel = R(str(sp.expand(rel)))
    J = R.ideal(gRel)
    rem = J.reduce(gK)  # normal form mod <relation>
    return {
        "diff": sp.expand(K),
        "relation": rel,
        "remainder": sp.sympify(str(rem)),
        "in_Jinc": rem == 0,
    }


# ---------------------------------------------------------------------------
# §15.3 — oriented-matroid circuits and the arithmetic defect
# ---------------------------------------------------------------------------


def circuits_affine(coords: list) -> list:
    """All circuits (minimal affine dependences) of a planar point set.

    ``coords`` is a list of 2-vectors over QQ.  A circuit is a subset ``C`` whose
    homogenized vectors ``(p, 1)`` have rank ``|C| - 1`` (exactly one affine
    dependence) and every proper subset is independent.  Circuit sizes range
    from 3 (a collinear triple) up to ``d + 2`` (general position).  Returns a
    list of ``(frozenset(C), Cplus, Cminus, relation_dict)`` where the relation
    is ``sum rel[i] * p_i = 0`` with ``rel[i] > 0`` on ``Cplus`` and ``< 0`` on
    ``Cminus``.
    """
    from sage.all import QQ, matrix, vector

    coords = [vector(QQ, [QQ(c) for c in p]) for p in coords]
    n = len(coords)
    A = matrix(QQ, [list(p) + [QQ(1)] for p in coords])  # rows = homogenized points
    cirs = []
    for k in range(3, n + 1):
        for S in combinations(range(n), k):
            sub = A[list(S), :]
            if sub.rank() != k - 1:  # need exactly one affine dependence
                continue
            minimal = all(
                A[list(S[:i]) + list(S[i + 1:]), :].rank() == k - 1
                for i in range(k)
            )
            if not minimal:
                continue
            rel = sub.left_kernel().basis()[0]
            Cp = [S[i] for i in range(k) if rel[i] > 0]
            Cm = [S[i] for i in range(k) if rel[i] < 0]
            cirs.append(
                (frozenset(S), Cp, Cm, {S[i]: int(rel[i]) for i in range(k)})
            )
    return cirs


def circuits_linear(vectors: list) -> list:
    """All circuits (minimal *linear* dependences) of a vector configuration.

    Used by :func:`orlik_solomon`: a hyperplane arrangement's circuits are the
    minimally dependent sets of its normal vectors (linear, not affine,
    dependence).  For ``r`` normals spanning ``K^r`` a generic circuit has size
    ``r + 1``.
    """
    from sage.all import QQ, matrix, vector

    vecs = [vector(QQ, [QQ(c) for c in v]) for v in vectors]
    n = len(vecs)
    A = matrix(QQ, [list(v) for v in vecs])  # rows = vectors
    cirs = []
    for k in range(2, n + 1):
        for S in combinations(range(n), k):
            sub = A[list(S), :]
            if sub.rank() != k - 1:
                continue
            minimal = all(
                A[list(S[:i]) + list(S[i + 1:]), :].rank() == k - 1
                for i in range(k)
            )
            if not minimal:
                continue
            rel = sub.left_kernel().basis()[0]
            Cp = [S[i] for i in range(k) if rel[i] > 0]
            Cm = [S[i] for i in range(k) if rel[i] < 0]
            cirs.append((frozenset(S), Cp, Cm, {S[i]: int(rel[i]) for i in range(k)}))
    return cirs


def circuit_triangulations(C: frozenset, d: int = 2) -> tuple:
    """The two triangulations of a circuit's convex hull.

    For a 2-2 circuit (``|C|=4`` in convex position, a quadrilateral) the two
    triangulations are the two diagonals.  For a 3-1 / 1-3 circuit (one point
    inside the triangle of the other three) the two triangulations are the bare
    outer triangle versus the cone from the interior point.  Returns two lists
    of triangular faces (vertex-index tuples).  Vertices are taken in sorted
    order of ``C``.
    """
    s = sorted(C)
    if len(s) != 4 or d != 2:
        raise ValueError("circuit_triangulations currently handles 4-point planar circuits")
    a, b, c, e = s
    # 2-2 pattern: diagonals are {a,c} and {b,e}
    t1 = [(a, b, c), (a, c, e)]
    t2 = [(a, b, e), (b, c, e)]
    return t1, t2


def arithmetic_defect(tri_plus, tri_minus, labels) -> sp.Expr:
    """The arithmetic defect ``D_C = Phi(C+) - Phi(C-)`` (theory eq. 25).

    ``labels`` maps a vertex index to a SymPy expression (its scalar label).
    ``Phi`` of a triangulation is the sum of its face monomials (theory eq. 3,
    restricted to the 2-faces of the triangulation).  ``D_C = 0`` means the
    circuit's bistellar flip is universally arithmetic-preserving.
    """
    def phi(triangulation):
        total = sp.Integer(0)
        for face in triangulation:
            m = sp.Integer(1)
            for v in face:
                m = m * labels[v]
            total = total + m
        return sp.expand(total)

    return sp.expand(phi(tri_plus) - phi(tri_minus))


# ---------------------------------------------------------------------------
# §15.4 — Orlik–Solomon algebra via the no-broken-circuit basis
# ---------------------------------------------------------------------------


def orlik_solomon(hyperplanes: list) -> dict:
    """The Orlik–Solomon algebra of a hyperplane arrangement (§15.4).

    A *second* invariant alongside ``Phi``: where ``Phi`` records products of
    scalar labels, the Orlik–Solomon algebra records the *dependencies* among
    the incidence constraints.  For a central arrangement in ``K^3`` given by
    hyperplane normal vectors, the OS algebra is the quotient of the exterior
    algebra on generators ``e_i`` (one per hyperplane) by the Orlik–Solomon
    ideal generated by ``sum_{i in dependent S} sign * e_{S\i}`` for each
    minimally dependent (circuit) set ``S`` of normals.

    The graded Betti numbers are computed from the no-broken-circuit (NBC)
    basis: fix the input order, delete the least element of each circuit, and
    count subsets containing no resulting broken circuit.  In particular,
    ``beta1`` is *not* the number of circuits.  For the simple rank-two
    uniform matroid ``U(2,n)`` the result is ``(1,n,n-1)``.
    """
    cirs = circuits_linear(hyperplanes)  # normals: linear dependence
    # OS generators: for each circuit S,  d(e_S) = sum_{i in S} (-1)^j e_{S\i}
    os_gens = []
    n = len(hyperplanes)
    for (S, Cp, Cm, rel) in cirs:
        s = sorted(S)
        gen = []
        for pos, i in enumerate(s):
            rest = tuple(x for j, x in enumerate(s) if j != pos)
            sign = (-1) ** pos
            gen.append((sign, rest))
        os_gens.append({"circuit": s, "differential": gen})
    circuit_sets = [frozenset(S) for (S, _Cp, _Cm, _rel) in cirs]
    broken_circuits = {
        frozenset(set(C) - {min(C)}) for C in circuit_sets if C
    }
    nbc_sets = []
    betti = [0] * (n + 1)
    for degree in range(n + 1):
        for subset in combinations(range(n), degree):
            S = frozenset(subset)
            if not any(B <= S for B in broken_circuits):
                nbc_sets.append(subset)
                betti[degree] += 1
    while betti and betti[-1] == 0:
        betti.pop()

    return {
        "n_hyperplanes": n,
        "circuits": [(sorted(S), Cp, Cm) for (S, Cp, Cm, _) in cirs],
        "os_generators": os_gens,
        "broken_circuits": sorted(
            (tuple(sorted(B)) for B in broken_circuits),
            key=lambda B: (len(B), B),
        ),
        "nbc_sets": nbc_sets,
        "betti": tuple(betti),
        "beta1": betti[1] if len(betti) > 1 else 0,
        "n_circuits": len(cirs),
    }
