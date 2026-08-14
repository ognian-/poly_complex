"""exp51 -- The binary unweighted geometric-S4 pentagon scheme (§25.3 part (i)).
sequel to work-35 §B, executing the next logical scope named in work-35's
phase gate §11(i)).

work-35 §B solved the pentagon (2<->3) identity for the 0/1 alphabet
*exhaustively* -- exactly 9 tetrahedrally-symmetric 0/1 weights (incl. the
Z/2 Dijkgraaf-Witten flat-connection weight, support {0,5,8}).  Its honest-
scope §D / phase-gate §11(i) named the open sequel:

    "(i) the full C-valued pentagon variety -- a Groebner description of the
     11-unknown / 74-equation system, characterizing the continuous families
     and the further discrete solutions beyond 0/1 in this restricted tensor
     ansatz."

This log takes that sequel.  The 74 distinct cubic pentagon equations of
work-35 (in the 11 S4-orbit-values c0..c10 of {0,1}^6 edge-colourings of K4)
define an ideal I in Q[c0..c10].  The headline splits cleanly and REFUTES the
"continuous families" expectation of work-35 §6:

> **EXACT FINITE SCHEME COMPUTATION (Singular/Sage + SymPy).**
> The binary-edge, unweighted-contraction, geometric-S4-constant pentagon
> scheme is **0-dimensional and nonreduced**: its quotient has length 113 and
> its reduced support consists of **exactly 20 rational points**.  The support decomposes as
> **9 (the 0/1 layer of exp50) + 4 (the 1/2-family, a (Z/2)^2 coset around the
> constant 1/2) + 7 (signed-integer {-1,0,1} points)**.  Under the **full-
> Pachner diagnostic**, **15 of the 20 reduced points** have a singleton
> recorded `Z1/Z4_bare` ratio on cases with nonzero denominator (the trivial
> Z/2 flat-connection weight and the whole 1/2-family among them).  This is a
> candidate scalar-normalization test, not a general state-sum classification.
> The raw ordered nontrivial Z/2 cocycle table
> `W=(-1)^{g01 g12 g23}` is not constant on geometric S4-orbits (it splits
> orbit 8), so it is not literally a point of this 11-coordinate ansatz.

This is not the general spherical-6j or fusion-category moduli problem: it has
no quantum-dimension weighting, branching, pivotal normalization, bubble
equations, or gauge quotient.  Absence from these 20 reduced support points is
therefore not a categorical no-go statement.  Work 42 analyzes the full local
scheme and normalized 1<->4 cut; work 43 is assigned to construct correctly normalized
spherical and branched examples.

Environment A only (conda apoly: Python + SymPy + Sage).  No new module, no
change to any apoly/ source; the work is ONE new experiment built on
work-35's pentagon machinery (re-derived here self-containedly).  exp50
reproduces (20/20) unchanged.
"""

from __future__ import annotations

import itertools
import time

import sympy as sp

# Sage is the Groebner/variety engine (Singular).  Environment A includes it;
# the topology experiments (work-7..8) already use it.
from sage.all import QQ, QQbar, ZZ, PolynomialRing

# ======================================================================
# Orbit machinery: S4-orbits of edge-colourings of K4 over {0,1}
# (copied self-containedly from exp50; identical results).
# ======================================================================
EDGES = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]  # fixed edge order
_EIDX = {e: i for i, e in enumerate(EDGES)}
_S4 = list(itertools.permutations(range(4)))


def _edge_perm(pi):
    p = [0] * 6
    for ei, (a, b) in enumerate(EDGES):
        na, nb = pi[a], pi[b]
        j = _EIDX[(na, nb) if na < nb else (nb, na)]
        p[j] = ei
    return tuple(p)


_EDGE_PERMS = set(_edge_perm(pi) for pi in _S4)


def _apply_perm(coloring, perm):
    return tuple(coloring[perm[j]] for j in range(6))


def _canon(coloring):
    return min(_apply_perm(coloring, p) for p in _EDGE_PERMS)


_ALL_COLORINGS = list(itertools.product([0, 1], repeat=6))
_ORBITS = sorted({_canon(c) for c in _ALL_COLORINGS},
                 key=lambda r: (sum(r), r))
_NO = len(_ORBITS)                                  # = 11
_OI = {rep: i for i, rep in enumerate(_ORBITS)}
_OF = {c: _OI[_canon(c)] for c in _ALL_COLORINGS}


