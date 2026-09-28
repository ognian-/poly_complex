# Theory306 — minimal observed pencils and composable spectral memory

Baseline `7167b0488ef73250facf822c724368dd04055ffe`. Theory305 preserved
full spectra with an eliminated pencil, but an eliminated-block pole need
not be a true mode. This packet constructs an exact minimal realization for
a DECLARED observer and composes actual chain refinements without discarding
their spectral memory. It does not equate observer-minimality with full
spectrum preservation or production-search speedup. No corpus mirror was read.

## 1. An exact cancellation-aware observed receiver

Let K=K^t be rational and G=G^t>0 be rational. For a rational dual-load matrix
C, the observed transfer is

    T(z)=C^t(K+zG)^-1 C.

The inverse is initially asserted only where its determinant is nonzero.
Put L=G^-1 K, B=G^-1 C, and use the G-inner product. Then L is self-adjoint.
Define the finite Krylov subspace

    W=span{B,LB,...,L^(n-1)B}.

Cayley-Hamilton makes W invariant. Self-adjointness makes W^perp_G invariant
too: <Lv,w>_G=<v,Lw>_G=0. Choose rational basis matrices U,V for these spaces.
They exist by exact rational nullspace arithmetic. F=[U,V] is invertible,
and in these coordinates

    F^t G F=diag(G_o,G_h), F^t K F=diag(K_o,K_h),
    F^t C=(C_o,0)^t.

Consequently T(z)=C_o^t(K_o+zG_o)^-1 C_o wherever the original inverses
exist, hence as an identity of rational functions. The right hand side
extends through an original eigenvalue invisible to the observer when its
observed block is regular there. It does NOT assert the original full inverse
at that singular parameter. The executable `transfer` checks its own observed
determinant before inversion; negative parameters are not globally forbidden.

### Minimality proof and genuine poles

For i,j=0,...,n-1, form the block Hankel matrix of high-frequency moments

    H_ij=B^t G L^(i+j) B.

If Q=[B,LB,...,L^(n-1)B], then H=Q^t G Q. Positivity gives
rank H=rank Q=dim W. Any d-dimensional linear realization of this same
strictly proper rational transfer has a Hankel factorization through its
d-dimensional state space, hence rank H<=d. The constructed realization
has dim W states and attains that lower bound. This proves minimality among
ordinary finite-dimensional linear realizations of the declared transfer,
not among arbitrary nonlinear encodings or native cell complexes.

Because the observed operator is self-adjoint, its eigenvalues are real.
At an eigenvalue lambda, the transfer residue at z=-lambda is the Gram
matrix of the projection of B to that eigenspace. It cannot cancel as an
entire matrix unless that projection is zero, which would contradict the
definition of W for a nonzero observed eigenspace. Repeated eigenvalues must
retain residue rank: a two-port transfer I_2/(z+2) has one distinct pole but
minimal dimension 2. Counting scalar denominator roots is not a valid
multiport minimality rule.

The hidden block is still required for full spectral questions. Precisely,

    chi_(G^-1 K)(t)=chi_(G_o^-1 K_o)(t) chi_(G_h^-1 K_h)(t).

This retains eigenvalue multiplicities, even when visible and hidden blocks
share an eigenvalue. The determinant identity additionally retains det(G)
and the sign convention det(K+zG)=det(G)(-1)^n chi_(G^-1K)(-z).
The companion exports both invariant blocks internally and both characteristic
polynomials in the receipt. No hidden mode is declared nonexistent merely
because C cannot see it. The observed block can be dense and basis dependent;
it is not automatically a smaller integral or cellular chain complex.

## 2. Actual native K7 clients and an artificial-pole hostile

The frozen `theory173-k7-incidence-carrier.json` supplies the actual addressed
120x20 matrix A=d4 and 20x1 filler B=d5, with AB=0 and B=(1,...,1)^t.
Its SHA256 is `3d96cf5ab319e9c80b2405ec4c5351ee852f21a98389e1b36e28ef0d69038011`.
For G=I and K=A^t A, observer C=B sees only the harmonic vector: the
minimal state dimension is 1, its transfer is 20/z, and 19 positive modes
remain hidden. Adding the actual native filler changes K to A^t A+BB^t;
the same observer sees 20/(z+20), still with 19 hidden modes. With the first
addressed facet as observer C=e_0, the unfilled model instead has minimal
dimension 10 and hidden dimension 10. Minimality depends on the observer,
not on the homology rank alone.

