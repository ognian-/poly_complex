"""Finite critical-pair diagnostics for the circuit rewrite system.

Audit-2 correction (work 39): the supplied seed list is hand selected, not a
mechanical occurrence-typed enumeration modulo AC.  ``all_joinable`` means
all pairs in that finite list joined under this implementation.  Termination
of the full expanding system and local/global confluence remain unproved, and
confluence would classify descendants of a common ancestor rather than all
equal-evaluation presentations.

This module addresses Open Question 25.10 ("Coherence of the rewrite system")
and the §14 "higher-dimensional rewrite theory" program for the *circuit* layer
(Stage III).  Work-2 / exp14 observed that :func:`apoly.circuit.fully_expand`
reaches a canonical expanded circuit on tested inputs.  The structural
question is **local confluence**
of the actual rewrite system

    R = { distributivity, Frobenius Δ through + and ×,
          unit, annihilation, negation-cancellation, fuse }

i.e. whether every *critical pair* (overlap of two redexes) is **joinable**.
By Newman's lemma, a terminating + locally-confluent rewrite system is
confluent, hence has unique normal forms — the precise meaning of "the
expanded circuit is the canonical form".

The seven rewrite rules
-----------------------
For reference (full categorical forms in §18.4–§18.5):

  dist       MUL(x_1,..,x_{i-1}, ADD(t_1,..,t_r), x_{i+1},..,x_k)
                -->  ADD( MUL(x_1,..,t_1,..,x_k), ..., MUL(..,t_r,..) )
  copy-add   COPY(ADD(t_1,..,t_r))  -->  ADD(COPY(t_1),..,COPY(t_r))
  copy-mul   COPY(MUL(t_1,..,t_r))  -->  MUL(COPY(t_1),..,COPY(t_r))
  unit       MUL(..,CONST 1,..) --> drop the 1 ;  ADD(..,CONST 0,..) --> drop the 0
  annihil    MUL(..,CONST 0,..) --> CONST 0
  neg-cancel ADD(.., x, .., NEG(x), ..) --> remove the x/NEG(x) pair
  fuse       COPY(COPY(x))      --> COPY(x)
  flatten    ADD(..,ADD(..),..) --> ADD(all args) ; same for MUL  (associativity)

``flatten`` is the AC (associativity) coherence; together with the
argument-multiset equality built into :func:`canon_key` it gives a canonical
form modulo associativity+commutativity of ADD and MUL — the natural quotient
for a commutative-ring circuit model.

Termination status
------------------
The shrink rules (annihil, neg-cancel, unit, fuse, flatten) strictly decrease
node count.  ``dist`` and the Frobenius copy rules expand.  The historical
candidate measure

    µ(c) = ( #MUL-nodes-that-have-an-ADD-descendant ,
             lexicographic multiset of ADD-subtree sizes under each MUL )

has only been proved for restricted atomic/shrink cases; a per-rule decrease
for nested expanding factors is not established.  Empirically
:func:`reduce_circuit` terminates on the finite exp18 panel and random samples.
That bounded observation is not a termination theorem.

Public entry points
-------------------
:func:`find_redexes`, :func:`apply_redex`, :func:`reduce_circuit`,
:func:`one_step_reducts`, :func:`is_normal_form`, :func:`joinable`,
:func:`critical_pair_joinable`, :func:`enumerate_critical_pairs`,
:func:`local_confluence_check`.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass
from typing import Callable

import sympy as sp

from .circuit import (
    Circuit, Node, Var, Const, Op, remap_refs,
    canon_key, eval_circuit, _replace_node,
)


def canon_key_of_subtree(c: Circuit, nid: int) -> tuple:
    """Structural key of the sub-DAG rooted at ``nid`` (AC-canonical for
    ADD/MUL).  Local helper for structural-equality matching (neg-cancel)."""
    cache: dict[int, tuple] = {}

    def key_of(i: int) -> tuple:
        if i in cache:
            return cache[i]
        node = c.nodes[i]
        if isinstance(node, Var):
            k: tuple = ("var", node.name)
        elif isinstance(node, Const):
            k = ("const", node.value)
        elif node.op in ("add", "mul"):
            k = (node.op, tuple(sorted(key_of(a) for a in node.args)))
        elif node.op in ("neg", "copy", "delete"):
            k = (node.op, key_of(node.args[0]))
        else:
            k = (node.op, node.args)
        cache[i] = k
        return k

    return key_of(nid)

__all__ = [
    "Redex",
    "find_redexes",
    "apply_redex",
    "reduce_circuit",
    "one_step_reducts",
    "is_normal_form",
    "joinable",
    "critical_pair_joinable",
    "enumerate_critical_pairs",
    "local_confluence_check",
    "SHRINK_RULES",
    "EXPAND_RULES",
    "ALL_RULES",
    "COMPLETION_RULES",
    "CORE_SEEDS",
    "NEG_SEEDS",
    "ALL_SEEDS",
    "reduce_completed",
    "local_confluence_check_completed",
]


# ---- redex representation ------------------------------------------------

@dataclass(frozen=True)
class Redex:
    """A single rewrite redex.

    ``rule`` is one of the rule labels above.  ``nid`` is the id of the *outer*
    node the rule fires on (the MUL for dist/unit/annihil, the COPY for the
    Frobenius rules, the ADD for unit-add/neg-cancel/flatten-add).  ``slot``
    optionally identifies which argument (for dist / unit / annihil).
    """
    rule: str
    nid: int
    slot: int | None = None

    def label(self) -> str:
        if self.rule == "dist":
            return f"dist@mul{self.nid}[{self.slot}]"
        return f"{self.rule}@{self.nid}"


SHRINK_RULES = frozenset(
    {"annihil", "unit-mul", "unit-add", "neg-cancel", "fuse",
     "flatten-add", "flatten-mul"})
EXPAND_RULES = frozenset({"dist", "copy-add", "copy-mul"})
ALL_RULES = SHRINK_RULES | EXPAND_RULES
# The *completion* rules close the antipode critical pairs (CP-8, CP-13) that
# the core 7-rule system leaves non-joinable.  They fall into two groups:
#   (i)  antipode-coherence: NEG is a ring + comonoid automorphism.  In the
#        present value-faithful model the single bridge rule ``neg-factor``
#        (NEG x -> MUL(CONST(-1), x)) suffices to make NEG mobile, because
#        every other NEG-coherence (neg-add, neg-mul, neg-copy) follows by
#        distributivity + Frobenius once NEG is expressed as a -1 factor.
#   (ii) coefficient collection: the local arithmetic rule that the
#        face-sum layer (Prop 4.1) performs intrinsically and the circuit
#        layer cannot, by purely local rewrites, perform — exactly the §8.1
#        boundary.  ``collect`` combines ADD-children with equal variable
#        parts by adding their integer coefficients.
COMPLETION_RULES = frozenset({
    "neg-factor",     # NEG(x)       -> MUL(CONST(-1), x)
    "neg-neg",        # NEG(NEG(x))  -> x            (involutive; fires first)
    "const-fold-mul", # MUL(..,CONST a,..,CONST b,..) -> fold a*b into one CONST
    "const-fold-add", # ADD(..,CONST a,..,CONST b,..) -> fold a+b into one CONST
    "collect",        # ADD of MULs with equal var-parts: combine coefficients
})
# (``copy-const`` — Δ on a constant — is a Frobenius rule, part of the core.)


# ---- redex discovery -----------------------------------------------------

def _is_const(c: Circuit, nid: int, value: int) -> bool:
    n = c.nodes[nid]
    return isinstance(n, Const) and n.value == value


def find_redexes(c: Circuit, completion: bool = False) -> list[Redex]:
    """Enumerate *all* redexes in ``c`` (one per (rule, location, slot)).

    Does not modify ``c``.  Used both by :func:`reduce_circuit` (which picks
    the first) and by :func:`one_step_reducts` / :func:`critical_pair_joinable`
    (which need the full set to detect overlaps).

    With ``completion=True`` also enumerates the antipode-completion redexes
    (:data:`COMPLETION_RULES`); see the module docstring."""
    redexes: list[Redex] = []
    for nid in sorted(c.nodes):
        node = c.nodes[nid]
        if node.op == "mul":
            # annihilation (any 0 arg)
            for i, a in enumerate(node.args):
                if _is_const(c, a, 0):
                    redexes.append(Redex("annihil", nid, i))
                    break  # one annihil redex per mul suffices
            # unit: drop the FIRST const-1
            for i, a in enumerate(node.args):
                if _is_const(c, a, 1):
                    redexes.append(Redex("unit-mul", nid, i))
                    break
            # distributivity: one redex per ADD arg
            for i, a in enumerate(node.args):
                if c.nodes[a].op == "add":
                    redexes.append(Redex("dist", nid, i))
            # flatten: nested mul
            for i, a in enumerate(node.args):
                if c.nodes[a].op == "mul":
                    redexes.append(Redex("flatten-mul", nid, i))
                    break
            if completion:
                # const-fold: two or more CONST args
                const_args = [a for a in node.args
                              if c.nodes[a].op == "const"]
                if len(const_args) >= 2:
                    redexes.append(Redex("const-fold-mul", nid))
        elif node.op == "add":
            # unit: drop the FIRST const-0
            for i, a in enumerate(node.args):
                if _is_const(c, a, 0):
                    redexes.append(Redex("unit-add", nid, i))
                    break
            # neg-cancel: look for an (x, NEG(x)) pair
            nc = _neg_cancel_slot(c, nid)
            if nc is not None:
                redexes.append(Redex("neg-cancel", nid, nc))
            # flatten: nested add
            for i, a in enumerate(node.args):
                if c.nodes[a].op == "add":
                    redexes.append(Redex("flatten-add", nid, i))
                    break
            if completion:
                const_args = [a for a in node.args
                              if c.nodes[a].op == "const"]
                if len(const_args) >= 2:
                    redexes.append(Redex("const-fold-add", nid))
                # coefficient collection: ≥2 MUL children with equal var-part
                if _collect_slot(c, nid) is not None:
                    redexes.append(Redex("collect", nid))
        elif node.op == "copy":
            inner = c.nodes[node.args[0]]
            if inner.op == "add":
                redexes.append(Redex("copy-add", nid))
            elif inner.op == "mul":
                redexes.append(Redex("copy-mul", nid))
            elif inner.op == "copy":
                redexes.append(Redex("fuse", nid))
            elif inner.op == "const":
                # Δ on a constant: a Frobenius rule (not antipode), always on.
                redexes.append(Redex("copy-const", nid))
        elif completion and node.op == "neg":
            inner = c.nodes[node.args[0]]
            if inner.op == "neg":
                redexes.append(Redex("neg-neg", nid))
            else:
                # neg-factor fires on any NEG whose child is not a NEG (so
                # neg-neg gets first priority via the shrink-ordering).
                redexes.append(Redex("neg-factor", nid))
    return redexes


def _neg_cancel_slot(c: Circuit, add_nid: int) -> int | None:
    """Return the arg-id of the ``x`` in the first (x, NEG(x)) pair inside the
    ADD at ``add_nid``, or None.

    NB: ``x`` is matched by **structural identity** (:func:`canon_key`), not by
    node id.  In the circuit DAG two ``var('a')`` leaves built independently
    have *different* ids but are the same term; the antipode law
    ``m_+ ∘ (id ⊗ S) ∘ Δ`` (§18.5 eq. 31) cancels structurally-equal operands
    regardless of sharing.  Comparing ids would silently miss cancellations."""
    args = c.nodes[add_nid].args
    # cache canon_key per node id (small circuits)
    ckey: dict[int, tuple] = {}
    def key(nid: int) -> tuple:
        if nid not in ckey:
            ckey[nid] = canon_key_of_subtree(c, nid)
        return ckey[nid]
    info: list[tuple[int, tuple, int]] = []  # (arg_id, core_key, sign)
    for a in args:
        n = c.nodes[a]
        if n.op == "neg":
            info.append((a, key(n.args[0]), -1))
        else:
            info.append((a, key(a), +1))
    for i, (ai, ci, si) in enumerate(info):
        for j, (aj, cj, sj) in enumerate(info):
            if i < j and ci == cj and si == -sj:
                return ai
    return None


# ---- rule application (position-specific) --------------------------------

def apply_redex(c: Circuit, redex: Redex) -> Circuit:
    """Apply exactly one redex; return the rewritten circuit (sound: eval is
    preserved by construction)."""
    c = c.copy()
    nid = redex.nid
    node = c.nodes[nid]
    rule = redex.rule

    if rule == "dist":
        # MUL(.., ADD(t_1,..,t_r), ..) at slot -> ADD(MUL(..,t_i,..))
        i = redex.slot
        add_child = c.nodes[node.args[i]]
        terms = add_child.args
        rest = tuple(x for j, x in enumerate(node.args) if j != i)
        new_muls = [c.add_node(Op("mul", rest + (t,))) for t in terms]
        add_id = c.add_node(Op("add", tuple(new_muls)))
        return _replace_node(c, nid, add_id).prune()

    if rule == "copy-add":
        inner = c.nodes[node.args[0]]  # ADD
        new_copies = [c.add_node(Op("copy", (t,))) for t in inner.args]
        add_id = c.add_node(Op("add", tuple(new_copies)))
        return _replace_node(c, nid, add_id).prune()

    if rule == "copy-mul":
        inner = c.nodes[node.args[0]]  # MUL
        new_copies = [c.add_node(Op("copy", (t,))) for t in inner.args]
        mul_id = c.add_node(Op("mul", tuple(new_copies)))
        return _replace_node(c, nid, mul_id).prune()

    if rule == "fuse":
        inner = c.nodes[node.args[0]]  # COPY
        return _replace_node(c, nid, inner.args[0]).prune()

    if rule == "annihil":
        zero = c.add_node(Const(0))
        return _replace_node(c, nid, zero).prune()

    if rule == "unit-mul":
        new_args = tuple(a for j, a in enumerate(node.args)
                         if not _is_const(c, a, 1))
        return _set_args(c, nid, "mul", new_args)

    if rule == "unit-add":
        new_args = tuple(a for j, a in enumerate(node.args)
                         if not _is_const(c, a, 0))
        return _set_args(c, nid, "add", new_args)

    if rule == "neg-cancel":
        # remove the (x, NEG(x)) pair from the ADD, matched structurally
        args = list(node.args)
        slot_arg = redex.slot
        sn = c.nodes[slot_arg]
        if sn.op == "neg":
            skey, ssign = canon_key_of_subtree(c, sn.args[0]), -1
        else:
            skey, ssign = canon_key_of_subtree(c, slot_arg), +1
        partner = None
        for a in args:
            if a == slot_arg:
                continue
            an = c.nodes[a]
            if an.op == "neg":
                akey, asign = canon_key_of_subtree(c, an.args[0]), -1
            else:
                akey, asign = canon_key_of_subtree(c, a), +1
            if akey == skey and asign == -ssign:
                partner = a
                break
        keep = tuple(a for a in args if a not in (slot_arg, partner))
        return _set_args(c, nid, "add", keep)

    if rule == "flatten-add" or rule == "flatten-mul":
        op = "add" if rule == "flatten-add" else "mul"
        i = redex.slot
        inner = c.nodes[node.args[i]]
        new_args = (tuple(a for j, a in enumerate(node.args) if j != i)
                    + inner.args)
        return _set_args(c, nid, op, new_args)

    # ---- completion rules (antipode-coherence + collection) -------------
    if rule == "neg-neg":
        inner = c.nodes[node.args[0]]  # NEG
        return _replace_node(c, nid, inner.args[0]).prune()

    if rule == "neg-factor":
        # NEG(x) -> MUL(CONST(-1), x)
        mone = c.add_node(Const(-1))
        mul_id = c.add_node(Op("mul", (mone, node.args[0])))
        return _replace_node(c, nid, mul_id).prune()

    if rule == "copy-const":
        # COPY(CONST c) -> CONST c   (both wires carry the same constant)
        return _replace_node(c, nid, node.args[0]).prune()

    if rule == "const-fold-mul":
        consts = [a for a in node.args if isinstance(c.nodes[a], Const)]
        prod = 1
        for a in consts:
            prod *= c.nodes[a].value
        keep = tuple(a for a in node.args if not isinstance(c.nodes[a], Const))
        folded = c.add_node(Const(prod))
        new_args = keep + (folded,) if keep else (folded,)
        return _set_args(c, nid, "mul", new_args)

    if rule == "const-fold-add":
        consts = [a for a in node.args if isinstance(c.nodes[a], Const)]
        s = sum(c.nodes[a].value for a in consts)
        keep = tuple(a for a in node.args if not isinstance(c.nodes[a], Const))
        folded = c.add_node(Const(s))
        new_args = keep + (folded,) if keep else (folded,)
        return _set_args(c, nid, "add", new_args)

    if rule == "collect":
        return _collect_at(c, nid)

    raise ValueError(f"unknown rule {rule!r}")


def _set_args(c: Circuit, nid: int, op: str, new_args: tuple) -> Circuit:
    """Rewrite node ``nid`` to have ``new_args``; if it becomes a 0-arity
    add/mul, replace with the unit (0 for add, 1 for mul); if it becomes
    1-arity, splice to its single argument.  Sound."""
    if not new_args:
        unit = c.add_node(Const(0 if op == "add" else 1))
        return _replace_node(c, nid, unit).prune()
    if len(new_args) == 1:
        return _replace_node(c, nid, new_args[0]).prune()
    c = c.copy()
    c.nodes[nid] = Op(op, new_args)
    return c.prune()


# ---- coefficient collection (the §8.1 bridge to the face-sum layer) ------

def _atom_view(c: Circuit, nid: int
               ) -> tuple[int, tuple, list[int]] | None:
    """View node ``nid`` as a signed unit atom ``(coeff, core_key, atom_ids)``.

    Generalizes the monomial view to *any* sub-term that is linear in
    arbitrary atoms (not just variables): CONST, VAR, COPY, NEG, or MUL of
    CONST-and-atoms.  Two nodes with equal ``core_key`` and opposite coeffs
    cancel under :func:`_collect_at`; this is what closes CP-13
    (``Δ(a) + (-1)·Δ(a) -> 0``).

    Returns ``(coeff, core_key, atom_ids)`` where ``atom_ids`` are node ids
    of the non-constant factors (reusable for rebuilding), or None if the node
    is not collectable at this level (ADD, or MUL containing a nested
    ADD/MUL — those need flatten/dist first)."""
    node = c.nodes[nid]
    if isinstance(node, Const):
        return (node.value, (), [])
    if node.op in ("var", "copy", "neg"):
        # singleton tuple, matching the mul convention so a bare atom X and a
        # 1·X / (-1)·X MUL share the same core_key and cancel under collect.
        return (1, (canon_key_of_subtree(c, nid),), [nid])
    if node.op == "mul":
        coeff = 1
        atoms: list[int] = []
        for a in node.args:
            an = c.nodes[a]
            if isinstance(an, Const):
                coeff *= an.value
            elif an.op in ("var", "copy", "neg"):
                atoms.append(a)
            else:
                return None  # nested mul/add inside → flatten/dist first
        core_key = tuple(sorted(canon_key_of_subtree(c, a) for a in atoms))
        return (coeff, core_key, atoms)
    return None  # add / delete / unknown


def _collect_slot(c: Circuit, add_nid: int) -> int | None:
    """Return the arg-id of the first child of an ADD that shares its
    variable/atom core with another child — a place where ``collect`` fires.
    None if no two children share a core (after atomic decomposition)."""
    args = c.nodes[add_nid].args
    seen_cores: set[tuple] = set()
    for a in args:
        av = _atom_view(c, a)
        if av is None:
            continue
        _, core_key, _ = av
        if core_key in seen_cores:
            return a
        seen_cores.add(core_key)
    return None


def _collect_at(c: Circuit, add_nid: int) -> Circuit:
    """Combine ADD-children with equal atom-cores by adding their integer
    coefficients; rebuild the ADD.  Sound (preserves the polynomial value).

    This is the one *arithmetic* rule of the system — the local face of the
    global operation the face-sum layer performs intrinsically (Prop 4.1)."""
    args = list(c.nodes[add_nid].args)
    groups: dict[tuple, list[int]] = {}   # core_key -> list of arg-ids
    template: dict[tuple, list[int]] = {} # core_key -> atom_ids to rebuild with
    order: list[tuple] = []
    nonmono: list[int] = []
    for a in args:
        av = _atom_view(c, a)
        if av is None:
            nonmono.append(a)
            continue
        _, core_key, atoms = av
        if core_key not in groups:
            groups[core_key] = []
            template[core_key] = atoms
            order.append(core_key)
        groups[core_key].append(a)
    new_children: list[int] = []
    for core_key in order:
        ids = groups[core_key]
        coeff = sum(_atom_view(c, i)[0] for i in ids)  # type: ignore[index]
        if coeff == 0:
            continue  # the group cancels — drop it
        atoms = template[core_key]
        if not atoms:
            new_children.append(c.add_node(Const(coeff)))
        elif len(atoms) == 1 and coeff == 1:
            new_children.append(atoms[0])  # bare atom, no const wrapper needed
        else:
            cc = c.add_node(Const(coeff))
            new_children.append(
                c.add_node(Op("mul", tuple([cc] + list(atoms)))))
    new_children.extend(nonmono)
    return _set_args(c, add_nid, "add", tuple(new_children))


# ---- reduction to normal form -------------------------------------------

def _one_reduce_step(c: Circuit,
                     prefer: frozenset[str] = SHRINK_RULES,
                     completion: bool = False,
                     ) -> tuple[Redex, Circuit] | None:
    """Find the first redex of a preferred rule class; if none, any redex.
    Returns the applied redex and the rewritten circuit, or None if ``c`` is
    a normal form."""
    redexes = find_redexes(c, completion=completion)
    if not redexes:
        return None
    # prefer shrink rules so the expander never chases a moving target; among
    # completion rules, prefer the cheap structural ones (neg-neg, copy-const)
    # over neg-factor/collect.
    priority = (
        {"neg-neg", "copy-const", "fuse", "flatten-add", "flatten-mul"}
        | SHRINK_RULES)
    for r in redexes:
        if r.rule in priority:
            return r, apply_redex(c, r)
    for r in redexes:
        if r.rule in ("const-fold-mul", "const-fold-add", "neg-factor"):
            return r, apply_redex(c, r)
    for r in redexes:
        if r.rule == "collect":
            return r, apply_redex(c, r)
    return redexes[0], apply_redex(c, redexes[0])


def reduce_circuit(c: Circuit, max_steps: int = 4000,
                    completion: bool = False) -> Circuit:
    """Reduce ``c`` to a normal form (no redex remains) by repeatedly firing
    the first available redex, shrink rules preferred.  Terminates on every
    circuit we have tested (see termination note in the module docstring).

    With ``completion=True`` also fires the antipode-completion rules
    (:data:`COMPLETION_RULES`), reaching the fully-collected expanded form."""
    c = c.copy()
    for _ in range(max_steps):
        step = _one_reduce_step(c, completion=completion)
        if step is None:
            return c
        c = step[1]
    raise RuntimeError(
        f"reduce_circuit did not terminate within {max_steps} steps; "
        f"circuit may have an infinite expansion (bug).")


def reduce_completed(c: Circuit, max_steps: int = 4000) -> Circuit:
    """Reduce with the *completed* rule set (core + antipode-coherence +
    coefficient collection).  Reaches the canonical expanded, collected form."""
    return reduce_circuit(c, max_steps=max_steps, completion=True)


def is_normal_form(c: Circuit, completion: bool = False) -> bool:
    """True iff no rewrite redex remains in ``c``."""
    return not find_redexes(c, completion=completion)


def one_step_reducts(c: Circuit, completion: bool = False
                      ) -> list[tuple[Redex, Circuit]]:
    """All circuits reachable from ``c`` in exactly one rewrite step (one per
    redex).  Used to enumerate branchings for critical-pair analysis."""
    out = []
    for r in find_redexes(c, completion=completion):
        out.append((r, apply_redex(c, r)))
    return out


# ---- joinability & critical pairs ---------------------------------------

def joinable(c1: Circuit, c2: Circuit, completion: bool = False) -> bool:
    """Are ``c1`` and ``c2`` joinable?  I.e. do they share a common normal
    form under :func:`reduce_circuit`?  Compared via :func:`canon_key`, which
    quotients by AC of ADD and MUL."""
    return (canon_key(reduce_circuit(c1, completion=completion))
            == canon_key(reduce_circuit(c2, completion=completion)))


@dataclass
class CriticalPairResult:
    name: str
    seed: Circuit
    redex_a: Redex
    redex_b: Redex
    reduct_a: Circuit
    reduct_b: Circuit
    nf_a: Circuit
    nf_b: Circuit
    joinable: bool
    eval_preserved: bool


def critical_pair_joinable(seed: Circuit, ra: Redex, rb: Redex,
                            completion: bool = False) -> CriticalPairResult:
    """Apply two redexes of the same seed independently, reduce both to normal
    form, and report joinability.  This is the local-confluence test for a
    single critical pair."""
    a = apply_redex(seed, ra)
    b = apply_redex(seed, rb)
    nfa = reduce_circuit(a, completion=completion)
    nfb = reduce_circuit(b, completion=completion)
    base = eval_circuit(seed)
    ok = (sp.expand(eval_circuit(a) - base) == 0
          and sp.expand(eval_circuit(b) - base) == 0)
    return CriticalPairResult(
        name="", seed=seed, redex_a=ra, redex_b=rb,
        reduct_a=a, reduct_b=b, nf_a=nfa, nf_b=nfb,
        joinable=canon_key(nfa) == canon_key(nfb),
        eval_preserved=ok)


# ---- enumeration of the standard critical pairs --------------------------
#
# A *critical pair* is an overlap of two rewrite redexes on one circuit.
# We enumerate a hand-selected finite family of *seed* circuits representing
# important overlaps among the seven rules.  Each listed overlap is genuine
# (not an artifact of sharing), but the list is not an AC-unification or
# occurrence-completeness theorem.

from .circuit import var, const, add, mul, neg, copy  # noqa: E402

_A = var("a"); _B = var("b"); _C = var("c"); _D = var("d")


def _seed_dist_dist_22() -> Circuit:
    """(a+b)(c+d): two ADD factors under one MUL — the canonical critical pair."""
    return mul(add(_A, _B), add(_C, _D))


def _seed_dist_dist_32() -> Circuit:
    """(a+b+c)(d+e... )-style: an n-ary ADD and another ADD under one MUL.
    Here (a+b+c)(d) is not a pair; use (a+b+c)(d+ (e)) — we just use a 3,2."""
    return mul(add(_A, _B, _C), add(_D, var("e")))


def _seed_dist_nested() -> Circuit:
    """(a+b)(c+d) under another factor: x·((a+b)(c+d)) — dist overlaps with
    itself when a MUL has two ADDs one level down through another MUL."""
    return mul(var("x"), mul(add(_A, _B), add(_C, _D)))


def _seed_copy_mul_dist() -> Circuit:
    """COPY(a·(b+c)): copy-mul overlaps with dist on the inner MUL.
    This is the Frobenius×distributivity coherence (§18.3 + §18.4)."""
    return copy(mul(_A, add(_B, _C)))


def _seed_copy_add_of_mul() -> Circuit:
    """COPY((a+b)·c): copy-mul (inner is MUL) vs dist on the MUL.  Dual of the
    above — copy sees a product of a sum and a factor."""
    return copy(mul(add(_A, _B), _C))


def _seed_unit_dist() -> Circuit:
    """1·(a+b): unit-mul overlaps with dist."""
    return mul(const(1), add(_A, _B))


def _seed_annihil_dist() -> Circuit:
    """0·(a+b): annihil overlaps with dist."""
    return mul(const(0), add(_A, _B))


def _seed_neg_cancel_dist() -> Circuit:
    """(a + (-a))·(b+c): neg-cancel (inner add) overlaps with dist (outer mul).
    Tests interaction of the antipode law (§18.5 eq. 31) with distributivity."""
    return mul(add(_A, neg(_A)), add(_B, _C))


def _seed_fuse_copy_add() -> Circuit:
    """COPY(COPY(a+b)): fuse overlaps with copy-add.  Frobenius coassociativity
    vs the additive copy law."""
    return copy(copy(add(_A, _B)))


def _seed_fuse_copy_mul() -> Circuit:
    """COPY(COPY(a·b)): fuse overlaps with copy-mul."""
    return copy(copy(mul(_A, _B)))


def _seed_copy_add_copy_mul() -> Circuit:
    """COPY((a+b)·(c+d)): copy-mul, then inside either factor we could
    copy-add.  The single COPY sees a MUL of two ADDs — copy-mul is one redex;
    there is no dist redex on the COPY itself, but the inner MUL has two dist
    redexes.  After copy-mul we get MUL(COPY(a+b), COPY(c+d)) and each COPY is
    a copy-add redex — a genuine 3-way branching."""
    return copy(mul(add(_A, _B), add(_C, _D)))


def _seed_unit_mul_under_dist() -> Circuit:
    """(1·a)(b+c): unit-mul on the left factor overlaps with dist on the outer
    MUL.  Checks that simplifying a unit inside a sum-factor commutes with
    distributing."""
    return mul(mul(const(1), _A), add(_B, _C))


def _seed_neg_cancel_under_copy() -> Circuit:
    """COPY((a) + (-a)): copy-add overlaps with neg-cancel.  Does copying a
    cancellable sum stay cancellable?"""
    return copy(add(_A, neg(_A)))


def _seed_dist_three_sums() -> Circuit:
    """(a+b)(c+d)(e+f): three ADD factors under one MUL — dist overlaps with
    itself in three positions; stresses the n-ary confluence of distributivity."""
    return mul(add(_A, _B), add(_C, _D), add(var("e"), var("f")))


def _seed_copy_dist_nested() -> Circuit:
    """COPY((a+b)(c+d) · x): copy-mul, dist, and a nested mul all overlap.
    A deeper Frobenius×distributivity interaction."""
    return copy(mul(mul(add(_A, _B), add(_C, _D)), var("x")))


def _seed_copy_const() -> Circuit:
    """COPY(1+0): copy-add overlaps with copy-const (Δ on a constant) and
    unit-add.  Exercises the Frobenius constant rule that the random positive
    stress test surfaced as necessary for core confluence."""
    return copy(add(const(1), const(0)))


# Seeds split by which rule-family they exercise.
#   POSITIVE = no NEG nodes: the finite panel joined in the historical run.
#   ANTIFOPE  = uses NEG: the frontier where the 7-rule system fails and the
#              completion rules are needed.
POSITIVE_SEED_BUILDERS = [
    ("CP-1  (a+b)(c+d)            [dist × dist]",
     _seed_dist_dist_22),
    ("CP-2  (a+b+c)(d+e)          [dist × dist, n-ary]",
     _seed_dist_dist_32),
    ("CP-3  x·((a+b)(c+d))        [dist × dist, nested]",
     _seed_dist_nested),
    ("CP-3b (a+b)(c+d)(e+f)       [dist × dist × dist]",
     _seed_dist_three_sums),
    ("CP-4  Δ(a·(b+c))            [copy-mul × dist]   ★ Frobenius×dist",
     _seed_copy_mul_dist),
    ("CP-5  Δ((a+b)·c)            [copy-mul × dist]   ★ dual",
     _seed_copy_add_of_mul),
    ("CP-5b Δ((a+b)(c+d)·x)       [copy-mul × dist, nested]",
     _seed_copy_dist_nested),
    ("CP-5c Δ(1 + 0)              [copy-add × copy-const × unit-add]",
     _seed_copy_const),
    ("CP-6  1·(a+b)               [unit × dist]",
     _seed_unit_dist),
    ("CP-7  0·(a+b)               [annihil × dist]",
     _seed_annihil_dist),
    ("CP-9  Δ(Δ(a+b))             [fuse × copy-add]",
     _seed_fuse_copy_add),
    ("CP-10 Δ(Δ(a·b))             [fuse × copy-mul]",
     _seed_fuse_copy_mul),
    ("CP-11 Δ((a+b)(c+d))         [copy-mul × dist × dist]",
     _seed_copy_add_copy_mul),
    ("CP-12 (1·a)(b+c)            [unit × dist, nested]",
     _seed_unit_mul_under_dist),
]
NEG_SEED_BUILDERS = [
    ("CP-8  (a+(-a))·(b+c)        [neg-cancel × dist]",
     _seed_neg_cancel_dist),
    ("CP-13 Δ(a + (-a))           [copy-add × neg-cancel]",
     _seed_neg_cancel_under_copy),
]

# Backward-compatible flat list (all seeds, original ordering).
_SEEDS = POSITIVE_SEED_BUILDERS + NEG_SEED_BUILDERS
CORE_SEEDS = POSITIVE_SEED_BUILDERS
NEG_SEEDS = NEG_SEED_BUILDERS
ALL_SEEDS = _SEEDS


def enumerate_critical_pairs(seeds=None, completion: bool = False
                            ) -> list[tuple[str, list[CriticalPairResult]]]:
    """For every seed, find all redexes, form every unordered pair of
    *distinct* redexes, and test joinability.  Returns one block per seed (a
    seed may yield several critical pairs when it has ≥3 redexes)."""
    if seeds is None:
        seeds = _SEEDS
    blocks: list[tuple[str, list[CriticalPairResult]]] = []
    for name, builder in seeds:
        seed = builder()
        redexes = find_redexes(seed, completion=completion)
        results: list[CriticalPairResult] = []
        seen: set[tuple] = set()
        for ra, rb in itertools.combinations(redexes, 2):
            key = (ra.rule, ra.nid, ra.slot, rb.rule, rb.nid, rb.slot)
            rkey = (rb.rule, rb.nid, rb.slot, ra.rule, ra.nid, ra.slot)
            if key in seen or rkey in seen:
                continue
            seen.add(key)
            res = critical_pair_joinable(seed, ra, rb, completion=completion)
            res.name = name
            results.append(res)
        blocks.append((name, results))
    return blocks


def local_confluence_check(seeds=None, completion: bool = False) -> dict:
    """Run the finite joinability test over every pair found in ``seeds``.

    Returns a dict with::

        { 'all_joinable'      : bool,
          'n_pairs'           : int,
          'n_joinable'        : int,
          'non_joinable'      : list[CriticalPairResult],
          'per_seed'          : [(name, n_pairs, all_joinable), ...] }.

    ``all_joinable`` has exactly this finite-seed scope.  Applying Newman's
    lemma to the full system would additionally require proved termination
    and an exhaustive critical-branching theorem, neither supplied here.
    """
    blocks = enumerate_critical_pairs(seeds=seeds, completion=completion)
    per_seed = []
    non_joinable: list[CriticalPairResult] = []
    n_total = 0
    n_ok = 0
    for name, results in blocks:
        k = len(results)
        ok = sum(1 for r in results if r.joinable)
        n_total += k
        n_ok += ok
        per_seed.append((name, k, ok == k and k > 0))
        for r in results:
            if not r.joinable:
                non_joinable.append(r)
    return {
        "all_joinable": (n_total == n_ok) and n_total > 0,
        "n_pairs": n_total,
        "n_joinable": n_ok,
        "non_joinable": non_joinable,
        "per_seed": per_seed,
    }


def local_confluence_check_completed(seeds=None) -> dict:
    """Local-confluence check under the *completed* rule set
    (core + :data:`COMPLETION_RULES`).  Should report all_joinable=True on
    every seed family, including the antipode frontier."""
    return local_confluence_check(seeds=seeds, completion=True)


# ---- termination stress test --------------------------------------------

def terminates_on(c: Circuit, max_steps: int = 4000,
                  completion: bool = False) -> bool:
    """Does :func:`reduce_circuit` terminate (reach a normal form) on ``c``?"""
    try:
        nf = reduce_circuit(c, max_steps=max_steps, completion=completion)
        return is_normal_form(nf, completion=completion)
    except RuntimeError:
        return False
