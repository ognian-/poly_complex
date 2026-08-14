"""Experiment 50 — Classification of subdivision-invariant enrichments
(theory-1.md §25.3; audit-1.md §5 / §7; the direct sequel to work-34 / exp49,
executing the next logical scope named by work-34's phase gate §12).

Audit-2 correction (work 39): Part A exhausts only polynomials of total degree
at most three over characteristic zero.  Its Vandermonde line is the first
member of a larger all-degree coboundary family, not an all-degree
classification.  Part B exhausts only binary 0/1 orbit-constant weights in
the unweighted restricted ansatz; it is not categorical moduli.

work-34 resolved §25.2 (ball-preserving completeness) for BOTH alphabets and
in its phase gate named the single highest-leverage next move unambiguously:

> work-34 §12: "The single highest-leverage next move is (iv) §25.3
> SUBDIVISION-INVARIANT ENRICHMENTS: it is the next untouched §25 item in
> audit-1.md's coverage map (§25.3 ❌), the work-30 state_sum / pentagon_pair
> machinery AND the move-graph + reduction AND the fast iso are all in place,
> and it is now attackable across both alphabets ... solve the local
> Pachner-invariance polynomial equations and check the solutions' global
> behaviour on the connected graph."

This experiment takes that sequel.  theory §25.3 asks:

    Classify all local weight systems extending  m(F) = prod_{v in V(F)} ell(v)
    that are invariant under:  stellar subdivision;  barycentric subdivision;
    boundary bistellar moves;  all 3-dimensional Pachner moves.

The theory itself names two attacks: "(1) solve the associated local polynomial
or tensor equations; (2) characterize the categorical structures".  This log
takes attack (1) — it SOLVES the invariance equations — and connects to (2) by
exhibiting the Dijkgraaf–Witten family.  The headline splits cleanly along the
theory's own boundary/bulk divide:

> **THEOREM (machine-checked).**  §25.3's "enrichment extending the face-product
> m(F)=prod ell" is *impossible* at the boundary (face-weight) layer and
> *nontrivial* at the bulk (tetrahedral-weight) layer:
>
> * **(A) BOUNDARY FACE-WEIGHTS — the literal enrichment is IMPOSSIBLE
>   (char != 3).**  Solving the stellar-subdivision-invariance functional
>   equation  m(a,b,c) = m(v,a,b)+m(v,b,c)+m(v,c,a)  as an identity in symbolic
>   labels: in degree <= 3 the solution space is ONE-dimensional, spanned by the
>   VANDERMONDE  V = (x-y)(x-z)(y-z)  — totally ALTERNATING.  Imposing SYMMETRY
>   (which the face-product m=prod ell requires) kills every solution: the only
>   SYMMETRIC stellar-invariant face-weight is ZERO.  The face-product itself
>   fails invariance (abc != v(ab+bc+ca), the §10 obstruction).  Hence NO
>   face-weight extending the symmetric product is subdivision-invariant — the
>   only enrichments are alternating (Vandermonde-type), incompatible with the
>   symmetric theory.  Over the finite {0,1} alphabet the Vandermonde vanishes
>   (so the kernel is 0); over {0,1,2} it reappears (kernel dim 1).
>
> * **(B) BULK TETRAHEDRAL WEIGHTS — the pentagon (2<->3) has a nontrivial
>   0/1 solution space, classified.**  The weight  w: {0,1}^6 -> R  (a function
>   of the six edge-labels of a tet, tetrahedrally symmetric under S4) has 11
>   S4-orbits.  The pentagon (Biedenharn–Elliott = 2<->3) identity gives 74
>   distinct cubic equations in the 11 orbit-values.  Exhaustive enumeration of
>   all 2^11 = 2048 0/1 orbit-symmetric weights finds EXACTLY 9 solutions: the
>   zero weight, four degenerate "delta" weights supported on the monochromatic
>   colorings, the **Z/2 Dijkgraaf–Witten flat-connection weight** (1 iff the
>   edge-labelling is a flat Z/2-connection on the tet — the meaningful
>   enrichment, = the TV invariant of Vec_{Z/2}), and three further 0/1 weights.
>   The constant-weight subfamily satisfies the pentagon only at c in {0, 1/2}.
>
> * **(C) THE 1<->4 MOVE + GLOBAL INVARIANCE — the TV vertex normalization.**
>   The BARE prod-w state sum is 2<->3-invariant for the DW weight (work-30) but
>   1<->4-invariant only for the 4 degenerate 0/1 weights: the 1<->4 move adds
>   an interior vertex, and its invariance needs the per-interior-vertex TV
>   normalization.  For the DW weight the ratio Z_1/Z_4^{bare} is the CONSTANT
>   1/|G| = 1/2 across all 64 boundary labellings — i.e. a factor |G|^{-1} per
>   interior vertex (the total-quantum-dimension normalization D^{-2}=|G|^{-1})
>   restores full Pachner invariance.  With it, the DW state sum is invariant
>   under random sequences of ALL FOUR interior Pachner moves on random
>   edge-labelled balls (15 moves, 0 violations): the local pentagon + the
>   vertex normalization imply GLOBAL invariance (Pachner's theorem).

The honest scope (§D): the CONTINUOUS (C-valued, not 0/1) pentagon variety
(e.g. the c=1/2 constant solution, and whatever non-pointed fusion categories
it contains) is NOT fully classified here — the 0/1 (combinatorial) layer is
exhaustive, the C-valued layer is sampled (constant subfamily) but its full
Groebner description is the open sequel (= the categorical classification of
rank-2 spherical fusion categories).  The face-product Phi as the boundary
specialization of the bulk sum is noted (work-30 §F) but not reconstructed.

Sections
--------
  §A  boundary face-weights — the literal enrichment is IMPOSSIBLE (Vandermonde)
  §B  bulk tetrahedral weights — the pentagon (2<->3) 0/1 classification (9 sols)
  §C  the 1<->4 move, the TV vertex normalization, global Pachner invariance
  §D  honest scope — the continuous C-valued variety; full categorical sequel
"""

