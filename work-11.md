# Work log — retiring the payload/reference hazard at the type level:
# the `Node` variant-type refactor and the unblocking of Stage V
# (audit-1.md §4.4 / §7 step 2)

> **Audit-2 correction (work 39).**  The Node variant refactor and its
> payload/reference regressions remain valid.  The repeated confluence, FDT,
> Anick, contractibility, universal-fiber, and monodromy claims below were
> inherited from works 3--6 and are retracted: the critical-pair list was not
> mechanically exhaustive, finite-field homology does not determine `pi1`,
> and the redex-subset tower is an ambient simplex presentation.  All such
> totals below are historical regression labels, not theorem evidence.

This log takes the step the retrospective audit ranks as **the hygiene
prerequisite for the largest remaining research frontier**, and which every
rewrite-system work log since work-3 has named, deferred, and re-flagged:
retire the recurring `Node` payload/reference conflation *structurally*, so
the next rewrite-system stage (audit step 5, Stage V — the braided refinement
of §17 / §25.7 / §25.8) does not inherit the bug class that has already bit
five times.

The audit's §4.4 documents the hazard precisely:

> `Node` is an untyped `dataclass` whose `args` tuple holds **either** a
> payload (a var-name string / a const int) **or** a list of node-id
> references, and nothing in the type system enforces which.  Every
> direct-assignment code path is a chance to conflate them.

It has bitten at `circuit._merge` (w1), `circuit._replace_node` (w2),
`circuit.prune`/`_replace_node` (w3), `critical.find_redexes` (w5), and — in
the same shape but a different module — the work-8 carrier gradient-path bug.
The audit's §7(2) prescribes the fix verbatim:

> Make `Node` a proper variant type (`Var(name) | Const(int) | Op(op,
> list[id])`) with one central `rewire(c, mapping)` that only touches `Op`
> nodes.  …  A single refactor … would retire the whole hazard class.  This
> is low-research, high-leverage hygiene that should precede any further
> rewrite-system work.

This log takes that step.  The headline:

> **Theorem (hazard retired at the type level, checked).**  `Node` is now a
> genuine variant type: `Var(name)` and `Const(value)` carry **only** a
> payload and have **no** `args` field at all; only `Op(op, args)` carries
> id-references.  Id-rewiring is centralized in ONE function,
> `apoly.circuit.remap_refs`, which pattern-matches on `Op` and is a
> *no-op* on `Var`/`Const`.
>
> * **The conflation is now a `TypeError`, not a silent bug.**  Because the
>   payload lives in `Var.name` / `Const.value` — fields `remap_refs` does not
>   read — there is no code path that can rewrite a payload as an id.  The
>   work-2 §1.1 corruption (`const(1)` at node id `1` silently rewritten when
>   id `1` was spliced) is **reconstructed as a regression test and shown
>   unreachable**: `remap_refs(Const(1), {1: 5}) == Const(1)`.
>
> * **The old hazard code is gone.**  The `_ID_OPS = frozenset({...})` set
>   and every `if node.op in _ID_OPS: <rewire> else: <passthrough payload>`
>   branch (the two places the bug class lived, in `_merge` and
>   `_replace_node`) are removed.  An AST-level check confirms no executable
>   `_ID_OPS` reference remains; a `remap_refs` is the single rewiring site,
>   called from exactly three places (`_merge`, `explicit_copies`,
>   `_replace_node`).
>
> * **The refactor is behaviour-preserving.**  All 25 prior experiments
>   reproduce byte-for-byte (modulo run-to-run timing) — the only substantive
>   line that changes is the `repr` of a circuit's node dict in exp24, which
>   now correctly prints `Const(value=1)` / `Var(name='a')` / `Op(op='mul',
>   args=...)` instead of the old untyped `Node(op='const', args=(1,))`.  The
>   graph structure (node ids, arg tuples, ops) is identical.
>
> * **A new regression guard (exp26, 27/27 checks)** pins down the retirement:
>   the variant structure, the no-payload-field invariant, the `remap_refs`
>   safety on the reconstructed hazard, the centralized-rewiring payload
>   preservation, and a behavioural regression (eval, canonical form,
>   confluence 41/41, the §8.1 size separation).

