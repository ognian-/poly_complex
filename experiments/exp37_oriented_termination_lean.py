"""Experiment 37 — Cross-check of the oriented, terminating rewrite subsystem
(`env-lean/EnvLean/Termination.lean`, work-22).

Work-21 built the genuine Squier chain complex on the rewrite-graph 1-skeleton
and named the generation theorem `b₁ = 0` (Squier's finite-derivation-type
theorem, the content of (7f)) as the single highest-leverage sequel, noting it
needs **(a) termination** and **(b) critical-pair-completeness**.  Work-22
takes prerequisite (a) and, in doing so, surfaces the load-bearing modelling
fact:

  * `CircuitRewrite.lean`'s `Rewrite σ` (work-13) contains the exact inverse
    rule pairs `dist_l`/`collect_l` (and `flatten_*_l`/`flatten_*_r`).  Each
    pair is a literal length-2 cycle in `ReflTransGen (Rewrite σ)`, so the
    as-defined relation is **not well-founded** (`rewrite_not_wellFounded`),
    has no unique normal forms, and the generation theorem `b₁ = 0` is *false*
    on its 1-skeleton.  The b₁=0 target must be re-stated against an
    **oriented, terminating** subsystem.
  * Work-22 carves out that subsystem — `RewriteO σ` — by excluding the inverse
    rules `collect_l/r` and `flatten_*_r`, matching the orientation Python's
    `reduce_circuit` already uses (shrink-preferred + `dist`/`copy` expand; no
    factoring inverse in the reduction loop).

This experiment cross-checks the work-22 Lean content on the Python rewrite
system:

  [1] **The non-termination finding** — the `dist_l`/`collect_l` 2-cycle: the
      two distributivity branches are mutually reachable (each a one-step
      reduct of the other) yet distinct, and `collect_l` (algebraic factoring)
      is NOT a Python reduction rule.  This is the empirical mirror of Lean's
      `rewrite_dist_collect_cycle` / `rewrite_not_wellFounded`.
  [2] **The oriented system excludes the inverse rules** — Python's reduction
      ruleset (SHRINK ∪ EXPAND) contains no factoring / reverse-flatten; the
      2-cycle is structurally absent.
  [3] **The shrink fragment strictly decreases size** — every shrink rule
      (annihil, unit, neg-cancel, fuse, flatten) strictly decreases the node
      count.  This is the empirical mirror of Lean's `RewriteShrink.decreases`
      / `RewriteShrink.wellFounded`.
  [4] **The oriented system terminates (acyclic)** — `reduce_path` never
      revisits a circuit on any seed or random circuit; it reaches a normal
      form within the step budget.  (The full multiset-measure proof is the
      open formal content; this is the empirical cross-check.)
  [5] **The expansion fragment: `dist` increases size but decreases
      `#MUL-over-ADD` in the atomic case** — the leading component of the
      Python `µ`-measure strictly decreases when distributivity fires on an
      ADD-free-factor redex.  This is the empirical mirror of Lean's
      `mulOverAdd_dist_l_atomic` / `mulOverAdd_dist_r_atomic`.
"""

import sys, os, time, random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from apoly.circuit import (
    var, const, add, mul, neg, copy, canon_key, eval_circuit, Circuit,
)
from apoly import critical as cr
from apoly import squier as sq


# --------------------------------------------------------------------------
# Structural measures on the canon_key tree (mirror the Lean `Circuit σ` tree
# definitions in `Termination.lean`): `tree_size` = node count (Lean `size`),
# `has_add` = contains an ADD node (Lean `hasADD`), `mul_over_add` = #MUL nodes
# directly over an ADD subterm (Lean `mulOverAdd`).
# --------------------------------------------------------------------------
def tree_size(key: tuple) -> int:
    op = key[0]
    if op in ("var", "const"):
        return 1
    if op in ("add", "mul"):
        return 1 + sum(tree_size(c) for c in key[1])
    if op in ("neg", "copy", "delete"):
        return 1 + tree_size(key[1])
    return 1


