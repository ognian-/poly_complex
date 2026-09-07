# Theory 93 — multi-level residual Mackey grammar and divided-response topology

Status: promoted scoped theory. Date: 2026-09-08.

## 1. Scope and theorem packet

Theory 93 replaces Theory 92's one-level transfer picture by a genuinely
multi-level, multi-coloured packet

\[
 \mathfrak M=(A_\bullet,G_\bullet,
 \operatorname{res},\operatorname{tr},N,c,
 \mathcal O,\mathcal G,C_\bullet,J^{\langle k\rangle},
 W_{r,d},X,X^\vee,\Gamma).                             \tag{93.1}
\]

The entries record respectively the presented coefficient tower, subgroup
actions, restriction, additive transfer, multiplicative norm, conjugation,
orbit witnesses, action groupoids, coloured chains, divided/Hasse response,
finite pro-windows, their completion and character dual, and all guards.
They do not all have the same categorical type.

For the displayed cyclic tower, this packet proves the projection,
transitivity, witness-level Mackey, and index-three norm-reciprocity cells;
realizes the norm/trace residual by an integral coloured chain; reconstructs
principal-unit thickness at a measured divided-response order; and constructs
a compact pro-window with its continuous character dual.  The central
principle is

\[
 \boxed{\text{a multi-level operation is its value, witness fibre,
 attachment, response tower, topology, and authority—not its value alone.}}
                                                               \tag{93.2}
\]

This is a theorem about the named finite cyclic rings and native pro-window.
It is not a spectral Mackey functor, a general Tambara functor, or an
identification with an external Iwasawa or perfectoid object.

## 2. The cyclotomic tower has two inequivalent level geometries

Let

\[
 A_0=\mathbb Z/27,\qquad
 A_1=A_0[t]/(t^2+t+1),\qquad
 A_2=A_1[u]/(u^3-t),                                  \tag{93.3}
\]

and define the order-six automorphism

\[
 \gamma(t)=t^2,\qquad\gamma(u)=u^2.                   \tag{93.4}
\]

The displayed tower is finite free of ranks two and three.  The subgroup
fixed objects are larger in wild characteristic.  At coefficient moduli
`3`, `9`, `27`, and independently `81`, the fixed-point counts are

\[
\begin{array}{c|rrrr}
 &3&9&27&81\\ \hline
 C_2&27&729&19683&531441\\
 C_3&81&729&6561&59049\\
 C_6&9&27&81&243.
\end{array}                                            \tag{93.5}
\]

In particular, at modulus 27 the presented `A1` and `A0` have 729 and 27
elements, not 6,561 and 81.  Nilpotent fixed directions produce two valid
but nonidentical geometries:

\[
 \text{presented finite-free levels}
 \longrightarrow \text{full subgroup-fixed objects}. \tag{93.6}
\]

The arrow is not reflecting.  This is the first essential rank separation
in (93.1).

## 3. Transfer selects a third level: the ramified Mackey prism

For `x=a0+a1 u+a2 u^2`, with coefficients in `A1`, orbit and matrix
constructions agree:

\[
 \operatorname{Tr}_{21}(x)=3a_0,
\quad
 N_{21}(x)=a_0^3+t a_1^3+t^2a_2^3-3t a_0a_1a_2.       \tag{93.7}
\]

Both land in the presented level even though the full fixed ring is larger.
At modulus 27 one obtains the strict prisms

\[
 |\operatorname{Im}\operatorname{Tr}_{21}|=81
 <|A_1|=729<|A_2^{C_3}|=6561,
\]

\[
 |\operatorname{Im}\operatorname{Tr}_{20}|=9
 <|A_0|=27<|A_2^{C_6}|=81.                            \tag{93.8}
\]

Thus transfer image, presented level, and wild fixed object are three
different cells.  Their strictness is a ramification residual, not an error
in the transfer formulas.

## 4. Mackey and Tambara-shaped cells close with witnesses

Direct, nested, and full-orbit transfers agree:

