# Theory300 — independent skeptical metric review

Advisory review; baseline `92b9639a989c7bb8b37701ece169ad56fb0c5ca2`.
`automatic_promotions=0`. Verdict: **accept the bounded local mathematical
claims and the corrected implementation**. One concrete exactness bug was
found, reported, repaired by the main author, and independently retested.
The original failure is preserved below and in the JSON. No source, atlas,
grammar, or main implementation was edited by this reviewer.

## Singular native incidence

I reconstructed M from the two literal circle equations. With
`q=t²+R²-1/4=0`, its determinant is zero, while its lower-right minus
upper-left entry is1, so its rank is exactly1 including both R=0 endpoints.
Its squared Frobenius norm is `1+2q=1`. Independently reducing the entries
of `(MᵀM)²-MᵀM`, `(MMᵀ)²-MMᵀ`, and `MMᵀM-M` modulo q gives zero.
Thus the claimed partial isometry is exact, not a numerically inferred SVD.

The range condition `(I-MMᵀ)w=0` is necessary and sufficient. In that case
`x0=Mᵀw` is in the row space, orthogonal to ker M, and `Mx0=w`. A unit
kernel vector n gives all solutions `x0+tn`; the unit-norm equation is
`t²=1-||x0||²`. This proves the empty/one/two fibre classification. The
code correctly treats a zero first row by using the second row; the other
endpoint is also valid. An inconsistent system must be rejected before
the norm test, which it is.

The independent companion generated24 positive-radius instances across
six rational points of the singular semicircle, including both zero-row
endpoints, with minimum-norm sizes0,3/5,1,2. It checked all lift counts
and substituted every returned direction into the independent incidence
matrix and unit equation. A separate inconsistent example was rejected.
No global constructibility theorem or nonlinear mobility assertion follows.

## Complete addressed multi-apex fibre

I assembled each triangle directly from affine barycentric gradients,
without importing the submitted energy formula. For vertices hidden,left,
right the gradients are

    (0,1/h), (-1,(p-1)/h), (1,-p/h).

Their Gram matrix multiplied by area h/2 gives exactly the submitted
blocks `a=1/(2h)`, `B=-a(1-p,p)`, and
`D=a*wᵀw+(h/2)*[[1,-1],[-1,1]]`. Summing cells and taking the actual
Schur complement of `zI-L` gives the displayed rational response with
negative residues. This checks the sign and normalization independently.

For each distinct positive pole a write P=sum p, Q=sum p² and m for
multiplicity. The unsigned residue has the exact reconstruction

    S/a²=[[m-2P+Q,P-Q],[P-Q,Q]].

Therefore its three moments determine all its entries; no information is
lost in replacing S by m,P,Q. The constant contribution is
`D_group=S/a + m/(4a)*[[1,-1],[-1,1]]`, so D adds no moment beyond those.
The nonzero identity `1ᵀS1=a²m` prevents cancellation of a native positive
pole. Hence equality of full rational responses determines the same
distinct heights and the same three moments at each height.

Conversely these data reconstruct the response. With mean μ=P/m and
V=Q-P²/m, positions are exactly the intersection of the affine sum
hyperplane with a radius-sqrt(V) sphere. If V=0 it is one point; if m=1
feasibility requires V=0; if m=2,V>0 it is S0, giving the two ordered
solutions μ±sqrt(V/2); if m>=3,V>0 it is S^(m-2). The complete ordered
fibre is the product of these factors over distinct poles. Modding out
hidden labels divides each by S_m. These finite quotients preserve the
positive-dimensional ambiguity. No unknown-incidence model was added.

The supplied residue feasibility tests are sufficient for this model:
positive integral m, nonnegative V, and V=0 for m=1. For m>=2 every
nonnegative V is realizable, and the reconstructed symmetric matrix is
then positive semidefinite; its determinant divided by a^4 is mV.

## Exact collision and metric scope

Independent barycentric assembly and Schur complementation verify the
entire rational response equality for the two three-apex examples, not
merely agreement of a finite sample or a static response. Their squared
left-edge length multisets are

    (1/4,5/4,5/4),  (85/196,149/196,305/196).

They cannot be identified by any hidden-vertex permutation preserving the
addressed base. This proves nonisometry in the **specified addressed
simplicial metric cell-complex receiver**. Three cells on one common edge
are not asserted to form a planar surface or a2-manifold. The review does
not strengthen this to an unmarked arbitrary length-space inverse theorem.

## Found bug, correction, and public interface

The original backend keyed pole groups by structural SymPy expressions.
Both exact positive heights

    sqrt(3-2sqrt(2)), sqrt(2)-1

name the same real number, but the initial call with apices0 and1 returned
two singleton pole groups. It should return one pole of multiplicity2.
The original implementation digest was
`3defe8edd94db69ea72305bd61f2e0bbd9498ae2748872d6684c534cefd70938`.

The main author's repair canonicalizes radicals and compares each new
pole against existing poles by decided exact equality, rejecting an
undecided partition. My independent companion now obtains exactly one
group and multiplicity2. The reviewed repaired implementation digest is
`1cac94c417203d8c38978db6e3ca17335bc804191e0319b9fe90f76d0b0d162a`.
This was a genuine finite representation bug, not a counterexample to the
mathematical moment theorem. It must not be erased from the evidence.

The two public metric services require exact receiver names, coefficient Q,
the exact field sets, bounded literal integer/rational syntax, reduced
numerator and denominator at most10^6 in magnitude, and one to eight
literal [p,h] apex rows. Height positivity and singular-chart/radius guards
are checked after parsing. They do not pass arbitrary strings into SymPy.
Eighteen additional independent hostile cases were rejected, including
Boolean, float, code-like expression, exponent notation, zero denominator,
excess magnitude/length, malformed rows, arity0/9, degenerate heights,
wrong geometry/coefficient, and an unbound source record. Arity8 was
accepted. The response certificate retains the circle ambiguity rather
than claiming recovery of all three positions.

## Validation and authority

The independent companion uses symbolic identities,24 generated native
singular cases, five barycentric response reconstructions, the repaired
equal-radical hostile, and18 public-interface hostiles. Its final run
completed successfully in about1.3s. The JSON pins every reviewed source,
the inherited parsing dependencies, the submitted tests, and this review
implementation. It records the preserved failure and the accepted repair.
The algebra is independently reconstructed; none is a kernel-checked Lean
proof. The broader Hodge theorem was not reviewed here because this
reviewer authored that submission.

Reopen on changed native energy normalization, address/incidence model,
mass matrix, permitted coefficient domain, root-equality policy, or claims
of planar realization, unknown-incidence recovery, or global ruler
constructibility. No outstanding mandatory repair remains at the pinned
metric/interface revision.