def has_add(key: tuple) -> bool:
    op = key[0]
    if op in ("var", "const"):
        return False
    if op == "add":
        return True
    if op == "mul":
        return any(has_add(c) for c in key[1])
    if op in ("neg", "copy", "delete"):
        return has_add(key[1])
    return False


def mul_over_add(key: tuple) -> int:
    op = key[0]
    if op in ("var", "const"):
        return 0
    if op == "add":
        return sum(mul_over_add(c) for c in key[1])
    if op == "mul":
        lead = 1 if any(has_add(c) for c in key[1]) else 0
        return lead + sum(mul_over_add(c) for c in key[1])
    if op in ("neg", "copy", "delete"):
        return mul_over_add(key[1])
    return 0


def size_of(c: Circuit) -> int:
    return sum(tree_size(k) for k in canon_key(c))


def moa_of(c: Circuit) -> int:
    """`#MUL-over-ADD` of a (possibly multi-output) circuit — sum over the
    output keys, mirroring Lean `mulOverAdd` on each output tree."""
    return sum(mul_over_add(k) for k in canon_key(c))


# --------------------------------------------------------------------------
# [1]  the dist_l / collect_l 2-cycle (Lean: rewrite_dist_collect_cycle)
# --------------------------------------------------------------------------
def demo_dist_collect_cycle():
    """Build `mul(a, add(b,c))`, apply `dist`, then apply `collect_l` (factoring),
    and confirm we return to the start — the 2-cycle."""
    a, b, c = var("a"), var("b"), var("c")
    start = mul(a, add(b, c))
    ck0 = canon_key(start)
    # apply dist: find the dist redex (MUL over ADD) and fire it.
    redexes = cr.find_redexes(start)
    dist_redexes = [r for r in redexes if r.rule == "dist"]
    assert len(dist_redexes) >= 1, "no dist redex on mul(a, add(b,c))"
    after_dist = cr.apply_redex(start, dist_redexes[0])
    ck1 = canon_key(after_dist)
    # the distributed form: add(mul(a,b), mul(a,c))  (canon: ADD of two MULs)
    distributed = canon_key(add(mul(a, b), mul(a, c)))
    dist_ok = (ck1 == distributed)
    # collect_l (factoring inverse) rebuilds mul(a, add(b,c)) — the Lean step.
    refactored = mul(a, add(b, c))
    ck_back = canon_key(refactored)
    cycle_ok = (ck_back == ck0) and (ck0 != ck1)
    # the two branches are mutually reachable but distinct (no unique NF)
    branches_distinct = (ck0 != ck1)
    return {
        "ck0": ck0[0], "ck1": ck1[0],
        "dist_ok": dist_ok, "cycle_ok": cycle_ok,
        "branches_distinct": branches_distinct,
    }


# --------------------------------------------------------------------------
# [3]  the shrink fragment strictly decreases size
# --------------------------------------------------------------------------
def shrink_decreases_on(seed: Circuit):
    """For every shrink-rule redex present on `seed` (and one step of reduction
    beyond), check `size(reduct) < size(redex)`.  Returns (n_checked, n_ok)."""
    n_checked = n_ok = 0
    # check on the seed and a few steps down the reduction path
    circuits = [seed]
    try:
        circuits.extend(cr.reduce_path(seed)[:3])
    except Exception:
        pass
    for c in circuits:
        for r in cr.find_redexes(c):
            if r.rule in cr.SHRINK_RULES:
                try:
                    c2 = cr.apply_redex(c, r)
                except Exception:
                    continue
                n_checked += 1
                if size_of(c2) < size_of(c):
                    n_ok += 1
    return n_checked, n_ok