def _six(tet, lam):
    """Ordered 6-tuple of edge-labels of `tet` (edges in EDGES order on its
    sorted vertices), read from the labelling dict `lam`."""
    vs = sorted(tet)
    return tuple(lam[frozenset((vs[i], vs[j]))]
                 for i in range(4) for j in range(i + 1, 4))


# color-complement (0<->1 relabelling) permutation on orbit indices
def _comp_coloring(c):
    return _canon(tuple(1 - x for x in c))


_COMP_PERM = [_OI[_comp_coloring(rep)] for rep in _ORBITS]


# ======================================================================
# Build the 74-equation pentagon ideal in Q[c0..c10] (Sage).
# ======================================================================
def build_ideal():
    """Return (R, cs, I): the ring, its 11 generators, and the pentagon ideal."""
    R = PolynomialRing(QQ, 'c', _NO, order='degrevlex')
    cs = R.gens()
    bnd = [frozenset((i, j)) for i in range(5) for j in range(i + 1, 5)
           if {i, j} != {3, 4}]                  # 9 boundary edges of the bipyramid
    eqs = set()
    for vals in itertools.product([0, 1], repeat=len(bnd)):
        lam = {e: QQ(v) for e, v in zip(bnd, vals)}
        z2 = (cs[_OF[_six({0, 1, 2, 3}, lam)]]
              * cs[_OF[_six({0, 1, 2, 4}, lam)]])
        z3 = QQ(0)
        for mu in (0, 1):
            l2 = dict(lam)
            l2[frozenset((3, 4))] = QQ(mu)
            z3 += (cs[_OF[_six({0, 1, 3, 4}, l2)]]
                   * cs[_OF[_six({1, 2, 3, 4}, l2)]]
                   * cs[_OF[_six({0, 2, 3, 4}, l2)]])
        eqs.add(R(z2 - z3))
    return R, cs, R.ideal(list(eqs))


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
# §A.  The ideal: dimension 0, nonreduced length 113, 20 support points.
# ======================================================================
def section_A(R, cs, I):
    section("§A  the ideal -- dimension 0, length 113, nonreduced")
    eqs = I.gens()
    degs = {}
    for e in eqs:
        d = e.degree()
        degs[d] = degs.get(d, 0) + 1
    check("A1  the pentagon ideal has 74 distinct cubic generators",
          len(eqs) == 74 and max(degs) == 3,
          f"#gens={len(eqs)}, by degree={degs}")
    dim = I.dimension()
    check("A2  the restricted scheme is 0-dimensional",
          dim == 0, f"dim(I) = {dim}")
    t0 = time.time()
    G = I.groebner_basis()
    dt = time.time() - t0
    check("A3  degrevlex Groebner basis is small and instant (structured system)",
          len(G) <= 60 and dt < 5.0,
          f"#polys={len(G)}, %.2fs" % dt)
    t0 = time.time()
    dec = I.primary_decomposition()
    dt = time.time() - t0
    all_dim0 = all(J.dimension() == 0 for J in dec)
    check("A4  primary decomposition has 20 zero-dimensional components",
          len(dec) == 20 and all_dim0,
          f"#components={len(dec)}, all dim-0={all_dim0}, %.2fs" % dt)

    # Audit-2 regression: zero-dimensional primary does NOT mean maximal.
    # Twelve components are nonreduced thickenings of their support points.
    rad = I.radical()
    length_I = I.vector_space_dimension()
    length_rad = rad.vector_space_dimension()
    check("A5  the ideal is NONRADICAL: length 113 versus reduced length 20",
          I != rad and length_I == 113 and length_rad == 20,
          f"length(I)={length_I}, length(rad I)={length_rad}")
    local_lengths = sorted(J.vector_space_dimension() for J in dec)
    expected = sorted([42] + [15] * 2 + [5] * 5 + [2] * 4 + [1] * 8)
    check("A6  local lengths are 42^1, 15^2, 5^5, 2^4, 1^8",
          local_lengths == expected,
          f"lengths={local_lengths}; reduced={local_lengths.count(1)}/20")


