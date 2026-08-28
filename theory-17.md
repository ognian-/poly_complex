# Arithmetic Polyhedral Complexes — Differential Constraint Duality

## Abstract

Works 271–284 connect systems of equations, infinitesimal variation,
factor-resolution degree, cellular topology, discrete calculus, EML, and fold
history without identifying their operators.

The central promoted result is the **Typed Constraint–Koszul–Simplex Duality
Theorem**.  For a finite constraint list

\[
f=(f_0,\ldots,f_{n-1}),
\]

the subset-indexed Koszul carrier has boundary

\[
d_f(e_I)=\sum_{i_k\in I}(-1)^k f_{i_k}e_{I\setminus\{i_k\}},
\tag{17.1}
\]

and satisfies \(d_f^2=0\).  A coefficient map sending every \(f_i\) to one
turns (17.1) into augmented simplex incidence, with Koszul degree \(p\)
mapping to cellular dimension \(p-1\).  Dualizing gives simplicial cochains
and Stokes.  On the ordered tetrahedron, the Alexander–Whitney cup product
makes those cochains a genuine differential graded algebra.

For the campaign's regular four-constraint system, the Koszul carrier resolves
the constraint quotient and specializes exactly to the promoted cellular
\(Q/H/K\) tetrahedron.  The map is preserving but nonreflective.  Constraint
semantics, factor semantics, cellular coherence, and differential forms share
a boundary interface while retaining different information.

The accompanying probes add three further bridges:

\[
\boxed{
\begin{aligned}
\text{equations} &\longrightarrow \text{Jacobian/conormal tangents},\\
\text{EML DAG} &\longrightarrow \text{forward jets and reverse occurrence folds},\\
\text{relative solution relation} &\longrightarrow \text{cover topology and monodromy}.
\end{aligned}}
\tag{17.2}
\]

Thus object-per-dimension gains a new native reading: dimensions can index
constraints, syzygies, coherences among syzygies, cellular chains, or forms,
linked by typed functors rather than one fixed ontology.

## 1. Immutable predecessor boundary

Theory and Ledger 16 remain byte-identical:

```text
77342d0581e30fef19a20e6f15207097d1a9072afcecb4eb6ac83ed067369d3c  theory-16.md
ae69e0e189d7fbf5f75af574282628d2545895a900bc4211389e1efcf7f25cde  theorem-ledger-16.json
```

The present theory is additive.  It uses the native cellular tetrahedron and
Taylor recurrence of Theory 16 but does not alter their claims or replay their
campaign.  Works 271–283 provide the new evidence; Work 284 reconstructs its
matrices and laws independently before publication.

## 2. Discovery surface

