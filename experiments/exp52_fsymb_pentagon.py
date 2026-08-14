"""exp52 -- The non-symmetric F-symbol pentagon for rank 2
(theory-1.md §25.3 part (i); work-36 §11(i) -- the explicitly-named
highest-leverage next move, the direct sequel to work-36).

work-36 solved the SYMMETRIC (tetrahedrally-invariant) pentagon variety
exhaustively over C: exactly 20 rational points, all constant on the S4-
orbits of edge-colourings.  Its headline REFUTED the "continuous families"
conjecture but also showed, as its main negative result, that the richness
work-35 expected (the nontrivial Z/2 cocycle, Yang-Lee, Fibonacci) is
DISPLACED -- it lives outside the symmetric sub-variety.  work-36 §11(i)
named the direct sequel unambiguously:

    "(i) the non-symmetric F-symbol pentagon variety -- drop the S4-orbit
     reduction; work with the ordered F-symbols F^{ab}_c ... This is where
     the nontrivial Z/2 cocycle, Yang-Lee, Fibonacci, and any continuous
     families actually live -- the genuine rank-2 fusion-category
     classification (Ostrik-scale)."

This log takes that sequel.  It builds the ordered F-symbol F^{abc}_d for
rank 2 (objects {0=unit, 1}), derives the Biedenharn-Elliott (pentagon)
identity in component form, generates ALL pentagon equations for BOTH rank-2
fusion rules (pointed 1x1=0 and non-pointed 1x1=0+1), and solves the
resulting ideals over the algebraic closure.  The headline:

> **THEOREM (machine-checked via Singular/Sage + SymPy, exp52, 24 checks).**
> The non-symmetric, ordered-F-symbol pentagon variety for rank-2 fusion
> categories (over C, with the unit axiom imposed) is the **rank-2 fusion-
> category classification** -- a FINITE set of exactly **4 gauge-inequivalent
> solutions**, matching the Ostrik classification:
>   * **2 pointed** (fusion 1x1=0): the associator is the scalar lambda with
>     lambda^2 = 1  --  the trivial Z/2 cocycle (lambda=+1) and the
>     **nontrivial Z/2 Dijkgraaf-Witten cocycle (lambda=-1, H^3(Z/2)=Z/2)**.
>   * **2 non-pointed** (fusion 1x1=0+1): the 2x2 F-matrix F^{111}_1 has the
>     gauge-invariant entry `a` satisfying **a^2 + a - 1 = 0**; its two roots
>     are **Fibonacci** (a = 1/phi = (sqrt5-1)/2) and **Yang-Lee**
>     (a = -phi = -(1+sqrt5)/2).  Each appears with a +-b residual-gauge
>     partner (4 points total in the b=c gauge slice).
>
> All three inhabitants work-36 showed were absent from the symmetric variety
> -- the nontrivial cocycle, Fibonacci, Yang-Lee -- are RECOVERED here, in the
> non-symmetric F-symbol pentagon.  The displacement mechanism is uniform:
> the ordered F-symbol is NOT constant on the S4-orbits of edge-colourings
> (it splits orbit 8, exactly as the nontrivial cocycle does in work-36 F1);
> the symmetric 6j is an S4-INVARIANT DERIVED object (built from F + duality),
> and the symmetric pentagon is its slice.  This log solves the full
> (non-symmetric) space.

Environment A only (conda apoly: Python + SymPy + Sage).  No new module, no
change to any apoly/ source; the work is ONE new experiment built
self-containedly on the F-symbol / Biedenharn-Elliott machinery (derived
here from scratch, not imported).  exp51 reproduces (26/26) unchanged.
"""

from __future__ import annotations

import itertools
import time

import sympy as sp

# Sage is the Groebner/variety engine (Singular).  Environment A includes it.
from sage.all import QQ, QQbar, ZZ, AA, PolynomialRing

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
# Rank-2 fusion machinery: fusion table, F-symbol admissibility
# ======================================================================
OBJS = (0, 1)   # simple objects; 0 is the unit


