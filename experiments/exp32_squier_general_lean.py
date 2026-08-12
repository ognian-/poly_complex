"""Experiment 32 — Cross-check of the Lean general simplicial identity and the
dimension-parameteric Squier chain complex (`env-lean/EnvLean/SquierGeneral.lean`,
work-17).

Work-15 (exp30) cross-checked `Squier.lean`'s **π₁** content (`∂₁ ∘ ∂₂ = 0`, the
telescoping identity on closed walks — the dimension-1 simplicial identity).
Work-16 (exp31) cross-checked `Squier3.lean`'s **π₂** content (`∂₂ ∘ ∂₃ = 0`, the
simplicial identity on tetrahedra — the dimension-2 instance).  Work-16 §6 named
the natural unification, **(7g): the general simplicial identity `∂² = 0` for
oriented simplices of arbitrary dimension**, subsuming work-15 and work-16 as the
n = 1 and n = 2 instances.

Work-17 proves, in Lean, the single general theorem

    sboundaryAll (simplexBoundary s) = 0     for every simplex s,

for the **augmented** simplicial chain complex (the free abelian group `CAll σ`
on all oriented simplices of circuits, including the empty `(−1)`-simplex).  The
proof is the **cone / contracting-homotopy** argument: the boundary is defined by
the cone recursion `∂(v :: rest) = [rest] − v · ∂(rest)` (where `v · –` prepends
`v` to each simplex in a chain), and the **cone identity**
`∂(v · w) = w − v · ∂(w)` combines with the boundary recursion by a one-line
induction to give `∂(∂(v :: rest)) = 0`.  No double-sum reorganization is needed:
the interior cancellation is hidden in the cone recursion, which is the
algebraic avatar of the contracting homotopy that makes a simplex acyclic.

Augmentation makes the cone recursion valid for *every* simplex (including the
0-simplex `[v]`, whose boundary is `[]`, the augmented `(−1)`-cell), so `∂² = 0`
holds in *every* dimension by a single uniform argument.  At the dimensions
work-15 / work-16 work in (edges, triangles, tetrahedra) the empty simplex never
appears in the boundary, so the augmented boundary there *is exactly* their
boundary — the bridge lemmas `simplexBoundary_edge / _triangle / _tetra` confirm
this term-by-term.  The empty simplex is the `(−1)`-cell of the augmented
complex; it is the homological shadow of "a point is contractible".

What this experiment checks (7 parts):

  [1] **The general simplicial identity `∂² = 0`** — for random simplices of
      dimensions 0 through 6 (lengths 1 through 7), `∂(∂(s)) = 0` over the free
      abelian group on circuits (the binary-tree mirror of Lean's
      `simplexBoundary_squared`).  This subsumes work-15 (n = 1) and work-16
      (n = 2) and extends them through n = 6.
  [2] **The recursive boundary equals the standard alternating-sum form** —
      Lean's cone-recursion `simplexBoundary` equals
      `Σᵢ (−1)ⁱ · [v₀,…,v̂ᵢ,…,vₙ]` (the erase-index form `apoly/squier.py` and
      work-16 use); verified on random simplices of every dimension.
  [3] **The dimension bridges** — `∂[a,b] = [b] − [a]` (work-15's `boundary1`),
      `∂[a,b,c] = [b,c] − [a,c] + [a,b]` (work-16's `triangleBoundary`),
      `∂[a,b,c,d] = [b,c,d] − [a,c,d] + [a,b,d] − [a,b,c]` (work-16's
      `tetraBoundary`) — term-for-term agreement.
  [4] **The cone identity** `∂(v · w) = w − v · ∂(w)` — Lean's key lemma, the
      Leibniz-type rule that powers the inductive proof; verified on random
      chains.
  [5] **The augmented `(−1)`-cell** — `∂[v] = []` (a vertex's boundary is the
      empty simplex); `∂² = 0` continues to hold through the augmented layer
      (`∂([]) = 0`).
  [6] **`∂² = 0` is field-free** — the identity holds over ℤ and over GF(2),
      GF(3), GF(5) (the identity is over the integers, hence over every field by
      extension of scalars), at every dimension.
  [7] **The dimension-indexed chain complex** — restricting the flat boundary to
      the degree-`n` piece (simplices of length `n + 1`) gives the per-degree
      boundary `∂ₙ`; the per-degree square-zero `∂_{n−1}(∂ₙ(x)) = 0` is verified
      on random graded chains for n = 0..5 (mirror of Lean's
      `sboundaryDChain_squared`, the flat theorem transferred through the
      grade-embedding `upN`).
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import random
from collections import Counter


# ---------------------------------------------------------------------------
# The binary-tree mirror of Lean's `Circuit σ` (same as exp29/exp30/exp31).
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
# in SquierGeneral.lean).
#
#   A `Simplex σ` is a list of circuits `[v₀, …, vₙ]` of any length; the empty
#   list `[]` is the `(−1)`-simplex.  A chain is a `Counter` (a finsupp) keyed
#   by tuples of tree-tuples.
# ---------------------------------------------------------------------------

def prepend_chain(v, chain):
    """The cone operator `v · –`: prepend `v` to every simplex in a chain
    (mirror of Lean's `prependV`)."""
    out = Counter()
    for simplex, coeff in chain.items():
        out[(v,) + simplex] += coeff
    return Counter({k: v for k, v in out.items() if v != 0})


def simplexBoundary_rec(simplex):
    """The augmented simplicial boundary by the cone recursion (mirror of Lean's
    `simplexBoundary`):
        ∂[]      = 0
        ∂(v::rest) = single(rest) − v · ∂(rest)
    Produces, term-for-term, the standard alternating sum Σᵢ (−1)ⁱ [omit vᵢ]."""
    if not simplex:
        return Counter()
    v = simplex[0]
    rest = simplex[1:]
    # ∂(v::rest) = [rest] − v · ∂(rest)
    out = Counter()
    out[rest] += 1
    for s, c in prepend_chain(v, simplexBoundary_rec(rest)).items():
        out[s] -= c
    return Counter({k: v for k, v in out.items() if v != 0})


def simplexBoundary_erase(simplex):
    """The standard alternating-sum form: Σᵢ₌₀^{n} (−1)ⁱ · [v₀,…,v̂ᵢ,…,vₙ]
    (delete vertex i with sign (−1)ⁱ).  Used to cross-check the recursion form."""
    n = len(simplex)
    out = Counter()
    for i in range(n):
        face = simplex[:i] + simplex[i + 1:]
        sign = 1 if i % 2 == 0 else -1
        out[face] += sign
    return Counter({k: v for k, v in out.items() if v != 0})


def sboundaryAll(chain):
    """`∂` extended linearly to a chain (mirror of Lean's `sboundaryAll`)."""
    out = Counter()
    for simplex, coeff in chain.items():
        for s, c in simplexBoundary_rec(simplex).items():
            out[s] += coeff * c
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
# Random-simplex generators
# ---------------------------------------------------------------------------
def rand_tree(rng, depth):
    """A random binary-tree circuit of bounded depth."""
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
    """A random oriented simplex of the given dimension (length dim+1)."""
    return tuple(rand_tree(rng, depth) for _ in range(dim + 1))


def rand_chain(rng, dim, n_terms, depth=2):
    """A random chain of `n_terms` simplices in the given dimension."""
    out = Counter()
    for _ in range(n_terms):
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
    print("Experiment 32 — General simplicial identity / dimension-parameteric")
    print("               Squier chain complex cross-check")
    print("               (theory-1.md §14, §21.5, §25.10; work-17)")
    print("=" * 72)

    a = bt_var('a'); b = bt_var('b'); c = bt_var('c')
    d = bt_var('d'); e = bt_var('e'); f = bt_var('f')

    # ------------------------------------------------------------------
    print("\n[1]  The general simplicial identity  ∂(∂(s)) = 0  (dims 0..6)")
    print("    " + "-" * 66)
    rng = random.Random(3232)
    for dim in range(0, 7):
        ok_all = True
        n_trials = 60
        for _ in range(n_trials):
            s = rand_simplex(rng, dim, depth=2)
            if not chain_is_zero(sboundaryAll(simplexBoundary_rec(s))):
                ok_all = False
                break
        check(f"∂(∂(s)) = 0 on {n_trials} random {dim}-simplices "
              f"(length {dim + 1})", ok_all)
    # degenerate simplex (repeated vertices) — the identity still holds
    degen = (a, a, b, b, a)
    check("∂(∂(degenerate 5-tuple)) = 0 (repeated vertices)",
          chain_is_zero(sboundaryAll(simplexBoundary_rec(degen))))
    # the empty simplex and a point
    check("∂(∂([])) = 0  (empty simplex)",
          chain_is_zero(sboundaryAll(simplexBoundary_rec(()))))
    check("∂(∂([a])) = 0  (a single vertex)",
          chain_is_zero(sboundaryAll(simplexBoundary_rec((a,)))))

    # ------------------------------------------------------------------
    print("\n[2]  The recursive boundary = the alternating-sum form")
    print("    " + "-" * 66)
    rng = random.Random(3233)
    for dim in range(0, 7):
        ok_all = True
        for _ in range(40):
            s = rand_simplex(rng, dim, depth=2)
            if not chain_eq(simplexBoundary_rec(s), simplexBoundary_erase(s)):
                ok_all = False
                break
        check(f"cone-recursion ∂ = Σᵢ (−1)ⁱ eraseIdx on 40 random "
              f"{dim}-simplices", ok_all)

    # ------------------------------------------------------------------
    print("\n[3]  The dimension bridges to work-15 and work-16")
    print("    " + "-" * 66)
    # ∂[a,b] = [b] − [a]   (work-15 boundary1)
    edge_b = simplexBoundary_rec((a, b))
    check("∂[a,b] = [b] − [a]   (work-15 boundary1)",
          chain_eq(edge_b, Counter({(b,): 1, (a,): -1})))
    # ∂[a,b,c] = [b,c] − [a,c] + [a,b]   (work-16 triangleBoundary)
    tri_b = simplexBoundary_rec((a, b, c))
    check("∂[a,b,c] = [b,c] − [a,c] + [a,b]   (work-16 triangleBoundary)",
          chain_eq(tri_b, Counter({(b, c): 1, (a, c): -1, (a, b): 1})))
    # ∂[a,b,c,d] = [b,c,d] − [a,c,d] + [a,b,d] − [a,b,c]   (work-16 tetraBoundary)
    tet_b = simplexBoundary_rec((a, b, c, d))
    check("∂[a,b,c,d] = [b,c,d] − [a,c,d] + [a,b,d] − [a,b,c]   "
          "(work-16 tetraBoundary)",
          chain_eq(tet_b, Counter({(b, c, d): 1, (a, c, d): -1,
                                   (a, b, d): 1, (a, b, c): -1})))
    # ∂[a,b,c,d,e] — the 4-simplex boundary has 5 tetrahedral faces, alternating signs
    four_b = simplexBoundary_rec((a, b, c, d, e))
    expected_four = Counter()
    for i, face in enumerate([(b, c, d, e), (a, c, d, e), (a, b, d, e),
                              (a, b, c, e), (a, b, c, d)]):
        expected_four[face] += 1 if i % 2 == 0 else -1
    check("∂[a,b,c,d,e] = five oriented tetrahedra, alternating signs",
          chain_eq(four_b, expected_four))

    # ------------------------------------------------------------------
    print("\n[4]  The cone identity  ∂(v · w) = w − v · ∂(w)")
    print("    " + "-" * 66)
    rng = random.Random(3234)
    ok_all = True
    for _ in range(50):
        # w: a random chain of (k-1)-simplices; prepend a random vertex v
        w = rand_chain(rng, rng.randint(0, 4), 4, depth=2)
        v = rand_tree(rng, 2)
        lhs = sboundaryAll(prepend_chain(v, w))
        rhs = Counter(w)  # copy
        for s, c in prepend_chain(v, sboundaryAll(w)).items():
            rhs[s] -= c
        rhs = Counter({k: val for k, val in rhs.items() if val != 0})
        if not chain_eq(lhs, rhs):
            ok_all = False
            break
    check("∂(v · w) = w − v · ∂(w)  on 50 random (v, w) pairs", ok_all)

    # ------------------------------------------------------------------
    print("\n[5]  The augmented (−1)-cell")
    print("    " + "-" * 66)
    # ∂[v] = []  (a vertex's boundary is the empty simplex)
    check("∂[a] = []  (the augmented (−1)-cell)",
          chain_eq(simplexBoundary_rec((a,)), Counter({(): 1})))
    # ∂[] = 0
    check("∂[] = 0", chain_eq(simplexBoundary_rec(()), Counter()))
    # the augmented identity ∂(∂[v]) = ∂([]) = 0
    check("∂(∂[a]) = ∂([]) = 0  (augmented consistency)",
          chain_eq(sboundaryAll(simplexBoundary_rec((a,))), Counter()))
    # augmented: a 0-chain of vertices has boundary in degree −1; still ∂²=0
    check("∂(∂([a] + [b] + [c])) = 0  (vertex 0-chain)",
          chain_is_zero(sboundaryAll(sboundaryAll(Counter({(a,): 1, (b,): 1, (c,): 1})))))

    # ------------------------------------------------------------------
    print("\n[6]  ∂² = 0 is field-free  (ℤ, GF(2), GF(3), GF(5))")
    print("    " + "-" * 66)
    rng = random.Random(3235)
    for p in [2, 3, 5]:
        ok_all = True
        for dim in range(0, 6):
            for _ in range(20):
                s = rand_simplex(rng, dim, depth=2)
                bb = sboundaryAll(simplexBoundary_rec(s))
                # over GF(p): reduce and check zero
                if chain_mod(bb, p) != Counter():
                    ok_all = False
                    break
            if not ok_all:
                break
        check(f"∂(∂(s)) ≡ 0 mod {p}  (all dims 0..5, 20 each)", ok_all)
    # and over ℤ (the original coefficients)
    ok_z = True
    for dim in range(0, 6):
        for _ in range(20):
            s = rand_simplex(rng, dim, depth=2)
            if not chain_is_zero(sboundaryAll(simplexBoundary_rec(s))):
                ok_z = False
                break
        if not ok_z:
            break
    check("∂(∂(s)) = 0 over ℤ  (all dims 0..5, 20 each)", ok_z)

    # ------------------------------------------------------------------
    print("\n[7]  The dimension-indexed chain complex  (∂_{n−1} ∘ ∂ₙ = 0)")
    print("    " + "-" * 66)
    # Restrict the flat boundary to the degree-n piece (simplices of length n+1):
    # ∂ₙ maps an (n+1)-simplex to an n-chain.  Verify ∂_{n−1}(∂ₙ(x)) = 0 on
    # random graded chains for n = 0..5 (mirror of Lean's sboundaryDChain_squared).

    def sboundaryD(chain):
        """The degree-indexed boundary: same as the flat boundary (it lowers
        length by one, so an n-simplex-chain maps to an (n−1)-chain)."""
        return sboundaryAll(chain)

    rng = random.Random(3236)
    for n in range(0, 6):
        ok_all = True
        for _ in range(25):
            x = rand_chain(rng, n + 1, 5, depth=2)  # a chain of (n+1)-simplices
            d1 = sboundaryD(x)                       # degree n
            d2 = sboundaryD(d1)                      # degree n−1
            if not chain_is_zero(d2):
                ok_all = False
                break
        check(f"∂_{n}(∂_{n + 1}(x)) = 0 on 25 random graded {n + 1}-chains",
              ok_all)
    # the grade-embedding lands in the right degree (∂ lowers length by exactly 1)
    rng = random.Random(3237)
    ok_grade = True
    for _ in range(50):
        dim = rng.randint(0, 5)
        s = rand_simplex(rng, dim, depth=2)
        for t in simplexBoundary_rec(s):
            if len(t) != dim:  # boundary lowers length by 1: dim+1 -> dim
                ok_grade = False
                break
        if not ok_grade:
            break
    check("∂ lowers length by exactly 1 on 50 random simplices (grade-preservation)",
          ok_grade)

    # ------------------------------------------------------------------
    print("\n" + "=" * 72)
    print(f"exp32: {n_pass[0]}/{n_checks[0]} checks passed.")
    print("=" * 72)
    if n_pass[0] != n_checks[0]:
        print("FAILED — see [FAIL] lines above.")
        sys.exit(1)
    print("\nWork-17 summary:")
    print("  * The general simplicial identity ∂² = 0 holds in EVERY dimension")
    print("    (verified dims 0..6), the single theorem that unifies work-15")
    print("    (n=1, telescoping) and work-16 (n=2, tetrahedral simplicial).")
    print("  * The cone-recursion boundary = the standard alternating-sum form")
    print("    (eraseIdx), at every dimension.")
    print("  * The bridges reproduce work-15's boundary1 and work-16's")
    print("    triangleBoundary / tetraBoundary term-for-term.")
    print("  * The cone identity ∂(v·w) = w − v·∂(w) (Lean's key lemma) holds;")
    print("    the augmented (−1)-cell makes the recursion uniform.")
    print("  * The identity is field-free (ℤ and every GF(p)).")
    print("  * The dimension-indexed boundary squares to zero on graded chains")
    print("    (∂_{n−1} ∘ ∂ₙ = 0), the flat theorem transferred per degree")
    print("    (mirror of Lean's sboundaryDChain_squared).")


if __name__ == "__main__":
    main()
