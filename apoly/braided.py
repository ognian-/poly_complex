"""Stage V — the braided / skew refinement of the circuit fiber
(theory-1.md §17, §25.7, §25.8; audit-1.md §7(5); work-11 §6).

The commutative circuit layer (Stages I–III, :mod:`apoly.circuit`,
:mod:`apoly.critical`, :mod:`apoly.squier`) has, by work-3..6, a **universal
contractible** fiber: for every polynomial ``p`` the circuit fiber
``eval^{-1}(p)`` is connected (π₀), simply connected (π₁ = 0), and
contractible (π₂ = 0).  That story rests on a single seam that the work logs
have named in every stage since work-3 and never disturbed: **commutativity is
quotiented in implicitly**, by :func:`apoly.circuit.canon_key` sorting the
arguments of every ADD/MUL node.  Two circuits that differ only by factor order
— ``mul(a,b,c)`` and ``mul(c,b,a)`` — are the *same* 0-cell of the Squier
complex.  The π₀/π₁/π₂ theorems are proved *modulo* that quotient.

This module deforms the seam and measures what happens.  The deformation is the
**Manin quantum plane** (theory §17.3, §25.8): replace the commutative
polynomial ring ``ZZ[X]`` by the skew ring in which adjacent factors
q-commute,

    b * a  =  q * a * b      for variables a < b      (q a formal parameter)

and recover the commutative theory at ``q = 1``.  Every existing rewrite
(distributivity, unit, annihilation, negation, Frobenius copy, flatten,
collect, const-fold) is a ring identity, hence **sound in the skew ring for
every q**; only *commutativity* — exchanging two adjacent factors — fails to be
sound for ``q != 1``.  So the skew value partitions the single commutative
fiber into several **skew-fibers**, and the symmetric group ``S_k`` acts on
them by permuting factors — a concrete monodromy representation (§25.7).

This log delivers the *symmetric* (q-skew) layer rigorously and identifies the
*genuine braid* (Reidemeister / ``sigma_i^2 != id``) layer as the remaining
scope: detecting over- versus under-crossings requires recording crossings as
data (a monoidal-category circuit with explicit braiding nodes), which the
n-ary-MUL representation cannot express.  See the experiment
``exp27_braided.py`` and work-12 §6.

Representation
--------------
A **skew monomial** is a target-ordered (sorted by variable name) factor tuple
together with an accumulated ``q``-exponent.  We store a **skew polynomial** as

    dict { sorted_var_tuple : sympy_Expr_in_q }

i.e. one entry per commutative monomial, value a polynomial in ``q`` collecting
the (possibly several) q-weights that land on that monomial.  Two skew
polynomials are equal iff their dicts are equal — this is the **skew key** used
to partition fibers.

:func:`eval_q` evaluates a circuit in the skew ring; :func:`skew_key` returns
its canonical hashable form; :func:`find_swap_redexes` /
:func:`apply_swap` realise the (q-breaking) commutativity exchange as an
explicit rewrite, so the localization "only swaps cross skew-fibers" can be
checked mechanically.
"""

from __future__ import annotations

import sympy as sp

from .circuit import Circuit, Node, Var, Const, Op
from .critical import Redex

# The deformation parameter.  ``q = 1`` recovers the commutative theory.
Q = sp.Symbol("q", positive=True)

__all__ = [
    "Q",
    "eval_q",
    "skew_key",
    "skew_to_comm",
    "cross_inv",
    "find_swap_redexes",
    "apply_swap",
    "swap_changes_key",
]


# ---- skew-monomial arithmetic -------------------------------------------

def cross_inv(s1: tuple[str, ...], s2: tuple[str, ...]) -> int:
    """Number of inversions *between* two already-sorted variable-name tuples.

    Used when multiplying skew monomials ``(s1, w1) * (s2, w2)``: the product's
    ordered factor list is ``s1`` followed by ``s2`` (both internally sorted,
    so there are no inversions *within* either).  The additional q-weight
    acquired on sorting the concatenation is exactly the number of pairs
    ``(x in s1, y in s2)`` with ``x > y`` lexicographically.  This is the
    bubble-sort weight of the quantum plane ``ba = q ab``."""
    n = 0
    for x in s1:
        for y in s2:
            if x > y:
                n += 1
    return n


def _skew_zero() -> dict:
    return {}


def _skew_add_into(acc: dict, key: tuple, coeff: sp.Expr) -> None:
    """In-place add ``coeff`` at ``key`` of the skew-polynomial dict ``acc``."""
    coeff = sp.expand(coeff)
    if key in acc:
        s = sp.expand(acc[key] + coeff)
        if s == 0:
            del acc[key]
        else:
            acc[key] = s
    elif coeff != 0:
        acc[key] = coeff


