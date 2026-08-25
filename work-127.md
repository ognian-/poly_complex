# Work 127 — safe-real EML compiler and optimized representation factorization

Work 127 instantiates the shared representation interface for the binary
Exp–Minus–Log operation

```text
E(a,b) = exp(a) - log(b).
```

The target operation is partial over the reals: both children must be defined
and the right child must evaluate strictly positively.  Within that strong
domain, the frozen seven-operation arithmetic panel has exact EML
representations, helper traces, evaluator squares, and live structural costs.
The main discovery is a domain-safe refactor of multiplication and reciprocal
that is dramatically smaller than the retained baseline construction.

The immutable campaign root remains the full Work-123 commit
`94f3f619047176746d0155f31ec6dce429e13dbd`.  Work 126 is the direct
predecessor commit `b327f2c313636d10e1d61fb0316582e644473f42`.  Historical Audit 4,
Work 85/97, and Audit 8 bytes and statuses remain unchanged.

## 1. Primary-source boundary

The upstream benchmark is Odrzywolek's arXiv v2 paper and author release:

```text
arXiv 2603.21852v2 PDF
  3e0393a77ec2378797f62fa3c9242a7724ca4319a2b9b7b6db2cdb502516b7df
arXiv v2 source archive
  2a3b4219a7784d8fd0b3ffe6e7d3dd570cf73d60f8cf368459122fe78e1421db
author repository v1.0 commit
  db31d58ef97e53284efe1da9f22ae2213417079e
eml_compiler_v4.py
  1d7733b575a05b7b4160788e265d4297e6064c6e9f6ef68ac89473b89a3a0633
Zenodo 10.5281/zenodo.19183008 archive
  2dc58ef1db5fd85673e3e0c6cb1aa3d1e16624ded1e2bacb2db53cfb23c1ea37
```

The paper and prototype motivate the representation.  They are not treated
as a formal strong-domain compiler.  Work 127 independently proves its safe
real formulas and keeps the upstream extended-real/complex behavior as
controls.

## 2. Strong-domain helper tower

With constant `1`, define:

```text
X(x)   = E(x,1)                         = exp(x)             total
L(x)   = E(1,X(E(1,x)))                 = log(x)             x>0
S(a,b) = E(L(a),X(b))                   = a-b                a>0
G(x)   = S(X(x),x)                      = exp(x)-x >= 1      total
N(x)   = S(G(x),X(x))                   = -x                 total
A(x,y) = S(X(x),S(G(x),y))              = x+y                total
P(u,v) = X(A(L(u),L(v)))                = u*v                u,v>0
R(u)   = X(N(L(u)))                     = 1/u                u>0
```

The positivity of `G` supplies a safe first operand to subtraction and avoids
any call to `log(0)`.  Domain equivalence is part of every theorem; equality
only on a common accidental domain is not accepted.

## 3. Multiplication refactor

Write

```text
ex=X(x), gx=G(x), ey=X(y), gy=G(y)
a=P(ex,ey), b=P(ex,gy), c=P(gx,ey), d=P(gx,gy).
```

Since `x=ex-gx` and `y=ey-gy`, the baseline expansion is

```text
M_base(x,y) = A(A(a,d),N(A(b,c))) = x*y.
```

The discovered refactor is

```text
M_opt(x,y) = S(A(a,d),A(b,c)) = x*y.
```

It remains strong-domain safe because `a+d>0`.  The refactor reduces the
fully expanded target from 1,097 to 361 EML gates.  The result is retained as
the selected compiler path, while the baseline remains an exact comparison
control.  No global minimality is claimed, and no Work-130 evidence status is
assigned here.

## 4. Reciprocal refactor and branch variants

Set

```text
Sq(x)    = M_opt(x,x) = x^2
Q(x,u)   = S(P(X(x),u),P(G(x),u)) = x*u       u>0
Inv_opt  = Q(x,R(Sq(x))) = 1/x                x!=0.
```

This avoids duplicating the enormous baseline multiplication tree inside
`M_base(x,R(M_base(x,x)))`.  A separate guarded representation keeps the
sign branches

```text
x>0 : R(x)
x<0 : N(R(N(x))).
```

The guards are disjoint and exhaust `x!=0`; the branch representation is not
silently substituted for the unbranched `Inv_opt` target.

## 5. Exact structural costs

The full certificate vector records operation-kind count, `E` gates, all
RPN/tree tokens, `E`-depth with leaf depth zero, structurally distinct
`E`-rooted subterms after exact hash-consing, raw and normalized domain
guards, and the separately nullable rank-skip/phantom/active-face/chain/
geometric fields.  Every nontrivial pure EML tree uses exactly one binary
operation kind; identity uses zero.  The table projects the four
syntax-sensitive coordinates `(E gates, tokens, depth, DAG roots)`.  Leaves
are excluded from the DAG count, and no algebraic common-subexpression
elimination is assumed.

| term | exact cost |
|---|---:|
| identity | `0 / 1 / 0 / 0` |
| `X` | `1 / 3 / 1 / 1` |
| `L` | `3 / 7 / 3 / 3` |
| `S` | `5 / 11 / 4 / 5` |
| `G` | `6 / 13 / 5 / 5` |
| `N` | `12 / 25 / 9 / 10` |
| `A` | `17 / 35 / 11 / 12` |
| `P` | `30 / 61 / 15 / 19` |
| `M_base` | `1097 / 2195 / 40 / 96` |
| `M_opt` | `361 / 723 / 31 / 79` |
| `Sq` | `361 / 723 / 31 / 69` |
| `R` | `22 / 45 / 13 / 14` |
| `Q` | `86 / 173 / 22 / 41` |
| baseline inverse | `120365 / 240731 / 90 / 172` |
| `Inv_opt` | `2296 / 4593 / 56 / 100` |
| negative reciprocal branch | `186 / 373 / 31 / 34` |

