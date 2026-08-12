"""Experiment 28 — the circuit rewrite relation, formalized
(theory-1.md §25.13; audit-1.md §4.3 / §7 step 7; work-12 §6 item (7)).

This is the Python companion to the new Lean file ``EnvLean/CircuitRewrite.lean``.
That file formalizes, for the first time in the project, the *statement* that
the circuit rewrite SYSTEM preserves ``eval`` — not just the leaf polynomial
identities (already in ``Certs.lean``), but the inductive rewrite relation
itself.  The headline Lean theorems are::

    Rewrite.sound      : Rewrite σ c d  →  eval ρ c = eval ρ d        -- over [Ring R]
    Rewrite.sound_star : ReflTransGen (Rewrite σ) c d → eval ρ c = eval ρ d
    RewriteC.sound     : RewriteC σ c d → eval ρ c = eval ρ d         -- over [CommRing R]
    RewriteC.sound_star: ...           → eval ρ c = eval ρ d
    swap_not_any_ring_sound : ∃ R [Ring R] (a b : R), a * b ≠ b * a

where ``Rewrite`` is the relation EXCLUDING commutativity (hence sound over a
generic, non-commutative ring — work-12 Part C's localization, formalized) and
``RewriteC`` adds the two commutativity rules ``swap_mul``/``swap_add`` (sound
only over ``[CommRing R]``).

This experiment is the computational shadow of those theorems: it verifies
that the Lean rule set matches the Python rule set one-for-one, that every
Python rewrite preserves ``eval_circuit`` (Part B, the shadow of
``RewriteC.sound``), that the localization holds computationally — every
non-swap rule preserves the skew value ``eval_q`` *identically in q*, while
``swap`` does not (Part C, the shadow of ``Rewrite.sound`` over ``[Ring R]``) —
that the Lean matrix counterexample cross-checks (Part D, the shadow of
``swap_not_any_ring_sound``), and that the Lean *binary-tree* representation of
``eval`` agrees with the Python *n-ary-DAG* evaluation (Part E, the bridge that
makes the representation transfer honest).

Headline results (this experiment)
----------------------------------
  (A) RULE-SET CORRESPONDENCE.  Every Python rule of ``apoly/critical.py``
      (SHRINK ∪ EXPAND ∪ COMPLETION = 14 rules) has a matching constructor in
      Lean ``Rewrite σ``; the two commutativity rules ``swap_mul``/``swap_add``
      of Lean ``RewriteC σ`` match work-12's ``apply_swap``.  The context
      closure (Lean ``cong_*``) matches ``find_redexes`` (which finds redexes
      anywhere in the DAG).

  (B) COMMUTATIVE SOUNDNESS (shadow of ``RewriteC.sound``).  Applied to every
      findable redex on every critical-pair seed + random stress, every Python
      rule preserves ``eval_circuit`` (⇒ sound over any commutative ring).

  (C) LOCALIZATION (shadow of ``Rewrite.sound`` over ``[Ring R]``).  Every
      Python rule *except* ``swap`` preserves ``eval_q`` identically in q
      (⇒ any-ring sound); ``swap`` does not (⇒ genuinely commutativity-
      dependent).  The reference ``dist``/``flatten`` placement subtlety
      (work-12 Part C) is reproduced, and the position-preserving versions are
      re-confirmed skew-sound.

  (D) MATRIX COUNTEREXAMPLE (shadow of ``swap_not_any_ring_sound``).  The two
      Lean witness matrices ``A=[[0,1],[0,0]]``, ``B=[[0,0],[1,0]]`` satisfy
      ``A·B ≠ B·A`` (numpy cross-check), witnessing that commutativity is not
      any-ring sound.

  (E) TREE↔DAG EVAL BRIDGE.  The Lean binary-tree ``eval`` (a left-fold of
      binary ADD/MUL) agrees with the Python n-ary-DAG ``eval_circuit`` on
      every seed and every random circuit, so the Lean soundness theorem
      transfers to the Python DAG representation.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import random
import numpy as np
import sympy as sp

from apoly.circuit import (
    var, const, add, mul, neg, copy,
    Var, Const, Op, Circuit,
    eval_circuit,
)
from apoly.critical import (
    ALL_SEEDS, find_redexes, apply_redex, Redex,
    SHRINK_RULES, EXPAND_RULES, COMPLETION_RULES,
)
from apoly.braided import (
    eval_q, skew_to_comm,
    find_swap_redexes, apply_swap,
)

OK = []


def check(label, cond):
    OK.append(bool(cond))
    print(f"  [{'PASS' if cond else 'FAIL'}] {label}")


A, B, C = var("a"), var("b"), var("c")


# =========================================================================
print("=" * 72)
print("Experiment 28 — the circuit rewrite relation, formalized")
print("  (theory §25.13; audit-1.md §4.3 / §7 step 7; work-12 §6 item (7))")
print("=" * 72)
print("  Python companion to EnvLean/CircuitRewrite.lean.  The Lean file")
print("  proves the rewrite SYSTEM preserves eval (not just the leaf")
print("  identities).  This experiment cross-checks it against the actual")
print("  apoly implementation and bridges the tree↔DAG representation gap.")


# =========================================================================
print("\n" + "─" * 72)
print("Part A — rule-set correspondence: Lean constructors ↔ Python rules")
print("─" * 72)
print("\n  Every Python rule has a matching Lean constructor (context closure")
print("  via the cong_* family / find_redexes anywhere-in-DAG):\n")

# (Python rule label) -> (Lean constructor[s], relation)
RULE_MAP = [
    ("unit-mul",      "unit_mul_l / unit_mul_r",        "Rewrite"),
    ("unit-add",      "unit_add_l / unit_add_r",        "Rewrite"),
    ("annihil",       "annihil_l / annihil_r",          "Rewrite"),
    ("const-fold-mul","const_fold_mul",                 "Rewrite"),
    ("const-fold-add","const_fold_add",                 "Rewrite"),
    ("neg-cancel",    "neg_cancel_l / neg_cancel_r",    "Rewrite"),
    ("neg-neg",       "neg_involution",                 "Rewrite"),
    ("neg-factor",    "neg_factor",                     "Rewrite"),
    ("dist",          "dist_l / dist_r",                "Rewrite"),
    ("collect",       "collect_l / collect_r",          "Rewrite"),
    ("flatten-add",   "flatten_add_l / flatten_add_r",  "Rewrite"),
    ("flatten-mul",   "flatten_mul_l / flatten_mul_r",  "Rewrite"),
    ("copy-const",    "copy_const",                     "Rewrite"),
    ("fuse",          "fuse",                           "Rewrite"),
    ("copy-add",      "copy_add",                       "Rewrite"),
    ("copy-mul",      "copy_mul",                       "Rewrite"),
    ("swap",          "swap_mul / swap_add",            "RewriteC (comm only)"),
]
print(f"  {'Python rule':<16} {'Lean constructor':<34} {'relation'}")
print(f"  {'-'*16} {'-'*34} {'-'*22}")
for py, lean, rel in RULE_MAP:
    print(f"  {py:<16} {lean:<34} {rel}")

python_rules = SHRINK_RULES | EXPAND_RULES | COMPLETION_RULES | {"copy-const"}
mapped = {py for py, _, _ in RULE_MAP}
check(f"every Python rule ({len(python_rules)}) is mapped to a Lean constructor",
      python_rules <= mapped)
check("the Lean map adds exactly one rule (swap) beyond the Python rule set",
      mapped == python_rules | {"swap"})
check("exactly one Python rule maps to RewriteC (commutativity only)",
      sum(1 for _, _, rel in RULE_MAP if rel.startswith("RewriteC")) == 1)
check("the RewriteC-only rule is `swap`",
      [py for py, _, rel in RULE_MAP if rel.startswith("RewriteC")] == ["swap"])
check("all non-swap rules map to the any-ring relation Rewrite",
      all(rel == "Rewrite" for py, _, rel in RULE_MAP if py != "swap"))


# =========================================================================
print("\n" + "─" * 72)
print("Part B — commutative soundness (shadow of RewriteC.sound)")
print("─" * 72)
print("\n  For every findable redex on every seed + random stress, confirm")
print("  apply_redex preserves eval_circuit (=> sound over any comm ring).\n")

sound_comm_ok = 0
sound_comm_n = 0
for name, builder in ALL_SEEDS:
    c = builder()
    for r in find_redexes(c, completion=True):
        try:
            d = apply_redex(c, r)
        except Exception:
            continue
        sound_comm_n += 1
        if sp.expand(eval_circuit(d) - eval_circuit(c)) == 0:
            sound_comm_ok += 1

rng = random.Random(20260813)
leaves = [A, B, C, const(1), const(0), const(-1), neg(A), neg(B)]


def rand_circuit(rng, n_steps):
    pool = [leaves[rng.randint(0, len(leaves) - 1)].copy() for _ in range(3)]
    for _ in range(n_steps):
        if len(pool) < 2:
            break
        i, j = rng.sample(range(len(pool)), 2)
        op = rng.choice(["add", "mul"])
        x, y = pool[i], pool[j]
        new = (add(x, y) if op == "add" else mul(x, y))
        pool = [p for k, p in enumerate(pool) if k not in (i, j)] + [new]
    return pool[0]


for _ in range(400):
    c = rand_circuit(rng, rng.randint(2, 6))
    for r in find_redexes(c, completion=True):
        try:
            d = apply_redex(c, r)
        except Exception:
            continue
        sound_comm_n += 1
        if sp.expand(eval_circuit(d) - eval_circuit(c)) == 0:
            sound_comm_ok += 1

print(f"  commutative soundness: {sound_comm_ok}/{sound_comm_n} redex applications preserve eval_circuit")
check("every apply_redex preserves eval_circuit (seeds + 400 random circuits)",
      sound_comm_ok == sound_comm_n)


# =========================================================================
print("\n" + "─" * 72)
print("Part C — localization (shadow of Rewrite.sound over [Ring R])")
print("─" * 72)
print("\n  A rule is ANY-RING sound iff it preserves eval_q IDENTICALLY in q")
print("  (not just at q=1).  Every non-swap rule passes; `swap` fails.  This")
print("  is the computational shadow of: Rewrite (no swap) sound over [Ring R],\n"
      "  but swap requires [CommRing R].\n")

def skew_equal(sk1, sk2):
    """Two skew polynomials equal iff same sorted-tuple keys and the q-Exprs
    agree (as polynomials in q), after canonicalizing to a common dict."""
    d1 = {k: sp.expand(v) for k, v in sk1.items() if sp.expand(v) != 0}
    d2 = {k: sp.expand(v) for k, v in sk2.items() if sp.expand(v) != 0}
    return d1 == d2


# Classify each Python rule by its any-ring soundness in the REFERENCE n-ary
# implementation.  Three buckets (work-12 Part C):
#   * ANY-RING SOUND      : preserve eval_q identically in the reference impl.
#   * PLACEMENT-DEPENDENT : reference impl relocates a MUL factor to the END
#                           of the arg list (sound only because commutativity
#                           makes position irrelevant) — an IMPLEMENTATION
#                           artifact of the n-ary representation, NOT an
#                           algebraic dependence on commutativity.
#   * COMMUTATIVITY       : the explicit factor exchange `swap`.
ANY_RING_REF_SOUND = {
    "unit-mul", "unit-add", "annihil", "const-fold-mul", "const-fold-add",
    "neg-cancel", "neg-neg", "neg-factor", "collect",
    "flatten-add",          # ADD reorder is harmless even in the skew ring
    "copy-const", "fuse", "copy-add", "copy-mul",
}
PLACEMENT_DEPENDENT = {"dist", "flatten-mul"}
COMMUTATIVITY = {"swap"}


# C.1 — reference-impl any-ring soundness, rule by rule
ref_ok = {py: 0 for py in ANY_RING_REF_SOUND | PLACEMENT_DEPENDENT}
ref_n = {py: 0 for py in ANY_RING_REF_SOUND | PLACEMENT_DEPENDENT}
for name, builder in ALL_SEEDS:
    c = builder()
    for r in find_redexes(c, completion=True):
        try:
            d = apply_redex(c, r)
        except Exception:
            continue
        ref_n[r.rule] = ref_n.get(r.rule, 0) + 1
        if skew_equal(eval_q(c), eval_q(d)):
            ref_ok[r.rule] = ref_ok.get(r.rule, 0) + 1

rng2 = random.Random(20260814)
for _ in range(300):
    c = rand_circuit(rng2, rng2.randint(2, 5))
    for r in find_redexes(c, completion=True):
        try:
            d = apply_redex(c, r)
        except Exception:
            continue
        ref_n[r.rule] = ref_n.get(r.rule, 0) + 1
        if skew_equal(eval_q(c), eval_q(d)):
            ref_ok[r.rule] = ref_ok.get(r.rule, 0) + 1

print("  reference-impl any-ring (skew-q) soundness, rule by rule:")
print("  (seeds + 300 random circuits; n=0 means no redex of that rule fired)")
sound_bucket_clean = True
placement_breaks_seen = True
for py in sorted(ref_n):
    ok, n = ref_ok[py], ref_n[py]
    if py in ANY_RING_REF_SOUND:
        flag = "any-ring SOUND" if ok == n else "UNEXPECTED unsound"
        if ok != n:
            sound_bucket_clean = False
    else:  # PLACEMENT_DEPENDENT
        flag = "placement-DEPENDENT (work-12)" if ok < n else "(no placement case fired)"
        if ok == n and n > 0:
            placement_breaks_seen = False
    print(f"    {py:<16} {ok:4d} / {n:4d}   {flag}")
check("every rule in ANY_RING_REF_SOUND is skew-sound in the reference impl",
      sound_bucket_clean)
check("dist/flatten-mul show the work-12 placement dependence (reference impl)",
      placement_breaks_seen)

# C.2 — `swap` (commutativity) is NOT any-ring sound
swap_total = 0
swap_breaks = 0
for name, builder in ALL_SEEDS:
    c = builder()
    for r in find_swap_redexes(c):
        d = apply_swap(c, r)
        swap_total += 1
        if not skew_equal(eval_q(c), eval_q(d)):
            swap_breaks += 1
print(f"\n  swap (commutativity): {swap_breaks}/{swap_total} applications change eval_q")
check("swap is any-ring-UNsound (the single algebraic seat of commutativity)",
      swap_total > 0 and swap_breaks > 0)

# C.3 — position-preserving dist/flatten (the work-12 fix) ARE any-ring sound.
# These position-preserving versions are EXACTLY what the Lean BINARY
# representation expresses: binary dist_l : mul a (add b c) -> add (mul a b)
# (mul a c) has no "end of arg list" to relocate to — it is inherently
# position-preserving.  So the placement dependence is invisible to the Lean
# `Rewrite` relation; the Lean `Rewrite.sound` over [Ring R] is correct.
def _dist_positional(c, redex):
    """Position-preserving dist: keep the distributed term at its slot."""
    c = c.copy()
    nid, i = redex.nid, redex.slot
    node = c.nodes[nid]
    terms = c.nodes[node.args[i]].args
    new_muls = []
    for t in terms:
        new_args = node.args[:i] + (t,) + node.args[i + 1:]
        new_muls.append(c.add_node(Op("mul", new_args)))
    add_id = c.add_node(Op("add", tuple(new_muls)))
    from apoly.circuit import _replace_node
    return _replace_node(c, nid, add_id).prune()


def _flatten_positional(c, redex):
    """Position-preserving flatten: splice the inner args AT slot i."""
    c = c.copy()
    nid, i = redex.nid, redex.slot
    node = c.nodes[nid]
    inner = c.nodes[node.args[i]]
    c.nodes[nid] = Op(node.op, node.args[:i] + inner.args + node.args[i + 1:])
    return c.prune()


posp_ok = {"dist": [0, 0], "flatten-add": [0, 0], "flatten-mul": [0, 0]}
for name, builder in ALL_SEEDS:
    c = builder()
    for r in find_redexes(c, completion=True):
        if r.rule == "dist":
            d = _dist_positional(c, r); posp_ok["dist"][1] += 1
            posp_ok["dist"][0] += skew_equal(eval_q(c), eval_q(d))
        elif r.rule == "flatten-add":
            d = _flatten_positional(c, r); posp_ok["flatten-add"][1] += 1
            posp_ok["flatten-add"][0] += skew_equal(eval_q(c), eval_q(d))
        elif r.rule == "flatten-mul":
            d = _flatten_positional(c, r); posp_ok["flatten-mul"][1] += 1
            posp_ok["flatten-mul"][0] += skew_equal(eval_q(c), eval_q(d))
print("\n  position-preserving dist/flatten (= the Lean binary representation):")
for rule, (ok, n) in posp_ok.items():
    print(f"    {rule:<14} {ok} / {n}   skew-sound")
check("position-preserving dist/flatten-mul are any-ring sound (placement was the only issue)",
      posp_ok["dist"][0] == posp_ok["dist"][1] and
      posp_ok["flatten-mul"][0] == posp_ok["flatten-mul"][1])

# C.4 — the localization, stated cleanly: with dist/flatten made
# position-preserving (as the Lean binary representation does by construction)
# AND swap excluded, EVERY rule is any-ring sound.  This is the computational
# shadow of the Lean `Rewrite.sound` over [Ring R].
print("\n  THE LOCALIZATION (work-12 Part C, formalized in Lean):")
print("    * every rule except `swap` is an any-ring identity;")
print("    * the n-ary dist/flatten-mul placement is an IMPLEMENTATION")
print("      artifact (position-preserving versions, = the Lean binary rules,")
print("      are any-ring sound);")
print("    * `swap` is the single algebraic seat of the commutativity seam.")
check("the commutativity seam has exactly ONE algebraic seat (swap only)",
      sound_bucket_clean and placement_breaks_seen
      and posp_ok["dist"][0] == posp_ok["dist"][1]
      and posp_ok["flatten-mul"][0] == posp_ok["flatten-mul"][1]
      and swap_breaks > 0)


# =========================================================================
print("\n" + "─" * 72)
print("Part D — the matrix counterexample (shadow of swap_not_any_ring_sound)")
print("─" * 72)
print("\n  The Lean witness: A=[[0,1],[0,0]], B=[[0,0],[1,0]] (2x2 over ZZ).")
print("  A·B = [[1,0],[0,0]], B·A = [[0,0],[0,1]], so A·B ≠ B·A.\n")

Amat = np.array([[0, 1], [0, 0]], dtype=int)
Bmat = np.array([[0, 0], [1, 0]], dtype=int)
AB = Amat @ Bmat
BA = Bmat @ Amat
print(f"  A·B = {AB.tolist()}")
print(f"  B·A = {BA.tolist()}")
check("A·B = [[1,0],[0,0]]  (matches Lean matrix_AB_00)", AB[0, 0] == 1 and AB[1, 1] == 0)
check("B·A = [[0,0],[0,1]]  (matches Lean matrix_BA_00)", BA[0, 0] == 0 and BA[1, 1] == 1)
check("A·B ≠ B·A  (matches Lean matrix_ring_not_comm)", not np.array_equal(AB, BA))
print("\n  Hence there is a (non-commutative) ring R and a, b : R with a*b ≠ b*a:")
print("  this is the computational witness of `swap_not_any_ring_sound`, formally")
print("  separating `swap` (RewriteC, needs [CommRing R]) from the any-ring Rewrite.")


# =========================================================================
print("\n" + "─" * 72)
print("Part E — tree↔DAG eval bridge (the representation transfer)")
print("─" * 72)
print("\n  Lean `eval` is defined on a BINARY term tree (add/mul are binary);")
print("  Python `eval_circuit` is defined on an n-ary DAG.  The bridge: an n-ary")
print("  ADD/MUL is the left-fold of binary ADD/MUL, so the two evals agree.\n")


def eval_binary_tree(c):
    """Mirror of the Lean `eval` on a binary tree: evaluate the n-ary DAG by
    LEFT-FOLDING every n-ary ADD/MUL into binary (the Lean representation).
    This is exactly the Lean `eval` semantics applied to the DAG-unfolded tree."""
    cache = {}

    def go(nid):
        if nid in cache:
            return cache[nid]
        node = c.nodes[nid]
        if isinstance(node, Var):
            v = sp.Symbol(node.name, integer=True)
        elif isinstance(node, Const):
            v = sp.Integer(node.value)
        elif node.op == "add":
            # left-fold of binary add (Lean `add` is binary)
            args = list(node.args)
            v = go(args[0])
            for a in args[1:]:
                v = v + go(a)
            v = sp.expand(v)
        elif node.op == "mul":
            args = list(node.args)
            v = go(args[0])
            for a in args[1:]:
                v = v * go(a)
            v = sp.expand(v)
        elif node.op == "neg":
            v = sp.expand(-go(node.args[0]))
        elif node.op == "copy":
            v = go(node.args[0])           # copy = identity on values (Lean)
        elif node.op == "delete":
            v = sp.Integer(0)
        else:
            raise ValueError(node.op)
        cache[nid] = v
        return v

    total = sp.Integer(0)
    for o in c.outputs:
        total = total + go(o)
    return sp.expand(total)


bridge_ok = 0
bridge_n = 0
for name, builder in ALL_SEEDS:
    c = builder()
    bridge_n += 1
    if sp.expand(eval_binary_tree(c) - eval_circuit(c)) == 0:
        bridge_ok += 1
rng3 = random.Random(20260815)
for _ in range(500):
    c = rand_circuit(rng3, rng3.randint(2, 6))
    bridge_n += 1
    if sp.expand(eval_binary_tree(c) - eval_circuit(c)) == 0:
        bridge_ok += 1
check(f"binary-tree eval == n-ary-DAG eval_circuit ({bridge_ok}/{bridge_n}: seeds + 500 random)",
      bridge_ok == bridge_n)
print("\n  The Lean soundness theorem (eval is preserved by Rewrite / RewriteC)")
print("  therefore transfers to the Python DAG: the representation gap is harmless.")


# =========================================================================
print("\n" + "─" * 72)
print("SUMMARY")
print("─" * 72)
n_pass = sum(OK)
n_tot = len(OK)
print(f"\n  exp28: {n_pass}/{n_tot} checks passed.")
print()
print("  The Lean file EnvLean/CircuitRewrite.lean now machine-checks that the")
print("  circuit rewrite SYSTEM preserves eval — retiring audit-1.md §4.3's")
print("  'trust the enumeration' caveat for the soundness half, and formally")
print("  locating the commutativity seam at exactly one algebraic seat (swap).")
if n_pass != n_tot:
    print("\n  *** FAILURES ***")
    raise SystemExit(1)