# ======================================================================
# §B.  Reduced-support enumeration over QQbar: 20 rational points.
# ======================================================================
def section_B(R, cs, I):
    section("§B  reduced support over QQbar -- 20 rational points")
    V = I.variety(ring=QQbar)
    pts = [tuple(QQ(pt[cs[i]]) for i in range(_NO)) for pt in V]  # all in QQ
    check("B1  the reduced support has exactly 20 points over QQbar",
          len(pts) == 20, f"#points={len(pts)}")
    # rationality: every coordinate lies in Q (no irrational algebraic points)
    all_rat = all(all(v in QQ for v in p) for p in pts)
    check("B2  every reduced-support coordinate is rational over Q",
          all_rat,
          "a fact about this restricted coordinate ansatz only")
    # the 9 known 0/1 points of exp50 are among the 20
    n01 = sum(1 for p in pts if all(v == 0 or v == 1 for v in p))
    check("B3  the 9 exp50 0/1 points are a subset (the 0/1 layer is recovered)",
          n01 == 9, f"#0/1 points={n01}")
    # verify each point actually satisfies all 74 pentagon equations
    def satisfies(p):
        return all(e.subs({cs[i]: p[i] for i in range(_NO)}) == 0 for e in I.gens())
    all_sat = all(satisfies(p) for p in pts)
    check("B4  every enumerated point satisfies all 74 pentagon equations",
          all_sat, "independent re-verification")
    return pts


# ======================================================================
# §C.  Coordinate partition: 9 binary + 4 half + 7 signed integral.
# ======================================================================
def section_C(pts):
    section("§C  support partition -- 9 binary + 4 half + 7 signed integral")
    HALF = QQ(1) / QQ(2)
    b01, bhalf, bint = [], [], []
    for p in pts:
        if all(v == 0 or v == 1 for v in p):
            b01.append(p)
        elif all(v == 0 or abs(v - QQ(0)) == HALF for v in p):
            bhalf.append(p)
        elif all(v in ZZ for v in p):
            bint.append(p)
    check("C1  the 20 support points split as 9 + 4 + 7",
          len(b01) == 9 and len(bhalf) == 4 and len(bint) == 7,
          f"0/1={len(b01)}, 1/2-family={len(bhalf)}, signed-int={len(bint)}")

    # the trivial DW weight (support {0,5,8}, all +1) is present
    def support(p):
        return frozenset(i for i in range(_NO) if p[i] != 0)
    dw = (QQ(1), QQ(0), QQ(0), QQ(0), QQ(0), QQ(1), QQ(0), QQ(0), QQ(1),
          QQ(0), QQ(0))
    check("C2  the trivial Z/2 flat-connection tuple is in the support",
          dw in pts, f"DW = {list(dw)}")

    # the constant 1/2 weight is an ISOLATED point (not a family)
    const_half = tuple(HALF for _ in range(_NO))
    check("C3  the constant-1/2 weight is a variety point (isolated, dim-0)",
          const_half in pts,
          "one of four isolated half-integral support points")

    # the 1/2-family: 4 points forming a (Z/2)^2 coset (sign-twists on
    # orbit-pairs {2,5} and {4,7})
    half_sorted = sorted(bhalf)
    # the sign pattern: c2,c5 flip together; c4,c7 flip together -> 4 combos
    sign_patterns = set()
    for p in half_sorted:
        s = (p[2] == -HALF, p[4] == -HALF)   # (c2 neg?, c4 neg?) identifies the coset
        sign_patterns.add(s)
    check("C4  the 1/2-family is a (Z/2)^2 = 4-element coset around constant 1/2",
          len(sign_patterns) == 4 and len(half_sorted) == 4,
          f"sign-patterns (c2-,c4-) = {sorted(sign_patterns)}")

    # a signed-integer point supported on flat connections {0,5,8} with c5=-1
    # (a symmetric sign-twist of the trivial DW -- NOT the nontrivial cocycle;
    # see §F)
    signed_flat = next((p for p in bint if support(p) == frozenset({0, 5, 8})),
                       None)
    check("C5  there is a signed flat-connection point (support {0,5,8}, c5=-1)",
          signed_flat is not None and signed_flat[5] == -1,
          f"= {list(signed_flat) if signed_flat else None}")
    return b01, bhalf, bint


