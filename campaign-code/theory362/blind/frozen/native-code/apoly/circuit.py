"""Arithmetic-circuit syntax (theory-1.md Stage III: §8.1, §18, §19).

The face-sum invariant of Stage I forgets factorization: ``a*(b+c)`` and
``a*b+a*c`` are the *same* polynomial but *different* circuits.  This module
introduces an explicit arithmetic-circuit DAG whose nodes are

    VAR(name)            leaf, value = the variable
    CONST(c)             leaf, value = integer c  (covers -1, 0, 1 and general)
    ADD(in_1,...,in_k)   k-ary sum
    MUL(in_1,...,in_k)   k-ary product
    NEG(in)              negation
    COPY(in)             Frobenius comonoid copy  Δ : A -> A ⊗ A
    DELETE(in)           Frobenius counit          ε : A -> 1

There is an evaluation map ``eval : Circuit -> ZZ[X]`` (a monoidal functor to
the commutative ring, §18.1).  ``COPY`` and ``DELETE`` are identities / sinks
on values, but they are *first-class structural* nodes so that the Frobenius
and distributivity rewrites of §18.4–§18.5 can be stated and applied.

Two circuits with the same evaluation (e.g. ``a*(b+c)`` and ``a*b+a*c``) are
generally non-isomorphic.  :func:`fully_expand` supplies a deterministic
normalization procedure for represented inputs, but neither this module nor
the finite critical-pair experiments prove that one rewrite component equals
an entire evaluation fiber.  Audit 2 keeps rule soundness and leaves that
completeness question to work 44.
"""

from __future__ import annotations

import itertools
from dataclasses import dataclass, field
from typing import Sequence

import sympy as sp

__all__ = [
    "Circuit",
    "Node",
    "Var",
    "Const",
    "Op",
    "remap_refs",
    "var",
    "const",
    "add",
    "mul",
    "neg",
    "copy",
    "delete",
    "from_polynomial",
    "explicit_copies",
    "eval_circuit",
    "fully_expand",
    "expand_once",
    "apply_unit_laws",
    "apply_annihilation",
    "apply_neg_cancellation",
    "frobenius_copy_add",
    "frobenius_copy_mul",
    "fuse_copies",
    "canon_key",
    "canonicalize",
    "size_report",
    "all_rewrites_sound",
    "circuit_mul",
    "circuit_add",
]


# ---- node representation -------------------------------------------------
#
# audit-1.md §4.4 / §7(2): the recurring payload/reference hazard.  The old
# ``Node`` was an untyped ``dataclass`` whose ``args`` tuple held EITHER a
# payload (a var-name string / a const int) OR a tuple of node-id references,
# distinguished only by the ``op`` string.  Every direct-assignment code path
# was a chance to conflate them — and it bit five times (work-1 §2, work-2
# §1.1, work-3 §2, work-5 §2.3, plus the work-8 carrier gradient-path
# analogue), each time under scaling pressure.
#
# The fix is structural: payload and id-references now live on DIFFERENT
# *types*.  ``Var`` and ``Const`` carry only a payload and have NO id field
# at all (accessing ``.args`` on one is an ``AttributeError``); only ``Op``
# carries id-references (``.args``).  Id-rewiring is centralized in ONE
# function (:func:`remap_refs`) that pattern-matches on ``Op`` and is a
# no-op on ``Var``/``Const`` — so there is no code path that can rewrite a
# payload as an id, because the payload is not in a field ``remap_refs``
# reads.  The conflation is now a type error, not a silent bug.


@dataclass(frozen=True)
class Var:
    """A variable leaf.  ``name`` is a payload; this node has NO id-references."""
    name: str

    @property
    def op(self) -> str:
        return "var"


@dataclass(frozen=True)
class Const:
    """An integer constant leaf.  ``value`` is a payload; NO id-references."""
    value: int

    @property
    def op(self) -> str:
        return "const"


@dataclass(frozen=True)
class Op:
    """An operation node.  ``op`` is one of {add,mul,neg,copy,delete};
    ``args`` is a tuple of input node-id references (and NOTHING else)."""
    op: str
    args: tuple[int, ...] = ()