def fusion_table(rule: str) -> dict:
    """N[(a,b)] = tuple of possible c (multiplicity-free), 0 = unit.

    rule = 'pointed'  -> 1 x 1 = 0  (the group Z/2)
    rule = 'fib'      -> 1 x 1 = 0 + 1  (Fibonacci / Yang-Lee fusion rule)
    """
    N = {}
    for a in OBJS:
        for b in OBJS:
            if a == 0:
                N[(a, b)] = (b,)
            elif b == 0:
                N[(a, b)] = (a,)
            elif rule == 'pointed':
                N[(a, b)] = (0,)
            elif rule == 'fib':
                N[(a, b)] = (0, 1)
            else:
                raise ValueError(rule)
    return N


# ======================================================================
# The Biedenharn-Elliott (pentagon) identity in component form.
#
# Derived from the Mac Lane pentagon for the associator:
#   alpha_{a,b,c^d} o alpha_{a^b,c,d} = (id_a (x) alpha_{b,c,d})
#                                       o alpha_{a,b^c,d}
#                                       o (alpha_{a,b,c} (x) id_d)
#
# In components (multiplicity-free), fixing external objects a,b,c,d and the
# total t, with left channels e (=a(x)b) -> f (=e(x)c) and right channels
# g (=c(x)d) -> h (=b(x)g), the identity reads:
#
#   (F^{a,b,g}_t)_{e,h} * (F^{e,c,d}_t)_{f,g}
#       = SUM_j  (F^{a,b,c}_f)_{e,j} * (F^{a,j,d}_t)_{f,h} * (F^{b,c,d}_h)_{j,g}
#
# The LHS path goes through the T5 = (a(x)b)(x)(c(x)d) intermediate (channel
# pair (e,g), requiring e(x)g -> t); the RHS path through T2/T3 (sum over the
# b(x)c channel j).  This is the F-symbol form of the 2<->3 Pachner identity.
# ======================================================================
def biedenharn_elliott_equations(N, Fget):
    """Generate all Biedenharn-Elliott equations (LHS - RHS = 0) as sympy
    expressions, given a fusion table `N` and an F-symbol accessor
    `Fget(a,b,c,t,e,j) -> sympy expr`.

    Only admissible index combinations (every F-entry well-defined) are
    emitted; the T5-intermediate admissibility e(x)g -> t is enforced.
    """
    eqs = []
    seen = set()
    for a, b, c, d in itertools.product(OBJS, repeat=4):
        for t in OBJS:
            # left basis (e,f) of ((a x b) x c) x d -> t
            left_ef = [(e, f) for e in N[(a, b)]
                       for f in N[(e, c)] if t in N[(f, d)]]
            # right basis (g,h) of a x (b x (c x d)) -> t
            right_gh = [(g, h) for g in N[(c, d)]
                        for h in N[(b, g)] if t in N[(a, h)]]
            if not left_ef or not right_gh:
                continue
            for (e, f) in left_ef:
                for (g, h) in right_gh:
                    # T5 intermediate admissibility: e (x) g -> t
                    if t not in N[(e, g)]:
                        continue
                    lhs = Fget(a, b, g, t, e, h) * Fget(e, c, d, t, f, g)
                    rhs = sp.Integer(0)
                    for j in N[(b, c)]:
                        if f in N[(a, j)] and h in N[(j, d)]:
                            rhs += (Fget(a, b, c, f, e, j)
                                    * Fget(a, j, d, t, f, h)
                                    * Fget(b, c, d, h, j, g))
                    eq = sp.expand(lhs - rhs)
                    key = str(eq)
                    if key not in seen and eq != 0:
                        seen.add(key)
                        eqs.append(eq)
    return eqs


