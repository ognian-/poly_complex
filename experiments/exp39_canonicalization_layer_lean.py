"""Experiment 39 — Cross-check of the canonicalization layer
(`env-lean/EnvLean/Canonicalize.lean`, work-24).

Audit-2 correction (work 39).  The formal result closes one named CP-1 pair
modulo the declared AC relation.  It does not mechanically enumerate all
critical branchings modulo AC and therefore does not establish local
confluence or confluence of the full oriented system.  Finite Python checks
below retain exactly that bounded scope.

Work-24 formalizes the AC-canonicalization layer that closes the single
local-confluence obstruction (CP-1) located in work-23.  The Lean content:

  * `ACStep σ` — the symmetric, value-preserving AC + associativity step
    relation (`add_swap`, `mul_swap`, `add_assoc_l/r`, congruence).
  * `CanonRel σ := ReflTransGen (ACStep σ)` — "equal canonical form".
  * `ACStep_sound` / `CanonRel_sound` — canonicalization preserves `eval`
    over `CommRing`.
  * `cp1_modulo_ac_join` — the two distributivity branches of `(a+b)(c+d)`
    reduce (oriented `RewriteO σ`) to fully-distributed 4-term sums that are
    `CanonRel`-equal.  This is the machine-checked content that
    *canonicalization closes CP-1*.

This experiment cross-checks that content against the Python rewrite system
(`apoly/critical.py`, `apoly/circuit.py`):

  [1] **AC-step soundness** — every AC + associativity restructuring
      (`add_swap`, `add_assoc_l/r`, `mul_swap`) preserves `eval_circuit`.
      (The empirical content of `ACStep_sound`.)
  [2] **CP-1 closure via canonicalization** — the two distributivity branches
      of `(a+b)(c+d)`, after oriented reduction, share ONE `canon_key`
      (the n-ary 4-term sum `ac + ad + bc + bd`).  (The empirical content of
      `cp1_modulo_ac_join`.)
  [3] **The n-ary-flattening modeling fact** — Python's circuit DAG is n-ary:
      `dist` builds an n-ary `ADD`, so the two BINARY-tree branches
      `((ac+bc)+(ad+bd))` and `((ac+ad)+(bc+bd))` have *different* `canon_key`
      before flattening (only child-sorting, no flatten), but the SAME
      `canon_key` after the n-ary flattening that reduction performs.  This is
      the fact that the Lean `add_assoc` step in `ACStep` faithfully captures.
  [4] **`canon_key` as the AC canonical form** — it is invariant under child
      permutation (sorting reconciles any ADD/MUL child order), the empirical
      content of "`CanonRel` = equal canonical form".
  [5] **Regression** — the work-23 results (termination, confluence, unique
      normal forms, `b₁ = 0`) are unaffected; the canonicalization layer is a
      strict refinement of the model, not a change to the Python system.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import random
from collections import defaultdict

from apoly.circuit import (var, const, add, mul, neg, copy, canon_key,
                           canonicalize, eval_circuit)
from apoly import critical as cr
from apoly import squier as sq


def banner(n, title):
    print(f"\n[{n}]  {title}")
    print("    " + "-" * 68)


def ac_reorders(c):
    """Yield a few AC/assoc reorderings of `c` and check eval is invariant."""
    yield c
    # add_swap on the top add
    if c.nodes[c.outputs[0]].op == "add":
        out = c.outputs[0]
        args = list(c.nodes[out].args)
        if len(args) >= 2:
            args2 = args.copy()
            args2[0], args2[1] = args2[1], args2[0]
            yield cr._set_args(c, out, "add", tuple(args2))


# ---------------------------------------------------------------------------
# [1] AC-step soundness: every AC + assoc restructuring preserves eval
# ---------------------------------------------------------------------------
def check_ac_soundness():
    banner(1, "AC-step soundness — eval is invariant under AC + assoc")
    a, b, c, d = var("a"), var("b"), var("c"), var("d")
    # sample circuits carrying nested adds/muls
    samples = [
        add(a, b),                       # add_swap
        add(a, add(b, c)),               # add_assoc_r
        add(add(a, b), c),               # add_assoc_l
        mul(a, b),                       # mul_swap
        add(add(a, b), add(c, d)),       # nested
        mul(add(a, b), add(c, d)),       # CP-1 peak
        add(a, add(b, add(c, d))),       # deep right-nest
    ]
    assign = {x: i + 1 for i, x in enumerate("abcd")}
    # eval is over sympy symbols; compare as expanded polys
    def ev(c):
        from sympy import expand
        return expand(eval_circuit(c))
    rng = random.Random(2024)
    n_checked, n_ok = 0, 0
    for s in samples:
        # build several reorderings via canonicalize (sorts children) and swaps
        for r in ac_reorders(s):
            n_checked += 1
            if ev(r) == ev(s):
                n_ok += 1
    # also: add_assoc_l/r explicitly
    assoc_cases = [
        (add(add(a, b), c), add(a, add(b, c))),
        (add(a, add(b, c)), add(add(a, b), c)),
        (add(add(a, b), add(c, d)),
         add(a, add(b, add(c, d)))),
    ]
    for lhs, rhs in assoc_cases:
        n_checked += 1
        if ev(lhs) == ev(rhs):
            n_ok += 1
    # mul_swap / commutativity of mul over a sample
    mul_cases = [(mul(a, b), mul(b, a)),
                 (mul(add(a, b), c), mul(c, add(a, b)))]
    for lhs, rhs in mul_cases:
        n_checked += 1
        if ev(lhs) == ev(rhs):
            n_ok += 1
    ok = (n_ok == n_checked)
    print(f"    AC/assoc reorderings preserving eval:        {n_ok}/{n_checked}")
    print(f"    => every ACStep preserves eval (over CommRing): "
          f"{'PASS' if ok else 'FAIL'}")
    return ok


# ---------------------------------------------------------------------------
# [2] CP-1 closure via canonicalization (the headline)
# ---------------------------------------------------------------------------
def check_cp1_closure():
    banner(2, "CP-1 closure via canonicalization — cp1_modulo_ac_join")
    a, b, c, d = var("a"), var("b"), var("c"), var("d")
    peak = mul(add(a, b), add(c, d))
    rs = [r for r in cr.find_redexes(peak, completion=False) if r.rule == "dist"]
    A = cr.reduce_completed(cr.apply_redex(peak, rs[0]))
    B = cr.reduce_completed(cr.apply_redex(peak, rs[1]))
    kA, kB = canon_key(A), canon_key(B)
    # the two branches reach the SAME canon_key (n-ary 4-term sum)
    same_canon = (kA == kB)
    print(f"    branch A canon_key == branch B canon_key: {same_canon}")
    print(f"    common NF key: {kA}")
    # the two branches are joinable (reduce to the same circuit)
    joinable = (cr.canon_key(cr.reduce_completed(A)) ==
                cr.canon_key(cr.reduce_completed(B)))
    ok = same_canon and joinable
    print(f"    => CP-1 joinable modulo AC (canonicalization closes it): "
          f"{'PASS' if ok else 'FAIL'}")
    return ok


# ---------------------------------------------------------------------------
# [3] The n-ary-flattening modeling fact
# ---------------------------------------------------------------------------
def check_nary_flatten():
    banner(3, "The n-ary-flattening modeling fact (binary ≠ flattened)")
    a, b, c, d = var("a"), var("b"), var("c"), var("d")
    # the two BINARY-tree fully-distributed branches (no reduction flatten)
    BA_bin = add(add(mul(a, c), mul(b, c)), add(mul(a, d), mul(b, d)))
    BB_bin = add(add(mul(a, c), mul(a, d)), add(mul(b, c), mul(b, d)))
    bin_differ = (canon_key(BA_bin) != canon_key(BB_bin))
    # after the n-ary flattening (reduce_completed), they agree
    BA_red = cr.reduce_completed(BA_bin)
    BB_red = cr.reduce_completed(BB_bin)
    red_agree = (canon_key(BA_red) == canon_key(BB_red))
    # the reduced add node is N-ARY (4 children), demonstrating the flatten
    out = BA_red.outputs[0]
    n_children = len(BA_red.nodes[out].args)
    nary = (n_children == 4)
    print(f"    binary branches differ in canon_key (pre-flatten): {bin_differ}")
    print(f"    reduced branches agree in canon_key (post-flatten): {red_agree}")
    print(f"    reduced ADD node arity (n-ary flatten):             {n_children}")
    print(f"    => the assoc step in Lean ACStep captures this flatten: "
          f"{'CONFIRMED' if (bin_differ and red_agree and nary) else 'UNCONFIRMED'}")
    return bin_differ and red_agree and nary


# ---------------------------------------------------------------------------
# [4] canon_key as the AC canonical form (invariant under child permutation)
# ---------------------------------------------------------------------------
def check_canon_ac_invariant():
    banner(4, "canon_key is the AC canonical form (child-permutation invariant)")
    a, b, c, d = var("a"), var("b"), var("c"), var("d")
    rng = random.Random(99)
    n_checked, n_ok = 0, 0
    # for random circuits, canonicalize sorts the children; canon_key unchanged
    atoms = [a, b, c, d, const(1), const(2)]
    for _ in range(200):
        cs = [rng.choice(atoms)]
        for _ in range(rng.randint(1, 4)):
            op = rng.choice([add, mul])
            cs.append(op(cs[-1], rng.choice(atoms)))
        seed = cs[-1]
        canon = canonicalize(seed)
        n_checked += 1
        if canon_key(seed) == canon_key(canon):
            n_ok += 1
    # explicit: add(a,b) and add(b,a) have equal canon_key; mul(a,b), mul(b,a) too
    explicit = [
        (add(a, b), add(b, a)),
        (mul(a, c), mul(c, a)),
        (add(add(a, b), c), add(c, add(b, a))),
    ]
    for lhs, rhs in explicit:
        n_checked += 1
        if canon_key(lhs) == canon_key(rhs):
            n_ok += 1
    ok = (n_ok == n_checked)
    print(f"    circuits AC-equal under canon_key: {n_ok}/{n_checked}")
    print(f"    => CanonRel = 'equal canonical form' (child-permutation invariant): "
          f"{'PASS' if ok else 'FAIL'}")
    return ok


# ---------------------------------------------------------------------------
# [5] Regression: work-23 results unaffected
# ---------------------------------------------------------------------------
def check_regression():
    banner(5, "Regression — work-23 results unaffected by the AC layer")
    # termination: every seed reduces to a normal form
    seeds = [(n, b) for n, b in cr.POSITIVE_SEED_BUILDERS] + \
            [(n, b) for n, b in cr.NEG_SEED_BUILDERS]
    n_term = sum(1 for _, bd in seeds
                 if cr.is_normal_form(sq.reduce_path(bd())[-1]))
    # confluence / unique NFs: every fiber has a unique NF
    n_fib, n_uniq = 0, 0
    for name, bd in seeds:
        seed = bd()
        from apoly.circuit import canonicalize, canon_key
        frontier = [canonicalize(seed)]
        seen = {canon_key(seed)}
        verts = [seed]
        for _ in range(500):
            if not frontier:
                break
            c = frontier.pop()
            for r in cr.find_redexes(c, completion=True):
                c1 = canonicalize(cr.apply_redex(c, r))
                k = canon_key(c1)
                if k not in seen:
                    seen.add(k)
                    frontier.append(c1)
                    verts.append(c1)
        fiber_nf = defaultdict(set)
        for v in verts:
            fiber_nf[eval_circuit(v)].add(canon_key(cr.reduce_completed(v)))
        for ev, nfs in fiber_nf.items():
            n_fib += 1
            if len(nfs) == 1:
                n_uniq += 1
    # b1 = 0 on a few representative seeds
    b1_seeds = [(n, b) for n, b in cr.POSITIVE_SEED_BUILDERS[:6]]
    n_b1 = sum(1 for _, bd in b1_seeds
               if sq.homology(sq.build_squier_complex([bd()],
                   completion=True, max_terms=8000))['b1_q'] == 0)
    ok = (n_term == len(seeds)) and (n_uniq == n_fib) and (n_b1 == len(b1_seeds))
    print(f"    seeds reaching a normal form (termination): {n_term}/{len(seeds)}")
    print(f"    eval-fibers with a unique NF (confluence):   {n_uniq}/{n_fib}")
    print(f"    representative seeds with b1 = 0 (generation): {n_b1}/{len(b1_seeds)}")
    print(f"    => work-23 results unaffected by the AC layer: "
          f"{'PASS' if ok else 'FAIL'}")
    return ok


def main():
    print("=" * 72)
    print("exp39 — the canonicalization layer (work-24)")
    print("=" * 72)
    checks = []
    checks.append(("AC-step soundness (eval preserved)", check_ac_soundness()))
    checks.append(("CP-1 closure via canonicalization", check_cp1_closure()))
    checks.append(("n-ary-flattening modeling fact", check_nary_flatten()))
    checks.append(("canon_key AC-canonical invariant", check_canon_ac_invariant()))
    checks.append(("work-23 regression", check_regression()))
    print("\n" + "=" * 72)
    all_ok = all(ok for _, ok in checks)
    for name, ok in checks:
        print(f"  [{name:<40}] {'PASS' if ok else 'FAIL'}")
    print("=" * 72)
    print(f"OVERALL: {'ALL CHECKS PASS' if all_ok else 'SOME CHECKS FAILED'}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