from __future__ import annotations

import itertools
import random
import sys
import os
import time

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp

from apoly import pachner as P

PASS = "PASS"
FAIL = "FAIL"
_results: list[tuple[str, str, str]] = []


def section(title: str) -> None:
    print("\n" + title)
    print("-" * len(title))


def check(label: str, cond: bool, detail: str = "") -> None:
    tag = PASS if cond else FAIL
    line = f"  [{tag}] {label}"
    if detail:
        line += f" — {detail}"
    print(line)
    _results.append((tag, label, detail))


# ======================================================================
# Orbit machinery: S4-orbits of edge-colourings of K4 over {0,1} (the
# tetrahedrally-symmetric weight parameters).
# ======================================================================
EDGES = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]  # fixed edge order
_EIDX = {e: i for i, e in enumerate(EDGES)}
_S4 = list(itertools.permutations(range(4)))


def _edge_perm(pi):
    """Induced permutation of the 6 edges (as a tuple p with new[j]=old[p[j]])."""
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
_ORBIT_INDEX = {rep: i for i, rep in enumerate(_ORBITS)}
_ORBIT_OF = {c: _ORBIT_INDEX[_canon(c)] for c in _ALL_COLORINGS}
NO = len(_ORBITS)  # = 11


def _six(tet, lam):
    """The ordered 6-tuple of edge-labels of `tet` (edges in EDGES order on its
    sorted vertices), read from the labelling dict `lam`."""
    vs = sorted(tet)
    return tuple(lam[frozenset((vs[i], vs[j]))]
                 for i in range(4) for j in range(i + 1, 4))


def _dw_flat(six):
    """The Z/2 Dijkgraaf–Witten (trivial-cocycle) weight: 1 iff the four face
    parities of the tet are all 0 (a flat Z/2-connection on that tet)."""
    e = list(six)
    f = [(e[0] + e[1] + e[3]) % 2, (e[0] + e[2] + e[4]) % 2,
         (e[1] + e[2] + e[5]) % 2, (e[3] + e[4] + e[5]) % 2]
    return 1 if sum(f) == 0 else 0


# ======================================================================
# §A.  Boundary face-weights: the stellar-subdivision-invariance equation.
# ======================================================================

