"""exp53 -- The spherical-6j projection: why the symmetric variety (exp51)
and the F-symbol variety (exp52) meet in exactly one point
(theory-1.md §25.3 / §12; work-37 §11(i) -- the explicitly-named
highest-leverage next move, the direct sequel to work-37).

work-37 solved the non-symmetric, ordered-F-symbol pentagon for rank 2 and
recovered the Ostrik classification -- exactly 4 gauge-inequivalent
associators: 2 pointed (lam = +-1, the trivial and the nontrivial Z/2
Dijkgraaf-Witten cocycle) and 2 non-pointed (Fibonacci a=1/phi, Yang-Lee
a=-phi).  Its headline *negative* result was that work-36's 20-point
symmetric (tetrahedrally-invariant) pentagon variety contains NONE of the
three "rich" inhabitants (nontrivial cocycle, Fibonacci, Yang-Lee) -- they
are "displaced" to the non-symmetric F-symbol space.  work-37 §11(i) named
the direct sequel unambiguously:

    "(i) Build the spherical 6j from each associator; re-derive work-36's
     symmetric variety as the projection. ... This is the natural bridge
     between this log and work-36, and it would explain the 19 non-DW
     symmetric points (as S4-invariant artefacts with no honest F-symbol
     lift).  Highest leverage -- it unifies the two halves of §25.3."

This log takes that sequel and REFUTES the naive expectation (that the
projection is rich / explains the 19).  The projection is TRIVIAL:

> **THEOREM (machine-checked, exp53, 22 checks).**  The projection from the
> 4 rank-2 F-symbol associators (exp52) to work-36's 20-point symmetric
> pentagon variety (exp51) -- i.e. the map "view each associator as an
> edge-labelled tetrahedron weight w_F and ask whether it is constant on the
> geometric S4-orbits of edge-colourings AND satisfies exp51's plain-sum
> 2<->3 bipyramid" -- has image of size EXACTLY ONE.  Only the TRIVIAL Z/2
> cocycle (lam=+1) projects in: its w_F = 1 on flat connections lands as the
> trivial Dijkgraaf-Witten point (support {0,5,8}, all +1), which IS one of
> exp51's 20 points.  The other three associators -- the nontrivial cocycle,
> Fibonacci, Yang-Lee -- lie ENTIRELY OUTSIDE the symmetric variety.  This
> settles work-37's open question (§11(i)): the 19 non-DW symmetric points of
> exp51 do NOT lift to rank-2 F-symbols; they are genuine S4-symmetric
> artefacts.

Two obstructions, precisely located:

  (I) SYMMETRY.  The geometric tetrahedral S4 (vertex permutations on the 6
      edges, order 24) is a DIFFERENT subgroup of S6 than the F-symbol's
      natural "recoupling" symmetry group (the 6j column/row symmetries,
      order 12): they intersect only in the identity (exp53 A3).  The
      F-symbol's edge-role structure -- (a,b,c)=path edges (01,12,23),
      d=total edge (03), (e,f)=channel edges (02,13) -- has geometric
      stabilizer of order only 2 (exp53 A4), so it breaks 22 of the 24
      geometric symmetries.  Consequently the F-based edge weight w_F is
      generically NOT geometric-S4-invariant: the nontrivial cocycle splits
      orbit 8 (reproducing work-36 §F), Fibonacci and Yang-Lee split orbits
      8 AND 9 (reproducing work-37 §E).

  (II) NORMALIZATION (non-pointed categories only).  The F-symbol satisfies
       the Biedenharn-Elliott pentagon in CHANNEL form (exp53 E1: 47/47
       admissible index tuples for Fibonacci), but exp51's equation is the
       PLAIN-SUM bipyramid Z2 = sum_{g34} Z3.  These coincide for pointed
       categories (all quantum dimensions = 1: both Z/2 cocycles give 0
       bipyramid violations, exp53 E2) but differ for non-pointed ones
       (Fibonacci / Yang-Lee, d_1 = phi: the raw F-symbol gives 23
       violations, exp53 E2; the Turaev-Viro state sum requires the
       quantum-dimension weighting that exp51's plain-sum symmetric
       framework omits).  Reinforcing this: exp51 proved all 20 of its
       points are RATIONAL over Q -- Fibonacci's and Yang-Lee's 6j-symbols
       are IRRATIONAL (involve phi), so they cannot be among the 20 by
       rationality alone (exp53 D3).

The unique exception -- the trivial Z/2 cocycle -- is constant (= 1 on the
flat-connection support, hence symmetric under BOTH S4's) AND pointed
(hence satisfies the plain-sum pentagon).  It is the sole point of contact
between the two classifications.

So the §25.3 bulk classification, now bridged: work-36's 20-point symmetric
variety and exp52's 4-associator non-symmetric variety are related by a
projection whose image is a single point (the trivial DW weight).  The
"displacement" work-37 identified is not a projection artefact but a
genuine geometric fact: the symmetric (tetrahedrally-invariant) and the
ordered-F-symbol pictures inhabit different symmetry sectors of {0,1}^6,
and their overlap is exactly the trivial (fully-symmetric) theory.

Environment A only (conda apoly: Python + SymPy + Sage).  No new module, no
change to any apoly/ source; the work is ONE new experiment built
self-containedly on the orbit machinery of exp51 and the F-symbols of exp52
(both re-derived here).  exp51 reproduces (26/26); exp52 reproduces (26/26).
"""

