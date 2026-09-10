# Bifiltered normal-crossing excess and a replacement for Smith form

Status: native family theorem.
Date: 2026-09-11.

## 1. The genuine bifiltration

Let \(S=\mathbb Q[t,u]_{(t,u)}\). For an \(S\)-module \(M\), retain

\[
F^{i,j}M=t^iu^jM,\qquad
\operatorname{gr}^{i,j}M=
\frac{t^iu^jM}{t^{i+1}u^jM+t^iu^{j+1}M}.                  \tag{117.29}
\]

This is not a one-dimensional filtration with a renamed index. Multiplication
by \(t\) and \(u\) gives two independent incidence directions.

For positive integers \(a,b\), compare

\[
M_{\mathrm{split}}=S/(t^a)\oplus S/(u^b),\qquad
M_{\mathrm{coupled}}=S/(t^au^b).                           \tag{117.30}
\]

Their bigraded dimensions are

\[
\begin{aligned}
\dim\operatorname{gr}^{i,j}M_{\mathrm{split}}
 &=\mathbf1_{i<a}+\mathbf1_{j<b},\\
\dim\operatorname{gr}^{i,j}M_{\mathrm{coupled}}
 &=1-\mathbf1_{i\geq a,\ j\geq b}.                         \tag{117.31}
\end{aligned}
\]

The split object is the sum of a horizontal and a vertical strip, with
multiplicity two on their overlap. The coupled object is one sheet with the
northeast quadrant removed.

Their Hilbert series are

\[
\begin{aligned}
H_{\mathrm{split}}(p,q)
 &=\frac{1-p^a}{(1-p)(1-q)}
   +\frac{1-q^b}{(1-q)(1-p)},\\
H_{\mathrm{coupled}}(p,q)
 &=\frac{1-p^aq^b}{(1-p)(1-q)}.                            \tag{117.32}
\end{aligned}
\]

## 2. Divisor observers collide

Both modules have the same zeroth Fitting ideal

\[
\operatorname{Fitt}_0=(t^au^b)
\]

and the same height-one restrictions: length \(a\) at \((t)\) and length
\(b\) at \((u)\). Thus their determinant divisor is

\[
a[t]+b[u].                                                  \tag{117.33}
\]

They differ at the next resolution:

\[
\operatorname{Fitt}_1(M_{\mathrm{split}})=(t^a,u^b),
\qquad
\operatorname{Fitt}_1(M_{\mathrm{coupled}})=S.              \tag{117.34}
\]

The same codimension-one divisor can therefore arise from independent branch
objects or a single coupled object. Divisor data alone forgets incidence.

## 3. The codimension-two residual is canonical

Because \(t,u\) are regular relatively prime parameters,

\[
(t^a)\cap(u^b)=(t^au^b).
\]

The standard ideal square gives the exact sequence

\[
\boxed{
0\to S/(t^au^b)
\xrightarrow{\Delta}
S/(t^a)\oplus S/(u^b)
\xrightarrow{(r,s)\mapsto r-s}
S/(t^a,u^b)\to0.}                                         \tag{117.35}
\]

Set \(C_{a,b}=S/(t^a,u^b)\). It is supported in codimension two,
has length \(ab\), and its associated bigraded support is the
\(a\)-by-\(b\) rectangle:

\[
\dim\operatorname{gr}^{i,j}C_{a,b}
=\mathbf1_{i<a,\ j<b},\qquad
H_C(p,q)=\frac{(1-p^a)(1-q^b)}{(1-p)(1-q)}.                \tag{117.36}
\]

The filtration maps in (117.35) are strict for the monomial bifiltration, so

\[
H_{\mathrm{split}}=H_{\mathrm{coupled}}+H_C.               \tag{117.37}
\]

Moreover

\[
\operatorname{Fitt}_0(C_{a,b})
=(t^a,u^b)=\operatorname{Fitt}_1(M_{\mathrm{split}}).       \tag{117.38}
\]

The higher Fitting ideal has become the support ideal of an actual
codimension-two excess object.

## 4. Why ordinary Smith form fails

Already the residue field
\(\mathbb Q=S/(t,u)\) has presentation
\(S^2\xrightarrow{[t\ u]}S\). If this row could be reduced by invertible
operations to \([d\ 0]\), then \((t,u)=(d)\) would be principal. In the
two-dimensional regular local UFD, a common divisor of \(t\) and \(u\) is a
unit, while \((t,u)\) is proper. This is impossible.

There is therefore no Smith diagonalization for arbitrary finite
presentations over \(S\). The positive replacement on the named
normal-crossing class is not one exponent list but the packet

\[
\boxed{
\bigl(a[t]+b[u],\ C_{a,b},\
0\to M_{\mathrm{coupled}}\to M_{\mathrm{split}}\to C_{a,b}\to0
\bigr).}                                                   \tag{117.39}
\]

It retains branch multiplicities, their intersection, and how the separate
and coupled realizations differ. No completeness claim is made for arbitrary
two-dimensional modules.

## 5. Object per relative dimension and metric shadows

Equation (117.39) places branch multiplicities on codimension-one objects,
the rectangle \(C_{a,b}\) on their codimension-two incidence, and the
extension itself one categorical rank higher.

If branch labels are forgotten, the scalar perimeter \(a+b\) alone collides.
Adding the intersection area \(ab\) recovers the unordered pair
\(\{a,b\}\) as the roots of

\[
z^2-(a+b)z+ab.                                             \tag{117.40}
\]

Thus a metric-style area is the codimension-two elementary symmetric shadow
missing from total codimension-one length.

## 6. Factorization and fold contact

Theory 116 constructed two independent redundant-potential blocks carrying
\(t^a\) and \(u^b\) attachments. Their direct receiver is
\(M_{\mathrm{split}}\). The coupled coefficient \(t^au^b\) gives
\(M_{\mathrm{coupled}}\). Sequence (117.35) is their exact adapter:

```text
coupled branch object
  -> two independently attached branch objects
  -> their disagreement on the codimension-two overlap.
```

The fold is lossless only when its residual \(C_{a,b}\) and extension are
retained. Projecting to the determinant divisor makes the arrangements
identical.

## Theorem 117.D -- normal-crossing excess packet

For every \(a,b>0\), split and coupled two-parameter defects have the same
height-one divisor but differ by the canonical codimension-two residual
\(C_{a,b}\). Full Fitting data, bifiltered geometry, and the exact sequence
(117.35) all recover this difference. The residual's rectangle has area
\(ab\), and together with total boundary multiplicity \(a+b\) recovers the
unlabelled exponent pair.

This gives a finite, geometric, object-per-relative-dimension replacement
for Smith data on a normal-crossing family. It simultaneously connects the
poly/Fitting, ETP multiparameter, fold, factorization, and metric lineages.

> **Freeze evidence, not ontology.**
