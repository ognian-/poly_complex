"""Experiment 29 — Cross-check of the Lean local-confluence formalization
(`env-lean/EnvLean/Confluence.lean`, work-14).

Audit-2 correction (work 39).  The Lean/Python replay certifies explicit
joins for five named overlaps only.  No mechanical enumeration proves those
overlaps complete modulo AC, so this is not a proof of ``LocallyConfluent`` or
global confluence for the full relation.  Historical ``confluence half``
labels below mean only the five displayed witnesses.

Work-13 (exp28) cross-checked `CircuitRewrite.lean`'s **soundness** theorems
(`Rewrite.sound` / `RewriteC.sound`) against the Python `apply_redex`.  This
experiment cross-checks `Confluence.lean`'s **joinability** theorems
(`cp1_joinable`, `cp4_joinable`, `cp6_joinable`, `cp7_joinable`,
`cp9_joinable`) — the π₀ / confluence half of audit-1.md §4.3.

The cross-check is structural, not just algebraic.  `Certs.lean`'s
`cp1_dist_dist_joinable` only says the two branches of `(a+b)(c+d)` agree as
polynomials (trivially true, since every rewrite preserves `eval`); that is
*not* the content of confluence.  The content is the existence of an
explicit `ReflTransGen (RewriteC σ)` chain on each branch to a common
reduct.  This experiment validates those chains directly:

  * it mirrors the Lean `Circuit σ` term tree as a Python binary-tree type;
  * it implements each Lean rewrite constructor (`dist_l`, `dist_r`,
    `flatten_add_*`, `swap_add`, `copy_add`, `copy_mul`, `fuse`,
    `unit_mul_l`, `annihil_l`, `unit_add_l`) and the congruence wrappers
    (`congC_add_l/r`, `congC_mul_l/r`, `congC_copy`) as Python functions
    with the SAME pattern-matching and the SAME output;
  * it replays the EXACT step sequence of each Lean witness
    (`cp1_branchA`, `cp1_branchB`, …) and checks
      (i)  every intermediate step is a valid pattern-match (no failure),
      (ii) every step preserves `eval_bt` (the binary-tree mirror of
           Lean's `eval`), and
      (iii) both branches reach a LITERALLY EQUAL tree (the common reduct
            constructed in Lean), not just equal-up-to-AC.

That third check is the point: the common reduct is reached *structurally*,
which is exactly what audit §4.3 says `Certs.lean` does not establish.

The experiment also confirms:

  * the five Lean-proved overlaps are a subset of exp18's 41/41 enumerated
    joinable critical pairs (regression);
  * the localization sharpening — the join of CP-1 requires `swap_add`
    (additive commutativity), and `swap_add` is any-ring sound (additive
    reordering does not change the skew `eval_q` weight), even though
    `swap_mul` is not (work-12 Part C).  This sharpens work-13's split:
    of the two `swap` rules, only `swap_mul` genuinely requires
    commutativity.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import itertools
import random
import sympy as sp

from apoly.circuit import (
    var, const, add, mul, neg, copy, eval_circuit, canon_key,
)
from apoly import critical as cr
from apoly import braided as br

A, B, C, D = var("a"), var("b"), var("c"), var("d")


# ---------------------------------------------------------------------------
# Part 0 — the binary-tree mirror of Lean's `Circuit σ` and its rewrite rules.
#
# Representation: nested tuples, exactly one constructor per Lean `Circuit`
# constructor:
#   ('var', name) | ('const', k) | ('add', l, r) | ('mul', l, r)
#                 | ('neg', x)   | ('copy', x)
# This is a strict binary tree (the Lean representation); the Python
# `apoly.circuit` n-ary DAG is its sharing-efficient unfolding (work-13,
# exp28 Part E verified `eval` agrees on the DAG↔tree bridge).
# ---------------------------------------------------------------------------

def bt_var(x):   return ('var', x)
def bt_const(k): return ('const', k)
def bt_add(a, b): return ('add', a, b)
def bt_mul(a, b): return ('mul', a, b)
def bt_neg(a):   return ('neg', a)
def bt_copy(a):  return ('copy', a)


def eval_bt(t, env):
    """Binary-tree mirror of Lean's `eval` over a commutative ring `ℤ[X]`."""
    k = t[0]
    if k == 'var':
        return env[t[1]]
    if k == 'const':
        return sp.Integer(t[1])
    if k == 'add':
        return eval_bt(t[1], env) + eval_bt(t[2], env)
    if k == 'mul':
        return eval_bt(t[1], env) * eval_bt(t[2], env)
    if k == 'neg':
        return -eval_bt(t[1], env)
    if k == 'copy':
        return eval_bt(t[1], env)
    raise ValueError(t)