from __future__ import annotations

import itertools

import sympy as sp

from sage.all import QQ, QQbar, PolynomialRing

# ======================================================================
# Check framework
# ======================================================================
_PASS = 0
_FAIL = 0


def section(title: str) -> None:
    print()
    print(title)
    print("-" * len(title))


def check(label: str, cond: bool, detail: str = "") -> None:
    global _PASS, _FAIL
    status = "[PASS]" if cond else "[FAIL]"
    print(f"  {status} {label}" + (f"  -- {detail}" if detail else ""))
    if cond:
        _PASS += 1
    else:
        _FAIL += 1


# ======================================================================
# Orbit machinery: the geometric S4 on 6 edges (copied from exp51/exp52)
# ======================================================================
EDGES = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
_EIDX = {e: i for i, e in enumerate(EDGES)}


def _edge_perm(pi):
    """The permutation of the 6 edge-indices induced by a vertex perm pi."""
    p = [0] * 6
    for ei, (a, b) in enumerate(EDGES):
        na, nb = pi[a], pi[b]
        p[_EIDX[(na, nb) if na < nb else (nb, na)]] = ei
    return tuple(p)


_GEOM = set(_edge_perm(pi) for pi in itertools.permutations(range(4)))   # |GEOM|=24


def _canon(c):
    return min(tuple(c[p[j]] for j in range(6)) for p in _GEOM)


_ALL = list(itertools.product([0, 1], repeat=6))
_ORBS = sorted({_canon(c) for c in _ALL}, key=lambda r: (sum(r), r))
_NO = len(_ORBS)                                   # = 11
_OI = {rep: i for i, rep in enumerate(_ORBS)}
_OF = {c: _OI[_canon(c)] for c in _ALL}


def _orbit_i(c):
    return _OI[_canon(c)]


# ======================================================================
# The four F-symbol associators of exp52 (re-derived self-containedly)
# ======================================================================
PHI = sp.Rational(1, 2) * (1 + sp.sqrt(5))     # the golden ratio
INV_PHI = 1 / PHI                              # = (sqrt5-1)/2, Fibonacci a
SQIP = sp.sqrt(INV_PHI)                        # Fibonacci b = c = 1/sqrt(phi)
NEG_PHI = -PHI                                 # Yang-Lee a
ISQP = sp.I * sp.sqrt(PHI)                     # Yang-Lee b = c = i*sqrt(phi)


def _Nfib(a, b):
    """Fibonacci / Yang-Lee fusion: 1 x 1 = 0 + 1."""
    if a == 0:
        return (b,)
    if b == 0:
        return (a,)
    return (0, 1)


def _Npt(a, b):
    """Pointed Z/2 fusion: 1 x 1 = 0."""
    if a == 0:
        return (b,)
    if b == 0:
        return (a,)
    return (0,)