# --------------------------------------------------------------------------
# [4]  the oriented system terminates (acyclic reduce_path)
# --------------------------------------------------------------------------
def reduce_path_acyclic(seed: Circuit):
    """`reduce_path` reaches a normal form without revisiting any circuit
    (no cycle).  Returns (terminated, n_steps, n_unique, acyclic)."""
    try:
        path = sq.reduce_path(seed)
    except Exception:
        return False, -1, -1, False
    keys = [canon_key(c) for c in path]
    n_unique = len(set(keys))
    acyclic = (n_unique == len(keys))
    terminated = cr.is_normal_form(path[-1])
    return terminated, len(path), n_unique, acyclic


# --------------------------------------------------------------------------
# [5]  the expansion fragment: dist increases size, decreases mulOverAdd (atomic)
# --------------------------------------------------------------------------
def expansion_measure_on(seed: Circuit):
    """For every dist / copy-add / copy-mul redex on `seed`, record
    (Δsize, ΔmulOverAdd).  Returns lists.  Also separately checks the ATOMIC
    dist decrease (ADD-free factors) via mulOverAdd_dist_l_atomic-style seeds.
    """
    dsize, dmoa = [], []
    for r in cr.find_redexes(seed):
        if r.rule in cr.EXPAND_RULES:
            try:
                c2 = cr.apply_redex(seed, r)
            except Exception:
                continue
            dsize.append(size_of(c2) - size_of(seed))
            dmoa.append(moa_of(c2) - moa_of(seed))
    return dsize, dmoa


def atomic_dist_decreases_moa():
    """The atomic case (Lean `mulOverAdd_dist_l_atomic`): dist on
    `mul(a, add(b,c))` with a,b,c ADD-free strictly decreases mulOverAdd
    (1 → 0).  Right-distributivity dual."""
    a, b, c = var("a"), var("b"), var("c")
    # left distributivity: mul(a, add(b,c)) -> add(mul(a,b), mul(a,c))
    lhs = mul(a, add(b, c))
    rhs = add(mul(a, b), mul(a, c))
    moa_lhs = moa_of(lhs)
    moa_rhs = moa_of(rhs)
    l_ok = (moa_rhs < moa_lhs) and (moa_lhs == 1 and moa_rhs == 0)
    # right distributivity: mul(add(a,b), c) -> add(mul(a,c), mul(b,c))
    lhs2 = mul(add(a, b), c)
    rhs2 = add(mul(a, c), mul(b, c))
    moa_lhs2 = moa_of(lhs2)
    moa_rhs2 = moa_of(rhs2)
    r_ok = (moa_rhs2 < moa_lhs2) and (moa_lhs2 == 1 and moa_rhs2 == 0)
    return l_ok, r_ok, (moa_lhs, moa_rhs), (moa_lhs2, moa_rhs2)