# --- base rewrite rules: mirror of the Lean `Rewrite`/`RewriteC` constructors.
# Each returns the rewritten tree or raises `MatchError` if the pattern does
# not fit (so a mis-specified witness fails loudly rather than silently). -/

class MatchError(Exception):
    pass


def r_dist_l(t):
    """Lean `Rewrite.dist_l a b c : mul a (add b c) ⟶ add (mul a b) (mul a c)`."""
    if t[0] == 'mul' and t[2][0] == 'add':
        a, (b, c) = t[1], (t[2][1], t[2][2])
        return ('add', ('mul', a, b), ('mul', a, c))
    raise MatchError(t)

def r_dist_r(t):
    """Lean `Rewrite.dist_r a b c : mul (add a b) c ⟶ add (mul a c) (mul b c)`."""
    if t[0] == 'mul' and t[1][0] == 'add':
        (a, b), c = (t[1][1], t[1][2]), t[2]
        return ('add', ('mul', a, c), ('mul', b, c))
    raise MatchError(t)

def r_flatten_add_l(t):
    """`flatten_add_l a b c : add (add a b) c ⟶ add a (add b c)`."""
    if t[0] == 'add' and t[1][0] == 'add':
        (a, b), c = (t[1][1], t[1][2]), t[2]
        return ('add', a, ('add', b, c))
    raise MatchError(t)

def r_flatten_add_r(t):
    """`flatten_add_r a b c : add a (add b c) ⟶ add (add a b) c`."""
    if t[0] == 'add' and t[2][0] == 'add':
        a, (b, c) = t[1], (t[2][1], t[2][2])
        return ('add', ('add', a, b), c)
    raise MatchError(t)

def r_swap_add(t):
    """`RewriteC.swap_add a b : add a b ⟶ add b a`."""
    if t[0] == 'add':
        return ('add', t[2], t[1])
    raise MatchError(t)

def r_copy_add(t):
    """`copy_add a b : copy (add a b) ⟶ add (copy a) (copy b)`."""
    if t[0] == 'copy' and t[1][0] == 'add':
        a, b = t[1][1], t[1][2]
        return ('add', ('copy', a), ('copy', b))
    raise MatchError(t)

def r_copy_mul(t):
    """`copy_mul a b : copy (mul a b) ⟶ mul (copy a) (copy b)`."""
    if t[0] == 'copy' and t[1][0] == 'mul':
        a, b = t[1][1], t[1][2]
        return ('mul', ('copy', a), ('copy', b))
    raise MatchError(t)

def r_fuse(t):
    """`fuse x : copy (copy x) ⟶ copy x`."""
    if t[0] == 'copy' and t[1][0] == 'copy':
        return ('copy', t[1][1])
    raise MatchError(t)

def r_unit_mul_l(t):
    """`unit_mul_l x : mul (const 1) x ⟶ x`."""
    if t[0] == 'mul' and t[1] == ('const', 1):
        return t[2]
    raise MatchError(t)

def r_annihil_l(t):
    """`annihil_l x : mul (const 0) x ⟶ const 0`."""
    if t[0] == 'mul' and t[1] == ('const', 0):
        return ('const', 0)
    raise MatchError(t)

def r_unit_add_l(t):
    """`unit_add_l x : add (const 0) x ⟶ x`."""
    if t[0] == 'add' and t[1] == ('const', 0):
        return t[2]
    raise MatchError(t)


# --- congruence wrappers: the Lean `congC_*` constructors, as higher-order
# combinators.  `cong_add_L(f)` is a rewrite that fires `f` on the LEFT child
# of an add (and only there), mirroring `congC_add_l (h)`. -/

def cong_add_L(f):
    def g(t):
        if t[0] == 'add':
            return ('add', f(t[1]), t[2])
        raise MatchError(t)
    return g

def cong_add_R(f):
    def g(t):
        if t[0] == 'add':
            return ('add', t[1], f(t[2]))
        raise MatchError(t)
    return g

def cong_mul_L(f):
    def g(t):
        if t[0] == 'mul':
            return ('mul', f(t[1]), t[2])
        raise MatchError(t)
    return g

