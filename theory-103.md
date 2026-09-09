# Theory 103 -- addressed valuation--coset residual geometry

Status: scoped unified theorem for Works 2217--2256. Date: 2026-09-09.

## 1. From scalar loss to addressed geometric loss

Theory 102 organized nonlinear descent by receiver-specific residuals.  The
new campaign gives that principle a geometric realization.  Lamy's
valuation and coset complexes place two resolutions of a tame polynomial
coordinate system side by side:

\[
\begin{array}{ccl}
\text{valuation complex}&:&\text{addressed weights, apartments, metric, dynamics},\\
\text{coset complex}&:&\text{extendable coordinate prefixes and ranked incidence}.
\end{array}
\]

The continuous projection described in the source forgets part of the
weight by clipping and part of the coordinate system by passing to a prefix.
That makes it a natural test of whether the project's fold residual can carry
metric and isotropy data outside mapping-cone semantics.

The answer is affirmative locally and negative globally unless the residual
is enlarged.

## 2. The typed carrier

The smallest carrier supported by the finite evidence is

\[
\mathfrak V=(K,\tau,\mathcal A,\nu,d,q,R,\mathcal P). \tag{103.1}
\]

Here:

- \(K\) is a ranked incidence complex;
- \(\tau\) records whether a cell is a partial coordinate, apartment wall,
  reduction arrow, relation disk, or coherence cell;
- \(\mathcal A\) is an atlas of polynomial coordinate systems and transition
  groupoids;
- \(\nu\) is a monomial valuation/filter observer;
- \(d\) is Euclidean distance on zero-sum logarithmic weights;
- \(q\) is the clipping fold to a partial-coordinate coset face;
- \(R\) is a typed residual;
- \(\mathcal P\) retains alternate reduction and factorization proofs.

These entries are compatible, but they do not all have the same equality.
Polynomial maps use literal composition, valuations use equality on
polynomials, coset vertices use affine-output orbits, apartments use
projective weight gauge, and proof cells use boundary filling.

## 3. Partial coordinates realize object-per-dimension

A rank-\(r\) vertex is the affine class

\[
[f_1,\ldots,f_r]_{\rm aff}
=\operatorname{span}\{1,f_1,\ldots,f_r\}                 \tag{103.2}
\]

of a prefix extendable to a tame coordinate system.  This makes rank semantic
rather than decorative.  In the 39-vertex finite window,

\[
I_{13}=I_{12}\circ I_{23}.                              \tag{103.3}
\]

Each of the 27 admitted rank skips has two middle witnesses; 72 other
type-\((1,3)\) pairs are rejected.  Relative dimension organizes where a
cell may attach, while the intermediate witnesses remember *how* it attaches.

The two-variable window is a tree.  The three-variable window is rationally
acyclic with \((b_0,b_1,b_2)=(1,0,0)\), but has nonmanifold edge
multiplicities.  These are finite controls, not proofs of the source's global
Bass--Serre or contractibility results.

## 4. Valuation, Newton geometry, and cancellation

For positive weights \(\alpha\),

\[
\nu_\alpha(P)=-\max_{m\in\operatorname{supp}P}
\langle\alpha,m\rangle.                                \tag{103.4}
\]

Multiplication becomes addition of support functions and hence addition in
the tropical target.  A sum only satisfies an inequality.  The exact witness

\[
(x+y)+(-x-y+1)=1                                       \tag{103.5}
\]

raises valuation by two above the tropical minimum at weight \((2,1)\).
Consequently the valuation packet is stratified:

\[
(\text{Newton support},\text{normal cone},
 \text{leading coefficient fibre},\text{cancellation excess}). \tag{103.6}
\]

Toric multiplication controls exponent addition, while hyperaddition and the
coefficient fibre control cancellation.  Their adjacency is exact; their
identification would be false.

Factorization cuts the valuation walls.  For

\[
P=y(y+z),
\]

the weighted degree is \(b+\max(b,c)\), and \(b=c\) is the wall at which
both Newton vertices lead.

## 5. The fold and the residual theorem

Write positive projective weights in logarithmic coordinates and fix the
smallest coordinate as base.  In units of \(\log2\), let

\[
r_i=\log(\alpha_i/\alpha_n),\qquad
c_i=\min(1,r_i),\qquad e_i=\max(0,r_i-1).               \tag{103.7}
\]

Then

\[
\boxed{r_i=c_i+e_i}.                                   \tag{103.8}
\]

For a fixed apartment address, \((c,e)\) reconstructs the unique zero-sum
logarithmic weight.  Coordinatewise,

\[
|r-s|=|c(r)-c(s)|+|e(r)-e(s)|,                          \tag{103.9}
\]

so the residual preserves the split path metric and the product \(\ell^1\)
metric.  It does not preserve the ordinary product Euclidean metric: the
pair \(0,2\) has squared distances four before splitting and two afterward.
The missing visible--tail cross term is now explicit.

Address cannot be removed.  The standard and shear coordinate systems

\[
(x,y),\qquad(x+y^2,y)                                  \tag{103.10}
\]

at equal weights have the same retained class \([y]\), clip, and excess,
but give

\[
\nu_{m std}(x)=-1,
\qquad
\nu_{\rm shear}(x)=-2.                                 \tag{103.11}
\]

Thus the global residual must have at least the kinds

\[
R=(e,\text{apartment transition},\text{stabilizer/fibre},
   \text{cancellation}).                               \tag{103.12}
\]

The claim is necessity and sufficiency on the tested finite charts, not a
canonical construction on the full valuation complex.

## 6. Nonabelian composition and groupoid semantics

An orbit point does not remember its stabilizer.  The finite coordinate-flag
action already has one full vertex and six isotropy arrows.  Residuals must
therefore sometimes be arrows rather than vectors.