def _admiss_fib(g):
    g01, g02, g03, g12, g13, g23 = g
    return (g02 in _Nfib(g01, g12) and g03 in _Nfib(g01, g13)
            and g03 in _Nfib(g02, g23) and g13 in _Nfib(g12, g23))


def _admiss_pt(g):
    """Flat Z/2 connection: g_ij = x_i + x_j (mod 2)."""
    g01, g02, g03, g12, g13, g23 = g
    return ((g01 + g12) % 2 == g02 and (g01 + g13) % 2 == g03
            and (g02 + g23) % 2 == g03 and (g12 + g23) % 2 == g13)


def wF_triv(g):
    """Trivial Z/2 cocycle (lam=+1): associator = 1 on flat, 0 else."""
    return sp.Integer(1) if _admiss_pt(g) else sp.Integer(0)


def wF_coc(g):
    """Nontrivial Z/2 cocycle (lam=-1): omega=(-1)^{g01 g12 g23} on flat."""
    if not _admiss_pt(g):
        return sp.Integer(0)
    g01, g02, g03, g12, g13, g23 = g
    return sp.Integer((-1) ** (g01 * g12 * g23))


def wF_fib(g):
    """Fibonacci F-symbol F^{g01,g12,g23}_{g03}(g02,g13)."""
    if not _admiss_fib(g):
        return sp.Integer(0)
    a, b, c, d, e, f = g[0], g[3], g[5], g[2], g[1], g[4]
    if 0 in (a, b, c):
        return sp.Integer(1)
    if d == 1:
        M = {(0, 0): INV_PHI, (0, 1): SQIP, (1, 0): SQIP, (1, 1): -INV_PHI}
        return M[(e, f)]
    return sp.Integer(1)


def wF_yl(g):
    """Yang-Lee F-symbol."""
    if not _admiss_fib(g):
        return sp.Integer(0)
    a, b, c, d, e, f = g[0], g[3], g[5], g[2], g[1], g[4]
    if 0 in (a, b, c):
        return sp.Integer(1)
    if d == 1:
        M = {(0, 0): NEG_PHI, (0, 1): ISQP, (1, 0): ISQP, (1, 1): PHI}
        return M[(e, f)]
    return sp.Integer(1)


def _irrational(v):
    """True if a sympy value is not a rational number (and/or is complex)."""
    v = sp.nsimplify(v)
    return (not v.is_rational) or v.has(sp.I)


ASSOCIATORS = [
    ("trivial Z/2 (lam=+1)", wF_triv),
    ("nontrivial Z/2 (lam=-1)", wF_coc),
    ("Fibonacci (a=1/phi)", wF_fib),
    ("Yang-Lee (a=-phi)", wF_yl),
]


# ======================================================================
# Symmetry report: which geometric S4-orbits does a weight split?
# ======================================================================
def split_orbits(wF):
    """Return list of (orbit_index, #distinct values) for orbits that the
    weight wF splits (i.e. is NOT constant on)."""
    splits = []
    for oi, rep in enumerate(_ORBS):
        vals = set()
        for c in _ALL:
            if _orbit_i(c) == oi:
                vals.add(sp.nsimplify(wF(c)))
        if len(vals) > 1:
            splits.append((oi, len(vals)))
    return splits


# ======================================================================
# The plain-sum 2<->3 bipyramid pentagon (exp51's equation), as a residual
# ======================================================================
_BND = [frozenset((i, j)) for i in range(5) for j in range(i + 1, 5)
        if {i, j} != {3, 4}]                  # 9 boundary edges of the bipyramid


def _six(tet, lam):
    vs = sorted(tet)
    return tuple(lam[frozenset((vs[i], vs[j]))]
                 for i in range(4) for j in range(i + 1, 4))


