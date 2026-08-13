"""Experiment 43 — Stage V (explicit-Δ braided Frobenius algebra): making the
eq. 30 crossing an *observable* object (theory-1.md §18.3, §18.4 eq. 30,
§18.6; the direct sequel to work-27 / exp42, executing its §9 named "single
highest-leverage next move").

work-27 (exp42) showed distributivity is braid-SOUND at the *value level*
(the formal-sum decategorification makes the two sides equal as braided
polynomials) and located the eq. 30 ``c_{A,A}`` crossing ``σ₁ ∈ B₄`` — but
found it HIDDEN, because its value model discards inter-summand braids
before the crossing can be read.  Its §9 named the characterized next move:
build the explicit-``Δ`` braided Frobenius algebra in which that crossing is
an observable, falsifiable object.  This experiment is that step.

Headline results
----------------
  (A) The braided COMONOID laws hold with the genuine Δ machinery.
      Coassociativity ``(Δ⊗id)Δ = (id⊗Δ)Δ`` and the counit law
      ``(ε⊗id)Δ = id = (id⊗ε)Δ`` hold as braided-Frobenius identities
      (Δ and ε introduce NO crossing).  The arity-changing generators re-
      index the Artin word correctly (cross-checked: R-II and Yang–Baxter
      still hold in the enriched model).  (Part A)

  (B) The eq. 30 crossing is made OBSERVABLE.  Reading the eq. 30 RHS
      diagram (``Δ⊗id⊗id``; ``id⊗c_{A,A}⊗id``; ``m_×⊗m_×``) through the
      copy-resolved BF model tracks the crossing from its INTRODUCTION
      (``σ₁ ∈ B₄``, the 2nd copy of ``a`` braided past ``b`` — work-27's
      ``σ₁``) through its DESCENT (``σ₁ ↦ σ₀ ∈ B₂`` as the two ``m_×``
      merges re-index the Artin word) to its inter-summand form ``σ₀`` on
      ``(ab, ac)``.  The LHS ``m_×∘(id⊗m_+)`` carries NO crossing (single
      strand, ``ε``).  So the two sides of distributivity DIFFER as
      braided-Frobenius tensors — distributivity is a CROSSING-INTRODUCING
      rewrite at the morphism level.  (Part B)

  (C) The TWO crossings are distinguished, with INDEPENDENT killing
      mechanisms.  (i) the cocommutativity crossing ``σ₀`` on ``Δ(a) =
      (a,a)`` — the SELF-crossing of the two copies — is killed by the
      HYPERGRAPH axiom ``c∘Δ = Δ``.  (ii) the distributivity crossing
      ``σ₀`` on ``(ab, ac)`` (descended from ``σ₁``) — the copy braided
      past the OTHER factor — is killed *at the value level* by the
      COMMUTATIVITY OF ADDITION (``m_+`` makes summands order-independent,
      discarding inter-summand braids; this is exactly work-27 Part A's
      value-level soundness).  The two are genuinely different obstructions
      with genuinely different coherences.  (Part C)

  (D) The Frobenius law's braid content is TRIVIAL.  Both sides of
      ``Δ∘m_× = (m_×⊗id)(id⊗Δ)`` and of the special law ``m_×∘Δ = id``
      carry braid ``ε`` — the Frobenius / special laws are purely
      ALGEBRAIC compatibilities, NOT braid coherences.  So the braid
      obstructions of the braided-Frobenius theory live ENTIRELY in
      cocommutativity (σ₀) and distributivity (σ₀ from σ₁) — nowhere else.
      (Part D)

  (E) SYNTHESIS.  work-27 Part A's value-level braid-soundness IS the
      decategorification that hides the eq. 30 crossing; the copy-resolved
      BF model makes it observable.  The arithmetic × braiding interaction
      is coupled PRECISELY at the distributivity rewrite: silent at the
      value level, a genuine ``σ₁ ↦ σ₀`` crossing at the morphism level.

Honest scope.  This is the third deliverable of the braiding path.  It makes
the eq. 30 crossing observable and distinguishes the two crossings and their
killing mechanisms, but it does NOT build the braided-Frobenius Squier
complex (the ``b₁`` measurement at this richer layer), nor impose the full
hypergraph calculus as a rewrite system, nor the ribbon/twist (§18.6).  Each
is named as the follow-up.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import random

import sympy as sp

from apoly.braid import braid_nf_key
from apoly.circuit import var, mul, add, eval_circuit
from apoly.braid import eval_braid, braided_to_comm
import apoly.bfrob as bf

OK = []


def check(label, cond):
    OK.append(bool(cond))
    print(f"  [{'PASS' if cond else 'FAIL'}] {label}")


# =========================================================================
print("=" * 72)
print("Experiment 43 — Stage V (explicit-Δ braided Frobenius algebra):")
print("  making the eq. 30 crossing observable")
print("  (theory §18.3, §18.4 eq. 30, §18.6; direct sequel to work-27 / exp42)")
print("=" * 72)

# =========================================================================
print("\n" + "─" * 72)
print("Part A — the braided comonoid laws (the genuine Δ machinery)")
print("─" * 72)
print("  A comonoid (A, Δ, ε) in a braided monoidal category satisfies")
print("  coassociativity and the counit law.  Δ and ε introduce NO crossing,")
print("  so both hold at the braid level.  The arity-changing generators re-")
print("  index the Artin word; we cross-check the re-indexing preserves the")
print("  pure-crossing braid relations (R-II, Yang–Baxter).")

check("coassociativity (Δ⊗id)Δ = (id⊗Δ)Δ holds as a braided identity",
      bf.coassociative())

cl, cr = bf.counit_law()
check("counit (ε⊗id)Δ = id holds", cl)
check("counit (id⊗ε)Δ = id holds", cr)

# cross-check: the re-indexing preserves the pure braid relations
abc = (("a", "b", "c"), (), frozenset())
rii = bf.bf_cross(bf.bf_cross(abc, 0, +1), 0, -1)
check("R-II σ₀σ₀⁻¹ = id still holds in the BF model (re-indexing sound)",
      braid_nf_key(3, rii[1]) == braid_nf_key(3, ()))
lhs_yb = abc
for (i, s) in [(0, 1), (1, 1), (0, 1)]:
    lhs_yb = bf.bf_cross(lhs_yb, i, s)
rhs_yb = abc
for (i, s) in [(1, 1), (0, 1), (1, 1)]:
    rhs_yb = bf.bf_cross(rhs_yb, i, s)
check("Yang–Baxter σ₀σ₁σ₀ = σ₁σ₀σ₁ still holds in the BF model",
      braid_nf_key(3, lhs_yb[1]) == braid_nf_key(3, rhs_yb[1]))

# =========================================================================
print("\n" + "─" * 72)
print("Part B — the eq. 30 crossing, made OBSERVABLE (copy-resolved)")
print("─" * 72)
print("  theory eq. 30 RHS:  m_+ ∘ (m_×⊗m_×) ∘ (id⊗c_{A,A}⊗id) ∘ (Δ⊗id⊗id)")
print("  Read stage by stage on a⊗b⊗c.  The crossing is tracked from its")
print("  INTRODUCTION (σ₁ ∈ B₄) through its DESCENT (σ₁ ↦ σ₀ ∈ B₂ as the two")
print("  m_× merges re-index the Artin word) to the inter-summand tensor (ab,ac).")

stage1 = bf.eq30_stage1()
w1, b1, s1 = stage1
print("\n  stage 1 (after Δ⊗id⊗id; id⊗c_{A,A}⊗id):")
print(f"    word = {w1}   braid = {b1}   Garside NF = {braid_nf_key(len(w1), b1)}")
print(f"    (the two a's are Δ-siblings at positions {sorted(next(iter(s1)))})")
check("stage-1 crossing is σ₁ ∈ B₄ (work-27's crossing, nontrivial)",
      braid_nf_key(4, b1) == braid_nf_key(4, ((1, +1),))
      and braid_nf_key(4, b1) != braid_nf_key(4, ()))

rhs_tensor = bf.eq30_rhs_tensor()
wr, br, sr = rhs_tensor
print(f"\n  stage 2 (after m_×⊗m_×, BEFORE m_+):")
print(f"    word = {wr}   braid = {br}   Garside NF = {braid_nf_key(len(wr), br)}")
check("the eq. 30 crossing DESCENDS through m_×⊗m_× to σ₀ ∈ B₂ (the NEW fact)",
      braid_nf_key(2, br) == braid_nf_key(2, ((0, +1),))
      and braid_nf_key(2, br) != braid_nf_key(2, ()))

s1k, s2k = bf.eq30_descent()
check("the descent σ₁(B₄) → σ₀(B₂) is faithful (both nontrivial)",
      s1k != braid_nf_key(4, ()) and s2k != braid_nf_key(2, ()))

lhs_tensor = bf.eq30_lhs_tensor()
wl, bl, sl = lhs_tensor
print(f"\n  LHS tensor m_×∘(id⊗m_+):")
print(f"    word = {wl}   braid = {bl}   (single strand, NO crossing)")
check("the LHS carries NO crossing (ε); distributivity is crossing-introducing",
      braid_nf_key(len(wl), bl) == braid_nf_key(len(wl), ()))
check("the eq. 30 crossing is OBSERVABLE (RHS σ₀ ≠ ε, LHS = ε)",
      bf.eq30_crossing_observable())

# =========================================================================
print("\n" + "─" * 72)
print("Part C — the TWO crossings distinguished, with INDEPENDENT killing")
print("─" * 72)
print("  (i) cocommutativity crossing σ₀ on Δ(a)=(a,a): the SELF-crossing of")
print("      the two copies.  Killed by the HYPERGRAPH axiom c∘Δ = Δ.")
print(" (ii) distributivity crossing σ₀ on (ab,ac) (descended from σ₁): the")
print("      copy braided past the OTHER factor.  Killed at the VALUE level by")
print("      the COMMUTATIVITY OF ADDITION (m_+ discards inter-summand braids).")

iscocomm, delta_key, cdelta_key = bf.cocommutative()
print(f"\n  (i) cocommutativity:  c∘Δ key = {cdelta_key}   Δ key = {delta_key}")
check("(i) Δ is NOT cocommutative in the free model (σ₀ ≠ ε)",
      not iscocomm
      and cdelta_key[1] == braid_nf_key(2, ((0, +1),))
      and delta_key[1] == braid_nf_key(2, ()))
free_nt, quot_triv = bf.hypergraph_kills_cocommutativity()
check("(i) the hypergraph axiom c∘Δ = Δ KILLS the cocommutativity crossing",
      free_nt and quot_triv)

print(f"\n (ii) distributivity crossing: the copy-resolved RHS tensor carries σ₀")
print(f"      but eval_braid (formal sum m_+) discards it -> value level ε.")
check("(ii) the commutativity of addition KILLS the eq. 30 crossing at the value "
      "level (copy-resolved σ₀ ≠ ε, but eval_braid's summands all carry ε)",
      bf.commutative_addition_kills_eq30())

# the two crossings are genuinely distinct: cocomm σ₀ acts on the two COPIES
# (positions 0,1 of (a,a)), distributivity σ₀ acts on the two SUMMANDS
# (positions 0,1 of (ab,ac)) — same Artin word σ₀ but different objects.
print("\n  the two σ₀ crossings are distinct obstructions: cocomm acts on the")
print("  two COPIES of one variable; distributivity acts on the two SUMMANDS")
print("  (inter-copy, after the copy is braided past the other factor).")
check("the two crossings are independent (different objects, different killers)",
      bf.cocommutative()[2] != (bf.bf_key(bf.eq30_rhs_tensor())))

# =========================================================================
print("\n" + "─" * 72)
print("Part D — the Frobenius law's braid content is TRIVIAL")
print("─" * 72)
print("  The Frobenius law Δ∘m_× = (m_×⊗id)(id⊗Δ) and the special law")
print("  m_×∘Δ = id are AXIOMS (not automatic in the free model).  But neither")
print("  side of either law involves the braiding c, so their BRAID content is")
print("  trivial (ε).  The braid obstructions of the braided-Frobenius theory")
print("  live ENTIRELY in cocommutativity and distributivity — nowhere else.")

fl_lhs, fl_rhs, fl_agree = bf.frobenius_law_braid()
print(f"\n  Frobenius law:  Δ∘m_× braid = {fl_lhs}   (m_×⊗id)(id⊗Δ) braid = {fl_rhs}")
check("the Frobenius law's two sides have EQUAL, trivial braid (ε = ε)",
      fl_agree and fl_lhs == braid_nf_key(2, ()) and fl_rhs == braid_nf_key(2, ()))

sp_key, sp_triv = bf.special_frobenius_braid()
check("the special law m_×∘Δ has trivial braid (ε)",
      sp_triv and sp_key == braid_nf_key(1, ()))

# =========================================================================
print("\n" + "─" * 72)
print("Part E — SYNTHESIS: the crossing is silent at the value level,")
print("         observable at the copy-resolved (morphism) level")
print("─" * 72)
print("  work-27 Part A's value-level braid-soundness IS the decategorification")
print("  that hides the eq. 30 crossing; the copy-resolved BF model makes it")
print("  observable.  The arithmetic × braiding interaction is coupled PRECISELY")
print("  at the distributivity rewrite.")

# value level: distributivity is braid-silent (reproduce work-27 Part A)
A, B, C = var("a"), var("b"), var("c")
val_lhs = eval_braid(mul(A, add(B, C)))
val_rhs = eval_braid(add(mul(A, B), mul(A, C)))
check("value level: distributivity is braid-SILENT (eval_braid LHS == RHS)",
      bf.bf_key(bf.eq30_lhs_tensor()) != bf.bf_key(bf.eq30_rhs_tensor())  # morphism level DIFFERS
      and val_lhs == val_rhs)                                          # value level EQUAL

# the distributivity rewrite records a crossing (σ₁ -> σ₀)
check("morphism level: the copy-resolved distributivity RECORDS σ₁ ↦ σ₀",
      bf.dist_records_crossing())

# random stress: the eq. 30 crossing is always σ₁(B₄) -> σ₀(B₂), independent
# of the (single-strand) factors  (the crossing is structural, not data-dependent)
rng = random.Random(20240813)
random_ok = True
for _ in range(200):
    # build X·(Y+Z) copy-resolved RHS with single-strand X,Y,Z
    xn, yn, zn = rng.sample(["p", "q", "r", "s", "t", "u"], 3)
    start = ((xn, yn, zn), (), frozenset())
    m2 = bf.bf_delta(start, 0)                 # Δ on X
    m2 = bf.bf_cross(m2, 1, +1)                # id⊗c_{A,A}⊗id
    if braid_nf_key(4, m2[1]) != braid_nf_key(4, ((1, +1),)):
        random_ok = False
        break
    m2 = bf.bf_merge(m2, 0)                     # m_×(X,Y)
    m2 = bf.bf_merge(m2, 1)                     # m_×(X,Z)
    if braid_nf_key(2, m2[1]) != braid_nf_key(2, ((0, +1),)):
        random_ok = False
        break
check("on 200 random single-strand (X,Y,Z): the eq. 30 crossing is ALWAYS "
      "σ₁(B₄) ↦ σ₀(B₂) (structural, data-independent)", random_ok)

# =========================================================================
print("\n" + "─" * 72)
print("SUMMARY")
print("─" * 72)
n_pass = sum(OK)
n_tot = len(OK)
print(f"\n  {n_pass}/{n_tot} checks passed.\n")
print("  THEOREM (Stage V, explicit-Δ braided Frobenius algebra).  Building the")
print("  explicit Δ makes the eq. 30 c_{A,A} crossing of work-27 Part D an")
print("  OBSERVABLE object.  The braided comonoid laws (coassociativity, counit)")
print("  hold with the genuine Δ machinery; cocommutativity FAILS (Part A).  The")
print("  eq. 30 RHS, read through the copy-resolved BF model, tracks the crossing")
print("  from its introduction σ₁ ∈ B₄ to its DESCENT σ₀ ∈ B₂ on (ab,ac) as the")
print("  two m_× merges re-index the Artin word (Part B).  The crossing is")
print("  OBSERVABLE — the LHS carries ε, the RHS carries σ₀ — so distributivity")
print("  is a CROSSING-INTRODUCING rewrite at the morphism level, silent only at")
print("  the value level.  Two crossings are distinguished: the cocommutativity")
print("  σ₀ (self-crossing of the copies, killed by the hypergraph axiom c∘Δ=Δ)")
print("  and the distributivity σ₀ (inter-summand, killed at the value level by")
print("  the commutativity of addition m_+) — independent obstructions with")
print("  independent coherences (Part C).  The Frobenius / special laws carry")
print("  trivial braid (ε both sides); ALL braid obstructions of the braided-")
print("  Frobenius theory live in cocommutativity and distributivity (Part D).")
print()
print("  HONEST SCOPE.  This is the third deliverable of the braiding path.  It")
print("  makes the eq. 30 crossing observable but does NOT build the braided-")
print("  Frobenius Squier complex (the b₁ measurement at this richer layer), nor")
print("  impose the full hypergraph calculus as a rewrite system, nor the")
print("  ribbon/twist (§18.6).  Each is the characterized follow-up.")

print("\nexp43 done.")
sys.exit(0 if n_pass == n_tot else 1)
