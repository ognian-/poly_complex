# Higher-rank Smith flags and exact histories

Status: native theorem development. Date: 2026-09-10.

## 1. Smith flag construction

Let `R=Q[t]_(t)` and let `a=(a_1,...,a_r)` be a tuple of nonnegative
integers. The marked diagonal inclusion

\[
 L_a=\bigoplus_i t^{a_i}Re_i\subset L_0=R^r
\]

has supported quotient

\[
 Q_a=L_0/L_a\cong\bigoplus_i R/(t^{a_i})\,\bar e_i. \tag{116.1}
\]

This is the **Smith flag construction**. With the ports forgotten, Smith
normal-form uniqueness retains the sorted multiset of exponents. With ports
marked, their ordered vector is additional incidence data.

The generic quotient is zero. If every exponent is positive, the reduced
special fibre has dimension `r`, independently of the exponent sizes. Its
length, determinant valuation, and supported K-class are all

\[
 \ell_R(Q_a)=\sum_i a_i,
 \qquad v_t(\det D_a)=\sum_i a_i,
 \qquad [Q_a]=\Bigl(\sum_i a_i\Bigr)[\mathbb Q]. \tag{116.2}
\]

## 2. Full Fitting profile

Write the exponents in ascending order. From the diagonal presentation,

\[
 v_t(\operatorname{Fitt}_j Q_a)
 =\sum_{i=1}^{r-j}a_i\qquad(0\le j<r). \tag{116.3}
\]

The successive differences recover the exponents in reverse order. Hence the
**full Fitting profile recovers** the unmarked Smith multiset, not merely the
determinant `Fitt_0`.

For example,

| Smith type | `Fitt_0` order | `Fitt_1` order | length |
|---|---:|---:|---:|
| `(1,3)` | 4 | 1 | 4 |
| `(2,2)` | 4 | 2 | 4 |

This is the first strict separator in the equal-determinant rank-two panel.
The determinant and K_0 collision is genuine.

## 3. Rees layers are the conjugate partition

The t-adic filtration has layers

\[
 h_j(a)=\dim_{\mathbb Q}t^jQ_a/t^{j+1}Q_a
       =\#\{i:a_i>j\}.                                \tag{116.4}
\]

Thus the **Rees layer profile** `(h_0,h_1,...)` is the conjugate partition of
the Smith multiset and recovers it exactly. Its sum is the total length.

| Smith type | layer profile |
|---|---|
| `(1,3)` | `(2,1,1)` |
| `(2,2)` | `(2,2)` |
| `(1,1,4)` | `(3,1,1,1)` |
| `(1,2,3)` | `(3,2,1)` |
| `(2,2,2)` | `(3,3)` |

The canonical filtration is an exact S-history in the exact category of
finite-length `R`-modules. Multiplication by `t` is a direct sum of nilpotent
Jordan blocks of sizes `a_i`; its power-rank sequence is

\[
 \operatorname{rank}(t^j|Q_a)=\sum_i\max(a_i-j,0).     \tag{116.5}
\]

This **exact S-history** therefore retains the same unmarked partition and,
with block labels, its attachment to the original ports.

## 4. Extension-history separator

The short exact sequence

\[
 0\to tR/t^2R\to R/t^2R\to R/tR\to0                 \tag{116.6}
\]

is nonsplit: multiplication by `t` has rank one on its middle term. The split
module `Q direct-sum Q` has the same two composition factors and the same K0
class but zero t-action. Thus exact history is stronger than a list of
composition factors or an associated K-class.

## 5. Marked/unmarked separator and geometric shadows

The flags `(1,3)` and `(3,1)` are in the same Weyl orbit. They have isomorphic
unmarked quotients, equal Fitting and Rees profiles, and the same affine-
Grassmannian coweight modulo permutation. They differ as flags with ordered
ports. This **marked/unmarked separator** prevents a quotient isomorphism from
being promoted to an attachment-preserving equivalence.

The geometric lattice observers form a strict ladder:

```text
marked apartment coordinate
  -> Weyl-orbit coweight
  -> full Fitting/Rees profile
  -> metric norms and determinant distance
  -> reduced support.
```

The full coweight is complete for the unmarked DVR relative position. Scalar
metric shadows need not be. For example, `(1,4,4)` and `(2,2,5)` both have
total length nine and squared Euclidean norm `33`, while their Smith and layer
profiles differ. Metric normalization and markings must therefore remain
typed.

## 6. Direct-sum composition

Block sum unions the Smith multisets. Length, determinant order, supported
K-class, layer dimensions, and ranks of powers of `t` add pointwise. Sorting
forgets block order; a marked direct sum retains which exact history came from
which input region. Fitting ideals compose by the minors of the block diagonal
presentation rather than by a single scalar invariant.

## 7. Two-parameter redundant-potential family

Over

\[
 A=\mathbb Q[t,u,x,y,p,q]
\]

take

\[
 (x^2,xy-ty^2,y^3,p^2,pq-uq^2,q^3).                 \tag{116.7}
\]

The two disjoint Theory-114 blocks have four closed syzygies

\[
\begin{aligned}
 s_1&=(0,y^2,ty-x;0,0,0),\\
 s_2&=(-y,x+ty,t^2;0,0,0),\\
 s_3&=(0,0,0;0,q^2,uq-p),\\
 s_4&=(0,0,0;-q,p+uq,u^2).
\end{aligned}                                         \tag{116.8}
\]

They satisfy the two independent rank-skipping boundary identities

\[
 b_{12}=t^2s_1+(x-ty)s_2,
 \qquad b_{45}=u^2s_3+(p-uq)s_4.                      \tag{116.9}
\]

On the marked section `x=y=p=q=0`, the block presentation gives

\[
 H_1|_S\cong R/(t^2)\{s_1\}\oplus R\{s_2\}
 \oplus R/(u^2)\{s_3\}\oplus R\{s_4\}.             \tag{116.10}
\]

For the torsion part,

\[
 \operatorname{Fitt}_0=(t^2u^2),\qquad
 \operatorname{Fitt}_1=(t^2,u^2),\qquad
 \operatorname{Fitt}_2=R.                            \tag{116.11}
\]

The height-one lengths are two at both `(t)` and `(u)`. The product divisor
alone forgets that the two residuals attach to different Koszul blocks;
`Fitt_1`, the two boundaries, and the markings retain that separation. Since
the base is two-dimensional, this is a divisor/codimension-two theorem, not a
Smith theorem over a PID.

## Theorem 116.A

Higher-rank categorical excess over the DVR is a marked Smith flag. Its
supported quotient, full Fitting profile, Rees layer profile, nilpotent action,
exact history, coweight, determinant, K-class, and support are successive
observer resolutions. The first two profiles recover the unmarked elementary-
divisor multiset; exact action distinguishes nonsplit history; markings retain
ordered attachment. The two-parameter family proves that independent
redundant-potential defects compose as a Fitting profile and two rank-skipping
boundaries rather than one scalar coefficient.

> **Freeze evidence, not ontology.**
