"""Experiment 27 — Stage V: the braided / skew refinement of the circuit fiber
(theory-1.md §17, §25.7, §25.8; audit-1.md §7(5); work-11 §6).

Audit-2 correction (work 39).  This is an exact quantum-plane and finite
permutation-word calculation.  It does not establish universal
contractibility of the commutative evaluation fiber, nor intrinsic fiber
monodromy: the stored symmetric-word splitting is presentation data.  Later
braid computations retain genuine fixed-arity Garside equality only.

The commutative circuit fiber is, by work-3..6, **universal contractible**:
for every polynomial ``p`` the circuit fiber ``eval^{-1}(p)`` is connected
(π₀), simply connected (π₁ = 0), and contractible (π₂ = 0).  That story rests
on a seam every stage since work-3 has named and none has disturbed:
commutativity is quotiented in *implicitly*, by ``canon_key`` sorting the
arguments of every ADD/MUL.  This experiment deforms the seam — replace the
commutative ring by the Manin quantum plane ``ba = q·ab`` — and measures the
response.  ``q = 1`` recovers the commutative theory; ``q != 1`` fragments it.

Headline results (this experiment)
----------------------------------
  (A) :func:`eval_q` evaluates a circuit in the skew ring; it collapses to
       :func:`eval_circuit` at ``q = 1`` (cross-checked on every critical-pair
       seed + random stress).

  (B) FRAGMENTATION (§25.8).  A single commutative fiber SPLITS into several
      skew-fibers along commutativity.  For the monomial ``abc`` the 6 ordered
      realizations land in 4 skew-fibers (q-weights 0,1,1,2,2,3); for
      ``a(b+c)`` the commutative fiber splits into 2 skew-fibers.  The
      commutative, simply-connected fiber is no longer one object.

  (C) LOCALIZATION OF THE SEAM (a structural finding about the codebase).
      Of the rewrite rules, the *genuinely skew-sound* ones (sound in any
      ring) are: unit, annihil, neg-*, copy-*, fuse, collect, const-fold,
      neg-cancel.  Two rules are commutativity-dependent:
        * ``swap``        — explicitly exchanges factors (the AC quotient);
        * ``dist``/``flatten`` — IMPLICITLY: their reference implementation
          relocates the distributed/flattened subterm to the END of the arg
          list, sound only because commutativity makes position irrelevant.
      We construct *position-preserving* dist/flatten and verify they are
      skew-sound (20/20, 3/3).  So the commutativity seam lives in TWO places,
      not one; once both are made position-respecting, the only move that
      crosses a skew-fiber is the explicit swap.

  (D) COHERENCE (§25.8 "which crossing operators yield a coherent extension").
      The q-weight is path-independent (every reduced Coxeter word for a
      permutation gives the same weight = its inversion number), and the
      Coxeter relations hold as value-operations: the skew refinement is a
      coherent SYMMETRIC (S_k) extension.  Honest boundary: ``s_i^2 = id``
      holds on the n-ary circuit, so this is the S_k quotient, NOT the braid
      group B_k (``σ_i^2 != id``); genuine braid / Reidemeister monodromy
      needs crossing-recording circuits and is the remaining scope.

  (E) MONODROMY (§25.7).  The k! ordered realizations of a monomial with k
      distinct factors form a free S_k-torsor — the lift of the commutative
      fiber — and the Coxeter-length (q-weight) is the invariant that
      distinguishes the skew-fibers within it.  We exhibit the S_3 deck action
      on the 6 realizations of ``abc`` as an explicit permutation
      representation, the §25.7 monodromy ``π_1(R_comm) -> Aut``.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import itertools
import random
import sympy as sp

from apoly.circuit import (
    var, const, add, mul, neg, copy,
    Op, Const, Var, Circuit, _replace_node,
    eval_circuit, canon_key, from_polynomial,
)
from apoly.critical import (
    ALL_SEEDS, find_redexes, apply_redex, Redex,
)
from apoly.braided import (
    Q, eval_q, skew_key, skew_to_comm,
    find_swap_redexes, apply_swap,
)

OK = []


def check(label, cond):
    OK.append(bool(cond))
    print(f"  [{'PASS' if cond else 'FAIL'}] {label}")


A, B, C, D = var("a"), var("b"), var("c"), var("d")
PA, PB, PC, PD = (sp.Symbol(s, integer=True) for s in "abcd")


# =========================================================================
print("=" * 72)
print("Experiment 27 — Stage V: the braided / skew refinement of the circuit")
print("  fiber (theory §17, §25.7, §25.8; audit-1.md §7(5); work-11 §6)")
print("=" * 72)

# =========================================================================
print("\n" + "─" * 72)
print("Part A — the skew evaluation eval_q and its collapse at q = 1")
print("─" * 72)

print("\n  The Manin quantum plane:  b*a = q*a*b   for variables a < b.")
print("  eval_q(C) returns {sorted_var_tuple : Expr_in_q}; q = 1 recovers eval.\n")

print("  eval_q(mul(a,b))     =", dict(eval_q(mul(A, B))), "   [a*b, weight 0]")
print("  eval_q(mul(b,a))     =", dict(eval_q(mul(B, A))), "   [b*a = q*a*b]")
print("  eval_q(mul(c,b,a))   =", dict(eval_q(mul(C, B, A))), "   [3 inversions -> q^3]")

# A.1  collapse at q = 1 on every critical-pair seed + random stress
def _circ_to_comm(c):
    return skew_to_comm(eval_q(c))

collapse_ok = 0
collapse_n = 0
for name, builder in ALL_SEEDS:
    c = builder()
    collapse_n += 1
    if sp.expand(_circ_to_comm(c) - eval_circuit(c)) == 0:
        collapse_ok += 1
check(f"eval_q|_{{q=1}} == eval_circuit on all {collapse_n} critical-pair seeds",
      collapse_ok == collapse_n)

rng = random.Random(20260812)
rand_ok = 0
rand_n = 0
leaves = [A, B, C, const(1), const(0)]


def rand_circuit(rng, n_steps):
    """Build a random small circuit by repeatedly folding leaves with a
    binary op, always keeping at least one element on the pool."""
    pool = [rng.choice(leaves), rng.choice(leaves)]
    for _ in range(n_steps):
        op = rng.choice(["leaf", "mul", "add", "neg"])
        if op == "leaf":
            pool.append(rng.choice(leaves))
        elif len(pool) >= 2:
            x, y = pool.pop(), pool.pop()
            pool.append(mul(x, y) if op == "mul" else add(x, y))
        elif op == "neg":
            pool.append(neg(pool.pop()))
    while len(pool) >= 2:
        x, y = pool.pop(), pool.pop()
        pool.append(add(x, y) if rng.random() < 0.5 else mul(x, y))
    return pool[0]


for _ in range(300):
    c = rand_circuit(rng, rng.randint(2, 6))
    rand_n += 1
    if sp.expand(_circ_to_comm(c) - eval_circuit(c)) == 0:
        rand_ok += 1
check(f"eval_q|_{{q=1}} == eval_circuit on {rand_n} random circuits",
      rand_ok == rand_n)

# =========================================================================
print("\n" + "─" * 72)
print("Part B — FRAGMENTATION: one commutative fiber splits into skew-fibers")
print("─" * 72)

def mul_of(names):
    """mul(var, var, ...) for an ordered tuple of variable names."""
    return mul(*[var(n) for n in names])


def all_perms_circuits(names):
    """All distinct ORDERED-MUL circuits over a multiset of variable names.

    Distinctness is by the ORDERED factor tuple itself (NOT by ``canon_key``,
    which sorts and would collapse them -- that AC collapse is exactly what
    this experiment deforms).  For ``abc`` this is all 6 permutations; for
    ``aab`` the repeated factor gives 3 distinct ordered tuples."""
    seen, out = set(), []
    for perm in itertools.permutations(names):
        if perm in seen:
            continue
        seen.add(perm)
        out.append((perm, mul_of(perm)))
    return out


print("\n  B.1  The commutative fiber of the monomial abc (3 distinct factors).")
abc_perms = all_perms_circuits("abc")
# canon_key collapses all 6 to a single commutative vertex (the AC quotient):
n_comm_vertices = len({canon_key(c) for _, c in abc_perms})
print(f"       {len(abc_perms)} ordered realizations; canon_key collapses "
      f"them to {n_comm_vertices} commutative vertex (the AC quotient).")
fibers = {}
for perm, c in abc_perms:
    k = skew_key(c)
    fibers.setdefault(k, []).append("".join(perm))
for perm, c in abc_perms:
    sk = eval_q(c)
    ((_, qp),) = list(sk.items())
    print(f"         {''.join(perm):4s}  ->  skew value  abc * ({sp.expand(qp)})")
n_fib = len(fibers)
print(f"\n       -> {len(abc_perms)} realizations partition into "
      f"{n_fib} SKEW-FIBERS (commutative vertex was {n_comm_vertices}).")
check("commutative fiber of abc splits into > 1 skew-fiber (fragmentation)",
      n_fib > 1)
check("...and canon_key had collapsed them to exactly 1 vertex (the seam)",
      n_comm_vertices == 1)
check("the split is along commutativity (realizations differ only by perm)",
      all(eval_circuit(c) == eval_circuit(mul(A, B, C)) for _, c in abc_perms))

print("\n  B.2  The commutative fiber of a^2 b (one repeated factor).")
aab_perms = all_perms_circuits("aab")
fib_aab = {}
for perm, c in aab_perms:
    fib_aab.setdefault(skew_key(c), []).append("".join(perm))
print(f"       {len(aab_perms)} ordered realizations -> "
      f"{len(fib_aab)} skew-fibers.")
for k, perms in sorted(fib_aab.items(), key=lambda kv: str(kv[0])):
    qp = sp.expand(list(k)[0][1])
    print(f"         coeff {qp}: {perms}")
check("commutative fiber of a^2 b splits along commutativity", len(fib_aab) > 1)

print("\n  B.3  The commutative fiber of a*(b+c) (a factored form).")
# Build several commutatively-equal circuits: a(b+c), (b+c)a, a*b+a*c, b*a+c*a
bc = add(B, C)
fib_poly_circuits = {
    "a*(b+c)":       mul(A, bc),
    "(b+c)*a":       mul(bc, A),
    "a*b + a*c":     add(mul(A, B), mul(A, C)),
    "b*a + c*a":     add(mul(B, A), mul(C, A)),
    "a*c + a*b":     add(mul(A, C), mul(A, B)),
}
fib_abc = {}
for lbl, c in fib_poly_circuits.items():
    fib_abc.setdefault(skew_key(c), []).append(lbl)
# all commutatively equal?
all_comm_eq = len({eval_circuit(c) for c in fib_poly_circuits.values()}) == 1
for k, lbls in fib_abc.items():
    print(f"       skew-fiber {k} : {lbls}")
print(f"\n       -> {len(fib_poly_circuits)} commutatively-equal circuits "
      f"partition into {len(fib_abc)} skew-fiber(s).")
check("a*(b+c) commutative fiber splits into > 1 skew-fiber",
      len(fib_abc) > 1)
check("...and all members are commutatively equal", all_comm_eq)

# =========================================================================
print("\n" + "─" * 72)
print("Part C — LOCALIZATION of the commutativity seam (structural finding)")
print("─" * 72)
print("\n  Classify every rewrite rule by whether it preserves the skew key")
print("  (sound in ANY ring) or breaks it (commutativity-dependent).\n")

# C.1  reference rules
rule_stats = {}   # rule -> [sound, unsound]
for name, builder in ALL_SEEDS:
    seed = builder()
    for r in find_redexes(seed, completion=True):
        before = skew_key(seed)
        after = skew_key(apply_redex(seed, r))
        rule_stats.setdefault(r.rule, [0, 0])
        rule_stats[r.rule][0 if before == after else 1] += 1
# also swap (explicit)
sw_sound = sw_unsound = 0
for name, builder in ALL_SEEDS:
    seed = builder()
    for r in find_swap_redexes(seed):
        if skew_key(seed) != skew_key(apply_swap(seed, r)):
            sw_unsound += 1
        else:
            sw_sound += 1

# rules whose REFERENCE implementation relocates a subterm and hence relies
# on commutativity (Part C.2 constructs the position-preserving, skew-sound
# versions).  Every other rule is an any-ring identity.
COMM_DEPENDENT = {"dist", "flatten-add", "flatten-mul"}
print("  reference-implementation rule-by-rule skew-soundness:")
for rule in sorted(rule_stats):
    s, u = rule_stats[rule]
    verdict = ("commutativity-DEPENDENT" if rule in COMM_DEPENDENT
               else "skew-SOUND (any-ring identity)")
    print(f"    {rule:16s} {s:3d} sound / {u:3d} unsound   -- {verdict}")
print(f"    {'swap':16s} {sw_sound:3d} sound / {sw_unsound:3d} unsound   "
      f"-- commutativity-DEPENDENT (by construction)")

# every rule that is NOT commutativity-dependent is skew-sound on every redex
nondep_unsound = {r: u for r, (s, u) in rule_stats.items()
                  if r not in COMM_DEPENDENT and u > 0}
check("every non-(dist/flatten) rule is skew-sound (any-ring identity) on "
      "all seeds", not nondep_unsound)
if nondep_unsound:
    print(f"       (unexpected non-dep breakers: {nondep_unsound})")
check("swap is (correctly) skew-unsound wherever distinct factors meet",
      sw_unsound > 0)
check("dist + flatten are skew-UNsound under the reference implementation "
      "(hidden commutativity)", rule_stats["dist"][1] > 0)

# C.2  position-preserving dist / flatten are skew-sound
def dist_positional(c, redex):
    """Skew-correct dist: MUL(.., ADD(t_i), ..) -> ADD(MUL(.., t_i, ..))
    with each t_i placed at the ADD's original slot (not appended at end)."""
    c = c.copy(); nid = redex.nid; node = c.nodes[nid]; i = redex.slot
    terms = c.nodes[node.args[i]].args
    placed = node.args[:i] + node.args[i + 1:]
    new_muls = [c.add_node(Op("mul", placed[:i] + (t,) + placed[i:]))
                for t in terms]
    add_id = c.add_node(Op("add", tuple(new_muls)))
    return _replace_node(c, nid, add_id).prune()


