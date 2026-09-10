# Filtered, continuous, and pro observer comparison

Status: native calculations with source-guarded categorical comparisons.
Date: 2026-09-10.

## 1. Rees-filtered Hochschild homology with marked coefficients

Let `R=Q[t]_(t)` and

\[
 Q_{\mathbf a}=\bigoplus_i R/(t^{a_i}).
\]

Regard this as a symmetric `R`-bimodule and retain its intrinsic filtration
`F^j=t^jQ_a`. Hochschild degree zero with coefficients is

\[
 HH_0(R;Q_{\mathbf a})
 =Q_{\mathbf a}/\langle rq-qr\rangle
 \cong Q_{\mathbf a},                                      \tag{116.31}
\]

because `R` is commutative and the two actions agree. Consequently

\[
 \dim_{\mathbb Q}F^j/F^{j+1}
   =\#\{i:a_i>j\}.                                        \tag{116.32}
\]

This is a **Rees-filtered HH0 coefficient observer**: its layer dimensions
are the conjugate partition of the Smith multiset and therefore recover that
multiset exactly. The marking and filtration are part of the input. This does
not say that unpointed `HH(R)`, `THH(Perf(R))`, or a genericized exterior
algebra remembers `a`; all of those have forgotten the selected integral
coefficient object before observation. Nor is a higher coefficiented THH or
cyclotomic calculation inferred from (116.31).

## 2. Fitting and Rees profiles are equivalent finite encodings

Write the exponents increasingly as

\[
 b_1\leq\cdots\leq b_r.
\]

For the diagonal presentation, if `v_k` is the valuation of
`Fitt_k(Q_a)`, then

\[
 v_k=\sum_{i=1}^{r-k}b_i\quad(0\leq k<r),\qquad v_r=0.
                                                               \tag{116.33}
\]

Successive differences of the reversed list recover every `b_i`. Conversely,
the layer profile `h_j=#\{i:b_i>j\}` recovers the multiset through

\[
 b_i=\#\{j\geq0:h_j\geq r-i+1\}.                            \tag{116.34}
\]

Thus the full Fitting profile and the full Rees-layer profile have the same
resolution. They are not the same structure: Fitting ideals are
multiplicative presentation invariants, whereas the Rees object retains an
actual filtered module and its nonsplit `t`-action. Passing either one to the
determinant valuation keeps only `sum b_i`.

## 3. Continuous K is a reconstruction theorem, not an object detector

Kim's formal-gluing theorem supplies limit diagrams for continuous K on its
source-licensed categorical square. That square reconstructs an invariant of
the ambient formal geometry. For two Smith flags in the same ambient category,
the unpointed diagram is literally the same input; it cannot distinguish the
flags because no marked quotient or endomorphism has been supplied.

If the quotient is first inserted as a marked object, its supported `K_0`
class is

\[
 [Q_{\mathbf a}]=(\sum_i a_i)[\mathbb Q],                    \tag{116.35}
\]

which separates total length but still collides on `(1,3)` and `(2,2)`.
The exact object and Rees flag separate them. Hence **continuous-K marked
object blindness** here is an input-resolution statement, not a theorem that
all possible pointed K constructions must be blind and not a denial of Kim's
reconstruction result.

## 4. The conductor tower keeps genuinely pro information

For the nodal normalization

\[
 A=\mathbb Q[x,y]/(xy)\longrightarrow
 N=\mathbb Q[x]\times\mathbb Q[y],
\]

the conductor powers are

\[
 I^r=(x^r,y^r)\cong (x^r)\times(y^r)=J^r.                    \tag{116.36}
\]

The finite quotients remain different:

\[
 \dim_{\mathbb Q}A/I^r=2r-1,
 \qquad \dim_{\mathbb Q}N/J^r=2r.                           \tag{116.37}
\]

Morrow's hypotheses therefore identify the licensed *relative pro systems*,
not the individual quotient rings. The stages `r=1,...,6` give a stable
one-dimensional quotient gap while the maps of conductor powers remain
isomorphisms. This **conductor finite-stage panel** records exactly why the
tower, rather than one stage, is the theorem's natural input.

## 5. Pro-excision and Land--Tamme repair are complementary

On the same nodal branch square, Land--Tamme replaces the nonexcisive corner
by a derived repair whose underlying derived tensor has

\[
 \operatorname{Tor}_0=\mathbb Q,
 \quad \operatorname{Tor}_{2j}=\mathbb Q\ (j\geq1),
 \quad \operatorname{Tor}_{2j+1}=0.                          \tag{116.38}
\]

Morrow instead retains the inverse system of all infinitesimal conductor
thickenings. The first resolves a square in derived homological degree; the
second resolves it along formal stage. A truncating invariant can erase the
positive even Tor tail while the pro comparison remains meaningful. No
source proves that these two repairs are equal, that their limits commute, or
that the Land--Tamme repair map is a Blumberg--Mandell localization pair.

The useful relation is therefore a two-axis grid:

```text
homological degree:   Land--Tamme repair / Tor tail
formal stage:         Morrow conductor pro tower
```

Their coexistence suggests a future bivariate receiver, but does not
manufacture one.

## Theorem 116.E

For the higher-rank Smith laboratory, observer strength is controlled by the
typed input rather than by the sophistication of the invariant's name.

1. Marked Rees-filtered `HH_0(R;Q_a)` and the full Fitting profile both
   recover the elementary-divisor multiset.
2. The exact filtered object additionally retains extension action, while a
   port marking retains the ordered vector.
3. Determinant and supported `K_0` retain only total valuation; unpointed
   `THH`, `TC`, and continuous K of the fixed ambient category have resolution
   zero with respect to the chosen Smith flag.
4. The conductor pro tower and the Land--Tamme repair retain orthogonal
   formal-stage and homological-degree information and are not identified.

This produces an **observer-resolution theorem**, not a universal hierarchy
of invariants. Changing the input—for example by adding a coefficient object,
a point, or a filtration—can change the resolution.

> **Freeze evidence, not ontology.**