This **retires audit-1.md §4.4** (the payload/reference hazard, four
documented instances + the carrier analogue) and clears the explicit
prerequisite the audit places in front of its §7(5) — Stage V, the braided
refinement.  It is the audit's step (2), the last of the seven "sized to one
work log" recommendations to remain undone (steps 1, 3, 4, 6 were taken in
work-7/9/10/8; step 5 depends on this one; step 7 is independent).

Everything below was produced with **Environment A** (conda `apoly`: Python +
SymPy + Sage).  Three files edited (`apoly/circuit.py`, `apoly/critical.py`,
`apoly/__init__.py`), one experiment updated (`exp13_circuit.py`, the sole
experiment that constructed `Node` directly), one new experiment
(`exp26_node_variant.py`, 198 lines, the regression guard), and the
`apoly/__init__.py` re-export extended.  **No Environment B (Julia/Catlab)
and no Lean changes were needed or made** — the work is a type-level
refactor of the Python circuit layer; the only algebraic identity it rests
on (eval = the polynomial value, §18.1) is unchanged and already certified
in `Certs.lean`.  Captured output: `results/run_all_work11.txt` (26
experiments, 0 errors, 1545 lines).

---

## 0. Goal and scope

| audit-1.md / theory ref. | object | implemented as |
|---|---|---|
| §4.4 | the payload/reference hazard (5 instances) | retired structurally (see §2) |
| §7(2) | `Node` variant type `Var \| Const \| Op` | `Var`, `Const`, `Op` dataclasses + `Node` union alias |
| §7(2) | one central `rewire(c, mapping)` touching only `Op` | `apoly.circuit.remap_refs` |
| §4.4 | the `_ID_OPS` op-string set | **removed** (the distinction is now in the type system) |
| §4.4 | the `else: <passthrough payload>` rewiring branches | **removed** from `_merge`, `_replace_node` |
| (regression) | hazard retirement guard | `experiments/exp26_node_variant.py` (27 checks) |

The library imports as `import apoly`; the new API is re-exported from
`apoly/__init__.py` (`Var`, `Const`, `Op`, `remap_refs` alongside the kept
`Node` alias).

---

## 1. The opportunity (audit-1.md §4.4 / §7(2), re-verified)

Before writing code I re-verified that the hazard is real, current, and
exactly as the audit describes.  The pre-refactor `Node` was

```python
@dataclass(frozen=True)
class Node:
    op: str            # 'var','const','add','mul','neg','copy','delete'
    args: tuple = ()   # ('name',) for var, (int,) for const, (id,id,..) for ops
```

and the rewiring code carried an op-string set to keep in lock-step with the
two cases:

```python
_ID_OPS = frozenset({"add", "mul", "neg", "copy", "delete"})

# in _merge / _replace_node:
if node.op in _ID_OPS:
    new_args = tuple(<rewire each id>)      # id-references
else:
    new_args = node.args                     # payload (var name / const value)
```

The bug surface is the `else` branch: it treats `node.args` as a payload to
pass through, and it is correct *only* because the discriminator (`op`)
happens to exclude the payload-carrying nodes.  The instant a direct
assignment bypasses the discriminator — or the `_ID_OPS` set drifts out of
sync with the real op set — a payload is rewritten as if it were an id.
That is precisely what happened in work-2 §1.1 (`_replace_node` rewrote
`const(1)` when `nid == 1`) and work-3 §2 (`prune` let `_ctr` reuse id `0`,
so the *next* `add_node` collided with a leaf).