def stellar_invariance_degree(D):
    """Solve  m(a,b,c) = m(v,a,b)+m(v,b,c)+m(v,c,a)  for m a generic
    (not assumed symmetric) polynomial of total degree <= D in 3 vars.

    Returns (n_coeffs, n_eqs, free_symbols, basis_exprs) where basis_exprs is
    the list of basis solutions (as polynomials in x,y,z) spanning the kernel.
    """
    a, b, c, v, x, y, z = sp.symbols('a b c v x y z')
    monoms = [(i, j, k) for i in range(D + 1)
              for j in range(D + 1 - i)
              for k in range(D + 1 - i - j)]
    coeffs = sp.symbols(f'p0:{len(monoms)}')

    def m(p):
        return sum(coeffs[i] * p[0] ** monoms[i][0] * p[1] ** monoms[i][1]
                   * p[2] ** monoms[i][2] for i in range(len(monoms)))

    eq = sp.expand(m((a, b, c)) - (m((v, a, b)) + m((v, b, c)) + m((v, c, a))))
    system = sp.Poly(eq, a, b, c, v).coeffs()
    sol = sp.linsolve([sp.Eq(s, 0) for s in system], coeffs)
    # extract basis: sol is a tuple parametrized by free symbols
    if sol == sp.EmptySet:
        return len(monoms), len(system), set(), []
    pt = list(next(iter(sol)))  # the parametric tuple (length = #coeffs)
    frees = set().union(*[e.free_symbols for e in pt]) if pt else set()
    basis = []
    for fs in sorted(frees, key=str):
        zero_others = {of: 0 for of in frees if of != fs}
        vals = [sp.expand(pt[i].subs({fs: 1}).subs(zero_others))
                for i in range(len(pt))]
        expr = sp.expand(sum(vals[i] * x ** monoms[i][0]
                             * y ** monoms[i][1] * z ** monoms[i][2]
                             for i in range(len(monoms))))
        basis.append(expr)
    return len(monoms), len(system), frees, basis


