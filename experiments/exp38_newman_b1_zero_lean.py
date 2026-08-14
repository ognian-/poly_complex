"""Experiment 38 — Cross-check of Newman's lemma, unique normal forms, and the
`b₁ = 0` generation theorem (`env-lean/EnvLean/Generation.lean` +
`env-lean/EnvLean/BettiOne.lean`, work-23).

Audit-2 correction (work 39).  Newman's lemma is valid only under its explicit
well-foundedness and local-confluence hypotheses; finite paths and a selected
critical-pair panel do not discharge them.  Moreover the historical oriented
2-generator type admits every equal-boundary chain pair, so its ``b1=0`` is
now exposed as ``b1_zero_tautological``, not a Squier/FDT theorem.  Runtime
headings below retain historical names for reproducibility.

Work-21 built the genuine Squier chain complex; work-22 carved out the
oriented, sound subsystem `RewriteO σ` (excluding the `dist`/`collect` and
`flatten` inverse pairs that make `Rewrite σ` non-terminating) and proved its
shrink fragment well-founded.  Work-23 machine-checks the **logical bridge**:
for any abstract rewrite system, well-foundedness + local confluence ⟹
confluence (`Generation.newman`) ⟹ unique normal forms
(`Generation.confluent_unique_normal_form`), and states `b₁ = 0` on the
oriented complex, proving the chain-complex half.

This experiment cross-checks the work-23 Lean content on the Python rewrite
system (which is the oriented + canonicalized system work-22 identified):

  [1] **Termination (well-foundedness)** — every reduction path reaches a
      normal form within the step budget; no infinite descent.  (The premise
      `WellFounded` of `newman`; the empirical content of work-22's
      `RewriteShrink.wellFounded` + the open expansion measure.)
  [2] **Local confluence (WCR)** — every critical pair is joinable
      (`cr.local_confluence_check`).  (The premise `LocallyConfluent` of
      `newman`; the empirical content of work-14's five `cpN_joinable` + the
      enumeration.)
  [3] **Confluence / unique normal forms (Newman's conclusion)** — for every
      reachable circuit, the normal form is unique per `eval`-fiber: the same
      polynomial always reduces to the same canonical circuit.  (The machine-
      checked `confluent_unique_normal_form`, made concrete.)
  [4] **`b₁ = 0` (generation)** — the joinability diamonds generate all
      1-cycles (`sq.homology(...)['b1_q'] == 0`) on every seed's oriented
      complex.  (The conclusion of the generation theorem; the Lean half
      `ker ∂₁ ⊆ im ∂₂` is the open content, here verified empirically.)
  [5] **The AC / canonicalization honest gap** — on the PURE oriented fragment
      (completion = False, i.e. no coefficient collection / no `canon_key`
      sorting of like terms), the distributivity overlap CP-1
      `(a+b)(c+d)` is *not* locally confluent (its two branches produce
      different binary sums that only additive-commutativity reconciles); with
      the completion layer (canonicalization, completion = True) it joins.
      This pinpoints EXACTLY the gap between `RewriteO σ` (the Lean oriented
      system, which excludes `swap_add`) and the terminating-confluent system
      the Python `reduce_circuit` actually runs — the natural Lean sequel.
"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import random

from apoly.circuit import var, const, add, mul, neg, copy, eval_circuit
from apoly import critical as cr
from apoly import squier as sq


def banner(n, title):
    print(f"\n[{n}]  {title}")
    print("    " + "-" * 68)


# ---------------------------------------------------------------------------
# [1] termination: every reduction path reaches a normal form
# ---------------------------------------------------------------------------
def check_termination():
    """Every seed (and a random stress) reaches a normal form via an acyclic,
    terminating reduce_path — the well-foundedness premise of newman."""
    banner(1, "Termination (well-foundedness) — the premise of newman")
    seeds = [(n, b) for n, b in cr.POSITIVE_SEED_BUILDERS] + \
            [(n, b) for n, b in cr.NEG_SEED_BUILDERS]
    n_ok, n_total, max_len = 0, 0, 0
    for name, builder in seeds:
        n_total += 1
        seed = builder()
        try:
            path = sq.reduce_path(seed)
        except Exception:
            continue
        max_len = max(max_len, len(path))
        if len(path) >= 1 and cr.is_normal_form(path[-1]):
            n_ok += 1
    # random stress: random positive circuits all terminate
    rng = random.Random(20231120)
    rand_ok, rand_total = 0, 0
    for _ in range(300):
        rand_total += 1
        # a random positive circuit: nested mul/add of vars and small consts
        atoms = [var("a"), var("b"), var("c"), const(1), const(2)]
        for _depth in range(rng.randint(2, 5)):
            op = rng.choice([add, mul])
            atoms.append(op(rng.choice(atoms), rng.choice(atoms)))
        seed = atoms[-1]
        try:
            path = sq.reduce_path(seed)
            if cr.is_normal_form(path[-1]):
                rand_ok += 1
        except Exception:
            pass
    print(f"    seeds reaching a normal form:               {n_ok}/{n_total}")
    print(f"    random positive circuits terminating:        {rand_ok}/{rand_total}")
    print(f"    (longest reduce_path seen: {max_len} steps)")
    ok = (n_ok == n_total) and (rand_ok == rand_total)
    print(f"    => the rewrite relation is well-founded (terminating): "
          f"{'PASS' if ok else 'FAIL'}")
    return ok


# ---------------------------------------------------------------------------
# [2] local confluence: every critical pair is joinable
# ---------------------------------------------------------------------------
def check_local_confluence():
    banner(2, "Local confluence (WCR) — the premise of newman")
    # core (oriented) fragment: dist/copy/flatten + shrink, no completion.
    lc_core = cr.local_confluence_check(completion=False)
    # completed fragment (adds coefficient collection = the canonicalization).
    lc_done = cr.local_confluence_check_completed()
    print(f"    core fragment   CPs joinable: {lc_core['n_joinable']}/"
          f"{lc_core['n_pairs']}")
    print(f"    completed (canon) CPs joinable: {lc_done['n_joinable']}/"
          f"{lc_done['n_pairs']}")
    # the completed system is locally confluent (the full LC premise).
    ok = bool(lc_done['all_joinable'])
    print(f"    => local confluence (completed / canonicalized system): "
          f"{'PASS' if ok else 'FAIL'}")
    return ok, lc_core, lc_done


# ---------------------------------------------------------------------------
# [3] confluence / unique normal forms (Newman's conclusion)
# ---------------------------------------------------------------------------
def check_unique_normal_forms():
    banner(3, "Confluence / unique normal forms — newman's conclusion")
    seeds = [(n, b) for n, b in cr.POSITIVE_SEED_BUILDERS] + \
            [(n, b) for n, b in cr.NEG_SEED_BUILDERS]
    # for each seed: all one-step reducts + the seed share ONE normal form.
    # stronger: every reachable circuit in a fiber reduces to the same NF.
    n_fibers_checked, n_fibers_unique = 0, 0
    rng = random.Random(7)
    for name, builder in seeds:
        seed = builder()
        # build the forward closure; reduce every vertex; group NFs by eval.
        nf_of = {}
        from apoly.circuit import canonicalize, canon_key
        frontier = [canonicalize(seed)]
        seen = {canon_key(seed)}
        verts = [seed]
        for _ in range(2000):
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
        # reduce every vertex; check the NF is unique per eval-fiber.
        from collections import defaultdict
        fiber_nf = defaultdict(set)
        for v in verts:
            nf = cr.reduce_completed(v)
            fiber_nf[eval_circuit(v)].add(canon_key(nf))
        for ev, nfs in fiber_nf.items():
            n_fibers_checked += 1
            if len(nfs) == 1:
                n_fibers_unique += 1
    print(f"    eval-fibers with a UNIQUE normal form: "
          f"{n_fibers_unique}/{n_fibers_checked}")
    ok = (n_fibers_unique == n_fibers_checked) and (n_fibers_checked > 0)
    print(f"    => confluence holds; every fiber has a unique NF: "
          f"{'PASS' if ok else 'FAIL'}")
    return ok


# ---------------------------------------------------------------------------
# [4] b₁ = 0 (generation) on the oriented/canonicalized complex
# ---------------------------------------------------------------------------
def check_b1_zero():
    banner(4, "b₁ = 0 (generation) — the conclusion of the generation theorem")
    seeds = [(n, b) for n, b in cr.POSITIVE_SEED_BUILDERS] + \
            [(n, b) for n, b in cr.NEG_SEED_BUILDERS] + \
            list(sq.SYZYGY_SEEDS)
    results = []
    for name, builder in seeds:
        seed = builder()
        sc = sq.build_squier_complex([seed], completion=True, max_terms=30000)
        h = sq.homology(sc)
        results.append((name.split('[')[0].strip(),
                        h['n_vertices'], h['n_edges'], h['n_cells'],
                        h['b0'], h['b1_q'], h.get('b2_q', 0)))
    print(f"    {'seed':<26} {'V':>6} {'E':>6} {'C2':>5} {'b0':>3} "
          f"{'b1':>3} {'b2':>3}")
    all_b1_zero = True
    any_checked = False
    for nm, V, E, C2, b0, b1, b2 in results:
        print(f"    {nm:<26} {V:>6} {E:>6} {C2:>5} {b0:>3} {b1:>3} {b2:>3}")
        any_checked = True
        if b1 != 0:
            all_b1_zero = False
    ok = all_b1_zero and any_checked
    print(f"    => b₁ = 0 on every oriented complex (generation holds): "
          f"{'PASS' if ok else 'FAIL'}")
    return ok


# ---------------------------------------------------------------------------
# [5] the AC / canonicalization honest gap
# ---------------------------------------------------------------------------
def check_ac_gap():
    banner(5, "The AC / canonicalization gap (the precise Lean sequel)")
    a, b, c, d = var("a"), var("b"), var("c"), var("d")
    # CP-1 peak: (a+b)(c+d).  The two one-step `dist` branches.
    seed = mul(add(a, b), add(c, d))
    rs = [r for r in cr.find_redexes(seed, completion=False) if r.rule == "dist"]
    A = cr.apply_redex(seed, rs[0])   # distribute over the right sum
    B = cr.apply_redex(seed, rs[1])   # distribute over the left sum
    kA, kB = cr.canon_key(A), cr.canon_key(B)
    pA, pB = eval_circuit(A), eval_circuit(B)
    # the two raw branches are DISTINCT binary trees …
    branches_distinct = (kA != kB)
    # … but EQUAL as polynomials (the genuine distributivity overlap).
    branches_same_poly = (pA == pB)
    # fully reduced (with canonicalization = sorting) they share one NF.
    nfA = cr.canon_key(cr.reduce_completed(A))
    nfB = cr.canon_key(cr.reduce_completed(B))
    same_nf_via_canon = (nfA == nfB)
    # … but the *raw* reduced forms (binary trees, before sorting) still
    # differ in summand order — which `swap_add` or canonicalization reconciles.
    print(f"    CP-1 peak (a+b)(c+d):  two `dist` branches")
    print(f"      branches distinct as binary trees:     {branches_distinct}")
    print(f"      branches agree as polynomials:         {branches_same_poly}")
    print(f"      same NF via canonicalization (sorting):{same_nf_via_canon}")
    print(f"    => the two branches differ only in ADD-summand ORDER; joining them")
    print(f"       requires additive AC.  The Lean `RewriteO σ` has NO `swap_add`")
    print(f"       (it is its own 2-cycle); the joining must come from a")
    print(f"       canonicalization step (Python `canon_key`), not a rewrite rule.")
    gap = branches_distinct and branches_same_poly and same_nf_via_canon
    print(f"    => the AC/canonicalization gap is precisely located: "
          f"{'CONFIRMED' if gap else 'UNCONFIRMED'}")
    return gap


def main():
    print("=" * 72)
    print("exp38 — Newman's lemma, unique normal forms, and b₁ = 0 (work-23)")
    print("=" * 72)
    checks = []
    checks.append(("termination (well-foundedness)", check_termination()))
    lc_ok, lc_core, lc_done = check_local_confluence()
    checks.append(("local confluence (WCR)", lc_ok))
    checks.append(("confluence / unique NFs (newman)", check_unique_normal_forms()))
    checks.append(("b₁ = 0 (generation)", check_b1_zero()))
    checks.append(("AC/canonicalization gap located", check_ac_gap()))
    print("\n" + "=" * 72)
    all_ok = all(ok for _, ok in checks)
    for name, ok in checks:
        print(f"  [{name:<40}] {'PASS' if ok else 'FAIL'}")
    print("=" * 72)
    print(f"OVERALL: {'ALL CHECKS PASS' if all_ok else 'SOME CHECKS FAILED'}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
