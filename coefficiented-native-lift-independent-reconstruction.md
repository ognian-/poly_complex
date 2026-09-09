# Independent reconstruction of the coefficiented frontier

Status: completed without search ranks at Work 2179.

This review consumed the answer-free Work 2177 questions and native carrier
definitions.  It did not consume the Work 2178 route table, visibility
positions, or scores.  Eight candidate theorems were reconstructed directly;
broad failures and open native questions remain recorded.

## 1. Eight reconstructed promotions

### R1. Comparison-cone suspension

For a chain map `q:C->N`, the long exact cone sequence measures a class lost
by `H_k(q)` one degree higher in `H_(k+1)(Cone q)` when the adjacent terms
vanish.  The exceptional `H2(P1)` class appears exactly as the Work 2156
`H3` cone class.  This is a native relative-degree mechanism for
object-per-dimension; arbitrary regrading still is not allowed.

### R2. Flat exceptional--inertia tensor formula

For a finite chain complex `C` over a field and a coefficient map `phi`,

`Cone(id_C tensor phi) ~= C tensor Cone(phi)`.

The Kunneth decomposition therefore places `H_k(C) tensor ker(phi)` in the
next cone degree when `phi` is surjective.  For `C=C_*(P1)` and the dimension
map `R_Q(mu2)->Q`, the cone has rank-one classes in degrees one and three;
the latter is the suspended sign-minus-trivial coefficient on the exceptional
`H2`.  Nonflat coefficients require derived tensor.

### R3. Cellular coefficient base change

The finite-set Beck--Chevalley bijection extends degreewise to a cartesian
map of finite cell-indexing diagrams when incidence and coefficient
transports are natural.  It then intertwines the block cellular boundary and
is a chain isomorphism.  Finite weighted sums obey the same Fubini
reindexing.  Noncartesian incidence and conditional/infinite integration are
not covered.

### R4. Monomial factorization--lift--response theorem

For a nonnegative exponent matrix `A`, factorizations of a target exponent
`b` are the nonnegative integral points of the lift fibre

`{u>=0 | A u=b}`.

The lattice obstruction is `[b] in coker A`; differences of any two integral
factorizations lie in `ker A`.  Thus Smith response controls lattice
reachability and the kernel lattice controls factorization moves, while the
nonnegative cone supplies a further geometric feasibility guard.  In the
three-to-two laboratory, targets `(2,2)` for `A` and `(4,6)` for `B` each have
the three factorizations `(2,2,0),(1,1,1),(0,0,2)` along `(-1,-1,1)`.

### R5. Log-cotangent native lifts and Fitting localization

The log cotangent complex `[Z^m --A^T-> Z^n]` is exactly the finite lift
complex for lifting a target logarithmic covector through `A^T`.  Its
`H^0` is the obstruction cokernel and `H^-1` the choice kernel.  On a locus
where the maximal Fitting minors have constant rank these free dimensions
are locally constant; boundary zeros and bad-characteristic coefficient
zeros locate their possible jumps.  Torsion and nonflat base change remain
separate.

### R6. Morse comparison and base-change stability

Any two displayed contractions of the same Taylor carrier are connected by
`p_2 i_1` and `p_1 i_2`, inverse up to the inherited homotopies.  A second
homogeneous acyclic ten-pair matching was constructed for `C5`; it has the
same critical cells and reduced differential, while its contraction homotopy
differs.  Because every matched pivot is `+1` or `-1`, the contraction
identities survive arbitrary scalar extension.  Exactness as a resolution
after nonflat base change is a separate question.

### R7. The minimal differential remembers the pentagon

Ignoring signs but retaining the support of the reduced differential
`Q^5->Q^5` recovers the five-cycle on the generator cells.  Its permutation
automorphism group has order ten, exactly the dihedral symmetries of a
pentagon.  Thus the minimal `C5` resolution intrinsically retains cyclic
associahedral incidence up to dihedral relabeling; it does not select a
preferred labeling.

### R8. Cellular Stokes coefficient identity

For every coefficient chain boundary, define coboundary by transpose.  Then
`<delta phi,c>=<phi,partial c>` by matrix multiplication.  On the exceptional
edge `partial e=L-R`, the test cochain `(2,5)` gives `-3` on both sides.
This supplies a finite, oriented differential/integral adapter for
object-per-dimension.  Analytic integration and path-integral convergence are
not inferred.

## 2. Disposition of all prospective questions

| queries | disposition |
|---|---|
| CNF01--02, CNF21 | R1 is proved for chain observers; general geometric reconstruction remains open |
| CNF03--04, CNF23 | R3 is proved for finite natural diagrams and finite weights; nonflat/conditional forms fail or remain open |
| CNF05, CNF07 | R2 and the cone-octahedral composition are proved under flat chain realization |
| CNF06 | constructive action-groupoid criterion confirmed; order-only form refuted |
| CNF08 | nonlinear source-native Work2 filler remains open |
| CNF09 | source symmetry is not established; the proposed shadow quotient is rejected |
| CNF10 | guarded ambient BGP mutation remains open |
| CNF11--12, CNF17--19, CNF24 | R4--R5 give the same-matrix theorem; order-only and untyped forms are rejected |
| CNF13--16 | R6--R7 prove comparison, stable contraction, transfer, and cyclic recovery |
| CNF20 | mapping-cone nested folds are governed by the octahedron; arbitrary metric residuals remain outside |
| CNF22 | R8 proves the finite cellular Stokes adapter |

No open row is frozen as impossible.  No guarded theorem is promoted beyond
its displayed carrier.