The prior independently chosen rational chain has

    A=[[1,1,0],[0,1,1]], B=[1,-1,1]^t,
    G=[[2,1,0],[1,3,0],[0,0,4]], L_lower=diag(2,3), H_upper=[5].

For its facet-core refinement, the eliminated pencil is
D(z)=52z/5+539/25. It vanishes at z=-539/260, but the original determinant
is 3920/2197 there. The dual-coordinate retained observer is
C=F^(-t)[I;0], not an incorrectly identified primal basis matrix. Its
minimal observed pencil is regular at this artificial Schur pole and agrees
with the directly computed original transfer there. Thus cancellation is
handled by an actual faithful observed realization, not by counting every
discarded-pencil root as a spectral mode.

## 3. Composition of actual chain/metric refinements

Start with A:C_k->C_(k-1), B:C_(k+1)->C_k, AB=0 and positive rational
metrics G,L,H. Its symmetric Hodge energy is

    K=A^t L A+G B H^-1 B^t G.

Two successive Theory304/305 named-degree refinements have embeddings E1,E2
and lower embeddings F1,F2, with

    AE1=F1 A1, B=E1 B1, A1 E2=F2 A2, B1=E2 B2.

Then E=E1E2, F_lower=F1F2 give AE=F_lower A2, B=E B2. Pullback metrics
and energy compose exactly:

    E2^t(E1^t G E1)E2=E^t G E,
    E2^t(E1^t K E1)E2=E^t K E.

Every original cycle remains in im E by applying the two cycle-retention
properties. Therefore the prior harmonic-isometry argument also composes.
This is a rational result in the named degree; no integral torsion or
all-degree equivalence is inferred.

For the DYNAMIC observer use the full basis

    [E1E2, E1T2, T1]=[E,U,V],

where T1 is G-orthogonal to E1 and T2 is orthogonal to E2 in E1^t G E1.
This basis is invertible and all metric cross-blocks vanish. Write the full
pencil in three blocks P_ij(z). Eliminating V gives

    Q_ij=P_ij-P_i2 P_22^-1 P_2j,  i,j in {0,1}.

Eliminating U next gives S=Q_00-Q_01 Q_11^-1 Q_10. Block Gaussian
elimination proves this equals the joint Schur complement eliminating U+V.
For Hodge K>=0 and z>0 all required principal blocks are positive definite,
so no singular inverse enters this proof. The rational identity then extends
where defined, with the same cancellation caution at negative parameters.

Both discarded determinants must remain:

    det(K+zG) det([E,U,V])^2=det(P_22)det(Q_11)det(S).

For forcing [f,0,0] in these dual coordinates, the retained solution is
x0=S^-1 f, then x1=-Q_11^-1 Q_10 x0 and
x2=-P_22^-1(P_20 x0+P_21 x1). The original vector is Ex0+Ux1+Vx2.
These formulas preserve full forced solutions, not just a determinant.

Crucially, the first discarded correction modifies the SECOND discarded
block Q_11 as well as the retained block. Replacing the first stage by its
constant reduced Hodge energy loses this correction. On the actual unfilled
K7 chain, retain first facets 0,1 and their boundary supports, then retain
facet 0 in the reduced chain. The dimensions are 20->3->2. Exact probes
z=1,3 verify chain lifts, pullback metrics, staged/joint equality, full
determinants and reconstructed forced solutions. At both probes the naive
second-stage calculation that discards the first dynamic sidecar gives a
DIFFERENT observer. This is a concrete native counterexample to treating
homology-preserving constant reductions as compositionally isospectral.

## Evidence and authority

`apoly/theory306_refinement.py` supplies the exact minimal-observer and
composition companions; `apoly/test_theory306_refinement.py` has eight tests.
The paired metric/refinement run initially passes all 16 tests in 1.333s in
the audited `apoly-audit4` runtime through `glibc-local-run`, with bytecode
disabled. `theory306-refinement.json` freezes the finite native receipts.
Independent review and main-agent adjudication remain separate.

These are exact rational finite-dimensional theorems and computations, not
Lean-checked proofs, integral reductions, arbitrary infinite Hilbert-module
results, or full native realization of a dense minimal state-space basis.
Sparse/storage-optimal minimal realizations, numerical robustness, and
general multi-stage search cost are still unpaid. The mathematical gain is
observer-correct minimality with explicit full-spectrum and chain-provenance
memory. `automatic_promotions=0`.
