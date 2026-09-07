# Theory 92 — cyclotomic transfer folds and stacky residual coefficients

Status: promoted scoped theory. Date: 2026-09-07.

## 1. Scope and governing packet

Theory 92 joins normalized Frobenius trace, orbit norms, finite-free trace,
free-loop transfer, relational quotient descent, action-groupoid coefficients,
finite p-adic logarithms, ramification flags, finite `can-phi` fibres, and
recursive proof geometry.  It uses the source-backed Coleman ComparisonNerve
to attach these native finite results to cyclotomic `THH`, prismatic,
syntomic, de Rham, Iwasawa, and perfectoid vertices without identifying their
semantic categories.

The common finite object is the typed transfer packet

\[
 \mathfrak T=
 (D,\varphi,\tau,N,\operatorname{Tr},W,\mathcal G,
  C_\bullet,\Delta,\operatorname{Res},\Gamma).           \tag{92.1}
\]

Here `D` is a divisibility or level geometry, `phi` is an insertion or
Frobenius direction, `tau` is a rank-skipping additive fold, `N` is a
multiplicative orbit aggregate, `Tr` is an additive transfer, `W` is a lift
or representative fibre, `G` records action arrows and isotropy,
`C_*( )` records supplied attaching comparisons, `Delta` is a directed
covariance defect, and `Gamma` retains source, domain, filtration, and
completion guards.  Not every laboratory realizes every field of (92.1).

The theorem-level principle is therefore

\[
 \boxed{
 \text{transfer value}
 +\text{ typed witness/coherence fibre}
 +\text{ directed defect and guards}
 \quad\text{forms a compositional residual packet}.}    \tag{92.2}
\]

This is a construction and comparison theorem on the stated finite and
source-guarded objects, not a universal theorem about spectral transfers.

## 2. Normalized Frobenius trace is a split rank-skipping fold

On finite Laurent polynomials over a commutative coefficient ring, set

\[
 \varphi_p(q^i)=q^{pi},\qquad
 \tau_p(q^i)=
 \begin{cases}q^{i/p},&p\mid i,\\0,&p\nmid i.\end{cases} \tag{92.3}
\]

Coefficientwise calculation gives

\[
 \tau_p\varphi_p=\operatorname{id},\qquad
 \varphi_p\tau_p=P_{p\mathbb Z},\qquad
 \tau_p(\varphi_p(f)g)=f\tau_p(g).                      \tag{92.4}
\]

Thus `tau` is a split linear transfer with residual
`(1-P_{p Z})f`; it is not a ring map on the whole Laurent ring.  On
`V_{pM}->V_M` over `F_p`, its kernel has dimension `(p-1)M`.  At depth `d`,

\[
 \dim\ker(\tau_p^d)=(p^d-1)M,                           \tag{92.5}
\]

so a terminal value plus one nondivisible-support packet at each level is a
lossless description of the finite tower.  The zero-residual Frobenius
section is canonical only because it has been explicitly chosen.

The commutation defect is itself exact:

\[
 \Delta_p=\operatorname{id}-P_{p\mathbb Z},\qquad
 \Delta_p^2=\Delta_p,\quad \tau_p\Delta_p=0.            \tag{92.6}
\]

Levelwise Frobenius does not preserve an arbitrary compatible tower.  The
successor shift does preserve its remaining equations because it uses the
bonding map of that same inverse system, while leaving a bottom-boundary
residual.  This proves a specific repair, not an axiom that a shift repairs
every failed square.

## 3. Norm, factorization, and logarithmic response form a triangle

Over `Q(zeta_3)`, cyclic substitution gives the orbit norm

\[
 N(f)=\prod_{j=0}^{2} f(\zeta_3^j q).                   \tag{92.7}
\]

It is multiplicative, invariant, supported on exponents divisible by three,
and retains a labelled factorization orbit before aggregation.  Consequently

\[
 \mathcal C(f)=\tau_3N(f),\qquad
 \varphi_3\mathcal C(f)=N(f),\qquad
 \mathcal C(1-aq)=1-a^3q.                              \tag{92.8}
\]

For `D=q d/dq`, logarithmic differentiation supplies the exact adapter

\[
 \operatorname{dlog}N(f)
 =\sum_{j=0}^{2}\operatorname{dlog}(f(\zeta_3^jq)),
 \qquad \tau_pD=pD\tau_p.                              \tag{92.9}
\]