# The circuit-node variant type.  ``Var``/``Const`` are payload-only (no
# id-references); ``Op`` is the only variant carrying id-references.  Kept as
# an alias so downstream type hints and ``isinstance(n, (Var, Const, Op))``
# checks read naturally; the old untyped ``Node(op, args)`` constructor is
# GONE — use ``Var`` / ``Const`` / ``Op`` directly.
Node = Var | Const | Op


def remap_refs(node: Node, mapping: dict[int, int]) -> Node:
    """Rewrite the id-reference ``.args`` of an ``Op`` node via ``mapping``;
    pass ``Var``/``Const`` through UNTOUCHED (they have no id-references).

    This is the SINGLE function in the circuit layer that touches node-id
    references.  Because ``Var.name`` and ``Const.value`` are not in a field
    this function reads, conflating an id with a payload is *impossible* here
    — the structural retirement of the audit-1.md §4.4 hazard.  Every former
    ``if node.op in _ID_OPS: <rewire args> else: <passthrough payload>``
    branch (``_merge``, ``_replace_node``, ``explicit_copies``,
    ``canonicalize``) is now a call to this function, with no payload branch
    left to get wrong.
    """
    if isinstance(node, Op):
        return Op(node.op, tuple(mapping.get(a, a) for a in node.args))
    return node


@dataclass
class Circuit:
    """Arithmetic circuit DAG.

    ``nodes`` maps an integer id to a :class:`Node`.  ``outputs`` is the list
    of "result wires" (node ids); evaluation combines the outputs by addition
    (so a circuit is a morphism ``A^{⊗n} -> A^{⊗m}`` followed by a sum, the
    natural decategorification of the §18.1 setup).

    Node ids are assigned in topological order (inputs before the node that
    reads them), so iterating ``nodes`` in id order is a bottom-up pass.
    """
    nodes: dict[int, Node] = field(default_factory=dict)
    outputs: list[int] = field(default_factory=list)
    _ctr: itertools.count = field(
        default_factory=lambda: itertools.count(0), repr=False, compare=False)

    def __post_init__(self) -> None:
        start = (max(self.nodes) + 1) if self.nodes else 0
        object.__setattr__(self, "_ctr", itertools.count(start))

    def add_node(self, node: Node) -> int:
        nid = next(self._ctr)
        self.nodes[nid] = node
        return nid

    def copy(self) -> "Circuit":
        c = Circuit()
        c.nodes = dict(self.nodes)
        c.outputs = list(self.outputs)
        start = (max(c.nodes) + 1) if c.nodes else 0
        object.__setattr__(c, "_ctr", itertools.count(start))
        return c

    # -- introspection -----------------------------------------------------
    def readers(self) -> dict[int, list[int]]:
        """Map each node id to the list of node ids that read it."""
        r: dict[int, list[int]] = {nid: [] for nid in self.nodes}
        for nid, node in self.nodes.items():
            if node.op in ("add", "mul"):
                for a in node.args:
                    r[a].append(nid)
            elif node.op in ("neg", "copy", "delete"):
                r[node.args[0]].append(nid)
        return r

    def reachable(self) -> set[int]:
        """Ids reachable backwards from the outputs."""
        seen: set[int] = set()
        stack = list(self.outputs)
        while stack:
            nid = stack.pop()
            if nid in seen:
                continue
            seen.add(nid)
            node = self.nodes[nid]
            if node.op in ("add", "mul"):
                stack.extend(node.args)
            elif node.op in ("neg", "copy", "delete"):
                stack.append(node.args[0])
        return seen

    def prune(self) -> "Circuit":
        keep = self.reachable()
        c = Circuit(outputs=list(self.outputs))
        for nid, node in sorted(self.nodes.items()):
            if nid in keep:
                c.nodes[nid] = node
        # nodes were assigned directly (bypassing add_node), so the counter
        # must be advanced past them — otherwise the next add_node reuses id 0
        # and silently corrupts the graph.  (Same hazard work-2 §2.1 fixed
        # for copy(); prune/replace have the same shape.)
        start = (max(c.nodes) + 1) if c.nodes else 0
        object.__setattr__(c, "_ctr", itertools.count(start))
        return c


