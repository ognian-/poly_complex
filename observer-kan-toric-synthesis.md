# The scoped Observer--Kan reconstruction theorem

Status: synthesized from Works 2119--2141 at Work 2142.

## 1. Reconstruction theorem

Let `p:E->B` be a split Grothendieck fibration of ordinary groupoids.  Let
`F_p:B^op->Gpd` be its fibre functor, including the chosen transport maps.
Then

\[
 E\cong\int_B F_p                                                   \tag{2142.1}
\]

over `B`.  At a framed object, vertical automorphisms are the kernel of the
observer map on automorphism groups.  For composable observers their exact
sequence is

\[
 1\to\ker f\to\ker(gf)\to\operatorname{im}f\cap\ker g\to1.          \tag{2142.2}
\]

The proof of (2142.1) is constructive: send `e` to `(p(e),e in E_p(e))` and
factor every arrow uniquely into its chosen cartesian transport and a
vertical arrow.  The inverse is evaluation in `E`.  Equation (2142.2) is the
kernel/image theorem of Work 2120.

Consequently an observer is losslessly completed not by one scalar defect,
but by its **fibre categories plus transport**.  Isotropy is the loop part of
that residual; object multiplicity and cross-object arrows are equally
essential.

## 2. Relative Kan theorem

For `K:C->D` and a diagram `F:C->A` into an ordinary category with the
required pointwise (co)limits,

\[
 (\operatorname{Lan}_KF)(d)=\operatorname*{colim}_{K\downarrow d}F,
 \qquad
 (\operatorname{Ran}_KF)(d)=\operatorname*{lim}_{d\downarrow K}F.   \tag{2142.3}
\]

Units, counits, and Beck--Chevalley maps are equivalences only when their
native comparison fibres vanish.  On finite sets, this is exactly the
singleton-fibre criterion.  Contractible comma categories give the ordinary
cofinality theorem; connectedness or Euler data alone are only sieves.

Equations (2142.1)--(2142.3) combine into the campaign principle:

> **Lift--totalize--observe principle.**  Reindex or extend on the native
> fibre diagram, retain the unit/counit comparison and its fibre groupoid,
> and only then apply a coarse observer.  A comparison is conservative when
> the relevant liftability, comma, object-fibre, and arrow-fibre residuals
> vanish on the declared carrier.

This is a decision procedure in the finite carriers constructed here, not a
universal theorem that every mathematical observer is a split fibration.

## 3. Toric realization

For a rational fan, the base is its cone/face category and the fibre packet
over a cone contains

\[
 (N,M,\sigma,S_\sigma,k[S_\sigma],U_\sigma,
   \text{orbit},\text{stabilizer},\text{divisor data}).             \tag{2142.4}
\]

Face transport consists of monoid localizations/open immersions; the scheme
totalizer is guarded open gluing.  This packet reconstructs the tested toric
schemes, while the following observer tower records strict losses:

\[
 \text{stacky fan}\to\text{lattice fan}\to\text{face poset},
 \qquad
 \text{Cox packet}\to\text{graded ring}\to\text{plain polynomial ring}.
                                                                    \tag{2142.5}
\]

The fibre coordinates have direct meanings: lattice index measures local
quotient residual, Cox grading/divisor relations restore global geometry,
and star subdivision adds an exceptional residual contracted by the fold.
Toric ideals make factorization paths native; SR/Chow/ETP cells organize
incidence relations; GKZ Hessians retain metric data beyond the fan.

## 4. Cross-lineage consequences

| lineage/frontier | result | exact remaining boundary |
|---|---|---|
| poly/factorization | monoid algebras, prime binomial ideals, Cox packets | a ring alone does not recover gluing/quotient data |
| fold | fan subdivision/contraction with exceptional residual | general subdivisions are not ordinary blowups |
| object-per-dimension | complementary cone/stabilizer and orbit ranks plus relative attachment rank | stacky and derived strata need extra carriers |
| ETP | relation and higher-coherence cells for SR/Koszul incidence | overlapping/non-squarefree rules remain guarded |
| metrics/associahedra | projective-toric GKZ covariance chart | fan does not determine weights or metric |
| R03 | groupoid-valued orbit fold and equivariant descent; scalar iff kernel-invariant | zeros, branch loci, and global analytic effectivity |
| R11 | principal-log inverse coordinate and monomial folds | additive folds and full-torus log without residue |
| Work2 | free completion identified as relative left adjoint | fourteen cells still have no source-native lift |
| BGP | left/right Kan and `(ker h,coker h)` outside residual | no ambient sink reflection across nonzero incidence |
| EML | metric-free toric logarithmic Bell-jet tower | singular boundary and character-free intrinsicity |

## 5. What is genuinely unified

The common object is not “everything is toric” or “everything is a Kan
extension.”  It is an arranged typed complex with four simultaneously
visible structures:

1. a base incidence/attachment category;
2. semantic fibres over its cells;
3. transport and gluing/totalization operations;
4. observer fibres recording what any fold forgets.

Toric geometry is the first rich laboratory in which all four are native at
once.  Relative Kan theory explains changes of base and free extension.
Observer groupoids explain residual symmetries and liftability.  The poly,
factorization, ETP, EML, fold, Work2, BGP, and metric lines occupy different
fibre types without being forced into one category.

## 6. Authority and boundary

Promoted generally: ordinary groupoid reconstruction for split fibrations,
the isotropy exact sequence, ordinary pointwise Kan formulas, the finite-set
zero criterion, and standard guarded toric constructions.

Promoted as named instances: all exact small fans and rings, finite p-adic
truncations, local complex logarithmic orbit factorization, the Work2
free/native comparison, the three-vertex BGP comparison, and smooth-toric
EML log jets.

Not promoted: a universal residual group, all observers as fibrations,
arbitrary scheme colimits, derived/nonfinite Kan theorems, general stacky or
perfectoid toric geometry, global logarithms, source-native Work2 fillers,
ambient BGP braid equivalence, or completeness of the grammar.

> **Freeze evidence, not ontology.**  The theorem unifies a method of
> reconstruction and comparison while preserving every carrier boundary.