\[
 \operatorname{Tr}_{20}=\operatorname{Tr}_{10}\operatorname{Tr}_{21},
 \qquad N_{20}=N_{10}N_{21}.                           \tag{93.9}
\]

The equality retains the factor-label bijection

\[
 (j,k)\longmapsto2j+k:
 \mathbb Z/3\times\mathbb Z/2\overset\sim\longrightarrow\mathbb Z/6.
                                                               \tag{93.10}
\]

Additive Mackey comparison closes on all six subgroup panels with its
double-coset witness bijection.  Scalarizing coefficient conjugation fails
on an explicit ramified example, so even abelian subgroup combinatorics does
not make the coefficient action dispensable.

For the index-three subgroup, writing `x_i=sigma^i(x)` and
`y_i=sigma^i(y)`, the exact norm-of-sum cell is

\[
 N(x+y)=N(x)+N(y)
 +\operatorname{Tr}(x_0x_1y_2)
 +\operatorname{Tr}(x_0y_1y_2).                       \tag{93.11}
\]

Its two mixed terms are rotation orbits of expansion words.  They disappear
after reduction to characteristic three but remain part of the integral
witness.  Equations (93.9)--(93.11) give a finite cyclic
Mackey/Tambara-shaped fragment, not all exponential-diagram coherence.

## 5. Stacky coefficient reduction and chain realization are complementary

The scalar `C3` orbit sets at moduli `3,9,27,81` have

\[
 5,\quad29,\quad245,\quad2189                         \tag{93.12}
\]

objects.  Adjacent coarse reduction fibres have sizes `3`, `5`, and `9`.
Passing to action groupoids and weighting by inverse stabilizer restores
uniform degree nine.  Isotropy exactly accounts for the apparent
nonuniformity.

Norm has a singleton residual colour.  Relational trace has respectively

\[
 0,\quad6,\quad60,\quad546                            \tag{93.13}
\]

cyclic three-point fibres across the same four precisions.  Linearizing a
cyclic fibre over the base loop gives the norm local system `A` with identity
monodromy and the trace local system `A^3` with cyclic monodromy `P`.  The
diagonal inclusion has relative differential

\[
 D_{\rm rel}=\begin{pmatrix}-1&-1\\1&-2\end{pmatrix},
 \qquad\det D_{\rm rel}=3.                            \tag{93.14}
\]

For `A=Z/3^r`, `r=1,2,3`, both relative homology groups have order three.
The coloured residual groupoid therefore has an exact finite chain-level
realization.  It is not thereby realized by `THH` or a cyclotomic spectrum.

## 6. Coefficient change promotes the degree defect to a Bockstein class

On homology, the norm-to-trace diagonal is the identity in degree one and
multiplication by three in degree zero.  Modulo three, the displayed
degree-one generator dies; the connecting morphism sends it to the surviving
degree-zero torsion generator.  The filled coefficient-change prism has
mapping-cone homology of orders

\[
 (3,3,1)                                               \tag{93.15}
\]

for both adjacent reductions and their composite.

Consequently one obstruction has three exact presentations:

\[
 \boxed{\text{trace degree }3
 =\det D_{\rm rel}
 =\text{order of the relative/Bockstein class}.}       \tag{93.16}
\]

Rational Betti data erase (93.16), while integral attachment data retain it.
This is a concrete Work2 contribution to the arithmetic transfer theory.

## 7. Divided response reconstructs the thickness missed by Kähler `dlog`

On the 81 principal units `U=1+3R` modulo 27, relative Kähler `dlog` is
constant.  The low digit and the first two digits of `log(u)/3` have image
sizes

\[
 1,\quad9,\quad81.                                    \tag{93.17}
\]

Thus divided-response order two is the first reconstructive order.  The
independent modulus-81 laboratory contains 729 principal units and gives

\[
 1,\quad9,\quad81,\quad729,                            \tag{93.18}
\]

so its first reconstructive order is three.  The compatible two-precision
pattern is now evidence for an infinite response tower; it is not yet a
theorem at every precision.

