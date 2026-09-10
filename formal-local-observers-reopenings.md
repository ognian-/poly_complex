# Formal-local observers, exact histories, and bounded reopenings

Status: source-guarded theorem with native finite calculations. Date:
2026-09-10.

## 1. A variance-safe observer table

The formal-local carrier does not admit a single undifferentiated notion of
"applying an invariant." Each observer has a domain, variance, and definite
loss profile.

| observer | typed input | variance or construction | retained datum | known loss |
|---|---|---|---|---|
| lattice quotient | marked inclusion `L_int -> L_norm` | cokernel in `Coh_Z(X)` | the object `R/(t^m)` | requires a lattice pair and marking |
| relative Tate index | relative Sato simplex | functor to `S(Coh_Z(X))`, then K-theory | length `m` in supported G-theory | `K_0` forgets the extension shape |
| Fitting/determinant divisor | finitely presented torsion module | objectwise multiplicative invariant | divisor `m[t=0]` | not a generic-fibre observer |
| Hochschild homology | dg algebra or dg category and a covariant map | covariant/localizing in its licensed setting | generic exterior direction | generic normalization forgets `m` |
| singular Hochschild cohomology | one finite algebra | Keller's objectwise comparison | singular multiplication and higher operations | no arbitrary covariant map between fibres |
| excess-intersection Euler class | guarded Cartesian excess square | Khan's K-theoretic formula | excess bundle class | a trivial excess line has zero Euler class |
| reduced building distance | homothety classes of lattices | metric comparison | relative position in rank at least two | the `PGL_1` building is a point |

This **variance-safe observer table** prohibits reversing Hochschild
cohomology, treating an objectwise comparison as a functor, or asking a
generic observer to reconstruct a valuation erased by inverting `t`.

## 2. The power family and the first categorical multiplicity observer

For every positive integer `m`, let

\[
 L_m=t^mR\zeta\subset L_0=R\zeta,
 \qquad Q_m=L_0/L_m\cong R/(t^m).
\]

The relative Sato simplex has index object `Q_m` in
`Coh_Z(Spec R)`. Its `t`-adic filtration

\[
 0\subset t^{m-1}Q_m\subset\cdots\subset tQ_m\subset Q_m
\tag{115.16}
\]

has `m` successive copies of `Q=R/(t)`. Therefore

\[
 [Q_m]=m[Q]\in K_0(\operatorname{Coh}_Z(\operatorname{Spec}R)).
\tag{115.17}
\]

This is the **relative index power family**. It is the first source-native
category-valued construction in this campaign whose K-theory image retains
every exponent `m`; generic and reduced-special fibre dimensions are both
constant for all `m>0`. The object `Q_m` retains still more than its `K_0`
class, since `K_0` cannot distinguish it from a direct sum of `m` residue
fields.

## 3. Hochschild homology sees the exterior direction, not its integral order

On the generic locus,

\[
 E=B_F\otimes\Lambda(\zeta)\longrightarrow B_F
\]

is a map of commutative dg algebras. In Hochschild degree zero the induced
map is the augmentation

\[
 HH_0(E)\longrightarrow HH_0(B_F),
\]

and the graded-commutative exterior class gives a nonzero kernel
`B_F zeta`. This **Hochschild exterior-direction observer** is covariant in
the required direction and independently witnesses the failure of full
faithfulness.

After `t` is inverted, however, every family `s_2=t^m zeta` has the same
normalized generic algebra `E`. Thus this generic Hochschild observer is
constant in `m`. It sees that an exterior direction exists but cannot recover
the integral order at which it entered.

## 4. Keller is an objectwise fibre calibration

Both classical fibres are four-dimensional local Artin algebras:

\[
 B_0=\mathbb Q[x,y]/(x^2,xy,y^3),
\]

and, after inverting `t`,

\[
 B_F=F[x,y]/(x^2,xy-ty^2)
     =F[x,y]/(x^2,xy-ty^2,y^3).
\]

Each has basis `1,x,y,y^2`, radical `(x,y)`, radical square spanned by
`y^2`, radical cube zero, and separable semisimple quotient equal to its
ground field. Keller's finite-dimensional criterion therefore applies to
each fibre separately: its canonical comparison from singular Hochschild
cohomology to the Hochschild cohomology of the dg singularity category is an
isomorphism.

This **Keller objectwise fibre calibration** does not supply a covariant
generic-to-special arrow, an augmentation map on singular Hochschild
cohomology, or an exponent-sensitive comparison. It licenses two observers,
not a bridge between them.

## 5. An exact history retains the extension shape

For `m=2`, the quotient has its canonical nonsplit sequence in the exact
category `C=Coh_Z(Spec R)`:

\[
 0\longrightarrow tR/t^2R
 \longrightarrow R/t^2R
 \longrightarrow R/tR\longrightarrow0.
\tag{115.18}
\]

Both end terms are the residue field, but the sequence cannot split: `t`
acts nontrivially on its middle term and acts trivially on a direct sum of
the ends. Equation (115.18) is an object of `S_2(C)`. More generally,
(115.16) is an object of `S_m(C)`. Dyckerhoff--Kapranov's theorem makes the
whole Waldhausen S-construction a unital 2-Segal space.

This **S2 t-adic exact history** is stronger than the class `2[Q]`: it keeps
the nonsplit attachment by which the two length-one layers form `R/(t^2)`.
It is also correctly typed—its terms all live in the named exact category
`C`. The relative Sato index produces the supported quotient; the t-adic
flag then refines that object into a coherent history. No stable Verdier
sequence was merely renamed Keller or Reedy.

## 6. Excess-intersection K-theory calibrates a blindness

Over the generic locus, the redundant third equation supplies a trivial
rank-one exterior excess direction generated by normalized `zeta`. In a
classical-Cartesian excess square satisfying Khan's conormal-surjectivity
guard, its K-theoretic Euler factor is

\[
 \lambda_{-1}(\mathcal O)=1-[\mathcal O]=0.
\tag{115.19}
\]

Consequently the **Khan excess Euler blindness** cannot record whether the
integral generator was `t zeta`, `t^2 zeta`, or `t^m zeta`: genericization
has trivialized the line and erased the order. Globally, the naive comparison
across the wall is not classically Cartesian because the special
three-generator ideal is not the specialization of the generic minimal
two-generator presentation. The source theorem is therefore not applicable
to that global square. Both failures are informative guards, not a defect in
the theorem.

## 7. Two bounded reopenings

### 7.1 Conductor pro-excision succeeds

Let

\[
 A_{\mathrm{nod}}=\mathbb Q[x,y]/(xy),\qquad
 N=\mathbb Q[x]\times\mathbb Q[y]
\]

with the normalization map. Its conductor

\[
 I=(x,y)\subset A_{\mathrm{nod}}
\]

maps isomorphically to
`J=(x) x (y) subset N`, and every power maps isomorphically:

\[
 I^r=(x^r,y^r)\cong (x^r)\times(y^r)=J^r.
\tag{115.20}
\]

The rings are commutative Noetherian, so Morrow's theorem makes these ideals
pro Tor-unital and gives pro-excision for relative algebraic K-theory,
derived Hochschild homology, and derived cyclic homology:

\[
 \{K_n(A_{\mathrm{nod}},I^r)\}_r
 \cong \{K_n(N,J^r)\}_r,
\tag{115.21}
\]

with the analogous licensed pro comparisons. The finite quotients are not
silently identified: their vector-space dimensions are respectively
`2r-1` and `2r`. This **conductor pro-excision reopening** genuinely bypasses
the old 1-connectedness obstruction, but only as a pro system; it proves no
ordinary one-stage excision statement.

### 7.2 Higher-codimension matrix factorizations remain wall-bounded

Over `F`, the third equation follows from the first two because

\[
 (x+ty)(xy-ty^2)=x^2y-t^2y^3,
\]

so the generic fibre has a two-equation complete-intersection presentation.
At `t=0`, the ideal `(x^2,xy,y^3)` has height two and three minimal
generators, hence is not a complete intersection. Burke--Walker's
higher-codimension matrix-factorization theorem applies to the generic
complete-intersection presentation but does not cross this special wall.
This is a **matrix-factorization reopening boundary**: the generic model is
available as a chart, while a uniform wall theorem remains open.

## Theorem 115.C

The observer and reopening layer has the following typed disposition.

1. The relative Tate index is functorial and exponent-sensitive; its
   `t`-adic S-history additionally retains extension shape.
2. Generic Hochschild homology sees the exterior direction but not its
   integral order; Keller supplies only objectwise singular observers.
3. A trivial generic excess line has zero K-theoretic Euler class, and the
   global square fails Khan's Cartesian guard.
4. The nodal conductor route genuinely reopens through pro-excision, without
   upgrading a pro theorem to ordinary excision.
5. Higher-codimension matrix factorizations give a generic chart but remain
   blocked at the non-complete-intersection wall.

Thus no universal observer is manufactured. The successful chain is instead

\[
 \text{lattice pair}\to R/(t^m)\to S_m(C)\to K(C),
\]

while Hochschild, excess-intersection, and matrix-factorization views retain
orthogonal but strictly delimited information.

> **Freeze evidence, not ontology.**