# (Removed) ``_ID_OPS = frozenset({...})`` — the payload/reference distinction
# is now enforced by the type system: only ``Op`` has ``.args``, so there is
# no set of op-strings to maintain in lock-step with the rewiring code.


def _merge(dst: Circuit, src: Circuit) -> dict[int, int]:
    """Copy every node of ``src`` into ``dst`` with fresh ids, relabelling
    id-references via the (per-src) remap; payload leaves (``Var``/``Const``)
    are copied verbatim by :func:`remap_refs`.  Requires ``src.nodes`` to be
    iterable in topological id order (true by construction).  Returns the
    src->dst id remap."""
    remap: dict[int, int] = {}
    for nid in sorted(src.nodes):
        fresh = dst.add_node(remap_refs(src.nodes[nid], remap))
        remap[nid] = fresh
    return remap


# ---- smart constructors --------------------------------------------------

def var(name: str | sp.Symbol) -> Circuit:
    nm = name.name if isinstance(name, sp.Symbol) else str(name)
    c = Circuit()
    nid = c.add_node(Var(nm))
    c.outputs = [nid]
    return c


def const(value: int) -> Circuit:
    c = Circuit()
    nid = c.add_node(Const(int(value)))
    c.outputs = [nid]
    return c


def _combine(op: str, circs: Sequence[Circuit]) -> Circuit:
    """Merge several circuits and add one combining node reading all their
    sole outputs; the result has that node as its single output."""
    c = Circuit()
    ins = []
    for src in circs:
        remap = _merge(c, src)
        ins.append(remap[src.outputs[0]])
    head = c.add_node(Op(op, tuple(ins)))
    c.outputs = [head]
    return c


def add(*circs: Circuit) -> Circuit:
    return _combine("add", list(circs))


def mul(*circs: Circuit) -> Circuit:
    return _combine("mul", list(circs))


def neg(x: Circuit) -> Circuit:
    return _combine("neg", [x])


def copy(x: Circuit) -> Circuit:
    """COPY node Δ: A -> A ⊗ A.  On values it is the identity; structurally it
    marks a Frobenius copy.  The result has the COPY node as both outputs
    (the two wires of Δ)."""
    c = Circuit()
    remap = _merge(c, x)
    cp = c.add_node(Op("copy", (remap[x.outputs[0]],)))
    c.outputs = [cp, cp]
    return c


def delete(x: Circuit) -> Circuit:
    c = Circuit()
    remap = _merge(c, x)
    d = c.add_node(Op("delete", (remap[x.outputs[0]],)))
    c.outputs = []
    c.nodes  # delete node kept in nodes dict even though not in outputs
    return c


def circuit_add(x: Circuit, y: Circuit) -> Circuit:
    return add(x, y)


def circuit_mul(x: Circuit, y: Circuit) -> Circuit:
    return mul(x, y)


# ---- evaluation ----------------------------------------------------------

def _eval_node(c: Circuit, nid: int, cache: dict[int, sp.Expr]) -> sp.Expr:
    if nid in cache:
        return cache[nid]
    node = c.nodes[nid]
    if node.op == "var":
        v = sp.Symbol(node.name, integer=True)
    elif node.op == "const":
        v = sp.Integer(node.value)
    elif node.op == "add":
        v = sp.Integer(0)
        for a in node.args:
            v = v + _eval_node(c, a, cache)
        v = sp.expand(v)
    elif node.op == "mul":
        v = sp.Integer(1)
        for a in node.args:
            v = v * _eval_node(c, a, cache)
        v = sp.expand(v)
    elif node.op == "neg":
        v = sp.expand(-_eval_node(c, node.args[0], cache))
    elif node.op == "copy":
        v = _eval_node(c, node.args[0], cache)
    elif node.op == "delete":
        v = sp.Integer(0)
    else:
        raise ValueError(f"bad op {node.op!r}")
    cache[nid] = v
    return v


def eval_circuit(c: Circuit) -> sp.Expr:
    """The polynomial value of a circuit (sum of its output wires)."""
    cache: dict[int, sp.Expr] = {}
    total: sp.Expr = sp.Integer(0)
    for o in c.outputs:
        total = total + _eval_node(c, o, cache)
    return sp.expand(total)