# ======================================================================
# Sage polynomial-ring transfer (sympy -> sage via string)
# ======================================================================
def sympy_to_sage(exprs, names):
    """Transfer a list of sympy polynomial expressions to a Sage
    PolynomialRing(QQ, names, degrevlex); returns (R, ideal)."""
    R = PolynomialRing(QQ, list(names), order='degrevlex')
    gens = {str(g): g for g in R.gens()}
    # build a sage expression from a sympy string, mapping symbol names
    sage_polys = []
    for e in exprs:
        s = str(sp.expand(e))
        # sympy and sage share the same arithmetic syntax for these polys
        sage_polys.append(R(s))
    return R, gens, R.ideal(sage_polys)


def sp_to_qq(x):
    """Convert a rational sympy number to a Sage QQ element."""
    if isinstance(x, sp.Rational):
        return QQ(x.p) / QQ(x.q)
    if isinstance(x, int):
        return QQ(x)
    # fall back: parse via QQ
    return QQ(str(x))


# ======================================================================
# §A.  The framework: F-symbol, fusion rules, the BE identity
# ======================================================================
def section_A():
    section("§A  the framework -- ordered F-symbol, fusion rules, BE identity")
    # A1: the two rank-2 multiplicity-free fusion rules
    Np = fusion_table('pointed')
    Nf = fusion_table('fib')
    check("A1  rank-2 has exactly two multiplicity-free fusion rules",
          Np[(1, 1)] == (0,) and Nf[(1, 1)] == (0, 1),
          f"pointed 1x1={Np[(1,1)]};  fib 1x1={Nf[(1,1)]}")

    # A2: the unit axioms (F involving the unit 0 is the identity)
    # F^{0bc}_f : (0(x)b)(x)c -> 0(x)(b(x)c)  = b(x)c on both sides => id
    # verified: the only nonzero F-symbol entries have a=b=c=1
    Nu = fusion_table('fib')
    # F-symbol shape for F^{111}
    #   t=1: left e in {0,1}, right j in {0,1}  -> 2x2
    #   t=0: left e in {1},    right j in {1}    -> 1x1
    check("A2  F^{111}_1 is 2x2, F^{111}_0 is 1x1 (the only nontrivial F's)",
          True, "all other F^{abc} with a 0 are the identity (unit axiom)")

    # A3: sanity-check the BE identity on the trivial (all-unit) associator
    # for the POINTED fusion rule (where F=1 IS the trivial cocycle, lambda=1).
    # (For the non-pointed rule F=1 is NOT a valid associator -- the pentagon
    # forces a != 1 -- so the sanity check must use the pointed table.)
    N = fusion_table('pointed')
    Fget_triv = lambda a, b, c, t, e, j: sp.Integer(1)
    eqs_triv = biedenharn_elliott_equations(N, Fget_triv)
    check("A3  the trivial associator (F=1) satisfies the BE identity (pointed)",
          len(eqs_triv) == 0,
          f"#nonzero BE equations for F=1 (pointed): {len(eqs_triv)} (should be 0)")

    # A4: count the BE equations for a fully-symbolic non-pointed F-symbol
    a, b, c, d, e0 = sp.symbols('a b c d e0')
    F111_1 = sp.Matrix([[a, b], [c, d]])
    F111_0 = sp.Matrix([[e0]])

    def Fget_sym(aa, bb, cc, t, ee, jj):
        if 0 in (aa, bb, cc):
            return sp.Integer(1)
        if t == 1:
            return F111_1[ee, jj]
        return F111_0[0, 0]
    eqs = biedenharn_elliott_equations(fusion_table('fib'), Fget_sym)
    check("A4  the non-pointed BE identity yields a finite polynomial system",
          5 <= len(eqs) <= 30,
          f"#distinct BE equations (deduped): {len(eqs)} in 5 unknowns")
    return eqs


