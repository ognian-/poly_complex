# Positive retained dynamics and the signed representation channel

These are changed-receiver constructions. The original Work2 metric and
clock, integral chain coefficients, and normalized matrix states have separate
types throughout.

## Work2: positive coarse evolution with a changed metric

Let B be the actual 324 by 81 puncture-boundary matrix, W the recorded positive
diagonal face metric, and L=B^t W B. For a partition of the 81 coordinates,
let C sum over blocks, H distribute a block mass uniformly, and E=HC. Thus
CH=I and E is the orthogonal conditional expectation on block-constant
vectors. Average L under conjugation by all within-block permutation matrices.
The resulting Lbar is still a connected weighted graph Laplacian. Each
off-diagonal entry is nonpositive, each row sums to zero, and connectedness
follows because every summand has the same one-dimensional kernel. The
average commutes with the group and hence with E. Consequently
C Lbar=(C Lbar H)C. The matrix Q=C Lbar H has nonpositive off-diagonal entries,
zero column sums, and stationary mass vector consisting of the block sizes.
The four actual DPP joins give dimensions 79,80,78,79. Their exact entries and
the new edges are in positive-retained-work2-output-v1.json.

This is also a metric on the original face coordinates. Put
J=11^t/81, Bplus=((B^t B+J)^(-1)-J)B^t and N=I-B Bplus. Then

    Wnew=Bplus^t Lbar Bplus + N W N,   B^t Wnew B=Lbar.

On the orthogonal direct sum im(B) plus ker(B^t), the two terms act separately
and are positive definite. Thus Wnew is positive definite, and the original
85 marked columns retain rank 84. The explicit rational 324 by 324 matrix is
serialized losslessly. Its nonlocality is necessary for these particular
averages: a diagonal face metric cannot create a nonzero graph entry at a
pair which shares no original face. Each computed average has such a pair.
This does not establish a local geometric conductor or preserve the old
Work2 phase law.

For the original L choose h=1/(2 max_i Lii) and P=I-hL. This is a strictly
lazy nonnegative stochastic matrix. For a probability vector rho and observed
block k, the retained posterior is D_k rho/(1^t D_k rho); after a transition
it is D_k P rho/(1^t D_k P rho). All denominators must be positive. This gives
an exact nonlinear positive state process on the simplex. Total probability
recovers the original unconditioned coarse law. On the actual receiver,
histories (0,0) and (1,0) have the same last label and different next coarse
laws. Their exact positive probabilities and posterior vectors are retained.
For the symmetrized Lbar the next law is independent of that history.

The source 2609.14957v1 motivates retaining a conditional fibre law. Its random
graph hypotheses are not imported: the displayed finite-chain identities
are proved directly. The source 1212.4375 strong-lumpability quantifier, over
every initial distribution, is retained rather than replaced by a stationary
identity. The earlier full-rank Krylov computation now has a further exact
consequence: any linear time-invariant realization of C exp(-tL)x for every
initial x has at least 81 states. Indeed its observation derivatives factor
the block matrix (C,CL,CL²,...) through its initial-state map, so their rank
cannot exceed the realization dimension. That rank is 81 in the four pinned
cases. This says nothing about arbitrary nonlinear encodings or a single
chosen initial state.

## Signed Picard representation: a state channel with qualified recovery

Let P_g be the actual 120 signed six-dimensional matrices of the retained
characteristic-zero representation. Define

    Phi(X)=diag(X,...,X,tau6(X) I3)  (13 copies of X),
    Psi(Y)=(1/13) sum(j=0,...,12) Y[6j:6j+6,6j:6j+6].

Direct sums of representations and a state times an identity are completely
positive; principal compression and averaging are completely positive.
Both maps are unital, Psi Phi=id, and tau81 Phi=tau6. Under
R_g=diag(P_g,...,P_g,I3), both maps intertwine the conjugation actions.
The exact matrix-unit calculation checks all 4320 equivariance squares.
Phi is not multiplicative: its E12,E21 product defect is diag(0_78,I3/6).
Psi does not preserve normalized trace: it kills the last-three-coordinate
projection of trace 1/27.

This last defect cannot be repaired while retaining all three requirements
of unital complete positivity, normalized-state preservation in both
directions, and exact left inverse. Suppose Phi and Psi met them. Schwarz
gives the positive defect D=Phi(X*X)-Phi(X)*Phi(X). Applying Psi and its
Schwarz inequality gives 0<=Psi(D)<=0. State preservation and faithfulness
of tau81 then give D=0. Applying this also to X* places every X in the
multiplicative domain of Phi. Thus Phi would be a unital *-homomorphism
M6 into M81, impossible because its six equivalent minimal projections
would have equal positive integer rank and sum to rank 81.

The exact output also tests the unsigned permutation action against the
actual Work2 Laplacian and finds a nonzero commutator. Equivariance of this
new matrix channel therefore does not identify the original Work2 clock.
An additive map from the separate 5-torsion divisor module to a
characteristic-zero vector space is zero. No rational Hodge cycle, native
core map, or full graded cup comparison follows from the state channel.
