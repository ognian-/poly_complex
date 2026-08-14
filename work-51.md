# Work log — termination order for the four-rule AC semiring fragment

Status: complete and independently reviewed; deterministic Python, focused
Lean, raw-binary recount, and adversarial order checks pass.

This stage closes the Work-51 termination obligation from `audit-3.md` for one
new, deliberately narrow rewrite presentation.  The implementation is
confined to:

- `apoly/ac_rewrite.py`: binary syntax, explicit AC quotient, four-rule
  contextual relation, termination weight, and bounded enumeration;
- `env-lean/EnvLean/ACRewrite.lean`: the global well-foundedness proof;
- `experiments/exp66_ac_termination.py`: 31 deterministic fail-fast contract
  and countercycle checks;
- this work log.

No shared ledger file is edited in this isolated implementation.  Exact
proposed ledger wording is recorded in §7 for the integration owner.

## 1. Exact presentation

For a variable type `σ`, the raw syntax is the binary term algebra

```text
t ::= var(s) | 0 | 1 | ADD(t,t) | MUL(t,t).
```

The signature is finite apart from the usual schematic variables: it has two
nullary constructors and two binary constructors.  In particular, an
`ADD`/`MUL` node is not variadic.  This corrects the modelling ambiguity noted
by Audit 3: the variadic flattened representation in `apoly.polygraph` is an
implementation of an AC quotient, not itself the finite binary presentation.

The equational theory is generated explicitly by

```text
(a+b)+c = a+(b+c)             a+b = b+a
(a*b)*c = a*(b*c)             a*b = b*a.
```

There are no unit, zero, or distributivity equations in `AC`.  Python's
`ac_normalize` supplies a unique flattened/sorted/right-associated
representative of this congruence.  Lean's inductive `AC` instead retains the
equational derivation directly, with reflexivity, symmetry, transitivity, and
binary congruence.

The oriented root rules are exactly

```text
AZ:  x+0       -> x
MO:  x*1       -> x
MZ:  x*0       -> 0
D:   x*(y+z)   -> x*y+x*z.
```

Commutativity supplies the mirrored zero/unit/distributivity instances; they
are not extra rules.  `Step` closes these four schemes under all four slots of
the two binary constructors.  The actual relation modulo equations is

```text
source =AC source'  ->Step  target' =AC target.
```

This is Lean's `StepAC`.  It is the standard one-step relation modulo the
declared equations: one contextual oriented step may be preceded and followed
by changes of AC representative.

## 2. The well-founded order

Define `W : Term -> Nat` by

```text
W(var(s)) = W(0) = W(1) = 2,
W(a+b) = W(a)+W(b)+1,
W(a*b) = W(a)W(b).
```

This small polynomial interpretation is the whole termination argument.

First, it descends to the AC quotient.  The operation

```text
A(p,q)=p+q+1
```

is associative and commutative, as is ordinary multiplication.  Thus every
generator of `AC`, and hence every AC derivation, preserves `W` exactly.

Second, every term has weight at least two.  Addition is strictly monotone in
each argument.  Multiplication is strictly monotone in each argument because
the fixed other argument has weight at least two.  A strict decrease therefore
remains strict in every finite binary one-hole context.

Finally, the exact root-rule drops are

| rule | `W(source)-W(target)` |
|---|---:|
| `x+0 -> x` | `3` |
| `x*1 -> x` | `W(x)` |
| `x*0 -> 0` | `2W(x)-2` |
| `x*(y+z) -> xy+xz` | `W(x)-1` |

Each is positive because `W(x)>=2`.  For distributivity, explicitly,

```text
W(x*(y+z)) = W(x)(W(y)+W(z)+1),
W(xy+xz)   = W(x)W(y)+W(x)W(z)+1,
```

so the difference is exactly `W(x)-1`.  This calculation is independent of
the shape or depth of `x`, `y`, and `z`; nested additions do not create an
exception.

It follows that every `StepAC` reduction strictly descends in `Nat`.  Hence

```text
fun target source => StepAC source target
```

is well-founded on all binary terms.  This is an unrestricted structural
proof, not a statement extrapolated from a bounded graph.

## 3. Focused Lean proof

`EnvLean/ACRewrite.lean` formalizes exactly the preceding object and proves:

```text
Term.two_le_weight
AC.weight_eq
Root.decreases
Root.distribute_drop
Step.decreases
StepAC.decreases
StepAC.wellFounded
StepAC.irrefl.
```

`Root.decreases` checks all four constructors.  `Step.decreases` is an
induction over all four context constructors.  `StepAC.decreases` transports
the strict inequality across the two `AC.weight_eq` equalities, and
`StepAC.wellFounded` is the inverse image of well-founded `<` on `Nat` through
`weight`.

The file imports only Mathlib.  It neither imports nor narrows the historical
`EnvLean.Termination.RewriteO`; the two relations coexist with different
constructors and different quantifiers.

The focused formal check is:

```bash
cd env-lean
lake env lean EnvLean/ACRewrite.lean
```

It completes with no errors and no `sorry`.

## 4. Executable modulo-AC relation