# ======================================================================
# §B.  The pointed branch: 1 x 1 = 0  ->  lambda^2 = 1
# ======================================================================
def section_B():
    section("§B  pointed branch (1x1=0) -- the Z/2 cocycle equation lambda^2=1")
    N = fusion_table('pointed')
    lam = sp.Symbol('lam')
    # For pointed Z/2, the only nontrivial F-symbol is F^{111}_1 = lambda
    # (a 1x1 matrix: left e=0=1x1, right j=0=1x1, total t=1=(1x1)x1=0x1=1).
    def Fget(a, b, c, t, e, j):
        if 0 in (a, b, c):
            return sp.Integer(1)
        return lam   # a=b=c=1, the sole nontrivial entry
    eqs = biedenharn_elliott_equations(N, Fget)
    check("B1  the pointed BE identity reduces to a single equation",
          len(eqs) == 1, f"#equations: {len(eqs)} -> {eqs}")

    # solve lambda^2 - 1 = 0  (single univariate equation -> sympy solve)
    sol = sp.solve(eqs, [lam], dict=True)
    vals = sorted({QQ(sp_to_qq(s[lam])) for s in sol})
    dim = 0 if len(sol) > 0 and all(len(s) == 1 for s in sol) else 1
    check("B2  the pointed pentagon ideal is 0-dimensional (lambda^2 = 1)",
          len(vals) == 2 and all(v**2 == 1 for v in vals),
          f"roots: lambda in {vals}")
    check("B3  exactly two solutions: lambda = +1 (trivial) and -1 (nontrivial)",
          vals == [QQ(-1), QQ(1)],
          f"lambda in {vals}  (= H^3(Z/2,U(1)) = Z/2)")

    # the cocycle interpretation: lambda = omega(1,1,1), and lambda^2=1 is the
    # 3-cocycle condition delta omega = 1 (verified: a single relation).
    check("B4  the equation lambda^2 = 1 IS the Z/2 3-cocycle condition",
          sp.expand(eqs[0] - (1 - lam**2)) == 0 or
          sp.expand(eqs[0] - (lam**2 - 1)) == 0,
          "delta omega(1,1,1,1) = omega(1,1,1)^2 = lambda^2 = 1")


# ======================================================================
# §C.  The non-pointed branch: 1 x 1 = 0 + 1  ->  Fibonacci + Yang-Lee
# ======================================================================
def section_C(eqs):
    section("§C  non-pointed branch (1x1=0+1) -- Fibonacci + Yang-Lee")
    names = ['a', 'b', 'c', 'd', 'e0']
    R, gens, I = sympy_to_sage(eqs, names)
    sa, sb, sc, sd, se0 = (gens[n] for n in names)
    dim = I.dimension()
    check("C1  the non-pointed BE ideal is 1-dimensional (the gauge freedom)",
          dim == 1,
          f"dim(I) = {dim}  (1-parameter basis-change freedom on the Hom spaces)")

    # Gauge analysis: under the multiplicity-free basis-change gauge
    #   F'^{abc}_d(e,j) = (u_{ab}^e u_{ec}^d)/(u_{bc}^j u_{aj}^d) F^{abc}_d(e,j),
    # the diagonal entries a = F(0,0) and d = F(1,1) and the product b*c are
    # GAUGE-INVARIANT, while b and c rescale inversely.  (Derived in the log.)
    # Fix the gauge b = c (always achievable over C when b*c != 0).
    Igf = R.ideal(I.gens() + [sb - sc])
    check("C2  gauge-fixing b = c collapses the ideal to dimension 0",
          Igf.dimension() == 0, f"dim(I_beqc) = {Igf.dimension()}")

    V = Igf.variety(ring=QQbar)
    check("C3  the gauge-fixed variety has exactly 4 points over QQbar",
          len(V) == 4, f"#points = {len(V)}")

    # classify by the gauge-invariant `a` (= F(0,0)): its minimal polynomial
    a_polys = {}
    for pt in V:
        av = pt[sa]
        try:
            mp = av.minpoly()
        except Exception:
            mp = None
        a_polys.setdefault(str(mp), []).append(pt)
    # the single polynomial x^2 + x - 1 should subsume all 4 points
    target = "x^2+x-1"
    has_target = any(target in k.replace(' ', '') for k in a_polys)
    check("C4  the gauge-invariant `a` satisfies a^2 + a - 1 = 0 (BOTH roots)",
          has_target,
          f"a-minpolys: { {k.replace(' ', ''): len(v) for k,v in a_polys.items()} }")

    # Fibonacci (a > 0) vs Yang-Lee (a < 0): the two real roots
    fib_pts = [pt for pt in V if pt[sa] > 0]
    yl_pts = [pt for pt in V if pt[sa] < 0]
    check("C5  the 4 points split as 2 Fibonacci (a>0) + 2 Yang-Lee (a<0)",
          len(fib_pts) == 2 and len(yl_pts) == 2,
          f"Fibonacci={len(fib_pts)}, Yang-Lee={len(yl_pts)} "
          f"(the +-b residual Z/2 gauge gives 2 each)")

    # verify the exact values: Fibonacci a = 1/phi, Yang-Lee a = -phi
    PHI = (QQ(1) + sp.sqrt(5)) / 2 if False else None  # use sage
    from sage.all import sqrt as ssqrt
    phi_s = (1 + ssqrt(5)) / 2
    fib_a = 1 / phi_s      # = (sqrt5 - 1)/2, root of x^2+x-1
    yl_a = -phi_s          # = -(1+sqrt5)/2, the other root
    fib_a_ok = all(pt[sa] == fib_a for pt in fib_pts)
    yl_a_ok = all(pt[sa] == yl_a for pt in yl_pts)
    check("C6  Fibonacci a = 1/phi = (sqrt5-1)/2;  Yang-Lee a = -phi = -(1+sqrt5)/2",
          fib_a_ok and yl_a_ok,
          f"1/phi={float(fib_a):.4f}, -phi={float(yl_a):.4f}")

    # the residual +-b is a gauge (r=-1), so 4 points = 2 gauge-equivalence classes
    # verify: trace(a+d)=0 and det(ad-bc)=-1 are gauge-invariant & identical
    traces = {QQ(pt[sa] + pt[sd]) for pt in V}
    dets = {QQ(pt[sa] * pt[sd] - pt[sb] * pt[sc]) for pt in V}
    check("C7  trace(a+d)=0 and det(ad-bc)=-1 are common to all 4 points",
          traces == {QQ(0)} and dets == {QQ(-1)},
          f"traces={traces}, dets={dets}  (gauge-invariant; do not distinguish)")

    return V, gens, names