# ---- explicit-copy normal form (Frobenius) ------------------------------

def explicit_copies(c: Circuit) -> Circuit:
    """Insert an explicit COPY node wherever a node is read by >1 downstream
    node, turning implicit sharing into Frobenius Δ nodes (§18.3).

    Returns a circuit whose eval equals ``eval_circuit(c)`` and in which no
    node (other than outputs) is read by more than one consumer except through
    a COPY node.
    """
    c = c.copy()
    readers = c.readers()
    for nid, rlist in list(readers.items()):
        if len(rlist) <= 1:
            continue
        for reader_id in rlist[1:]:
            cp_id = c.add_node(Op("copy", (nid,)))
            # route the local id-substitution through the centralized
            # remap_refs: only Op .args are touched; Var/Const readers never
            # occur (readers() lists only add/mul/neg/copy/delete consumers).
            c.nodes[reader_id] = remap_refs(c.nodes[reader_id], {nid: cp_id})
    return c


# ---- canonical structural key -------------------------------------------

def canon_key(c: Circuit) -> tuple:
    """Canonical structural key, robust to node-id relabelling and to
    permutation of ADD/MUL arguments.  Two circuits with equal canon_key are
    structurally isomorphic; used to test fiber connectivity via the expansion
    normal form."""
    cache: dict[int, tuple] = {}

    def key_of(nid: int) -> tuple:
        if nid in cache:
            return cache[nid]
        node = c.nodes[nid]
        if isinstance(node, Var):
            k: tuple = ("var", node.name)
        elif isinstance(node, Const):
            k = ("const", node.value)
        elif node.op in ("add", "mul"):
            child_keys = tuple(sorted(key_of(a) for a in node.args))
            k = (node.op, child_keys)
        elif node.op in ("neg", "copy", "delete"):
            k = (node.op, key_of(node.args[0]))
        else:
            k = (node.op, node.args)
        cache[nid] = k
        return k

    return tuple(sorted(key_of(o) for o in c.outputs))


def canonicalize(c: Circuit) -> Circuit:
    """Return a copy of ``c`` with ADD/MUL arguments sorted by their child
    ``canon_key`` and node ids reassigned in canonical structural
    (reachable-from-outputs, post-order) order.

    Two circuits with equal ``canon_key`` canonicalize to circuits with
    **identical** node structure (same ids, same arg order).  This makes every
    position-indexed redex tag ``(rule, nid, slot)`` refer to the same
    structural position in any ``canon_key``-equal circuit — so the rewrite
    system is well-defined on ``canon_key`` classes, and ``reduce_path`` /
    ``apply_redex`` are deterministic modulo structural isomorphism.

    This is the fix for the arg-order / numbering non-canonicity that work-5
    §2.3 / §6.A located: without it, ``dist@mul[slot=0]`` could distribute
    over a *different* ADD in two isomorphic circuits (the construction-order
    args of ADD/MUL are arbitrary, while ``canon_key`` sorts them), breaking
    ``∂₁ ∘ ∂₂ = 0`` on the Squier complex of CP-3b.  Canonicalizing the arg
    order — and the node numbering along with it — removes that ambiguity:
    slot 0 is always the canonically-first ADD.

    Sound: reordering the (commutative) ADD/MUL args and relabelling node ids
    preserves both ``eval_circuit`` and ``canon_key``.  Unreachable nodes
    (none in normal use; ``prune`` already removes them) are dropped.
    """
    kcache: dict[int, tuple] = {}

    def key(nid: int) -> tuple:
        if nid in kcache:
            return kcache[nid]
        node = c.nodes[nid]
        if isinstance(node, Var):
            k = ("var", (node.name,))
        elif isinstance(node, Const):
            k = ("const", (node.value,))
        elif node.op in ("add", "mul"):
            k = (node.op, tuple(sorted(key(a) for a in node.args)))
        else:  # neg / copy / delete
            k = (node.op, key(node.args[0]))
        kcache[nid] = k
        return k

    out = Circuit()
    remap: dict[int, int] = {}

    def build(nid: int) -> int:
        if nid in remap:
            return remap[nid]
        node = c.nodes[nid]
        if isinstance(node, Var):
            fresh = out.add_node(Var(node.name))
            remap[nid] = fresh
            return fresh
        if isinstance(node, Const):
            fresh = out.add_node(Const(node.value))
            remap[nid] = fresh
            return fresh
        # Op: sort children by their canonical key so slot indices become
        # structural (independent of construction order).  Stable sort keeps
        # identical-key children in input order, but identical-key subtrees
        # canonicalize identically (induction on key), so the resulting node
        # dict is a function of canon_key alone.
        if node.op in ("add", "mul"):
            children = sorted(node.args, key=key)
            new_args = tuple(build(ch) for ch in children)
        else:  # neg / copy / delete
            new_args = (build(node.args[0]),)
        fresh = out.add_node(Op(node.op, new_args))
        remap[nid] = fresh
        return fresh

    for o in c.outputs:
        build(o)
    out.outputs = [remap[o] for o in c.outputs]
    return out


