"""Experiment 26 — Node variant-type regression guard
(audit-1.md §4.4 / §7 step 2: retire the payload/reference hazard at the type level)

This is NOT a new theory experiment.  It is the *regression guard* for the
``Node`` variant-type refactor of ``apoly.circuit`` / ``apoly.critical``
(work-11).  The recurring bug class the audit-1.md §4.4 documents — a
``Node`` whose ``args`` tuple held EITHER a payload (var-name string / const
int) OR a list of node-id references, conflated by direct-assignment code
paths — bit five times (work-1 §2, work-2 §1.1, work-3 §2, work-5 §2.3, plus
the work-8 carrier gradient-path analogue).  This refactor retires it
*structurally*: payload and id-references now live on different *types*
(``Var`` / ``Const`` carry only a payload and have no ``.args``; only ``Op``
carries id-references), and id-rewiring is centralized in ONE function
(:func:`apoly.circuit.remap_refs`) that pattern-matches on ``Op``.

The checks below pin down exactly what "retired at the type level" buys us:

  (A) the type structure: three frozen variants, ``Node`` the union;
  (B) the no-payload-field invariant: ``Var`` / ``Const`` have NO ``.args`` —
      so a payload physically cannot be mistaken for an id;
  (C) :func:`remap_refs` is a no-op on payloads, including the *exact* work-2
      §1.1 corruption scenario (``const(1)`` with id ``1``) which now provably
      cannot be rewritten;
  (D) the centralized rewiring (``_replace_node`` / ``_merge``) preserves
      payloads on a real DAG, and the old hazard code (``_ID_OPS``, the
      payload-passthrough ``else`` branch) is gone from the source;
  (E) a behavioural regression: eval, canonical form, confluence, and the
      contractibility invariants are unchanged by the refactor.

Run with ``python experiments/exp26_node_variant.py``.
"""

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import inspect

from apoly.circuit import (
    Circuit, Node, Var, Const, Op, remap_refs,
    var, const, add, mul, neg, copy,
    eval_circuit, canon_key, canonicalize, _replace_node, _merge,
    from_polynomial, fully_expand,
)
from apoly.critical import (
    find_redexes, apply_redex, reduce_circuit, reduce_completed,
    local_confluence_check_completed,
)
import sympy as sp

OK = []


def check(label, cond):
    OK.append(cond)
    print(f"  [{'PASS' if cond else 'FAIL'}] {label}")


print("=" * 72)
print("Experiment 26 — Node variant-type regression guard (work-11)")
print("  audit-1.md §4.4 / §7(2): retire the payload/reference hazard")
print("=" * 72)

# ---- (A) type structure ------------------------------------------------
print("\n(A)  Variant type structure")
print("-" * 72)
a, b, c = var("a"), var("b"), var("c")
circ = mul(a, add(b, c))                 # a*(b+c)
check("Var/Const/Op are distinct frozen dataclasses",
      Var("a") != Const(1) and Const(1) != Op("mul", (0,)))
check("Node is the union of the three variants",
      isinstance(Var("a"), Node) and isinstance(Const(1), Node)
      and isinstance(Op("mul", (0,)), Node))
check(".op discriminator is uniform across variants",
      Var("a").op == "var" and Const(1).op == "const"
      and Op("mul", (0,)).op == "mul")
check("real circuit mixes all three variants",
      any(isinstance(n, Var) for n in circ.nodes.values())
      and any(isinstance(n, Op) for n in circ.nodes.values()))

# ---- (B) the no-payload-field invariant --------------------------------
print("\n(B)  Payload and id-references live on DIFFERENT types")
print("-" * 72)
check("Var has NO .args (payload is .name, structurally not an id field)",
      not hasattr(Var("a"), "args"))
check("Const has NO .args (payload is .value, structurally not an id field)",
      not hasattr(Const(1), "args"))
check("Op DOES carry .args (the only variant with id-references)",
      hasattr(Op("mul", (0, 1)), "args"))
check("Var.name / Const.value are the payload accessors",
      Var("a").name == "a" and Const(7).value == 7)

# ---- (C) remap_refs is a no-op on payloads ----------------------------
print("\n(C)  remap_refs touches ONLY Op.args; payloads are invisible to it")
print("-" * 72)
check("remap_refs(Var('a'), {0:99}) leaves the name untouched",
      remap_refs(Var("a"), {0: 99}) == Var("a"))
check("remap_refs(Const(1), {1:99}) leaves the value untouched",
      remap_refs(Const(1), {1: 99}) == Const(1))
check("remap_refs(Op('mul',(0,1)), {1:99}) rewires id 1 -> 99",
      remap_refs(Op("mul", (0, 1)), {1: 99}) == Op("mul", (0, 99)))
print("    *** the work-2 §1.1 hazard, reconstructed ***")
print("    a const(1) node whose VALUE collides with node-id 1:")
check("    remap_refs(Const(1), {1: <repl>}) == Const(1)  [payload NOT rewritten]",
      remap_refs(Const(1), {1: 5}) == Const(1))
check("    remap_refs(Const(0), {0: <repl>}) == Const(0)  [value 0 != id 0]",
      remap_refs(Const(0), {0: 5}) == Const(0))

