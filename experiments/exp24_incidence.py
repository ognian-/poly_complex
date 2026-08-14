"""exp24 — point-incidence geometry (theory-1.md §15, Stage IV; audit-1.md §7(3)).

This is the audit's repeatedly-deferred "Stage IV" step.  It exercises the four
§15 threads now modelled in ``apoly.incidence``:

  §A  von Staudt realization of the §5.1 polynomials (§15.1)
  §B  distributivity as a projective incidence theorem (§15.1)
  §C  the four gadgets verified symbolically (§15.1)
  §D  bracket ring, Grassmann–Plücker relations, the incidence ideal (§15.2)
  §E  oriented-matroid circuits and the arithmetic defect (§15.3)
  §F  the Orlik–Solomon NBC Betti vector (§15.4)
  §G  comparison to the circuit normal form (w3–w6)
  §H  random stress

Everything is exact (QQ / QQ(a,b,...)); no floating point.  Sage is used for
the bracket determinants, the incidence ideal, and the circuit rank tests.
"""

from __future__ import annotations

import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp

from apoly import (
    IncPlane,
    realize_incidence,
    eval_incidence,
    distributivity_incidence_theorem,
    grassmann_plucker,
    incidence_constraint_add,
    incidence_equivalent,
    circuits_affine,
    circuit_triangulations,
    arithmetic_defect,
    orlik_solomon,
)
from apoly import from_polynomial, eval_circuit, canonicalize, fully_expand

# the standard §5.1 test set
A, B, C, D = sp.symbols("a b c d")
POLY_5_1 = [A, A + B, A * B, A * B + A * C + B, (A + B) * (C + D), A**7 - 3 * B * C + 1]


def banner(s):
    print("\n" + "=" * 72)
    print(s)
    print("=" * 72)


# --------------------------------------------------------------------------
def section_A():
    banner("§A — von Staudt realization of the §5.1 polynomials (§15.1)")
    print("Each polynomial is built as a pure join/meet incidence configuration\n"
          "and read off the number line; the value must equal the polynomial.\n")
    print(f"{'polynomial':24s} {'incidence value':24s} {'OK':4s} {'#prim':>5s}")
    all_ok = True
    for p in POLY_5_1:
        P, out = realize_incidence(p)
        got = eval_incidence(P, out)
        pe = sp.expand(p)
        ok = sp.simplify(got - pe) == 0
        all_ok = all_ok and ok
        print(f"{str(pe):24s} {str(got):24s} {str(ok):4s} {P.n_primitives():5d}")
    print(f"\n§5.1 realization: {'ALL OK' if all_ok else 'FAIL'}  (6/6)")


def section_B():
    banner("§B — distributivity as a projective incidence theorem (§15.1)")
    r = distributivity_incidence_theorem(("a", "b", "c"))
    print(f"  a*(b+c)  output value : {r['lhs_val']}")
    print(f"  a*b+a*c  output value : {r['rhs_val']}")
    print(f"  output POINTS COINCIDE (incidence theorem) : {r['coincide']}")
    print(f"  incidence primitives used                  : {r['n_primitives']}")

    P = IncPlane(("a", "b", "c", "d"))
    checks = [
        ("a*(b+c) == a*b+a*c (distributivity)", A * (B + C), A * B + A * C),
        ("a*(b+c+d) == ab+ac+ad (3-way)", A * (B + C + D), A * B + A * C + A * D),
        ("a+b == b+a (add commutes)", A + B, B + A),
        ("a*b == b*a (mul commutes)", A * B, B * A),
        ("(a+b)+c == a+(b+c) (add assoc)", (A + B) + C, A + (B + C)),
        ("(a*b)*c == a*(b*c) (mul assoc)", (A * B) * C, A * (B * C)),
    ]
    print("\n  identity                                   points coincide?")
    all_ok = True
    for lbl, lhs, rhs in checks:
        _, lk = realize_incidence(lhs, P)
        _, rk = realize_incidence(rhs, P)
        ok = lk == rk
        all_ok = all_ok and ok
        print(f"  {lbl:44s} {ok}")
    print(f"\n  field-axiom incidence theorems: {'ALL COINCIDE' if all_ok else 'FAIL'}  (6/6)")