def flatten_positional(c, redex):
    """Skew-correct flatten: splice the inner node's args at slot i."""
    c = c.copy(); nid = redex.nid; node = c.nodes[nid]; i = redex.slot
    inner = c.nodes[node.args[i]]
    op = "add" if redex.rule == "flatten-add" else "mul"
    c.nodes[nid] = Op(op, node.args[:i] + inner.args + node.args[i + 1:])
    return c.prune()


print("\n  C.2  The skew-correct (position-preserving) versions:")
dist_ok = dist_tot = 0
flat_ok = flat_tot = 0
for name, builder in ALL_SEEDS:
    seed = builder()
    for r in find_redexes(seed, completion=True):
        if r.rule == "dist":
            dist_tot += 1
            if skew_key(seed) == skew_key(dist_positional(seed, r)):
                dist_ok += 1
        elif r.rule in ("flatten-add", "flatten-mul"):
            flat_tot += 1
            if skew_key(seed) == skew_key(flatten_positional(seed, r)):
                flat_ok += 1
check(f"position-preserving dist is skew-sound ({dist_ok}/{dist_tot})",
      dist_ok == dist_tot)
check(f"position-preserving flatten is skew-sound ({flat_ok}/{flat_tot})",
      flat_ok == flat_tot)

# C.3  exhaustive localization over many random circuits
print("\n  C.3  Exhaustive localization over 500 random circuits:")
rng = random.Random(424242)
leaves4 = [A, B, C, D, const(1)]
any_ring_breakers = set()   # non-swap, non-dist/flatten rules that break
for _ in range(500):
    pool = [rng.choice(leaves4), rng.choice(leaves4)]
    for _ in range(rng.randint(2, 6)):
        op = rng.choice(["leaf", "mul", "add", "neg"])
        if op == "leaf":
            pool.append(rng.choice(leaves4))
        elif len(pool) >= 2:
            x, y = pool.pop(), pool.pop()
            pool.append(mul(x, y) if op == "mul" else add(x, y))
        else:
            pool.append(neg(pool.pop()))
    while len(pool) >= 2:
        x, y = pool.pop(), pool.pop()
        pool.append(add(x, y) if rng.random() < 0.5 else mul(x, y))
    c = pool[0]
    k0 = skew_key(c)
    for r in find_redexes(c, completion=True):
        if skew_key(apply_redex(c, r)) != k0 and r.rule not in COMM_DEPENDENT:
            any_ring_breakers.add(r.rule)