All release costs are recomputed from the live trees.  A sealed number cannot
substitute for its expression.

## 6. Representation factorization

The compiler separates three layers:

```text
R0: {id, exp, log, neg, add, mul, inv}
R1: guarded helper expressions and proof/dependency traces
R2: pure {constant 1, E} trees.
```

Direct `R0 -> R2` compilation is syntactically equal to expanding the
`R0 -> R1 -> R2` route.  Source, helper, and target evaluators have identical
maximal domains and values.  The executable binds every raw target tree and
raw guard shape by digest, records theorem-normalized domain/value forms and
the exact Lean theorem names that justify them, and does not advertise those
normalized Booleans as an independent raw symbolic proof.  The formal module
proves the recursive raw `Dom` and evaluator squares for every typed source
term.

This is a literal `representation:1` compiler factorization with the three
ordered layers `R0-source`, `R1-guarded`, and `R2-eml`.  Rank-skip cost,
phantom count, active-face count, chain cost, and geometric cost are separate
fields and are all `None`, not numerical zero.  In particular, the direct
compiler equality is not called a geometric rank skip.

## 7. Sharp controls

The upstream-style route `neg(x)=S(0,x)` is nowhere defined under the strong
real semantics because `L(0)` eventually requires `E(1,0)`.  If `log(0)` is
instead totalized to zero, the expression evaluates to `1-x`, not `-x`;
`x=2` distinguishes `-1` from `-2`.

The release also retains:

- `E(1,0)`, `L(-1)`, `R(0)`, and `Inv(0)` as undefined real controls;
- the principal-complex sign mismatch for the displayed `L(-1)` route,
  differing from principal `Log(-1)` by `2*pi*i`; and
- numerical evaluation as diagnostics only, never identity evidence.

## 8. Formal/release freeze

The release certificate has eight independently recomputed children:

```text
source pins       c3b4303e5840a95f571cbbc83bdd2cbd120172fe94adde3f2a65a78b8d5dfe90
upstream sources  af862bb37ea4307298317906a74425d8a2d633ac030ef1d6193d569d428dfc79
helper definitions 26530baec2672106e1824b4e7096845424be795fbab25aca9898a64ee8cd4002
helper certificates 00ccb9aa010afe4a47ade15c6d679e37553bbab745fa1a571c47c574a189cef9
selected compilers 916431a6841934c180f5d75daeccf5c4255772fee70fcc8c65ed747301eb60bf
representation controls b8345add1895c6d40b410f79419ca9fdb15ae4242480812e4fabeb21bd687f2a
negative controls fdf124fc524f6a8769b53d60f24f03c285c9876467f5afa95f86532457dc3aef
cost profile      5905ae9aa03b02875109591d2957e2d5364aec994af5460ac273027f24430877
aggregate report  429c7a3b3ab9d9a6fb2e231547da7b3b3467e194f302c049064bbca74bac9581
```

The exact source commitments are:

```text
apoly/eml_safe_compiler.py
  50576c4fb9cd2c2fc5f8ceaddc5d21649b1d74aaf2ba4de4b556936368d0a194
env-lean/EnvLean/SafeEMLCompiler.lean
  09f2afad8e67e256e63b5d3d62174dc398c3b16908c74dccced2ef8106d3de9c
experiments/exp142_safe_eml_compiler.py
  c70587e507b86d3b63c854f836d9d58e57ab4a5911601abe7c0204dca78fa98e
```

Experiment 142 passes ordinary and genuinely fresh-environment replay with
`155 PASS, 0 FAIL`, including 73 adversarial checks.  It independently
reconstructs formulas, costs, domains, theorem-normalized squares, compiler
routes, branches, source/upstream pins, and the strict/totalized/complex
controls.  Mutations of formula association, hidden constants, operation
kinds, guards, ranks, absent fields, proof identifiers, nested seals, caches,
pins, I/O, and numerical-equality scope fail closed.

An initially absent Work-124/Work-127 formal build passes with warnings as
errors.  The 18 ordered axiom queries have ten analytic/domain/compiler-square
results using exactly `{propext, Classical.choice, Quot.sound}`, the direct
syntax theorem using exactly `{propext}`, and seven rank/absence results using
no axioms.  No proof escape occurs.

Independent review repaired a structurally different 1,309-gate Lean
baseline to the exact 1,097-gate Python/documented term, separated literal
representation rank from absent geometric quantities, labeled executable
squares by their actual formal evidence, pinned the direct Work-124
dependencies, and removed premature promotion language.  Final semantic,
formal, and release review found no remaining blocker.

## 9. Retained nonclaims

Work 127 claims no full 36-primitive or complex compiler, EML totality,
elementary-function decision procedure, global EML optimality, globally
minimal tree or DAG, floating-point stability, geometric succinctness,
geometric morphism, carrier realization, chain factorization, phantom repair,
`Phi` theorem, Work-97 reconnection, or historical audit status change.