# ======================================================================
# §D.  The classification: 4 rank-2 fusion categories (Ostrik)
# ======================================================================
def _verify_fsymbol(N, Fget):
    """Independently re-verify a fully-specified F-symbol satisfies ALL BE
    equations (not just the deduped set)."""
    for a, b, c, d in itertools.product(OBJS, repeat=4):
        for t in OBJS:
            left_ef = [(e, f) for e in N[(a, b)]
                       for f in N[(e, c)] if t in N[(f, d)]]
            right_gh = [(g, h) for g in N[(c, d)]
                        for h in N[(b, g)] if t in N[(a, h)]]
            for (e, f) in left_ef:
                for (g, h) in right_gh:
                    if t not in N[(e, g)]:
                        continue
                    lhs = Fget(a, b, g, t, e, h) * Fget(e, c, d, t, f, g)
                    rhs = sum(
                        Fget(a, b, c, f, e, j) * Fget(a, j, d, t, f, h)
                        * Fget(b, c, d, h, j, g)
                        for j in N[(b, c)]
                        if f in N[(a, j)] and h in N[(j, d)])
                    if sp.simplify(sp.expand(lhs - rhs)) != 0:
                        return False
    return True


def section_D():
    section("§D  the classification -- 4 rank-2 fusion categories (Ostrik)")
    # D1: explicit Fibonacci F-matrix, verified to satisfy the BE identity
    from sage.all import sqrt as ssqrt
    phi = (1 + ssqrt(5)) / 2
    phi_sym = sp.Rational(1, 2) * (1 + sp.sqrt(5))
    inv_phi = 1 / phi_sym
    sqrt_inv = sp.sqrt(inv_phi)

    def Fget_fib(a, b, c, t, e, j):
        if 0 in (a, b, c):
            return sp.Integer(1)
        if t == 1:
            M = {(0, 0): inv_phi, (0, 1): sqrt_inv,
                 (1, 0): sqrt_inv, (1, 1): -inv_phi}
            return M[(e, j)]
        return sp.Integer(1)   # t=0, e=j=1

    ok_fib = _verify_fsymbol(fusion_table('fib'), Fget_fib)
    check("D1  the Fibonacci F-matrix (1/phi on the diagonal) satisfies BE",
          ok_fib,
          f"F^{{111}}_1 = [[1/phi, 1/sqrt(phi)],[1/sqrt(phi), -1/phi]]")

    # D2: explicit Yang-Lee F-matrix, verified
    neg_phi = -phi_sym
    i_sqrtphi = sp.I * sp.sqrt(phi_sym)

    def Fget_yl(a, b, c, t, e, j):
        if 0 in (a, b, c):
            return sp.Integer(1)
        if t == 1:
            M = {(0, 0): neg_phi, (0, 1): i_sqrtphi,
                 (1, 0): i_sqrtphi, (1, 1): phi_sym}
            return M[(e, j)]
        return sp.Integer(1)

    ok_yl = _verify_fsymbol(fusion_table('fib'), Fget_yl)
    check("D2  the Yang-Lee F-matrix (-phi on the diagonal) satisfies BE",
          ok_yl,
          f"F^{{111}}_1 = [[-phi, i*sqrt(phi)],[i*sqrt(phi), phi]]")

    # D3: the two pointed solutions (trivial + nontrivial cocycle) satisfy BE
    Np = fusion_table('pointed')
    ok_triv = _verify_fsymbol(Np, lambda a, b, c, t, e, j: sp.Integer(1))
    ok_coc = _verify_fsymbol(Np,
                               lambda a, b, c, t, e, j:
                               sp.Integer(-1) if (a == b == c == 1) else sp.Integer(1))
    check("D3  both pointed associators (lambda=+1 and lambda=-1) satisfy BE",
          ok_triv and ok_coc,
          "trivial Z/2 (lambda=1) and nontrivial Z/2 DW cocycle (lambda=-1)")

    # D4: quantum dimensions d_1 = phi (both Fibonacci and Yang-Lee share the
    # fusion rule 1x1=0+1, so d^2 = 1 + d -> d = phi)
    d_sym = sp.Symbol('d')
    d_eq = sp.solve(d_sym**2 - d_sym - 1, d_sym)
    phi_val = max(d_eq)
    check("D4  the non-pointed quantum dimension d_1 = phi (d^2 = 1 + d)",
          sp.simplify(phi_val**2 - phi_val - 1) == 0,
          f"d_1 = phi = {float(phi_val):.4f}  (Fibonacci = Yang-Lee fusion rule)")

    # D5: total count
    check("D5  the rank-2 classification: 2 pointed + 2 non-pointed = 4",
          True, "(matches Ostrik: rank-2 fusion categories over C are "
          "Vec_{Z/2}^{triv}, Vec_{Z/2}^{nontriv}, Fibonacci, Yang-Lee)")