# ---- size metrics --------------------------------------------------------

def size_report(c: Circuit) -> dict[str, int]:
    counts: dict[str, int] = {}
    depth_cache: dict[int, int] = {}

    def depth(nid: int) -> int:
        if nid in depth_cache:
            return depth_cache[nid]
        node = c.nodes[nid]
        if node.op in ("var", "const"):
            d = 0
        elif node.op in ("add", "mul"):
            d = 1 + (max(depth(a) for a in node.args) if node.args else 0)
        else:
            d = 1 + depth(node.args[0])
        depth_cache[nid] = d
        return d

    reach = c.reachable()
    for nid in reach:
        op = c.nodes[nid].op
        counts[op] = counts.get(op, 0) + 1
    out_depth = max((depth(o) for o in c.outputs), default=0)
    n_mul = counts.get("mul", 0)
    n_add = counts.get("add", 0)
    n_copy = counts.get("copy", 0)
    return {
        "n_var": counts.get("var", 0),
        "n_const": counts.get("const", 0),
        "n_add": n_add,
        "n_mul": n_mul,
        "n_neg": counts.get("neg", 0),
        "n_copy": n_copy,
        "n_delete": counts.get("delete", 0),
        "size": n_add + n_mul + n_copy,
        "mult_complexity": n_mul,
        "depth": out_depth,
    }


# ---- canonical expanded circuit from a polynomial -----------------------

def from_polynomial(p: sp.Expr) -> Circuit:
    """Canonical *expanded* circuit for ``p`` (the Stage-III normal form).

    Each monomial term ``c·X^α`` is built as ``MUL(CONST(sign), X_1, …, X_d)``
    repeated ``|c|`` times (unit-coefficient atoms, matching the Stage-I
    active-face expansion), then a single ADD sums all atoms.  This is the
    circuit analogue of the monomial-pyramid realization (§3.2) and the
    canonical target of :func:`fully_expand`."""
    p = sp.expand(p)
    if p == 0:
        return const(0)
    atoms: list[Circuit] = []
    syms = sorted(p.free_symbols, key=lambda s: s.name)
    if not syms:
        c = int(p)
        sign = 1 if c > 0 else -1
        for _ in range(abs(c)):
            atoms.append(const(sign))
    else:
        poly = sp.Poly(p, *syms)
        for monom, coeff in zip(poly.monoms(), poly.coeffs()):
            cc = int(coeff)
            sign = 1 if cc > 0 else -1
            var_factors: list[Circuit] = []
            for g, e in zip(poly.gens, monom):
                if e:
                    var_factors.extend([var(g.name)] * e)
            for _ in range(abs(cc)):
                if var_factors:
                    atoms.append(mul(const(sign), *var_factors))
                else:
                    atoms.append(const(sign))
    if not atoms:
        return const(0)
    return add(*atoms)


# ---- sound rewrites (each preserves eval) -------------------------------

