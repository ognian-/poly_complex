# Theory 48 — Distortion cocycles and associahedral observer geometry

Status: promoted scoped synthesis through Work 702.

Date: 2026-09-01.

## 1. The associahedron is a comparison carrier

Theory 47 retained the geometry lost by a fold as an effective observer and
a typed residual.  The present theory studies what happens when the fold is
not isometric and when many legal compositions occupy one higher complex.
The basic metric datum is not a scalar error but the symmetric form

\[
\Delta_J=J^{\mathsf T}G_BJ-G_A
\tag{48.1}
\]

for a typed linear map

\[
J:(A,G_A)\longrightarrow(B,G_B).
\]

The associahedron then supplies a finite geometric carrier on which distinct
parenthesizations, facet products, analytic evaluations, coefficient
residues, and proof shells can be compared.  It does not force those
observers to agree.  Its role is more precise:

\[
\boxed{
\text{one incidence carrier}
+\text{ several typed observers}
+\text{ explicit adapters and residuals}.}
\tag{48.2}
\]

The common object is therefore a **relative observer packet**, not one
universal metric or residual.

## 2. Distortion is a transported additive cocycle

For composable typed metric maps

\[
(A,G_A)\xrightarrow{K}(B,G_B)\xrightarrow{J}(C,G_C),
\]

the distortion form satisfies

\[
\boxed{
\Delta_{JK}=K^{\mathsf T}\Delta_JK+\Delta_K.}
\tag{48.3}
\]

This identity is exact for arbitrary rectangular linear maps.  It requires
neither invertibility nor positivity.  Under a change of source coordinates
\(S\), the form transforms by congruence:

\[
\Delta_{JS}=S^{\mathsf T}\Delta_JS.
\tag{48.4}
\]

Consequently rank and inertia are intrinsic to the typed source fibre.
Positive-semidefinite distortions are closed under composition, but general
distortions can cancel after transport.  Hence neither a norm of
\(\Delta_J\) nor the statement \(\Delta_J=0\) has the cocycle's full
meaning.

The pair \((G_A,\Delta_J)\) reconstructs the pulled-back target metric
\(J^{\mathsf T}G_BJ\).  The defect alone does not reconstruct either metric
or the map.  A zero defect means an isometric embedding on the declared
source; it does not imply that \(J\) is invertible or surjective.

## 3. Fold-compatible maps split distortion into three pieces

Write a positive fold metric in completed-square coordinates

\[
\|(h,v)\|_G^2
=\|h\|_S^2+\|v+Ah\|_V^2.
\tag{48.5}
\]

A fold-compatible map has triangular coordinates

\[
J(h,v)=(Ph,Qv+Rh).
\]

Between source and target splittings, define the optimal-section mismatch

\[
C=R+A_1P-QA_0.
\tag{48.6}
\]

The full distortion is reconstructed by:

1. the effective distortion \(P^{\mathsf T}S_1P-S_0\);
2. the vertical distortion \(Q^{\mathsf T}V_1Q-V_0\); and
3. the mismatch \(C\), including its cross terms.

For two composable fold maps,

\[
\boxed{C_{21}=Q_2C_1+C_2P_1.}
\tag{48.7}
\]

The effective and vertical forms obey their own transported cocycles.  These
three laws reconstruct the full composite distortion and provide one common
normal form for every parenthesization.  The same statement persists in the
range-compatible singular sector after harmonic-kernel gates, and in an
invariant sector after orbital compression.

The Schur complement of a full distortion is not, in general, the effective
distortion.  Erasing \(C\) loses genuine geometry even when the effective
and vertical pieces vanish.

## 4. The full form controls local Euclidean observables

Fixing the source Gram form, equation (48.1) reconstructs every pulled-back
Gram pairing.  Polarization then recovers squared lengths and angles; a
determinant recovers squared volume; and

\[
G_A^{-1/2}J^{\mathsf T}G_BJG_A^{-1/2}
\tag{48.8}
\]

gives relative singular values, anisotropy, and conditioning.

These are distinct releases of the same form.  Length multisets need
incidence to recover a simplex.  Spectra do not retain eigenvectors.
Volumes retain only a determinant.  Analytic angles require a branch choice.
Local angles become curvature only after a surrounding incidence fan is
supplied.