The response orders are attached.  If `L=L0+3L1`, addition of low digits
requires the normalized symmetric carry cocycle for

\[
 0\longrightarrow\mathbb F_3^2
 \longrightarrow R/9
 \longrightarrow\mathbb F_3^2\longrightarrow0.       \tag{93.19}
\]

Without it, 3,645 of 6,561 sums are wrong.

## 8. Hasse response retains nonlinear information ordinary differences kill

Writing a principal unit as `1+3r`, multiplication induces

\[
 r\star s=r+s+3rs\pmod9.                              \tag{93.20}
\]

The exact cubic coordinate

\[
 L(r)=r-6r^2+3r^3\pmod9                               \tag{93.21}
\]

linearizes this law.  Along the direction `s`, its Hasse coefficients are

\[
 (L(r),\ s-3rs,\ -6s^2,\ 3s^3).                       \tag{93.22}
\]

The cubic term can be nonzero even when the ordinary third difference
vanishes, because `3!` kills it in these coefficients.  Divided/Hasse order
is therefore an intrinsic response dimension, not a cosmetic replacement
for ordinary derivatives.

After choosing a digit section and a generator of the relative cycle, the
carry cocycle and chain Bockstein represent the same universal coefficient
generator.  The comparison is exact after those choices and noncanonical
before them.

## 9. EML, factorization, and relative dimension meet on one finite chart

In divided-log coordinates the typed p-adic EML operation is

\[
 \widehat E(a,b)=L\bigl(\exp(3a)-3b\bigr).             \tag{93.23}
\]

It is an 81-element quasigroup with a right identity, and its modulus-81
extension has 729-element bijective translations.  The common carrier does
not erase the two ports: `a -> 3a` is a lattice adapter, while
`b -> exp(3b)` is a unit adapter.

Every unit has the exact factorization

\[
 x=\zeta^j\epsilon\exp(3\ell),\qquad
 (j,\epsilon,\ell)\in C_3\times C_2\times R/9,         \tag{93.24}
\]

and

\[
 \operatorname{Nm}(x)=
 \exp_{\mathbb Z/27}\bigl(3\operatorname{Tr}_9\ell\bigr). \tag{93.25}
\]

Hence each norm fibre is

\[
 C_3\times C_2\times\ker\operatorname{Tr}_9
\]

and has 54 points.  Prime-information ranks add along both factor and trace
observer paths.  Yet the low-response/trace square is uniformly three-to-one
over its set-theoretic fibre product, so the missing high digit remains a
relative attachment.  This makes object-per-dimension operational: dimension
belongs to a typed forgetful map, not absolutely to the carrier.

## 10. The virtual window grid has an actual compact completion

Let

\[
 W_{r,d}=(\mathbb Z/3^r)^{3^d}.                       \tag{93.26}
\]

Coefficient reduction lowers `r`; exponent selection `tau` lowers `d`;
their squares commute; and `tau phi=id`.  Residual coordinates identify the
inverse limit with

\[
 X\cong\mathbb Z_3\times
 \prod_{s\ge1}\mathbb Z_3^{2\cdot3^{s-1}}.            \tag{93.27}
\]

The first diagonal prefix distinguishing two points defines a complete
ultrametric.  Finite prefix cylinders make `X` totally bounded, hence
compact.  Native projections, lifts, folds, and residual-scale permutations
have explicit continuity moduli, and finite-scale folds converge uniformly.

This closes the topology that Theory 92 left generic.  It does not identify
`X` with a sourced Iwasawa, `A_inf`, perfectoid, or condensed object.

## 11. Finite and continuous character duality close internally

The finite pairing on `W_(r,d)` is perfect and gives

\[
 \tau^*=\varphi,\qquad \rho^*(a)=3a.                  \tag{93.28}
\]

Every continuous circle-valued character on `X` has open kernel and
therefore factors through a finite prefix.  Consequently

\[
 X^\vee\cong\varinjlim_{r,d}W_{r,d}^\vee.             \tag{93.29}
\]