Thus an orbit product becomes an orbit sum of local responses, while
exponent contraction creates the response weight `p`.  The adapter loses
multiplicative constants and excludes zeroes; formal logarithmic
differentiation is not the complex EML logarithm.

## 4. Work2 topology retains transfer attachment, not just multiplicity

For an index-`n` cyclic inclusion, the finite free-loop schema kills winding
components not divisible by `n` and gives `n` labelled lifts to every
surviving component.  Nested labels compose by

\[
 (j,k)\longmapsto j+nk:\quad
 W_n(a)\times W_m(a/n)\overset\sim\longrightarrow W_{mn}(a). \tag{92.10}
\]

The direct and nested presentations form a parented comparison cylinder.
For `L=mn`, its `L` successor-compatible squares reduce the ladder's first
Betti number from `L+1` to one.  Removing one square raises it to two.  Hence
equal transfer multiplicities do not imply coherence: attaching maps kill
presentation cycles and retain the common winding class.

## 5. Finite-free trace and norm are two colours, not one transfer

For `B=A[t]/(t^2-d)` and `x=a+bt`, multiplication has trace and determinant

\[
 \operatorname{Tr}_{B/A}(x)=2a,
 \qquad N_{B/A}(x)=a^2-db^2.                            \tag{92.11}
\]

Trace is additive and `A`-linear; norm is multiplicative.  They interact by

\[
 N(x+y)=N(x)+N(y)+\operatorname{Tr}(x\bar y),\qquad
 x^2-\operatorname{Tr}(x)x+N(x)=0.                     \tag{92.12}
\]

This is a two-colour ETP signature.  It also gives exact finite laws:

- trace after the unit is multiplication by the finite-free degree;
- coefficient trace is base trace tensored with the identity;
- trace and norm commute with the tested monic base changes; and
- direct and iterated trace agree in the tested biquadratic tower.

These value laws retain distinct proof paths.  Moreover value-level base
change does not preserve residual geometry: reducing `t^2-2` modulo two
makes the algebra nonreduced and annihilates the trace pairing whose Gram
determinant is `4d`.  If the degree is not invertible, normalized averaging
is unavailable; in residue characteristic `p`, a degree-`p` trace kills the
base image.

## 6. Coarse equalities lift to a stacky residual coefficient fibration

The finite panels exhibit four irreducible layers over an aggregate value:

\[
 \mathcal R_b=(\mathcal G_b,\mathcal H_b,C_\bullet(b),\Delta_b). \tag{92.13}
\]

They are respectively an action groupoid with isotropy, a torsor of
comparison choices, supplied cellular attachment, and a directed covariance
defect.  The forgetful direction is

\[
 \text{parented complex}\to\text{witness groupoid}
 \to\text{relation}\to\text{aggregate value}.          \tag{92.14}
\]

No arrow in (92.14) is generally reflecting.  The explicit controls are:

- the sign-action groupoid on a 25-element quadratic algebra has a `C2`
  stabilizer at zero that orbit labels erase;
- an equality of two chain maps has a three-element homotopy-choice torsor;
- the finite Beck--Chevalley square has nine source lifts mapping three-to-one
  onto three target lifts; and
- a missing comparison-cylinder face creates an additional homology class.

This justifies “stacky” for the finite groupoid-and-choice geometry.  It does
not promote it to an algebraic stack, infinity-category, or spectral Mackey
functor.

## 7. A ramified cyclotomic coefficient object separates norm and trace

Let

\[
 R=(\mathbb Z/27)[\zeta]/(\zeta^2+\zeta+1),\qquad
 \pi=1-\zeta.                                           \tag{92.15}
\]

Its 729 elements carry a scalar `mu_3` action, a distinct quadratic
conjugation, and

\[
 \operatorname{Tr}(a+b\zeta)=2a-b,qquad
 \operatorname{Nm}(a+b\zeta)=a^2-ab+b^2.               \tag{92.16}
\]

The ideal chain `(pi^k)` has sizes `729,243,81,27,9,3,1`, while base norm
merges its last three depths.  Quotienting `Z/27` by `1+3Z/27` gives an exact
seven-element hyperring, and quotienting `R` by scalar `mu_3` gives 245
source orbits.