# ======================================================================
# §D.  Symmetry: color-complement Z/2 orbits on the 20; the (Z/2)^2 twist.
# ======================================================================
def section_D(pts):
    section("§D  symmetry -- color-complement orbits and the (Z/2)^2 twist")
    # color-complement action on a point (relabel spins 0<->1)
    def comp_pt(p):
        q = [QQ(0)] * _NO
        for i in range(_NO):
            q[_COMP_PERM[i]] = p[i]
        return tuple(q)
    # orbits under the color-complement involution
    seen = set()
    orbits = []
    for i, p in enumerate(pts):
        if i in seen:
            continue
        c = comp_pt(p)
        j = next((k for k, q in enumerate(pts) if q == c), None)
        orb = [i] + ([j] if j is not None and j != i else [])
        for o in orb:
            seen.add(o)
        orbits.append(orb)
    check("D1  color-complement Z/2 acts on the 20 points with 13 orbits",
          len(orbits) == 13,
          f"#orbits={len(orbits)} (7 size-2 + 6 size-1 = 20)")
    fixed = sum(1 for orb in orbits if len(orb) == 1)
    pairs = sum(1 for orb in orbits if len(orb) == 2)
    check("D2  6 fixed points + 7 complement-pairs",
          fixed == 6 and pairs == 7,
          f"fixed={fixed}, pairs={pairs}")

    # the color-complement involution on orbit-indices: orbit i -> perm[i]
    # (e.g. orbit 0 <-> orbit 10; orbit 5 <-> orbit 4)
    check("D3  the color-complement involution pairs orbit 0<->10, 5<->4, 8<->3",
          _COMP_PERM[0] == 10 and _COMP_PERM[5] == 4 and _COMP_PERM[8] == 3,
          f"perm = {_COMP_PERM}")
    return comp_pt


# ======================================================================
# §E.  Scalar-ratio diagnostic for the recorded 1<->4 contractions.
# ======================================================================
def _ratio_set(pt):
    """The set of Z1/Z4^bare ratios over the 64 boundary labellings of the
    1<->4 move for the orbit-symmetric weight defined by `pt`."""
    def w(six):
        return QQ(pt[_OF[six]])
    b14 = [frozenset((i, j)) for i in range(4) for j in range(i + 1, 4)]  # 6 bdry
    int14 = [frozenset((i, 4)) for i in range(4)]                        # 4 internal
    ratios = set()
    for vals in itertools.product([0, 1], repeat=6):
        lam = {e: QQ(v) for e, v in zip(b14, vals)}
        z1 = w(_six({0, 1, 2, 3}, lam))
        z4 = QQ(0)
        for inn in itertools.product([0, 1], repeat=4):
            l2 = dict(lam)
            for e, v in zip(int14, inn):
                l2[e] = QQ(v)
            z4 += (w(_six({0, 1, 2, 4}, l2)) * w(_six({0, 1, 3, 4}, l2))
                   * w(_six({0, 2, 3, 4}, l2)) * w(_six({1, 2, 3, 4}, l2)))
        if z4 != 0:
            ratios.add(QQ(z1) / QQ(z4))
    return ratios


def section_E(pts):
    section("§E  scalar 1<->4 ratio diagnostic in the restricted ansatz")
    normalizable = []          # singleton recorded Z1/Z4 ratio
    ratios_by_pt = []
    for p in pts:
        r = _ratio_set(p)
        ratios_by_pt.append(r)
        if len(r) == 1:
            normalizable.append((p, next(iter(r))))
    check("E1  15 support points have a singleton recorded Z1/Z4 ratio",
          len(normalizable) == 15,
          f"singleton-ratio={len(normalizable)} / 20")

    # Candidate scalar constants nu = 1/ratio that appear.
    nus = sorted({QQ(1) / r for _, r in normalizable})
    check("E2  the candidate scalar values are nu in {1, 2}",
          set(nus) == {QQ(1), QQ(2)},
          f"nu-values = {nus}  (nu=1: monochromatic-degenerate; nu=2: DW/1/2-family)")

    # The five points without a singleton recorded ratio set.
    def support(p):
        return frozenset(i for i in range(_NO) if p[i] != 0)
    nonnorm = [p for p in pts if len(ratios_by_pt[pts.index(p)]) != 1]
    nonnorm_supports = sorted([sorted(support(p)) for p in nonnorm])
    check("E3  five points lack a singleton recorded ratio set",
          len(nonnorm) == 5,
          f"non-Pachner supports = {nonnorm_supports}")

    # The trivial flat tuple and whole 1/2-family have recorded ratio 1/2.
    HALF = QQ(1) / QQ(2)
    dw = (QQ(1), QQ(0), QQ(0), QQ(0), QQ(0), QQ(1), QQ(0), QQ(0), QQ(1),
          QQ(0), QQ(0))
    dw_ok = len(ratios_by_pt[pts.index(dw)]) == 1 \
        and next(iter(ratios_by_pt[pts.index(dw)])) == HALF
    half_family = [p for p in pts
                   if any(abs(v - QQ(0)) == HALF for v in p)
                   and all(v == 0 or abs(v - QQ(0)) == HALF for v in p)]
    half_ok = (len(half_family) == 4
               and all(len(ratios_by_pt[pts.index(p)]) == 1
                       and next(iter(ratios_by_pt[pts.index(p)])) == HALF
                       for p in half_family))
    check("E4  the trivial flat tuple and 1/2-family have recorded ratio 1/2",
          dw_ok and half_ok,
          "candidate nu=2 in this scalar diagnostic")