def _skew_mul(a: dict, b: dict) -> dict:
    """Ordered product of two skew polynomials (factors of ``a`` left of ``b``)."""
    out: dict = {}
    for t1, p1 in a.items():
        for t2, p2 in b.items():
            merged = tuple(sorted(t1 + t2))
            w = cross_inv(t1, t2)
            _skew_add_into(out, merged, sp.expand(p1 * p2 * Q ** w))
    return out


# ---- circuit evaluation in the skew ring --------------------------------

def eval_q(c: Circuit) -> dict:
    """The skew-polynomial value of ``c`` in the quantum plane (``ba = q ab``).

    Returns a dict ``{ sorted_var_tuple : Expr_in_q }``.  Multiplication
    (MUL) is the *ordered* product of the children's skew values, taken in
    argument order; adjacent out-of-order factors accumulate a factor of ``q``.
    Substituting ``q = 1`` recovers :func:`apoly.circuit.eval_circuit` exactly.
    """
    cache: dict[int, dict] = {}

    def go(nid: int) -> dict:
        if nid in cache:
            return cache[nid]
        node = c.nodes[nid]
        if isinstance(node, Var):
            v: dict = {(node.name,): sp.Integer(1)}
        elif isinstance(node, Const):
            v = {(): sp.Integer(node.value)}
        elif node.op == "add":
            acc = _skew_zero()
            for a in node.args:
                for t, p in go(a).items():
                    _skew_add_into(acc, t, p)
            v = acc
        elif node.op == "mul":
            acc = {(): sp.Integer(1)}            # multiplicative unit
            for a in node.args:
                acc = _skew_mul(acc, go(a))
            v = acc
        elif node.op == "neg":
            acc = _skew_zero()
            for t, p in go(node.args[0]).items():
                _skew_add_into(acc, t, sp.expand(-p))
            v = acc
        elif node.op == "copy":
            # COPY is the identity on values (the Frobenius comonoid copy).
            v = dict(go(node.args[0]))
        elif node.op == "delete":
            v = _skew_zero()                     # the counit maps to 0 on outputs
        else:
            raise ValueError(f"bad op {node.op!r}")
        cache[nid] = v
        return v

    total = _skew_zero()
    for o in c.outputs:
        for t, p in go(o).items():
            _skew_add_into(total, t, p)
    return total


def skew_to_comm(skew: dict) -> sp.Expr:
    """Set ``q = 1`` in a skew polynomial -> the commutative polynomial."""
    comm = sp.Integer(0)
    for t, p in skew.items():
        c1 = sp.expand(p.subs(Q, 1))
        mon = sp.Integer(1)
        for name in t:
            mon = mon * sp.Symbol(name, integer=True)
        comm = sp.expand(comm + c1 * mon)
    return comm


def skew_key(c: Circuit) -> tuple:
    """Canonical hashable key of the skew value of ``c`` (the skew-fiber id).

    A sorted tuple of ``(sorted_var_tuple, expanded_q_polynomial)`` pairs.
    Two circuits lie in the same skew-fiber iff their skew keys are equal."""
    skew = eval_q(c)
    items = []
    for t in sorted(skew.keys()):
        items.append((t, sp.expand(skew[t])))
    return tuple(items)


# ---- the commutativity exchange as an explicit (q-breaking) rewrite -----

def find_swap_redexes(c: Circuit) -> list[Redex]:
    """Every adjacent-factor exchange in every ADD/MUL node of ``c``.

    Each redex is ``Redex("swap", nid, slot)`` with the meaning
    ``node.args[slot], node.args[slot+1]  ->  node.args[slot+1], node.args[slot]``.
    This is the *commutativity* that :func:`canon_key` quotiented in silently;
    making it an explicit rewrite is what lets us measure that it — and it
    alone — crosses skew-fibers."""
    out: list[Redex] = []
    for nid in sorted(c.nodes):
        node = c.nodes[nid]
        if isinstance(node, Op) and node.op in ("add", "mul") \
                and len(node.args) >= 2:
            for i in range(len(node.args) - 1):
                out.append(Redex("swap", nid, i))
    return out


def apply_swap(c: Circuit, redex: Redex) -> Circuit:
    """Perform the adjacent-argument exchange ``redex`` on a copy of ``c``."""
    assert redex.rule == "swap"
    out = c.copy()
    node = out.nodes[redex.nid]
    args = list(node.args)
    i = redex.slot
    args[i], args[i + 1] = args[i + 1], args[i]
    out.nodes[redex.nid] = Op(node.op, tuple(args))
    return out


def swap_changes_key(c: Circuit) -> bool:
    """Does *some* swap redex on ``c`` change its skew key?

    Used by the localization check (work-12 Part C): for a circuit whose MUL
    nodes contain only *equal* adjacent factors (e.g. ``a*a``) even a swap is
    q-silent; for *distinct* adjacent factors every swap crosses a
    skew-fiber.  Returns True iff at least one swap on ``c`` is non-silent."""
    k0 = skew_key(c)
    for r in find_swap_redexes(c):
        if skew_key(apply_swap(c, r)) != k0:
            return True
    return False