`apoly.ac_rewrite` retains raw binary dataclasses and separately exposes the
AC canonicalizer.  Its reduction enumerator handles the subtle same-operator
contexts that a single right-associated representative would otherwise hide:

- an absorbing-zero redex may be isolated with any nonempty subset of the
  other product factors, leaving the unselected factors as its context;
- a distributive redex selects one additive factor, a nonempty subset of the
  other factors as `x`, an AC bipartition of the summands as `(y,z)`, and the
  remaining product factors as the outer context;
- steps strictly inside AC-indecomposable operands are enumerated recursively.

Parallel canonical-matcher traces are retained when the matcher produces
distinct selections even if their endpoints agree.  These trace strings are
not claimed to enumerate every proof of `StepAC`: reassociation and AC changes
can give several raw binary derivations of the same canonical match.  In
particular, Work 52 may not treat them as occurrence-complete critical
unifiers.  The endpoint relation is independently recounted from all raw
binary representatives through `U_(4,3)`.  The enumerator is used only for
executable contracts and the negative-control scan; the Lean termination
proof does not depend on it.

Exp66 mechanically checks 140 instantiated root rules and all of them in 21
contexts: the hole, all four one-level constructors, and all 16 ordered pairs
of nested context constructors.  This gives 2,940 direct context checks in
addition to the structural Lean induction.  Alternative binary
representatives of one AC class produce the same reduct classes.  The
factoring inverse is explicitly absent, so the historical
distribution/collection two-cycle cannot be formed in this presentation.

## 5. Preregistered bounded countercycle controls

The alphabet for the finite scans is exactly `{x,0,1}`.  Three complete AC
universes were frozen before running the gate:

| universe | AC classes | canonical matcher traces | internal | exits |
|---|---:|---:|---:|---:|
| `U_(4,3)` | 383 | 1,334 | 986 | 348 |
| `U_(5,4)` | 2,279 | 12,446 | 8,036 | 4,410 |
| `U_(6,5)` | 14,691 | 112,238 | 65,336 | 46,902 |

The canonical matcher trace counts by rule are:

| universe | add-zero | mul-one | mul-zero | distribute |
|---|---:|---:|---:|---:|
| `U_(4,3)` | 240 | 240 | 488 | 366 |
| `U_(5,4)` | 1,820 | 1,820 | 4,108 | 4,698 |
| `U_(6,5)` | 14,232 | 14,232 | 33,644 | 50,130 |

For every universe, Exp66:

1. compares the exact set of binary-presentation AC classes with the
   independently implemented variadic enumerator in `apoly.polygraph`;
2. freezes every trace supplied by the canonical binary modulo-AC matcher and
   keeps internal versus out-of-bound targets separate;
3. checks two independent integer evaluations and a positive `W` drop for
   every trace;
4. builds the complete induced internal graph and uses Kahn's algorithm,
   which does not inspect `W`, to search for a directed countercycle.

In addition, an independent direct reducer visits all 3,477 raw binary terms
with at most three constructor nodes, fires only the literal right-facing root
rules under raw binary contexts, and only then quotients source and target by
AC.  It recovers exactly the 383 classes and all 951 labeled endpoint
relations of `U_(4,3)`.  This recount shares neither the canonical matcher nor
its subset decomposition.  A two-variable panel also swaps the variable names
`a` and `z`, reversing their canonical sort order, and obtains the renamed
labeled endpoint relation exactly.

No countercycle occurs.  The minimum observed drop is one in all three
universes.  The 46,902 exits from `U_(6,5)` are reported rather than discarded
or treated as internal edges.

These scans are deliberately larger than the proof examples and provide good
regression pressure on nested contexts and AC matching.  They are not the
termination proof: any finite acyclic induced graph could miss an unbounded
cycle.  Global termination comes only from §2 and the Lean theorem.

The executable gate is:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/apoly-exp66-pycache \
  python -u experiments/exp66_ac_termination.py
