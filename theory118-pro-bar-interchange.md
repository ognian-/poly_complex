# Bounded pro-interchange and noncompact wall history

Status: native bounded theorem and an explicit filtered noncompact receiver.
Date: 2026-09-11.

## 1. A nonconstant Tor tower

Let

\[
A=\mathbb Q[t],\qquad M_r=A/(t^r),\qquad N=A/(t^2),
\tag{118.45}
\]

with quotient transitions (M_{r+1}\to M_r).  Resolve (M_r) by
([A\xrightarrow{t^r}A]).  Then

\[
C_r=M_r\otimes_A^{\mathbb L}N
\simeq[N\xrightarrow{t^r}N]                               \tag{118.46}
\]

in homological degrees one and zero.  The chain map covering
(M_{r+1}\to M_r) is

\[
f_{r+1,r}^0=1_N,\qquad f_{r+1,r}^1=t,                     \tag{118.47}
\]

because (t^r t=t^{r+1}).  The tower is therefore genuinely nonconstant at
chain level.

Its homology is

\[
\begin{array}{c|cc}
&H_0&H_1\\\hline
r=1&A/(t)&tN\cong A/(t)\\
r\ge2&N&N.
\end{array}                                                \tag{118.48}
\]

On (H_0), the transition from stage two to one is the quotient
(N\to N/tN), and all later maps are identities.  On (H_1), every
transition is multiplication by (t).  For a fixed target stage, images in
(H_1) have ranks (2,1,0,0,\ldots) (or (1,1,0,\ldots) at stage one), so
they stabilize at zero.  Hence both homology towers are Mittag--Leffler and

\[
\varprojlim H_0(C_r)=N,\qquad
\varprojlim H_1(C_r)=0,\qquad
\varprojlim{}^1H_i(C_r)=0.                                \tag{118.49}
\]

## 2. The positive bounded interchange

Harper--Hess record the natural Milnor sequence for a tower of chain
complexes:

\[
0\to\varprojlim{}^1H_{i+1}(C_r)
\to H_i(\operatorname{holim}_r C_r)
\to\varprojlim H_i(C_r)\to0.                              \tag{118.50}
\]

Equations (118.48)--(118.49) therefore give

\[
H_0(\operatorname{holim}C_r)=N,
\qquad H_i(\operatorname{holim}C_r)=0\quad(i\ne0).         \tag{118.51}
\]

On the other side,

\[
\operatorname{holim}_rM_r\simeq\widehat A=\mathbb Q[[t]].
\tag{118.52}
\]

The Noetherian completion (widehat A) is flat over (A), and the perfect
complex (N) is dualizable.  Thus

\[
(\operatorname{holim}_rM_r)\otimes_A^{\mathbb L}N
\xrightarrow{\sim}
\operatorname{holim}_r(M_r\otimes_A^{\mathbb L}N)
\simeq N.                                                  \tag{118.53}
\]

This is a positive, nonconstant comparison.  It uses uniform amplitude
([0,1]), explicit transition maps, Mittag--Leffler homology, a perfect
coefficient, and the weakly proregular principal ideal ((t)).

## 3. The unbounded falsifier remains sharp

For

\[
V_{r,n}=\begin{cases}\mathbb Q,&0\le n\le r,\\0,&n>r,
\end{cases}
\tag{118.54}
\]

with projection transitions, every row tower is surjective, but

\[
\varprojlim_r\bigoplus_nV_{r,n}=\prod_n\mathbb Q,
\qquad
\bigoplus_n\varprojlim_rV_{r,n}=\bigoplus_n\mathbb Q.      \tag{118.55}
\]

The residual is the nonzero quotient
(prod_n\mathbb Q/\bigoplus_n\mathbb Q).  Thus the bounded theorem is not
extended by deleting its uniform-amplitude guard.  This control is used as a
falsifier, not as a requirement to replay earlier work.

## 4. The canonical bar and its honest receiver

Return to

\[
B_2=\mathbb Q[t,x,y]/(x^2,xy-ty^2),
\quad B_3=B_2/(y^3),
\quad\varepsilon:B_2\to B_3.                              \tag{118.56}
\]

Over the ground field (mathbb Q), the standard one-sided simplicial bar
resolution has

\[
\operatorname{Bar}^{\mathrm{std}}_n(\varepsilon)
=B_2^{\otimes_{\mathbb Q}(n+1)}\otimes_{\mathbb Q}B_3,     \tag{118.57}
\]

with adjacent multiplication faces, the final (B_2)-action on (B_3),
and unit degeneracies.  Its geometric realization is (B_3) as a left
(B_2)-module.

The receiver is the presentable category

