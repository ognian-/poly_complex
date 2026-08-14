"""Stage V (genuine braid layer) — crossing-recording circuits and the braid
group ``B_k`` as circuit monodromy (theory-1.md §16, §17.2, §17.4, §18.4
eq. 30, §18.6, §25.7, §25.8; work-25 §6; audit-1.md §7(5)).

The companion module :mod:`apoly.braided` (work-12 / exp27) deformed the
commutativity seam to the **Manin quantum plane** ``b·a = q·a·b`` and measured
presentation-level skew values.  Audit 2 retracts the old universal-fiber and
intrinsic-monodromy interpretation.  Because an adjacent-factor
*swap* on the n-ary circuit is involutive (``s_i² = id`` — there is nowhere
to "record" a crossing), that layer is the **symmetric** quotient ``S_k``,
not the braid group ``B_k``.  exp27's honest scope names the gap:

    "genuine braid monodromy (σ_i² ≠ id, R-matrix,
     over/under-crossings) requires crossing-recording circuits ...

This module is that genuine braid layer.  At each fixed output arity ``n``,
the deformation uses the braid group ``B_n``: a circuit carries
an *ordered* tuple of output strands, and a crossing ``σ_i`` is recorded as
**data** — it appends an Artin generator to a braid word living in ``B_n``
(``n`` = #strands).  Because the braid word strictly accumulates,
``σ_i² ≠ id`` (the defining difference from ``S_k``): two crossings are a
*distinct* 0-cell from zero crossings, even though the underlying variable
order returns.  The commutative polynomial is recovered by the forgetful map
"set every ``σ_i ↦ 1``" (i.e. drop the braid, keep the ordered word then
sort).

The braided value domain
------------------------
A **braided monomial** is a pair

    (word, braid)

where ``word`` is the ordered tuple of variable names on the output strands
(left to right) and ``braid`` is an Artin word — a tuple of ``(i, ±1)``
crossings of adjacent strands ``(i, i+1)`` (0-based) — interpreted as an
element of the braid group ``B_n``, ``n = len(word)``.  Two braided monomials
are equal iff their words are equal *and* their braids are equal in ``B_n``.

A **braided polynomial** is a formal ``ℤ``-linear combination of braided
monomials, stored as a ``dict`` keyed by the canonical braided-monomial key
(the word + the Garside left-normal-form of the braid, computed by Sage).  This
is the precise ``B_k``-analogue of :mod:`apoly.braided`'s skew-polynomial.

The presentation map :func:`eval_braid` sends circuit syntax to braided
polynomial data as follows:

    VAR(a)        ↦ { (("a",), ε) : 1 }
    CONST(c)      ↦ { ((),        ε) : c }    (scalar — no strand)
    MUL(X₁,…,Xₖ) ↦ ordered tensor product, factors kept in arg order,
                     braids combined by *block sum* (each child's braid acts
                     on its own block of strands, no crossing between blocks)
    ADD(…)        ↦ formal sum (addition is symmetric — no braiding)
    NEG(X)        ↦ −X
    CROSS(a,b)    ↦ the braiding ``c_{A,B} : A⊗B → B⊗A``: swaps the two
                     output blocks and appends the ``(n_a,n_b)``-block-crossing
                     to the braid word.

``CROSS`` is the one *new* node — a positive crossing of its two input blocks.
Its inverse is realised by a negative sign.  On single-strand inputs
``CROSS(a,b)`` is exactly the Artin generator ``σ_1`` (with the block-sum in
the parent MUL placing it at the correct absolute strand index).

Faithfulness / the word problem
-------------------------------
For each fixed strand count ``n``, the braid group has solvable word problem;
we use Sage's
``BraidGroup(n).left_normal_form()`` (Garside's left-greedy normal form) as
the canonical key.  This is a complete equality test at that fixed arity: two Artin
words are equal in ``B_n`` iff their Garside normal forms agree.  It does not
by itself define maps between different braid groups.  (Cross-checked in :data:`exp41`
against the underlying permutation, the exponent sum, and the Burau matrix.)

What this module is NOT (honest scope)
--------------------------------------
This is the **exploration-stage** first deliverable of the braiding path
(work-25 §6: "the work-1/work-2 phase, not work-13").  It delivers the genuine
``B_k`` layer at the *monomial* / braided-rig level — where the braid group
lives unambiguously and ``σ_i² ≠ id`` is sharp.  The full braided Frobenius +
distributivity coherence (theory §18.4 eq. 30 with the braiding ``c_{A,A}``
threaded through ``Δ``; §18.6 ribbon/twist; §17.5 skein resolutions) is
characterized as the remaining scope, exactly as exp27 named it.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass, field
from typing import Sequence

import sympy as sp

from .circuit import Circuit, Node, Var, Const, Op

__all__ = [
    # braided value domain
    "BraidedMono",
    "BraidedPoly",
    "block_sum",
    "block_cross",
    "artin_to_sage",
    "braid_nf_key",
    "mono_key",
    "normalize_poly",
    "empty_poly",
    "braided_to_comm",
    # evaluation
    "eval_braid",
    "braided_key",
    "braided_sound",
    # the braiding node + crossing rewrites
    "cross",
    "cross_inv",
    "find_cross_redexes",
    "apply_cross",
    # the braided Squier / Cayley complex (the b₁ detector)
    "BraidComplex",
    "build_braid_complex",
    "braid_homology",
    "yang_baxter_cells",
    "rii_cells",
    # seeds
    "YB_RELATION_SEEDS",
]


# =========================================================================
# The braided value domain
# =========================================================================

# A braided monomial: (ordered word of variable names, Artin braid word).
#   word  : tuple[str, ...]            the output strands, left to right
#   braid : tuple[(int, int), ...]     Artin generators (gen_index_0based, sign)
# n = len(word) strands; the braid lives in B_n.
BraidedMono = tuple[tuple[str, ...], tuple[tuple[int, int], ...]]
# A braided polynomial: canonical-mono-key -> (word, braid, coeff).
BraidedPoly = dict[tuple, tuple[tuple[str, ...], tuple[tuple[int, int], ...], int]]


def empty_poly() -> BraidedPoly:
    return {}


# ---- Sage interface (Garside normal form = faithful canonical key) -------

_SAGE_BG_CACHE: dict[int, object] = {}


def _sage_braid_group(n: int):
    """The Sage ``BraidGroup(n)``, cached.  Lazily imports Sage."""
    if n not in _SAGE_BG_CACHE:
        if n <= 1:
            _SAGE_BG_CACHE[n] = None     # B_1 is trivial
            return None
        from sage.all import BraidGroup
        _SAGE_BG_CACHE[n] = BraidGroup(n)
    return _SAGE_BG_CACHE[n]


def artin_to_sage(n: int, word: tuple[tuple[int, int], ...]):
    """Build a Sage braid in ``B_n`` from an Artin word (0-based gen indices)."""
    if n <= 1:
        return None
    B = _sage_braid_group(n)
    gens = B.gens()
    b = B.one()
    for (i, s) in word:
        if not (0 <= i < n - 1):
            raise ValueError(f"bad Artin index {i} for B_{n}")
        g = gens[i]
        b = b * (g if s > 0 else g ** -1)
    return b


def braid_nf_key(n: int, word: tuple[tuple[int, int], ...]) -> tuple:
    """The canonical (Garside left-normal-form) key of an Artin word in ``B_n``.

    At fixed arity ``n``, two words are equal in ``B_n`` iff their keys are
    equal.  This function compares elements of one braid group; it supplies
    no arity-changing map ``B_n -> B_m``.
    For ``n <= 1`` the braid group is trivial and the key is ``()``; for
    ``n >= 2`` the identity braid (empty Artin word) has key ``('1',)``,
    matching Sage's ``left_normal_form`` so that a ``σ_i σ_i^{-1}``-reduced
    identity and a "virgin" identity get the SAME key (no spurious vertex
    split)."""
    if n <= 1:
        return ()
    if not word:
        return ("1",)                    # identity in B_n, n >= 2
    b = artin_to_sage(n, word)
    return tuple(str(x) for x in b.left_normal_form())


def mono_key(word: tuple[str, ...], braid: tuple[tuple[int, int], ...]) -> tuple:
    """Canonical hashable key of a braided monomial = (word, braid-NF-key).

    Two braided monomials are equal iff their mono_keys are equal."""
    return (word, braid_nf_key(len(word), braid))


def normalize_poly(d: BraidedPoly) -> BraidedPoly:
    """Drop zero-coefficient terms of a braided polynomial (in-place clean)."""
    return {k: v for k, v in d.items() if v[2] != 0}


# ---- block operations (the monoidal structure on braids) ----------------

def block_sum(w1: tuple[tuple[int, int], ...],
              w2: tuple[tuple[int, int], ...], n1: int
              ) -> tuple[tuple[int, int], ...]:
    """The block sum of two Artin words: ``w1`` acts on the first ``n1``
    strands, ``w2`` (indices shifted by ``n1``) on the rest.  This is the
    tensor product of braids — no crossing between the two blocks."""
    return w1 + tuple((i + n1, s) for (i, s) in w2)


def block_cross(n1: int, n2: int) -> tuple[tuple[int, int], ...]:
    """The Artin word of the ``(n1,n2)``-block crossing ``c_{n1,n2}``: the
    positive braid that moves the first ``n1`` strands past the last ``n2``
    strands (the braiding ``c_{A,B} : A ⊗ B → B ⊗ A`` on blocks of size
    ``n1``, ``n2``).  On single strands this is just ``σ_1`` (0-based ``σ_0``).

    Formula (0-based): for ``j`` in ``0..n2-1``, for ``i`` in ``n1-1+j``
    down to ``j``: ``σ_i``.  This sweeps each of the ``n2`` right strands
    leftward past the ``n1`` left strands."""
    out: list[tuple[int, int]] = []
    for j in range(n2):
        for i in range(n1 - 1 + j, j - 1, -1):
            out.append((i, 1))
    return tuple(out)


def _braided_mul_into(acc: BraidedPoly, other: BraidedPoly) -> BraidedPoly:
    """Ordered tensor product of two braided polynomials (factors of ``acc``
    left of factors of ``other``).  Braids combine by block sum; words
    concatenate; coefficients multiply.

    The empty dict ``{}`` is the ZERO braided polynomial (multiplicative
    ABSORBING element: ``0 · X = 0``), NOT the unit — so an empty ``acc`` or
    ``other`` correctly yields ``{}`` from the double loop (no terms to pair).
    The multiplicative UNIT is the scalar-1 mono ``{(): ((), (), 1)}``, seeded
    explicitly by :func:`eval_braid` before the first child."""
    if not acc or not other:
        return empty_poly()                 # 0 · X = X · 0 = 0
    out: BraidedPoly = {}
    for (wk, (w1, b1, c1)) in acc.items():
        n1 = len(w1)
        for (uk, (w2, b2, c2)) in other.items():
            nw = w1 + w2
            nb = block_sum(b1, b2, n1)
            k = mono_key(nw, nb)
            if k in out:
                ow, ob, oc = out[k]
                # same canonical key -> same (word,braid); add coefficients
                out[k] = (ow, ob, oc + c1 * c2)
            else:
                out[k] = (nw, nb, c1 * c2)
    return normalize_poly(out)


# ---- the commutative projection (forget the braid) ----------------------

def braided_to_comm(poly: BraidedPoly) -> sp.Expr:
    """Forget the braid, sort each word into a commutative monomial, and sum.

    This is the decategorification ``eval_braid → eval_circuit``: two
    braided-polys that differ only by crossing record the same commutative
    polynomial.  Setting every ``σ_i ↦ id`` recovers the commutative theory."""
    comm: sp.Expr = sp.Integer(0)
    for (word, braid, coeff) in poly.values():
        mon = sp.Integer(1)
        for name in sorted(word):
            mon = mon * sp.Symbol(name, integer=True)
        comm = sp.expand(comm + coeff * mon)
    return comm


# =========================================================================
# The braided evaluation eval_braid : Circuit -> BraidedPoly
# =========================================================================

def eval_braid(c: Circuit) -> BraidedPoly:
    """The braided-polynomial value of ``c``.

    Multiplication (MUL) is the *ordered* tensor product of the children's
    braided values (factors kept in arg order; braids combined by block sum,
    no inter-block crossing).  A :func:`cross` node applies the braiding
    ``c_{A,B}``.  Addition is the formal sum (symmetric — no braiding on the
    additive structure).  Constants and NEG act coefficient-wise.

    Substituting "forget the braid" (:func:`braided_to_comm`) recovers
    :func:`apoly.circuit.eval_circuit` exactly."""
    cache: dict[int, BraidedPoly] = {}

    def go(nid: int) -> BraidedPoly:
        if nid in cache:
            return cache[nid]
        node = c.nodes[nid]
        if isinstance(node, Var):
            v = {mono_key((node.name,), ()): ((node.name,), (), 1)}
        elif isinstance(node, Const):
            v = {mono_key((), ()): ((), (), node.value)}
        elif node.op == "mul":
            acc = {mono_key((), ()): ((), (), 1)}      # multiplicative unit
            for a in node.args:
                acc = _braided_mul_into(acc, go(a))
            v = acc
        elif node.op == "add":
            acc = empty_poly()
            for a in node.args:
                pa = go(a)
                for k, (w, b, co) in pa.items():
                    if k in acc:
                        ow, ob, oc = acc[k]
                        acc[k] = (ow, ob, oc + co)
                    else:
                        acc[k] = (w, b, co)
            v = normalize_poly(acc)
        elif node.op == "neg":
            v = {k: (w, b, -co) for k, (w, b, co) in go(node.args[0]).items()}
        elif node.op == "cross":
            # the braiding c_{A,B}: cross the two input blocks.
            v = _eval_cross(go(node.args[0]), go(node.args[1]), +1)
        elif node.op == "crossinv":
            v = _eval_cross(go(node.args[0]), go(node.args[1]), -1)
        elif node.op == "copy":
            # COPY is the Frobenius comonoid copy Δ : A → A ⊗ A.  On values
            # it is the IDENTITY (matching :func:`apoly.circuit.eval_circuit`:
            # a sub-circuit ``COPY(x)`` contributes ``value(x)`` on its single
            # read wire; the top-level output-sum gives ``2·value(x)`` only
            # when ``COPY`` is the whole circuit, which both evals do alike).
            # The genuine braided Frobenius copy — Δ threading the braiding
            # ``c_{A,A}`` through (theory §18.4 eq. 30, §18.6) — is the ribbon
            # scope; here Δ is the sound identity-on-values reading, so the
            # forgetting every sigma_i recovers the commutative value on this
            # presentation; no categorical faithfulness claim is intended.
            v = dict(go(node.args[0]))
        elif node.op == "delete":
            v = empty_poly()        # counit: the value is discarded
        else:
            raise ValueError(f"bad op {node.op!r}")
        cache[nid] = v
        return v

    total = empty_poly()
    for o in c.outputs:
        po = go(o)
        for k, (w, b, co) in po.items():
            if k in total:
                ow, ob, oc = total[k]
                total[k] = (ow, ob, oc + co)
            else:
                total[k] = (w, b, co)
    return normalize_poly(total)


def _eval_cross(pa: BraidedPoly, pb: BraidedPoly, sign: int) -> BraidedPoly:
    """Value of ``CROSS(a, b)``: the braiding ``c_{A,B}`` applied to every
    pair of input monomials.  Word becomes ``word_b + word_a``; braid becomes
    ``block_sum(b_a, b_b, n_a)`` followed by ``sign * c_{n_a, n_b}``."""
    out: BraidedPoly = {}
    for (_, (wa, ba, ca)) in pa.items():
        na = len(wa)
        for (_, (wb, bb, cb)) in pb.items():
            nb = len(wb)
            nw = wb + wa
            base = block_sum(ba, bb, na)
            bcross = block_cross(na, nb)
            if sign < 0:
                bcross = tuple((i, -s) for (i, s) in bcross)
            nbraid = base + bcross
            k = mono_key(nw, nbraid)
            if k in out:
                ow, ob, oc = out[k]
                out[k] = (ow, ob, oc + ca * cb)
            else:
                out[k] = (nw, nbraid, ca * cb)
    return normalize_poly(out)


def _eval_copy(pa: BraidedPoly) -> BraidedPoly:
    """Value of ``COPY(X)``: each strand block is duplicated block-diagonally
    (the two copies sit in parallel, no crossing).  For a mono ``(w, b, c)``
    on ``n`` strands the copy is ``(w + w, block_sum(b, b, n), c)``."""
    out: BraidedPoly = {}
    for (_, (w, b, c)) in pa.items():
        n = len(w)
        nw = w + w
        nb = block_sum(b, b, n)
        k = mono_key(nw, nb)
        out[k] = (nw, nb, c)
    return out


def braided_key(c: Circuit) -> tuple:
    """Canonical hashable key of the braided value of ``c`` (the braid-fiber
    id).  A sorted tuple of ``(word, braid-NF-key, coeff)``; two circuits lie
    in the same braid-fiber iff their braided keys are equal."""
    poly = eval_braid(c)
    items: list[tuple] = []
    for k, (w, b, co) in poly.items():
        items.append((w, braid_nf_key(len(w), b), co))
    items.sort()
    return tuple(items)


def _comm_eval_with_cross(c: Circuit) -> sp.Expr:
    """Commutative polynomial of ``c`` treating ``cross``/``crossinv`` as the
    (commutative) product of their two inputs — the forgetful map ``σ_i ↦ id``.

    The braided nodes ``cross``/``crossinv`` have no commutative analogue in
    :func:`apoly.circuit.eval_circuit`; commutatively a crossing does not
    change the product, so we read them as ``mul``.  This is the value
    against which :func:`braided_to_comm` (the braided evaluation with the
    braid forgotten) is checked for soundness."""
    from .circuit import eval_circuit, Op, Var, Const
    cache: dict[int, sp.Expr] = {}

    def go(nid: int) -> sp.Expr:
        if nid in cache:
            return cache[nid]
        node = c.nodes[nid]
        if isinstance(node, Var):
            v = sp.Symbol(node.name, integer=True)
        elif isinstance(node, Const):
            v = sp.Integer(node.value)
        elif node.op == "add":
            v = sp.expand(sum(go(a) for a in node.args))
        elif node.op == "mul":
            v = sp.Integer(1)
            for a in node.args:
                v = v * go(a)
            v = sp.expand(v)
        elif node.op in ("cross", "crossinv"):
            v = sp.expand(go(node.args[0]) * go(node.args[1]))
        elif node.op == "neg":
            v = sp.expand(-go(node.args[0]))
        elif node.op == "copy":
            v = go(node.args[0])
        elif node.op == "delete":
            v = sp.Integer(0)
        else:
            raise ValueError(f"bad op {node.op!r}")
        cache[nid] = v
        return v

    total = sp.Integer(0)
    for o in c.outputs:
        total = total + go(o)
    return sp.expand(total)


def braided_sound(c: Circuit) -> bool:
    """Does ``eval_braid`` forget correctly to the commutative polynomial?

    The defining soundness check: setting every ``σ_i ↦ id`` (forget the
    braid) must recover the commutative polynomial (with ``cross``/``crossinv``
    read as the commutative product).  Every braided-sound rewrite preserves
    the braided key; every *commutativity-dependent* move (a swap that is NOT
    a recorded crossing) breaks it — exactly the localization measured in
    :data:`exp41` Part C."""
    return sp.expand(braided_to_comm(eval_braid(c))
                     - _comm_eval_with_cross(c)) == 0


# =========================================================================
# The crossing node + the braiding rewrites
# =========================================================================

def cross(a: Circuit, b: Circuit) -> Circuit:
    """A positive crossing ``σ`` of the two input blocks (the braiding
    ``c_{A,B}``).  Records a crossing as *data* (an ``Op('cross', ...)`` node)
    so that ``σ_i² ≠ id`` — two crossings are a distinct 0-cell from zero.
    This is the braid-group-versus-symmetric-group distinction, not a
    Reidemeister-I statement."""
    from .circuit import _merge
    c = Circuit()
    ra = _merge(c, a)
    rb = _merge(c, b)
    head = c.add_node(Op("cross", (ra[a.outputs[0]], rb[b.outputs[0]])))
    c.outputs = [head]
    return c


def cross_inv(a: Circuit, b: Circuit) -> Circuit:
    """The inverse crossing ``σ⁻¹`` (Reidemeister II partner)."""
    from .circuit import _merge
    c = Circuit()
    ra = _merge(c, a)
    rb = _merge(c, b)
    head = c.add_node(Op("crossinv", (ra[a.outputs[0]], rb[b.outputs[0]])))
    c.outputs = [head]
    return c


def find_cross_redexes(c: Circuit) -> list[int]:
    """Positions ``i`` where a crossing ``σ_i`` may be inserted into a MUL
    node of ``c`` (between adjacent children).  Used by the braided Squier
    construction to enumerate the braid generators acting on each 0-cell."""
    out: list[int] = []
    for nid in sorted(c.nodes):
        node = c.nodes[nid]
        if isinstance(node, Op) and node.op == "mul" and len(node.args) >= 2:
            for i in range(len(node.args) - 1):
                out.append(i)
    return out


def apply_cross(c: Circuit, mul_nid: int, slot: int, sign: int = +1
                ) -> Circuit:
    """Insert a crossing ``σ`` (sign) between the adjacent MUL children at
    ``(mul_nid, slot)`` and ``(mul_nid, slot+1)``.

    The two children are replaced by a single ``cross`` (or ``crossinv``) node
    reading both; the MUL arity drops by one.  Sound: ``eval_braid`` records
    the crossing in the braid word, so the commutative projection is unchanged
    but the braid-fiber changes."""
    c = c.copy()
    node = c.nodes[mul_nid]
    assert isinstance(node, Op) and node.op == "mul"
    a = node.args[slot]
    b = node.args[slot + 1]
    opname = "cross" if sign > 0 else "crossinv"
    cross_id = c.add_node(Op(opname, (a, b)))
    new_args = (node.args[:slot] + (cross_id,) + node.args[slot + 2:])
    c.nodes[mul_nid] = Op("mul", new_args)
    return c.prune()


# =========================================================================
# The braided Squier / Cayley 2-complex (the b₁ detector)
# =========================================================================
#
# For the pure-crossing sub-system the braided Squier complex is exactly the
# CAYLEY 2-COMPLEX of the braid group ``B_n`` (0-cells = braided values,
# 1-cells = generators ``σ_i``, 2-cells = the braid relations).  This is the
# cleanest finite window onto the braid monodromy:
#
#   • Reidemeister III  (Yang–Baxter)  σ_i σ_{i+1} σ_i = σ_{i+1} σ_i σ_{i+1}
#       is a 2-cell filling the YB hexagon at every vertex.
#   • far-commute       σ_i σ_j = σ_j σ_i  (|i−j| ≥ 2)  is a 2-cell (a square).
#   • Reidemeister II   σ_i σ_i⁻¹ = id      is a 2-cell (a bigon).
#   • symmetric quotient σ_i² = id              is NOT a braid relation.
#       Its absence is the defining ``B_n``-vs-``S_n`` distinction.
#
# Reidemeister I is different: it creates/removes a curl in a tangle diagram.
# Fixed-strand monotone Artin braid words contain no such curl, so R-I is not
# expressible in this complex.  A tangle/ribbon extension represents it using
# twist/framing data.
#
# :func:`build_braid_complex` builds finite balls in this presentation complex.
# Their computed ``b₁`` is a finite-window diagnostic: withholding YB cells
# leaves visible cycles, while attaching the enumerated braid-relation cells
# fills them in the tested balls.  This finite calculation is not, by itself,
# a proof of global simple connectivity.


@dataclass
class BraidComplex:
    """The braided Squier / Cayley 2-complex of ``B_n`` on a finite ball.

    Attributes
    ----------
    n_strands : int
    vertex_keys : list of canonical braided-mono keys (the 0-cells).
    edges : list of ``(key_a, key_b)`` (undirected 1-cells, deduped).
    two_cells : list of boundary *walks* (each a list of vertex keys).
    yb_cells, farcomm_cells, rii_cells : counts of each 2-cell family.
    gen_edges : dict mapping each 1-cell to the (gen, sign) that produced it
                (diagnostic; the complex itself is undirected).
    """
    n_strands: int = 0
    vertex_keys: list = field(default_factory=list)
    edges: list[tuple] = field(default_factory=list)
    two_cells: list[list] = field(default_factory=list)
    yb_cells: int = 0
    farcomm_cells: int = 0
    rii_cells: int = 0
    gen_edges: dict = field(default_factory=dict)


def _braid_step(word: tuple, braid: tuple, i: int, sign: int):
    """Apply ``σ_i`` (sign) to a braided monomial ``(word, braid)``:
    swap ``word[i], word[i+1]`` and append ``(i, sign)`` to the braid."""
    wl = list(word)
    wl[i], wl[i + 1] = wl[i + 1], wl[i]
    return (tuple(wl), braid + ((i, sign),))


def build_braid_complex(n_strands: int, base_word: tuple[str, ...],
                         max_len: int,
                         cells: tuple[str, ...] = ("yb", "farcomm", "rii"),
                         ) -> BraidComplex:
    """Build the braided Squier / Cayley 2-complex of ``B_{n_strands}`` on the
    ball of braids reachable from ``(base_word, ε)`` by the Artin generators
    ``σ_0, …, σ_{n-2}`` and their inverses, truncated to braid-word length
    ``≤ max_len``.

    ``cells`` selects which 2-cell families to attach: ``'yb'`` (Yang–Baxter /
    Reidemeister III), ``'farcomm'`` (far-commute), ``'rii'`` (Reidemeister II).
    The complex is finite (the ball in the Cayley graph of ``B_n``).
    """
    n = n_strands
    gens = list(range(n - 1))  # σ_0 .. σ_{n-2}

    def kkey(word, braid):
        return (word, braid_nf_key(n, braid))

    start = (base_word, ())
    start_key = kkey(*start)
    vertices: dict[tuple, tuple] = {start_key: start}   # key -> (word, braid)
    # BFS by Artin-word length
    frontier = [start_key]
    for _ in range(max_len):
        nxt = []
        for vk in frontier:
            word, braid = vertices[vk]
            for i in gens:
                for sign in (+1, -1):
                    nw, nb = _braid_step(word, braid, i, sign)
                    if len(nb) > max_len:
                        continue
                    nk = kkey(nw, nb)
                    if nk not in vertices:
                        vertices[nk] = (nw, nb)
                        nxt.append(nk)
        frontier = nxt

    # 1-cells: each generator application (undirected).
    vlist = list(vertices.keys())
    vidx = {k: j for j, k in enumerate(vlist)}
    edge_set: set[tuple] = set()
    gen_edges: dict[tuple, tuple] = {}
    for vk in vlist:
        word, braid = vertices[vk]
        for i in gens:
            for sign in (+1, -1):
                nw, nb = _braid_step(word, braid, i, sign)
                if len(nb) > max_len + 1:    # allow the edge to land just past
                    continue
                nk = kkey(nw, nb)
                if nk not in vertices:
                    continue
                e = (min(vk, nk), max(vk, nk))
                edge_set.add(e)
                gen_edges.setdefault(e, (i, sign))
    edges = sorted(edge_set)

    bc = BraidComplex(n_strands=n, vertex_keys=vlist, edges=edges,
                       gen_edges=gen_edges)

    # ---- 2-cells --------------------------------------------------------
    eidx = {e: j for j, e in enumerate(edges)}

    def edge_between(a, b):
        if a == b:
            return None
        return eidx.get((min(a, b), max(a, b)))

    def add_cell(walk_keys):
        bc.two_cells.append(walk_keys)

    for vk in vlist:
        word, braid = vertices[vk]

        # Reidemeister II:  σ_i σ_i⁻¹ = id  (and σ_i⁻¹ σ_i = id).
        # The bigon: vk --σ_i--> v1 --σ_i⁻¹--> vk.  Boundary walk [vk, v1].
        if "rii" in cells:
            for i in gens:
                w1, b1 = _braid_step(word, braid, i, +1)
                k1 = kkey(w1, b1)
                if k1 not in vertices:
                    continue
                # the reverse step lands back at vk by construction
                if edge_between(vk, k1) is not None:
                    add_cell([vk, k1])
                    bc.rii_cells += 1

        # far-commute:  σ_i σ_j = σ_j σ_i  for |i-j| >= 2  (a square).
        if "farcomm" in cells:
            for (i, j) in itertools.combinations(gens, 2):
                if abs(i - j) < 2:
                    continue
                wi, bi = _braid_step(word, braid, i, +1)
                wij, bij = _braid_step(wi, bi, j, +1)
                wj, bj = _braid_step(word, braid, j, +1)
                wji, bji = _braid_step(wj, bj, i, +1)
                ki, kj, kij, kji = (kkey(wi, bi), kkey(wj, bj),
                                     kkey(wij, bij), kkey(wji, bji))
                if kij not in vertices or kji not in vertices:
                    continue
                if kij != kji:
                    continue   # should not happen (far-commute is a relation)
                if all(edge_between(a, b) is not None for (a, b) in
                       [(vk, ki), (ki, kij), (vk, kj), (kj, kij)]):
                    add_cell([vk, ki, kij, kj])
                    bc.farcomm_cells += 1

        # Reidemeister III (Yang–Baxter):  σ_i σ_{i+1} σ_i = σ_{i+1} σ_i σ_{i+1}
        # The hexagon: vk → a → b → top  =  vk → c → d → top.
        if "yb" in cells:
            for i in gens:
                j = i + 1
                if j not in gens:
                    continue
                # LHS path: σ_i, σ_j, σ_i
                w1, b1 = _braid_step(word, braid, i, +1)
                w2, b2 = _braid_step(w1, b1, j, +1)
                w3, b3 = _braid_step(w2, b2, i, +1)
                # RHS path: σ_j, σ_i, σ_j
                u1, c1 = _braid_step(word, braid, j, +1)
                u2, c2 = _braid_step(u1, c1, i, +1)
                u3, c3 = _braid_step(u2, c2, j, +1)
                k1, k2, k3 = kkey(w1, b1), kkey(w2, b2), kkey(w3, b3)
                m1, m2, m3 = kkey(u1, c1), kkey(u2, c2), kkey(u3, c3)
                verts_needed = [k1, k2, k3, m1, m2]
                if any(v not in vertices for v in verts_needed):
                    continue
                if k3 != m3:
                    continue   # YB should close; skip if truncated away
                # hexagon walk: vk -> k1 -> k2 -> k3(=m3) -> m2 -> m1 -> vk
                walk = [vk, k1, k2, k3, m2, m1]
                if all(walk[t] != walk[t + 1] for t in range(len(walk) - 1)):
                    add_cell(walk)
                    bc.yb_cells += 1
    return bc


# ---- homology of the braided complex ------------------------------------

def _rank_sparse_mod(columns, p: int) -> int:
    """Row-echelon rank over GF(p) of a sparse integer matrix given by its
    *columns* (each a ``{row: coeff}`` dict).  (Mirrors :mod:`apoly.squier`.)"""
    pivot: dict[int, dict[int, int]] = {}
    rank = 0
    for col in columns:
        c = {r: v % p for r, v in col.items() if v % p != 0}
        while c:
            r = min(c)
            if r in pivot:
                pc = pivot[r]
                f = c[r]
                for rr, vv in pc.items():
                    nv = (c.get(rr, 0) - f * vv) % p
                    if nv:
                        c[rr] = nv
                    else:
                        c.pop(rr, None)
            else:
                inv = pow(c[r], p - 2, p)
                pivot[r] = {rr: (vv * inv) % p for rr, vv in c.items()}
                rank += 1
                break
    return rank


def _graph_components(vertex_keys, edges) -> int:
    n = len(vertex_keys)
    if n == 0:
        return 0
    vidx = {k: i for i, k in enumerate(vertex_keys)}
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        parent[find(x)] = find(y)

    for (u, v) in edges:
        union(vidx[u], vidx[v])
    return len({find(i) for i in range(n)})


def braid_homology(bc: BraidComplex, primes: tuple = (2, 3)) -> dict:
    """First homology ``H₁ = ker ∂₁ / im ∂₂`` of the braided complex.

    Returns a dict with ``b0`` (components), ``b1_q`` (the headline Betti
    number over GF(2)), GF(2)/GF(3) cross-checks, and cell counts for this
    finite complex.  ``b₁`` diagnoses cycles left unfilled by the enumerated
    cells in the chosen ball; it does not by itself prove global coherence or
    simple connectivity."""
    vidx = {k: i for i, k in enumerate(bc.vertex_keys)}
    eidx = {e: j for j, e in enumerate(bc.edges)}
    nV, nE, nC = len(bc.vertex_keys), len(bc.edges), len(bc.two_cells)
    cols1 = [{vidx[u]: -1, vidx[v]: 1} for (u, v) in bc.edges]
    cols2: list[dict[int, int]] = []
    for walk in bc.two_cells:
        d: dict[int, int] = {}
        for a, b in zip(walk, walk[1:] + walk[:1]):
            if a == b:
                continue
            e = (min(a, b), max(a, b))
            j = eidx.get(e)
            if j is None:
                continue
            sign = 1 if (a, b) == e else -1
            d[j] = d.get(j, 0) + sign
        cols2.append(d)
    b0 = _graph_components(bc.vertex_keys, bc.edges)
    rank_d1 = nV - b0
    cycle_rank = nE - rank_d1
    rank_d2_p = {p: _rank_sparse_mod(cols2, p) for p in primes}
    b1_p = {p: cycle_rank - rank_d2_p[p] for p in primes}
    return {
        "b0": b0,
        "connected": (b0 == 1) if nV > 0 else True,
        "cycle_rank": cycle_rank,
        "rank_d1": rank_d1,
        "rank_d2": rank_d2_p.get(2, 0),
        "b1_q": b1_p.get(2, 0),
        "b1_f2": b1_p.get(2),
        "b1_f3": b1_p.get(3),
        "torsion_free": len(set(b1_p.values())) == 1,
        "n_vertices": nV,
        "n_edges": nE,
        "n_cells": nC,
        "n_yb": bc.yb_cells,
        "n_farcomm": bc.farcomm_cells,
        "n_rii": bc.rii_cells,
        "euler": nV - nE + nC,
    }


# ---- the Yang–Baxter / R-II cell families as standalone enumerators ------

def yang_baxter_cells(n_strands: int, base_word, max_len: int) -> int:
    """Count of Yang–Baxter (Reidemeister III) hexagons in the ball."""
    bc = build_braid_complex(n_strands, base_word, max_len, cells=("yb",))
    return bc.yb_cells


def rii_cells(n_strands: int, base_word, max_len: int) -> int:
    """Count of Reidemeister-II bigons in the ball."""
    bc = build_braid_complex(n_strands, base_word, max_len, cells=("rii",))
    return bc.rii_cells


# =========================================================================
# Seeds (the Yang–Baxter relation as the archetypal braid critical pair)
# =========================================================================

# The single defining relation of B_n (n >= 3) is the Yang–Baxter equation
# σ_i σ_{i+1} σ_i = σ_{i+1} σ_i σ_{i+1}.  As a *critical pair* of the crossing
# rewrite system it is the direct analogue of CP-1 (the distributivity pair
# (a+b)(c+d)) of the commutative layer: a single term carrying two overlapping
# crossing-redexes whose two resolution orders must join.  Joinability *is*
# the Yang–Baxter equation; failure-to-join *is* the b₁ obstruction.
YB_RELATION_SEEDS = [
    ("YB-1  σ_0 σ_1 σ_0  vs  σ_1 σ_0 σ_1   on (a,b,c)   [B_3]",
     ("a", "b", "c"), 3, 0, 1),
    ("YB-2  σ_1 σ_2 σ_1  vs  σ_2 σ_1 σ_2   on (a,b,c,d) [B_4]",
     ("a", "b", "c", "d"), 4, 1, 2),
]