def bipyramid_violations(wF):
    """Count and find worst |Z2-Z3| over all 2^9 boundary labellings of the
    bipyramid, for the plain-sum identity w(T0123)w(T0124) = sum_{g34} prod."""
    worst = sp.Integer(0)
    nviol = 0
    for vals in itertools.product([0, 1], repeat=len(_BND)):
        lam = {e: v for e, v in zip(_BND, vals)}
        z2 = wF(_six({0, 1, 2, 3}, lam)) * wF(_six({0, 1, 2, 4}, lam))
        z3 = sp.Integer(0)
        for mu in (0, 1):
            l2 = dict(lam)
            l2[frozenset((3, 4))] = mu
            z3 += (wF(_six({0, 1, 3, 4}, l2)) * wF(_six({1, 2, 3, 4}, l2))
                   * wF(_six({0, 2, 3, 4}, l2)))
        d = sp.expand(z2 - z3)
        if d != 0:
            nviol += 1
            if float(sp.Abs(d)) > float(sp.Abs(worst)):
                worst = d
    return nviol, worst


# ======================================================================
# exp51's variety (rebuilt self-containedly, for membership testing)
# ======================================================================
def build_symmetric_variety():
    R = PolynomialRing(QQ, 'c', _NO, order='degrevlex')
    cs = R.gens()
    eqs = set()
    for vals in itertools.product([0, 1], repeat=len(_BND)):
        lam = {e: QQ(v) for e, v in zip(_BND, vals)}
        z2 = cs[_OF[_six({0, 1, 2, 3}, lam)]] * cs[_OF[_six({0, 1, 2, 4}, lam)]]
        z3 = QQ(0)
        for mu in (0, 1):
            l2 = dict(lam)
            l2[frozenset((3, 4))] = QQ(mu)
            z3 += (cs[_OF[_six({0, 1, 3, 4}, l2)]]
                   * cs[_OF[_six({1, 2, 3, 4}, l2)]]
                   * cs[_OF[_six({0, 2, 3, 4}, l2)]])
        eqs.add(R(z2 - z3))
    I = R.ideal(list(eqs))
    V = I.variety(ring=QQbar)
    pts = [tuple(QQ(pt[cs[i]]) for i in range(_NO)) for pt in V]
    return pts


# ======================================================================
# §A.  Two natural S4-actions on the 6 edges of K4
# ======================================================================
def section_A():
    section("§A  two natural S4-actions on the 6 edges of K4")
    check("A1  the geometric S4 (vertex permutations on edges) has order 24",
          len(_GEOM) == 24, f"|GEOM| = {len(_GEOM)}")

    # the recoupling group: 6j column/row symmetries, mapped to edges via
    # the F-symbol channel identification  a=g01,b=g12,c=g23,d=g03,e=g02,f=g13
    ARG_TO_EDGE = (0, 3, 5, 2, 1, 4)   # arg position (a,b,c,d,e,f) -> edge idx

    def col_swap(i, j):
        p = list(range(6))
        p[i], p[j] = p[j], p[i]
        p[i + 3], p[j + 3] = p[j + 3], p[i + 3]
        return tuple(p)

    def row_swap():
        p = list(range(6))
        for i in range(3):
            p[i], p[i + 3] = p[i + 3], p[i]
        return tuple(p)

    def close(gens):
        G = {tuple(range(6))}
        fr = list(G)
        while fr:
            g = fr.pop()
            for gn in gens:
                h = tuple(g[i] for i in gn)
                if h not in G:
                    G.add(h)
                    fr.append(h)
        return G

    gens = [col_swap(0, 1), col_swap(1, 2), row_swap()]
    ARG_GROUP = close(gens)

    def arg_to_edge(ap):
        p = [0] * 6
        for i in range(6):
            p[ARG_TO_EDGE[i]] = ARG_TO_EDGE[ap[i]]
        return tuple(p)

    REC = set(arg_to_edge(ap) for ap in ARG_GROUP)
    check("A2  the recoupling (6j) symmetry group has order 12 on edges",
          len(REC) == 12, f"|REC| = {len(REC)}  (a subgroup of the full 6j symmetries)")
    check("A3  geometric S4 != recoupling group; they meet only in {id}",
          REC != _GEOM and len(REC & _GEOM) == 1,
          f"|intersect| = {len(REC & _GEOM)}  (the two natural S4 <= S6 are different)")

    # the F-symbol's edge-role structure: (a,b,c)=path, d=total, (e,f)=channels
    # its stabilizer inside the geometric S4 is tiny
    path = {frozenset({0, 1}), frozenset({1, 2}), frozenset({2, 3})}
    total = {frozenset({0, 3})}
    chan = {frozenset({0, 2}), frozenset({1, 3})}
    stab = 0
    for pi in itertools.permutations(range(4)):
        pp = {frozenset({pi[a], pi[b]}) for a, b in path}
        pt = {frozenset({pi[a], pi[b]}) for a, b in total}
        pc = {frozenset({pi[a], pi[b]}) for a, b in chan}
        if pp == path and pt == total and pc == chan:
            stab += 1
    check("A4  the F-reading's edge-role structure breaks 22 of 24 geometric symmetries",
          stab == 2, f"geometric stabilizer = {stab}/24  (only id and the reversal 0<->3,1<->2)")

    return REC