I confirmed the surface is exactly the two `_ID_OPS`-guarded branches (in
`_merge` and `_replace_node`) plus the `canonicalize` payload passthrough
(`new_args = node.args` for var/const), and that **no experiment constructs
`Node` directly except `exp13`** (6 sites, all building test circuits by
hand).  So the blast radius is contained to `apoly/circuit.py` (90 `.op`/
`.args` reads, 23 `Node(...)` constructions), `apoly/critical.py` (76 reads,
16 constructions), `apoly/squier.py` (6 *guarded* reads, 0 constructions),
and the one experiment.  The other 24 experiments use the public
`var`/`const`/`add`/`mul`/… API and never touch `node.op`/`node.args`, so
they are immune by construction.

That containment is what makes this "sized to one work log" rather than a
multi-week migration: the hazard lives in two functions, the consumers are
behind an API, and the fix is a local type change.

---

## 2. Process narrative

I took the audit's prescription (`Var(name) | Const(int) | Op(op, list[id])`
+ one central rewire) and reduced it to the smallest change that makes the
conflation structurally impossible.

1. **The variant types.**  Three frozen dataclasses replace the one untyped
   `Node`:

   ```python
   @dataclass(frozen=True)
   class Var:
       name: str
       @property
       def op(self) -> str: return "var"

   @dataclass(frozen=True)
   class Const:
       value: int
       @property
       def op(self) -> str: return "const"

   @dataclass(frozen=True)
   class Op:
       op: str                       # add/mul/neg/copy/delete
       args: tuple[int, ...] = ()    # node-id references ONLY

   Node = Var | Const | Op           # the circuit-node variant type
   ```

   The key property: `Var` and `Const` have **no** `args` attribute —
   `hasattr(Var("a"), "args")` is `False`.  The payload physically cannot be
   confused with an id because it is not in a field called `args`.  (A `.op`
   property is kept on all three so the dozens of `node.op == "mul"`
   discriminators need no change; it is a read-only tag.)

2. **The single rewiring primitive.**

   ```python
   def remap_refs(node: Node, mapping: dict[int, int]) -> Node:
       if isinstance(node, Op):
           return Op(node.op, tuple(mapping.get(a, a) for a in node.args))
       return node          # Var / Const: no id-references, ever
   ```

   This is the audit's "one central `rewire(c, mapping)` that only touches
   `Op` nodes".  Because `Var.name` / `Const.value` are not fields this
   function reads, there is no branch in which a payload can be rewritten.
   The `else: <passthrough payload>` branch — the entire bug surface — does
   not exist.

3. **Routing the three callers through it.**  `_merge` (copy a sub-circuit
   with fresh ids), `_replace_node` (splice one id to another), and
   `explicit_copies` (insert a COPY on a shared wire) each previously had
   their own `if node.op in _ID_OPS: …` block.  All three now call
   `remap_refs`:

   ```python
   # _merge:
   fresh = dst.add_node(remap_refs(src.nodes[nid], remap))
   # _replace_node:
   out.nodes[k] = remap_refs(node, {nid: with_id})
   # explicit_copies (per reader):
   c.nodes[reader_id] = remap_refs(c.nodes[reader_id], {nid: cp_id})
   ```

   `_ID_OPS` is deleted.  `canonicalize`'s payload passthrough becomes an
   explicit `isinstance(node, Var)` / `isinstance(node, Const)` rebuild
   (`Var(node.name)`, `Const(node.value)`) — the payload is copied by name,
   never by a generic `node.args`.

4. **Updating the consumers, mechanically.**  Every `Node("var", (nm,))`
   becomes `Var(nm)`; every `Node("const", (v,))` becomes `Const(v)`; every
   `Node(opstr, ids)` becomes `Op(opstr, ids)`.  Every payload read
   `node.args[0]` on a var/const becomes `node.name` / `node.value`.  The
   id-reference reads `node.args` on `add`/`mul`/`neg`/`copy`/`delete` are
   *unchanged* — they are guarded by `node.op in (...)` checks that already
   exclude var/const, so they remain correct and read no payload.  This is
   the whole of `circuit.py` (90 read sites) and `critical.py` (76 read
   sites); `squier.py` needed **no changes** (its six `node.args` reads are
   all inside `node.op in ("add","mul")` / `("neg","copy","delete")` guards).

