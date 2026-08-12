"""Experiment 34 — Cross-check of the Lean augmented `(−1)`-resolution /
augmentation layer (`env-lean/EnvLean/SquierGeneralAugmented.lean`, work-19).

Work-18 cross-checked the **explicit contracting homotopy** on the augmented
simplicial chain complex `CAll σ` (`∂(h x) + h(∂ x) = x`), deriving the
**per-degree exactness** `ker ∂_{n+1} = im ∂_{n+2}` at every *positive* degree —
reduced `H̃_n = 0` for `n ≥ 1`.

Work-18 §6 item (7i) named the natural sequel: the **augmentation layer** that
completes the per-degree exactness to the full augmented acyclicity through the
`(−1)`-cell.  Work-19 proves this in Lean:

    aug : CS 0 σ →ₗ[ℤ] ℤ                              (the augmentation, [a] ↦ 1)
    coneHomotopyM1 v₀ : ℤ →ₗ[ℤ] CS 0 σ              (the degree-(−1) cone, k ↦ k·[v₀])
    chainContraction_degree0_apply :
        ∂₁(h₀ x) + h_{-1}(aug x) = x                  (the degree-0 chain contraction)
    aug_sboundaryDChain : aug (sboundaryDChain y) = 0  (aug vanishes on boundaries)
    ker_aug_eq_range_sboundaryDChain : ker ε = im ∂₁   (exactness at CS 0, reduced H̃_0 = 0)
    surjective_aug : Function.Surjective aug           (exactness at ℤ, reduced H̃_{-1} = 0)
    augmented_resolution_per_degree_exact :            (the full augmented acyclicity,
        range aug = ⊤  ∧  ker aug = im ∂₁  ∧  ∀ n, ker ∂_{n+1} = im ∂_{n+2})

i.e. the augmented resolution

    … → CS 2 --∂₂→ CS 1 --∂₁→ CS 0 --ε→ ℤ → 0

is exact at every term, giving reduced `H̃_n(CAll σ) = 0` for *every* `n ≥ -1`,
the homological avatar of "the free simplex on all circuits is contractible".
Work-19 also packages the augmented resolution as a Mathlib
`ChainComplex (ModuleCat ℤ) ℕ` (`augmentedChainComplex`), with the
`ChainComplex.of` chain-complex condition `∂² = 0` (`augmentedSq`).

What this experiment checks (8 parts):

  [1] **The augmentation `aug`** — `aug([a]) = 1`, `aug` is the total coefficient
      of a 0-chain; a 0-cycle `[a] − [b]` has `aug = 0`.
  [2] **The degree-`0` chain contraction** — `∂₁(h₀ x) + h_{-1}(aug x) = x` on
      random 0-chains (mirror of Lean's `chainContraction_degree0_apply`).
  [3] **Exactness at `CS 0` (ker ε = im ∂₁)** — every augmentation-zero 0-chain
      is a 1-boundary (the explicit preimage `h₀ x`), and every 1-boundary has
      augmentation zero (reduced `H̃_0 = 0`).
  [4] **Surjectivity of `aug` (exactness at `ℤ`)** — `aug` hits every integer,
      with the explicit section `coneHomotopyM1` (`aug(k·[v₀]) = k`); reduced
      `H̃_{-1} = 0`.
  [5] **The degree-`(−1)` cone is a section of `aug`** —
      `aug(coneHomotopyM1 v₀ k) = k` (split surjectivity).
  [6] **The full reduced homology vanishes** — combining the per-degree
      exactness (work-18, `n ≥ 1`) with the augmentation layer (work-19,
      `n = 0` and `n = -1`): `H̃_n = 0` for every `n ≥ -1`.
  [7] **Concrete instances** — `aug([a]) = 1`, `aug([a] − [b]) = 0`,
      `aug(∂[a,b]) = 0`, the degree-0 chain contraction at a vertex / 0-cycle,
      the explicit filling `[a] − [b] = ∂₁([v₀,a] − [v₀,b])`, `aug([v₀]) = 1`
      (term-for-term agreement, mirror of Lean's `Instances` appendix).
  [8] **The augmentation is field-free** — `ker ε = im ∂₁` holds over ℤ and over
      GF(2), GF(3), GF(5) (the identities are over the integers).
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import random
from collections import Counter


# ---------------------------------------------------------------------------
# The binary-tree mirror of Lean's `Circuit σ` (same as exp30/exp31/exp32/exp33).
# ---------------------------------------------------------------------------
def bt_var(x):     return ('var', x)
def bt_const(k):   return ('const', k)
def bt_add(a, b):  return ('add', a, b)
def bt_mul(a, b):  return ('mul', a, b)
def bt_neg(a):     return ('neg', a)
def bt_copy(a):    return ('copy', a)


# ---------------------------------------------------------------------------
# The augmented simplicial chain complex on binary-tree circuits
# (mirror of Lean's `Simplex σ` / `CAll σ` / `simplexBoundary` / `sboundaryAll`
# / `prependV` / `coneHomotopy` / `coneHomotopyM1` / `aug`
# in SquierGeneral{,Acyclic,Augmented}.lean).
# ---------------------------------------------------------------------------

def prepend_chain(v, chain):
    """The cone operator `v · –`: prepend `v` to every simplex in a chain
    (mirror of Lean's `prependV` / `coneHomotopy`)."""
    out = Counter()
    for simplex, coeff in chain.items():
        out[(v,) + simplex] += coeff
    return Counter({k: val for k, val in out.items() if val != 0})


def cone_homotopy(v0, chain):
    """The flat contracting homotopy `h = cone on v₀`
    (mirror of Lean's `coneHomotopy v₀ := prependV v₀`)."""
    return prepend_chain(v0, chain)


def simplexBoundary_rec(simplex):
    """The augmented simplicial boundary by the cone recursion
    (mirror of Lean's `simplexBoundary`):
        ∂[]      = 0
        ∂(v::rest) = single(rest) − v · ∂(rest)"""
    if not simplex:
        return Counter()
    v = simplex[0]
    rest = simplex[1:]
    out = Counter()
    out[rest] += 1
    for s, c in prepend_chain(v, simplexBoundary_rec(rest)).items():
        out[s] -= c
    return Counter({k: val for k, val in out.items() if val != 0})


def sboundaryAll(chain):
    """`∂` extended linearly to a chain (mirror of Lean's `sboundaryAll`)."""
    out = Counter()
    for simplex, coeff in chain.items():
        for s, c in simplexBoundary_rec(simplex).items():
            out[s] += coeff * c
    return Counter({k: val for k, val in out.items() if val != 0})


def chain_add(c1, c2):
    out = Counter(c1)
    out.update(c2)
    return Counter({k: v for k, v in out.items() if v != 0})


def chain_sub(c1, c2):
    out = Counter(c1)
    out.subtract(c2)
    return Counter({k: v for k, v in out.items() if v != 0})


def chain_eq(c1, c2):
    d1 = Counter({k: v for k, v in c1.items() if v != 0})
    d2 = Counter({k: v for k, v in c2.items() if v != 0})
    return d1 == d2


def chain_is_zero(chain):
    return all(v == 0 for v in chain.values())


def chain_mod(chain, p):
    out = Counter()
    for k, v in chain.items():
        m = v % p
        if m != 0:
            out[k] = m
    return out


# ---------------------------------------------------------------------------
# THE AUGMENTATION LAYER (mirror of work-19's `aug` / `coneHomotopyM1`).
#
#   aug : CS 0 σ →ₗ[ℤ] ℤ   sends every 0-simplex [a] to 1, extended linearly —
#   so aug(Σ kᵢ [aᵢ]) = Σ kᵢ (the total coefficient).  We compute it as the
#   sum of the coefficients of a chain (the augmentation is well-defined on any
#   chain; on a 0-chain it is the Lean `aug`).
# ---------------------------------------------------------------------------
def aug(chain):
    """The augmentation `ε`: the total coefficient of the chain
    (mirror of Lean's `aug : CS 0 σ →ₗ[ℤ] ℤ`)."""
    return sum(chain.values())


def cone_homotopy_m1(v0, k):
    """The degree-(−1) cone homotopy `h_{-1} : ℤ → CS 0 σ`, `k ↦ k · [v₀]`
    (mirror of Lean's `coneHomotopyM1 v₀`)."""
    if k == 0:
        return Counter()
    return Counter({(v0,): k})


def grade_filter(chain, dim):
    """The degree-`dim` piece of a chain: simplices of length `dim + 1`
    (mirror of the grade-embedding `upN`'s image / the `CS dim σ` piece)."""
    out = Counter()
    for simplex, coeff in chain.items():
        if len(simplex) == dim + 1:
            out[simplex] += coeff
    return Counter({k: v for k, v in out.items() if v != 0})


# ---------------------------------------------------------------------------
# Random generators (same as exp32/exp33)
# ---------------------------------------------------------------------------
def rand_tree(rng, depth):
    if depth == 0:
        return rng.choice([bt_var(rng.choice('abcdef')), bt_const(rng.randint(0, 3))])
    op = rng.choice(['add', 'mul', 'neg', 'copy', 'leaf'])
    if op == 'leaf':
        return rand_tree(rng, 0)
    if op == 'neg':
        return bt_neg(rand_tree(rng, depth - 1))
    if op == 'copy':
        return bt_copy(rand_tree(rng, depth - 1))
    return (op, rand_tree(rng, depth - 1), rand_tree(rng, depth - 1))


def rand_simplex(rng, dim, depth=2):
    return tuple(rand_tree(rng, depth) for _ in range(dim + 1))


def rand_chain(rng, dim, n_terms, depth=2):
    out = Counter()
    for _ in range(n_terms):
        out[rand_simplex(rng, dim, depth)] += rng.choice([-2, -1, 1, 2, 3])
    return out


def rand_0cycle(rng, n_terms, depth=2):
    """A random 0-chain with augmentation zero (a 0-cycle): a sum of vertices
    whose coefficients sum to 0."""
    out = Counter()
    coeff = 0
    for _ in range(n_terms):
        c = rng.choice([-2, -1, 1, 2])
        out[rand_simplex(rng, 0, depth)] += c
        coeff += c
    # balance: add the negation of the running total to one vertex
    if coeff != 0:
        out[rand_simplex(rng, 0, depth)] += -coeff
    return Counter({k: v for k, v in out.items() if v != 0})


# ---------------------------------------------------------------------------
# Harness
# ---------------------------------------------------------------------------
n_pass = [0]
n_checks = [0]


def check(label, ok, detail=""):
    n_checks[0] += 1
    mark = "[PASS]" if ok else "[FAIL]"
    if ok:
        n_pass[0] += 1
    print(f"  {mark} {label}" + (f"   {detail}" if detail else ""))
    if not ok:
        print(f"        !!! expected True, got {ok}")


def main():
    print("=" * 72)
    print("Experiment 34 — Augmented (−1)-resolution / augmentation layer")
    print("               cross-check (theory-1.md §4.3, §14; work-19)")
    print("=" * 72)

    a = bt_var('a'); b = bt_var('b'); c = bt_var('c'); dd = bt_var('d')
    v0 = bt_var('z')   # the fixed base vertex for the cone homotopy

    # ------------------------------------------------------------------
    print("\n[1]  The augmentation  aug : CS 0 σ →ₗ[ℤ] ℤ")
    print("    " + "-" * 66)
    # aug([a]) = 1  (every vertex augments to the unit)
    check("aug([a]) = 1", aug(Counter({(a,): 1})) == 1)
    check("aug([b]) = 1", aug(Counter({(b,): 1})) == 1)
    check("aug([a] − [b]) = 0  (a 0-cycle has augmentation zero)",
          aug(chain_sub(Counter({(a,): 1}), Counter({(b,): 1}))) == 0)
    check("aug(2·[a] − 3·[b] + [c]) = 0  iff the coefficients sum to 0",
          aug(Counter({(a,): 2, (b,): -3, (c,): 1})) == 0)
    check("aug(2·[a] + 3·[b]) = 5  (augmentation = total coefficient)",
          aug(Counter({(a,): 2, (b,): 3})) == 5)
    # aug is linear: aug(x + y) = aug(x) + aug(y), aug(k·x) = k·aug(x)
    rng = random.Random(3401)
    ok_lin = True
    for _ in range(60):
        x = rand_chain(rng, 0, 3, depth=2)
        y = rand_chain(rng, 0, 3, depth=2)
        k = rng.choice([-3, -1, 2, 4])
        if aug(chain_add(x, y)) != aug(x) + aug(y):
            ok_lin = False; break
        if aug(Counter({s: k * v for s, v in x.items()})) != k * aug(x):
            ok_lin = False; break
    check("aug is ℤ-linear on random 0-chains (60 trials)", ok_lin)

    # ------------------------------------------------------------------
    print("\n[2]  The degree-0 chain contraction  ∂₁(h₀ x) + h_{-1}(aug x) = x")
    print("    " + "-" * 66)
    # The degree-0 cone h₀ = cone on v₀ (CS 0 → CS 1); the degree-(−1) cone
    # h_{-1} = coneHomotopyM1 (ℤ → CS 0).  For every 0-chain x:
    #     ∂₁(h₀ x) + h_{-1}(aug x) = x
    rng = random.Random(3402)
    for n_terms in [1, 2, 3, 5]:
        ok_all = True
        n_trials = 50
        for _ in range(n_trials):
            x = rand_chain(rng, 0, n_terms, depth=2)
            h0x = cone_homotopy(v0, x)                       # h₀ x : CS 1 σ
            d1_h0x = sboundaryAll(h0x)                        # ∂₁(h₀ x) : CS 0 σ
            hm1_augx = cone_homotopy_m1(v0, aug(x))           # h_{-1}(aug x) : CS 0 σ
            lhs = chain_add(grade_filter(d1_h0x, 0), hm1_augx)
            if not chain_eq(lhs, x):
                ok_all = False
                break
        check(f"∂₁(h₀ x) + h_{-1}(aug x) = x on {n_trials} random "
              f"{n_terms}-term 0-chains", ok_all)
    # the degenerate / single-vertex / zero edge cases
    check("∂₁(h₀ [a]) + h_{-1}(aug[a]) = [a]  (single vertex)",
          chain_eq(chain_add(grade_filter(sboundaryAll(cone_homotopy(v0, Counter({(a,): 1}))), 0),
                             cone_homotopy_m1(v0, aug(Counter({(a,): 1})))),
                   Counter({(a,): 1})))
    check("∂₁(h₀ x) + h_{-1}(aug x) = x at x = 0 (the zero 0-chain)",
          chain_eq(chain_add(grade_filter(sboundaryAll(cone_homotopy(v0, Counter())), 0),
                             cone_homotopy_m1(v0, 0)), Counter()))

    # ------------------------------------------------------------------
    print("\n[3]  Exactness at CS 0:  ker ε = im ∂₁  (reduced H̃_0 = 0)")
    print("    " + "-" * 66)
    # (a) every 1-boundary has augmentation zero:  aug(∂₁ y) = 0
    rng = random.Random(3403)
    ok_aug_bound = True
    for _ in range(80):
        y = rand_chain(rng, 1, 4, depth=2)                    # a random 1-chain
        d1y = grade_filter(sboundaryAll(y), 0)                # ∂₁ y : CS 0 σ
        if aug(d1y) != 0:
            ok_aug_bound = False
            break
    check("aug(∂₁ y) = 0  for 80 random 1-chains (im ∂₁ ⊆ ker ε)", ok_aug_bound)
    # (b) every augmentation-zero 0-chain is a 1-boundary:  if aug(x) = 0 then
    #     x = ∂₁(h₀ x)  (the degree-0 chain contraction with aug x = 0)
    rng = random.Random(3404)
    ok_ker_im = True
    for _ in range(80):
        x = rand_0cycle(rng, 4, depth=2)                      # a random aug-zero 0-chain
        if aug(x) != 0:                                        # sanity: it is a 0-cycle
            ok_ker_im = False; break
        filling = grade_filter(sboundaryAll(cone_homotopy(v0, x)), 0)  # ∂₁(h₀ x)
        if not chain_eq(filling, x):
            ok_ker_im = False
            break
    check("aug-zero 0-chain is a 1-boundary: x = ∂₁(h₀ x) (ker ε ⊆ im ∂₁, "
          "80 trials)", ok_ker_im)
    # (c) the explicit preimage of the canonical 0-cycle [a] − [b]
    vcycle = Counter({(a,): 1, (b,): -1})
    filling_v = grade_filter(sboundaryAll(cone_homotopy(v0, vcycle)), 0)
    check("∂₁([v₀,a] − [v₀,b]) = [a] − [b]  (the explicit filling)",
          chain_eq(filling_v, vcycle))
    # the preimage really is [v₀,a] − [v₀,b]
    expected_preimage = Counter({(v0, a): 1, (v0, b): -1})
    check("the explicit preimage of [a] − [b] is [v₀,a] − [v₀,b]",
          chain_eq(cone_homotopy(v0, vcycle), expected_preimage))

    # ------------------------------------------------------------------
    print("\n[4]  Surjectivity of aug (exactness at ℤ, reduced H̃_{-1} = 0)")
    print("    " + "-" * 66)
    # aug hits every integer:  aug(k · [v₀]) = k
    ok_surj = True
    for k in range(-5, 6):
        if aug(cone_homotopy_m1(v0, k)) != k:
            ok_surj = False; break
    check("aug(k · [v₀]) = k  for k = −5..5 (aug is surjective)", ok_surj)
    check("aug([v₀]) = 1  (the unit witness)", aug(Counter({(v0,): 1})) == 1)
    check("aug(−3 · [v₀]) = −3", aug(cone_homotopy_m1(v0, -3)) == -3)

    # ------------------------------------------------------------------
    print("\n[5]  The degree-(−1) cone is a section of aug")
    print("    " + "-" * 66)
    # aug ∘ coneHomotopyM1 = id : aug(coneHomotopyM1 v₀ k) = k
    rng = random.Random(3405)
    ok_sect = True
    for _ in range(40):
        k = rng.randint(-20, 20)
        if aug(cone_homotopy_m1(v0, k)) != k:
            ok_sect = False; break
    check("aug(coneHomotopyM1 v₀ k) = k  (split surjectivity, 40 trials)", ok_sect)
    check("coneHomotopyM1 v₀ 0 = 0  (the zero map at k = 0)",
          chain_is_zero(cone_homotopy_m1(v0, 0)))

    # ------------------------------------------------------------------
    print("\n[6]  The full reduced homology vanishes:  H̃_n = 0  for n ≥ -1")
    print("    " + "-" * 66)
    # n = -1:  exactness at ℤ — aug is surjective (checked in [4])
    # n = 0:   exactness at CS 0 — ker ε = im ∂₁ (checked in [3])
    # n ≥ 1:   exactness at CS n — ker ∂_{n} = im ∂_{n+1} (work-18 / exp33)
    #          re-checked here: every n-cycle z (∂z = 0) is an (n+1)-boundary.
    rng = random.Random(3406)
    for n in range(1, 6):
        ok_n = True
        n_trials = 40
        for _ in range(n_trials):
            # an n-cycle: z = ∂(random (n+1)-chain)  (automatically ∂z = ∂² = 0)
            y = rand_chain(rng, n + 1, 4, depth=2)
            z = grade_filter(sboundaryAll(y), n)
            if not chain_is_zero(z):    # non-trivial cycle
                filling = grade_filter(sboundaryAll(cone_homotopy(v0, z)), n)
                if not chain_eq(filling, z):
                    ok_n = False; break
        check(f"H̃_{n} = 0: every {n}-cycle is an (n+1)-boundary "
              f"({n_trials} trials)", ok_n)
    # the augmented acyclicity: the (−1)-cell [] is a boundary ([v₀] → [])
    check("H̃_{-1} = 0: [] is a boundary (∂[v₀] = [])",
          chain_eq(simplexBoundary_rec((v0,)), Counter({(): 1})))
    # ∂² = 0 at every degree (the inclusion direction, work-17)
    ok_sq = True
    for dim in range(0, 6):
        for _ in range(25):
            x = rand_chain(rng, dim, 4, depth=2)
            if not chain_is_zero(sboundaryAll(sboundaryAll(x))):
                ok_sq = False; break
        if not ok_sq:
            break
    check("∂² = 0 on random chains, all dims 0..5 (25 each) "
          "(the inclusion direction)", ok_sq)

    # ------------------------------------------------------------------
    print("\n[7]  Concrete instances (mirror of Lean's Instances appendix)")
    print("    " + "-" * 66)
    # aug([a]) = 1
    check("aug([a]) = 1", aug(Counter({(a,): 1})) == 1)
    # a 0-cycle has augmentation zero: aug([a] − [b]) = 0
    check("aug([a] − [b]) = 0",
          aug(chain_sub(Counter({(a,): 1}), Counter({(b,): 1}))) == 0)
    # the boundary of an edge is augmentation-zero: aug(∂[a,b]) = 0
    check("aug(∂[a,b]) = 0", aug(simplexBoundary_rec((a, b))) == 0)
    # the degree-0 chain contraction at a vertex:
    #   ∂₁(h₀ [a]) + h_{-1}(aug[a]) = ([a] − [v₀]) + [v₀] = [a]
    check("degree-0 chain contraction at [a]: ∂₁(h₀ [a]) + h_{-1}(aug[a]) = [a]",
          chain_eq(chain_add(grade_filter(sboundaryAll(cone_homotopy(v0, Counter({(a,): 1}))), 0),
                             cone_homotopy_m1(v0, aug(Counter({(a,): 1})))),
                   Counter({(a,): 1})))
    # the degree-0 chain contraction at a 0-cycle:
    #   ∂₁(h₀ ([a] − [b])) + h_{-1}(aug([a] − [b])) = ∂₁([v₀,a] − [v₀,b]) + 0
    vcycle = Counter({(a,): 1, (b,): -1})
    check("degree-0 chain contraction at [a] − [b]: recovers [a] − [b]",
          chain_eq(chain_add(grade_filter(sboundaryAll(cone_homotopy(v0, vcycle)), 0),
                             cone_homotopy_m1(v0, aug(vcycle))), vcycle))
    # the explicit filling of the 0-cycle [a] − [b]:
    #   ∂₁([v₀,a] − [v₀,b]) = ([a] − [v₀]) − ([b] − [v₀]) = [a] − [b]
    check("the 0-cycle [a] − [b] is filled by ∂₁([v₀,a] − [v₀,b])",
          chain_eq(grade_filter(sboundaryAll(cone_homotopy(v0, vcycle)), 0), vcycle))
    # aug hits 1: aug([v₀]) = 1
    check("aug([v₀]) = 1  (the surjectivity witness)", aug(Counter({(v0,): 1})) == 1)

    # ------------------------------------------------------------------
    print("\n[8]  The augmentation is field-free (ker ε = im ∂₁ over ℤ, GF(p))")
    print("    " + "-" * 66)
    # the degree-0 chain contraction holds over ℤ and modulo p
    rng = random.Random(3408)
    for p in [0, 2, 3, 5]:    # p = 0 means over ℤ
        ok_cc = True
        for _ in range(50):
            x = rand_chain(rng, 0, 4, depth=2)
            if p != 0:
                x = chain_mod(x, p)
            h0x = cone_homotopy(v0, x)
            d1_h0x = grade_filter(sboundaryAll(h0x), 0)
            hm1_augx = cone_homotopy_m1(v0, aug(x))
            if p != 0:
                d1_h0x = chain_mod(d1_h0x, p)
                hm1_augx = chain_mod(hm1_augx, p)
            lhs = chain_add(d1_h0x, hm1_augx)
            if p != 0:
                lhs = chain_mod(lhs, p)
            if not chain_eq(lhs, x):
                ok_cc = False; break
        check(f"∂₁(h₀ x) + h_{{-1}}(aug x) ≡ x  "
              f"{'mod ' + str(p) if p != 0 else 'over ℤ'} (50 trials)", ok_cc)
    # ker ε ⊆ im ∂₁ over GF(p): every aug-zero 0-chain is a 1-boundary
    for p in [2, 3, 5]:
        ok_ker = True
        for _ in range(50):
            x = rand_0cycle(rng, 4, depth=2)
            x = chain_mod(x, p)
            filling = grade_filter(sboundaryAll(cone_homotopy(v0, x)), 0)
            filling = chain_mod(filling, p)
            if not chain_eq(filling, x):
                ok_ker = False; break
        check(f"ker ε ⊆ im ∂₁ over GF({p}): aug-zero 0-chain is a "
              f"1-boundary (50 trials)", ok_ker)

    # ------------------------------------------------------------------
    print("\n" + "=" * 72)
    print(f"  SUMMARY: {n_pass[0]}/{n_checks[0]} checks passed")
    print("=" * 72)
    return 0 if n_pass[0] == n_checks[0] else 1


if __name__ == "__main__":
    sys.exit(main())
