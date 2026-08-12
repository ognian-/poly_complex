"""Experiment 33 — Cross-check of the Lean augmented acyclicity / explicit
contracting homotopy (`env-lean/EnvLean/SquierGeneralAcyclic.lean`, work-18).

Work-17 (exp32) cross-checked the **π₁ / π₂ / dimension-unification** story:
the general simplicial identity `∂² = 0` on the augmented simplicial chain
complex `CAll σ` (the "easy" half of a chain complex, `im ∂ ⊆ ker ∂`), proved
via the cone recursion `∂(v :: rest) = [rest] − v · ∂(rest)` and the cone
identity `∂(v · w) = w − v · ∂(w)`.

Work-17 §6 named the natural sequel, **(7h): the augmented acyclicity — the
explicit contracting homotopy**.  The observation: the cone identity *is* the
contracting homotopy in algebraic form.  Fixing a base vertex `v₀` and setting
`h := prependV v₀` (cone on `v₀`), the cone identity rearranges to the **chain
contraction**

    ∂(h x) + h(∂ x) = x        for every chain x,

i.e. `∂ ∘ h + h ∘ ∂ = id` as linear maps.  This makes every cycle a boundary
(if `∂x = 0` then `x = ∂(h x)`), so combined with `∂² = 0` (work-17) it gives
**exactness** `ker ∂ = im ∂` — the augmented acyclicity: the reduced homology
of the free simplex vanishes in every degree.  No enumeration, no critical
pairs, no termination argument — purely the cone identity, one line of algebra.

Work-18 proves this in Lean:

    chainContraction_apply :  ∂(h x) + h(∂ x) = x          (pointwise)
    chainContraction        :  ∂ ∘ h + h ∘ ∂ = id           (linear-map form)
    ker_eq_range_sboundaryAll : ker ∂ = im ∂                (flat exactness)

and the degree-respecting avatar on the graded chain complex (work-17's
`CS n σ` / `upN`), transferred through the injective grade-embedding:

    coneHomotopyN v₀ : CS n σ →ₗ CS (n+1) σ                (degree-raising cone)
    chainContractionDChain_apply : ∂(h x) + h(∂ x) = x     (graded)
    sboundaryDChain_exact : ker ∂_{n+1} = im ∂_{n+2}       (per-degree exactness)

with concrete instances (`∂[v₀] = []`, the vertex cycle `[a]−[b] = ∂([v₀,a]−[v₀,b])`,
the triangle boundary `∂[a,b,c] = ∂(v₀ · ∂[a,b,c])`).

What this experiment checks (8 parts):

  [1] **The chain contraction `∂h + h∂ = id`** — for random chains of every
      dimension, `∂(h x) + h(∂ x) = x` over the free abelian group on circuits
      (the binary-tree mirror of Lean's `chainContraction_apply`).
  [2] **Every cycle is a boundary (ker ⊆ im)** — for random `x`, the chain
      `z := ∂x` is a cycle (∂² = 0), and the homotopy gives an EXPLICIT filling
      `∂(h z) = z` (no enumeration): the contracting homotopy constructs the
      preimage `h z`.
  [3] **Every boundary is a cycle (im ⊆ ker)** — `∂² = 0` (re-checked; the
      inclusion direction, work-17's `sboundaryAll_squared`).
  [4] **The augmented `(−1)`-cell** — `∂[v₀] = []`, and `[]` is itself a cycle
      filled by the homotopy (`∂(h []) = []`, i.e. `[] = ∂[v₀]`); the augmented
      identity makes the acyclicity uniform through the `(−1)`-layer.
  [5] **The graded chain contraction + per-degree exactness** — the degree-
      raising cone `h_n : CS n → CS (n+1)` satisfies `∂_{n+1}(h x) + h(∂_{n+1} x)
      = x` on graded chains, and every graded `(n+1)`-cycle is an `(n+2)`-boundary
      (mirror of Lean's `chainContractionDChain_apply` / `sboundaryDChain_exact`).
  [6] **Exactness is field-free** — `ker = im` holds over ℤ and over GF(2),
      GF(3), GF(5) (the identity is over the integers, hence over every field).
  [7] **Concrete instances of the chain contraction** — the empty / vertex /
      edge layers, the vertex-cycle-is-boundary `[a] − [b] = ∂(v₀·([a]−[b]))`,
      and the triangle-cycle-is-boundary `∂[a,b,c] = ∂(v₀ · ∂[a,b,c])`
      (term-for-term agreement, mirror of Lean's Instances appendix).
  [8] **The map-form identity** — `∂h + h∂` is literally the identity function
      on the whole chain space (verified on a large random sample of chains of
      mixed dimensions, including the degenerate / empty / point edge cases).
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import random
from collections import Counter


# ---------------------------------------------------------------------------
# The binary-tree mirror of Lean's `Circuit σ` (same as exp30/exp31/exp32).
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
# / `prependV` / `coneHomotopy` in SquierGeneral{,Acyclic}.lean).
#
#   A `Simplex σ` is a list of circuits `[v₀, …, vₙ]` of any length; the empty
#   list `[]` is the `(−1)`-simplex.  A chain is a `Counter` (a finsupp) keyed
#   by tuples of tree-tuples.
# ---------------------------------------------------------------------------

def prepend_chain(v, chain):
    """The cone operator `v · –`: prepend `v` to every simplex in a chain
    (mirror of Lean's `prependV` / `coneHomotopy`)."""
    out = Counter()
    for simplex, coeff in chain.items():
        out[(v,) + simplex] += coeff
    return Counter({k: val for k, val in out.items() if val != 0})


def cone_homotopy(v0, chain):
    """The contracting homotopy `h = cone on the base vertex v₀`
    (mirror of Lean's `coneHomotopy v₀ := prependV v₀`)."""
    return prepend_chain(v0, chain)


def simplexBoundary_rec(simplex):
    """The augmented simplicial boundary by the cone recursion (mirror of Lean's
    `simplexBoundary`):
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
# Random generators (same as exp32)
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


def rand_mixed_chain(rng, max_dim, n_terms, depth=2):
    """A random chain of simplices of MIXED dimensions (the flat `CAll σ`
    setting — the chain contraction holds on the whole un-graded group)."""
    out = Counter()
    for _ in range(n_terms):
        dim = rng.randint(0, max_dim)
        out[rand_simplex(rng, dim, depth)] += rng.choice([-2, -1, 1, 2, 3])
    return out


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
    print("Experiment 33 — Augmented acyclicity / explicit contracting homotopy")
    print("               cross-check (theory-1.md §14, §21.5; work-18)")
    print("=" * 72)

    a = bt_var('a'); b = bt_var('b'); c = bt_var('c')
    d = bt_var('d'); e = bt_var('e')
    v0 = bt_var('z')   # the fixed base vertex for the cone homotopy

    # ------------------------------------------------------------------
    print("\n[1]  The chain contraction  ∂(h x) + h(∂ x) = x   (flat)")
    print("    " + "-" * 66)
    # mixed-dimension chains (the flat CAll σ setting)
    rng = random.Random(3301)
    for trial_dim in range(0, 6):
        ok_all = True
        n_trials = 50
        for _ in range(n_trials):
            x = rand_chain(rng, trial_dim, 5, depth=2)
            lhs = chain_add(sboundaryAll(cone_homotopy(v0, x)),
                            cone_homotopy(v0, sboundaryAll(x)))
            if not chain_eq(lhs, x):
                ok_all = False
                break
        check(f"∂(h x) + h(∂ x) = x on {n_trials} random {trial_dim}-chains", ok_all)
    # mixed-dimension chain (the genuinely flat setting)
    ok_mixed = True
    for _ in range(60):
        x = rand_mixed_chain(rng, 5, 8, depth=2)
        lhs = chain_add(sboundaryAll(cone_homotopy(v0, x)),
                        cone_homotopy(v0, sboundaryAll(x)))
        if not chain_eq(lhs, x):
            ok_mixed = False
            break
    check("∂(h x) + h(∂ x) = x on 60 random mixed-dimension chains", ok_mixed)
    # degenerate / empty / point edge cases
    degen = Counter({(a, a, b, b, a): 1})
    check("∂(h x) + h(∂ x) = x on a degenerate 5-tuple",
          chain_eq(chain_add(sboundaryAll(cone_homotopy(v0, degen)),
                             cone_homotopy(v0, sboundaryAll(degen))), degen))
    check("∂(h x) + h(∂ x) = x on the empty chain (x = 0)",
          chain_eq(chain_add(sboundaryAll(cone_homotopy(v0, Counter())),
                             cone_homotopy(v0, sboundaryAll(Counter()))), Counter()))

    # ------------------------------------------------------------------
    print("\n[2]  Every cycle is a boundary (ker ⊆ im) — explicit filling")
    print("    " + "-" * 66)
    # For random x, z := ∂x is a cycle (∂²=0), and the homotopy fills it:
    #   ∂(h z) = z   (the contracting homotopy constructs the preimage h z).
    rng = random.Random(3302)
    for dim in range(0, 6):
        ok_all = True
        n_trials = 50
        for _ in range(n_trials):
            x = rand_chain(rng, dim, 5, depth=2)
            z = sboundaryAll(x)                       # a cycle (∂z = ∂²x = 0)
            filling = sboundaryAll(cone_homotopy(v0, z))   # the explicit preimage h z
            if not chain_eq(filling, z):
                ok_all = False
                break
        check(f"∂(∂x) is filled by the homotopy: ∂(h(∂x)) = ∂x "
              f"({n_trials} random {dim}-chains)", ok_all)
    # an arbitrary cycle (a vertex-chain summing to zero in the graded picture)
    # is a boundary: [a] − [b] = ∂(h([a] − [b]))
    vcycle = Counter({(a,): 1, (b,): -1})   # a 0-cycle
    check("∂(h([a] − [b])) = [a] − [b]  (vertex 0-cycle is a 1-boundary)",
          chain_eq(sboundaryAll(cone_homotopy(v0, vcycle)), vcycle))
    # an arbitrary higher cycle: a triangle boundary is a 2-boundary
    tri_cycle = simplexBoundary_rec((a, b, c))   # the 1-cycle ∂[a,b,c]
    check("∂(h(∂[a,b,c])) = ∂[a,b,c]  (triangle boundary is a 2-boundary)",
          chain_eq(sboundaryAll(cone_homotopy(v0, tri_cycle)), tri_cycle))

    # ------------------------------------------------------------------
    print("\n[3]  Every boundary is a cycle (im ⊆ ker) — ∂² = 0")
    print("    " + "-" * 66)
    rng = random.Random(3303)
    ok_all = True
    for dim in range(0, 6):
        for _ in range(30):
            x = rand_chain(rng, dim, 5, depth=2)
            if not chain_is_zero(sboundaryAll(sboundaryAll(x))):
                ok_all = False
                break
        if not ok_all:
            break
    check("∂(∂x) = 0 on random chains, all dims 0..5 (30 each)", ok_all)

    # ------------------------------------------------------------------
    print("\n[4]  The augmented (−1)-cell")
    print("    " + "-" * 66)
    # ∂[v₀] = []  (the augmented base case)
    check("∂[v₀] = []  (the augmented (−1)-cell)",
          chain_eq(simplexBoundary_rec((v0,)), Counter({(): 1})))
    # [] is itself a cycle (∂[] = 0)
    check("∂[] = 0", chain_eq(simplexBoundary_rec(()), Counter()))
    # [] is filled by the homotopy: ∂(h []) = ∂([v₀]) = []
    check("∂(h []) = []  (the (−1)-cell is a boundary, [] = ∂[v₀])",
          chain_eq(sboundaryAll(cone_homotopy(v0, Counter({(): 1}))),
                   Counter({(): 1})))
    # the chain contraction at the (−1)-cell: ∂(h []) + h(∂ []) = [] + h(0) = []
    check("chain contraction at []: ∂(h []) + h(∂ []) = []",
          chain_eq(chain_add(sboundaryAll(cone_homotopy(v0, Counter({(): 1}))),
                             cone_homotopy(v0, sboundaryAll(Counter({(): 1})))),
                   Counter({(): 1})))
    # the augmented acyclicity through the (−1) layer: ∂(h(x)) for a vertex 0-chain
    vchain = Counter({(a,): 1, (b,): 1, (c,): 1})   # vertex 0-chain
    z0 = sboundaryAll(vchain)                        # = [a]+[b]+[c] has no boundary -> ∂z0 in degree -1
    # z0 is a sum of (−1)-cells ([] , k times); ∂(h(z0)) = z0
    check("∂(h(∂([a]+[b]+[c]))) = ∂([a]+[b]+[c])  (augmented acyclicity)",
          chain_eq(sboundaryAll(cone_homotopy(v0, z0)), z0))

    # ------------------------------------------------------------------
    print("\n[5]  The graded chain contraction + per-degree exactness")
    print("    " + "-" * 66)
    # The degree-raising cone h_n : CS n → CS (n+1) is prepend v₀ (raises length
    # by 1).  The graded chain contraction holds on graded (n+1)-chains, and
    # every graded (n+1)-cycle is an (n+2)-boundary.
    rng = random.Random(3305)
    for n in range(0, 6):
        # graded chain contraction at degree n+1: for x a chain of (n+1)-simplices,
        # ∂(h x) + h(∂ x) = x  (h raises to (n+2)-simplices, ∂ lowers to n-simplices)
        ok_ct = True
        for _ in range(30):
            x = rand_chain(rng, n + 1, 5, depth=2)
            lhs = chain_add(sboundaryAll(cone_homotopy(v0, x)),
                            cone_homotopy(v0, sboundaryAll(x)))
            if not chain_eq(lhs, x):
                ok_ct = False
                break
        check(f"graded chain contraction at degree {n + 1}: "
              f"∂(h x) + h(∂ x) = x (30 trials)", ok_ct)
        # per-degree exactness: every graded (n+1)-cycle z is an (n+2)-boundary.
        # z = ∂x (x a chain of (n+2)-simplices) is a cycle; ∂(h z) = z fills it.
        ok_ex = True
        for _ in range(30):
            x = rand_chain(rng, n + 2, 5, depth=2)   # chain of (n+2)-simplices
            z = sboundaryAll(x)                       # a graded (n+1)-cycle
            if not chain_eq(sboundaryAll(cone_homotopy(v0, z)), z):
                ok_ex = False
                break
        check(f"per-degree exactness at degree {n + 1}: "
              f"∂(h z) = z for every (n+1)-cycle (30 trials)", ok_ex)
    # grade-preservation: the cone h raises length by exactly 1
    ok_grade = True
    for _ in range(50):
        dim = rng.randint(0, 5)
        s = rand_simplex(rng, dim, depth=2)
        for t in cone_homotopy(v0, Counter({s: 1})):
            if len(t) != dim + 2:   # prepend v₀ raises length from dim+1 to dim+2
                ok_grade = False
                break
        if not ok_grade:
            break
    check("h raises length by exactly 1 on 50 random simplices (grade-preservation)",
          ok_grade)

    # ------------------------------------------------------------------
    print("\n[6]  Exactness is field-free  (ℤ, GF(2), GF(3), GF(5))")
    print("    " + "-" * 66)
    rng = random.Random(3306)
    for p in [2, 3, 5]:
        ok_all = True
        for dim in range(0, 5):
            for _ in range(25):
                x = rand_chain(rng, dim, 4, depth=2)
                # ∂(h x) + h(∂ x) ≡ x  (mod p)
                lhs = chain_add(sboundaryAll(cone_homotopy(v0, x)),
                                cone_homotopy(v0, sboundaryAll(x)))
                if chain_mod(chain_sub(lhs, x), p) != Counter():
                    ok_all = False
                    break
            if not ok_all:
                break
        check(f"∂(h x) + h(∂ x) ≡ x  mod {p}  (all dims 0..4, 25 each)", ok_all)
        # ker ⊆ im over GF(p): ∂(h(∂x)) ≡ ∂x  (mod p)
        ok_ki = True
        for _ in range(50):
            x = rand_mixed_chain(rng, 4, 4, depth=2)
            z = sboundaryAll(x)
            if chain_mod(chain_sub(sboundaryAll(cone_homotopy(v0, z)), z), p) != Counter():
                ok_ki = False
                break
        check(f"ker ⊆ im over GF({p}): ∂(h(∂x)) ≡ ∂x  (50 trials)", ok_ki)
    # over ℤ (the original coefficients)
    ok_z = True
    for dim in range(0, 5):
        for _ in range(25):
            x = rand_chain(rng, dim, 4, depth=2)
            lhs = chain_add(sboundaryAll(cone_homotopy(v0, x)),
                            cone_homotopy(v0, sboundaryAll(x)))
            if not chain_eq(lhs, x):
                ok_z = False
                break
        if not ok_z:
            break
    check("∂(h x) + h(∂ x) = x over ℤ  (all dims 0..4, 25 each)", ok_z)

    # ------------------------------------------------------------------
    print("\n[7]  Concrete instances of the chain contraction")
    print("    " + "-" * 66)
    # the empty-simplex layer: ∂(h []) + h(∂ []) = ∂([v₀]) + 0 = []
    lhs = chain_add(sboundaryAll(cone_homotopy(v0, Counter({(): 1}))),
                    cone_homotopy(v0, sboundaryAll(Counter({(): 1}))))
    check("empty layer: ∂(h []) + h(∂ []) = []", chain_eq(lhs, Counter({(): 1})))
    # the vertex layer: ∂(h [a]) + h(∂[a]) = ∂([v₀,a]) + h([]) = ([a]−[v₀]) + [v₀] = [a]
    lhs = chain_add(sboundaryAll(cone_homotopy(v0, Counter({(a,): 1}))),
                    cone_homotopy(v0, sboundaryAll(Counter({(a,): 1}))))
    check("vertex layer: ∂(h [a]) + h(∂[a]) = [a]", chain_eq(lhs, Counter({(a,): 1})))
    # the edge layer: ∂(h [a,b]) + h(∂[a,b]) = [a,b]
    lhs = chain_add(sboundaryAll(cone_homotopy(v0, Counter({(a, b): 1}))),
                    cone_homotopy(v0, sboundaryAll(Counter({(a, b): 1}))))
    check("edge layer: ∂(h [a,b]) + h(∂[a,b]) = [a,b]", chain_eq(lhs, Counter({(a, b): 1})))
    # the vertex cycle [a] − [b] is a boundary: ∂(v₀·([a]−[b])) = [a] − [b]
    # term-for-term: ∂([v₀,a] − [v₀,b]) = ([a]−[v₀]) − ([b]−[v₀]) = [a] − [b]
    expected = Counter({(a,): 1, (b,): -1})
    check("vertex cycle: ∂(v₀·([a]−[b])) = [a] − [b]",
          chain_eq(sboundaryAll(cone_homotopy(v0, Counter({(a,): 1, (b,): -1}))),
                   expected))
    # the explicit preimage is [v₀,a] − [v₀,b]
    hpre = cone_homotopy(v0, Counter({(a,): 1, (b,): -1}))
    check("the explicit preimage of [a] − [b] is [v₀,a] − [v₀,b]",
          chain_eq(hpre, Counter({(v0, a): 1, (v0, b): -1})))
    # the triangle boundary is a 2-boundary: ∂(v₀·∂[a,b,c]) = ∂[a,b,c]
    tri = simplexBoundary_rec((a, b, c))
    check("triangle cycle: ∂(v₀·∂[a,b,c]) = ∂[a,b,c]",
          chain_eq(sboundaryAll(cone_homotopy(v0, tri)), tri))
    # the explicit preimage of the triangle boundary is v₀ · ∂[a,b,c]
    check("the explicit preimage of ∂[a,b,c] is v₀ · ∂[a,b,c]",
          chain_eq(cone_homotopy(v0, tri), prepend_chain(v0, tri)))

    # ------------------------------------------------------------------
    print("\n[8]  The map-form identity  ∂h + h∂ = id   (whole chain space)")
    print("    " + "-" * 66)
    # Verify that the linear map ∂h + h∂ is literally the identity, on a large
    # sample of chains of mixed dimensions (the genuinely flat setting) plus the
    # degenerate / empty / point / repeated-vertex edge cases.
    rng = random.Random(3308)
    ok_map = True
    n_trials = 200
    for _ in range(n_trials):
        x = rand_mixed_chain(rng, 6, 6, depth=2)
        lhs = chain_add(sboundaryAll(cone_homotopy(v0, x)),
                        cone_homotopy(v0, sboundaryAll(x)))
        if not chain_eq(lhs, x):
            ok_map = False
            break
    check(f"∂h + h∂ = id on {n_trials} random mixed-dimension chains", ok_map)
    # the homotopy at the zero chain
    check("∂h + h∂ = id at x = 0 (the zero chain)",
          chain_eq(chain_add(sboundaryAll(cone_homotopy(v0, Counter())),
                             cone_homotopy(v0, sboundaryAll(Counter()))), Counter()))
    # the homotopy is independent of which base vertex is chosen (the identity
    # ∂h + h∂ = id holds for ANY base vertex v₀)
    ok_any = True
    for _ in range(60):
        x = rand_mixed_chain(rng, 5, 5, depth=2)
        vrand = rand_tree(rng, 2)
        lhs = chain_add(sboundaryAll(cone_homotopy(vrand, x)),
                        cone_homotopy(vrand, sboundaryAll(x)))
        if not chain_eq(lhs, x):
            ok_any = False
            break
    check("∂h + h∂ = id for ANY base vertex v₀ (60 random (v₀, x) pairs)", ok_any)

    # ------------------------------------------------------------------
    print("\n" + "=" * 72)
    print(f"exp33: {n_pass[0]}/{n_checks[0]} checks passed.")
    print("=" * 72)
    if n_pass[0] != n_checks[0]:
        print("FAILED — see [FAIL] lines above.")
        sys.exit(1)
    print("\nWork-18 summary:")
    print("  * The contracting homotopy ∂h + h∂ = id holds (work-17's cone identity")
    print("    ∂(v·w) = w − v·∂w rearranged), for every chain and every base vertex.")
    print("  * Every cycle is a boundary (ker ⊆ im) — the homotopy constructs the")
    print("    explicit preimage h(z), no enumeration; combined with ∂² = 0 this")
    print("    gives ker = im, the augmented acyclicity.")
    print("  * The augmented (−1)-cell [] = ∂[v₀] is itself a boundary, so the")
    print("    acyclicity is uniform through the (−1)-layer (a point is contractible).")
    print("  * The graded chain contraction + per-degree exactness hold at every")
    print("    degree (mirror of Lean's chainContractionDChain_apply /")
    print("    sboundaryDChain_exact), the flat exactness transferred through upN.")
    print("  * Exactness is field-free (ℤ and every GF(p)).")
    print("  * Concrete instances: the empty / vertex / edge layers, the vertex")
    print("    cycle [a]−[b] = ∂([v₀,a]−[v₀,b]), and the triangle boundary.")
    print("  * The map-form ∂h + h∂ = id holds on the whole chain space, for any v₀.")


if __name__ == "__main__":
    main()
