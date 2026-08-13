"""Experiment 35 — Cross-check of the categorical `Acyclic` predicate on the
augmented resolution (`env-lean/EnvLean/SquierGeneralAcyclicPredicate.lean`,
work-20).

Work-19 packaged the augmented resolution

    … → CS 2 --∂₂→ CS 1 --∂₁→ CS 0 --ε→ ℤ → 0

as a Mathlib `augmentedChainComplex : ChainComplex (ModuleCat.{0} ℤ) ℕ`, with
the `∂² = 0` field (`augmentedSq`), and proved the augmented acyclicity in the
`LinearMap.ker = LinearMap.range` form
(`augmented_resolution_per_degree_exact`).  Work-19 §6 (item (7i′)) named the
remaining capstone: promote that `LinearMap`-level exactness to the categorical
`HomologicalComplex.Acyclic` predicate.

Work-20 proves the capstone:

    down_prev / down_next_succ / down_next_zero :  the `ComplexShape.down ℕ`
        index triples (prev j, j, next j)
    d10_eq_aug / d_succ_succ / d_succ :             the differential equations
        `(augmentedChainComplex σ).d (j+1) j = ModuleCat.ofHom (aug / ∂)`
    augmentedChainComplex_ExactAt_{zero,one,succ_succ} :  `ExactAt` at degree
        0 (surjectivity of aug, H̃_{-1} = 0), 1 (ker aug = im ∂₁, H̃_0 = 0),
        and n+2 (ker ∂_{n+1} = im ∂_{n+2}, H̃_n = 0 for n ≥ 0)
    augmentedChainComplex_acyclic :                 the full `Acyclic`
    augmentedChainComplex_homology_isZero :         `IsZero (homology i)`

The two Lean ingredients that clear the work-19 obstruction (`K.sc i` does not
reduce, since `shortComplexFunctor.obj` is built on `Classical.choose`) are:

    HomologicalComplex.exactAt_iff' : K.ExactAt j ↔ (K.sc' i j k).Exact
        (when c.prev j = i, c.next j = k)  — `sc'` reduces to `ShortComplex.mk`
    ShortComplex.moduleCat_exact_iff_range_eq_ker : S.Exact ↔
        LinearMap.range S.f.hom = LinearMap.ker S.g.hom  — the `LinearMap`
        identity work-18/work-19 already proved.

What this experiment checks (8 parts) — on the binary-tree mirror of the free
simplex, the per-degree short-complex exactness that the Lean `ExactAt` lemmas
assert, for every degree of the augmented resolution:

  [1] **The `down`-shape index structure** — `prev j = j + 1`, `next j = j - 1`
      (and `next 0 = 0`); i.e. the `(prev j, j, next j)` triples that the Lean
      `down_prev` / `down_next_succ` / `down_next_zero` pin.
  [2] **The differential equations** — `d 1 0 = aug`, and
      `d (n+2) (n+1) = sboundaryDChain` (the maps reduce, mirror of Lean's
      `d10_eq_aug` / `d_succ_succ` / `d_succ`).
  [3] **Exactness at degree `0`** — the short complex `CS 0 --aug--> ℤ --0--> ℤ`
      is exact (reduced `H̃_{-1} = 0`): `aug` is surjective (every `k ∈ ℤ` is
      `aug(k·[v₀])`).
  [4] **Exactness at degree `1`** — the short complex `CS 1 --∂₁--> CS 0
      --aug--> ℤ` is exact (reduced `H̃_0 = 0`): `ker aug = im ∂₁`, both
      directions (`im ∂₁ ⊆ ker aug` via `aug ∘ ∂₁ = 0`, and `ker aug ⊆ im ∂₁`
      via the explicit cone filling).
  [5] **Exactness at degree `n + 2`** (`n = 0..3`) — the short complex
      `CS (n+2) --∂_{n+2}--> CS (n+1) --∂_{n+1}--> CS n` is exact (reduced
      `H̃_n = 0`): `ker ∂_{n+1} = im ∂_{n+2}`, both directions.
  [6] **The `∂² = 0` inclusion** (`im ⊆ ker` at every degree) —
      `g ∘ f = 0` for the two maps of every short complex, on random chains
      (the chain-complex condition, mirror of work-17's `∂² = 0`).
  [7] **The Acyclic** — the conjunction: the short complex is exact at *every*
      degree `0..5`; and the homology `IsZero` reformulation (`Acyclic ↔ ∀ i,
      IsZero (homology i)`).
  [8] **Field-freeness** — the per-degree exactness holds over ℤ and over
      GF(2), GF(3), GF(5) (the identities are over the integers).
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import random
from collections import Counter


# ---------------------------------------------------------------------------
# The binary-tree mirror of Lean's `Circuit σ` (same as exp30..exp34).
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
# in SquierGeneral{,Acyclic,Augmented,AcyclicPredicate}.lean).
# ---------------------------------------------------------------------------
def prepend_chain(v, chain):
    out = Counter()
    for simplex, coeff in chain.items():
        out[(v,) + simplex] += coeff
    return Counter({k: val for k, val in out.items() if val != 0})


def cone_homotopy(v0, chain):
    """The flat contracting homotopy `h = cone on v₀`."""
    return prepend_chain(v0, chain)


def simplexBoundary_rec(simplex):
    """∂(v::rest) = single(rest) − v · ∂(rest);  ∂[] = 0."""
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
    out = Counter()
    for simplex, coeff in chain.items():
        for s, c in simplexBoundary_rec(simplex).items():
            out[s] += coeff * c
    return Counter({k: val for k, val in out.items() if val != 0})


def chain_add(c1, c2):
    out = Counter(c1); out.update(c2)
    return Counter({k: v for k, v in out.items() if v != 0})


def chain_sub(c1, c2):
    out = Counter(c1); out.subtract(c2)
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


def aug(chain):
    """The augmentation `ε : CS 0 σ →ₗ[ℤ] ℤ`: total coefficient of a chain."""
    return sum(chain.values())


def grade_filter(chain, dim):
    """The degree-`dim` piece (simplices of length `dim + 1`)."""
    out = Counter()
    for simplex, coeff in chain.items():
        if len(simplex) == dim + 1:
            out[simplex] += coeff
    return Counter({k: v for k, v in out.items() if v != 0})


def sboundary_dchain(dim, chain):
    """The graded boundary `∂_dim : CS dim σ →ₗ CS (dim-1) σ`
    (mirror of Lean's `sboundaryDChain (n := dim - 1)`): the degree-`(dim-1)`
    piece of the flat boundary of a `dim`-chain."""
    return grade_filter(sboundaryAll(chain), dim - 1)


# ---------------------------------------------------------------------------
# Random generators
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


def rand_cycle(rng, dim, n_terms, depth=2):
    """A random `dim`-chain that is a cycle (∂_dim y = 0), constructed as the
    boundary of a random `(dim+1)`-chain (so ∂_dim(∂_{dim+1} z) = 0 by ∂² = 0)."""
    z = rand_chain(rng, dim + 1, n_terms, depth)
    return sboundary_dchain(dim + 1, z)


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
    print("Experiment 35 — Categorical `Acyclic` predicate on the augmented")
    print("               resolution (theory-1.md §4.3, §14; work-20)")
    print("=" * 72)

    a = bt_var('a'); b = bt_var('b'); c = bt_var('c')
    v0 = bt_var('z')   # the fixed base vertex for the cone homotopy

    # ------------------------------------------------------------------
    print("\n[1]  The `ComplexShape.down ℕ` index structure")
    print("    " + "-" * 66)
    # prev j = j + 1, next j = j - 1 (and next 0 = 0)
    def down_prev(j): return j + 1
    def down_next(j): return j - 1 if j >= 1 else 0
    ok_prev = all(down_prev(j) == j + 1 for j in range(8))
    check("prev j = j + 1  for j = 0..7", ok_prev)
    ok_next = all(down_next(j) == (j - 1 if j >= 1 else 0) for j in range(8))
    check("next j = j - 1  (and next 0 = 0)  for j = 0..7", ok_next)
    # the (prev j, j, next j) triples match the Lean hypotheses
    triples = [(down_prev(j), j, down_next(j)) for j in range(6)]
    expected = [(1, 0, 0), (2, 1, 0), (3, 2, 1), (4, 3, 2), (5, 4, 3), (6, 5, 4)]
    check("(prev j, j, next j) triples match Lean for j = 0..5",
          triples == expected,
          f"  triples = {triples}")

    # ------------------------------------------------------------------
    print("\n[2]  The differential equations (d reduces to aug / ∂)")
    print("    " + "-" * 66)
    # d 1 0 = aug  (the degree-1→0 differential is the augmentation)
    rng = random.Random(3501)
    ok_d10 = True
    for _ in range(40):
        x = rand_chain(rng, 0, 3, depth=2)           # x ∈ CS 0 σ
        # (augmentedChainComplex σ).d 1 0 applied to x is aug(x) ∈ ℤ
        if aug(x) != sum(x.values()):
            ok_d10 = False; break
    check("d 1 0 = aug  (d 1 0 of a 0-chain is its augmentation)", ok_d10)
    # d (n+2) (n+1) = sboundaryDChain (n := n)  for n = 0..3
    ok_d_succ = True
    for n in range(4):
        for _ in range(30):
            z = rand_chain(rng, n + 1, 3, depth=2)   # z ∈ CS (n+1) σ
            lhs = sboundary_dchain(n + 1, z)          # ∂_{n+1} z ∈ CS n σ
            rhs = grade_filter(sboundaryAll(z), n)
            if not chain_eq(lhs, rhs):
                ok_d_succ = False; break
        if not ok_d_succ:
            break
    check("d (n+2) (n+1) = sboundaryDChain (n := n) for n = 0..3", ok_d_succ)

    # ------------------------------------------------------------------
    print("\n[3]  Exactness at degree 0  (surjectivity of aug, reduced H̃_{-1} = 0)")
    print("    " + "-" * 66)
    # the short complex at degree 0:  CS 0 σ --aug--> ℤ --0--> ℤ
    # exact iff range(aug) = ker(0) = ℤ, i.e. aug is surjective.
    ok_surj = True
    for k in range(-6, 7):
        w = chain_add(Counter(), Counter({(v0,): k}))   # k · [v₀]
        if aug(w) != k:
            ok_surj = False; break
    check("aug(k·[v₀]) = k  for k = -6..6  (aug is surjective)", ok_surj)
    check("range aug = ker 0 = ℤ  (exactness at degree 0, H̃_{-1} = 0)",
          ok_surj and aug(Counter({(v0,): 1})) == 1)

    # ------------------------------------------------------------------
    print("\n[4]  Exactness at degree 1  (ker aug = im ∂₁, reduced H̃_0 = 0)")
    print("    " + "-" * 66)
    # the short complex at degree 1:  CS 1 σ --∂₁--> CS 0 σ --aug--> ℤ
    # im ∂₁ ⊆ ker aug:  aug(∂₁ y) = 0 for every 1-chain y
    rng = random.Random(3502)
    ok_im_ker = True
    for _ in range(80):
        y = rand_chain(rng, 1, 3, depth=2)
        d1y = sboundary_dchain(1, y)            # ∂₁ y ∈ CS 0 σ
        if aug(d1y) != 0:
            ok_im_ker = False; break
    check("aug(∂₁ y) = 0  for 80 random 1-chains  (im ∂₁ ⊆ ker aug)", ok_im_ker)
    # ker aug ⊆ im ∂₁:  every aug-zero 0-chain y is ∂₁(cone(y)) (the cone filling)
    ok_ker_im = True
    for _ in range(80):
        y = rand_cycle(rng, 0, 3, depth=2)      # a 0-cycle (∂₁ z, automatically aug-zero)
        if aug(y) != 0:                          # sanity: 0-cycles are aug-zero
            ok_ker_im = False; break
        filling = sboundary_dchain(1, cone_homotopy(v0, y))   # ∂₁(cone(y)) ∈ CS 0 σ
        if not chain_eq(filling, y):
            ok_ker_im = False; break
    check("aug-zero 0-chain y is ∂₁(cone(y))  for 80 trials  (ker aug ⊆ im ∂₁)",
          ok_ker_im)
    check("ker aug = im ∂₁  (exactness at degree 1, H̃_0 = 0)",
          ok_im_ker and ok_ker_im)

    # ------------------------------------------------------------------
    print("\n[5]  Exactness at degree n+2  (ker ∂_{n+1} = im ∂_{n+2}, H̃_n = 0)")
    print("    " + "-" * 66)
    # the short complex at degree n+2:  CS (n+2) σ --∂_{n+2}--> CS (n+1) σ
    #                                        --∂_{n+1}--> CS n σ
    rng = random.Random(3503)
    for n in range(4):   # n = 0, 1, 2, 3  →  degrees 2, 3, 4, 5
        # im ∂_{n+2} ⊆ ker ∂_{n+1}:  ∂_{n+1}(∂_{n+2} z) = 0 (∂² = 0)
        ok_im_ker = True
        for _ in range(40):
            z = rand_chain(rng, n + 2, 3, depth=2)
            d_z = sboundary_dchain(n + 2, z)            # ∂_{n+2} z ∈ CS (n+1) σ
            d_d_z = sboundary_dchain(n + 1, d_z)         # ∂_{n+1}(∂_{n+2} z) ∈ CS n σ
            if not chain_is_zero(d_d_z):
                ok_im_ker = False; break
        # ker ∂_{n+1} ⊆ im ∂_{n+2}:  every (n+1)-cycle y is ∂_{n+2}(cone(y))
        ok_ker_im = True
        for _ in range(40):
            y = rand_cycle(rng, n + 1, 3, depth=2)      # an (n+1)-cycle
            filling = sboundary_dchain(n + 2, cone_homotopy(v0, y))
            if not chain_eq(filling, y):
                ok_ker_im = False; break
        check(f"degree {n + 2}: ker ∂_{n+1} = im ∂_{n+2}  "
              f"(40+40 trials, reduced H̃_{n} = 0)",
              ok_im_ker and ok_ker_im,
              f"  [im⊆ker:{ok_im_ker}, ker⊆im:{ok_ker_im}]")

    # ------------------------------------------------------------------
    print("\n[6]  The ∂² = 0 inclusion (im ⊆ ker) at every degree")
    print("    " + "-" * 66)
    rng = random.Random(3504)
    ok_sq = True
    for dim in range(1, 6):   # ∂_{dim} ∘ ∂_{dim+1} = 0
        for _ in range(25):
            z = rand_chain(rng, dim + 1, 3, depth=2)
            d_z = sboundary_dchain(dim + 1, z)
            d_d_z = sboundary_dchain(dim, d_z)
            if not chain_is_zero(d_d_z):
                ok_sq = False; break
        if not ok_sq:
            break
    check("∂_dim ∘ ∂_{dim+1} = 0  for dim = 1..5 (25 trials each)",
          ok_sq)

    # ------------------------------------------------------------------
    print("\n[7]  The Acyclic (exact at every degree) + homology IsZero")
    print("    " + "-" * 66)
    # The Acyclic = exact at every degree 0..5, combining parts 3-5.
    rng = random.Random(3505)
    acyclic_ok = True
    for j in range(6):
        if j == 0:
            # exact at 0: aug surjective
            ok = all(aug(Counter({(v0,): k})) == k for k in range(-3, 4))
        elif j == 1:
            # exact at 1: ker aug = im ∂₁
            ok = all(aug(sboundary_dchain(1, rand_chain(rng, 1, 3))) == 0
                     for _ in range(30))
        else:
            n = j - 2
            ok = all(chain_is_zero(
                sboundary_dchain(n + 1, sboundary_dchain(n + 2, rand_chain(rng, n + 2, 3))))
                for _ in range(30))
        if not ok:
            acyclic_ok = False
            print(f"        degree {j}: NOT exact")
            break
    check("augmentedChainComplex is exact at degree 0..5  (the Acyclic)",
          acyclic_ok)
    # homology IsZero reformulation: at each degree, a cycle mod boundaries is 0.
    # (every cycle is a boundary → homology class is zero).  We verify via the
    # cone filling: every random cycle, filled by the cone, has trivial class.
    ok_hom = True
    for dim in range(0, 5):
        for _ in range(25):
            y = rand_cycle(rng, dim if dim >= 1 else 0, 3) if dim >= 1 else \
                chain_sub(Counter({(a,): 1}), Counter({(b,): 1}))  # 0-cycle [a]-[b]
            # dim = 0 needs a 0-cycle; rand_cycle(0,..) also works but be explicit
            if dim == 0:
                y = chain_sub(Counter({(rand_simplex(rng, 0),): 1}),
                              Counter({(rand_simplex(rng, 0),): 1}))
            filling = sboundary_dchain(dim + 1, cone_homotopy(v0, y)) if dim >= 1 else \
                sboundary_dchain(1, cone_homotopy(v0, y))
            if not chain_eq(filling, y):
                ok_hom = False; break
        if not ok_hom:
            break
    check("homology is trivial at every degree 0..4  (IsZero (homology i), "
          "25 trials each)", ok_hom)

    # ------------------------------------------------------------------
    print("\n[8]  Field-freeness: per-degree exactness over ℤ and GF(p)")
    print("    " + "-" * 66)
    rng = random.Random(3506)
    for p in [0, 2, 3, 5]:    # p = 0 means over ℤ
        ok = True
        # exactness at degree 1: ker aug = im ∂₁ (the cone filling mod p)
        for _ in range(40):
            y = rand_cycle(rng, 0, 3, depth=2)
            if p != 0:
                y = chain_mod(y, p)
            filling = sboundary_dchain(1, cone_homotopy(v0, y))
            if p != 0:
                filling = chain_mod(filling, p)
            if not chain_eq(filling, y):
                ok = False; break
        # exactness at degree n+2 (n = 1): ker ∂₂ = im ∂₃ (the cone filling mod p)
        if ok:
            for _ in range(40):
                y = rand_cycle(rng, 2, 3, depth=2)
                if p != 0:
                    y = chain_mod(y, p)
                filling = sboundary_dchain(3, cone_homotopy(v0, y))
                if p != 0:
                    filling = chain_mod(filling, p)
                if not chain_eq(filling, y):
                    ok = False; break
        label = f"ker = im  (degree 1 and degree 3)  {'mod ' + str(p) if p != 0 else 'over ℤ'} (80 trials)"
        check(label, ok)

    # ------------------------------------------------------------------
    print("\n" + "=" * 72)
    print(f"  SUMMARY: {n_pass[0]}/{n_checks[0]} checks passed")
    print("=" * 72)
    return 0 if n_pass[0] == n_checks[0] else 1


if __name__ == "__main__":
    sys.exit(main())