Thus a failed isometry can retain exact quantitative information about
length, angle, volume, energy, spectrum, and conditioning without promoting
any scalar summary to the ontology.

## 5. Cellular assembly transports distortion between dimensions

For a two-term complex

\[
C_1\xrightarrow{d}C_0
\]

with degreewise metric changes \(\Delta_1,\Delta_0\), the induced quadratic
energy defect is

\[
\boxed{\Delta_{\mathrm{energy}}
=\Delta_1+d^{\mathsf T}\Delta_0d.}
\tag{48.9}
\]

This is the first exact metric law for object-per-dimension: a defect on
objects in one degree contributes through incidence to an observer in the
adjacent degree.

When the metrics are transported with a chain map, adjoints and Hodge
operators transport exactly.  Replacing a transferred metric with a fresh
unit metric generally fails.  Schur or Kron elimination preserves minimized
boundary energy, not the full interior spectrum.  A path of \(m\) unit
resistors may be collapsed to one edge only after its surviving metric is
changed to the effective resistance \(m\), equivalently conductance \(1/m\).

Real Hodge data does not by itself recover integral torsion.  Incidence,
coefficient ring, and metric remain separate fields in the packet.

## 6. Gram residuals meet rigidity and factorization

For a centered point configuration \(P\), its Gram matrix

\[
G=P P^{\mathsf T}
\]

and its complete squared-distance matrix determine one another linearly.
Complete-edge residuals are therefore linear images of Gram residuals.

For a partial edge set, the derivative of the squared-length map is the
rigidity matrix.  Its kernel records infinitesimal motions; the cokernel
records equilibrium stresses.  This supplies a local obstruction theory for
metric realization, but an infinitesimal stress is not by itself a finite
infeasibility certificate.

A product realization has block-diagonal Gram form only when its factor
directions are orthogonal.  Cross blocks measure metric coupling.  This is
independent of polynomial factorization, and a Gram class does not classify
integral factor frames.

## 7. One associahedral complex carries several exact geometries

For polygon sizes \(n=4,5,6,7\), independent noncrossing-diagonal
enumeration gives

\[
2,\ 5,\ 14,\ 42
\]

triangulations and

\[
1,\ 5,\ 21,\ 84
\]

flip edges.  The same labelled face complex supports exact convex GKZ,
Loday, and kinematic realizations.

The combinatorial flip metric has full dihedral symmetry.  Starting at
\(n=5\), the normalized Euclidean edge profiles of the three selected
realizations are pairwise distinct and their metric stabilizers have order
two in the bounded panel.  Therefore

\[
\boxed{
\text{face complex}\ne
\text{flip metric}\ne
\text{chosen Euclidean realization}.}
\tag{48.10}
\]

This is not a defect in the associahedron.  It is the reason the same carrier
can compare several observers without identifying them.

## 8. Facet products pass three separate gates

A diagonal \(d\) splits an \(n\)-gon into polygons of sizes \(p,q\), and its
associahedral facet has the exact combinatorial product

\[
K_{p-1}\times K_{q-1}.
\tag{48.11}
\]

For the 84 labelled facet-realization comparisons at \(n=5,6,7\), this
product identification divides into:

\[
\begin{array}{c|r}
\text{gate}&\text{accepted comparisons}\\ \hline
\text{combinatorial product}&84\\
\text{affine product}&45\\
\text{isometric product}&15
\end{array}
\tag{48.12}
\]

Twenty-five of the affine maps are conformal in the declared comparison
metric.  A metric distortion form is assigned only after the affine gate;
there is no canonical linear defect for a nonaffine interpolation.

In this bounded panel affine exactness is equivalent to the right factor
having size at most four, equivalently to the rooted chord span satisfying
\(j-i\ge n-3\).  All three selected realization families share the same
five-facet window

\[
W_n=\{(0,n-3),(0,n-2),(1,n-2),(1,n-1),(2,n-1)\}.
\tag{48.13}
\]

This is a theorem for \(n=5,6,7\), not an all-\(n\) theorem.

## 9. Nested folds have associahedral semantic coherence

For an ordered chain of fold-compatible maps, every parenthesization has the
same four normal forms:

1. the composite full map;
2. the effective composite;
3. the vertical composite; and
4. the bi-transported mismatch residual.

