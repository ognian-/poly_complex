# Theory 120 -- Canonical Residual Receivers and Hodge Realization--Relift

Status: complete discovery campaign pending independent final capstone.
Date: 2026-09-11.
Provisional Works 3191--3254.

## Starting boundary

Theory 119 supplies two proved but deliberately bounded pieces:

1. a signed finite-flat curved factorization totalizer on the coordinate
   seven-face incidence cube; and
2. a receiver theorem separating an impossible algebraic natural diagonal
   from the canonical spectral Tate diagonal.

It leaves two primary constructions open: a coefficiented spectral Tate
square at `p=2`, and a canonical derived correction for noncoordinate
intersection incidence.  The source-backed chain in
`arXiv:2609.03784v1` places these questions next to a third frontier:
matrix factorizations, boundary--bulk classes, topological K-theory,
cyclic Hodge filtration, monodromy, semiorthogonal decomposition, and the
classical cycle map can be typed as one realization--relift passage.

The paper is an input, not a conclusion of this campaign.  Its theorem is
restricted to rational coefficients and a very-general split hypersurface
family.  Nothing below presumes the unrestricted Hodge conjecture.

## Governing question

> Can failed exact comparisons be made canonical by changing to a derived or
> spectral receiver, and can the same residual calculus faithfully express
> the passage from explicit factorization objects to algebraic cycles and
> rational Hodge classes without manufacturing a lift?

The campaign studies three coupled diagrams.

### Spectral coefficient diagram

For

\[
A=\mathbb F_2[\epsilon]/(\epsilon^2),
\]

compare the characteristic-two pure-square map with the edge of the spectral
Tate diagonal

\[
HA\longrightarrow(HA\mathbin{\wedge}HA)^{tC_2}.
\]

The finite edge model is

\[
A\longrightarrow
\widehat H^0(C_2;A\otimes_{\mathbb F_2}A),
\qquad a\longmapsto[a\otimes a].
\]

It must be tested against word rotation, multiplication, nilpotent depth,
change of presentation, and the distinction between a Tate edge and a full
cyclotomic structure.

### Derived incidence diagram

For a finite family of ideals, retain the augmented quotient-incidence object
as a functorial derived complex.  Its cofiber is the canonical residual:

\[
A/(\cap_i I_i)\longrightarrow
\operatorname{Tot}_{\check C}(A/I_\bullet)
\longrightarrow \operatorname{IncRes}(I_\bullet).
\]

This is tested on the three-line Theory 119 controls, four distinct lines,
the rank-two uniform matroid pattern, a repeated-line hostile control, and a
finite-flat curved factor.  A mapping cone may be canonical even when a chain
level complement is not.

### Hodge realization--relift diagram

For a smooth projective complex variety `X`, distinguish every arrow in

```text
cycles Z^p(X)
  -> Chow group CH^p(X)_Q
  -> rational Hodge classes Hdg^p(X)
  -> HodgeResidual^p(X) = coker(cl_Q),
```

and retain the kernel through Abel--Jacobi, Deligne, or normal-function
receivers.  For a smooth proper dg category `C`, separately type

```text
K_0(C)_Q -> HH_0(C)
HN_0(C) -> HP_0(C) <- K_top,0(C)_Q.
```

The graded matrix-factorization passage is then

```text
rank-one MF objects
  -> signed Thom--Sebastiani products
  -> boundary--bulk/Hochschild Chern classes
  -> noncommutative Hodge packet
  -> semiorthogonal/Orlov projection
  -> Perf(X)
  -> Chow and classical cycle classes.
```

Every arrow has its own variance, coefficients, grading, properness, and
family guard.

## Native laboratories

### L1 -- dual-number Tate edge

Use the four-word basis

```text
1 tensor 1, 1 tensor epsilon, epsilon tensor 1,
epsilon tensor epsilon
```

with the transposition action.  Compute invariants, norms, Tate degree zero,
the pure-square map, multiplication, and at least two isomorphic
presentations.  A commuting degree-zero square is not promoted to a spectral
or cyclotomic equivalence.

### L2 -- square-zero line arrangements

Let `A=Q plus V` with `dim V=2` and `V^2=0`.  Use three and four distinct
one-dimensional ideals `L_i subset V`, then repeat one line as a hostile
control.  Materialize the augmented quotient-incidence differentials and
compare their homology with

\[
\operatorname{coker}\left(V\longrightarrow
\bigoplus_i V/L_i\right).
\]

Repeat the original truncations `Q[x,y]/(x,y)^N`, `N=2,3,4`, to ensure that
the square-zero theorem explains rather than overwrites the earlier result.

### L3 -- binary boundary--bulk packet

For a squarefree binary form

\[
F(u,v)=\prod_{r=1}^d\ell_r(u,v),
\qquad L_r=(\ell_r,F/\ell_r),
\]

compute the rank-one curvature and the determinant boundary--bulk form

\[
q_r=\det\begin{pmatrix}
\partial_u\ell_r&\partial_u(F/\ell_r)\\
\partial_v\ell_r&\partial_v(F/\ell_r)
\end{pmatrix}.
\]

Use seven distinct rational affine roots as an exact finite control.  Test the
augmentation relation, tensor rank at `m=2,d=7`, the point-sector Fourier
rank over an exact finite field, and a repeated-root failure.

### L4 -- realization and cycle-lift packets

Represent a realization map by a finite presentation

\[
Z/R\longrightarrow H
\]