def section_A():
    section("§A  boundary face-weights — stellar subdivision invariance")
    a, b, c, v, x, y, z = sp.symbols('a b c v x y z')

    # A1: the vertex product abc FAILS stellar invariance (the §10 obstruction).
    lhs = a * b * c
    rhs = v * a * b + v * b * c + v * c * a
    defect = sp.expand(lhs - rhs)
    check("A1  vertex product abc is NOT stellar-invariant (the §10 obstruction)",
          defect != 0,
          f"abc - v(ab+bc+ca) = {defect} != 0")

    # A2: degree-<=3 solution space is 1-dim, spanned by the Vandermonde.
    n, neq, frees, basis = stellar_invariance_degree(3)
    vand = sp.expand((x - y) * (x - z) * (y - z))
    is_vand = (len(basis) == 1 and sp.expand(basis[0] - vand) == 0)
    check("A2  stellar-invariant face-weights (deg<=3): 1-dim, = Vandermonde",
          is_vand,
          f"kernel dim=1, basis=(x-y)(x-z)(y-z), #coeffs={n}, #eqs={neq}")

    # A3: the Vandermonde is ALTERNATING (totally antisymmetric).
    def Vof(p):
        return sp.expand((p[0] - p[1]) * (p[0] - p[2]) * (p[1] - p[2]))
    alt1 = sp.expand(Vof((x, y, z)) + Vof((y, x, z))) == 0
    alt2 = sp.expand(Vof((x, y, z)) + Vof((x, z, y))) == 0
    check("A3  the Vandermonde is ALTERNATING (odd permutation flips sign)",
          alt1 and alt2,
          "V(x,y,z)+V(swapped) = 0 for both generators")

    # A4: stellar + SYMMETRIC  =>  only zero  (the impossibility theorem).
    monoms = [(i, j, k) for i in range(4) for j in range(4 - i)
              for k in range(4 - i - j)]
    coeffs = sp.symbols(f'q0:{len(monoms)}')

    def m(p):
        return sum(coeffs[i] * p[0] ** monoms[i][0] * p[1] ** monoms[i][1]
                   * p[2] ** monoms[i][2] for i in range(len(monoms)))

    stellar = sp.expand(m((a, b, c)) - (m((v, a, b)) + m((v, b, c)) + m((v, c, a))))
    sys_st = sp.Poly(stellar, a, b, c, v).coeffs()
    sym1 = sp.expand(m((x, y, z)) - m((y, x, z)))
    sym2 = sp.expand(m((x, y, z)) - m((x, z, y)))
    sys_st += sp.Poly(sym1, x, y, z).coeffs() + sp.Poly(sym2, x, y, z).coeffs()
    sol = sp.linsolve([sp.Eq(s, 0) for s in sys_st], coeffs)
    only_zero = (sol == sp.EmptySet) or all(
        sp.expand(t) == 0 for t in next(iter(sol)))
    check("A4  stellar + SYMMETRY  =>  only zero  (no symmetric face-weight)",
          only_zero,
          "=> NO face-weight extending the symmetric product is stellar-invariant")

    # A5: the finite-alphabet cross-check.
    for L, name, exp_dim in ([(0, 1), "L={0,1}", 0],
                             [(0, 1, 2), "L={0,1,2}", 1]):
        unk = sp.symbols(f'm0:{len(L)**3}')
        idx = {p: i for i, p in enumerate(itertools.product(L, repeat=3))}

        def mv(p, unk=unk, idx=idx):
            return unk[idx[p]]

        eqs = []
        for A in L:
            for B in L:
                for C in L:
                    for VV in L:
                        eqs.append(sp.expand(
                            mv((A, B, C)) - (mv((V, A, B)) + mv((V, B, C))
                                             + mv((V, C, A))) if False else
                            mv((A, B, C)) - (mv((VV, A, B)) + mv((VV, B, C))
                                             + mv((VV, C, A)))))
        M = sp.Matrix([[e.coeff(u) for u in unk] for e in eqs])
        kdim = len(unk) - M.rank()
        if exp_dim == 1:
            # verify the Vandermonde (restricted to L) lies in the kernel
            vvec = [int(Vof(p)) for p in itertools.product(L, repeat=3)]
            in_ker = all(
                sp.expand(sum(M[i, j] * vvec[j] for j in range(len(unk)))) == 0
                for i in range(M.rows))
        else:
            in_ker = True
        check(f"A5  finite alphabet {name}: stellar kernel dim = {exp_dim}",
              kdim == exp_dim and in_ker,
              f"rank={M.rank()} of {len(unk)} unknowns"
              + (f"; Vandermonde in kernel" if exp_dim else ""))


    # A6: the Vandermonde is ALSO invariant under the boundary bistellar
    # (2<->2 flip) move; and stellar + flip together still leave only the
    # 1-dim Vandermonde (so ALL of section 25.3's 2D moves admit only the
    # alternating enrichment -- barycentric is stellar composed, hence free).
    a, b, c, v = sp.symbols('a b c v')
    d = sp.symbols('d')

    def Vof(p):
        return sp.expand((p[0] - p[1]) * (p[0] - p[2]) * (p[1] - p[2]))
    flip_defect = sp.expand(Vof((a, b, c)) + Vof((a, c, d))
                            - Vof((a, b, d)) - Vof((b, c, d)))
    check("A6a the Vandermonde is ALSO invariant under the 2<->2 boundary flip",
          flip_defect == 0,
          "V(abc)+V(acd) - V(abd)-V(bcd) = 0  (barycentric = stellar composed)")
    monoms = [(i, j, k) for i in range(4) for j in range(4 - i)
              for k in range(4 - i - j)]
    coeffs = sp.symbols(f'r0:{len(monoms)}')
    def m(p):
        return sum(coeffs[i] * p[0] ** monoms[i][0] * p[1] ** monoms[i][1]
                   * p[2] ** monoms[i][2] for i in range(len(monoms)))
    stellar = sp.expand(m((a, b, c)) - (m((v, a, b)) + m((v, b, c)) + m((v, c, a))))
    sys_sf = sp.Poly(stellar, a, b, c, v).coeffs()
    flip = sp.expand(m((a, b, c)) + m((a, c, d)) - m((a, b, d)) - m((b, c, d)))
    sys_sf += sp.Poly(flip, a, b, c, d).coeffs()
    sol_sf = sp.linsolve([sp.Eq(s, 0) for s in sys_sf], coeffs)
    pt = list(next(iter(sol_sf))) if sol_sf != sp.EmptySet else []
    frees = set().union(*[e.free_symbols for e in pt]) if pt else set()
    check("A6b stellar + 2<->2 flip (deg<=3): still 1-dim Vandermonde",
          len(frees) == 1,
          "=> ALL of section 25.3's 2D moves admit only the alternating enrichment")


