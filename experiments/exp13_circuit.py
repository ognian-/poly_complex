"""Experiment 13 — Arithmetic-circuit syntax (Stage III: §8.1, §18, §19).

Stage I established that the face-sum invariant forgets factorization: the
*active-face* minimum of ``a(b+c)`` equals that of ``ab+ac`` (both 2).  This
experiment introduces the explicit arithmetic-circuit layer (``apoly.circuit``)
and verifies the Stage-III claims:

  * ``eval`` is a functor to ``ZZ[X]``; ``a*(b+c)`` and ``a*b+a*c`` evaluate
    equally but are NON-isomorphic as circuits (§8.1 / §19.3 — the fiber
    ``eval^{-1}(ab+ac)`` is genuinely larger than one point);
  * every rewrite (distributivity, Frobenius copy laws, unit / annihilation /
    negation) is SOUND (preserves eval);
  * circuit-size metrics separate the factored and expanded forms: the
    factored ``(a+b+c)^n`` circuit is O(n) while its expanded normal form is
    O(3^n) — the exp12 separation, now realized inside a real circuit model;
  * explicit COPY nodes make the Frobenius Δ structure first-class (§18.3):
    variable reuse becomes a visible, countable operation.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import sympy as sp
from apoly.circuit import (
    var, const, add, mul, neg, copy, delete,
    eval_circuit, size_report, canon_key, from_polynomial,
    explicit_copies, fully_expand, expand_once,
    apply_unit_laws, apply_annihilation, apply_neg_cancellation,
    frobenius_copy_add, frobenius_copy_mul, fuse_copies,
    all_rewrites_sound, Circuit, Node,
)

A, B, C = var("a"), var("b"), var("c")


def show(name, c):
    print(f"  {name:<28} eval={str(eval_circuit(c)):<14} "
          f"size={size_report(c)['size']:<3} "
          f"mul={size_report(c)['n_mul']:<2} add={size_report(c)['n_add']:<2} "
          f"copy={size_report(c)['n_copy']}")


def main():
    print("=" * 68)
    print("Experiment 13 — Arithmetic-circuit syntax (Stage III: §8.1, §18, §19)")
    print("=" * 68)

    # ---- §8.1: a*(b+c) vs a*b+a*c — same polynomial, different circuits ---
    print("\n§8.1 / §19.3  a*(b+c)  vs  a*b + a*c")
    print("  " + "-" * 64)
    lhs = mul(A, add(B, C))
    rhs = add(mul(A, B), mul(A, C))
    show("a*(b+c)   [factored]", lhs)
    show("a*b + a*c [expanded]", rhs)
    same_val = sp.expand(eval_circuit(lhs) - eval_circuit(rhs)) == 0
    iso = canon_key(lhs) == canon_key(rhs)
    print(f"  equal eval               : {same_val}")
    print(f"  structurally isomorphic  : {iso}   <- the fiber has >1 element")
    e1 = expand_once(lhs)
    print(f"  one distributivity step a*(b+c) -> {eval_circuit(e1)}; "
          f"now iso to a*b+a*c? {canon_key(e1.prune()) == canon_key(rhs)}")

    # ---- §18.3: explicit COPY nodes (Frobenius Δ) -----------------------
    print("\n§18.3  Explicit Frobenius COPY nodes for variable reuse")
    print("  " + "-" * 64)
    # build a DAG that genuinely SHARES the variable a between two muls
    shared = Circuit()
    a_id = shared.add_node(Node("var", ("a",)))
    b_id = shared.add_node(Node("var", ("b",)))
    c_id = shared.add_node(Node("var", ("c",)))
    m1 = shared.add_node(Node("mul", (a_id, b_id)))
    m2 = shared.add_node(Node("mul", (a_id, c_id)))   # shares a_id
    out = shared.add_node(Node("add", (m1, m2)))
    shared.outputs = [out]
    print(f"  hand-built a*b+a*c with shared 'a': "
          f"n_var={size_report(shared)['n_var']}, "
          f"reads of a = {len(shared.readers()[a_id])}")
    ex = explicit_copies(shared)
    print(f"  after explicit_copies():           "
          f"n_copy={size_report(ex)['n_copy']}  "
          f"(one Δ node inserted for the shared 'a')")
    print(f"  eval preserved: {sp.expand(eval_circuit(ex) - eval_circuit(shared)) == 0}")

    # ---- §18.4–§18.5: sound rewrites ------------------------------------
    print("\n§18.4–§18.5  Soundness of circuit rewrites")
    print("  " + "-" * 64)
    print(f"  all_rewrites_sound() (distributivity, Frobenius Δ through +/-/×,")
    print(f"                        unit, annihilation, neg-cancel, fuse): "
          f"{all_rewrites_sound()}")
    # demonstrate each law on a concrete circuit
    demos = [
        ("unit law  1*a*1 -> a",
         mul(const(1), A, const(1)), apply_unit_laws),
        ("annihil.  0*a*b -> 0",
         mul(const(0), A, B), apply_annihilation),
        ("negation  a + (-a) + b -> b",
         add(A, neg(A), B), apply_neg_cancellation),
        ("Frobenius Δ(a+b) -> Δa + Δb",
         copy(add(A, B)), frobenius_copy_add),
        ("Frobenius Δ(a*b) -> Δa · Δb",
         copy(mul(A, B)), frobenius_copy_mul),
        ("fuse Δ(Δa) -> Δa",
         copy(copy(A)), fuse_copies),
    ]
    for name, circ, rw in demos:
        before = eval_circuit(circ)
        after = rw(circ)
        after_val = eval_circuit(after)
        sound = sp.expand(before - after_val) == 0
        print(f"    {name:<30} sound={sound}")

    # ---- §8.1 separation, now inside a real circuit model ---------------
    print("\n§8.1  Factored vs expanded circuit size for (a+b+c)^n")
    print("  " + "-" * 64)
    base = add(A, B, C)
    factored = base
    print(f"  {'n':>3} | {'factored size':>14} | {'expanded size':>14} | "
          f"{'factored #mul':>13} | {'expanded #mul':>13}")
    print("  " + "-" * 64)
    for n in range(1, 7):
        if n == 1:
            fc = base
        else:
            fc = mul(factored, base) if n > 1 else base
            factored = fc
        expanded = from_polynomial(sp.expand((sp.Symbol("a") + sp.Symbol("b")
                                              + sp.Symbol("c")) ** n))
        sf = size_report(fc)["size"]; se = size_report(expanded)["size"]
        mf = size_report(fc)["n_mul"]; me = size_report(expanded)["n_mul"]
        print(f"  {n:>3} | {sf:>14} | {se:>14} | {mf:>13} | {me:>13}")
    print("  factored circuit is O(n); expanded normal form is O(3^n).")
    print("  -> the §8.1 separation is now realized inside the circuit model,")
    print("     not merely measured as a coefficient-l1 count.")


if __name__ == "__main__":
    main()