with kernel, cokernel, and a groupoid of lifts of a selected class.  Test:

- a projective-space/cellular isomorphism;
- a rationally surjective but integrally nonsurjective map;
- a zero-cokernel map with nonzero homologically trivial kernel;
- additive direct sums and an exceptional one-dimensional summand; and
- the three Fano/Calabi--Yau/general-type Orlov rank chambers.

### L5 -- family and monodromy sieve

Use finite rational representations with an integral positive form to test
the implication

```text
very-general rational Hodge class
  -> type-(0,0) sub-local-system
  -> finite monodromy orbit.
```

The first implication remains source-backed by algebraicity of Hodge loci;
the finiteness of an integral orthogonal group for a positive form receives
an elementary native proof.  A finite-monodromy excess is an upper bound for
the Hodge residual, not automatically an algebraic cycle.

## Mathematical modules

### Module A -- coefficiented Tate edge

1. Compute `C_2` orbits of the dual-number coefficient words.
2. Compute `ker(1-tau)/im(1+tau)` exactly in characteristic two.
3. Prove additivity and naturality of `a |-> [a tensor a]` at this edge.
4. Compare with the symmetric pure-square shadow.
5. Form the multiplication/Frobenius square and record its nilpotent kernel.
6. Test presentation changes and independent ports.
7. State precisely which spectral and cyclic coherences remain absent.

### Module B -- canonical derived incidence

1. Define the functorial augmented incidence complex and its cofiber.
2. Reconstruct the three-line truncations.
3. Compute the four-line and uniform-rank-two panels.
4. Identify the square-zero residual functorially.
5. Test repeated and nonessential arrangements.
6. Tensor the canonical triangle with a finite-flat curved object.
7. Separate canonical derived correction from a chosen chain complement.

### Module C -- matrix-factorization Hodge passage

1. Reconstruct the two noncommutative Hodge definitions at exact types.
2. Compute the binary boundary--bulk determinant and augmentation lattice.
3. Verify signed Thom--Sebastiani multiplicativity in the finite panel.
4. Compute identity and point-sector ranks at `m=2,d=7`.
5. Reconstruct the roots-of-unity and Fourier rank formulas.
6. Type the variation, finite-monodromy, and very-general guards.
7. Type all three Orlov chambers and semiorthogonal additivity.
8. Produce a source-backed passage theorem with every non-native step marked.

### Module D -- Chow and cycle relifting

1. Separate cycles, rational equivalence, Chow classes, K-classes, Hodge
   classes, and cohomological classes.
2. Define the Hodge residual as a cokernel without asserting its vanishing.
3. Construct the lift groupoid and identify its components and obstruction.
4. Retain the homologically trivial kernel and its Abel--Jacobi refinement.
5. Prove direct-sum residual additivity and exceptional-summand invariance.
6. Type the GRR/Chern comparison, including codimension and Todd guards.
7. Build a cycle-pass adapter for the source-backed Orlov decomposition.

### Module E -- cross-lane and family discoveries

Test whether the binary augmentation lattice, the noncoordinate arrangement
residual, and the explicit Hodge-generating tensor lattice fit into a natural
exact or filtered relation.  This is a prospective question.  Also test
Hodge-locus versus cycle-locus incidence, monodromy excess, response jets,
toric/Schubert controls, and degeneration guards.

### Module F -- genuine reflective search

Search the complete Theory 119 grammar and recursive atlas after freezing the
new native answers.  Run exact fixed point, backward missing-bridge search,
computed one-debt search, selected orthogonal two-debt search, residual and
incidence-neighborhood search, source-overlay search, stochastic diversity,
and meta-grammar anti-unification.  Search produces visibility only.

## Provisional work lanes

| works | lane |
|---:|---|
| 3191--3198 | governance, sources, types, laboratories, heldouts, search, storage, inventory |
| 3199--3207 | coefficiented `C_2` Tate edge and first spectral boundary |
| 3208--3217 | canonical derived incidence and curved residual receiver |
| 3218--3229 | graded matrix-factorization/noncommutative-Hodge/Orlov passage |
| 3230--3239 | Chow, cycle lift nerve, family monodromy, and cross-lane filtration |
| 3240--3247 | multi-strategy answer-free reflection and native adjudication |
| 3248--3254 | independent reconstruction, formal core, hostile audit, integration, synthesis, capstone |

The allocation may change when a frozen question splits.  No positive result
is required to fill a work number.

## Closure rule

Theory 120 closes only when:

- the dual-number Tate-edge calculation and its first lost coherence are
  explicit;
- the noncoordinate correction is canonical in a derived receiver or its
  obstruction is sharply located;
- the Lin--Zhang passage is reconstructed at source-native types and its
  smallest arithmetic panels independently checked;
- the classical Chow/cycle map is represented with both kernel and cokernel;
- at least one nontrivial cross-lane relation is either proved or decisively
  falsified;
- multiple search strategies operate on the authoritative full grammar and
  preserve their computed debts;
- known rational/integral, projective/Kahler, and classical/noncommutative
  Hodge distinctions survive hostile controls;
- every promoted operation has native or explicitly source-backed evidence;
  and
- recursive grammar/atlas deltas, roadmap consequences, assurance, and a
  clean capstone rebuild without historical replay.

Success is a stronger typed bridge and sharper residuals, not a claim that
the unrestricted Hodge conjecture has been solved.

> **Freeze evidence, not ontology.**