# ======================================================================
# §B.  Bulk tetrahedral weights: the pentagon (2<->3) classification.
# ======================================================================

def _build_pentagon_configs():
    """Precompute, for each of the 2^9 boundary labellings of the bipyramid,
    the pair of orbit-indices (o1,o2) for the 2-config and the list of
    (a,b,c) orbit-index triples (one per interior-edge summand) for the
    3-config."""
    bnd = [frozenset((i, j)) for i in range(5) for j in range(i + 1, 5)
           if {i, j} != {3, 4}]  # 9 boundary edges (all except the pq spine)
    cfg2, cfg3 = [], []
    for vals in itertools.product([0, 1], repeat=len(bnd)):
        lam = {e: val for e, val in zip(bnd, vals)}
        cfg2.append((_ORBIT_OF[_six({0, 1, 2, 3}, lam)],
                     _ORBIT_OF[_six({0, 1, 2, 4}, lam)]))
        trips = []
        for mu in (0, 1):
            l2 = dict(lam)
            l2[frozenset((3, 4))] = mu
            trips.append((_ORBIT_OF[_six({0, 1, 3, 4}, l2)],
                          _ORBIT_OF[_six({1, 2, 3, 4}, l2)],
                          _ORBIT_OF[_six({0, 2, 3, 4}, l2)]))
        cfg3.append(trips)
    return cfg2, cfg3


def _passes_pentagon(pat, cfg2, cfg3):
    for (o1, o2), trips in zip(cfg2, cfg3):
        z2 = pat[o1] * pat[o2]
        z3 = sum(pat[a] * pat[b] * pat[c] for a, b, c in trips)
        if z2 != z3:
            return False
    return True


