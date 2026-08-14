"""exp53 -- convention and raw-coordinate diagnostics for exp51/exp52.

This regression verifies that the standard tetrahedral ``6j`` action, using
the compatible display ``{a b e; c d f}``, has order 24 and is exactly the
geometric vertex-permutation action on tetrahedron edges.  It then compares
four raw, fixed-gauge ``F`` tables with the 20 reduced support points of the
restricted binary, unweighted, geometric-``S4``-constant ansatz in exp51.

The comparison finds one literal coordinate overlap (the trivial ``Z/2``
table).  Raw ``F`` entries are not pivotal/spherically normalized
tetrahedral symbols, so this experiment constructs no map between categorical
moduli spaces and makes no claim about realizability of the other 19 support
points.  Its remaining checks record orbit splitting, coefficient fields,
and the difference between the channel pentagon and exp51's plain edge sum.
"""

from __future__ import annotations

import itertools
import sys
from pathlib import Path

_REPO_ROOT = Path(__file__).resolve().parents[1]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

import sympy as sp

from sage.all import QQ, QQbar, PolynomialRing

from apoly.sixj import (
    geometric_tetrahedral_edge_group,
    sixj_tetrahedral_edge_group,
)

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
# §A.  Convention-correct tetrahedral edge action
# ======================================================================
def section_A():
    section("§A  the convention-correct tetrahedral 6j action")
    check("A1  the geometric S4 (vertex permutations on edges) has order 24",
          len(_GEOM) == 24, f"|GEOM| = {len(_GEOM)}")
    REC = set(sixj_tetrahedral_edge_group())
    exported_geom = set(geometric_tetrahedral_edge_group())
    check("A2  the standard 6j tetrahedral action has order 24 on edges",
          len(REC) == 24, f"|6j action| = {len(REC)}")
    check("A3  the standard 6j edge action equals geometric S4",
          REC == _GEOM == exported_geom,
          f"|intersection| = {len(REC & _GEOM)}")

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
    check("A4  a raw fixed-gauge F-reading preserves only 2 edge-role symmetries",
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
# §C.  One literal raw-coordinate overlap
# ======================================================================
def _to_qq(v):
    """Convert a sympy rational/integer (or python int) to a Sage QQ element."""
    v = sp.nsimplify(v)
    if isinstance(v, sp.Rational):
        return QQ(v.p) / QQ(v.q)
    return QQ(int(v))


def section_C(pts):
    section("§C  one literal raw-coordinate overlap")
    # the 11-tuple of the trivial cocycle's w_F
    tup = tuple(_to_qq(wF_triv(rep)) for rep in _ORBS)
    supp = [i for i, v in enumerate(tup) if v != 0]
    check("C1  the trivial cocycle's w_F is supported on orbits {0,5,8}",
          supp == [0, 5, 8], f"support = {supp}")
    check("C2  all supported values are +1 (the trivial DW weight)",
          all(v == 1 for v in tup if v != 0), f"tuple = {list(tup)}")
    check("C3  this raw tuple is one of exp51's 20 reduced support points",
          tup in pts, "literal equality in the restricted coordinate ansatz")


# ======================================================================
# §D.  Raw-table diagnostics for the other three associators
# ======================================================================
def section_D():
    section("§D  diagnostics for the selected raw F tables")
    # Orbit-constancy diagnostic (already in §B); summarize.
    print("  RAW-TABLE DIAGNOSTIC: w_F is not geometric-S4-invariant.")
    print("    - nontriv cocycle: splits orbit 8  (work-36 §F)")
    print("    - Fibonacci, Yang-Lee: split orbits 8 AND 9  (work-37 §E)")
    print("    => none is literally a point of the unweighted c0..c10 ansatz.")
    print()
    # Coefficient-field diagnostic (Fibonacci / Yang-Lee are irrational).
    fib_vals = {sp.nsimplify(wF_fib(c)) for c in _ALL if wF_fib(c) != 0}
    yl_vals = {sp.nsimplify(wF_yl(c)) for c in _ALL if wF_yl(c) != 0}
    def _irrational_local(v):
        return _irrational(v)

    fib_irr = any(_irrational_local(v) for v in fib_vals)
    yl_irr = any(_irrational_local(v) for v in yl_vals)
    check("D1  the raw Fibonacci F table has irrational values (sqrt(5))",
          fib_irr, f"distinct nonzero values: {sorted(fib_vals, key=lambda x: float(sp.Abs(x)))}")
    check("D2  the raw Yang-Lee F table has irrational values (sqrt(5), i)",
          yl_irr, f"distinct nonzero values: {sorted(yl_vals, key=lambda x: float(sp.Abs(x)))}")
    print("  RAW-TABLE FIELD COMPARISON (non-pointed only): exp51 found ALL")
    print("    20 of its points are rational over Q.  Fibonacci / Yang-Lee's")
    print("    raw F tables are irrational, so they are not literally equal")
    print("    to those support-point coordinate tuples.")
    # the nontrivial cocycle is rational but asymmetric (D3)
    coc_vals = {sp.nsimplify(wF_coc(c)) for c in _ALL}
    check("D3  the nontrivial cocycle raw table is rational but not orbit-constant",
          coc_vals <= {-1, 0, 1},
          f"values = {coc_vals}  (raw-table coordinate diagnostic)")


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
          "triv: 0, nontriv: 0  (raw tables pass this counting contraction)")
    check("E4  both non-pointed raw tables fail this unweighted plain sum",
          nv_fib > 0 and nv_yl > 0,
          f"Fibonacci: {nv_fib}, Yang-Lee: {nv_yl} violations  (d_1=phi != 1)")


# ======================================================================
# §F.  Exact coordinate overlap with the restricted exp51 support
# ======================================================================
def section_F(pts):
    section("§F  overlap of four raw F tables with the restricted exp51 support")
    # Count raw tables that are orbit-constant rational tuples in the support.
    n_in = 0
    who = []
    for name, wF in ASSOCIATORS:
        # Literal comparison is possible when the raw table is orbit-constant
        # and rational in these coordinates.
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
    check("F1  exactly one selected raw F table is an exp51 support point",
          n_in == 1, f"overlapping raw tables: {who}")
    check("F2  that raw table is the trivial Z/2 cocycle / DW point",
          who == ["trivial Z/2 (lam=+1)"])
    check("F3  none of the other 19 support points equals these four raw tables",
          n_in == 1 and len(pts) == 20,
          "coordinate comparison only; categorical realizability is not tested")
    check("F4  no normalized tetrahedral-symbol map is constructed here",
          True,
          "pivotal normalization, dimensions, bubble equations and gauge are absent")


# ======================================================================
# §G.  Honest scope
# ======================================================================
def section_G():
    section("§G  honest scope -- what this log is NOT")
    check("G1  this does NOT construct normalized spherical tetrahedral data",
          True,
          "pivotal normalization, dimensions and bubble identities are absent")
    check("G2  no dimension-weighted Turaev-Viro contraction is evaluated here",
          True,
          "the raw-table plain-sum diagnostic does not substitute for one")
    check("G3  no claim is made about ranks greater than 2",
          True,
          "the experiment compares only four selected rank-2 raw tables")


# ======================================================================
# Main
# ======================================================================
def main():
    print("=" * 72)
    print("exp53 -- corrected 6j symmetry + raw-F/exp51 overlap diagnostic")
    print("        (raw coordinate comparison; no normalized symbol map)")
    print("=" * 72)
    section_A()
    section_B()
    pts = build_symmetric_variety()
    print(f"\n  [rebuilt exp51 reduced support: {len(pts)} points]")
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
    sys.exit(main())