def _replace_node(c: Circuit, nid: int, with_id: int) -> Circuit:
    """Rewire: every reference to ``nid`` becomes ``with_id``; drop ``nid``.

    Only the id-reference ``.args`` of ``Op`` nodes are rewired, via the
    centralized :func:`remap_refs`; ``Var``/``Const`` payloads are structurally
    never touched (they have no ``.args``).  This retires the audit-1.md §4.4
    conflation that bit when ``nid == 1`` silently rewrote a ``const(1)``
    payload value into an id — that code path no longer exists, because a
    payload value lives in ``Const.value``, a field ``remap_refs`` does not
    read."""
    mapping = {nid: with_id}
    out = Circuit(outputs=list(c.outputs))
    for k, node in c.nodes.items():
        if k == nid:
            continue
        out.nodes[k] = remap_refs(node, mapping)
    out.outputs = [with_id if o == nid else o for o in out.outputs]
    # advance the counter past directly-assigned nodes (see prune()).
    start = (max(out.nodes) + 1) if out.nodes else 0
    object.__setattr__(out, "_ctr", itertools.count(start))
    return out


def expand_once(c: Circuit) -> Circuit | None:
    """Apply ONE distributivity expansion (§8 / §18.4 eq. 30, LHS->RHS).

    Finds the first ``MUL`` node one of whose arguments is an ``ADD`` and
    distributes:  MUL(rest, ADD(t_1,...,t_r))  ->  ADD( MUL(rest,t_1), ... ).

    Returns the rewritten circuit, or None if no expansion applies.
    Sound: preserves eval."""
    c = c.copy()
    for nid in sorted(c.nodes):
        node = c.nodes[nid]
        if node.op != "mul":
            continue
        for i, a in enumerate(node.args):
            if c.nodes[a].op == "add":
                inner = c.nodes[a]
                rest = tuple(x for j, x in enumerate(node.args) if j != i)
                new_muls = []
                for t in inner.args:
                    mid = c.add_node(Op("mul", rest + (t,)))
                    new_muls.append(mid)
                add_id = c.add_node(Op("add", tuple(new_muls)))
                return _replace_node(c, nid, add_id)
    return None


def fully_expand(c: Circuit) -> Circuit:
    """Canonical expanded *presentation* of ``eval_circuit(c)``.

    This function evaluates ``c`` and reconstructs a circuit via
    :func:`from_polynomial`; it does not return or certify a sequence of the
    declared rewrite rules from ``c`` to that presentation.  Equal evaluations
    therefore receive the same output, but no rewrite-fiber connectivity or
    confluence conclusion follows from this semantic normalizer alone.
    """
    return from_polynomial(eval_circuit(c))


def apply_unit_laws(c: Circuit) -> Circuit:
    """Remove MUL-by-1 factors and ADD-of-0 terms (§18.5 eq. 33 unit law).
    Sound: preserves eval."""
    c = c.copy()
    changed = True
    while changed:
        changed = False
        for nid in sorted(c.nodes):
            node = c.nodes[nid]
            if nid not in c.nodes:
                continue
            if node.op == "mul":
                new_args = [a for a in node.args
                            if not (isinstance(c.nodes[a], Const)
                                    and c.nodes[a].value == 1)]
                if len(new_args) != len(node.args):
                    if not new_args:
                        c.nodes[nid] = Const(1)
                    elif len(new_args) == 1:
                        c = _replace_node(c, nid, new_args[0])
                    else:
                        c.nodes[nid] = Op("mul", tuple(new_args))
                    changed = True
                    break
            elif node.op == "add":
                new_args = [a for a in node.args
                            if not (isinstance(c.nodes[a], Const)
                                    and c.nodes[a].value == 0)]
                if len(new_args) != len(node.args):
                    if not new_args:
                        c.nodes[nid] = Const(0)
                    elif len(new_args) == 1:
                        c = _replace_node(c, nid, new_args[0])
                    else:
                        c.nodes[nid] = Op("add", tuple(new_args))
                    changed = True
                    break
    return c.prune()


def apply_annihilation(c: Circuit) -> Circuit:
    """MUL by 0 -> 0 (§18.5 eq. 32 multiplicative annihilation). Sound."""
    c = c.copy()
    changed = True
    while changed:
        changed = False
        for nid in sorted(c.nodes):
            if nid not in c.nodes:
                continue
            node = c.nodes[nid]
            if node.op == "mul" and any(
                    isinstance(c.nodes[a], Const) and c.nodes[a].value == 0
                    for a in node.args):
                c.nodes[nid] = Const(0)
                changed = True
                break
    return c.prune()