5. **The one experiment.**  `exp13` built six test circuits with the
   untyped constructor (`shared.add_node(Node("var", ("a",)))`, …).  These
   are updated to the typed form (`Var("a")`, `Op("mul", (a_id, b_id))`, …)
   — and this is the *only* place a caller outside `apoly/` touched the
   representation, so it is the only experiment that changes.

6. **The regression guard.**  Rather than rely on the 25 existing
   experiments to *happen* to exercise the rewiring, I wrote `exp26` to
   *target* the hazard: it reconstructs the exact work-2 §1.1 scenario
   (`Const(1)` whose value collides with node id `1`) and asserts
   `remap_refs(Const(1), {1: 5}) == Const(1)` — the corruption is now
   unreachable.  It also checks (at the AST level) that `_ID_OPS` is gone
   from executable code, that `remap_refs` is the single rewiring site, and
   that `_replace_node` rewires *only* id-references while leaving every
   surviving payload byte-identical.

None of this touched the rewrite-system *logic* — the rule set, the redex
matcher, the reducer, the Squier complex, the homology are line-for-line
unchanged.  The contribution is purely that the representation can no longer
express the bug.

---

## 3. Verified results, section by section (exp26 + full regression)

### 3.1 The variant structure and the no-payload-field invariant

```
(A)  Variant type structure                          4/4 PASS
(B)  Payload and id-references on DIFFERENT types    4/4 PASS
```

`Var("a").op == "var"`, `Const(1).op == "const"`, `Op("mul",(0,)).op == "mul"`
(the `.op` discriminator is uniform, so existing dispatch is unaffected); and
`hasattr(Var("a"), "args")` and `hasattr(Const(1), "args")` are both `False`
— the structural guarantee that a payload is not an id.

### 3.2 `remap_refs` is a no-op on payloads — the hazard, reconstructed

```
(C)  remap_refs touches ONLY Op.args                6/6 PASS
    *** the work-2 §1.1 hazard, reconstructed ***
    a const(1) node whose VALUE collides with node-id 1:
  [PASS]  remap_refs(Const(1), {1: <repl>}) == Const(1)   [payload NOT rewritten]
  [PASS]  remap_refs(Const(0), {0: <repl>}) == Const(0)   [value 0 != id 0]
```

This is the audit's §4.4 hazard made concrete and shown dead.  Under the old
representation, `_replace_node(c, 1, with_id)` would walk every node and,
for the `const(1)` whose `args == (1,)`, hit the `else`-branch *or* (in the
buggy variants the logs document) the id-branch and rewrite the value `1` to
`with_id`.  Under the variant type, `remap_refs(Const(1), {1: …})` returns
`Const(1)` because `Const` is not an `Op` — there is no branch that reads
the value.

### 3.3 Centralized rewiring preserves payloads; old hazard code gone

```
(D)  _replace_node / _merge preserve payloads       7/7 PASS
  [PASS] _replace_node preserves eval for a semantically-equal replacement
  [PASS] _replace_node rewires only id-references (mul now reads v0 twice)
  [PASS] ...and every surviving payload is byte-identical (hazard retired)
  [PASS] _merge copies const payloads verbatim (no id/value conflation)
  [PASS] source has NO executable _ID_OPS reference (AST-level)
  [PASS] source has NO 'new_args = node.args' payload-passthrough branch
  [PASS] source defines exactly one centralized remap_refs
```

The AST-level check is definitive: walking `ast.parse(circuit_source)` for
`Name` nodes, `_ID_OPS` does not appear — so it is gone from executable
code (the only remaining mentions are explanatory comments/docstrings, which
the AST does not see).  `remap_refs` is called from exactly three sites
(`_merge` line 232, `explicit_copies` line 368, `_replace_node` line 575).