This is exact continuous character duality.  It is not an `A_inf`-module
dual: the targets and actions differ.  Two further obstructions prevent an
automatic promotion: coefficient reduction has no additive section, and
`tau` is not multiplicative—for example `tau(q q^2)=q` while
`tau(q)tau(q^2)=0`.

The ComparisonNerve therefore contains exact `X` and `X^vee` vertices but
retains the external Iwasawa/operator, module-action, and dual-target faces
as open.

## 12. Recursive reflection is productive and non-self-authorizing

The prospective grammar starts with 58 seeds and 58 rules.  Its least fixed
point contains 108 facts through depth 12; a two-layer scan sees only 80.
Packing 138 proof incidences gives 97 SCCs, six of them nontrivial, all with
external support.  Meta-grammar synthesis produces 71 reversible two-rule
macros and 15 recursive bridge candidates.  The most useful candidate joins
the formerly isolated p-adic log/exp component to divided response and makes
the search graph connected.

The homological sieve ranks that component-killing bridge uniquely without
calling it a proof.  Twenty-four outcomes and eight anonymous bridge bundles
were frozen before search; all were routed.  An independent implementation
then matched all 24 predictions, rejected all 30 hostile implications, and
adjudicated each bridge at its actual strength.  Thirty-three Lean theorems
formalize the stable finite spine with no admissions.

Thus

\[
 \boxed{\text{recursive grammar may expose a missing theorem-shaped cell;
 independent reconstruction or proof alone changes its authority}.}       \tag{93.30}
\]

All alternative derivations remain in the atlas rather than being replaced
by the shortest proof.

## 13. Consequences for the unified lineages

- **Poly complex:** quotient-ring arithmetic, orbit polynomials, Hasse
  coefficients, carry laws, matrices, and chain boundaries are exact local
  engines rather than only scalar invariants.
- **Fold:** restriction, transfer, norm aggregation, coefficient reduction,
  response truncation, exponent selection, and proof compression are now
  typed folds with independently visible residuals.
- **ETP:** one carrier supports restriction, additive transfer,
  multiplicative norm, conjugation, relational monodromy, and a nonlinear
  response gate; mixed higher cells say which colours interact.
- **EML:** a uniform finite tree fold becomes possible in divided-log
  coordinates, while port types and the absence of global equational
  completeness remain explicit.
- **Factorization:** labelled orbit products and unit response coordinates
  identify exactly what the norm forgets.
- **Object-per-dimension:** subgroup level, operation colour, chain degree,
  coefficient precision, response order, topology, and proof authority are
  independent relative ranks joined by incidence maps.
- **Work2 topology:** witness bijections, action-groupoid isotropy, local
  monodromy, comparison prisms, Bocksteins, and prefix completion give
  arithmetic equations genuine attaching geometry.
- **Perfectoid/condensed and spectral lines:** the internal source is now
  topological and dualizable, making the remaining comparison obligations
  narrower; it still supplies no external identification by itself.

## 14. Footprint and open boundary

Proof-calibrated promotion raises the persistent grammar to 783 productions.
The global relation atlas has 782 nodes, 1,678 typed edges, 585 higher cells,
548 residual signatures, and 210 retained proof routes.  All inherited data,
failed candidates, rejected implications, and longer proofs remain present.

Six frontiers are deliberately unfilled:

1. full Mackey and Tambara coherence beyond the finite cyclic laboratory;
2. all-subgroup chain fillers and a spectral coloured-residual realization;
3. a canonical carry/Bockstein comparison independent of chosen generators;
4. the external completed Iwasawa/`A_inf` and target-duality comparison;
5. a ramified-to-pro-window cross-coefficient adapter; and
6. an unbounded response tower compared with analytic jets.

Theory 93 therefore promotes a multi-level grammar, not a universal
equivariant ontology:

\[
 \boxed{\text{levels organize incidence, colours organize operations,
 response records thickness, topology records attachment,
 and authority records what has actually been proved}.}                   \tag{93.31}
\]

> **Freeze evidence, not ontology.**