\[
\operatorname{Fil}_{\mathbb N}D(B_2)
=\operatorname{Fun}(\mathbb N,D(\operatorname{Mod}B_2)),  \tag{118.58}
\]

whose object is the skeletal diagram

\[
\operatorname{sk}_0\operatorname{Bar}\to
\operatorname{sk}_1\operatorname{Bar}\to\cdots.           \tag{118.59}
\]

Its colimit exists and maps by augmentation to (B_3).  The filtered object
retains the stage maps; applying `colim` forgets that history and returns only
(B_3).

There is a real compactness cost.  As a left (B_2)-module, already
(B_2\otimes_{\mathbb Q}B_3) is free of infinite rank because (B_3) is
infinite-dimensional over (mathbb Q).  Hence the canonical bar stages are
not perfect compact objects and do not lie in the finite coherent DG
microreceiver merely because the simplicial degree is finite.

## 5. Compact finite stages require a chosen finite-type resolution

The noetherian ring (B_2) admits a finite-rank free resolution
(P_\infty\to B_3), built recursively from finite generating sets of
syzygies.  Its first nontrivial part is forced by the wall calculation:

\[
\cdots\to F_3\to B_2^2
\xrightarrow{(t^2,\,x-ty)}B_2
\xrightarrow{y^3}B_2\to B_3\to0.                          \tag{118.60}
\]

The two composites vanish because

\[
\operatorname{Ann}_{B_2}(y^3)=(t^2,x-ty).                 \tag{118.61}
\]

At each subsequent stage choose a finite ordered generating set of the next
syzygy module.  Noetherianity makes this recursion possible, but the choices
are retained as a presentation debt.

The brutal finite stages (P_{\le N}) are bounded finite-free complexes,
hence perfect.  Their split inclusions form a filtered diagram and

\[
\operatorname*{hocolim}_NP_{\le N}simeq P_\infty\simeq B_3
\quad\text{in }D(B_2).                                    \tag{118.62}
\]

Since (B_3) is nonperfect, this colimit is noncompact even though every
stage is compact.  It cannot terminate: a finite termination would give
(B_3) finite projective dimension, contradicting the local depth and
Auslander--Buchsbaum calculation of Theory 117.

The standard bar and (P_\infty) are projective resolutions of the same
module, so comparison maps lifting (1_{B_3}) exist and are homotopy
equivalences after forgetting filtrations.  There is no canonical
stage-preserving identification of their two filtrations: the standard bar
is functorial but noncompact, while the finite-type model has compact stages
but chosen syzygy generators.

## 6. A new continuity obstruction

Every (P_{\le N}) vanishes in the singular quotient because it is perfect,
whereas the colimit object (B_3) is nonzero and satisfies

\[
B_3\simeq\operatorname{Ann}(y^3)[2]                       \tag{118.63}
\]

there.  Consequently the finite singular DG quotient cannot be extended as a
filtered-colimit-preserving observer of (118.62): stagewise zeros would have
to map to a nonzero colimit.  This is the exact compactness/continuity
residual, not evidence that (118.62) fails in the presentable derived
receiver.

BGT likewise distinguish localizing invariants that preserve filtered
colimits from `TC`, which does not do so in general.  A cyclotomic observation
of the noncompact bar therefore requires its own continuity theorem.

## 7. What the combined wall packet retains

The first finite-type syzygy already exposes both generators in (118.61):

* derived or formal (t)-completion sees the (t^2) leg;
* zero-fibre factorization parity sees the (x-ty) leg;
* the singular quotient sees the two-shift relation (118.63);
* the filtered resolution sees their attachment and every later syzygy;
* the underlying colimit sees only (B_3).

These form a jointly separating span in distinct receiver categories.  They
are not asserted equivalent.  The presentable filtered receiver realizes the
missing noncompact object; coderived and formal receivers remain optional
comparison targets subject to their native compactness and base-change
hypotheses.

## Theorem 118.D -- bounded interchange and filtered wall realization

1. The nonconstant tower (118.46)--(118.47) satisfies the comparison
   equivalence (118.53); its Milnor residual vanishes for computed reasons.
2. The unbounded triangular realization retains the nonzero residual
   (prod/\bigoplus), so no universal interchange follows.
3. The standard infinite bar is a canonical object of the presentable
   filtered category (118.58), but its stages are noncompact.
4. A chosen finite-type resolution has compact stages, begins with the full
   annihilator attachment (118.60), and has noncompact colimit (B_3).
5. Forgetting filtration collapses either history to (B_3), while the
   finite singular quotient cannot observe the colimit continuously.

This resolves the noncompact-home question while retaining the precise trade
between functoriality, compact stages, and selected presentation memory.

> **Freeze evidence, not ontology.**