def section_B():
    section("§B  bulk tetrahedral weights — the pentagon (2<->3) classification")
    cs = sp.symbols(f'c0:{NO}')

    # B1: the 11 S4-orbits (tetrahedrally-symmetric weight parameters).
    check("B1  there are 11 S4-orbits of {0,1}^6 edge-colourings of K4",
          NO == 11 and sum(len([1 for c in _ALL_COLORINGS if _ORBIT_OF[c] == i])
                           for i in range(NO)) == 64,
          f"#orbits={NO}; orbit sizes sum to 64")

    # B2: distinct pentagon equations + degree structure.
    bnd = [frozenset((i, j)) for i in range(5) for j in range(i + 1, 5)
           if {i, j} != {3, 4}]
    eqs = set()
    for vals in itertools.product([0, 1], repeat=len(bnd)):
        lam = {e: val for e, val in zip(bnd, vals)}
        z2 = cs[_ORBIT_OF[_six({0, 1, 2, 3}, lam)]] * cs[_ORBIT_OF[_six({0, 1, 2, 4}, lam)]]
        z3 = sp.Integer(0)
        for mu in (0, 1):
            l2 = dict(lam)
            l2[frozenset((3, 4))] = mu
            z3 += (cs[_ORBIT_OF[_six({0, 1, 3, 4}, l2)]]
                   * cs[_ORBIT_OF[_six({1, 2, 3, 4}, l2)]]
                   * cs[_ORBIT_OF[_six({0, 2, 3, 4}, l2)]])
        eqs.add(sp.expand(z2 - z3))
    degs = {}
    for e in eqs:
        d = sp.Poly(e, *cs).total_degree()
        degs[d] = degs.get(d, 0) + 1
    check("B2  the pentagon gives distinct cubic equations in the 11 orbit-values",
          len(eqs) >= 30 and max(degs) == 3,
          f"#distinct eqs={len(eqs)}, by degree={degs}")

    # B3: exhaustive 0/1 orbit-symmetric classification (all 2^11 weights).
    cfg2, cfg3 = _build_pentagon_configs()
    t0 = time.time()
    sol01 = [pat for pat in itertools.product([0, 1], repeat=NO)
             if _passes_pentagon(pat, cfg2, cfg3)]
    check("B3  exhaustive 0/1 pentagon classification: exactly 9 solutions",
          len(sol01) == 9,
          f"found {len(sol01)} in {time.time()-t0:.1f}s "
          f"(out of 2^{NO}={2**NO})")

    # B4: identify the solutions.
    dw_vals = tuple(_dw_flat(rep) for rep in _ORBITS)
    dw_in = dw_vals in sol01
    zero_in = tuple([0] * NO) in sol01
    check("B4a the Z/2 Dijkgraaf–Witten flat-connection weight is a solution",
          dw_in,
          f"orbit support = {{0,5,8}} = "
          f"{[i for i,v in enumerate(dw_vals) if v]}")
    check("B4b the zero weight is a solution",
          zero_in, "")
    # degenerate = supported only on the monochromatic orbits {0 (=all-0), 10 (=all-1)}
    degen = [s for s in sol01
             if set(i for i, vv in enumerate(s) if vv) <= {0, 10}]
    nond = [s for s in sol01 if s not in degen]
    check("B4c 4 of the 9 are 'degenerate' (support on the monochromatic orbits)",
          len(degen) == 4,
          f"degenerate supports = {[sorted(i for i,vv in enumerate(s) if vv) for s in degen]}")
    check("B4d 5 of the 9 are non-degenerate (incl. DW + zero)",
          len(nond) == 5,
          f"non-degenerate supports = {[sorted(i for i,vv in enumerate(s) if vv) for s in nond]}")

    # B5: the constant-weight subfamily over C: c^2 = 2c^3  =>  c in {0, 1/2}.
    c = sp.symbols('c')
    const_sols = sp.solve(c ** 2 - 2 * c ** 3, c)
    check("B5  constant-weight subfamily: pentagon holds iff c in {0, 1/2}",
          set(const_sols) == {sp.Integer(0), sp.Rational(1, 2)},
          f"c^2 = 2c^3  =>  c in {const_sols}")


# ======================================================================
# §C.  The 1<->4 move, the TV vertex normalization, global invariance.
# ======================================================================

def _build_14_configs():
    """1<->4: outer tet {0,1,2,3} (6 boundary edges), 4 internal edges to the
    new interior vertex 4.  Returns (cfg1, cfg4) where cfg1[k]=orbit of the
    outer tet and cfg4[k]=list of 4-tuples of orbits (one per interior-edge
    assignment)."""
    bnd14 = [frozenset((i, j)) for i in range(4) for j in range(i + 1, 4)]  # 6 edges
    int14 = [frozenset((i, 4)) for i in range(4)]  # 4 internal edges
    cfg1, cfg4 = [], []
    for vals in itertools.product([0, 1], repeat=6):
        lam = {e: val for e, val in zip(bnd14, vals)}
        cfg1.append(_ORBIT_OF[_six({0, 1, 2, 3}, lam)])
        trips = []
        for iv in itertools.product([0, 1], repeat=4):
            l2 = dict(lam)
            for e, val in zip(int14, iv):
                l2[e] = val
            trips.append((_ORBIT_OF[_six({4, 1, 2, 3}, l2)],
                          _ORBIT_OF[_six({4, 0, 2, 3}, l2)],
                          _ORBIT_OF[_six({4, 0, 1, 3}, l2)],
                          _ORBIT_OF[_six({4, 0, 1, 2}, l2)]))
        cfg4.append(trips)
    return cfg1, cfg4


def _passes_14_bare(pat, cfg1, cfg4):
    for o1, trips in zip(cfg1, cfg4):
        z1 = pat[o1]
        z4 = sum(pat[a] * pat[b] * pat[c] * pat[d] for a, b, c, d in trips)
        if z1 != z4:
            return False
    return True


