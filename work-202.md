# Work 202 — the typed diagonal occurrence-fold theorem

Status: complete.

Date: 2026-08-28.

Tenth work of the Interacting Semantic Carrier Atlas campaign.

## 1. Outcome

Work 202 proves the campaign's selected cross-layer interaction theorem and
lifts exactly its surviving local law to one lazy symbolic family.

The theorem has two independent parts:

\[
\boxed{
\begin{array}{l}
\text{diagonal semantics}\Rightarrow\text{value and tangent pullback plus a norm bound},\\
\text{explicit integral kernel contraction}\Rightarrow\text{acyclic kernel/cone for the declared chain fold}.
\end{array}}
\tag{202.1}
\]

The first part is generic and formally proved.  The second is not inferred
from semantics: literal contraction matrices are supplied separately for the
factor and EML occurrence resolutions.

## 2. The failed first formulation mattered

The first attempted theorem was:

> every semantics-preserving occurrence fold is a chain quasi-isomorphism.

Work 199 refutes it exactly.  The bounded HDAG realization preserves semantic
permutations but its discrete mapping cone has

\[
H_1\cong\mathbb Z^{34}.
\tag{202.2}

The failed statement is retained, not silently rewritten.  Its evidence led
to the successful repair:

> diagonal semantic structure and chain contraction are separate typed
> hypotheses.

This is precisely the discovery-centric role of a counterexample.

## 3. Generic diagonal law

Let (H) be an occurrence-level map with two copies of a value (v), and let

\[
\Delta(v)=(v,v).
\tag{202.3}

If the two tangent contributions at (v) are (L(v)) and (R(v)), then

\[
T_H(\Delta v)=L(v)+R(v).
\tag{202.4}

In any declared seminorm,

\[
\|L(v)+R(v)\|
\leq
\|L(v)\|+\|R(v)\|.
\tag{202.5}

Equation (202.5) is the exact relation between correlated diagonal
perturbation and the independent-occurrence bound.  It need not be equality;
strictness measures cancellation in the chosen norm.

The formal surface proves without escapes:

* the diagonal tangent identity;
* the norm bound;
* pointwise `Map_N` lift;
* finite observation;
* bijective reindexing;
* factor value and tangent identities;
* the guarded EML tangent algebra; and
* consequences of supplied two- and three-term chain contractions.

## 4. Polynomial COPY instance

The occurrence and named maps are

\[
H_F(x_L,y,x_R,z)=x_Ly+x_Rz,
\qquad
\Delta_F(x,y,z)=(x,y,x,z),
\tag{202.6}

and

\[
H_F\Delta_F=x(y+z).
\tag{202.7}

Their full tangent identity is

\[
y\,dx+x\,dy+z\,dx+x\,dz
=(y+z)dx+x(dy+dz).
\tag{202.8}

The bounded integer screen checks 125 value assignments, 15,625 value/tangent
assignments, and 125 norm inequalities: 15,875 exact checks with zero
failures.

For the Work-199 one-coordinate star-to-interval fold, the kernel complex is

\[
\mathbb Z^2\xrightarrow{-I_2}\mathbb Z^2.
\tag{202.9}

The integral homotopy is also (-I_2), so both contraction identities are
literal matrix equalities.  The local source, target, kernel, and cone ranks
are

```text
source  (4,3)
target  (2,1)
kernel  (2,2)
cone    (2,5,3).
```

At (y=1,z=-1,dx=1), the independent occurrence bound is two while the
diagonal contribution is zero.  The strict gap is therefore structural, not
rounding noise.

## 5. Safe-real EML sharing instance

On the retained domain (u>0),

\[
H_E(u_L,u_R)=e^{u_L}-\log u_R,
\qquad
\Delta_E(u)=(u,u).
\tag{202.10}

Thus

\[
H_E\Delta_E=e^u-\log u
\tag{202.11}

and

\[
d(H_E\Delta_E)
=\left(e^u-\frac1u\right)du.
\tag{202.12}

The local expanded displayed complex has ranks `(5,5,1)`, while the shared
chain has ranks `(3,2,0)`.  The kernel complex is

\[
\mathbb Z
\xrightarrow{B}
\mathbb Z^3
\xrightarrow{A}
\mathbb Z^2,
\tag{202.13}

with

\[
A=
\begin{pmatrix}
1&0&-1\\
0&1&1
\end{pmatrix},
\qquad
B=
\begin{pmatrix}1\\-1\\1\end{pmatrix}.
\tag{202.14}

An explicit integral contraction is

\[
h_0=
\begin{pmatrix}
1&0\\0&1\\0&0
\end{pmatrix},
\qquad
h_1=
\begin{pmatrix}0&0&1\end{pmatrix}.
\tag{202.15}

The four identities

\[
AB=0,
\quad Ah_0=I_2,
\quad h_0A+Bh_1=I_3,
\quad h_1B=I_1
\tag{202.16}

all hold over (mathbb Z).  Hence the kernel is contractible.  The cone ranks
are `(3,7,5,1)` and its homology vanishes.  Seven direct copies recover the
complete Work-199 EML ranks exactly.

At (u=1,du=1), the independent bound is (e+1), the diagonal magnitude is
(e-1), and the exact gap is again two.

## 6. The theorem

The typed diagonal occurrence-fold theorem requires:

1. a declared domain for (H);
2. an exact diagonal identifying only the named occurrence;
3. shared semantics defined as (H\circ\Delta);
4. both tangent contributions at the same guarded point;
5. a declared seminorm for the error comparison; and
6. a degreewise-surjective chain fold with an explicitly contracted integral
   kernel.

It concludes:

1. equality of shared and diagonal-restricted occurrence values;
2. tangent pullback by addition of occurrence contributions;
3. the norm bound (202.5);
4. acyclic kernels and cones, hence homology preservation, for the two
   declared chain instances; and
5. pointwise lift under finite observation and bijective reindexing.

Both independent sectors meet every hypothesis.  This is one theorem with two
instances, not an identification of polynomial and EML carriers.

## 7. Lazy symbolic lift

The single schema is

\[
\operatorname{Map}_{i<N}
\bigl(H_i\circ\Delta_i, dH_i, h_i\bigr),
\tag{202.17}

where (h_i) denotes the supplied local kernel contraction.  It lifts only:

* semantic diagonal equality;
* tangent addition;
* the declared-norm triangle bound; and
* the block-diagonal direct sum of the integral contractions.

Four finite observations are tested.  Two live in ambient families of size
(10^{12}), yet each materializes only three local units.  The observed
factor source ranks are `(12,9)` and the observed EML source ranks are
`(15,15,3)`.  All block contraction identities replay with zero failures.
No ambient position is enumerated.

Across all permutations through (N=4), 238 pointwise typed reindexing checks
pass.  Reindexing transports guards, occurrence tokens, and chain blocks
together.  Eleven additional trillion-scale observation checks also pass.

The lift is a disjoint pointwise direct sum.  It does not add cross-index
incidence.

## 8. What was deliberately not lifted

The following Work-200 readings did not survive as representation-independent
laws and remain excluded:

* either cost-model winner;
* metric isometry;
* Hodge trace or spectrum;
* curvature;
* complex branch monodromy;
* proof-cell constructors; and
* the HDAG discrete fold as a quasi-isomorphism.

Likewise, the triangle bound is not declared to be an exact error semantics,
and safe-real EML is not extended through (u=0) or into an analytic sheaf.

## 9. Formal verification

[DiagonalOccurrenceFold.lean](env-lean/EnvLean/DiagonalOccurrenceFold.lean)
contains twelve named declarations and no `sorry`, axiom, unsafe escape, or
native decision shortcut.  The release gate compiles it independently with
warnings treated as errors.  The root `EnvLean` module imports the new file.

The executable additionally checks the symbolic identities, both exact
integer contractions, Work-199 aggregate compatibility, lazy observations,
reindexing, formal hashes, and fifteen focused mutations.

The report identifier is

```text
Coh_poly/work202-diagonal-occurrence-fold/v1
```

with digest

```text
c5a8d76ebcf9b8d99f2cff13ed3da03225010ac7ca2e17dcc812ec9e0c8a29c9
```

Work 203 must now reconstruct the theorem independently and test whether any
hypothesis was silently weakened while moving between the two sectors.