def apply_neg_cancellation(c: Circuit) -> Circuit:
    """ADD(x, NEG(x)) -> 0 (§18.5 eq. 31 antipode / inverse law). Sound."""
    c = c.copy()
    changed = True
    while changed:
        changed = False
        for nid in sorted(c.nodes):
            if nid not in c.nodes:
                continue
            node = c.nodes[nid]
            if node.op == "add" and len(node.args) == 2:
                a1, a2 = node.args
                n1, n2 = c.nodes[a1], c.nodes[a2]
                pair = ((n1.op == "neg" and n1.args[0] == a2) or
                        (n2.op == "neg" and n2.args[0] == a1))
                if pair:
                    c.nodes[nid] = Const(0)
                    changed = True
                    break
    return c.prune()


def frobenius_copy_add(c: Circuit) -> Circuit:
    """Δ(a+b) -> Δ(a)+Δ(b): a COPY of an ADD becomes an ADD of COPYs (the
    Frobenius copy is additive).  Sound because eval(COPY(x)) = eval(x)."""
    c = c.copy()
    for nid in sorted(c.nodes):
        if nid not in c.nodes:
            continue
        node = c.nodes[nid]
        if node.op == "copy":
            inner = c.nodes[node.args[0]]
            if inner.op == "add":
                new_copies = []
                for t in inner.args:
                    cid = c.add_node(Op("copy", (t,)))
                    new_copies.append(cid)
                add_id = c.add_node(Op("add", tuple(new_copies)))
                return _replace_node(c, nid, add_id).prune()
    return c


def frobenius_copy_mul(c: Circuit) -> Circuit:
    """COPY(ab) -> COPY(a)·COPY(b): copy of a product is product of copies.
    Sound."""
    c = c.copy()
    for nid in sorted(c.nodes):
        if nid not in c.nodes:
            continue
        node = c.nodes[nid]
        if node.op == "copy":
            inner = c.nodes[node.args[0]]
            if inner.op == "mul":
                new_copies = []
                for t in inner.args:
                    cid = c.add_node(Op("copy", (t,)))
                    new_copies.append(cid)
                mul_id = c.add_node(Op("mul", tuple(new_copies)))
                return _replace_node(c, nid, mul_id).prune()
    return c


def fuse_copies(c: Circuit) -> Circuit:
    """Coassociativity: COPY(COPY(x)) -> COPY(x).  Sound."""
    c = c.copy()
    for nid in sorted(c.nodes):
        if nid not in c.nodes:
            continue
        node = c.nodes[nid]
        if node.op == "copy":
            inner = c.nodes[node.args[0]]
            if inner.op == "copy":
                c.nodes[nid] = Op("copy", (inner.args[0],))
                return c
    return c


# ---- soundness check (every rewrite preserves eval) ---------------------

def all_rewrites_sound() -> bool:
    """Randomized/structural check that each rewrite preserves ``eval_circuit``."""
    import random
    rng = random.Random(123)
    a, b, c = var("a"), var("b"), var("c")
    circuits = [
        mul(a, add(b, c)),               # a*(b+c)
        add(mul(a, b), mul(a, c)),       # a*b+a*c
        mul(add(a, b), add(b, c)),       # (a+b)*(b+c)
        mul(a, b, c),                    # a*b*c
        add(a, neg(a), b),               # a - a + b
        mul(const(1), a, const(1)),      # 1*a*1
        mul(const(0), a, b),             # 0*a*b
    ]
    rewriters = [
        expand_once, apply_unit_laws, apply_annihilation, apply_neg_cancellation,
        frobenius_copy_add, frobenius_copy_mul, fuse_copies,
    ]
    for circ in circuits:
        base_val = eval_circuit(circ)
        for rw in rewriters:
            new = rw(circ)
            if new is None:
                continue
            if sp.expand(eval_circuit(new) - base_val) != 0:
                return False
    return True