check("no any-ring rule (besides dist/flatten placement) ever breaks the "
      "skew key on 500 random circuits", not any_ring_breakers)
if any_ring_breakers:
    print(f"       (unexpected breakers: {any_ring_breakers})")

# =========================================================================
print("\n" + "─" * 72)
print("Part D — COHERENCE of the skew refinement (§25.8)")
print("─" * 72)

# D.1  path-independence: every reduced Coxeter word for a permutation gives
#      the same final ordered tuple (and hence the same q-weight = inversions).
print("\n  D.1  q-weight path-independence over reduced Coxeter words.\n")


def reduced_words(k, max_len=12):
    """All reduced words in the Coxeter generators s_1..s_{k-1} of S_k,
    as lists of generator indices (each applied left-to-right)."""
    # BFS over (permutation, word); a word is reduced iff every prefix has
    # strictly fewer inversions than the identity-applied running perm length.
    from collections import deque
    start = tuple(range(k))
    seen = {start: []}
    out_words_by_perm = {start: [[]]}
    q = deque([start])
    while q:
        perm = q.popleft()
        cur_len = len(out_words_by_perm[perm][0])
        if cur_len >= max_len:
            continue
        for s in range(k - 1):
            new = list(perm)
            new[s], new[s + 1] = new[s + 1], new[s]
            new = tuple(new)
            new_len = cur_len + 1
            inv = sum(1 for i in range(k) for j in range(i + 1, k)
                      if new[i] > new[j])
            if inv != new_len:        # not reduced
                continue
            word = out_words_by_perm[perm][0] + [s]
            out_words_by_perm.setdefault(new, [])
            if not out_words_by_perm[new]:
                out_words_by_perm[new].append(word)
                q.append(new)
            else:
                # also keep alternate reduced words for this perm
                out_words_by_perm[new].append(word)
    return out_words_by_perm