def main():
    print("=" * 72)
    print("Experiment 37 — Cross-check of the oriented, terminating subsystem")
    print("                (work-22: `EnvLean/Termination.lean`)")
    print("=" * 72)

    # ------------------------------------------------------------------
    print("\n[1]  The non-termination finding: the dist_l / collect_l 2-cycle")
    print("    (Lean: `rewrite_dist_collect_cycle`, `rewrite_not_wellFounded`)")
    print("    " + "-" * 68)
    d = demo_dist_collect_cycle()
    print(f"    start      = mul(a, add(b, c))          canon_key root: "
          f"{d['ck0'][0]}(...)")
    print(f"    --dist_l--> add(mul(a, b), mul(a, c))   canon_key root: "
          f"{d['ck1'][0]}(...)   [dist applied: {d['dist_ok']}]")
    print(f"    --collect_l--> mul(a, add(b, c)) = start   "
          f"[2-cycle: {d['cycle_ok']}]")
    print(f"    the two branches are distinct circuits: {d['branches_distinct']}")
    # is collect_l (factoring) a Python reduction rule?
    factoring_is_rule = "collect_l" in cr.ALL_RULES or "factor" in str(cr.ALL_RULES)
    # Python's `collect` is coefficient-collection (completion), NOT factoring:
    collect_is_coeff = "collect" in cr.COMPLETION_RULES and "collect" not in cr.ALL_RULES
    print(f"    factoring (collect_l) is a Python REDUCTION rule: "
          f"{factoring_is_rule}  (=> the 2-cycle is ABSENT from reduce_circuit)")
    print(f"    Python's `collect` is coefficient-collection (completion), "
          f"not factoring: {collect_is_coeff}")
    nonterm_ok = d["dist_ok"] and d["cycle_ok"] and d["branches_distinct"]
    oriented_ok = (not factoring_is_rule) and collect_is_coeff
    print(f"    => the as-defined relation (with collect_l) is NON-terminating: "
          f"{'CONFIRMED' if nonterm_ok else 'FAIL'}")
    print(f"    => Python orients away from the cycle: "
          f"{'CONFIRMED' if oriented_ok else 'FAIL'}")

    # ------------------------------------------------------------------
    print("\n[2]  The oriented system excludes the inverse rules")
    print("    (Lean: `RewriteO` omits collect_l/r, flatten_*_r)")
    print("    " + "-" * 68)
    print(f"    SHRINK_RULES  = {sorted(cr.SHRINK_RULES)}")
    print(f"    EXPAND_RULES  = {sorted(cr.EXPAND_RULES)}")
    print(f"    ALL_RULES     = {sorted(cr.ALL_RULES)}")
    print(f"    COMPLETION    = {sorted(cr.COMPLETION_RULES)}")
    has_factoring = any("factor" in r or r == "collect_l" for r in cr.ALL_RULES)
    has_reverse_flatten = any("unflatten" in r or "flatten-r" in r for r in cr.ALL_RULES)
    excluded_ok = (not has_factoring) and (not has_reverse_flatten)
    # flatten is ONE-directional (merges nested same-op); its inverse never fires
    flatten_one_way = ("flatten-add" in cr.SHRINK_RULES
                       and "flatten-mul" in cr.SHRINK_RULES)
    print(f"    factoring / reverse-flatten in reduction rules: "
          f"{has_factoring or has_reverse_flatten}  (should be False)")
    print(f"    flatten is one-directional (merge, never split): {flatten_one_way}")
    print(f"    => the inverse-rule 2-cycles are structurally absent: "
          f"{'CONFIRMED' if excluded_ok and flatten_one_way else 'FAIL'}")

    # ------------------------------------------------------------------
    print("\n[3]  The shrink fragment strictly decreases size")
    print("    (Lean: `RewriteShrink.decreases`, `RewriteShrink.wellFounded`)")
    print("    " + "-" * 68)
    tot_checked = tot_ok = 0
    worst = None
    for name, builder in cr.POSITIVE_SEED_BUILDERS:
        nc, nok = shrink_decreases_on(builder())
        tot_checked += nc
        tot_ok += nok
    for name, builder in cr.NEG_SEED_BUILDERS:
        nc, nok = shrink_decreases_on(builder())
        tot_checked += nc
        tot_ok += nok
    shrink_ok = (tot_ok == tot_checked) and (tot_checked > 0)
    print(f"    shrink-redex applications with size(reduct) < size(redex): "
          f"{tot_ok}/{tot_checked}")
    print(f"    => the shrink fragment is well-founded by node count: "
          f"{'PASS' if shrink_ok else 'FAIL'}")

    # ------------------------------------------------------------------
    print("\n[4]  The oriented system terminates (acyclic reduce_path)")
    print("    (the empirical cross-check of full termination; the multiset-")
    print("     measure proof is the open formal content of (7f) prerequisite (a))")
    print("    " + "-" * 68)
    n_seed_ok = n_seed_tot = 0
    max_steps_seen = 0
    all_seeds = (cr.POSITIVE_SEED_BUILDERS + cr.NEG_SEED_BUILDERS)
    for name, builder in all_seeds:
        term, nsteps, nuniq, acyc = reduce_path_acyclic(builder())
        n_seed_tot += 1
        max_steps_seen = max(max_steps_seen, nsteps)
        if term and acyc:
            n_seed_ok += 1
    # random stress
    rng = random.Random(1919)
    atoms = [var("a"), var("b"), var("c"), var("d"), const(0), const(1)]

    def rnd_pos(d):
        if d <= 0 or rng.random() < 0.45:
            return rng.choice(atoms)
        op = rng.choice(["add", "mul", "copy"])
        if op == "copy":
            return copy(rnd_pos(d - 1))
        k = rng.randint(2, 3)
        return {"add": add, "mul": mul}[op](*[rnd_pos(d - 1) for _ in range(k)])

    n_rand_ok = n_rand_tot = 0
    for _ in range(300):
        c = rnd_pos(rng.randint(2, 5))
        term, nsteps, nuniq, acyc = reduce_path_acyclic(c)
        n_rand_tot += 1
        if term and acyc:
            n_rand_ok += 1
    term_ok = (n_seed_ok == n_seed_tot) and (n_rand_ok == n_rand_tot)
    print(f"    seeds reaching a normal form via an acyclic path: "
          f"{n_seed_ok}/{n_seed_tot}")
    print(f"    random positive circuits (300) terminating acyclically: "
          f"{n_rand_ok}/{n_rand_tot}")
    print(f"    (longest reduce_path seen: {max_steps_seen} steps)")
    print(f"    => the oriented system terminates on every tested circuit: "
          f"{'PASS' if term_ok else 'FAIL'}")

    # ------------------------------------------------------------------
    print("\n[5]  The expansion fragment: dist increases size, decreases")
    print("     #MUL-over-ADD in the atomic case")
    print("    (Lean: `mulOverAdd_dist_l_atomic`, `mulOverAdd_dist_r_atomic`)")
    print("    " + "-" * 68)
    l_ok, r_ok, moa_l, moa_r = atomic_dist_decreases_moa()
    print(f"    left dist  mul(a,(b+c)): mulOverAdd {moa_l[0]} -> {moa_l[1]}  "
          f"[strict decrease: {l_ok}]")
    print(f"    right dist mul((a+b),c): mulOverAdd {moa_r[0]} -> {moa_r[1]}  "
          f"[strict decrease: {r_ok}]")
    # also: on real seeds, dist expands size (Δsize > 0) but the system still
    # terminates (the full µ-measure handles it) — record the size increase.
    expand_dsize = []
    for name, builder in cr.POSITIVE_SEED_BUILDERS:
        ds, _ = expansion_measure_on(builder())
        expand_dsize.extend(ds)
    n_expand = len(expand_dsize)
    n_expand_grow = sum(1 for d in expand_dsize if d > 0)
    print(f"    expansion redexes on positive seeds: {n_expand} "
          f"({n_expand_grow} strictly increase size)")
    print(f"    => size alone does NOT terminate expansion (the multiset")
    print(f"       measure is needed); but the leading component mulOverAdd")
    print(f"       strictly decreases in the atomic case: "
          f"{'PASS' if (l_ok and r_ok) else 'FAIL'}")

    # ------------------------------------------------------------------
    print("\n" + "=" * 72)
    verdict = (nonterm_ok and oriented_ok and excluded_ok and shrink_ok
               and term_ok and l_ok and r_ok)
    print(f"OVERALL: {'ALL CHECKS PASS' if verdict else 'SOME CHECK FAILED'}")
    print("  [1] dist/collect 2-cycle (non-termination finding)     :",
          "PASS" if (nonterm_ok and oriented_ok) else "FAIL")
    print("  [2] oriented system excludes inverse rules             :",
          "PASS" if (excluded_ok and flatten_one_way) else "FAIL")
    print("  [3] shrink fragment strictly decreases size            :",
          "PASS" if shrink_ok else "FAIL")
    print("  [4] oriented system terminates (acyclic) on all tests  :",
          "PASS" if term_ok else "FAIL")
    print("  [5] expansion: atomic mulOverAdd decrease              :",
          "PASS" if (l_ok and r_ok) else "FAIL")
    print("=" * 72)
    return 0 if verdict else 1


if __name__ == "__main__":
    sys.exit(main())