| work | question | exact outcome |
|---:|---|---|
| 271 | which differentials may be compared? | six distinct typed operators, five fixtures, falsifiers, and a frozen 45-point tournament |
| 272 | can constraint cells compose? | guarded existential composition is associative in the finite panel; independent occurrences change the relation |
| 273 | where do derivatives enter equations? | dual-number coefficient, Jacobian tangent, and conormal generator agree exactly |
| 274 | do branch and singularity coincide? | no: the root source is smooth but its projection ramifies; the cusp is genuinely singular |
| 275 | can constraints be object-per-dimension? | a regular three-constraint Koszul carrier has native constraint, pair-syzygy, and tertiary degrees; a nonregular \(H_1\) survives |
| 276 | does the factor carrier meet \(Q/H/K\)? | four constraints specialize to the tetrahedral vertices, edges, faces, and volume with all boundary squares exact |
| 277 | is there a real calculus product? | simplicial cochains with Alexander–Whitney cup form a DGA; strict cochain graded commutativity fails |
| 278 | what does integration mean? | chain–cochain pairing, Stokes, subdivision, interval FTC, and integration by parts are exact; unrestricted antiderivatives fail |
| 279 | can an ODE be a constraint complex? | six compatible finite jets for \(y'=y\), determinant \(N!\), and a characteristic-two obstruction |
| 280 | what does fold add to AD? | reverse cotangents sum over provenance-bearing occurrences; last-write semantics fails |
| 281 | can a solution relation carry topology? | equal fibers and slopes support covers with different monodromy and homology |
| 282 | does the exact spine remain virtual? | \(10^{12}\) independent fibers and \(52\cdot10^{12}\) Stokes laws remain symbolic under closed observations |
| 283 | what survives the tournament? | the typed atlas scores 45/45; a one-ontology tie is vetoed; the duality theorem is promoted |
| 284 | does a fresh construction agree? | 2,062 independent checks, zero failures, and 12 post-seal promotion comparisons |

## 3. Typed operators

The campaign distinguishes six structures.

### Definition 17.3.1 — cellular boundary

\[
\partial:C_k\longrightarrow C_{k-1},\qquad \partial^2=0.
\tag{17.3}
\]

This records oriented incidence.

### Definition 17.3.2 — Hom differential

For a homogeneous map of degree \(r\),

\[
\delta(f)=d_Df-(-1)^rf d_C.
\tag{17.4}
\]

This is the source of the alternating \(Q/H/K\) signs.  It is not ordinary
functional differentiation.

### Definition 17.3.3 — ordinary derivation and jet lift

A derivation \(D:A\to M\) satisfies

\[
D(ab)=D(a)b+aD(b).
\tag{17.5}
\]

The first-jet lift sends

\[
(x,\dot x)\longmapsto (f(x),D f_x\dot x).
\tag{17.6}
\]

In general \(D^2\ne0\); explicitly, \(D^2(t^2)=2\).  Jet order is not chain
degree.

### Definition 17.3.4 — exterior/cellular coboundary

\[
d:C^p\longrightarrow C^{p+1},\qquad d^2=0.
\tag{17.7}
\]

It becomes a differential graded algebra only after a compatible product is
supplied and the graded Leibniz law is proved.

### Definition 17.3.5 — integration pairing

\[
\langle-,-\rangle:C^p\times C_p\longrightarrow R.
\tag{17.8}
\]

Discrete Stokes is

\[
\langle d\omega,c\rangle=\langle\omega,\partial c\rangle.
\tag{17.9}
\]

The pairing is definite integration over a chain.  It is not an unrestricted
inverse to \(d\).

## 4. Constraint complexes

### Definition 17.4.1 — guarded constraint cell

A guarded constraint cell has boundary variables \(b\), internal variables
\(u\), equations \(F(b,u)=0\), and guards \(S(b,u)\ne0\).  Its boundary
semantics is the constructible relation

\[
\mathcal R_F=\{b:\exists u, F(b,u)=0,\ S(b,u)\ne0\}.
\tag{17.10}
\]

Composition identifies common boundary variables, conjoins equations and
guards, and existentially projects the glued variables.

For the inverse and addition cells,

\[
xu=1,qquad v=u+z,
\tag{17.11}
\]

the composite is \(v=x^{-1}+z\), \(x\ne0\).  Over \(\mathbb F_5\), the local
relations have 4 and 25 tuples and the composite has 20.  Leaving the two
occurrences of \(u\) independent produces 100 tuples.

### Proposition 17.4.2 — closure does not preserve guarded semantics

Eliminating \(y\) from \(xy-1=0\) gives the zero ideal in \(\mathbb Q[x]\),
whose algebraic set is the whole line.  The actual projection is \(x\ne0\).
Therefore elimination closure cannot replace the guarded relation.

## 5. Infinitesimal solution semantics

Let \(I=(f_1,\ldots,f_m)\subset R\) and \(A=R/I\).  The conormal map is

\[
I/I^2\longrightarrow\Omega_R\otimes_R A,qquad [f_i]\longmapsto df_i.
\tag{17.12}
\]

At a solution \(p\), a tangent \(v\) obeys

\[
J_F(p)v=0.
\tag{17.13}
\]

This is exactly the coefficient of \(\varepsilon\) in

\[
F(p+\varepsilon v)\pmod{\varepsilon^2}.
\tag{17.14}
\]

The inverse, root, and composite fixtures verify (17.12)–(17.14) exactly.
For \(y^2=x\) at \((4,2)\), \(dy/dx=1/4\), agreeing with the EML square-root
jet.  At the origin the full Jacobian \((-1,0)\) still has rank one, while the
vertical derivative vanishes: the source curve is smooth and the projection
ramifies.  For the cusp \(y^2=x^3\), the full Jacobian vanishes and the tangent
space jumps to dimension two.

## 6. Constraint–Koszul–simplex duality

### Theorem 17.6.1 — generic subset boundary

Let \(R\) be a commutative ring and \(f_0,\ldots,f_{n-1}\in R\).  Let
\(K_p(f)\) be free on \(p\)-element subsets of \(\{0,\ldots,n-1\}\), with
boundary (17.1).  Then \(d_f^2=0\).

#### Proof

For each unordered pair \(i_a,i_b\in I\), deleting \(i_a\) then \(i_b\)
and deleting \(i_b\) then \(i_a\) produce the same coefficient
\(f_{i_a}f_{i_b}\) and opposite incidence signs.  Commutativity of \(R\)
therefore cancels every codimension-two face.  ∎

### Theorem 17.6.2 — simplex specialization

If a coefficient morphism sends every \(f_i\) to one, the specialized
boundary is the augmented oriented simplex boundary.  Under

\[
K_p(f)\longrightarrow C_{p-1}(\Delta^{n-1}),
\tag{17.15}
\]

the subset bases agree literally.

For four constraints the ranks are

\[
1,4,6,4,1,
\tag{17.16}
\]

and degrees one through four map to cellular vertices, \(Q\)-edges,
\(H\)-faces, and the \(K\)-volume.  The three nonaugmented boundary matrices
are exactly those of Theory 16.

The map is nonreflective: \(f_1-f_2\ne0\) can specialize to zero.  At an
actual solution all \(f_i\) specialize to zero, producing zero Koszul
differentials rather than cellular incidence.

### Proposition 17.6.3 — regular and nonregular controls

The compositional sequence

\[
xu-1,\quad v-u-z,\quad w+v,\quad t-w-s
\tag{17.17}
\]

is regular: the first quotient is a domain and the remaining monic linear
constraints successively eliminate \(v,w,t\).  Hence its Koszul complex
resolves the quotient.

For \((x^2,xz)\), the primitive cycle \((z,-x)\) is not a Koszul boundary:
the standard boundary is \((-xz,x^2)=-x(z,-x)\).  Thus \(H_1\ne0\), despite
\(d^2=0\).

## 7. Discrete forms and integration

For the ordered tetrahedron, the Alexander–Whitney product is

\[
(\alpha\smile\beta)(v_0,\ldots,v_{p+q})
=\alpha(v_0,\ldots,v_p)\beta(v_p,\ldots,v_{p+q}).
\tag{17.18}
\]

The campaign verifies on all basis forms:

\[
d^2=0,
\qquad
d(\alpha\smile\beta)=d\alpha\smile\beta+(-1)^p\alpha\smile d\beta,
\tag{17.19}
\]

associativity, and the constant-one unit.  Counts are 14 square-zero checks,
132 Leibniz checks, and 1,816 associativity checks.  Strict graded
commutativity fails on cochains.

All 52 basis Stokes pairings pass.  On \([0,1]\), values \(3\) and \(11\)
give

\[
\int_{[0,1]}df=8=f(1)-f(0).
\tag{17.20}
\]

Subdivision through value \(7\) gives \(4+4=8\), with the midpoint boundary
canceling.  A nonclosed edge form has no potential; any existing potential is
ambiguous by a constant.

## 8. Differential equations as finite constraints

For \(y(t)=\sum a_kt^k\), the order-\(N\) constraint for \(y'=y\) is

\[
(k+1)a_{k+1}-a_k=0\quad(0\le k<N),\qquad a_0=c.
\tag{17.21}
\]

Its Jacobian determinant is \(N!\).  Over \(\mathbb Q\), initial data gives a
unique compatible finite jet.  For \(c=3\), the sixth jet is

\[
(3,3,3/2,1/2,1/8,1/40,1/240).
\tag{17.22}
\]

Over \(\mathbb F_2\), \(a_1=a_0=1\) is consistent at order one, but the next
equation becomes \(0=a_1\).  Finite formal consistency is coefficient-sensitive
and does not prove analytic existence or convergence.

## 9. EML, jets, and fold provenance

On \(y>0\),

\[
E(x,y)=e^x-\log y,qquad dE=e^x dx-\frac{dy}{y}.
\tag{17.23}
\]

Reverse mode sends \(\bar z\) to

\[
\bar x=\bar z e^x,qquad \bar y=-\bar z/y.
\tag{17.24}
\]

If several occurrence paths share a source, their cotangents add at the fold.
For \(x^2+x\) at \(x=2\) with output adjoint 3, the occurrence contributions
are \(6,6,3\), hence the folded adjoint is 15.  Retaining only the last write
returns 3 and fails.

The fold therefore carries derivative provenance: path, source, semantic
role, local derivative, incoming adjoint, and contribution.  Equal primal
values do not authorize merging unequal occurrence tangents.

## 10. Relative solution topology

Over \(\mathbb C^*\), \(y^2=x\) is a connected double cover.  At \(x=1\), it
and a trivial double cover both have fiber \(\{-1,+1\}\) and local slopes
\(\{-1/2,+1/2\}\).  Their cellular boundaries are

\[
d_1^{\mathrm{root}}=
\begin{pmatrix}-1&1\\1&-1\end{pmatrix},
\qquad
d_1^{\mathrm{triv}}=0.
\tag{17.25}
\]

Consequently their \((H_0,H_1)\) ranks are \((1,1)\) and \((2,2)\).  One
base circuit swaps root sheets; two circuits return them.  Both covers forget
by chain maps to the same base loop.

The local EML macro

\[
\sqrt{x}=\exp\!\left(\tfrac12\operatorname{Log}x\right)
\tag{17.26}
\]

switches sign after one turn because \(\operatorname{Log}\) changes by
\(2\pi i\).  The discriminant \(4x\) and vertical derivative \(2y\) locate
the excluded branch stratum.  Scalar fibers and local jets do not reflect
global solution topology.

## 11. Symbolic indexed lift

For independent fibers indexed by \(i\in[0,N)\), every exact local law lifts
fiberwise.  At \(N=10^{12}\), one schema denotes

\[
(N,4N,6N,4N,N)
\tag{17.27}
\]

Koszul ranks, \(15N\) cellular cells, and \(52N\) Stokes basis identities.
Restrictions, interval unions and intersections, and affine reversal remain
symbolic.  No cross-index incidence or coupled boundary condition is inferred.

## 12. Unified reading of the lineages

The campaign changes the relation among the major subsystems.

| subsystem | strengthened role | typed boundary |
|---|---|---|
| main polynomial complex | supplies equation ideals, coefficient algebra, and exact polynomial comparison | scalar polynomial value does not retain domains or solution topology |
| factorization | constraints generate Koszul/Taylor cells; regularity decides when they resolve | \(d^2=0\) alone is not resolution exactness |
| ETP | syzygies and relations among syzygies are natural proof-cell candidates | algebraic vanishing does not automatically supply a proof trace |
| EML | uniform elementary-function syntax has uniform JVP/VJP rules and local branch macros | safe charts and branch data remain explicit |
| fold/HDAG | sharing incidence becomes forward tangent duplication and reverse cotangent accumulation with provenance | forgetting history preserves the sum but does not reflect its derivation |
| Work2 topology | chains/cochains provide \(Q/H/K\), forms, Stokes, covers, and monodromy | topology does not reconstruct analytic formulas or factor coefficients |
| object-per-dimension | constraints, syzygies, higher compatibility, chains, and forms now recur through typed degree shifts | there is no universal operation permanently assigned to each dimension |

The common essence is therefore not “dimension means operation.”  It is:

\[
\boxed{
\text{arranged mathematical operations}
=\text{interfaces}
+\text{local relations}
+\text{higher compatibility}
+\text{typed transport}
+\text{retained provenance}.}
\tag{17.28}
\]

## 13. Theorem boundary and next frontier

The campaign does not prove:

- a single global calculus differential;
- arbitrary Koszul exactness;
- reflection of factor semantics by cellular specialization;
- smooth de Rham equivalence, a Hodge star, or indefinite integration;
- analytic existence of ODE solutions from finite jets;
- a complete reverse differential category for EML complexes;
- a global EML root branch on \(\mathbb C^*\);
- classification of solution families by pointwise values or Jacobians;
- cross-index geometry in the lazy family.

The strongest next frontier is a **derived relative solution complex**.  It
should compare the cotangent/conormal complex of a constraint system with the
cellular topology of its parameterized solution space, especially at singular
and branch strata.  Cheap orthogonal probes should include non-complete
intersections, a bounded algebraic de Rham comparison, constructible sheaf
data on the root stratification, and higher reverse-mode/Hessian occurrence
folds.  These can test whether obstructions, monodromy, and derivatives are
three shadows of one derived fiber without freezing that interpretation in
advance.

> **Freeze evidence, not ontology.**
