# Theory 116 -- Higher-Rank Formal-Local Excess and Relative Factorization

Status: scoped theorem synthesis; independent capstone pending. Date:
2026-09-10. Works 2959--3014.

## 1. Governing result

Theory 115 turned one coefficient into a lattice quotient and exact history.
Theory 116 proves the higher-rank and presentation-sensitive form:

\[
\boxed{
\text{excess is a marked relative presentation whose quotient, filtration,
localization, and factorization are distinct observer resolutions.}}
                                                               \tag{116.41}
\]

This is not an assertion that all observers coincide. It specifies the
lossless carrier and the legal adapters by which each observer sees a face of
it.

## 2. Theorem 116.A -- higher-rank index and history

For `R=Q[t]_(t)` and

\[
 L_{\mathbf a}=\operatorname{diag}(t^{a_1},\ldots,t^{a_r})R^r\subset R^r,
\]

the quotient is `Q_a=direct-sum_i R/(t^{a_i})`. The full Fitting valuations
and the Rees layer dimensions

\[
 v_t(\operatorname{Fitt}_k Q_a)=\sum_{i=1}^{r-k}b_i,
 \qquad h_j=\#\{i:b_i>j\},                           \tag{116.42}
\]

each recover the sorted Smith multiset `b_1<=...<=b_r`. Nilpotent `t`-action
retains the nonsplit extension history; marked ports retain the ordered
vector. Determinant, length, and supported K0 keep only `sum a_i`.

The pairs `(1,3)`/`(2,2)` and the three rank-three partitions of six prove
strict loss. Even total length plus squared Euclidean coweight is incomplete:
`(1,4,4)` and `(2,2,5)` both give `(9,33)`.

Two disjoint redundant-potential blocks over `Q[t,u,x,y,p,q]` carry
independent `t^2` and `u^2` rank-skipping boundaries. Their torsion Fitting
profile is

\[
 \operatorname{Fitt}_0=(t^2u^2),\quad
 \operatorname{Fitt}_1=(t^2,u^2),\quad
 \operatorname{Fitt}_2=R.                            \tag{116.43}
\]

This is a two-dimensional Fitting/divisor theorem, not a PID Smith theorem.

## 3. Theorem 116.B -- categorical localization

Toën graph bimodules correctly type extension of scalars and compose by
derived tensor. The source-native stable sequence

\[
 \operatorname{Perf}_{(t)}(R)\longrightarrow\operatorname{Perf}(R)
 \longrightarrow\operatorname{Perf}(\mathbb Q(t))             \tag{116.44}
\]

satisfies the thick-kernel and quotient-cofinality gates. Blumberg--Mandell
therefore supplies the corresponding THH, TR, and TC localization cofibers.

Every nonzero `R/(t^m)` thickly generates the same supported category.
Consequently these unpointed ambient invariants cannot distinguish selected
Smith flags. In contrast, the generic exterior augmentation has zero object
kernel and is nonfull, so it is not a Verdier localization. Land--Tamme
relative THH is licensed for its repair square, but the repair map is not
thereby a Blumberg--Mandell localization pair.

## 4. Theorems 116.C and 116.D -- formal receiver and factorization

### Theorem 116.C -- formal receiver and presentation loss

Set

\[
 B_2=\mathbb Q[t,x,y]/(x^2,xy-ty^2),\qquad B_3=B_2/(y^3).
\]

The first two equations form a regular sequence over the total base. The
identity

\[
 (x+ty)(xy-ty^2)=x^2y-t^2y^3                      \tag{116.45}
\]

and the quotient witness `x -> ty` in
`Q[t,y]/(t^2y^2)` prove that `y^3` has exact base-annihilator order two.
Thus

\[
0\to\operatorname{Ann}_{B_2}(y^3)\to B_2
 \xrightarrow{y^3}B_2\to B_3\to0                  \tag{116.46}
\]

is the intrinsic relative receiver. Its image `J=(y^3)` is coherent,
formally supported, generically zero, and completion-visible. The generic
augmentation bar has one copy of `B_F` in every Tor degree, so it requires an
almost-perfect/presentable receiver rather than `Perf`.

### Theorem 116.D -- relative factorization through the envelope

Chen's explicit factorization square for `(x,x)` and `(y,x-ty)` has marked
total-cokernel `Q[t]`. Burke--Walker supplies a projective chart for the same
two-equation CI receiver. The wall is crossed only compositionally:

```text
factor the CI envelope B2
  -> attach y^3 as a relative Koszul cell
  -> retain Ann(y^3), J, B3, and the generic exterior direction.
```

No three-potential regular sequence, uniform non-CI matrix-factorization
theorem, Tu integral cobar model, or singular-quotient formal gluing is
inferred.

## 5. Theorem 116.E -- observer resolution

For symmetric marked coefficients,

\[
 HH_0(R;Q_{\mathbf a})=Q_{\mathbf a},               \tag{116.47}
\]

and its retained t-adic/Rees filtration recovers the Smith partition. This
has the same finite resolution as the full Fitting profile, although the
filtered object keeps more structure. Supported K0 and determinant recover
only total valuation; unpointed ambient THH/TC and continuous K receive no
selected flag at all.

The nodal conductor tower and Land--Tamme repair are orthogonal. The former
resolves infinitesimal stage; the latter resolves homological degree and has
positive even Tor. They are not identified and their limits are not
interchanged.

## 6. Theorem 116.F -- reflective compression

Answer-blind search enumerated 160 typed routes from H1--H20 over the frozen
deck and immutable parent grammar. Native adjudication preserved every open,
negative, and separating result. It promoted exactly two macros:

```text
ObserveSmithViaFilteredCoefficients
FactorWallThroughCIEnvelope.
```

The attractive pro/derived bivariate receiver remained a candidate because
no comparison theorem was proved. Reflection compressed validated reasoning;
it did not certify itself.

## 7. Consequences for the unified project

- **Poly** upgrades scalar coefficients to Fitting/Rees profiles and marked
  boundary attachments.
- **Factorization** gains a valid relative route through a CI envelope.
- **Fold** gains exits whose precise quotient, history, and presentation loss
  are calculable.
- **ETP** carries independent multiparameter rank-skipping boundaries.
- **Object-per-relative-dimension** acquires concrete equation, quotient,
  history, comparison, and coherence ranks.
- **Work2** contributes exact histories, stable cofibers, formal support, and
  pro towers.
- **EML** gains a coefficient-first integral adapter, but no analytic theorem
  is attributed to it.
- **Metrics** become typed shadows of coweight data; scalar collisions expose
  their first loss.

The common principle is now operational:

\[
 \text{retain the defect as a marked object before applying a lossy
 observer or crossing a presentation wall}.                        \tag{116.48}
\]

## 8. Retained frontier

Still open are pointed cyclotomic recovery of Smith data, a formal singular-
quotient gluing theorem, a general non-CI factorization receiver, a
bifiltered multiparameter Hochschild theory, a pointed continuous-K
resolution theorem, the pro/derived bivariate comparison, an integral Tu
receiver, and adelic globalization. These are stored atlas frontiers rather
than implied corollaries.

> **Freeze evidence, not ontology.**
