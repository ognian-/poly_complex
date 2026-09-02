# Theory 56 — Second-order residual geometry

Status: scoped synthesis through Work 855. Date: 2026-09-02.

Theory 55 made a finite presentation visible through a cell-indexed residual
section and its Fox transfer. The next question was whether relations among
those residual coordinates carry a geometry of their own, and whether that
geometry can connect the previously separate poly, Work2, ETP, EML, fold,
factorization, object-per-dimension, and metric lines.

The answer is yes on a substantial, explicitly bounded sector.

## 1. Main theorem

Consider a typed sequence of composable attachments

\[
\cdots\xrightarrow{d_{k+1}}C_k\xrightarrow{d_k}C_{k-1}
\xrightarrow{d_{k-1}}C_{k-2}\xrightarrow{}\cdots .
\]

Define its rank-`k` residual curvature by

\[
\boxed{\Omega_k=d_{k-1}d_k.}
\tag{56.1}
\]

Then, on the matrix, group, group-ring, polynomial, proof-path, deck-lattice,
and metric adapters constructed in Works 837–854:

1. adjacent residuals satisfy the Bianchi compatibility

   \[
   \boxed{d_{k-2}\Omega_k=\Omega_{k-1}d_k;}
   \tag{56.2}
   \]

2. degreewise intertwiners transport every residual;
3. the exact failure of a curved homotopy boundary to be a chain map is

   \[
   \boxed{D'(D'H+HD)-(D'H+HD)D=D'^2H-HD^2;}
   \tag{56.3}
   \]

4. nonabelian relations among based boundaries are measured before
   abelianization by quotient or route holonomy;
5. factor, metric, modular, phase, and determinant observers are functorial
   shadows with explicit lifting boundaries;
6. closure of a residual and realization of a higher cell are independent
   pieces of data; and
7. the same relative attachment grammar occurs in presentation identities,
   Squier diamonds, ETP proof fibres, and EML deck-incidence cycles without
   identifying their semantic species.

This is the **scoped second-order residual theorem**. It is not a claim that
every typed complex is a chain complex, that every cycle is realized by a
cell, or that the listed adapters form a complete global category.

## 2. Curved complexes precede exact complexes

Ordinary chain geometry begins by imposing

\[
d_{k-1}d_k=0.
\]

The present construction retains the composite first. The flat locus
`Omega_k=0` is then a specialization inside a larger residual carrier. This
small reversal has several consequences.

First, lower exactness does not force higher exactness. Work 845 exhibits a
tower with

\[
\Omega_1=\Omega_2=0,
\qquad
\Omega_3\ne0.
\]

Nor does higher exactness force lower exactness. Equation (56.2) constrains
neighboring failures but does not kill either one; its common value can be
nonzero.

Second, an off-shell object remains meaningful. A nonclosing candidate is
not discarded as malformed: its residual records the exact obstruction to
be factored, transported, metrized, or repaired.

Third, an attached null cell, an absent cell, and a structural zero such as a
Peiffer identity may have the same matrix image while remaining different
objects.

## 3. The observer hierarchy is strict

Work 843 fixes one pair `d1,d2` and enumerates all 729 bounded higher maps
`d3`. Every panel has the same first residual, lower rank, and lower Gram
data, while the second residual varies.

The resulting strict information ladder is

\[
\boxed{
\text{first-order data}
<\text{scalar higher observers}
<\Omega_2
<d_3.}
\tag{56.4}
\]

Fourteen coarse collision classes have identical higher rank, residual rank,
norm, and content but different full residuals. Forty-five full-residual
fibres still contain distinct higher maps. Reduction modulo two declares 120
nonzero integral residuals closed; reduction modulo three declares 32.

Consequently:

- a first Fox or Fitting matrix does not determine identities among relators;
- a determinant or energy does not determine a residual matrix;
- a residual matrix does not determine its attaching map;
- finite specialization is a sieve, not a lift; and
- equality of numerical outputs is not a proof cell.

No claim is made that maps in one residual fibre remain inequivalent under
every higher basis change or homotopy. The result is an information theorem,
not a complete classification.

## 4. Identities among relators are transported equalities

For based relator boundaries `r_A,r_B` and a transport word `w`, the
nonabelian secondary residual is

