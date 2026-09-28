# Theory298 read-only corpus: native frames, penalty eigenspaces, and a dynamical obstruction

Advisory packet after the blind halo freeze. One fresh reader combined the
source, adapter and orthogonal-surprise roles; this is not three independent
readers. Three selected primary-source passages were read, not three full
papers or the whole corpus. All source/archive hashes, actual pilot commands,
exact results, guards and falsifiers are in `theory298-corpus.json`.
The `../poly-assist` mirror was strictly read-only. `automatic_promotions=0`.

## 1. A native noncentral Morita receiver

Austad–Jakobsen–Luef, arXiv:1905.01889v1, is an inherited Theory297 source,
re-read to construct a new noncentral receiver rather than replay the old
scalar coefficient example. Main-agent reading passages:

- `../poly-assist/sources/arxiv/1905.01889v1/source/CTFA.tex`, lines270–288:
  full equivalence bimodule and Rieffel identity;
- lines370–410: compatible traces and operator localization;
- lines710–779: dual-atom idempotent, canonical projection and spectral-invariant
  regularity.

For an actual full A–B equivalence bimodule, with B unital,
`<g,h>_B=1` yields an A-idempotent. The canonical choice
`h=g(<g,g>_B)^(-1)` gives a selfadjoint projection, provided the positive
B-valued frame operator is invertible. The source's regularity conclusion
additionally requires a same-unit spectral-invariant coefficient subalgebra
and compatible pre-equivalence module. Scalar trace data cannot replace these.

Take the genuine rectangular bimodule
`A=M3(C), B=M2(C), E=M_{3,2}(C)`, with left inner product `fg*`, right inner
product `f*g`, and ordinary matrix actions. Fullness follows from the matrix
units. Associativity proves `(fg*)k=f(g*k)`, with the usual adjoint identities.
The rational pilot uses

```text
g = [1 0]      S=g*g = [2 1]       h=g S^-1 = (1/3)[ 2 -1]
    [0 1]             [1 2]                         [-1  2]
    [1 1]                                          [ 1  1]

p = gh* = (1/3)[ 2 -1  1]
                [-1  2  1]
                [ 1  1  2].
```

Thus `g*h=1_B`, `p²=p=p*`, and `rank(p)=2`. For
`u=diag(1,-1)`, `[S,u]=[[0,-2],[2,0]]`, so the coefficient is genuinely
noncentral. The transformed frame `gu` has `S'=u*Su`, but the same projection
`p`. This supplies gauge-relative frame data, not a nonlinear moment-map
equivalence or an action-compatible chain map.

The trace guard is substantive. If `tr_B=Tr2/2`, compatibility requires
`tr_A=Tr3/2`, hence `tr_A(1_A)=3/2` and `tr_A(p)=1`. The independent left
matrix state instead has `Tr3(p)/3=2/3`; silently normalizing both coefficient
traces to states destroys the Morita trace identity.

For an explicit hostile dual set `v=(-1,-1,1)^T` and
`h_bad=h+v(1,0)`. Since `g*v=0`, it remains a dual, and `p_bad=g h_bad*`
is idempotent. But

```text
p_bad - p_bad* = [ 0 -1  2]
                 [ 1  0  1]
                 [-2 -1  0] != 0.
```

The exact pilot checked 216 basis instances of the Rieffel identity, 36
compatible-trace pairs, canonical projection, noncanonical failure, and right
unitary invariance. This closes a finite matrix-module producer hole, subject
to main adjudication. Hamilton/quaternion symmetry, chain intertwining,
kernel acyclicity, multiplication and moment compatibility remain distinct.

## 2. Finite penalty: recovering a value is weaker than recovering its eigenspace

Wang–Xia, arXiv:2609.18538v1, is the second inherited source used as an input
to a new receiver-local distinction. Read
`../poly-assist/sources/arxiv/2609.18538v1/source/main5.tex`, lines223–237
(`thm:main_duality`) and928–1193 (`lem:generalized_schur`,
`thm:attainability`, including its proof).

For finite real symmetric H, full-row-rank A with nonzero kernel, and an
orthonormal kernel basis Z, put `lambda*=lambda_min(Z^T H Z)`. The source
proves that `lambda*` is the supremum of
`lambda_min(H+rho A^T A)`. Finite attainment is equivalent to
`(H-lambda*I)Zw=0` for **every** constrained minimizing direction w.
The full eigenspace matters when the minimum is repeated.

There is a useful sharper receiver question: does a finite penalty recover
exactly the intended minimizing eigenspace, without extra directions?
In orthogonal constraint/kernel coordinates write