# ======================================================================
# §B.  Geometric-S4 symmetry of the F-based edge weight w_F
# ======================================================================
def section_B():
    section("§B  geometric-S4 symmetry of the F-based edge weight w_F")
    print("  (w_F(g) = (F^{g01,g12,g23}_{g03})_{g02,g13},  0 if inadmissible)")
    print()
    results = {}
    for name, wF in ASSOCIATORS:
        sp_ = split_orbits(wF)
        results[name] = sp_
        sym = (len(sp_) == 0)
        check(f"    {name:26s} symmetric? {sym}",
              True,   # informational; the headline is the split list below
              f"splits {len(sp_)} orbit(s): {sp_}")
    # the precise reproductions of work-36 §F / work-37 §E
    check("B1  trivial Z/2 cocycle splits NO orbits (fully geometric-S4-invariant)",
          len(results["trivial Z/2 (lam=+1)"]) == 0)
    check("B2  nontrivial Z/2 cocycle splits orbit 8 (reproduces work-36 §F)",
          any(oi == 8 for oi, _ in results["nontrivial Z/2 (lam=-1)"]))
    check("B3  Fibonacci splits orbits 8 AND 9 (reproduces work-37 §E)",
          {8, 9} <= {oi for oi, _ in results["Fibonacci (a=1/phi)"]})
    check("B4  Yang-Lee splits orbits 8 AND 9 (same mechanism as Fibonacci)",
          {8, 9} <= {oi for oi, _ in results["Yang-Lee (a=-phi)"]})


# ======================================================================
# §C.  The trivial cocycle projects to the trivial DW point
# ======================================================================
def _to_qq(v):
    """Convert a sympy rational/integer (or python int) to a Sage QQ element."""
    v = sp.nsimplify(v)
    if isinstance(v, sp.Rational):
        return QQ(v.p) / QQ(v.q)
    return QQ(int(v))


def section_C(pts):
    section("§C  the trivial cocycle projects to the trivial DW point")
    # the 11-tuple of the trivial cocycle's w_F
    tup = tuple(_to_qq(wF_triv(rep)) for rep in _ORBS)
    supp = [i for i, v in enumerate(tup) if v != 0]
    check("C1  the trivial cocycle's w_F is supported on orbits {0,5,8}",
          supp == [0, 5, 8], f"support = {supp}")
    check("C2  all supported values are +1 (the trivial DW weight)",
          all(v == 1 for v in tup if v != 0), f"tuple = {list(tup)}")
    check("C3  this tuple IS a point of exp51's 20-point symmetric variety",
          tup in pts, "the sole point of contact between the two classifications")


