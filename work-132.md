# Work 132 — TV1 scalar constraint and first-jet kernel

Status: complete. Second work of the typed virtual-complex kickstart.

Date: 2026-08-26

Artifacts:

- `apoly/scalar_jet_kernel.py` — charged scalar syntax, relation cells,
  safe-real domains, EML/direct-five compilation, directional first jets,
  controls, and sealed report;
- `env-lean/EnvLean/ScalarJetKernel.lean` — formal first-jet evaluators and
  the named source/EML/direct-five square, nonunit, tangent, and dual probes;
- `experiments/exp147_scalar_jet_kernel.py` — independent symbolic replay,
  mutation attacks, and isolated Lean rebuild;
- this log.

## 1. Exact pilot

The named source is

\[
f(x,y)=\exp(\log x+y), \qquad x>0.
\]

It is deliberately more demanding than a total polynomial fixture: its
maximal safe-real chart is nonempty and proper, and the universal directional
JVP contains both a logarithmic denominator and exponential propagation:

\[
df_{(x,y)}(\dot x,\dot y)
=\exp(\log x+y)\left(\frac{\dot x}{x}+\dot y\right).
\]

The source is compiled independently to:

- a 27-gate, one-operation-kind pure EML tree;
- a seven-gate direct-five tree.

Exact symbolic replay normalizes both values to \(x e^y\), both tangents to
\((\dot x+x\dot y)e^y\), and all four source differences to zero. The source,
Work-127 simplified EML, and direct-five domains are exactly the same single
guard `x>0`. Direction variables `dx,dy` remain symbolic, so this proves the
whole declared directional family rather than a sample of directions.

Lean independently defines jet evaluators for the source, pure EML, and
direct-five syntax. It proves the EML local rule

\[
E^{(1)}((a,\dot a),(b,\dot b))
=\left(e^a-\log b,e^a\dot a-\frac{\dot b}{b}\right),
\]

then proves the named EML and direct-five jet squares and reuses the existing
maximal-domain theorems for the domain cospan.

## 2. Typed source, constraints, and sharing

The small source has variables, charged integer constants, addition,
multiplication, exponential, logarithm, and inverse. Integer constants compile
through the sole constant `1`; their charges record that representation cost
instead of treating every integer as a free leaf.

Five relation cells retain local constraints separately from functional
syntax:

\[
z-x-y=0,\quad z-xy=0,\quad z-e^x=0,\quad
z-\log x=0\ [x>0],\quad xz-1=0\ [x\ne0].
\]

Copy is structural. A fixture that squares the shared subterm `log(x)+y` has
nine tree occurrences but five identity-distinct DAG nodes and one explicit
copy cell. This is not collapsed into multiplication.

EML and direct-five remain a semantic cospan through the common source. The
report contains no target-to-target syntax arrow, representation arrow, or
geometric carrier.

## 3. Required controls

### Nonzero versus unit

In \(\mathbb Z/6\mathbb Z\), the element \(2\) is nonzero but has no `y` with
\(2y=1\); it is annihilated by \(3\). Thus the relation `xy=1` and the guard
`x!=0` agree over a field but not over an arbitrary coefficient ring.

### Elimination closure versus actual domain

For `x*internal-1=0`, lexicographic elimination produces no nonzero
`x`-only generator. Its Zariski closure is the entire affine line, while its
actual projection is `x!=0`. The constructible domain must therefore survive
elimination as typed data.

### Values versus jets

The functions `x` and `0` agree at `x=0`, but in direction `dx=1` their
tangents are `1` and `0`. Sampled value equality cannot certify a jet square.

### Safe-real and branch boundaries

Both `log(0)` and `log(-1)` are rejected by the strict-real evaluator. The
principal complex boundary values at the negative real axis differ by
`2*pi*i`; this jump is recorded as a negative control. No branch crossing or
global complex logarithm is admitted.

## 4. Work-130 deformation probe

The charter's previously unchecked calculation is now executed and proved.
For

\[
\Delta_{\mathrm{univ}}=4z^3-2zo^2-2z^2o
\]

in \(\mathbb Z[\varepsilon]/(\varepsilon^2)\), the specialization
`z=epsilon`, `o=1` is exactly

\[
-2\varepsilon.
\]

Its constant part is zero and its first-order part is nonzero over
\(\mathbb Z\); characteristic two kills it. Lean certifies the exact pair
`(0,-2)`. This is deformation/conormal evidence about the universal-label
face-word expression. It is **not** an invariant of the frozen
`ZERO=0, ONE=1` carrier and does not change Work 97.

## 5. Representation costs and lazy boundary

The pilot remains available as one macrocell while its 27-gate EML and
seven-gate direct-five refinements are measured. Live replay also retains the
known Work-127 costs:

- multiplication: one source macro versus 361 EML gates;
- reciprocal: one source macro versus 2,296 EML gates.

The result supports lazy bidirectional refinement: EML is a valid microscopic
view, not a mandate to materialize it.

## 6. Verification and result

Experiment 147 independently recomputes the value and universal JVP squares,
the Groebner elimination control, all finite unit candidates in `Z/6`, the
truncated dual polynomial, charged constants, sharing counts, and live
upstream report digests. Six resealed mutations are rejected: false tangent,
false unit, collapsed elimination scope, invented branch crossing, promoted
carrier invariant, and invented target syntax arrow. Works 124, 127, 128, and
132 rebuild in an isolated Lean directory with warnings as errors.

TV1 passes its gate for the named safe-real source theory and one universal
directional first-jet chart. This does not supply complex branches, full mixed
multivariate jets, transcendental identity completeness, analytic sheaf
semantics, or geometry. Those remain later campaign scopes.