### 3.4 Behavioural regression (the refactor changes nothing observable)

```
(E)  Behavioural regression                         7/7 PASS
  [PASS] eval(a*(b+c)) == eval(a*b+a*c) == a*b+a*c
  [PASS] fully_expand(a*(b+c)) == from_polynomial(a*b+a*c)  [canonical form]
  [PASS] canonicalize is idempotent
  [PASS] reduce_completed reaches a normal form
  [PASS] reduce_completed preserves eval
  [PASS] local confluence under completed rules: 41/41 joinable
  [PASS] (a+b+c)^3: factored #mul < expanded #mul  [§8.1 separation]
```

`exp26` summary: **27/27 checks passed.**

### 3.5 Full 26-experiment regression (behaviour-preserving)

All 26 experiments run with **0 errors** (`results/run_all_work11.txt`, 1545
lines).  A normalized diff of experiments 01–25 against the work-10 baseline
(`results/run_all_work10.txt`), with run-to-run timing and the harness
separators stripped, shows **exactly one** substantive line — the `repr` of
a circuit's node dict in exp24:

```
work-10:  Circuit(nodes={0: Node(op='const', args=(1,)), 1: Node(op='var', args=('a',)), ...
work-11:  Circuit(nodes={0: Const(value=1), 1: Var(name='a'), 2: Var(name='b'), ...
```

The node ids (0–8), the arg tuples `(0, 1, 2)`, and the ops are byte-
identical; only the dataclass `repr` now reflects the variant type, which is
the *intended* and *desired* change (a circuit now prints as what it is).
Every headline number reproduces: the exp12 separation (factored 11 vs
expanded 729 `(a+b+c)^6`), the exp14 fiber collapse, the exp18 confluence
(41/41 critical pairs joinable), the exp19 π₁/FDT result (14/14 seeds +
120/120 random, `b₁ = 0`), the exp20/exp21 π₂ contractibility (13/14→14/14
seeds, 119/119 random).  The circuit-layer rewrite theory is unchanged.

---

## 4. Headline findings

1. **The payload/reference hazard is retired at the type level.**  `Var` and
   `Const` carry a payload and have no `args` field; `Op` is the only variant
   carrying id-references.  The conflation — audit §4.4's recurring five-
   instance bug class — is now a `TypeError`/`AttributeError`, not a silent
   corruption.  The work-2 §1.1 `const(1)`/id-`1` scenario is reconstructed
   in `exp26` and shown unreachable.

2. **Id-rewiring is centralized in one function.**  `remap_refs` is the
   single site that touches node-id references, called from `_merge`,
   `explicit_copies`, and `_replace_node`.  The `_ID_OPS` op-string set and
   every `else: <passthrough payload>` branch — the two places the bug class
   lived — are removed (AST-verified).  There is no longer an op-string set
   to keep in lock-step with the rewiring code.

3. **The refactor is behaviour-preserving.**  All 25 prior experiments
   reproduce byte-for-byte (modulo timing); the only changed line is the
   node-dict `repr` in exp24, which now prints the variant type.  The
   circuit rewrite system's π₀ (confluence, 41/41), π₁ (FDT, 14/14 +
   120/120), and π₂ (contractibility, 14/14 + 119/119) results are
   identical to work-3/4/5/6.

4. **A regression guard now targets the hazard directly.**  `exp26` (27/27)
   replaces "the experiments happen to exercise the rewiring" with an
   explicit, fast check of the variant structure, the no-payload-field
   invariant, `remap_refs` safety, centralized-rewiring payload
   preservation, and a behavioural regression.  This is the small beginning
   of the test suite audit §4.5 notes is absent.