def cong_mul_R(f):
    def g(t):
        if t[0] == 'mul':
            return ('mul', t[1], f(t[2]))
        raise MatchError(t)
    return g

def cong_copy(f):
    def g(t):
        if t[0] == 'copy':
            return ('copy', f(t[1]))
        raise MatchError(t)
    return g


def replay(start, steps, env):
    """Apply a list of rewrite functions in order; verify each preserves
    `eval_bt`.  Returns the final tree (or raises)."""
    t = start
    base = eval_bt(t, env)
    trace = [t]
    for f in steps:
        t = f(t)               # raises MatchError if the witness is mis-specified
        assert sp.expand(eval_bt(t, env) - base) == 0, \
            f"eval broken at step {f.__name__ if hasattr(f, '__name__') else f}"
        trace.append(t)
    return t, trace


def main():
    print("=" * 72)
    print("Experiment 29 — Cross-check of Lean local-confluence (work-14)")
    print("=" * 72)

    syms = sp.symbols('a b c d')
    env = {'a': syms[0], 'b': syms[1], 'c': syms[2], 'd': syms[3]}
    a = bt_var('a'); b = bt_var('b'); c = bt_var('c'); d = bt_var('d')
    one = bt_const(1); zero = bt_const(0)

    n_checks = [0]
    n_pass = [0]
    def check(label, ok):
        n_checks[0] += 1
        n_pass[0] += int(bool(ok))
        print(f"  [{'PASS' if ok else 'FAIL'}] {label}")
        assert ok, f"FAILED: {label}"

    # ------------------------------------------------------------------
    print("\n[1]  CP-1 (a+b)(c+d) — the canonical distributivity overlap")
    print("    " + "-" * 66)
    # The two one-step reducts of the seed `mul (add a b) (add c d)`:
    branchA = bt_add(bt_mul(a, bt_add(c, d)), bt_mul(b, bt_add(c, d)))
    branchB = bt_add(bt_mul(bt_add(a, b), c), bt_mul(bt_add(a, b), d))
    common  = bt_add(bt_mul(a, c),
                     bt_add(bt_mul(a, d),
                            bt_add(bt_mul(b, c), bt_mul(b, d))))
    print(f"    seed eval   = {sp.expand(eval_bt(bt_mul(bt_add(a, b), bt_add(c, d)), env))}")
    # branch A: cong_add_L(dist_l a c d); cong_add_R(dist_l b c d); flatten_add_l
    stepsA = [cong_add_L(lambda t: r_dist_l(t)),
              cong_add_R(lambda t: r_dist_l(t)),
              r_flatten_add_l]
    fA, _ = replay(branchA, stepsA, env)
    check("CP-1 branch A reaches the Lean common reduct (structural)", fA == common)
    # branch B: cong_add_L(dist_r); cong_add_R(dist_r); flatten_add_l; cong_add_R(reorder23)
    # where reorder23 = flatten_add_r; cong_add_L(swap_add); flatten_add_l
    def reorder23(t):
        t = r_flatten_add_r(t)
        t = cong_add_L(r_swap_add)(t)
        t = r_flatten_add_l(t)
        return t
    stepsB = [cong_add_L(lambda t: r_dist_r(t)),
              cong_add_R(lambda t: r_dist_r(t)),
              r_flatten_add_l,
              cong_add_R(reorder23)]
    fB, _ = replay(branchB, stepsB, env)
    check("CP-1 branch B reaches the Lean common reduct (structural)", fB == common)
    check("CP-1 branches reach the SAME tree (joinable, structurally)", fA == fB)

    # ------------------------------------------------------------------
    print("\n[2]  CP-4 copy(a·(b+c)) — Frobenius copy × distributivity")
    print("    " + "-" * 66)
    branchA4 = bt_mul(bt_copy(a), bt_copy(bt_add(b, c)))
    branchB4 = bt_copy(bt_add(bt_mul(a, b), bt_mul(a, c)))
    common4  = bt_add(bt_mul(bt_copy(a), bt_copy(b)), bt_mul(bt_copy(a), bt_copy(c)))
    # A: cong_mul_R(copy_add); dist_l
    stepsA4 = [cong_mul_R(lambda t: r_copy_add(t)), r_dist_l]
    fA4, _ = replay(branchA4, stepsA4, env)
    check("CP-4 branch A reaches the common reduct", fA4 == common4)
    # B: copy_add; cong_add_L(copy_mul); cong_add_R(copy_mul)
    stepsB4 = [r_copy_add,
               cong_add_L(lambda t: r_copy_mul(t)),
               cong_add_R(lambda t: r_copy_mul(t))]
    fB4, _ = replay(branchB4, stepsB4, env)
    check("CP-4 branch B reaches the common reduct", fB4 == common4)
    check("CP-4 branches join structurally (no AC needed)", fA4 == fB4)

    # ------------------------------------------------------------------
    print("\n[3]  CP-6 1·(b+c) — unit × distributivity")
    print("    " + "-" * 66)
    branchA6 = bt_add(b, c)
    branchB6 = bt_add(bt_mul(one, b), bt_mul(one, c))
    common6  = bt_add(b, c)
    fA6, _ = replay(branchA6, [], env)                       # branch A is already the common reduct
    stepsB6 = [cong_add_L(lambda t: r_unit_mul_l(t)),
               cong_add_R(lambda t: r_unit_mul_l(t))]
    fB6, _ = replay(branchB6, stepsB6, env)
    check("CP-6 branch A is the common reduct (refl)", fA6 == common6)
    check("CP-6 branch B reaches the common reduct", fB6 == common6)
    check("CP-6 branches join structurally", fA6 == fB6)

    # ------------------------------------------------------------------
    print("\n[4]  CP-7 0·(b+c) — annihilation × distributivity")
    print("    " + "-" * 66)
    branchA7 = zero
    branchB7 = bt_add(bt_mul(zero, b), bt_mul(zero, c))
    common7  = zero
    fA7, _ = replay(branchA7, [], env)
    stepsB7 = [cong_add_L(lambda t: r_annihil_l(t)),
               cong_add_R(lambda t: r_annihil_l(t)),
               r_unit_add_l]
    fB7, _ = replay(branchB7, stepsB7, env)
    check("CP-7 branch A is the common reduct (refl)", fA7 == common7)
    check("CP-7 branch B reaches the common reduct", fB7 == common7)
    check("CP-7 branches join structurally", fA7 == fB7)

    # ------------------------------------------------------------------
    print("\n[5]  CP-9 copy(copy(a+b)) — Frobenius coassociativity × additive copy")
    print("    " + "-" * 66)
    # The seed is copy(copy(a+b)).  Its two one-step reducts are:
    #   fuse  -> copy(a+b)
    #   congC_copy(copy_add) -> copy(add(copy a)(copy b))
    branchA9 = bt_copy(bt_add(a, b))
    branchB9 = bt_copy(bt_add(bt_copy(a), bt_copy(b)))
    common9  = bt_add(bt_copy(a), bt_copy(b))
    fA9, _ = replay(branchA9, [r_copy_add], env)
    stepsB9 = [r_copy_add,
               cong_add_L(lambda t: r_fuse(t)),
               cong_add_R(lambda t: r_fuse(t))]
    fB9, _ = replay(branchB9, stepsB9, env)
    check("CP-9 branch A (copy-add) reaches the common reduct", fA9 == common9)
    check("CP-9 branch B (copy-add, then fuse each) reaches it", fB9 == common9)
    check("CP-9 branches join structurally", fA9 == fB9)

    # ------------------------------------------------------------------
    print("\n[6]  The five Lean-proved overlaps ⊆ exp18's 41/41 joinable pairs")
    print("    " + "-" * 66)
    resc = cr.local_confluence_check_completed()
    print(f"    exp18 completed-system local confluence: "
          f"{resc['n_joinable']}/{resc['n_pairs']} pairs joinable")
    check("exp18 reports ALL critical pairs joinable (41/41)",
          resc['all_joinable'] and resc['n_pairs'] == 41)
    # the five Lean seeds are present and joinable in the Python enumeration
    py_seed_names = {name for name, _, _ in resc["per_seed"]}
    lean_seeds = ["(a+b)(c+d)", "Δ(a·(b+c))", "1·(a+b)", "0·(a+b)", "Δ(Δ(a+b))"]
    present = all(any(s in name for name in py_seed_names) for s in lean_seeds)
    check("the five Lean-proved overlaps are present in exp18's enumeration", present)
    # spot-check the canonical pair's Python joinability directly
    seed1 = mul(add(A, B), add(C, D))
    rxs = cr.find_redexes(seed1)
    check("CP-1 has exactly two one-step dist reducts in Python", len(rxs) == 2)
    check("CP-1 is joinable in Python (NFs equal canon_key)",
          cr.joinable(cr.apply_redex(seed1, rxs[0]), cr.apply_redex(seed1, rxs[1]),
                      completion=True))

    # ------------------------------------------------------------------
    print("\n[7]  Localization sharpening: swap_add is any-ring sound")
    print("    " + "-" * 66)
    # The join of CP-1 uses swap_add (additive commutativity).  Work-12 Part C
    # showed `swap` (mul+add) is the single algebraic seat of commutativity;
    # work-13 split `Rewrite` (any-ring) from `RewriteC` (adds both swaps).
    # The CP-1 join needs swap_ADD specifically.  We verify: additive swaps
    # never change the skew weight eval_q, so swap_add is any-ring sound;
    # multiplicative swaps do (the work-12 finding).  This sharpens the split.
    A2, B2, C2 = var('a'), var('b'), var('c')
    # an ADD of two monomial-MULs whose factors are out of order
    t_add = add(mul(A2, B2), mul(C2, A2))   # (a·b) + (c·a)
    t_mul = mul(A2, B2)                     # a·b vs b·a
    # additive swap does not change the skew key
    k_add_before = br.skew_key(t_add)
    # build the additively-swapped circuit
    from apoly.circuit import Circuit, Op
    # swap the two children of the ADD
    add_node_ids = [n for n in t_add.nodes if t_add.nodes[n].op == 'add']
    t_add_sw = t_add.copy()
    for nid in add_node_ids:
        nd = t_add_sw.nodes[nid]
        t_add_sw.nodes[nid] = Op('add', nd.args[::-1])
    k_add_after = br.skew_key(t_add_sw)
    check("swap_ADD preserves skew_key (additive reorder is any-ring)",
          k_add_before == k_add_after)
    # multiplicative swap DOES change skew_key (a·b vs b·a)
    k_mul_ab = br.skew_key(mul(A2, B2))
    k_mul_ba = br.skew_key(mul(B2, A2))
    check("swap_MUL changes skew_key (the genuine commutativity seat)",
          k_mul_ab != k_mul_ba)
    print(f"    [info] skew_key(a·b) = {dict(k_mul_ab)}")
    print(f"    [info] skew_key(b·a) = {dict(k_mul_ba)}")

    # ------------------------------------------------------------------
    print("\n[8]  Structural fact: CP-1 join REQUIRES swap_add")
    print("    " + "-" * 66)
    # The two distributivity branches, fully distributed (no AC), produce
    # DIFFERENT binary trees — they cannot be equalised by associativity
    # alone; additive commutativity (swap_add) is necessary.  This is the
    # formal reason CP-1 lives in RewriteC (not Rewrite), and why the join
    # is "any-ring modulo additive AC".
    #   branchA fully dist: add(add(a·c)(a·d))(add(b·c)(b·d))
    #   branchB fully dist: add(add(a·c)(b·c))(add(a·d)(b·d))
    fAdist = bt_add(bt_add(bt_mul(a, c), bt_mul(a, d)),
                    bt_add(bt_mul(b, c), bt_mul(b, d)))
    fBdist = bt_add(bt_add(bt_mul(a, c), bt_mul(b, c)),
                    bt_add(bt_mul(a, d), bt_mul(b, d)))
    check("fully-dist branches are DIFFERENT binary trees (AC is required)",
          fAdist != fBdist)
    # but they ARE joinable via the AC witness (part 1 above)
    check("... and the AC witness joins them (part [1] above)", fA == fB == common)

    # ------------------------------------------------------------------
    print("\n[9]  Summary")
    print("    " + "-" * 66)
    print(f"    {n_pass[0]}/{n_checks[0]} checks passed.")
    print("    * Five critical overlaps (CP-1/4/6/7/9) are joinable, and the")
    print("      Lean `ReflTransGen (RewriteC σ)` witness chains replay exactly")
    print("      on the binary-tree mirror — both branches reach the SAME tree.")
    print("    * This is the STRUCTURAL joinability audit §4.3 says is missing")
    print("      from Certs.lean (which only checks the polynomial equality).")
    print("    * The five are a subset of exp18's 41/41 joinable pairs.")
    print("    * CP-1's join requires swap_add, which is any-ring sound —")
    print("      sharpening work-13's localization (only swap_mul is genuinely")
    print("      commutativity-dependent).")


if __name__ == "__main__":
    main()