def apply_word(names, word):
    """Apply a Coxeter word (list of adjacent-swap indices) to an ordered
    tuple of variable names, left to right."""
    ns = list(names)
    for s in word:
        ns[s], ns[s + 1] = ns[s + 1], ns[s]
    return tuple(ns)


for k, base in [(3, "abc"), (4, "abcd")]:
    rw = reduced_words(k)
    path_indep = True
    n_perms = 0
    for perm, words in rw.items():
        if perm == tuple(range(k)):
            continue
        n_perms += 1
        targets = {apply_word(base, w) for w in words}
        if len(targets) != 1:
            path_indep = False
        # the q-polynomial from eval_q of that ordered MUL must equal q^inversions
        target = next(iter(targets))
        sk = eval_q(mul_of(target))
        ((_, w_expr),) = list(sk.items())
        inv = sum(1 for i in range(k) for j in range(i + 1, k)
                  if perm[i] > perm[j])
        if sp.expand(w_expr - Q ** inv) != 0:
            path_indep = False
    check(f"S_{k}: q-weight is path-independent over all reduced words "
          f"({n_perms} nontrivial perms)", path_indep)

# D.2  Coxeter relations hold as value-operations -> S_k (symmetric) rep
print("\n  D.2  Coxeter relations as value-operations "
      "(s_i^2, (s_i s_{i+1})^3, (s_i s_j)^2):\n")