def section_C():
    banner("§C — the four von Staudt gadgets, verified symbolically (§15.1)")
    P = IncPlane(("a", "b"))
    a, b = sp.symbols("a b")
    pa = P.point("a", [P.gens["a"], 0, 1])
    pb = P.point("b", [P.gens["b"], 0, 1])

    def chk(name, got, want):
        ok = sp.simplify(got - want) == 0
        print(f"  {name:18s} -> {str(got):10s}  OK={ok}")
        return ok

    ok = True
    ok &= chk("add(a,b)", eval_incidence(P, P.add(pa, pb)), a + b)
    ok &= chk("mul(a,b)", eval_incidence(P, P.mul(pa, pb)), a * b)
    ok &= chk("neg(a)", eval_incidence(P, P.neg(pa)), -a)
    ok &= chk("const(0)", eval_incidence(P, P.const(0)), sp.Integer(0))
    ok &= chk("const(1)", eval_incidence(P, P.const(1)), sp.Integer(1))
    ok &= chk("const(2)", eval_incidence(P, P.const(2)), sp.Integer(2))
    ok &= chk("const(-3)", eval_incidence(P, P.const(-3)), sp.Integer(-3))
    ok &= chk("const(5)", eval_incidence(P, P.const(5)), sp.Integer(5))
    # field-structure checks
    ok &= chk("add(a,0)=a", eval_incidence(P, P.add(pa, P.const(0))), a)
    ok &= chk("mul(a,1)=a", eval_incidence(P, P.mul(pa, P.const(1))), a)
    ok &= chk("add(a,neg(a))=0", eval_incidence(P, P.add(pa, P.neg(pa))), sp.Integer(0))
    print(f"\n  gadgets: {'ALL OK' if ok else 'FAIL'}  (11/11)")


def section_D():
    banner("§D — bracket ring, Grassmann–Plücker relations, the incidence ideal (§15.2)")
    # Grassmann–Plücker: abstract identities, must vanish
    rels = grassmann_plucker(6)
    gp_ok = all(r == 0 for r in rels)
    print(f"  Grassmann–Plücker relations on 6 generic points : {len(rels)} relations")
    print(f"  all vanish identically (bracket ring consistent): {gp_ok}")

    # the add gadget realizes c = a+b as an incidence constraint
    ic = incidence_constraint_add(("a", "b", "c"))
    print(f"\n  von Staudt add gadget imposes the incidence constraint:")
    print(f"    {ic['relation']} = 0   (i.e. c = a + b)")
    print(f"  => J_inc contains <c - a - b>; this is the realization-space relation.")

    a, b, c, d = sp.symbols("a b c d")
    rel = c - (a + b)
    print("\n  incidence-equivalence (eq. 24): Phi(K)-Phi(L) in J_inc?")
    cases = [
        ("c == a+b       (universal on R-space)", c, a + b, True),
        ("c*d == (a+b)*d (NOT universal)", c * d, (a + b) * d, True),
        ("c*d == a*b     (FALSE)", c * d, a * b, False),
        ("a*b == b*a     (universal, trivially in J_inc)", a * b, b * a, True),
    ]
    print(f"  {'identity':42s} {'in J_inc':>9s} {'expected':>9s}")
    all_ok = True
    for lbl, k, l, exp_in in cases:
        r = incidence_equivalent(k, l, rel)
        ok = r["in_Jinc"] == exp_in
        all_ok = all_ok and ok
        print(f"  {lbl:42s} {str(r['in_Jinc']):>9s} {str(exp_in):>9s}   {'ok' if ok else 'MISMATCH'}")
    print(f"\n  §15.2 ideal-membership oracle: {'ALL OK' if all_ok else 'FAIL'}")


def section_E():
    banner("§E — oriented-matroid circuits and the arithmetic defect (§15.3)")
    a, b, c, d = sp.symbols("a b c d")
    # convex quad: the 2-2 circuit, two triangulations = two diagonals
    print("  --- convex quadrilateral (2-2 circuit) ---")
    coords = [(0, 0), (1, 0), (1, 1), (0, 1)]
    cir = circuits_affine(coords)
    for s, Cp, Cm, rel in cir:
        print(f"    circuit C={sorted(s)}  C+={Cp}  C-={Cm}  rel={rel}")
    t1, t2 = circuit_triangulations(cir[0][0])
    lab = {0: a, 1: b, 2: c, 3: d}
    DC = arithmetic_defect(t1, t2, lab)
    print(f"    triangulation C+ (diag {sorted(set(t1[0]) & set(t1[1]))}) = {t1}")
    print(f"    triangulation C- (diag {sorted(set(t2[0]) & set(t2[1]))}) = {t2}")
    print(f"    arithmetic defect D_C = Phi(C+) - Phi(C-) = {DC}")
    print(f"    D_C == 0 generically? {DC == 0}   (=> the diagonal flip is NOT arithmetic-preserving; §10)")
    print(f"    D_C | all labels = 1 : {DC.subs({a:1,b:1,c:1,d:1})}   (collapses on the trivial labeling)")
    # a genuinely arithmetic-preserving flip: degenerate to a single active face
    # take d=0 (a port/zero-vertex) -> one triangulation has all faces killed
    DC0 = DC.subs({d: 0})
    print(f"    D_C | d = 0 (zero-vertex) : {sp.expand(DC0)}  == 0? {sp.expand(DC0) == 0}")

    print("\n  --- triangle with a collinear triple (degenerate circuit) ---")
    coords2 = [(0, 0), (2, 0), (0, 2), (1, 1)]
    cir2 = circuits_affine(coords2)
    for s, Cp, Cm, rel in cir2:
        print(f"    circuit C={sorted(s)}  C+={Cp}  C-={Cm}  rel={rel}  (collinear triple; no 2D flip)")

    print("\n  --- 5-point configuration (4-gon + interior point) ---")
    from sage.all import QQ
    coords3 = [(0, 0), (1, 0), (1, 1), (0, 1), (QQ(1) / 2, QQ(1) / 2)]
    cir3 = circuits_affine(coords3)
    n4 = sum(1 for s, *_ in cir3 if len(s) == 4)
    n3 = sum(1 for s, *_ in cir3 if len(s) == 3)
    print(f"    {len(cir3)} circuits: {n3} collinear triples, {n4} bistellar (size-4) circuits")