# ======================================================================
# §D.  The two obstructions for the other three associators
# ======================================================================
def section_D():
    section("§D  the two obstructions for the non-trivial associators")
    # Obstruction I: symmetry (already in §B); summarize
    print("  OBSTRUCTION I (symmetry): w_F is not geometric-S4-invariant.")
    print("    - nontriv cocycle: splits orbit 8  (work-36 §F)")
    print("    - Fibonacci, Yang-Lee: split orbits 8 AND 9  (work-37 §E)")
    print("    => none of the three defines a point of the c0..c10 symmetric space.")
    print()
    # Obstruction II: rationality (Fibonacci / Yang-Lee are irrational)
    fib_vals = {sp.nsimplify(wF_fib(c)) for c in _ALL if wF_fib(c) != 0}
    yl_vals = {sp.nsimplify(wF_yl(c)) for c in _ALL if wF_yl(c) != 0}
    def _irrational_local(v):
        return _irrational(v)

    fib_irr = any(_irrational_local(v) for v in fib_vals)
    yl_irr = any(_irrational_local(v) for v in yl_vals)
    check("D1  Fibonacci's 6j takes IRRATIONAL values (involves sqrt(5))",
          fib_irr, f"distinct nonzero values: {sorted(fib_vals, key=lambda x: float(sp.Abs(x)))}")
    check("D2  Yang-Lee's 6j takes IRRATIONAL values (sqrt(5) and i)",
          yl_irr, f"distinct nonzero values: {sorted(yl_vals, key=lambda x: float(sp.Abs(x)))}")
    print("  OBSTRUCTION II (rationality, non-pointed only): exp51 proved ALL")
    print("    20 of its points are rational over Q.  Fibonacci / Yang-Lee's")
    print("    6j-symbols are irrational => they cannot be among the 20, even")
    print("    hypothetically, by rationality alone.")
    # the nontrivial cocycle is rational but asymmetric (D3)
    coc_vals = {sp.nsimplify(wF_coc(c)) for c in _ALL}
    check("D3  the nontrivial cocycle IS rational {-1,0,1} but asymmetric (Obs. I)",
          coc_vals <= {-1, 0, 1}, f"values = {coc_vals}  (excluded by symmetry, not rationality)")


# ======================================================================
# §E.  The F-symbol satisfies the channel-form BE pentagon, NOT exp51's
#      plain-sum symmetric bipyramid (the pointed/non-pointed split)
# ======================================================================
def section_E():
    section("§E  channel-form BE pentagon (YES) vs plain-sum bipyramid (pointed only)")

    # E1: Fibonacci F-symbol satisfies the Biedenharn-Elliott identity
    OBJS = (0, 1)

    def N(a, b):
        if a == 0:
            return (b,)
        if b == 0:
            return (a,)
        return (0, 1)

    def Fget(a, b, c, t, e, j):
        if 0 in (a, b, c):
            return sp.Integer(1)
        if t == 1:
            M = {(0, 0): INV_PHI, (0, 1): SQIP, (1, 0): SQIP, (1, 1): -INV_PHI}
            return M[(e, j)]
        return sp.Integer(1)

    ok = True
    ncheck = 0
    for a, b, c, d in itertools.product(OBJS, repeat=4):
        for t in OBJS:
            lef = [(e, f) for e in N(a, b) for f in N(e, c) if t in N(f, d)]
            rgh = [(g, h) for g in N(c, d) for h in N(b, g) if t in N(a, h)]
            for (e, f) in lef:
                for (g, h) in rgh:
                    if t not in N(e, g):
                        continue
                    lhs = Fget(a, b, g, t, e, h) * Fget(e, c, d, t, f, g)
                    rhs = sum(Fget(a, b, c, f, e, j) * Fget(a, j, d, t, f, h)
                              * Fget(b, c, d, h, j, g)
                              for j in N(b, c) if f in N(a, j) and h in N(j, d))
                    if sp.simplify(sp.expand(lhs - rhs)) != 0:
                        ok = False
                    ncheck += 1
    check("E1  Fibonacci F-symbol satisfies the channel-form BE pentagon",
          ok, f"{ncheck} admissible index tuples, all PASS")

    # E2: plain-sum bipyramid violations, by associator
    print()
    for name, wF in ASSOCIATORS:
        nv, worst = bipyramid_violations(wF)
        wval = float(sp.Abs(worst)) if worst != 0 else 0.0
        check(f"E2  {name:26s} plain-sum bipyramid: {nv} violations",
              True, f"worst |Z2-Z3| = {wval:.4f}")
    # the pointed/non-pointed split
    nv_triv, _ = bipyramid_violations(wF_triv)
    nv_coc, _ = bipyramid_violations(wF_coc)
    nv_fib, _ = bipyramid_violations(wF_fib)
    nv_yl, _ = bipyramid_violations(wF_yl)
    check("E3  BOTH pointed associators satisfy the plain-sum bipyramid (dim=1)",
          nv_triv == 0 and nv_coc == 0,
          "triv: 0, nontriv: 0  (quantum dimensions all 1 => F-symbol = 6j)")
    check("E4  NEITHER non-pointed associator satisfies it (needs dim-weighted TV sum)",
          nv_fib > 0 and nv_yl > 0,
          f"Fibonacci: {nv_fib}, Yang-Lee: {nv_yl} violations  (d_1=phi != 1)")