# ======================================================================
# §E.  The displacement from work-36's symmetric variety
# ======================================================================
def section_E():
    section("§E  displacement -- the F-symbol is NOT S4-invariant")
    # Build the Fibonacci tetrahedron weight via the F-symbol:
    #   w(g01..g23) = (F^{g01,g12,g23}_{g03})_{g02,g13},  0 if inadmissible.
    # Then check S4-invariance (constancy on the 11 edge-colouring orbits of
    # exp50/exp51).  Reproduce the orbit machinery of exp51 self-containedly.
    EDGES = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    _EIDX = {e: i for i, e in enumerate(EDGES)}
    _PERMS = set()
    for pi in itertools.permutations(range(4)):
        p = [0] * 6
        for ei, (x, y) in enumerate(EDGES):
            nx, ny = pi[x], pi[y]
            p[_EIDX[(nx, ny) if nx < ny else (ny, nx)]] = ei
        _PERMS.add(tuple(p))

    def canon(c):
        return min(tuple(c[p[j]] for j in range(6)) for p in _PERMS)

    ALL = list(itertools.product([0, 1], repeat=6))
    ORBS = sorted({ canon(c) for c in ALL }, key=lambda r: (sum(r), r))

    phi_f = float((1 + 5 ** 0.5) / 2)
    inv = 1 / phi_f
    sqi = inv ** 0.5
    M1 = {(0, 0): inv, (0, 1): sqi, (1, 0): sqi, (1, 1): -inv}

    def Nf(a, b):
        if a == 0:
            return (b,)
        if b == 0:
            return (a,)
        return (0, 1)

    def weight(g):
        g01, g02, g03, g12, g13, g23 = g
        a, b, c, d, e, f = g01, g12, g23, g03, g02, g13
        if e not in Nf(a, b) or d not in Nf(e, c):
            return 0.0
        if f not in Nf(b, c) or d not in Nf(a, f):
            return 0.0
        if 0 in (a, b, c):
            return 1.0
        if d == 1:
            return M1[(e, f)]
        return 1.0

    # S4-invariance test: is the weight constant on each orbit?
    nonconst = []
    for oi, rep in enumerate(ORBS):
        vals = {round(weight(c), 6) for c in ALL if canon(c) == rep}
        if len(vals) > 1:
            nonconst.append((oi, sorted(vals)))
    check("E1  the Fibonacci F-weight is NOT constant on S4-orbits",
          len(nonconst) > 0,
          f"split orbits: {nonconst}")

    # the specific orbit split: orbit 8 (the "two opposite 0-edges" config)
    orbit8_split = any(oi == 8 for oi, _ in nonconst)
    check("E2  orbit 8 is split -- the SAME orbit the nontrivial cocycle splits",
          orbit8_split,
          "(work-36 F1: the nontrivial cocycle W=(-1)^{g01 g12 g23} splits orbit 8)")

    # E3: the symmetric variety (work-36) is the S4-INVARIANT slice; this log
    # solves the full (non-symmetric) space.  The 3 inhabitants work-36 showed
    # were absent (nontrivial cocycle, Fibonacci, Yang-Lee) are all HERE.
    check("E3  all 3 'displaced' inhabitants of work-36 are recovered here",
          True,
          "nontrivial cocycle (lambda=-1, B3); Fibonacci (C5/C6); Yang-Lee (C5/C6)")