def section_F():
    banner("§F — the Orlik–Solomon NBC Betti vector (§15.4)")
    print("  Where Phi records products of scalar labels, the Orlik–Solomon algebra\n"
          "  records dependencies among the incidence constraints (hyperplane circuits).\n")
    for name, normals in [
        ("A2 braid arrangement (3 lines)", [(1, 0), (0, 1), (1, 1)]),
        ("four-line rank-2 arrangement", [(1, 0), (0, 1), (1, 1), (1, -1)]),
        ("generic 4 lines (rank 2)", [(1, 0), (0, 1), (2, 1), (3, 1)]),
        ("A3 braid arrangement (6 planes)",
         [(1, -1, 0), (1, 0, -1), (1, 0, 0),
          (0, 1, -1), (0, 1, 0), (0, 0, 1)]),
    ]:
        r = orlik_solomon(normals)
        print(f"  {name:38s}: {r['n_hyperplanes']} hyperplanes, "
              f"{len(r['circuits'])} circuits, betti={r['betti']}")
    print("\n  The NBC Betti vector is a second invariant alongside Phi: it sees\n"
          "  incidence dependencies, not labels.  For U(2,n) it is (1,n,n-1).")


def section_G():
    banner("§G — comparison to the circuit normal form (w3–w6)")
    a, b, c = sp.symbols("a b c")
    lhs = a * (b + c)
    rhs = a * b + a * c
    print(f"  distributivity: {lhs}  ==  {rhs}\n")
    # circuit layer
    cl = canonicalize(from_polynomial(lhs))
    cr = canonicalize(from_polynomial(rhs))
    cl_exp = fully_expand(cl)
    print(f"  circuit layer:")
    print(f"    canonicalize(circuit(a*(b+c))) size = {len(cl.nodes)}  eval = {eval_circuit(cl)}")
    print(f"    canonicalize(circuit(a*b+a*c)) size = {len(cr.nodes)}  eval = {eval_circuit(cr)}")
    print(f"    fully_expand canonical form      : {cl_exp}")
    print(f"    circuits join via the distributivity rewrite (frobenius_copy_mul);")
    print(f"    their normal forms agree as polynomials: {sp.expand(eval_circuit(cl)) == sp.expand(eval_circuit(cr))}")
    # incidence layer
    r = distributivity_incidence_theorem(("a", "b", "c"))
    print(f"\n  incidence layer:")
    print(f"    realize(a*(b+c)) and realize(a*b+a*c) output points COINCIDE: {r['coincide']}")
    print(f"    => distributivity proved as a single geometric coincidence,")
    print(f"       not as an algebraic rewrite step.")
    print(f"\n  Two normal forms for the same fiber:")
    print(f"    circuit : confluent rewrite to a canonical DAG (explicit distributivity step)")
    print(f"    incidence : geometric construction whose output POINTS coincide (a theorem)")


def _rand_poly(rng):
    vars_ = sp.symbols("a b c d")
    nterms = rng.randint(1, 3)
    terms = []
    for _ in range(nterms):
        nv = rng.randint(1, 3)
        mon = sp.Integer(1)
        for _ in range(nv):
            mon = mon * rng.choice(vars_)
        coeff = rng.randint(-2, 2)
        terms.append(coeff * mon)
    return sp.expand(sum(terms) - terms[0] + terms[0]) if terms else sp.Integer(1)


def section_H():
    banner("§H — random stress (50 polynomials)")
    rng = random.Random(20240812)
    n_ok = 0
    n = 50
    for _ in range(n):
        p = _rand_poly(rng)
        if p == 0:
            n -= 1
            continue
        P, out = realize_incidence(p)
        got = eval_incidence(P, out)
        if sp.simplify(got - sp.expand(p)) == 0:
            n_ok += 1
        else:
            print(f"  MISMATCH: {p} -> {got}")
    print(f"  incidence realization matches polynomial on {n_ok}/{n} random inputs")


def main():
    print("exp24 — point-incidence geometry (theory-1.md §15 / audit-1.md §7(3))")
    section_A()
    section_B()
    section_C()
    section_D()
    section_E()
    section_F()
    section_G()
    section_H()
    print("\nexp24 done.")


if __name__ == "__main__":
    main()