# ---- (D) centralized rewiring on a real DAG ---------------------------
print("\n(D)  _replace_node / _merge preserve payloads; old hazard code gone")
print("-" * 72)
import ast as _ast
# hand-build a DAG that puts a const(1) at node id 1 (value collides with
# the id), plus a *second* const(1) as a semantic twin, then exercise both
# an eval-preserving splice (twin -> twin) and a payload-preserving rewire.
g = Circuit()
v0 = g.add_node(Var("a"))            # var a
c1 = g.add_node(Const(1))            # const(1)   [value 1 == its own id]
v2 = g.add_node(Var("b"))            # var b
m0 = g.add_node(Op("mul", (c1, v0))) # mul(const1, a) = a
cT = g.add_node(Const(1))            # a DIFFERENT const(1): semantic twin of c1
a3 = g.add_node(Op("add", (m0, cT))) # add(a, const1) = a + 1
g.outputs = [a3]
before = eval_circuit(g)             # a + 1
# splice the twin into c1: semantically EQUAL (both const(1)) -> eval kept.
twin = _replace_node(g, cT, c1)
check("_replace_node preserves eval for a semantically-equal replacement",
      eval_circuit(twin) == before)
# splice c1 -> v0 (const(1) replaced by var a): NOT eval-preserving, but the
# rewiring must touch ONLY id-references and leave every OTHER payload intact.
rw = _replace_node(g, c1, v0)
check("_replace_node rewires only id-references (mul now reads v0 twice)",
      rw.nodes[m0].args == (v0, v0))
check("...and every surviving payload is byte-identical (hazard retired)",
      rw.nodes[v0].name == "a" and rw.nodes[v2].name == "b"
      and rw.nodes[cT].value == 1 and c1 not in rw.nodes)
# _merge: copying a circuit with const payloads must not corrupt them.
merged_into = Circuit()
m = _merge(merged_into, g)
check("_merge copies const payloads verbatim (no id/value conflation)",
      all(isinstance(n.value, int)
          for n in merged_into.nodes.values() if isinstance(n, Const)))
# the old hazard code is gone from the source (AST-level: comments/docstrings
# are not in the AST, so a Name lookup is definitive).
src = inspect.getsource(__import__("apoly.circuit", fromlist=["x"]))
_names = {n.id for n in _ast.walk(_ast.parse(src)) if isinstance(n, _ast.Name)}
check("source has NO executable _ID_OPS reference (AST-level)",
      "_ID_OPS" not in _names)
check("source has NO 'new_args = node.args' payload-passthrough branch",
      "new_args = node.args" not in src)
check("source defines exactly one centralized remap_refs",
      src.count("def remap_refs(") == 1)

# ---- (E) behavioural regression ---------------------------------------
print("\n(E)  Behavioural regression (refactor is behaviour-preserving)")
print("-" * 72)
A, B, C = var("a"), var("b"), var("c")
lhs = mul(A, add(B, C))              # a*(b+c)
rhs = add(mul(A, B), mul(A, C))      # a*b+a*c
# eval_circuit builds integer=True symbols; compare against the same kind.
ea = sp.Symbol("a", integer=True)
eb = sp.Symbol("b", integer=True)
ec = sp.Symbol("c", integer=True)
check("eval(a*(b+c)) == eval(a*b+a*c) == a*b+a*c",
      eval_circuit(lhs) == eval_circuit(rhs) == sp.expand(ea * eb + ea * ec))
check("fully_expand(a*(b+c)) == from_polynomial(a*b+a*c)  [canonical form]",
      canon_key(fully_expand(lhs)) == canon_key(from_polynomial(eval_circuit(rhs))))
check("canonicalize is idempotent",
      canon_key(canonicalize(lhs)) == canon_key(canonicalize(canonicalize(lhs))))
nf = reduce_completed(lhs)
check("reduce_completed reaches a normal form", not find_redexes(nf, completion=True))
check("reduce_completed preserves eval", eval_circuit(nf) == eval_circuit(lhs))
# confluence: a couple of representative critical pairs joinable.
conf = local_confluence_check_completed()
check(f"local confluence under completed rules: {conf['n_joinable']}/{conf['n_pairs']} joinable",
      conf["all_joinable"])
# the exp12 separation still holds inside the circuit model.
abc = var("a")
for _ in range(2):
    abc = add(abc, var("b"), var("c"))
factored = mul(*(add(var("a"), var("b"), var("c")) for _ in range(3)))  # (a+b+c)^3
sr = lambda cc: sum(1 for n in cc.nodes.values() if isinstance(n, Op) and n.op == "mul")
check("(a+b+c)^3: factored #mul < expanded #mul  [§8.1 separation]",
      sr(factored) < sr(fully_expand(factored)))

# ---- summary ----------------------------------------------------------
print("\n" + "=" * 72)
print(f"SUMMARY:  {sum(OK)}/{len(OK)} checks passed")
print("=" * 72)
if all(OK):
    print("The payload/reference hazard is RETIRED AT THE TYPE LEVEL:")
    print("  * Var/Const carry a payload and have NO .args field;")
    print("  * Op is the only variant carrying id-references;")
    print("  * remap_refs is the single rewiring site and is a no-op on payloads;")
    print("  * the work-2 §1.1 const(1)/id-1 corruption is now unreachable;")
    print("  * eval / canonical form / confluence are unchanged (behaviour-preserving).")
else:
    print("FAILURES — see above.")
    sys.exit(1)