Norm descends as a function to the seven-element shadow.  Trace descends
only relationally: 185 source orbits have singleton trace fibres and 60 have
three values.  Lax additivity is exact on all 60,025 orbit pairs, but strict
equality fails on 12,150 because independently chosen target representatives
need not share compatible source representatives.  A valued hyperring shadow
therefore retains exact information without becoming a spectral coefficient
object.

## 8. Trace failure carries monodromy, and ETP receives it

The action groupoid `mu_3 \\ltimes R` has 2,187 arrows.  Exactly 360 arrows,
supported on the 60 multivalued trace orbits, prevent the trace object map
from defining a functor to the target action groupoid.  The trace fibre over
each such orbit nevertheless carries a canonical three-cycle; singleton
fibres carry the identity.  Norm has a singleton fibre everywhere.

Thus the independently reconstructed coloured coefficient cell has the form

\[
 \boxed{
 \text{one invariant norm colour}
 \quad+\quad
 \text{a cyclic trace-witness colour over the same source orbit}.} \tag{92.17}
\]

This advances ETP from multivalued outputs to operations with differently
variant colours and transport.  It also sharpens factorization: an invariant
product can discard additive monodromy even when both live over one
coefficient object.

## 9. Typed p-adic EML and factorization jointly reconstruct the unit chart

Put `L=3R` and `U=1+3R`.  Integral truncated series give mutually inverse
group isomorphisms

\[
 (U,\cdot)\underset{\exp}{\stackrel{\log}{\rightleftarrows}}(L,+),
 \qquad
 \log(\operatorname{Nm}u)=\operatorname{Tr}(\log u).    \tag{92.18}
\]

This is an EML-shaped but two-sorted adapter: the exponential and logarithm
ports cannot be freely conflated with a one-sorted complex EML gate.
Relative `dlog` supplies the missing angular coordinate on unit orbits.
Together with residue sign and the thick p-adic logarithm it proves the
unique normal form

\[
 \boxed{x=\zeta^j\epsilon\exp(\ell)},\qquad
 R^\times\cong C_3\times C_2\times(3R,+).               \tag{92.19}
\]

The scalar fold forgets exactly `j`, and

\[
 \operatorname{Nm}(x)=
 \exp_{\mathbb Z/27}(\operatorname{Tr}\ell).            \tag{92.20}
\]

Independent reconstruction adds the search-originated theorem

\[
 \operatorname{Nm}:R^\times\twoheadrightarrow1+3\mathbb Z/27
 \quad\text{has nine fibres, each of size }54.          \tag{92.21}
\]

Its residual factors as cyclotomic angle, sign, and the nine-element kernel
of additive trace on the logarithmic coordinate.  This is the first campaign
instance in which fold, EML, factorization, and trace combine to reconstruct
every representative on an entire stratum.

## 10. Differential, cohomological, and relative dimensions stay distinct

The ramification relation `pi^2=-3 zeta` makes trace an alternating
associated-graded fold:

\[
 \operatorname{gr}^{2r}_\pi R\overset\sim\longrightarrow
 \operatorname{gr}^{r}_3(\mathbb Z/27),\qquad
 \operatorname{gr}^{2r+1}_\pi R\longrightarrow0.        \tag{92.22}
\]

The target grade sizes are `3,1,3,1,3,1`.  Norm follows a different rank law,
`v_3(Nm(x))=min(3,v_pi(x))`.

The relative Kähler module is

\[
 \Omega^1_{R/(\mathbb Z/27)}\cong\mathbb F_3\,d\zeta.  \tag{92.23}
\]

Its finite de Rham complex has `|H0|=243` and `H1=0`.
On units, `dlog` is onto with 162-element fibres and translates by one under
`zeta`; nevertheless it vanishes on all 81 principal units.  The p-adic
logarithm is bijective there, proving that a first Kähler response cannot see
thick principal-unit variation.  Higher jets or divided-power data are a
genuine next requirement.

For the finite syntomic-shaped complex `id-lambda phi`, the positive exponent
block is nilpotent and contracts, leaving only the constant cell.  Both
cohomology groups have size

\[
 \lvert H^0\rvert=\lvert H^1\rvert=\gcd(27,1-\lambda).  \tag{92.24}
\]

These examples require independent tower, operation, ramification,
coefficient, response, cohomological, action, homotopy, and proof ranks.
They cannot be replaced by one absolute cell dimension.