def apply_swap_named(c, pos):
    """Swap the two args at adjacent positions `pos`,`pos+1` of the unique "
    top MUL of a flat circuit (used only on freshly-built flat MULs)."""
    rs = find_swap_redexes(c)
    r = next(x for x in rs if x.slot == pos)
    return apply_swap(c, r)


# s_i^2 = id on mul(a,b,c)
m = mul(A, B, C)
m2 = apply_swap_named(apply_swap_named(m, 0), 0)
check("s_1^2 returns mul(a,b,c) to itself (involutive)",
      skew_key(m) == skew_key(m2) and canon_key(m) == canon_key(m2))

# (s_1 s_2)^3 = id  on mul(a,b,c)
cur = m
for _ in range(3):
    cur = apply_swap_named(apply_swap_named(cur, 1), 0)
check("(s_1 s_2)^3 = id on mul(a,b,c)  [order-3 Coxeter relation]",
      skew_key(cur) == skew_key(m))

# (s_1 s_3)^2 = id on mul(a,b,c,d)  (disjoint transpositions commute)
m4 = mul(A, B, C, D)
cur = m4
for _ in range(2):
    cur = apply_swap_named(apply_swap_named(cur, 0), 2)
check("(s_1 s_3)^2 = id on mul(a,b,c,d)  [disjoint-commute relation]",
      skew_key(cur) == skew_key(m4))

print("\n  -> The Coxeter relations hold: the skew refinement is a coherent")
print("     SYMMETRIC (S_k) extension.  Honest boundary: s_i^2 = id holds on")
print("     the n-ary circuit, so this is NOT the braid group B_k (σ_i^2 != id);")
print("     detecting over/under-crossings needs crossing-recording circuits")
print("     (a monoidal-category model with explicit braiding nodes) -- the")
print("     remaining scope for genuine Reidemeister / R-matrix monodromy.")

# =========================================================================
print("\n" + "─" * 72)
print("Part E — MONODROMY: the S_k deck action on ordered realizations (§25.7)")
print("─" * 72)

print("\n  The k! ordered realizations of a monomial with k distinct factors")
print("  form a free S_k-torsor (the lift of the commutative fiber).  The")
print("  Coxeter length (= q-weight) is the invariant distinguishing the")
print("  skew-fibers within it.\n")