The square and pentagon paths in the associahedron consequently have zero
semantic holonomy.  This is ordinary associativity of typed composition made
visible on a higher carrier, not a new assumption about arbitrary binary
operations.

The \(K_5\) boundary has 14 vertices, 21 edges, 9 facets, boundary rank
eight, and a primitive rank-one relation supported on all nine facets.
Although every face maps to a flat semantic coherence, the source
two-dimensional shell remains proof relevant until a three-cell filler is
declared:

\[
\boxed{\text{flat semantic image does not manufacture a proof filler}.}
\tag{48.14}
\]

## 10. The near-Johnson conflict is an exact scoped residual

The three-dimensional associahedron has 14 vertices, 21 edges, three
quadrilateral facets, and six pentagonal facets.  In the natural
\(D_{3h}\)-symmetric base-truncated triangular-bipyramid family, planar
quadrilaterals force

\[
2r-3=0,
\]

whereas regular pentagons force

\[
r^2-r-1=0.
\]

Their resultant is

\[
\operatorname{Res}_r(2r-3,r^2-r-1)=-1.
\tag{48.15}
\]

Thus exact unit regularity is impossible in this symmetric family.  A frozen
nine-component residual measures nearby convex realizations; one rational
candidate has objective approximately \(0.08421718217\).  This number is a
diagnostic under the declared normalization, not a universal threshold or a
certified global minimum.

The skeleton framework has 15 infinitesimal flexes modulo rigid motions and
no stress, while the face-clique framework is infinitesimally rigid with 21
stresses.  This explains why face geometry supplies constraints absent from
the one-skeleton.  Equation (48.15) is not a global Johnson-solid
impossibility theorem.

## 11. Canonical residues factor beyond metric products

Let \(X_d\) be a variable for every polygon diagonal.  The rational
coefficient

\[
m_n=\sum_T\prod_{d\in T}X_d^{-1},
\tag{48.16}
\]

summed over triangulations, has the exact facet residue

\[
\boxed{
\operatorname{Res}_{X_d=0}m_n=m_p\,m_q.}
\tag{48.17}
\]

All 30 facets for \(n=4,\ldots,7\) satisfy (48.17), and all 82 tested
compatible nested coefficient-residue orders commute.  The factorization
holds across all 84 realization comparisons, including 39 nonaffine and 30
affine-but-nonisometric cases.  It also holds on all nine \(K_5\) facets
despite the symmetric near-Johnson obstruction.

Canonical boundary recursion is therefore orthogonal to affine and
isometric realization.  The coefficient calculation does not certify
differential orientation signs, identify different Euclidean realizations
with one kinematic embedding, or establish an amplituhedron equivalence.

## 12. Raw EML exposes an associahedral defect

For

\[
E(x,y)=e^x-\log y,
\]

the two ternary bracketings differ at \((0,1,1)\) by exactly

\[
E(E(0,1),1)-E(0,E(1,1))=e.
\tag{48.18}
\]

At the safe four-input point \((1,1,1,1)\), all five associahedral
parenthesizations are pairwise separated by value, first jet, and pullback
jet Gram.  Every flip has nonzero value residual.

The oriented edge differences nevertheless telescope to zero around the
pentagon because they are differences of vertex potentials.  Hence

\[
\boxed{
\text{cycle-sum closedness is not EML semantic coherence}.}
\tag{48.19}
\]

A logarithmic deck period is occurrence sensitive.  A shift by
\(-2\pi i\) in the left input may be killed by the following exponential,
whereas the same shift in the right input survives through the logarithm;
the frozen modulus-square difference is \(4\pi^2\).  An EML adapter must
retain values, jets, domains, branch charts, and left/right occurrence role.

## 13. The old Koszul gap is a coefficient two-cell

For every vertex potential \(P\), the edge difference \(PB\) vanishes on
graph cycles \(BZ=0\).  Stacking polynomial, coordinate, or EML potentials
therefore cannot close the old associahedral graph-to-Koszul gap.  Squared
edge lengths may have nonzero signed cycle sums, but are not additive
cochains and cannot be substituted.

For the minimal two-generator sequence

\[
g=\binom{u}{v},\qquad
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\]

the first syzygy is

\[
d_2=Jg=\binom{-v}{u},
\qquad
d_1d_2=(u\ v)J\binom{u}{v}=0.
\tag{48.20}
\]