```text
H-lambda*I = [B*  E ]       A^T A = [C 0],     C>0,
              [E^T D*]                 [0 0]      D*>=0.
```

Under the source's range condition `E ker(D*)=0`, set
`S_rho=B*+rho C-E D*^dagger E^T`. Completing the square, or using the source's
congruence factorization, gives

```text
ker(H+rho A^T A-lambda*I)
 = {(u, -D*^dagger E^T u + z): u in ker(S_rho), z in ker(D*)}.
```

Consequently `S_rho>=0` certifies recovery of the minimum **value**, whereas
`S_rho>0` certifies that the entire minimizing eigenspace is exactly
`Z ker(D*)`. A singular Schur residual adds unwanted minimizing directions.
This kernel formula is a receiver-local derivation from the source mechanism,
not a quotation of a new theorem from the paper.

The new exact pilot is

```text
H = [0 0 1],   A=[1 0 0],   Z=[e2,e3].
    [0 0 0]
    [1 0 1]
```

Here `lambda*=0`, the constrained minimizer is `span(e2)`,
`D*=diag(0,1)`, `E=[0,1]`, and `S_rho=rho-1`. At `rho=1`, the penalized
matrix is positive semidefinite and attains zero, but its kernel is
`span(e2,(-1,0,1))`. Only `rho>1` preserves exactly the desired eigenspace.
The rational cases `rho=0,1,2` were checked exactly, including characteristic
polynomials, nullspaces and positivity. This falsifies an adapter equating
finite value attainment with exact target-eigenspace preservation.

No universal native implementation was added. A general service needs a
certified minimum, exact basis and range/positivity checks. Finite-dimensional
Schur inversion does not supply an infinite-module closed-range theorem.

## 3. Orthogonal surprise: normalized selfadjoint orbits cannot be Bessel

Tian, arXiv:2609.23804v1, *Normalized Orbit Frames and Essential Spectrum*,
was selected from a bounded metadata screen, independently of the expected
projection/moment route. Read
`../poly-assist/sources/arxiv/2609.23804v1/source/orbit.tex`, lines544–710
(`lem:3-1`, `lem:3-2`, `thm:3-3`) and801–853 (`cor:3-6`, `cor:3-7`).
The final classification statement at1454–1506 was inspected, but its
constructive converse was not audited or transported.

For a bounded normal operator T, a nonzero seed g with all iterates nonzero,
and its scalar spectral measure rescaled to outer radius1, the source proves:
if `T^n g/||T^n g||` is Bessel with upper bound B, its outer spectral set E
satisfies `B*m_Haar(E)>=1`. For selfadjoint T, E lies in `{-1,1}`, making
this impossible. Boundary support is not boundary mass.

The necessity proof was reconstructed: log-convex radial moments have
`m_(n+k)/m_n -> 1`; the probability measures `|z|^(2n) dmu/m_n` have weak
limits supported on E. The Bessel synthesis inequality passes to analytic
polynomials. Fejér–Riesz and Fejér approximation imply that a limiting
probability measure is bounded above by `B*Haar`, forcing positive Haar
measure of E. This needs the full infinite family, not a finite census.

An independent, explicit infinite receiver makes the obstruction tangible.
On `L²([0,1],dt)`, let `Tf(t)=t f(t)` and `g(t)=1`. Then

```text
x_n(t)=sqrt(2n+1)*t^n,
|<1,x_n>|²=(2n+1)/(n+1)² >= 1/(n+1).
```

The harmonic lower bound diverges, although `||1||=1`, so no uniform Bessel
bound exists. Six finite partial sums were checked exactly; the infinite
conclusion follows from the displayed inequality, not from extrapolation.
This blocks an unweighted infinite normalized selfadjoint/heat-iterate route
to frame synthesis. Finite batches, summably weighted samples, or a genuinely
nonselfadjoint normal operator are different receivers and reopen the question.
Positive-measure outer support alone is not a frame certificate for a given
operator/seed pair.

## Handoff and authority

The strongest immediate integration candidates are the noncentral rectangular
Morita frame with explicit trace normalization, and the strict Schur residual
for exact finite-penalty eigenspace recovery. The orbit result adds a distinct
infinite-family hostile guard; it should not be manufactured into a broad
benchmark connection. None discharges the15 standing hard gates.

The source-scoped results, independently reconstructed formulas, exact finite
computations, and the elementary infinite-receiver proof are distinguished in
the JSON. No full-paper audit, integral regulator product square, universal
Hodge algorithm, Hamilton action, or nonlinear Kähler reconstruction is claimed.
Only this advisory pair was written; no atlas, grammar, config or manifest was
changed by this lane.