5. **No Lean and no Julia were needed or made.**  The work is a type-level
   refactor of the Python circuit layer; the algebraic identity it rests on
   (eval = the polynomial value) is unchanged and already certified in
   `Certs.lean`.  Honest scope: audit step (2) is hygiene, not theorem-
   proving — but it is the hygiene that the next theorem-proving stage
   (Stage V) was blocked on.

---

## 5. Reproducibility

```bash
# Environment A — Python + SymPy (+ Sage for the carrier/Morse experiments)
source $HOME/miniforge3/bin/activate && conda activate apoly
cd /home/ogi/github/poly_complex
python experiments/exp26_node_variant.py        # the regression guard (~3 s)

# full regression: all 26 experiments
for n in 01 02 03 04 05 06 07 08 09 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26; do
    python experiments/exp${n}_*.py
done                                            # ~170 s total; exp05/22/23/24/25 use Sage
```

Captured output: `results/run_all_work11.txt` (26 experiments, 0 errors, 1545
lines).  The new API imports as
`from apoly import Var, Const, Op, remap_refs`
(and is re-exported from `apoly/__init__.py`, alongside the kept `Node`
union alias); the full Stage-I/II.5/III/carrier/Morse/cat/incidence/secondary
API is unchanged — all 25 prior experiments pass unmodified (exp13 updated
only to use the typed constructors, behaviour identical).  Environments B
(Julia) and C (Lean) are unchanged from work-10.

---

## 6. What this opens up (next stages, re-sequenced)

With the payload/reference hazard retired at the type level, the audit's
seven recommendations are now in this state:

* **(1) carrier** — done (work-7).
* **(2) Node variant-type refactor** — **done (this log)**.  The explicit
  prerequisite the audit places in front of (5) is cleared.
* **(3) incidence** — done (work-9).
* **(4) broader triangulation enumerator** — done (work-10).
* **(5) Stage V — braided refinement (§17, §25.7, §25.8)** — **now
  unblocked.**  This is the natural next *rewrite-system* thread.  The
  circuit fiber is a universal-contractible baseline (work-6); replacing the
  commutativity seam (`scalar_comm_sound` / the AC quotient the π₁ theorem
  works modulo) with a nontrivial `R`-matrix is predicted to fragment the
  fiber *exactly at the AC rewrites, nowhere else* — a clean, falsifiable
  experiment on monodromy (§25.7) and noncommutative arithmetic (§25.8).
  The confluence / Squier / contractibility machinery (exp18–21) is already
  in place and now rests on a representation that will not silently corrupt
  when the braiding rewrites start rearranging wires.  This is the
  highest-leverage remaining research move.
* **(6) carrier Morse + categorification** — done (work-8).
* **(7) Lean formalization of the structural theorems** — still open and
  independent.  A natural first target now that the representation is clean:
  define the circuit rewrite relation as an inductive predicate over the
  `Var | Const | Op` representation and prove termination + local confluence
  mechanically, retiring the "trust the enumeration" caveat (audit §4.3) and
  the vacuous `prop4p1_lower_bound : True` axiom.

Two secondary threads, unchanged by this log, remain on the table:

* **(§25.6 full) stellar/macroface generation theorem** — work-10's direct
  recommendation: add stellar-type moves (zero/unit insertion, signed
  cancellation, macroface refinement of §11) and check whether *those*
  connect all `Φ`-equivalent triangulations across vertex sets, turning
  work-10's "insufficient on fixed vertex sets" negative into a positive
  generation result.  Lives at the secondary-polytope layer; independent of
  this refactor.
* **(audit §4.5 housekeeping)** — two trivial items remain (the
  `verts_cycle_canon` dead code in `apoly/core.py`; the docstring was
  already corrected).  Neither touches the circuit layer.

The single highest-leverage move made available by this log is **(5) Stage V
— the braided refinement**: the representation is now type-safe, the
confluence machinery is in place, and the experiment is well-posed and
falsifiable.  That is the natural content of the next work log.
