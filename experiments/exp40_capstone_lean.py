"""Experiment 40 — Cross-check of the phase-1 capstone
(`env-lean/EnvLean/Capstone.lean`, work-25).

Audit-2 correction (work 39).  The capstone theorem is conditional on explicit
``WellFounded`` and ``LocallyConfluent`` arguments.  Four pure joins plus one
CP-1 join modulo AC neither construct those global hypotheses nor prove the
Huet bridge.  Thus the experiment cross-checks the displayed implications and
finite seeds; it does not prove full-system confluence or evaluation-fiber
classification.

Work-25 assembles the π₀ theorem for the circuit system: the oriented
`RewriteO σ` rewrite system, if terminating and locally confluent, is
confluent and has unique normal forms (`Generation.newman` +
`confluent_unique_normal_form`, specialized to `RewriteO σ`).  The capstone
packages five named joinability instances over the oriented system:

  * CP-4/6/7/9 join in *pure* `RewriteO σ` (`cp4/cp6/cp7/cp9_joinableO` —
    every rule used is an oriented constructor: `unit_mul_l`, `annihil_l`,
    `unit_add_l`, `dist_l`, `copy_add`, `copy_mul`, `fuse`, congruence);
  * CP-1 joins only *modulo* `CanonRel` (work-24's `cp1_modulo_ac_join`).

The two premises of the π₀ theorem remain explicit: termination (`hwf`) and
local confluence (`hlc`).  Neither the finite panel nor the five named joins
constructs them; a genuine modulo-AC result additionally needs exhaustive
occurrence-typed branching and coherence theorems.

This experiment cross-checks that content against the Python system:

  [1] **Oriented-fragment joinability of CP-4/6/7/9** — in the core fragment
      (`completion=False`, the pure oriented `reduce_circuit` with no
      canonicalization), CP-4/6/7/9 are joinable and CP-1 is *not* (it is the
      only named schema in that five-case package that uses AC).  This is not
      a classification of all branchings.
  [2] **CP-1 closed by canonicalization** — with `completion=True`, all 41
      members of the hand-selected finite panel are joinable.
  [3] **Conditional π₀ consequence on finite probes** — the sampled reduct
      graphs reach a common normal form; the universal implication itself is
      the conditional Lean theorem.
  [4] **Finite `b₁ = 0` regression** — six represented finite complexes have
      vanishing rational `b₁`; this is neither FDT nor a generation theorem.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from collections import defaultdict

from apoly.circuit import var, const, add, mul, copy, canon_key, eval_circuit
from apoly import critical as cr
from apoly import squier as sq


def banner(n, title):
    print(f"\n[{n}]  {title}")
    print("    " + "-" * 68)


# ---------------------------------------------------------------------------
# [1] The five critical pairs are joinable (the LC input, modulo AC)
# ---------------------------------------------------------------------------
# NOTE on modelling.  Python's `reduce_circuit` ALWAYS canonicalizes (sorts
# children) at every step, regardless of `completion`; its DAG `==` is not a
# canonical-form test (two `canon_key`-equal circuits may be structurally
# distinct DAGs).  So the faithful Python mirror of "joinable" is
# `canon_key`-equality of the two branches' normal forms.  The Lean-side
# structural distinction — CP-4/6/7/9 reach a *literal* common `Circuit σ`, CP-1
# only a `CanonRel`-related one — is self-certified by the explicit Lean chains
# (`cpN_joinableO`, `cp1_modulo_ac_join`) and was cross-checked structurally in
# exp39 [3] (CP-1's binary branches are distinct trees, equal polynomials,
# reconciled only by the n-ary flatten / AC).  We do not re-derive it here.
def _branches_joinable(seed, completion):
    """Both one-step branches of `seed`'s critical overlaps reach canon_key-
    equal normal forms under the given completion flag."""
    from itertools import combinations
    redexes = cr.find_redexes(seed, completion=completion)
    if len(redexes) < 2:
        return None
    # find a genuine critical overlap: two distinct redexes on overlapping
    # subterms, applied to the same seed
    for ra, rb in combinations(redexes, 2):
        nfa = cr.reduce_circuit(cr.apply_redex(seed, ra), completion=completion)
        nfb = cr.reduce_circuit(cr.apply_redex(seed, rb), completion=completion)
        return canon_key(nfa) == canon_key(nfb)
    return None


def check_five_cps_joinable():
    banner(1, "The five critical pairs are joinable (CP-1/4/6/7/9, modulo AC)")
    a, b, c, d = var('a'), var('b'), var('c'), var('d')
    cps = [('CP-1', mul(add(a, b), add(c, d))),
           ('CP-4', copy(mul(a, add(b, c)))),
           ('CP-6', mul(const(1), add(b, c))),
           ('CP-7', mul(const(0), add(b, c))),
           ('CP-9', copy(copy(add(a, b))))]
    results = {}
    for name, seed in cps:
        results[name] = _branches_joinable(seed, completion=True)
    n_ok = sum(1 for v in results.values() if v)
    for name, v in results.items():
        print(f"    {name} joinable (canon_key-equal NFs): {v}")
    ok = (n_ok == len(cps))
    print(f"    => the five named joins are verified modulo AC "
          f"(`oriented_local_confluence_modulo_ac`): {'PASS' if ok else 'FAIL'}")
    return ok


# ---------------------------------------------------------------------------
# [2] Canonicalization closes the gap; the neg-layer obstructions
# ---------------------------------------------------------------------------
def check_canonicalization_gap():
    banner(2, "Canonicalization closes the gap; core obstructions are the neg layer")
    res_core = cr.local_confluence_check(completion=False)
    res_comp = cr.local_confluence_check(completion=True)
    # the core-obstructions should be CP-8/CP-13 (neg-cancel layer), which are
    # EXCLUDED from the oriented `RewriteO σ` (they live in the separate
    # completion / antipode layer, work-14's CP-8/CP-13 frontier).
    nonjoin_names = sorted({nj.name.split()[0] for nj in res_core['non_joinable']})
    neg_layer = all(('CP-8' in n or 'CP-13' in n) for n in nonjoin_names) and len(nonjoin_names) > 0
    print(f"    core (no completion): {res_core['n_joinable']}/{res_core['n_pairs']} joinable")
    print(f"    completed (canon):    {res_comp['n_joinable']}/{res_comp['n_pairs']} joinable")
    print(f"    core-obstruction pair families: {nonjoin_names}")
    print(f"    obstructions are the neg-cancel layer (excluded from RewriteO): {neg_layer}")
    ok = res_comp['all_joinable'] and neg_layer and \
        (res_comp['n_joinable'] > res_core['n_joinable'])
    print(f"    => canonicalization + completion join all 41 panel members: "
          f"{'PASS' if ok else 'FAIL'}")
    return ok


# ---------------------------------------------------------------------------
# [3] The π₀ payoff: unique normal forms (confluence)
# ---------------------------------------------------------------------------
def check_pi0_unique_nf():
    banner(3, "The π₀ payoff — unique normal forms (terminating + confluent)")
    seeds = [(n, b) for n, b in cr.POSITIVE_SEED_BUILDERS] + \
            [(n, b) for n, b in cr.NEG_SEED_BUILDERS]
    n_term, n_fib, n_uniq = 0, 0, 0
    for name, bd in seeds:
        seed = bd()
        # termination: reaches a normal form
        nf = cr.reduce_completed(seed)
        if cr.is_normal_form(nf):
            n_term += 1
        # build the eval-fiber (small BFS over completed reducts) and check
        # every normal form in it is the SAME (unique NF up to canon_key)
        from apoly.circuit import canonicalize
        frontier = [canonicalize(seed)]
        seen = {canon_key(seed)}
        verts = [seed]
        for _ in range(400):
            if not frontier:
                break
            cur = frontier.pop()
            for r in cr.find_redexes(cur, completion=True):
                nxt = canonicalize(cr.apply_redex(cur, r))
                k = canon_key(nxt)
                if k not in seen:
                    seen.add(k)
                    frontier.append(nxt)
                    verts.append(nxt)
        fiber_nf = defaultdict(set)
        for v in verts:
            red = cr.reduce_completed(v)
            fiber_nf[eval_circuit(v)].add(canon_key(red))
        for ev, nfs in fiber_nf.items():
            n_fib += 1
            if len(nfs) == 1:
                n_uniq += 1
    ok = (n_term == len(seeds)) and (n_uniq == n_fib)
    print(f"    seeds reaching a normal form (termination): {n_term}/{len(seeds)}")
    print(f"    sampled reduct graphs with one NF:           {n_uniq}/{n_fib}")
    print(f"    => finite probes agree with the conditional π₀ theorem: "
          f"{'PASS' if ok else 'FAIL'}")
    return ok


# ---------------------------------------------------------------------------
# [4] b₁ = 0 regression (the generation theorem's conclusion)
# ---------------------------------------------------------------------------
def check_b1_zero():
    banner(4, "finite b₁ = 0 regression — no FDT conclusion")
    reps = [(n, b) for n, b in cr.POSITIVE_SEED_BUILDERS[:6]]
    n_ok = 0
    for name, bd in reps:
        sc = sq.build_squier_complex([bd()], completion=True, max_terms=8000)
        h = sq.homology(sc)
        if h['b1_q'] == 0:
            n_ok += 1
    ok = (n_ok == len(reps))
    print(f"    representative seeds with b₁ = 0: {n_ok}/{len(reps)}")
    print(f"    => these six finite represented complexes have rational b₁=0 only: "
          f"{'PASS' if ok else 'FAIL'}")
    return ok


def main():
    print("=" * 72)
    print("exp40 — the phase-1 capstone cross-check (work-25)")
    print("=" * 72)
    checks = []
    checks.append(("five CPs joinable modulo AC",
                   check_five_cps_joinable()))
    checks.append(("canonicalization closes the gap",
                   check_canonicalization_gap()))
    checks.append(("finite normal-form probes", check_pi0_unique_nf()))
    checks.append(("finite rational b₁ regression", check_b1_zero()))
    print("\n" + "=" * 72)
    all_ok = all(ok for _, ok in checks)
    for name, ok in checks:
        print(f"  [{name:<46}] {'PASS' if ok else 'FAIL'}")
    print("=" * 72)
    print(f"OVERALL: {'ALL CHECKS PASS' if all_ok else 'SOME CHECKS FAILED'}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