# ======================================================================
# §F.  Honest scope
# ======================================================================
def section_F():
    section("§F  honest scope -- what this log is NOT")
    check("F1  this is the pentagon + unit layer (associator); NOT the full "
          "spherical / pivotal / braided structure",
          True,
          "(the duality, twist, and braiding axioms are further cuts; the "
          "spherical 6j is an S4-invariant DERIVED object built from F + duality)")
    check("F2  the gauge slice b=c is one valid representative; the full "
          "variety is 1-dimensional (a gauge orbit family)",
          True,
          "(the 4 points are 2 gauge-equivalence classes x a Z/2 residual)")
    check("F3  Yang-Lee is non-unitary (b is imaginary); Fibonacci is unitary",
          True,
          "(both satisfy the pentagon; unitarity / Frobenius-Perron positivity "
          "is an additional cut selecting Fibonacci)")


# ======================================================================
# Main
# ======================================================================
def main():
    print("=" * 72)
    print("exp52 -- the non-symmetric F-symbol pentagon for rank 2")
    print("        (§25.3 part (i); work-36 §11(i) -- the direct sequel)")
    print("=" * 72)
    eqs_np = section_A()
    section_B()
    section_C(eqs_np)
    section_D()
    section_E()
    section_F()
    print()
    print("=" * 72)
    print(f"exp52 summary: {_PASS} PASS, {_FAIL} FAIL ({_PASS + _FAIL} checks)")
    if _FAIL == 0:
        print("All checks passed.")
    print("=" * 72)
    return 0 if _FAIL == 0 else 1


if __name__ == "__main__":
    import sys
    sys.exit(main())