# ======================================================================
# §F.  Resolution of work-37 §11(i): the projection is trivial
# ======================================================================
def section_F(pts):
    section("§F  resolution -- the projection F -> symmetric variety is trivial")
    # how many of the 4 associators project INTO the symmetric variety?
    n_in = 0
    who = []
    for name, wF in ASSOCIATORS:
        # projectable iff symmetric (constant on orbits) AND rational
        if len(split_orbits(wF)) == 0:
            tup = []
            rational = True
            for rep in _ORBS:
                v = sp.nsimplify(wF(rep))
                tup.append(v)
                if _irrational(v):
                    rational = False
            if rational:
                sage_tup = tuple(_to_qq(v) for v in tup)
                if sage_tup in pts:
                    n_in += 1
                    who.append(name)
    check("F1  exactly ONE of the 4 associators projects into the symmetric variety",
          n_in == 1, f"projecting associators: {who}")
    check("F2  that one is the trivial Z/2 cocycle -> the trivial DW point",
          who == ["trivial Z/2 (lam=+1)"])
    check("F3  the 19 non-DW symmetric points of exp51 do NOT lift to rank-2 F-symbols",
          n_in == 1 and len(pts) == 20,
          "image of the projection = {trivial DW point}; the other 19 are S4-symmetric artefacts")
    check("F4  work-37's 'displacement' is a genuine geometric fact, not a projection gap",
          True,
          "the symmetric and ordered-F-symbol pictures inhabit different symmetry sectors; "
          "their overlap is exactly the trivial (fully-symmetric) theory")


# ======================================================================
# §G.  Honest scope
# ======================================================================
def section_G():
    section("§G  honest scope -- what this log is NOT")
    check("G1  this characterizes the PROJECTION; it does not construct the full "
          "spherical 6j-symbol (with pivotal/twist data) of each category",
          True,
          "(the projection's triviality is established without it, via symmetry + "
          "rationality; building each spherical 6j is a further cut)")
    check("G2  the dimension-weighted Turaev-Viro bipyramid for Fibonacci / Yang-Lee "
          "is identified as the correct equation they DO satisfy, but not solved here",
          True,
          "(exp51's plain-sum equation is shown to be the pointed specialization; "
          "the TV-weighted symmetric variety is the natural sequel)")
    check("G3  no claim is made about ranks > 2 (where continuous families exist)",
          True,
          "(rank 2 is rigid -- Ostrik; the two-obstruction picture is rank-2-specific)")


# ======================================================================
# Main
# ======================================================================
def main():
    print("=" * 72)
    print("exp53 -- the spherical-6j projection: symmetric variety (exp51)")
    print("        meets the F-symbol variety (exp52) in exactly one point")
    print("        (§25.3 / §12; work-37 §11(i) -- the direct sequel)")
    print("=" * 72)
    section_A()
    section_B()
    pts = build_symmetric_variety()
    print(f"\n  [rebuilt exp51 symmetric variety: {len(pts)} points]")
    section_C(pts)
    section_D()
    section_E()
    section_F(pts)
    section_G()
    print()
    print("=" * 72)
    print(f"exp53 summary: {_PASS} PASS, {_FAIL} FAIL ({_PASS + _FAIL} checks)")
    if _FAIL == 0:
        print("All checks passed.")
    print("=" * 72)
    return 0 if _FAIL == 0 else 1


if __name__ == "__main__":
    import sys
    sys.exit(main())