## 11. The Coleman ComparisonNerve is typed by authority

The finite coefficient ring has the exact source span

\[
 \mathbb Z_3[\zeta_3]/27
 \longleftarrow\mathbb Z_3[\zeta_3]
 \longrightarrow\mathbb Z_3^{\mathrm{cyc}}.             \tag{92.25}
\]

The cited paper separately supplies, under its stated hypotheses, the
Coleman fixed-point comparison, the filtered `THH` transfer limit, the
Iwasawa/`A_inf` continuous-dual presentation, and prismatic, syntomic, and
de Rham corollaries.  Its general trace on perfect prismatic `F`-gauges is
retained with the paper's conditionality warning; the main cyclotomic theorem
is not marked conditional on that same future result.

The finite transpose identity

\[
 \langle\tau g,f\rangle=\langle g,\varphi f\rangle       \tag{92.26}
\]

is a genuine shape adapter into the sourced Iwasawa duality vertex.  The
bottom edge from a bounded coefficient window to the completed continuous
object remains open.  The finite-to-completed bottom edge remains open.
Neither shared notation nor a finite source stage
constructs that completion map, and no condensed or solid descent follows.

## 12. Recursive reflection discovers, but does not certify, the packet

A prospective grammar with 31 seeds and 35 rules reaches a 60-fact least
fixed point through depth seven.  Eleven facts are invisible to a two-layer
scan.  Five nontrivial strongly connected proof regions are packed rather
than infinitely unrolled; every cycle retains its external support and all
internal derivations.

The meta-grammar finds 28 proof-compression macros and three component-
killing, cycle-neutral bridge requests.  A blind search routes all 18 frozen
queries.  A clean-room checker independently reconstructs all 18 predictions,
rejects all 21 hostile implications, and separates the three bridges into:

1. the exact coloured coefficient cell (92.17);
2. a product of strict finite trace laws with an abstract choice torsor,
   without a sourced homotopy identification; and
3. an open finite-window/completion request.

Twenty-five Lean theorems formalize the stable finite spine with no admitted
results.  None concerns `THH`, perfectoid, prismatic, syntomic, condensed, or
continuous Iwasawa comparison.  Hence

\[
 \boxed{\text{recursive visibility can originate a theorem candidate,
 but only reconstruction or proof grants authority}.}   \tag{92.27}
\]

## 13. Consequences for the unified lineages

- **Poly complex:** exponent incidence, finite ring multiplication, trace
  matrices, ideals, and chain attachments all remain exact local carriers.
- **Fold:** selection, reindexing, quotienting, tower shift, and comparison
  contraction become different typed folds with explicit kernels.
- **Factorization:** orbit factors and the normal form (92.19) expose exactly
  what the norm aggregate forgets.
- **EML:** logarithm/exponential become domain- and sort-aware adapters whose
  first jets transport response without claiming global branch equivalence.
- **ETP:** one object supports additive, multiplicative, relational, and
  monodromic operation colours joined only by proved mixed cells.
- **Object-per-dimension:** ranks are maps between attached filtrations and
  witness directions, not labels forced by ambient CW degree.
- **Work2 topology:** lift composition, odometer carry, isotropy loops, and
  comparison attachments make topology operative in transfer coherence.
- **Perfectoid/condensed and spectral lines:** the ComparisonNerve now names
  exact source ports and missing completion/coherence faces, making future
  obligations precise without manufacturing them.

## 14. Footprint and open boundary

Proof-calibrated promotion raises the persistent grammar to 739 productions.
The global relation atlas now has 732 nodes, 1,564 typed edges, 525 higher
cells, 466 residual signatures, and 147 retained proof routes.  All inherited
paths and all campaign failures remain present.

The theory does not prove the cited paper's theorems, a general
Tambara/Mackey formalism, spectral realization of the residual groupoids,
continuous completion of the finite tower, an infinite cyclotomic unit normal
form, or recovery of thick units by first differentials.  Those are five
separate frontiers, not one missing lemma.

Theory 92 therefore promotes a transfer-residual geometry rather than a
universal transfer ontology:

\[
 \boxed{
 \text{incidence selects, transfer aggregates, residuals remember,
 and typed higher cells certify how the presentations compose}.} \tag{92.28}
\]

> **Freeze evidence, not ontology.**