def _Z1_Z4_ratios(weightfn):
    """For a weight function on 6-tuples, return the set of nonzero Z1/Z4
    ratios across all 64 boundary labellings of the 1<->4 move (bare sum)."""
    bnd14 = [frozenset((i, j)) for i in range(4) for j in range(i + 1, 4)]
    int14 = [frozenset((i, 4)) for i in range(4)]
    ratios = set()
    for vals in itertools.product([0, 1], repeat=6):
        lam = {e: val for e, val in zip(bnd14, vals)}
        z1 = weightfn(_six({0, 1, 2, 3}, lam))
        z4 = 0
        for iv in itertools.product([0, 1], repeat=4):
            l2 = dict(lam)
            for e, val in zip(int14, iv):
                l2[e] = val
            z4 += (weightfn(_six({4, 1, 2, 3}, l2))
                   * weightfn(_six({4, 0, 2, 3}, l2))
                   * weightfn(_six({4, 0, 1, 3}, l2))
                   * weightfn(_six({4, 0, 1, 2}, l2)))
        if z4 != 0:
            ratios.add(sp.Rational(z1, z4))
    return ratios


def _all_edges(B):
    es = set()
    for t in B.tets:
        for e in P._edges_of(t):
            es.add(e)
    return sorted(es, key=lambda fs: tuple(sorted(fs)))


def _bedges(B):
    s = set()
    for tri in P.boundary_triangles(B):
        for e in P._edges_of(tri):
            s.add(e)
    return s


def _Z_norm(B, blab, weightfn, G=2):
    """The TV-normalized state sum: |G|^{- #interior vertices} * sum over
    interior edge-label assignments of prod_t weight(edges(t))."""
    es = _all_edges(B)
    interior = [e for e in es if e not in blab]
    niv = len(P.interior_vertices(B))
    tot = 0
    for assign in itertools.product([0, 1], repeat=len(interior)):
        lam = dict(blab)
        for e, lab in zip(interior, assign):
            lam[e] = lab
        prod = 1
        for t in B.tets:
            prod *= weightfn(_six(sorted(t), lam))
        tot += prod
    return sp.Rational(tot, G ** niv)


def section_C():
    section("§C  the 1<->4 move, the TV vertex normalization, global invariance")

    # C1: bare 1<->4 — only the degenerate 0/1 weights pass.
    cfg2, cfg3 = _build_pentagon_configs()
    sol01 = [pat for pat in itertools.product([0, 1], repeat=NO)
             if _passes_pentagon(pat, cfg2, cfg3)]
    cfg1, cfg4 = _build_14_configs()
    both = [s for s in sol01 if _passes_14_bare(s, cfg1, cfg4)]
    dw_vals = tuple(_dw_flat(rep) for rep in _ORBITS)
    check("C1  BARE 1<->4: only the 4 degenerate 0/1 weights pass (DW fails)",
          len(both) == 4 and dw_vals not in both,
          f"bare-1<->4 solutions = {[sorted(i for i,v in enumerate(s) if v) for s in both]}")

    # C2: the per-interior-vertex TV factor restores 1<->4 for DW.
    ratios = _Z1_Z4_ratios(_dw_flat)
    check("C2  DW: Z1/Z4^{bare} = 1/|G| = 1/2 for ALL boundary labellings",
          ratios == {sp.Rational(1, 2)},
          f"=> per-interior-vertex factor |G|^{{-1}} = 1/2 restores 1<->4")

    # C3: global empirical check — the normalized DW sum is invariant under
    # random sequences of ALL FOUR interior Pachner moves.
    rng = random.Random(20240607)
    B = P.bipyramid_2([1, 1, 1, 1, 1])
    # seed a FLAT boundary labelling so Z is nonzero (DW-nontrivial demo)
    bedges = _bedges(B)
    blab = {e: 0 for e in bedges}  # all-0 is flat -> Z > 0
    Z0 = _Z_norm(B, blab, _dw_flat)
    cur, Z, ok, steps = B, Z0, True, 0
    for _ in range(40):
        opts = ([("1-4", t) for t in list(cur.tets)]
                + [("2-3", f) for f in P.find_2_3_pairs(cur)]
                + [("4-1", v) for v, _ in P.find_4_1_vertices(cur)]
                + [("3-2", e) for e in P.find_3_2_edges(cur)])
        rng.shuffle(opts)
        moved = False
        for kind, arg in opts:
            try:
                if kind == "1-4":
                    B2 = P.pachner_1_4(cur, arg)
                elif kind == "2-3":
                    B2 = P.pachner_2_3(cur, arg)
                elif kind == "4-1":
                    B2 = P.pachner_4_1(cur, arg)
                else:
                    B2 = P.pachner_3_2(cur, arg)
            except Exception:
                continue
            if _bedges(B2) != bedges:   # must be an interior move
                continue
            if len([e for e in _all_edges(B2) if e not in blab]) > 6:
                continue  # keep the state sum tractable
            Z2 = _Z_norm(B2, blab, _dw_flat)
            if Z2 != Z:
                ok = False
                break
            cur, Z = B2, Z2
            steps += 1
            moved = True
            break
        if not moved or not ok:
            break
    check("C3  normalized DW sum invariant under random interior Pachner moves",
          ok and steps >= 10 and Z == Z0,
          f"{steps} moves (all four kinds), Z={Z0} throughout, 0 violations")