\[
\boxed{
\mathcal R_2=r_A({}^{w}r_B)^{-1}.
}
\tag{56.5}

It can vanish while neither relator is individually on shell. In the `S_3`
fixture, 30 of 36 secondary zeros occur away from first exactness.

If `u,v` are two based identity boundaries and `q=uv^{-1}`, left Fox
differentiation gives

\[
\boxed{D(q)=D(u)-qD(v).}
\tag{56.6}

All 882 bounded columns verify this law. The naïve difference
`D(u)-D(v)` fails in 480 columns and returns only on `q=1`. The coefficient
`q` is therefore the off-shell identity residual itself.

The representation analogue

\[
uv^{-1}-I=(u-v)v^{-1}
\tag{56.7}

shows the same pattern after evaluation.

Peiffer boundaries close structurally by the crossed-module action law. A
surviving identity that contributes to `pi_2` is a different species. Boundary
closure is necessary for a candidate identity, but it neither proves
survival modulo Peiffer identities nor attaches a 3-cell.

## 5. Presentation covariance extends one level higher

Under a relator-basis change `U` and higher-cell basis `V`, the linear tower
transforms as

\[
d_2'=d_2U,
\qquad
d_3'=U^{-1}d_3V.
\]

Hence

\[
\boxed{
\Omega_1'=\Omega_1U,
\qquad
\Omega_2'=\Omega_2V.
}
\tag{56.8}

The nonabelian residual is covariant under common conjugation, and reversing
an identity comparison produces the transported inverse. Raw matrices change
in 33 of 36 controlled basis panels while exactness is preserved.

This establishes conjugation, orientation, signed bases, and an elementary
relator shear. It is not yet covariance over the full Tietze groupoid.

## 6. Work2 proof cells acquire nonabelian curvature

A Squier diamond compares two based rewrite routes. For the simplest ordered
pair, define

\[
\boxed{\kappa(A,B)=AB(BA)^{-1}.}
\tag{56.9}

The routes `AB` and `BA` have the same signed edge multiset. Their abelian
chain boundary therefore vanishes on all 36 `S_3` pairs, but only 18 route
products agree. The other 18 are false zeros for the chain shadow.

Proof curvature is context-covariant:

\[
\kappa(gAg^{-1},gBg^{-1})=g\kappa(A,B)g^{-1}.
\tag{56.10}

Seven further pairs close without a comparison cell being supplied in the
fixture. Thus the Work2 and presentation lines meet at a common operation—
comparison of two based composite boundaries—while retaining different
realization data.

This result does not prove finite derivation type or global Squier exactness.

## 7. Object-per-dimension becomes relative

The stable content of object-per-dimension is not that one semantic species
must occupy one absolute dimension. It is the relative attachment grammar

\[
\boxed{
\text{rank }k\text{ object attaches to rank }k-1
\text{ and owns }\Omega_k.}
\tag{56.11}

The tested ranks admit the readings

\[
\begin{array}{c|l}
0&\text{boundary value or object}\\
1&\text{generator, path, or operation}\\
2&\text{relator, proof comparison, or constraint}\\
3&\text{identity, syzygy, or coherence}\\
4&\text{identity among identities or higher coherence}.
\end{array}
\]

The same five-role signature survives embeddings beginning in ambient
dimensions 0, 2, and 5. This gives rank-skipping and relative attachments a
precise home while avoiding dimensional ontology.

## 8. Factorization diagnoses why closure occurs

Over `Z[t,x,y]`, Work 846 perturbs two Koszul columns above

\[
d_2=(x\;y).
\]

The second residual is

\[
\boxed{\Omega_2=(tx\;ty).}
\tag{56.12}

Its entry ideal is

\[
\operatorname{Fitt}_0(\operatorname{coker}\Omega_2)
=(tx,ty)=t(x,y).
\tag{56.13}

Over a field, the support

\[
V(t)\cup V(x,y)
\tag{56.14}

separates structural syzygy closure at `t=0` from degeneration of the lower
boundary at `x=y=0`. Localizing at `t` leaves `(x,y)`; localizing at either
`x` or `y` leaves `(t)`.

Modulo four, extra zeros arise through zero divisors. The component reading
therefore requires domain hypotheses or an enlarged zero-divisor
stratification.

Factorization has gained a new isolated strength: it now analyzes the failure
and closure loci of higher attachments, not only scalar polynomial values or
first presentation matrices.

## 9. Folds retain curvature rather than erase it

If degreewise maps satisfy

\[
Q_{k-1}d_k=d_k'Q_k,
\]

then their adjacent composites satisfy

\[
\boxed{Q_{k-2}\Omega_k=\Omega_k'Q_k.}
\tag{56.15}

This extends Theory 55's generator/Fox descent to the whole residual tower.

More significantly, let `D,D'` be possibly curved differentials and `H` a
homotopy. The nominal homotopy boundary `K=D'H+HD` obeys (56.3). On flat
complexes, the right side vanishes and `K` is a chain map. Off shell, it is
the exact difference of target and source curvatures acting on `H`.

Across 4,096 binary matrix panels, the identity is exact; 3,354 have nonzero
curvature correction. Lost fold information is therefore recoverable as a
typed residual, not an unstructured error term.

## 10. ETP gains certified proof-fibre compression

Theory 55 showed that ETP multi-filling is an intersection of cellwise zero
loci. Theory 56 adds a safe redundancy rule.

If an attached higher relation gives

\[
\sum_i a_i r_i=0
\]

and the pivot `a_j` is invertible or otherwise cancellable, then `r_j` is
reconstructed from the remaining residuals. Consequently

\[
\boxed{
\text{realized syzygy}+\text{cancellable pivot}
\Longrightarrow
\text{safe deletion of one residual cell}.}
\tag{56.16}

For `(x,y,x+y)`, every pivot is a unit and any one cell can be removed. For
`(2x,2y,x+y)`, deletion is safe over the integers and odd moduli but fails
over the tested even moduli. Closure of the syzygy alone is not enough.

This is an adapter for declared additive residual sections; it does not
reinterpret the native one-operation ETP magma as a ring.

## 11. Metric geometry is the quadratic residual shadow

For a chosen positive-definite target metric, define

\[
E(v)=\|Av\|^2,
\qquad A=d_{k-1}.
\]

Then

\[
\boxed{
E(v)=v^TA^TAv,
\qquad
\operatorname{Hess}E=2A^TA.}
\tag{56.17}

All 625 exact panels verify the formula. Positive energy vanishes precisely
when the residual closes.

Signed orthogonal folds preserve the tested Frobenius energy on all 64
panels. An invertible shear changes the energy from 6 to 11 while preserving
the zero locus. Hence isometric folds preserve lengths, while general
invertible folds preserve closure only.

Two guards are essential. The real boundary `(1,sqrt(2))` has the real zero
mode `(-sqrt(2),1)` but no nonzero integral syzygy. An indefinite metric makes
the nonzero residual `(1,1)` isotropic. Metric kernels recover relations only
under positivity and coefficient compatibility.

## 12. EML branch occurrences form a deck complex

For

\[
E(x,y)=e^x-\operatorname{Log}y,
\]

continuation by winding `w` shifts the gate by `-2 pi i w`. Three declared
logarithm occurrences therefore give the relative residual

\[
B(w_0,w_1,w_2)
=(w_0-w_1,w_1-w_2,w_2-w_0).
\tag{56.18}

Its edge coordinates satisfy

\[
\boxed{r_{01}+r_{12}+r_{20}=0.}
\tag{56.19}

Five of 125 bounded panels are relatively flat, but only one is absolutely
flat. The four extra points are diagonal deck shifts. Exponentiation kills
every integral edge residual, and each tested modular projection creates
additional false integral zeros.

This gives EML a genuine higher object: multiple logarithm branches form an
incidence complex whose cycle is a syzygy. The result covers affine
combinations of declared logarithm shifts. Arbitrary nested EML gates remain
nonlinear and need cellwise branch transport.

## 13. Reflective discovery reveals the deck Laplacian

The second-order reflective fibre retains twelve optional fields over the
presentation fibre. Twenty opaque candidates survived a blinded 416-item
grammar. Standard-library clean-room reconstruction reduced them through
explicit sign, scale, and premise proofs to seven scoped classes across
16,860 fresh panels.

Six classes reconstructed campaign laws. The seventh exposed a new
cross-line relation. For the deck incidence map `B` in (56.18),

\[
\boxed{
\|Bw\|^2=w^TL_{K_3}w,
\qquad
\operatorname{Hess}\|Bw\|^2=2L_{K_3},}
\tag{56.20}

where

\[
L_{K_3}=
\begin{pmatrix}
2&-1&-1\\
-1&2&-1\\
-1&-1&2
\end{pmatrix}.
\tag{56.21}

The kernel of `L_{K_3}` is exactly the diagonal deck lattice over the tested
integer carrier and the diagonal real line in the formal metric shadow.

This is the clearest self-catalytic result of the campaign. The EML branch
adapter supplied an incidence operator; the metric adapter automatically
supplied its graph Laplacian; the zero mode recovered precisely the branch
information lost by relative comparison. Reflection made the intersection
visible, while independent reconstruction established it.

## 14. Reflective architecture

The chart now has the finite architecture

\[
\boxed{
\text{ranked chart}
\leftarrow
\text{presentation witness fibre}
\leftarrow
\text{second-order witness fibre}.}
\tag{56.22}

The new fibre retains higher maps, full residuals, nonabelian quotients,
identity species, realization, transport, proof paths, factor support, fold
correction, ETP pivot certificates, metric frames, and EML deck cycles.

Thirteen gated productions and a six-guard homological-syzygy sieve reject:

- incompatible shapes;
- specialization without integral reconstruction;
- scalar shadows without full residuals;
- closure promoted to realization;
- missing domain or branch guards; and
- proof compression without a verified cell.

Search raises review requests only. Equal output and equal score do not pack
derivations. A verified higher proof cell must record why they agree.

## 15. Formal spine

[env-lean/EnvLean/SecondOrderResidualGeometry.lean](env-lean/EnvLean/SecondOrderResidualGeometry.lean)
contains 33 theorems in eight groups:

1. curved residual towers and Bianchi compatibility;
2. higher boundary factorization;
3. proof curvature and context covariance;
4. unit and cancellable-pivot deletion;
5. factor support and a zero-divisor control;
6. deck incidence, Laplacian energy, Hessian, positivity, and an indefinite
   control;
7. relative cell state/species distinctions; and
8. optional reflective packing and proof-cell admission.

It compiles with Lean 4.33.0, warnings as errors, and no proof escapes. The
formal file intentionally does not claim crossed-module realization, free
Fox calculus, analytic continuation, general scheme support, FDT, or global
reflective completeness.

## 16. What became easier

Several questions that required unrelated techniques now reduce to one
workflow.

### Does a proposed higher object close?

Compute `Omega_k`. If nonlinear, compute the based quotient first and then
its linearization.

### Why does it close only on part of parameter space?

Factor the residual-entry ideal. Distinguish a structural syzygy component
from degeneration or zero-divisor components.

### What did a fold lose?

Compute the curvature transport or the right side of (56.3).

### May a proof/constraint cell be removed?

Require a realized higher syzygy and a cancellable pivot.

### Is a zero metric mode a genuine relation?

Check positivity, coefficient compatibility, integral lifting, and
realization.

### Are two rewrite routes genuinely coherent?

Compute proof curvature before passing to the edge chain, and retain the
supplied comparison cell.

### Which EML branch information was lost by phase or relative comparison?

Retain the based winding vector. Its incidence kernel and Laplacian zero mode
identify the global deck shift.

These are not merely shorter calculations. The framework records which
mathematical category each answer belongs to and prevents a correct shadow
from being promoted beyond its lifting theorem.

## 17. Consequences for the global theory

The campaign strengthens the emerging global picture in four ways.

First, **residual is recursive**. A relation can fail, and relations among
those failures can fail again. The Bianchi law gives compatibility without
prematurely imposing flatness.

Second, **fold is curvature-aware**. A fold is not only a quotient or
compression; its exact defect is another object in the same residual tower.

Third, **metric and factorization are diagnostics of the same residual**.
Factor support describes where it vanishes; Gram/Hessian geometry describes
its quadratic stiffness. Neither replaces the residual or its coefficients.

Fourth, **separate syntax lineages become realizations of relative attachment
geometry**. Presentation identities, Squier comparisons, ETP proof-fibre
syzygies, and EML branch cycles all instantiate a boundary/identity pattern,
while their species and realization rules remain typed.

This is closer to a global theory because the common object is no longer a
metaphor such as “everything is a complex”. It is an executable packet with
transport laws, loss boundaries, and cross-line theorems.

## 18. Frozen conclusions and open frontier

Frozen within the declared scopes:

- the residual tower and Bianchi compatibility;
- independence of adjacent exactness conditions;
- nonabelian secondary residuals and higher Fox transport;
- controlled higher presentation covariance;
- the strict observer ladder;
- proof curvature for the Squier fixture;
- relative object-per-dimension through rank four;
- the displayed higher Fitting support decomposition;
- curved fold-homotopy correction;
- coefficient-sensitive ETP deletion;
- positive metric Gram/Hessian laws and controls;
- affine EML deck-cycle syzygy;
- deck-incidence Laplacian synthesis;
- safe second-order reflection and clean-room reconstruction.

Open:

1. realize general identities among relators as crossed-module or topological
   higher cells;
2. construct a complete nonabelian higher Fox calculus;
3. extend covariance to the full Tietze groupoid;
4. prove FDT or the required Squier exactness beyond existing fragments;
5. globalize higher Fitting support and zero-divisor strata;
6. transport branches through arbitrary nonlinear EML networks;
7. classify canonical/integral metric lifts and distortions;
8. construct a genuine categorical fibration of the witness layers;
9. test on external mathematical subjects and corpora; and
10. determine completeness or convergence properties of the homological
    reflective sieve.

The campaign therefore freezes a new theorem layer while leaving the
ontology open.

> **Freeze evidence, not ontology.**