Thus the missing object is an oriented, polynomial-weighted coefficient
two-cell, not another scalar graph potential.

For every \(2\times2\) matrix \(A\),

\[
\boxed{JA=\operatorname{cof}(A)J,}
\tag{48.21}
\]

and, with standard Euclidean coefficient metrics,

\[
\boxed{
\Delta_{\operatorname{cof}(A)}
=J\Delta_AJ^{-1}.}
\tag{48.22}
\]

These are polynomial identities and need no invertibility assumption.

## 14. Hodge, cofactor, and distortion form a compositional square

Cofactors compose in the same order:

\[
\operatorname{cof}(BA)
=\operatorname{cof}(B)\operatorname{cof}(A).
\tag{48.23}
\]

Combining (48.3), (48.21), and (48.23) yields

\[
JBA=\operatorname{cof}(B)\operatorname{cof}(A)J
\tag{48.24}
\]

and two conjugate distortion cocycles:

\[
\begin{aligned}
\Delta_{BA}
 &=A^{\mathsf T}\Delta_BA+\Delta_A,\\
\Delta_{\operatorname{cof}(B)\operatorname{cof}(A)}
 &=\operatorname{cof}(A)^{\mathsf T}
   \Delta_{\operatorname{cof}(B)}
   \operatorname{cof}(A)
   +\Delta_{\operatorname{cof}(A)}.
\end{aligned}
\tag{48.25}
\]

This is the campaign's strongest exact intersection.  A generator change,
its coefficient syzygy, oriented Hodge transport, and metric distortion are
not merely analogous; they occupy a commuting polynomial square.

For nonzero real conformal \(A\), the orientation-preserving component
commutes with \(J\), while the orientation-reversing component anticommutes.
The two components may have identical Gram distortion, so orientation is
extra information not recoverable from Gram data alone.

## 15. Relative dimension organizes the observer packet

The 15 frozen adapters occupy four relative dimensions:

\[
\begin{array}{c|c|c}
\text{relative degree}&\text{role}&\text{adapter count}\\ \hline
0&\text{state, value, Gram, generator fibre}&4\\
1&\text{map, flip, branch transport, distortion}&4\\
2&\text{coherence, residue, energy, weighted boundary}&5\\
3&\text{realization obstruction and proof shell}&2
\end{array}
\tag{48.26}
\]

Relative degree records the attachment role:

\[
\boxed{
0:\text{observable},\quad
1:\text{transport/defect},\quad
2:\text{relation among transports},\quad
3:\text{relation among relations}.}
\tag{48.27}
\]

It does not assign one operation to every absolute cell dimension.  The same
associahedron carries metric, analytic, coefficient, canonical-boundary, and
proof observers at different relative degrees.

A mature packet retains, when defined:

1. typed carrier and relative attachment degree;
2. semantic observer, domain, and branch chart;
3. declared adapter or fold map;
4. residual and its transport law;
5. boundary or canonical-residue observer;
6. coefficient, orientation, and provenance fibre; and
7. proof-relevant higher cell or an explicit missing filler.

## 16. Five flatness notions are inequivalent

The campaign separates:

1. **fold flatness** — all parenthesizations have one typed normal form;
2. **potential closedness** — edge differences telescope on cycles;
3. **canonical recursion** — boundary residues factor and nested residues
   commute;
4. **Koszul exactness** — a weighted boundary is killed by the next
   differential; and
5. **proof filling** — a declared higher cell fills a source shell.

Therefore

\[
\boxed{\text{closed}\ne\text{zero}\ne\text{equivalent}\ne\text{filled}.}
\tag{48.28}
\]

Every future claim of coherence must name its observer and its sense of
flatness.

## 17. The realization filtration explains the unification

The bounded associahedral panel has the exact filtration

\[
\boxed{
84\text{ combinatorial/canonical products}
\supset
45\text{ affine products}
\supset
15\text{ isometric products}.}
\tag{48.29}
\]

At \(n=6,7\), the shared five-facet affine window and all three chosen
Euclidean metrics have the same order-two dihedral stabilizer.  Canonical
residues retain all facets and full \(D_n\) covariance.  At \(n=5\), the
affine window is the whole five-facet set and has full dihedral stabilizer,
although each selected Euclidean metric still has stabilizer two.

The nested loss is informative:

- combinatorics knows which products exist;
- canonical residues know their boundary recursion;
- affine geometry knows which labelled product map is linear;
- metric geometry knows which linear maps preserve a pairing;
- Hodge/cofactor data restores orientation forgotten by Gram;
- proof cells record why comparisons commute.

No stage is a failed version of the next.  Each is a release through a
different observer.

## 18. Consequences for the project lineages

**Poly.**  The poly complex gains exact metric and canonical-boundary
observers on one incidence carrier.  Vertex potentials remain useful but do
not exhaust coefficient syzygies.

**Fold and path.**  Non-isometric maps now compose through a transported
defect form and, after a Schur split, through effective, vertical, and
mismatch residuals.  The associahedron records the coherence of alternative
composition orders.

**Factorization.**  Product factorization splits into combinatorial,
canonical-residue, affine, and isometric gates.  Generator changes also act
on minimal syzygies by cofactors.

**ETP and Work2 topology.**  Incidence transports metric defects between
degrees; the Koszul coefficient cell supplies the missing weighted boundary;
and a flat semantic image leaves the source higher shell proof relevant.

**EML.**  The uniform microscopic gate remains expressive, but the
associahedron detects rather than repairs its raw nonassociativity.  A valid
derived adapter must retain analytic and branch data.

**Object per dimension.**  Relative dimension gains two exact laws:
\(d^{\mathsf T}\Delta_0d\) transports metric defect across incidence, and
\(Jg\) supplies an oriented coefficient two-cell.  Higher dimensions record
relations among transports rather than fixed named operations.

**Positive geometry.**  Canonical residues provide a boundary-recursive
observer that survives the loss of affine and metric product structure.

## 19. Verification boundary

The campaign was checked at three independent levels.

1. Every Work archive is deterministic and pins its declared inputs.
2. A separate reflective checker accepted four bounded associahedral
   candidates and two generic two-dimensional Hodge candidates without
   importing the search implementation.
3. A clean-room implementation independently reconstructed ten central
   algebraic identities, the polygon counts and \(K_5\) shell, all 30
   coefficient-residue supports, and the exact EML witnesses.  It detected
   all 30 adversarial mutations.

Ten generic Hodge/cofactor/cocycle statements were also typechecked in Lean:
Hodge square and orthogonality, multiplication and cofactor composition,
both distortion cocycles, their conjugacy, generator naturality, and the
Koszul square-zero identity.

No historical Work was replayed during the clean-room review.

## 20. Nonclaims

Theory 48 does not claim:

- that one scalar norm is a distortion cocycle;
- that the defect form alone reconstructs a typed map;
- that every combinatorial product is affine or isometric;
- that the bounded five-facet window holds for all \(n\);
- that the symmetric near-Johnson resultant is a global Johnson-solid
  impossibility theorem;
- that the numerical near-realization is globally optimal;
- that coefficient residues certify differential orientation signs;
- that the kinematic associahedron is the amplituhedron;
- that raw EML reassociation is a semantic adapter;
- that a telescoping cycle sum supplies semantic coherence;
- that real Hodge data recovers integral torsion;
- that Gram distortion retains orientation;
- that semantic flatness fills a source shell; or
- that all residuals have one universal type.

## 21. The next frontier

The strongest unopened question is a higher, coefficient-sensitive theory of
observer transport.  Three directions are now sharply posed.

1. Extend the Hodge/cofactor square beyond a two-generator complete
   intersection using exterior powers, Fitting data, and syzygy modules.
2. Determine whether the bounded rooted affine window is the shadow of an
   all-\(n\) operadic or fan-theoretic law, while preserving the distinction
   between canonical, affine, and metric gates.
3. Couple branch-aware higher-jet EML packets to coefficient and
   positive-geometry residues without mistaking analytic closedness for
   associativity.

Associahedral and related positive geometries—including amplituhedral
comparisons only after an explicit adapter is constructed—are promising
because they expose boundary recursion, metric realization, and higher
coherence on adjacent but nonidentical carriers.

The global lesson is now stable:

\[
\boxed{
\text{arranging operations in a complex carries meaning because the complex
simultaneously locates observables, transports, relations, and obstructions.}}
\tag{48.30}
\]

The geometry is valuable not because it makes every observer equal, but
because it makes their exact agreements, losses, and missing adapters
visible.

> **Freeze evidence, not ontology.**