For \(S_3\supset A_3\), every transporter factors uniquely as

\[
g=t_{[g]}n,qquad n\in A_3,                             \tag{103.13}
\]

so outer parity and inner transporter compose to reconstruct \(g\).  A
nonnormal subgroup gives an explicit failure: the second action on the first
orbit set is not well-defined.

This is the first native reopening of universal nonlinear residual
composition.  The valid theorem is conditional:

\[
\boxed{\text{nested residuals compose when the intermediate action descends}.}
                                                               \tag{103.14}
\]

It is not a universal scalar addition law.

## 7. Curvature is relative Stokes data

The source's triangle angles are

\[
(\theta_1,\theta_2,\theta_3)=(\pi/6,\pi/2,\pi/3).       \tag{103.15}
\]

Typed fans with six, twelve, and eighteen triangles have positive, zero, and
negative central defect.  On the positive fan, orienting radial edges inward
gives the corrected curvature

\[
\widetilde K(v)=K(v)+\frac{\operatorname{out}(v)-
\operatorname{in}(v)}6=K(v)+(\partial j)(v).            \tag{103.16}
\]

Every one of its 128 vertex subpatches satisfies the discrete Stokes formula

\[
\sum_{v\in U}\partial j(v)=\operatorname{flux}_{\partial U}(j). \tag{103.17}
\]

Total correction is zero.  Orientation reversal changes local corrected
curvature without changing angles, proving that the correction is an
attachment-relative transgression, not an intrinsic metric.

This gives object-per-dimension a calculus sector: edge currents, vertex
divergence, disk curvature, and boundary flux occupy different relative
attachment ranks.

## 8. Relation disks join poly, factorization, and ETP

For \(P(y,z)=y^2+yz\) and \(Q(z)=z^2\), three triangular automorphisms satisfy

\[
B\circ A=C\circ B.                                     \tag{103.18}
\]

Sparse polynomial composition verifies every inverse and the identity
boundary word.  The equality fills a native ETP 2-cell.  Its two histories
have different intermediate peak degree, two and four.  The optimizer may
rank them, but the proof complex retains both.

Degree itself supplies a Lyapunov direction.  A finite reduction graph has
degree sequence \(4\to2\to1\) as well as a direct \(4\to1\) arrow.  It
terminates and is not canonical.  For the Hénon map

\[
H(x,y)=(y,y^2-x),                                      \tag{103.19}
\]

the tropical degree recurrence \((a,b)\mapsto(b,2b)\) proves
\(\deg H^n=2^n\).  A triangular degree-two shear whose iterates stay degree
two is the hostile stability control.

## 9. Cross-lineage consequences

- **Poly complex:** affine coordinate classes and literal polynomial
  composition now supply a nontrivial geometric sector, rather than only
  state-sum labels.
- **Fold:** metric loss has an exact local residual and a sharp global
  apartment obstruction.
- **ETP:** a source relation becomes a native proof cell with two observers.
- **EML:** positive real log weights have branch-free EML macros and uniform
  jets; clip/excess derivatives complement off the nonsmooth wall.
- **Factorization:** factors determine valuation walls, while proof
  factorizations remain many-to-one.
- **Object-per-dimension:** partial coordinate length and relative Stokes
  degree both carry native attachment semantics.
- **HN/building:** sorted weights, flags, and equal-slope parabolics form a
  faithful finite chart; global building axioms remain open.
- **ComparisonNerve/Coxeter:** the radial chamber cover gives the exact
  \(A_2\) hexagon and braid relation; including the origin gives a simplex
  instead.
- **BGP:** restriction fibres now give component-changing spans, not derived
  equivalences.
- **Work2:** the completion-witness grammar is precise, but its native
  rank-two fibre is empty at current evidence.
- **Tame--wild:** Nagata gives an externally certified characteristic-zero
  admission boundary; bounded disconnectedness is not used as its proof.

## 10. Reflective discovery

The geometric meta-grammar used missing residual coordinates, apartment
distance, degree descent, and Stokes admissibility to rank candidates.  The
prospective search retained 1,863 routes.  Independent reconstruction ignored
all scores and retained fourteen bounded advances, eight explicit
rejections, and eighteen wholly open questions.

The grammar now has 1,175 productions.  The global atlas has

\[
\begin{array}{c|r}
\text{nodes}&1741\\
\text{edges}&2914\\
\text{higher cells}&2882\\
\text{proof routes}&37384\\
\text{residual signatures}&1505.
\end{array}                                             \tag{103.20}
\]

All heuristic and negative paths remain stored separately from review and
formal authority.  Thirty-eight finite theorems compile warning-free in
Lean.

## 11. Exact boundary

Theory 103 does not claim:

1. that the valuation-to-coset projection is a homotopy equivalence;
2. global CAT(0) or hyperbolicity beyond the source hypotheses;
3. that the valuation complex is a building;
4. a canonical global residual or triple-apartment cocycle;
5. completeness of the displayed tame relation disk;
6. a native Work2 quadratic bracket;
7. a derived BGP equivalence;
8. complex EML branch coherence;
9. p-adic, perfectoid, or condensed realization of the atlas;
10. an all-lineage same-carrier theorem.

The governing rule remains: **freeze evidence, not ontology**.

## 12. Recommended successor

The highest-value next frontier is the
[Valued Apartment Cocycle and Relative Fibre Frontier](valued-apartment-cocycle-relative-fibre-frontier.md).
It should replace pairwise apartment comparisons by triple-overlap cocycles,
construct a groupoid-valued glued metric, test relative curvature on
overlapping relation disks, and then change the coefficient field from
trivially valued rationals to finite non-Archimedean models.  That campaign
would directly test whether the present residual packet globalizes and would
open an honest port toward p-adic, perfectoid, and condensed geometry.