```

It passes `31/31` checks and fails immediately on the first discrepancy.

## 6. Exact scope and nonclaims

The proved theorem quantifies over every raw binary term and every contextual
four-rule step modulo the displayed AC equations.  It proves termination of
that relation.

It does **not** prove:

- local or global confluence modulo AC;
- occurrence-complete critical unification;
- a coherent completion or finite homotopy basis;
- finite derivation type;
- connectivity of every arithmetic-evaluation fiber;
- termination or confluence of `RewriteO`, which also contains copying,
  negation, constant folding, fusion, and further orientations;
- anything from the absence of bounded countercycles alone.

Those distinctions are structural, not caveats added after the calculation.
Confluence and FDT for this same small presentation remain Work 52.  The
broader `rewrite.pi0-confluence`, `rewrite.fdt`, and unrestricted evaluation
connectivity records retain their original scopes.

## 7. Proposed machine-ledger integration

Work 51 proves one prerequisite of the existing combined convergence record;
it does not close that record before Work 52.  The proposed exact replacement
record is therefore:

```json
{
  "id": "rewrite.four-rule-ac-convergence",
  "status": "open",
  "object": "termination and confluence modulo AC of the four-rule binary semiring fragment",
  "hypotheses": [
    "the raw binary term algebra on variables, constants 0 and 1, and binary ADD and MUL",
    "the explicit congruence generated only by associativity and commutativity of ADD and MUL",
    "the contextual orientation add-zero, mul-one, mul-zero, and distributive expansion only"
  ],
  "quantifiers": "all raw binary terms and all contextual steps modulo the declared AC congruence",
  "scope": "Work 51 proves global termination by the AC-invariant natural-number interpretation W(var)=W(0)=W(1)=2, W(a+b)=W(a)+W(b)+1, W(ab)=W(a)W(b); occurrence-complete critical unification and confluence modulo AC remain Work 52, and the presentation is strictly narrower than RewriteO and the historical bidirectional relation",
  "evidence": [
    "apoly/ac_rewrite.py",
    "env-lean/EnvLean/ACRewrite.lean",
    "experiments/exp66_ac_termination.py",
    "work-51.md"
  ],
  "permitted_wording": "the exact four-rule binary relation terminates under all contexts modulo explicit ADD/MUL AC; convergence remains open pending the Work-52 confluence proof",
  "forbidden_wording": "termination or a bounded countercycle scan proves confluence, FDT, unrestricted evaluation connectivity, or any theorem about the broader RewriteO relation"
}
```

The proposed artifact-index entry is exactly the four evidence paths above.
Leaving the status `open` is intentional: the stable record's object is the
conjunction of termination and confluence, and only termination is proved at
this stage.  Work 52 may change that status only after discharging its own
critical-unification and modulo-equations obligations.

## 8. Independent adversarial review

An independent reviewer re-read the exact Work-51 cut in `audit-3.md` and
reviewed all four owned artifacts without relying on the implementation
author's test transcript.  The review targeted binary-versus-variadic scope,
the AC/context quantifiers, malformed terms, the Python/Lean theorem bridge,
canonical-order dependence, and any bounded-to-global inference.

Three formal/documentation/evidence defects were found and fixed.

1. A fresh focused Lean check exposed two elaboration failures in the claimed
   formal artifact.  Dependent elimination of `Root.mul_one` retains the
   surviving theorem index rather than introducing the constructor parameter
   under the attempted branch name, and `Root.distribute_drop` had passed an
   unexpanded nonlinear product to `omega`.  The proof now uses the surviving
   `target` index in the first branch and explicitly expands `Nat.mul_add`
   before exact arithmetic.  The repaired file compiles and states the same
   theorem; no axiom or weakened proposition was substituted.
2. The executable `Reduction.witness` strings had been described too broadly
   as parallel contextual witnesses.  For example, several raw binary
   context/AC derivations of `x*y*1 -> x*y` induce the same canonical matcher
   trace.  This does not affect the relation or termination theorem, but the
   old wording could have encouraged Work 52 to treat the traces as
   occurrence-complete proof objects.  The API and this log now call them
   canonical matcher traces and explicitly forbid that reuse.
3. The bounded gate independently enumerated AC classes and independently
   searched the induced graph for cycles, but it had not independently
   reconstructed the reduction endpoint relation.  Exp66 now performs a
   direct raw-binary recount over every AC representative through
   `U_(4,3)`: 3,477 raw terms collapse to 383 classes and exactly 951 labeled
   endpoint relations, all identical to the canonical matcher.  It also
   checks equivariance after swapping two variable names and hence changing
   canonical operand order.

The reviewer additionally generated all 57,909 raw binary terms with at most
four constructor nodes.  After grouping by AC, they give the 2,279 classes of
`U_(5,4)` and 8,769 labeled endpoint relations; these agree exactly with the
canonical matcher.  On 7,796 two-variable classes through the same bounds,
swapping `a` and `z` preserved the complete labeled endpoint relation.  No
missing or extra endpoint was found.  Malformed `Add` operands were rejected,
normalization was idempotent, and every generated source was canonical with a
strictly positive weight drop.

The focused commands rerun after the fixes were:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 PYTHONPYCACHEPREFIX=/tmp/apoly-review51-pycache \
  python -u experiments/exp66_ac_termination.py
cd env-lean
lake env lean EnvLean/ACRewrite.lean
```

Exp66 passes `31/31`; the focused Lean file compiles with no error, `sorry`,
axiom, unsafe declaration, or import of the broader `RewriteO` development.
The formal theorem still states exactly global well-foundedness of `StepAC`;
the finite scans remain negative controls.  No claim of confluence,
occurrence-complete unification, coherence, FDT, unrestricted evaluation
connectivity, or termination of `RewriteO` was introduced.

During central integration, `EnvLean.lean` was extended to import
`EnvLean.ACRewrite`.  A subsequent full `lake build` completed all `8724`
jobs successfully, so the default project build now exercises the scoped
termination module rather than relying only on the focused compile.

Review disposition: Work 51 satisfies its exit condition and is independently
reviewed.  The combined ledger record `rewrite.four-rule-ac-convergence`
should remain `open`, with Work 51 cited as a proved global-termination
prerequisite; only Work 52 can discharge its confluence component.
