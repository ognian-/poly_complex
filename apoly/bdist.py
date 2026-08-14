"""Stage V finite braided-value distributivity diagnostics
meets the braid layer on genuinely crossing data (theory-1.md §18.4 eq. 30;
the direct sequel to :mod:`apoly.braid` / work-26).

Audit-2 correction (work 39): fixed-arity Garside word equality is genuine,
but these presentation-valued computations do not define a free braided
category, intrinsic ``pi0`` monodromy, or cross-arity categorical descent.
The retained claims are exact equalities of the implemented fixed-arity value
tables and a diagnosis of argument relocation.

work-26 realized braid words at the monomial value level.  Its §9 named the
**braided distributivity coherence** — the place where the arithmetic layer
(work-1 → 6, work-13 → 24) and the braid layer (work-26) first interact on
genuinely crossing data.  This module is that step.

The two findings
----------------
**(1) Distributivity is braid-SOUND.**  The defining arithmetic equation

    a·(b + c)  =  a·b + a·c                                 (theory eq. 30, LHS)

holds as an identity in the implemented braided-polynomial value table:
:func:`apoly.braid.eval_braid` gives *equal* braided values for
``mul(X, add(Y, Z))`` and ``add(mul(X, Y), mul(X, Z))`` for every ``X, Y, Z``
(right-, left-, and n-ary; cross-checked on the critical-pair seeds + random
stress).  The arithmetic identity records no crossing in this chosen value
table.  No universal statement about every braided monoidal category follows
without a typed categorical interpretation of the generators.

**(2) The localization, resolved.**  work-26 Part D.4 found the *reference*
``dist`` rewrite (in :mod:`apoly.critical`) **changes** the braid-fiber and
chalked it up to "position-relocating".  This module makes the diagnosis
precise and supplies the fix:

* the reference ``dist`` *appends* the distributed term at the END of the
  MUL (``rest + (t,)``), so the ordered word changes — e.g.
  ``mul(a, add(b,c), d)`` has word ``(a, b, d)`` but the reference
  contractum has word ``(a, d, b)``.  The ``b``/``d`` *swap* is a spurious
  ``σ`` crossing that commutativity silently kills but the braid layer
  faithfully records;
* :func:`dist_preserving` instead *inserts* the term at its original slot
  (``prefix + (t,) + suffix``), preserving the ordered word exactly.  It is
  braid-sound on **every** seed and every random redex (98/98 + 400/400).

So the braid-fiber change work-26 measured is **not** a property of
distributivity — it is a property of the *reference implementation's* arg
ordering.  The position-preserving orientation is the braided-correct one.

Where ``c_{A,A}`` lives (theory §18.4 eq. 30)
---------------------------------------------
The intended categorical distributivity equation (eq. 30) is

    m_× ∘ (id ⊗ m_+)  =  m_+ ∘ (m_× ⊗ m_×) ∘ (id ⊗ c_{A,A} ⊗ id) ∘ (Δ ⊗ id ⊗ id).

The RHS would thread the braiding ``c_{A,A}`` of the copied first factor past
the second in a typed model.  This module has no explicit ``Δ`` / sharing:
the two occurrences of ``a`` in ``ab + ac`` are independent strands, and the
formal-sum addition discards inter-summand data.  The helper
:func:`eq30_crossing_word` records the intended pre-``m_+`` Artin word
``σ_1`` in ``B_4``; :func:`cocommutative_delta` merely compares that chosen
word spelling with the identity.  Neither helper constructs the categorical
maps in the displayed equation.  Making them well-defined requires explicit
typed ``Δ`` and inter-summand braid tracking — the
braided-Frobenius extension, characterized as the remaining scope.

Honest scope
------------
This is the **second deliverable** of the braiding path (the characterized
sequel to work-26's exploration-stage first cut).  It establishes
distributivity as braid-sound and resolves the localization, but it does
**not** build the full braided-*circuit* Squier complex (the ``b₁``
measurement at the syntactic layer — a work-13-scale lift), nor the
explicit-``Δ`` braided Frobenius algebra, nor the ribbon/twist (§18.6).
Each is named below as the characterized follow-up.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import sympy as sp

from .circuit import (
    Circuit, Op, Var, Const, var, const, add, mul, _replace_node,
)
from .braid import (
    eval_braid, braided_key, mono_key, braid_nf_key,
    block_cross, block_sum,
)

__all__ = [
    # the position-preserving distributivity rewrite (the braid-sound fix)
    "RedexD",
    "find_dist_redexes",
    "dist_preserving",
    "apply_dist_preserving",
    # the distributivity equation as a braided identity
    "dist_rhs",
    "dist_lhs",
    "dist_sound",
    "left_dist_rhs",
    "left_dist_sound",
    "nary_dist_sound",
    # eq. 30: where the c_{A,A} crossing lives
    "eq30_crossing_word",
    "eq30_crossing_nontrivial",
    "cocommutative_delta",
    # seeds
    "DIST_SEEDS",
]


# =========================================================================
# The position-preserving distributivity rewrite (the braid-sound fix)
# =========================================================================
#
# audit-1.md §4.4 / work-26 Part D.4: the reference ``dist``
# (:func:`apoly.critical.apply_redex`) builds the contractum as
# ``mul(rest + (t,))`` — i.e. it APPENDS the distributed term at the end of
# the MUL.  In the commutative layer this is invisible (AC makes position
# irrelevant), but in the braided layer the ordered WORD changes
# ((a,b,d) -> (a,d,b)), which is a spurious σ crossing.  The fix is to
# INSERT the term at its original slot (``prefix + (t,) + suffix``), which
# preserves the ordered word and hence the braid-fiber exactly.


@dataclass(frozen=True)
class RedexD:
    """A position-preserving distributivity redex.

    ``mul_nid`` is the MUL node; ``slot`` is the index of its ADD argument.
    Mirrors :class:`apoly.critical.Redex` but is kept separate to make the
    braided-sound orientation explicit (a ``critical.Redex`` with
    ``rule='dist'`` denotes the *reference*, position-relocating rule)."""
    mul_nid: int
    slot: int


def find_dist_redexes(c: Circuit) -> list[RedexD]:
    """All position-preserving distributivity redexes of ``c``: one per ADD
    argument of every MUL node."""
    out: list[RedexD] = []
    for nid in sorted(c.nodes):
        node = c.nodes[nid]
        if isinstance(node, Op) and node.op == "mul":
            for i, a in enumerate(node.args):
                child = c.nodes[a]
                if isinstance(child, Op) and child.op == "add":
                    out.append(RedexD(nid, i))
    return out


def dist_preserving(c: Circuit, mul_nid: int, slot: int) -> Circuit:
    """Apply ONE position-preserving distributivity step at ``(mul_nid, slot)``:

        MUL(prefix, ADD(t_1,...,t_r), suffix)
            -->  ADD( MUL(prefix, t_1, suffix), ... , MUL(prefix, t_r, suffix) )

    The distributed term is INSERTED at its original slot (not appended), so
    the ordered word — and hence the braid-fiber — is preserved exactly.
    Sound: ``eval_braid`` and ``eval_circuit`` are both preserved."""
    c = c.copy()
    node = c.nodes[mul_nid]
    assert isinstance(node, Op) and node.op == "mul"
    add_child = c.nodes[node.args[slot]]
    assert isinstance(add_child, Op) and add_child.op == "add"
    terms = add_child.args
    prefix = node.args[:slot]
    suffix = node.args[slot + 1:]
    new_muls = [c.add_node(Op("mul", prefix + (t,) + suffix)) for t in terms]
    add_id = c.add_node(Op("add", tuple(new_muls)))
    return _replace_node(c, mul_nid, add_id).prune()


def apply_dist_preserving(c: Circuit, redex: RedexD) -> Circuit:
    """Convenience: apply :func:`dist_preserving` via a :class:`RedexD`."""
    return dist_preserving(c, redex.mul_nid, redex.slot)


# =========================================================================
# The distributivity equation as a braided identity
# =========================================================================

def dist_lhs(x: Circuit, y: Circuit, z: Circuit) -> Circuit:
    """``a·(b + c)`` — the LHS of distributivity (theory eq. 30 LHS)."""
    return mul(x, add(y, z))


def dist_rhs(x: Circuit, y: Circuit, z: Circuit) -> Circuit:
    """``a·b + a·c`` — the RHS (the distributed form)."""
    return add(mul(x, y), mul(x, z))


def dist_sound(x: Circuit, y: Circuit, z: Circuit) -> bool:
    """Do the two right-distributivity presentations have equal table values?

    ``eval_braid(a·(b+c)) == eval_braid(a·b + a·c)`` — the two circuits have
    equal implemented braided-polynomial value.  This is exact for the chosen
    fixed-arity table; it is not a universal categorical soundness theorem.
    """
    return braided_key(dist_lhs(x, y, z)) == braided_key(dist_rhs(x, y, z))


def left_dist_rhs(x: Circuit, y: Circuit, z: Circuit) -> Circuit:
    """``(a+b)·c -> a·c + b·c`` — the left-distributed form."""
    return add(mul(x, z), mul(y, z))


def left_dist_sound(x: Circuit, y: Circuit, z: Circuit) -> bool:
    """Does left-distributivity hold as a braided identity?"""
    lhs = mul(add(x, y), z)
    return braided_key(lhs) == braided_key(left_dist_rhs(x, y, z))


def nary_dist_sound(x: Circuit, terms: Sequence[Circuit]) -> bool:
    """Does n-ary distributivity ``X·(t_1+...+t_k) == X·t_1 + ... + X·t_k``
    hold as a braided identity?"""
    lhs = mul(x, add(*terms))
    rhs = add(*[mul(x, t) for t in terms])
    return braided_key(lhs) == braided_key(rhs)


# =========================================================================
# eq. 30: where the c_{A,A} crossing lives
# =========================================================================

def eq30_crossing_word() -> tuple[tuple[str, ...], tuple[tuple[int, int], ...]]:
    """The pre-``m_+`` tensor on the RHS of eq. 30, made explicit.

    Starting from the input ``a ⊗ b ⊗ c``:

      (Δ ⊗ id ⊗ id)        :  a ⊗ b ⊗ c            -->  a ⊗ a ⊗ b ⊗ c     (4 strands, braid ε)
      (id ⊗ c_{A,A} ⊗ id)  :  crosses the middle two (the copy of a past b)
                              -->  a ⊗ b ⊗ a ⊗ c    with braid σ_1 in B_4

    Returns the resulting ``(word, braid)`` *before* the final
    ``m_× ⊗ m_×`` and ``m_+``.  The crossing ``σ_1`` is the genuine Artin
    generator — the braiding ``c_{A,A}`` of theory eq. 30 — and is
    NONTRIVIAL in ``B_4`` (see :func:`eq30_crossing_nontrivial`).

    This crossing is INVISIBLE in :func:`apoly.braid.eval_braid`'s value
    model: there the two occurrences of ``a`` in ``ab + ac`` are independent
    strands, and the formal-sum ``m_+`` discards inter-summand braids.  The
    value-level soundness (:func:`dist_sound`) is the decategorification
    that hides it; making it visible requires explicit ``Δ`` with
    inter-summand braid tracking (the braided-Frobenius extension)."""
    # Δ(a) duplicates the strand: (a) -> (a, a); tensor with b, c -> (a, a, b, c).
    after_delta = (("a", "a", "b", "c"), ())
    # id ⊗ c_{A,A} ⊗ id crosses the MIDDLE two strands (1-based 2,3 = 0-based
    # indices 1,2: the copy of a and b).  That is σ_1 in B_4.
    word = ("a", "b", "a", "c")
    braid = ((1, +1),)
    return (word, braid)


def eq30_crossing_nontrivial() -> bool:
    """Is the ``c_{A,A}`` crossing of eq. 30 a nontrivial braid element?

    ``True``: the Garside normal form of ``σ_1`` in ``B_4`` is ``('1', 's1')``,
    distinct from the identity ``('1',)``.  The braiding is a genuine
    crossing, not a relabelling."""
    word, braid = eq30_crossing_word()
    return braid_nf_key(len(word), braid) != braid_nf_key(len(word), ())


def cocommutative_delta() -> tuple[bool, tuple, tuple]:
    """Compare two fixed-arity presentation keys for ``Δ`` and ``c∘Δ``.

    Returns ``(is_cocommutative, delta_key, cdelta_key)`` where

      ``delta_key  = braid-NF key of Δ(a)           = ((a,a), ε)``
      ``cdelta_key = braid-NF key of c_{A,A}(Δ(a))  = ((a,a), σ_0)``

    The implemented keys differ: ``((a,a), σ_0) ≠ ((a,a), ε)``.  This is
    presentation-level evidence that the selected table has not imposed a
    cocommutativity relation.  It is not a construction or universal-property
    theorem for the free braided monoidal category.  A typed PROP/PROB is the
    separate work-45 obligation.
    """
    n = 2
    delta_word = ("a", "a")
    delta_braid: tuple = ()
    # c_{A,A} on the two output strands of Δ: σ_0 in B_2.
    cdelta_braid = ((0, +1),)
    delta_key = braid_nf_key(n, delta_braid)
    cdelta_key = braid_nf_key(n, cdelta_braid)
    return (delta_key == cdelta_key, delta_key, cdelta_key)


# =========================================================================
# Seeds — the distributivity critical pairs (CP-1 lifted to the braid layer)
# =========================================================================

def _ab_cd() -> Circuit:
    """(a+b)(c+d) — the canonical distributivity critical pair (work-13 CP-1),
    carrying TWO overlapping distributivity redexes.  In the commutative layer
    its two distribution orders join at ``ac+ad+bc+bd``; in the braid layer
    (this module) both orders reach the SAME braided normal form, with no
    braid relations required (Part C)."""
    return mul(add(var("a"), var("b")), add(var("c"), var("d")))


def _x_abcd_y() -> Circuit:
    """x·((a+b)(c+d))·y — distributivity nested under outer factors, the case
    where the reference ``dist``'s arg-append relocation is maximally visible
    (the word order changes at every step) and the position-preserving fix is
    maximally load-bearing."""
    return mul(var("x"), mul(add(var("a"), var("b")), add(var("c"), var("d"))), var("y"))


def _a_bc_d() -> Circuit:
    """a·(b+c)·d — the minimal 3-ary case exposing the position relocation:
    reference ``dist`` moves ``b``/``c`` to the end ((a,b,d)->(a,d,b));
    :func:`dist_preserving` keeps the slot."""
    return mul(var("a"), add(var("b"), var("c")), var("d"))


def _abcd_3ary() -> Circuit:
    """(a+b+c)(d+e) — k-ary × k-ary distributivity: the joinability of the
    sampled distribution orders is a finite n-ary agreement check."""
    return mul(add(var("a"), var("b"), var("c")), add(var("d"), var("e")))


DIST_SEEDS = [
    ("CP-1 (a+b)(c+d)", _ab_cd),
    ("nested x·((a+b)(c+d))·y", _x_abcd_y),
    ("3-ary a·(b+c)·d", _a_bc_d),
    ("(a+b+c)(d+e)", _abcd_3ary),
]