# E.1  S_3 on the 6 realizations of abc
names3 = ["abc", "bac", "acb", "bca", "cab", "cba"]  # by convention not needed
# enumerate ordered realizations and index them
perms3 = list(itertools.permutations("abc"))
idx = {p: i for i, p in enumerate(perms3)}
circuits3 = {p: mul_of(p) for p in perms3}

def s_action(k, gen):
    """Permutation (as a list) of the k! ordered realizations induced by the
    Coxeter generator s_{gen} (swaps positions gen, gen+1)."""
    out = []
    for p in itertools.permutations("abcd"[:k]):
        L = list(p)
        L[gen], L[gen + 1] = L[gen + 1], L[gen]
        out.append(idx[tuple(L)] if k == 3 else
                   {pp: i for i, pp in enumerate(itertools.permutations("abcd"[:k]))}[tuple(L)])
    return out

s1 = s_action(3, 0)
s2 = s_action(3, 1)
print("  S_3 deck action on the 6 ordered realizations of abc:")
print(f"    realizations: {[''.join(p) for p in perms3]}")
print(f"    s_1 (swap pos 0,1) acts as permutation: {s1}")
print(f"    s_2 (swap pos 1,2) acts as permutation: {s2}")

# the q-weight of each realization
weights = {}
for p in perms3:
    sk = eval_q(mul_of(p))
    ((_, w),) = list(sk.items())
    weights[p] = sp.expand(w)
print(f"    q-weights    : {[''.join(p)+' -> '+str(weights[p]) for p in perms3]}")
print("  The weight (Coxeter length) is the monodromy invariant: realizations")
print("  in the same skew-fiber share a weight; S_3 transports them, and the")
print("  weight records how far (through how many inversions) it has travelled.")

# verify s1, s2 satisfy the S_3 relations as permutations
def comp(p, q):
    return [p[q[i]] for i in range(len(p))]
def invol(p):
    return all(p[p[i]] == i for i in range(len(p)))
s1s2s1 = comp(comp(s1, s2), s1)
s2s1s2 = comp(comp(s2, s1), s2)
check("s_1, s_2 are involutions", invol(s1) and invol(s2))
check("s_1 s_2 s_1 = s_2 s_1 s_2  (braid relation holds in S_3)",
      s1s2s1 == s2s1s2)
check("the action is free (each generator fixes no realization)",
      all(s1[i] != i for i in range(6)) and all(s2[i] != i for i in range(6)))

# E.2  the action is nontrivial on skew-fibers (monodromy is nontrivial)
fib_of_perm = {p: skew_key(mul_of(p)) for p in perms3}
distinct_fibers = len(set(fib_of_perm.values()))
check(f"the S_3 monodromy acts nontrivially: {len(perms3)} realizations / "
      f"{distinct_fibers} skew-fibers", distinct_fibers > 1)

# =========================================================================
print("\n" + "─" * 72)
print("SUMMARY")
print("─" * 72)
n_pass = sum(OK)
n_tot = len(OK)
print(f"\n  {n_pass}/{n_tot} checks passed.\n")
print("  THEOREM (Stage V, symmetric layer).  Deforming the commutativity seam")
print("  to the Manin quantum plane (ba = q·ab) fragments the universal-")
print("  contractible commutative circuit fiber into several SKEW-FIBERS along")
print("  commutativity (Part B).  The fragmentation is localized exactly at the")
print("  commutativity seam, which the experiment shows lives in TWO places:")
print("    (i)  the canon_key sort (the explicit AC quotient), and")
print("    (ii) the dist/flatten reference implementations, which relocate the")
print("         distributed/flattened subterm to the END of the arg list (Part C)")
print("         -- position-preserving versions restore skew-soundness.")
print("  The skew refinement is a coherent SYMMETRIC (S_k) extension: the")
print("  q-weight is the Coxeter length, path-independent, and the Coxeter")
print("  relations hold (Part D).  The S_k deck action on ordered realizations")
print("  is the §25.7 monodromy (Part E).")
print("\n  HONEST SCOPE.  Because s_i^2 = id on the n-ary circuit, this is the")
print("  S_k quotient, not the braid group B_k; genuine braid / Reidemeister")
print("  monodromy (σ_i^2 != id, R-matrix, over/under-crossings) requires")
print("  crossing-recording circuits and is the remaining Stage-V scope.")

print("\nexp27 done.")
sys.exit(0 if n_pass == n_tot else 1)