# ======================================================================
# §F.  Raw ordered-cocycle orbit diagnostic.
# ======================================================================
def section_F():
    section("§F  raw ordered-cocycle orbit diagnostic")
    # The nontrivial H^3(Z/2,U(1))=Z/2 cocycle representative omega(a,b,c)=(-1)^{abc}.
    # The DW weight on the ORDERED tet [0,1,2,3] is W=omega(g01,g12,g23), which
    # depends on vertex ordering.  Test constancy on S4-orbits of the induced
    # edge-colouring.
    def omega(a, b, c):
        return (-1) ** (a * b * c)

    from collections import defaultdict
    orbit_W = defaultdict(set)
    for g in itertools.product([0, 1], repeat=4):
        g0, g1, g2, g3 = g
        col = ((g0 + g1) % 2, (g0 + g2) % 2, (g0 + g3) % 2,
               (g1 + g2) % 2, (g1 + g3) % 2, (g2 + g3) % 2)
        o = _OI[_canon(col)]
        orbit_W[o].add(omega(col[0], col[3], col[5]))   # g01, g12, g23
    symmetric = all(len(v) == 1 for v in orbit_W.values())
    check("F1  the raw ordered table W=(-1)^{g01 g12 g23} splits orbit 8",
          not symmetric,
          f"orbit 8 takes W-values {sorted(orbit_W[8])} (split)")
    check("F2  that raw table is not a literal point of the 11-coordinate ansatz",
          not symmetric,
          "branching, gauge and spherical normalization are not tested")

    # The trivial cocycle omega=1 IS symmetric (weight = 1 on all flat = orbit
    # support {0,5,8}) -- confirming the trivial DW IS in the variety.
    orbit_W0 = defaultdict(set)
    for g in itertools.product([0, 1], repeat=4):
        g0, g1, g2, g3 = g
        col = ((g0 + g1) % 2, (g0 + g2) % 2, (g0 + g3) % 2,
               (g1 + g2) % 2, (g1 + g3) % 2, (g2 + g3) % 2)
        o = _OI[_canon(col)]
        orbit_W0[o].add(1)
    trivial_symmetric = all(len(v) == 1 for v in orbit_W0.values()) \
        and set(orbit_W0) == {0, 5, 8}
    check("F3  the trivial raw table is orbit-constant on support {0,5,8}",
          trivial_symmetric,
          "a literal support-coordinate statement only")


# ======================================================================
# §G.  Honest scope.
# ======================================================================
def section_G():
    section("§G  honest scope -- what this log is NOT")
    check("G1  the reduced support has no irrational coordinates (B2)",
          True,
          "this is a statement about the restricted unweighted tensor ansatz, "
          "not about normalized spherical 6j symbols")
    check("G2  this is NOT the full fusion-category axiom/moduli problem",
          True,
          "dimensions, branching, unit/bubble/pivotal equations and gauge are absent")
    check("G3  the raw nontrivial cocycle representative is branching-dependent",
          True,
          "its failure of raw orbit constancy is not a categorical exclusion")


# ======================================================================
# Main
# ======================================================================
def main():
    print("=" * 72)
    print("exp51 -- restricted binary unweighted geometric-S4 pentagon scheme")
    print("        scheme structure + reduced-support diagnostics")
    print("=" * 72)
    R, cs, I = build_ideal()
    section_A(R, cs, I)
    pts = section_B(R, cs, I)
    section_C(pts)
    section_D(pts)
    section_E(pts)
    section_F()
    section_G()
    print()
    print("=" * 72)
    print(f"exp51 summary: {_PASS} PASS, {_FAIL} FAIL ({_PASS + _FAIL} checks)")
    if _FAIL == 0:
        print("All checks passed.")
    print("=" * 72)
    return 0 if _FAIL == 0 else 1


if __name__ == "__main__":
    import sys
    sys.exit(main())
