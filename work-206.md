# Work 206 — factor-fold subdivision and exact base change

Status: complete.

Date: 2026-08-28.

Second work of the Interacting Resolution Base-Change campaign.

## 1. Outcome

Work 206 constructs the first literal same-fold resolution square of the
campaign.  Work 199's three-legged factor-defect star folds to an interval;
subdividing every source arm and the target edge gives a second integral
resolution:

\[
\begin{array}{ccc}
(4,3)&\xrightarrow{F}&(2,1)\\
\downarrow I_S&&\downarrow I_T\\
(7,6)&\xrightarrow{F'}&(3,2).
\end{array}
\tag{206.1}
\]

The square commutes in degrees zero and one.  Both vertical maps have explicit
collapses and chain homotopies, and those homotopies are compatible with the
fold.  The induced kernel comparison is itself a deformation retract, while
the induced cone comparison is a chain map with an exact left inverse.

This is one exact factor-sector base-change instance.  It is not yet the
generic theorem scheduled for Work 214.

## 2. The coarse fold

The source vertices are three defect leaves and one released state:

```text
L0, L1, L2, R.
```

Each edge \(e_i:L_i\to R\).  The target is the interval
\(t:P\to R\).  The fold maps every \(L_i\) to \(P\), every \(e_i\) to
\(t\), and \(R\) to itself.

Its matrices have ranks \((2,1)\), commute with the boundaries, and are
degreewise surjective.  The kernel has ranks \((2,2)\) and differential

\[
d_K=-I_2.
\tag{206.2}
\]

Thus the coarse kernel is contractible and the coarse cone has ranks
\((2,5,3)\) with zero homology.

## 3. The subdivided fold

Insert a midpoint \(M_i\) on each source arm and one midpoint \(M\) on the
target interval.  The refined source and target bases are

```text
source vertices  L0 L1 L2 M0 M1 M2 R
source edges     e00 e01 e10 e11 e20 e21
target vertices  P M R
target edges     t0 t1.
```

The refined fold maps all leaves to \(P\), arm midpoints to \(M\), and the
release to \(R\); first and second half-edges map to \(t_0\) and \(t_1\).
It is degreewise surjective and an exact chain map.

The subdivision maps send

\[
e_i\longmapsto e_{i0}+e_{i1},
\qquad
t\longmapsto t_0+t_1.
\tag{206.3}
\]

Both degrees of (206.1) commute.  The collapse sends each midpoint to the
release endpoint, retains each first half-edge as its coarse edge, and kills
the second half-edge.

## 4. Explicit vertical deformation retracts

For every arm, the homotopy is supported at the midpoint:

\[
H(M_i)=-e_{i1},
\qquad H(L_i)=H(R)=0.
\tag{206.4}
\]

The target homotopy similarly has \(H(M)=-t_1\).  In source and target,

\[
PI=\mathrm{id},
\qquad
\mathrm{id}-IP=dH+Hd.
\tag{206.5}
\]

All eight component identities hold integrally.  Moreover,

\[
F'H_S=H_TF'
\tag{206.6}
\]

on the refined degree-zero basis.  The deformation is therefore compatible
with the fold, not merely a pair of unrelated homotopy equivalences.

## 5. Kernel transport

The refined kernel separates leaf and midpoint differences.  In two-by-two
block form its differential is

\[
d_{K'}=
\begin{pmatrix}
-I&0\\
 I&-I
\end{pmatrix}.
\tag{206.7}
\]

It is unimodular, so the refined kernel of ranks \((4,4)\) is acyclic.  The
coarse-to-refined kernel inclusion is

\[
J_0=\binom{I}{0},
\qquad
J_1=\binom{I}{I}.
\tag{206.8}
\]

Projection onto the first blocks is a left inverse.  The kernel homotopy

\[
H_K=
\begin{pmatrix}0&0\\0&-I\end{pmatrix}
\tag{206.9}
\]

satisfies both deformation identities.  Ten additional basis equations
verify that these matrices are the restrictions of the source subdivision
and collapse, rather than an abstract isomorphism chosen afterward.

## 6. Cone transport

The refined cone has ranks

\[
(3,9,6)
\tag{206.10}
\]

and is acyclic.  The block map induced by \((I_S,I_T)\) commutes with both
cone boundaries.  The collapses induce the reverse cone map, and its composite
with the inclusion is the identity in all three degrees.

Thus this square transports the cone quasi-isomorphically.  The conclusion is
earned from the commuting fold square and compatible vertical resolutions;
it is not inferred from common terminal semantics.

## 7. COPY ideal and the normal direction

The subdivision does not change the boundary polynomial variables.  Hence its
boundary algebra map is the identity on

\[
\mathbb Z[x_L,x_R,y,z]
\tag{206.11}
\]

and transports

\[
\delta=x_R-x_L\longmapsto\delta.
\tag{206.12}
\]

Both projection errors remain

\[
p_f-x_L(y+z)=\delta z,
\qquad
p_f-x_R(y+z)=-\delta y.
\tag{206.13}
\]

The conormal generator \([\delta]\in I/I^2\) also maps to itself.  Five
symbolic identities and all 81 \(\mathbb F_3\) assignments pass; each naive
projection still has 36 failures and the diagonal has none.

This ties factor topology and first-order normal data through an explicit
boundary algebra map.  The ideal is supplied algebraically, not recovered
from homology.

## 8. The minimal broken square

Replace the target subdivision by the valid interval map

\[
P\mapsto M,
\qquad R\mapsto R,
\qquad t\mapsto t_1.
\tag{206.14}
\]

It is a chain map and a quasi-isomorphism between contractible intervals.  It
preserves the released endpoint, while the source vertical map remains the
same deformation-retract inclusion.

Nevertheless, both fold-square defects have rank one.  The pending interface
is sent to \(M\) on one route and \(P\) on the other.  Therefore

\[
\boxed{
\text{good vertical maps plus terminal agreement}
\not\Rightarrow
\text{a commuting typed fold square}.}
\tag{206.15}
\]

The missing hypothesis is literal chain-square commutation respecting the
typed pending interface.

## 9. Scope

Work 206 proves one exact resolution square and retains one exact broken
square.  It does not claim:

* a generic base-change theorem;
* occurrence faithfulness from acyclic kernels or cones;
* a unique preferred subdivision;
* that the COPY ideal follows from topology;
* that \(I/I^2\) is complete numerical-error semantics; or
* any EML, branch, proof, or interacting-index conclusion.

## 10. Verification

The release gate checks all integral boundaries and maps, both fold squares,
three deformation retracts, ten kernel-basis compatibility equations, both
cones, the COPY ideal and \(\mathbb F_3\) census, the broken square, and
fifteen focused mutations.

The report identifier is

```text
Coh_poly/work206-factor-resolution-base-change/v1
```

with digest

```text
c2e4c3ae0fdc37bd236a1bc378f5e0c7c4f8f3bb150f3f3fc3255f31094ab164
```

Work 207 will now test whether the guarded EML occurrence fold admits an
independent second resolution with the same exact pattern.