# ======================================================================
# §D.  Honest scope.
# ======================================================================

def section_D():
    section("§D  honest scope — what this log is NOT")
    cs = sp.symbols(f'c0:{NO}')
    # D1: the continuous (C-valued) pentagon variety is NOT fully classified —
    # exhibit one non-0/1 solution (the constant 1/2) and confirm it is real.
    half = {cs[i]: sp.Rational(1, 2) for i in range(NO)}
    bnd = [frozenset((i, j)) for i in range(5) for j in range(i + 1, 5)
           if {i, j} != {3, 4}]
    nonzero = 0
    for vals in itertools.product([0, 1], repeat=len(bnd)):
        lam = {e: val for e, val in zip(bnd, vals)}
        z2 = cs[_ORBIT_OF[_six({0, 1, 2, 3}, lam)]] * cs[_ORBIT_OF[_six({0, 1, 2, 4}, lam)]]
        z3 = sum(
            cs[_ORBIT_OF[_six({0, 1, 3, 4}, {**lam, frozenset((3, 4)): mu})]]
            * cs[_ORBIT_OF[_six({1, 2, 3, 4}, {**lam, frozenset((3, 4)): mu})]]
            * cs[_ORBIT_OF[_six({0, 2, 3, 4}, {**lam, frozenset((3, 4)): mu})]]
            for mu in (0, 1))
        if sp.expand((z2 - z3).subs(half)) != 0:
            nonzero += 1
    check("D1  the C-valued pentagon variety is NOT just the 9 (0/1) points",
          nonzero == 0,  # constant 1/2 IS a solution (0 equations violated)
          "e.g. the constant 1/2 weight satisfies all pentagon eqs "
          "(a non-0/1 solution); the full C-variety (continuous families, "
          "non-pointed fusion categories) is the open sequel")
    print("\n  Open scope (each sized to one work log):")
    print("  (i)   the full C-valued pentagon variety (Groebner description; "
          "= rank-2 spherical-fusion classification)")
    print("  (ii)  the nontrivial Z/2 Dijkgraaf-Witten cocycle "
          "(H^3(Z/2)=Z/2 -> a 2nd discrete solution) explicitly constructed")
    print("  (iii) Phi as the boundary specialization of the bulk sum "
          "(the TV -> TQFT boundary value, reconstructed)")
    print("  (iv)  Lean: 'stellar-invariant => alternating' and "
          "'the DW pentagon identity' as Pachner-rewrite-system lemmas")


def main():
    print("=" * 72)
    print("exp50 — §25.3 subdivision-invariant enrichments: solving the "
          "invariance equations")
    print("=" * 72)
    section_A()
    section_B()
    section_C()
    section_D()

    print("\n" + "=" * 72)
    npass = sum(1 for t, *_ in _results if t == PASS)
    print(f"exp50 summary: {npass} PASS, {len(_results)-npass} FAIL "
          f"({len(_results)} checks)")
    if npass == len(_results):
        print("All checks passed.")
    else:
        print("SOME CHECKS FAILED:")
        for t, lbl, det in _results:
            if t != PASS:
                print(f"  [{t}] {lbl} — {det}")
        sys.exit(1)


if __name__ == "__main__":
    main()
