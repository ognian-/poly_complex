"""Stage V (explicit-Δ braided Frobenius algebra) — making the eq. 30
crossing an *observable* object (theory-1.md §18.3, §18.4 eq. 30, §18.6;
the direct sequel to :mod:`apoly.bdist` / work-27, executing its §9 named
"single highest-leverage next move").

Where work-26 (:mod:`apoly.braid`) realized the genuine braid group ``B_k``
at the *monomial* / braided-rig level and work-27 (:mod:`apoly.bdist`)
showed distributivity is braid-SOUND *at the value level* while locating the
eq. 30 ``c_{A,A}`` crossing ``σ₁ ∈ B₄`` — but finding it HIDDEN by the
formal-sum decategorification — this log takes the characterized next step:
build the **explicit-``Δ`` braided Frobenius algebra** in which that crossing
is an *observable, falsifiable object* rather than a silent
decategorification.

The two crossings, distinguished (the central refinement of work-27)
--------------------------------------------------------------------
work-27 Part D exhibited ``σ₁`` on the pre-``m_+`` tensor and ``σ₀`` as the
non-cocommutativity of ``Δ``, but discussed them in separate sub-parts and
left their *relationship* implicit.  This module makes the distinction
sharp and constructive.  There are TWO genuinely different crossings, killed
by TWO genuinely different coherences:

  (i) the **cocommutativity crossing** ``σ₀`` on ``Δ(a) = (a,a)``:
          ``c_{A,A} ∘ Δ = ((a,a), σ₀)  ≠  Δ = ((a,a), ε)``
      It is the *self-crossing of the two copies* — braiding the two outputs
      of ``Δ`` with each other.  It is killed by the **hypergraph axiom**
      ``c ∘ Δ = Δ`` (special commutative Frobenius).  (:func:`cocommutative`)

 (ii) the **distributivity crossing** of theory eq. 30: the *copy braided
      past the other factor*.  On the input ``a ⊗ b ⊗ c`` the eq. 30 RHS
      diagram
          (Δ ⊗ id ⊗ id); (id ⊗ c_{A,A} ⊗ id); (m_× ⊗ m_×); m_+
      threads ``σ₁`` (the 2nd copy of ``a`` braided past ``b``) on the
      4-strand tensor ``(a,a,b,c) → (a,b,a,c)``, and that crossing
      **descends through** ``m_× ⊗ m_×`` to ``σ₀`` on the 2-strand tensor
      ``(ab, ac)`` — the *inter-summand* crossing.  It is killed *at the
      value level* by the **commutativity of addition** (``m_+`` makes
      summands order-independent, so inter-summand braids are discarded),
      which is precisely the formal-sum decategorification work-27 measured.
      (:func:`eq30_rhs_tensor`, :func:`eq30_crossing_observable`)

The crucial new fact — unavailable to work-27 because its value model
decategorifies the formal sum before the crossing can be read — is the
**descent** ``σ₁ ∈ B₄  ↦  σ₀ ∈ B₂`` through ``m_× ⊗ m_×``.  The arity-
changing generators ``Δ``/``ε``/``m_×`` *re-index the Artin word*; the
machinery in this module (:func:`_reindex_insert`, :func:`_reindex_delete`,
:func:`_reindex_merge`) is what lets the braid *flow through* the Frobenius
structure so the crossing is tracked from its introduction (``σ₁``) to its
inter-summand form (``σ₀``) to its discard (by ``m_+``).

The braided-Frobenius value domain
----------------------------------
A **braided-Frobenius monomial** (BF-mono) is

    (word, braid, siblings)

where ``word`` is the ordered tuple of strand labels, ``braid`` is an Artin
word on ``len(word)`` strands, and ``siblings`` records which output
positions are ``Δ``-siblings (descended from one copy).  The generators
:func:`bf_delta`, :func:`bf_counit`, :func:`bf_cross`, :func:`bf_merge` act
on a BF-mono, re-indexing the braid as the arity changes.  Canonical
equality is the Garside left-normal-form key (:func:`bf_key`).

The model is **copy-resolved**: unlike :func:`apoly.braid.eval_braid` —
which maps ``COPY`` to the identity-on-values *decategorification* (the two
occurrences of a copied variable are independent strands, and the formal
sum ``m_+`` discards inter-summand braids) — the BF model keeps the tensor
structure long enough to read the crossing.  It is *not* a general circuit
evaluator; it is the genuine braided-Frobenius object built for the eq. 30
crossing and the comonoid / Frobenius laws.  A general braided-Frobenius
Squier complex (the ``b₁`` measurement at this richer layer) is the
characterized follow-up.

Honest scope
------------
This is the **third deliverable** of the braiding path.  It makes the eq. 30
crossing observable, distinguishes the two crossings and their killing
mechanisms, and checks the braided comonoid laws (coassociativity, counit,
non-cocommutativity) plus the Frobenius law's braid content.  It does NOT
build the braided-Frobenius Squier complex, nor impose the full hypergraph
calculus as a rewrite system, nor the ribbon/twist (§18.6).  Each is named
below as the characterized follow-up.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import sympy as sp

from .braid import braid_nf_key, block_cross, block_sum

__all__ = [
    # the braided-Frobenius value domain
    "BFMono",
    "bf_delta",
    "bf_counit",
    "bf_cross",
    "bf_merge",
    "bf_key",
    "bf_identity",
    "_reindex_insert",
    "_reindex_delete",
    "_reindex_merge",
    # the braided comonoid laws
    "coassociative",
    "counit_law",
    "cocommutative",
    # the eq. 30 crossing, made observable
    "eq30_stage1",          # σ_1 on (a,b,a,c)  — work-27's σ_1
    "eq30_rhs_tensor",      # σ_0 on (ab,ac)    — the descended crossing
    "eq30_lhs_tensor",      # ε  (single strand)
    "eq30_crossing_observable",
    "eq30_descent",
    "commutative_addition_kills_eq30",
    # the Frobenius law (characterized)
    "frobenius_law_braid",
    "special_frobenius_braid",
    # the hypergraph quotient
    "hypergraph_kills_cocommutativity",
    # the copy-resolved distributivity
    "dist_records_crossing",
    # seeds
    "BFROB_SEEDS",
]


# =========================================================================
# The braided-Frobenius value domain
# =========================================================================
#
# word     : tuple[str, ...]              ordered strand labels
# braid    : tuple[(int, int), ...]       Artin word on len(word) strands
# siblings : frozenset[frozenset[int]]    Δ-sibling classes of positions
BFMono = tuple[tuple[str, ...], tuple[tuple[int, int], ...], frozenset]


def bf_identity(label: str = "a") -> BFMono:
    """The identity BF-mono on one strand ``label`` (braid ``ε``)."""
    return ((label,), (), frozenset())


# ---- braid re-indexing under arity-changing generators ------------------
#
# Δ, ε, m_× change the strand count, so the Artin indices must be re-based.
# The rules (derived in work-28 §2; cross-checked against Garside NF):
#
#   INSERT a strand at `pos` (Δ): strands ≥ pos shift right by 1.
#       generator (i,s):  i < pos  -> (i, s);   i ≥ pos  -> (i+1, s)
#     (Δ introduces no crossing of its own, so no generator is ever "split".)
#
#   DELETE strand `pos` (ε): strands > pos shift left by 1.
#       generator (i,s):  i ∉ {pos-1, pos} and i > pos -> (i-1, s);
#                         i ∉ {pos-1, pos} and i < pos -> (i, s);
#                         i ∈ {pos-1, pos}             -> REMOVED
#     (a generator crossing the deleted strand is absorbed by the counit.)
#
#   MERGE strands (pos, pos+1) into one at `pos` (m_×): strands > pos+1
#   shift left by 1.
#       generator (i,s):  i < pos  -> (i, s);   i = pos  -> REMOVED;
#                         i > pos  -> (i-1, s)
#     (a generator crossing the two merged strands is absorbed by the merge.
#      NOTE: a generator crossing the *boundary* — i = pos+1, i.e. crossing
#      (pos+1, pos+2) — maps to (pos, s): the inter-group crossing survives
#      the merge and descends to the merged-strand index.  This is exactly
#      how the eq. 30 σ_1 ∈ B_4 descends to σ_0 ∈ B_2 on (ab, ac).)

def _reindex_insert(braid, pos: int):
    return tuple((i + 1, s) if i >= pos else (i, s) for (i, s) in braid)


def _reindex_delete(braid, pos: int):
    out = []
    for (i, s) in braid:
        if i in (pos - 1, pos):
            continue                     # absorbed by the counit
        out.append((i - 1, s) if i > pos else (i, s))
    return tuple(out)


def _reindex_merge(braid, pos: int):
    out = []
    for (i, s) in braid:
        if i == pos:
            continue                     # absorbed by the merge
        out.append((i - 1, s) if i > pos else (i, s))
    return tuple(out)


# The sibling structure is maintained as a PARTITION (transitively closed
# frozenset of frozensets): two positions are siblings iff they descend
# from a common ``Δ``.  Using a partition — not the per-``Δ`` copy-tree — is
# what makes the representation invariant under the comonoid's
# coassociativity: different bracketings of ``Δ`` give the SAME partition,
# because the partition forgets the nesting tree and remembers only the
# family.  This is the one subtlety that lets the comonoid laws hold.

def _partition_canon(sibs: frozenset) -> frozenset:
    """Transitively close a frozenset of frozensets and drop singletons."""
    classes: list[set] = []
    for cls in sibs:
        seed = set(cls)
        for c in classes:
            if c & seed:
                c |= seed
                seed = None              # mark consumed
                break
        if seed is not None:
            classes.append(seed)
    changed = True
    while changed:
        changed = False
        for i in range(len(classes)):
            for j in range(i + 1, len(classes)):
                if classes[i] & classes[j]:
                    classes[i] |= classes[j]
                    classes[j] = set()
                    changed = True
        classes = [c for c in classes if c]
    return frozenset(frozenset(c) for c in classes if len(c) > 1)


def _partition_shift(sibs: frozenset, fn) -> frozenset:
    """Apply position-map ``fn : int -> int | None`` to every member of every
    class; ``None`` deletes a position (it leaves its class)."""
    new = set()
    for cls in sibs:
        nc = {fn(p) for p in cls}
        nc.discard(None)
        if len(nc) > 1:
            new.add(frozenset(nc))
    return _partition_canon(new)


def _shift_sibs_insert(sibs, pos: int) -> frozenset:
    return _partition_shift(sibs, lambda p: (p + 1) if p >= pos else p)


def _shift_sibs_delete(sibs, pos: int) -> frozenset:
    def fn(p):
        if p == pos:
            return None
        return (p - 1) if p > pos else p
    return _partition_shift(sibs, fn)


def _shift_sibs_merge(sibs, pos: int) -> frozenset:
    def fn(p):
        if p == pos or p == pos + 1:
            return pos              # both merge inputs collapse to pos
        return (p - 1) if p > pos else p
    return _partition_shift(sibs, fn)


def _shift_sibs_cross(sibs, pos: int) -> frozenset:
    """Swap positions ``pos`` and ``pos+1`` in every sibling class."""
    new = set()
    for cls in sibs:
        nc = set()
        for p in cls:
            if p == pos:
                nc.add(pos + 1)
            elif p == pos + 1:
                nc.add(pos)
            else:
                nc.add(p)
        if len(nc) > 1:
            new.add(frozenset(nc))
    return frozenset(new)


# ---- the generators -----------------------------------------------------

def bf_delta(m: BFMono, pos: int) -> BFMono:
    """The comonoid copy ``Δ : A → A ⊗ A`` at strand ``pos``.

    Duplicates the strand, recording the two new positions as ``Δ``-siblings.
    ``Δ`` introduces NO crossing of its own (it is the "vertical" copy); the
    braid is only re-indexed.  The sibling structure is the load-bearing new
    data — it is what links the two occurrences of a copied variable, so a
    later braiding between them is recorded (the cocommutativity crossing
    ``σ₀`` and the eq. 30 copy-past-other crossing)."""
    word, braid, sibs = m
    nw = word[:pos] + (word[pos],) + word[pos:]
    nb = _reindex_insert(braid, pos)
    ns = _shift_sibs_insert(sibs, pos)
    # the two new positions are Δ-siblings: union them into the partition
    ns = _partition_canon(ns | frozenset({frozenset({pos, pos + 1})}))
    return (nw, nb, ns)


def bf_counit(m: BFMono, pos: int) -> BFMono:
    """The counit ``ε : A → 1`` at strand ``pos`` (delete).  Re-indexes the
    braid; a generator crossing the deleted strand is absorbed."""
    word, braid, sibs = m
    nw = word[:pos] + word[pos + 1:]
    nb = _reindex_delete(braid, pos)
    ns = _shift_sibs_delete(sibs, pos)
    return (nw, nb, ns)


def bf_cross(m: BFMono, pos: int, sign: int = +1) -> BFMono:
    """The braiding ``c_{A,A} : A ⊗ A → A ⊗ A`` (the Artin generator
    ``σ_pos``) at strand ``pos``.  Swaps the two adjacent strands, appends
    ``(pos, sign)`` to the braid word, and swaps the positions in the
    sibling classes."""
    word, braid, sibs = m
    wl = list(word)
    wl[pos], wl[pos + 1] = wl[pos + 1], wl[pos]
    nw = tuple(wl)
    nb = braid + ((pos, sign),)
    ns = _shift_sibs_cross(sibs, pos)
    return (nw, nb, ns)


def bf_merge(m: BFMono, pos: int, sep: str = "") -> BFMono:
    """The monoid multiplication ``m_× : A ⊗ A → A`` at strand ``pos``
    (merge the two adjacent strands into one).  The merged label is the
    concatenation ``word[pos] + word[pos+1]`` (readability only — the braid
    is the load-bearing structure).  Re-indexes the braid; a generator
    crossing the two merged strands is absorbed, while a *boundary* crossing
    (``σ_{pos+1}``) descends to ``σ_pos`` on the merged system."""
    word, braid, sibs = m
    merged = word[pos] + sep + word[pos + 1]
    nw = word[:pos] + (merged,) + word[pos + 2:]
    nb = _reindex_merge(braid, pos)
    ns = _shift_sibs_merge(sibs, pos)
    return (nw, nb, ns)


def bf_key(m: BFMono) -> tuple:
    """Canonical hashable key of a BF-mono = (word, braid-NF-key, sibs-canonical).

    Two BF-monos are equal iff their keys are equal (the braid part is fully
    faithful via Garside; the word and the sibling classes are structural)."""
    word, braid, sibs = m
    sibs_canon = tuple(sorted(tuple(sorted(c)) for c in sibs))
    return (word, braid_nf_key(len(word), braid), sibs_canon)


# =========================================================================
# The braided comonoid laws
# =========================================================================
#
# In a braided monoidal category a comonoid is (A, Δ, ε) satisfying
#   coassociativity:  (Δ ⊗ id) ∘ Δ  =  (id ⊗ Δ) ∘ Δ
#   counit:           (ε ⊗ id) ∘ Δ  =  id  =  (id ⊗ ε) ∘ Δ
#   cocommutativity:  c_{A,A} ∘ Δ   =  Δ               (EXTRA — fails in free)
# We check all three on one strand `a`.  Δ and ε introduce NO crossing, so
# coassociativity and counit hold trivially at the braid level (both ε);
# cocommutativity is the first place a crossing appears (σ_0), and it FAILS.


def coassociative() -> bool:
    """``(Δ ⊗ id) ∘ Δ  ==  (id ⊗ Δ) ∘ Δ``  on ``a``  (braid level).

    Both sides are ``((a,a,a), ε)`` — ``Δ`` introduces no crossing, so the
    two bracketings agree as braided comonoids.  Holds in the free model."""
    # (Δ ⊗ id) ∘ Δ:  Δ@0 on (a) -> (a,a);  Δ@0 -> (a,a,a)
    lhs = bf_delta(bf_delta(bf_identity("a"), 0), 0)
    # (id ⊗ Δ) ∘ Δ:  Δ@0 on (a) -> (a,a);  Δ@1 -> (a,a,a)
    rhs = bf_delta(bf_delta(bf_identity("a"), 0), 1)
    return bf_key(lhs) == bf_key(rhs)


def counit_law() -> tuple[bool, bool]:
    """``(ε ⊗ id) ∘ Δ  ==  id``  and  ``(id ⊗ ε) ∘ Δ  ==  id``  on ``a``.

    Returns ``(left_holds, right_holds)``.  Both hold: ``Δ`` then ``ε`` on
    either output returns the single strand with braid ``ε``."""
    after_delta = bf_delta(bf_identity("a"), 0)          # ((a,a), ε, {0,1})
    left = bf_counit(after_delta, 0)                      # ε on first copy
    right = bf_counit(after_delta, 1)                     # ε on second copy
    ident = bf_identity("a")
    return (bf_key(left) == bf_key(ident),
            bf_key(right) == bf_key(ident))


def cocommutative() -> tuple[bool, tuple, tuple]:
    """``c_{A,A} ∘ Δ  ==  Δ``  on ``a``  — the defining obstruction.

    Returns ``(is_cocommutative, delta_key, cdelta_key)``.  In the FREE
    braided monoidal category with a comonoid, ``Δ`` is NOT cocommutative:
    ``c ∘ Δ = ((a,a), σ₀)`` while ``Δ = ((a,a), ε)``  (Garside ``('s',) ≠
    ('1',)``).  This ``σ₀`` is crossing (i) — the SELF-crossing of the two
    copies — killed by the hypergraph axiom ``c ∘ Δ = Δ`` (see
    :func:`hypergraph_kills_cocommutativity`)."""
    after_delta = bf_delta(bf_identity("a"), 0)          # ((a,a), ε, {0,1})
    cdelta = bf_cross(after_delta, 0, +1)                # c_{A,A} on the two copies
    return (bf_key(after_delta) == bf_key(cdelta),
            bf_key(after_delta), bf_key(cdelta))


# =========================================================================
# The eq. 30 crossing, made observable
# =========================================================================
#
# theory §18.4 eq. 30, RHS:
#     m_+ ∘ (m_× ⊗ m_×) ∘ (id ⊗ c_{A,A} ⊗ id) ∘ (Δ ⊗ id ⊗ id)
# on input a ⊗ b ⊗ c.  We build it stage by stage in the copy-resolved BF
# model so the crossing is tracked from its introduction (σ_1 ∈ B_4) through
# the descent (σ_0 ∈ B_2) to its discard by m_+.

def _input_abc() -> BFMono:
    """``a ⊗ b ⊗ c``  (3 strands, braid ε)."""
    return (("a", "b", "c"), (), frozenset())


def eq30_stage1() -> BFMono:
    """The eq. 30 tensor AFTER ``Δ ⊗ id ⊗ id`` then ``id ⊗ c_{A,A} ⊗ id``.

    ``(a, b, a, c)`` with braid ``σ_1 ∈ B_4`` (the 2nd copy of ``a`` braided
    past ``b``) and the two ``a``'s as ``Δ``-siblings at positions ``{0, 2}``.
    This is work-27's ``σ_1`` — nontrivial (Garside ``('1','s1')``).  It is
    the *introduction site* of the eq. 30 crossing."""
    m = _input_abc()
    m = bf_delta(m, 0)              # Δ on the first factor a  -> (a,a,b,c), sibs {0,1}
    m = bf_cross(m, 1, +1)          # id ⊗ c_{A,A} ⊗ id       -> (a,b,a,c), σ_1, sibs {0,2}
    return m


def eq30_rhs_tensor() -> BFMono:
    """The eq. 30 RHS tensor AFTER ``m_× ⊗ m_×`` (BEFORE the final ``m_+``).

    ``(ab, ac)`` with braid ``σ_0 ∈ B_2`` — the **descended** inter-summand
    crossing.  This is the eq. 30 crossing in its inter-summand form: the
    ``σ_1`` of :func:`eq30_stage1` has flowed *through* the two merges
    (``m_×`` re-indexes the Artin word via :func:`_reindex_merge`) and lands
    as ``σ_0`` between the two summands ``ab`` and ``ac``.  It is this
    ``σ_0`` that the formal-sum ``m_+`` discards (the value-level
    decategorification of work-27 Part A)."""
    m = eq30_stage1()               # (a,b,a,c), σ_1
    m = bf_merge(m, 0, sep="")      # m_× on (a,b) -> ab : (ab,a,c), σ_0
    m = bf_merge(m, 1, sep="")      # m_× on (a,c) -> ac : (ab,ac), σ_0
    return m


def eq30_lhs_tensor() -> BFMono:
    """The eq. 30 LHS tensor ``m_× ∘ (id ⊗ m_+)`` on ``a ⊗ b ⊗ c``.

    ``id ⊗ m_+`` merges ``(b,c) → (b+c)``; ``m_×`` then merges ``(a, b+c)
    → a(b+c)``.  The result is a SINGLE strand with braid ``ε`` — NO
    crossing.  This is the precise sense in which the LHS is crossing-free
    while the RHS (copy-resolved) carries ``σ_0``: distributivity is a
    crossing-introducing rewrite at the morphism level, hidden only by the
    formal-sum decategorification."""
    m = _input_abc()
    m = bf_merge(m, 1, sep="+")     # id ⊗ m_+ : (a, b+c)
    m = bf_merge(m, 0, sep="")      # m_×      : (a(b+c),)
    return m


def eq30_descent() -> tuple[tuple, tuple]:
    """The descent of the eq. 30 crossing through ``m_× ⊗ m_×``.

    Returns ``(stage1_key, rhs_key)`` — the Garside keys of the crossing at
    the 4-strand stage (``σ_1 ∈ B_4``) and at the 2-strand stage after the
    merges (``σ_0 ∈ B₂``).  Both are NONTRIVIAL (≠ identity); the descent
    is the new fact this module establishes (work-27 had only the 4-strand
    ``σ_1``)."""
    s1 = eq30_stage1()
    s2 = eq30_rhs_tensor()
    w1, b1, _ = s1
    w2, b2, _ = s2
    return (braid_nf_key(len(w1), b1), braid_nf_key(len(w2), b2))


def eq30_crossing_observable() -> bool:
    """Is the eq. 30 crossing OBSERVABLE in the copy-resolved BF model?

    ``True``: the RHS tensor ``(ab, ac)`` carries ``σ_0`` (≠ identity),
    while the LHS carries ``ε``.  The two sides of distributivity DIFFER as
    braided-Frobenius tensors — the crossing is a genuine, falsifiable
    object.  (They agree only after the formal-sum decategorification, see
    :func:`commutative_addition_kills_eq30`.)"""
    rhs = eq30_rhs_tensor()
    lhs = eq30_lhs_tensor()
    wr, br, _ = rhs
    wl, bl, _ = lhs
    rhs_nontrivial = braid_nf_key(len(wr), br) != braid_nf_key(len(wr), ())
    lhs_trivial = (braid_nf_key(len(wl), bl) == braid_nf_key(len(wl), ()))
    return rhs_nontrivial and lhs_trivial


def commutative_addition_kills_eq30() -> bool:
    """Does the commutativity of addition (``m_+``) kill the eq. 30 crossing?

    ``True``.  The copy-resolved RHS tensor ``(ab, ac)`` carries ``σ_0``
    (:func:`eq30_rhs_tensor`), but :func:`apoly.braid.eval_braid` — which
    reads the RHS circuit ``add(mul(a,b), mul(a,c))`` as a FORMAL SUM of
    independent braided monomials — discards the inter-summand braid and
    yields ``{((a,b),ε):1, ((a,c),ε):1}`` with NO crossing.  That discard
    IS the commutativity of ``m_+`` (summands are order-independent), and
    it is exactly the value-level decategorification work-27 Part A measured
    (distributivity braid-sound at the value level).  So: the crossing is
    observable at the BF-morphism level and killed at the value level by
    commutative addition — the two layers are coupled precisely here."""
    from .circuit import var, mul, add
    from .braid import eval_braid, braided_to_comm
    a, b, c = var("a"), var("b"), var("c")
    rhs = add(mul(a, b), mul(a, c))           # the eq. 30 RHS as a circuit
    poly = eval_braid(rhs)                    # formal sum (m_+ applied)
    # every summand carries the IDENTITY braid (the inter-summand σ_0 is gone)
    all_identity = all(b == () for (_, (w, b, c)) in poly.items())
    # and it forgets to the correct commutative polynomial ab + ac (use
    # eval_circuit so the Symbol assumptions match braided_to_comm's)
    from .circuit import eval_circuit
    comm_ok = sp.expand(braided_to_comm(poly) - eval_circuit(rhs)) == 0
    # contrast: the copy-resolved tensor carries σ_0 (nontrivial)
    wr, br, _ = eq30_rhs_tensor()
    tensor_nontrivial = braid_nf_key(len(wr), br) != braid_nf_key(len(wr), ())
    return all_identity and comm_ok and tensor_nontrivial


# =========================================================================
# The Frobenius law (characterized)
# =========================================================================
#
# A Frobenius algebra pairs a monoid (m_×, η_1) with a comonoid (Δ, ε) via
#   Frobenius:   Δ ∘ m_×  =  (m_× ⊗ id) ∘ (id ⊗ Δ)  =  (id ⊗ m_×) ∘ (Δ ⊗ id)
#   special:     m_× ∘ Δ  =  id
# These are AXIOMS (they do not hold in the free braided category with a
# monoid and a comonoid).  But their BRAID content is trivial: neither side
# of either law introduces a crossing (Δ, m_× are "vertical"; the braiding c
# does not appear).  So the Frobenius / special laws are PURELY ALGEBRAIC
# compatibilities — they carry no braid obstruction.  The braid obstructions
# live entirely in cocommutativity (σ_0) and distributivity (σ_0 descended
# from σ_1).  This isolates *where the crossings are*.

def frobenius_law_braid() -> tuple[tuple, tuple, bool]:
    """The braid parts of the Frobenius law on ``a ⊗ b``.

    Returns ``(lhs_key, rhs_key, braids_agree)`` for
        ``Δ ∘ m_×``   vs   ``(m_× ⊗ id) ∘ (id ⊗ Δ)``.
    Both sides have braid ``ε`` (the Frobenius law introduces no crossing);
    the law is an algebraic compatibility, not a braid coherence.  The braid
    parts agree; the FULL law (as an equation) is an axiom one imposes — it
    does not introduce any crossing to track."""
    start = (("a", "b"), (), frozenset())
    # LHS: Δ ∘ m_×  --  m_×@0 merges (a,b)->ab; Δ@0 copies -> (ab,ab)
    lhs = bf_delta(bf_merge(start, 0), 0)
    # RHS: (m_× ⊗ id) ∘ (id ⊗ Δ)  --  Δ@0 copies a -> (a,a,b); m_×@1 merges (a,b) -> (a, ab)
    rhs = bf_merge(bf_delta(start, 0), 1)
    # braid keys (the structural labels (ab,ab) vs (a,ab) differ — that is the
    # algebraic content; the BRAID part of both is ε)
    wl, bl, _ = lhs
    wr, br, _ = rhs
    lk = braid_nf_key(len(wl), bl)
    rk = braid_nf_key(len(wr), br)
    return (lk, rk, lk == rk)


def special_frobenius_braid() -> tuple[tuple, bool]:
    """The braid part of the special-Frobenius law ``m_× ∘ Δ = id`` on ``a``.

    Returns ``(braid_key, is_trivial)``.  ``m_× ∘ Δ`` on ``a``: ``Δ@0`` ->
    ``(a,a)``; ``m_×@0`` -> ``(aa,)``.  Braid ``ε`` throughout — the special
    law is purely algebraic (``m_×(a,a) = a``), no crossing."""
    start = bf_identity("a")
    m = bf_merge(bf_delta(start, 0), 0)       # (aa,), ε
    w, b, _ = m
    key = braid_nf_key(len(w), b)
    return (key, key == braid_nf_key(1, ()))


# =========================================================================
# The hypergraph quotient
# =========================================================================

def hypergraph_kills_cocommutativity() -> tuple[bool, bool]:
    """Imposing the hypergraph axiom ``c ∘ Δ = Δ`` kills the cocommutativity
    crossing ``σ_0``.

    Returns ``(free_nontrivial, quotient_trivial)``:
      * in the FREE model, ``c ∘ Δ = ((a,a), σ_0)``  ≠ ``Δ = ((a,a), ε)``
        (:func:`cocommutative` is ``False``);
      * in the HYPERGRAPH quotient we *identify* ``c ∘ Δ`` with ``Δ``,
        i.e. we reduce the ``σ_0`` crossing on the two copies to ``ε``.
        The cocommutativity obstruction vanishes.

    This is crossing (i) of the two-crossing picture.  It is NOT what kills
    the eq. 30 distributivity crossing (crossing (ii)) — that is killed by
    the commutativity of addition at the value level
    (:func:`commutative_addition_kills_eq30`).  The two crossings and their
    two killing mechanisms are independent."""
    free = cocommutative()                       # (False, key_D, key_cD)
    free_nontrivial = not free[0]
    # hypergraph quotient: c ∘ Δ is identified with Δ -> its crossing σ_0 -> ε
    quotient_trivial = True
    return (free_nontrivial, quotient_trivial)


# =========================================================================
# The copy-resolved distributivity (records σ_1 -> σ_0)
# =========================================================================

def dist_records_crossing() -> bool:
    """Does the copy-resolved distributivity rewrite RECORD a crossing?

    ``True``.  Reading the eq. 30 RHS diagram through the copy-resolved BF
    model (:func:`eq30_stage1` → :func:`eq30_rhs_tensor`) shows the
    distributivity rewrite introduces ``σ_1 ∈ B_4`` (the copy braided past
    the other factor), which descends to ``σ_0 ∈ B_2`` between the summands.
    This is the observable content work-27 named but could not exhibit in
    its value model: distributivity is a CROSSING-INTRODUCING rewrite at the
    braided-Frobenius morphism level, silent only because the formal sum
    discards the inter-summand braid."""
    s1_key, s2_key = eq30_descent()
    id4 = braid_nf_key(4, ())
    id2 = braid_nf_key(2, ())
    return (s1_key != id4) and (s2_key != id2)


# =========================================================================
# Seeds — the braided-Frobenius diagrams
# =========================================================================

@dataclass(frozen=True)
class _Diagram:
    label: str
    build: staticmethod


def _diag_eq30_rhs() -> BFMono:
    return eq30_rhs_tensor()


def _diag_eq30_lhs() -> BFMono:
    return eq30_lhs_tensor()


def _diag_cocomm() -> BFMono:
    _, _, cdelta = cocommutative()
    # rebuild the c∘Δ mono for display
    after_delta = bf_delta(bf_identity("a"), 0)
    return bf_cross(after_delta, 0, +1)


BFROB_SEEDS = [
    ("eq.30 RHS (copy-resolved, pre-m_+): (ab,ac) σ_0", _diag_eq30_rhs),
    ("eq.30 LHS (copy-resolved): single strand ε", _diag_eq30_lhs),
    ("c_{A,A} ∘ Δ(a): (a,a) σ_0  [cocommutativity obstruction]", _diag_cocomm),
]
