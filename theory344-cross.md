# Filled finite Hodge spectrum and integral cochain transport

Use344's actual oriented product-circle2-skeleton, not an incidence guess on
the atlas. Its chain ranks are81,324,486. Give distinct addressed cells unit
orthogonal norm. Write `d0:C1→C0`, `d1:C2→C1`. Signed incidence gives d0d1=0.
The old graph has `L1,graph=d0* d0`; the filled complex has
`L1,filled=d0* d0+d1 d1*`. Both are positive finite real Hilbert operators.

## 1. Filling removes harmonic directions, not the spectral gap

A subdivided3-circle has vertex Laplacian eigenvalues0,3,3; the edge Laplacian
has the same profile. The fourfold product has tensor Fourier characters.
At a character with r nontrivial coordinates, the cubical differential is
exterior multiplication by the vector κ of coordinate difference symbols.
The adjoint is contraction by its conjugate. Their anticommutator is
`|κ|² Id=3r Id`. Degree-one uses four edge slots. All necessary degree-one
up/down operators are already present in the2-skeleton; no3-cell is needed
for this statement. Thus the exact filled degree-one spectrum is

`λ=(0,3,6,9,12)`, multiplicities `(4,32,96,128,64)`.

The vertex spectrum has multiplicities `(1,8,24,32,16)`. For the graph-only
degree-one operator every nonzero vertex singular value occurs with that
multiplicity, and its kernel has dimension244. Its spectrum is therefore
`(244,8,24,32,16)` on the same λ list. Exact integer characteristic polynomials
of the actual matrices independently verify all three profiles. Attaching the
native squares kills240 harmonic directions but leaves the smallest positive
eigenvalue3. A spectral-gap-only observer therefore misses the main change.
This is a concrete finite search diagnostic, not a tracial or Abel heat kernel.

## 2. Cochains must satisfy the new geometric relations

For each direction i define `a_i(e(v,j))=1` exactly when j=i and v_i=2,
otherwise zero. This counts an oriented seam crossing. In every coordinate
square the two i-directed edges have the same i-coordinate, so their signed
values cancel. Hence all four a_i are closed on the completed complex. They
pair as the identity with the four3-edge coordinate loops. By344's integral
contraction these give a genuine dual integral H¹ basis.

On the graph alone every degree-one cochain is closed because C²=0. A
cochain supported at one addressed edge instead has nonzero coboundary on
incident native squares, and does not descend to the filled H¹ carrier. This
exhibits what a native relation does to support, beyond simply checking total
observer vanishing. Dropping oriented incidences changes the test.

## 3. Fold pullback is not integral division

The honest deck quotient has one vertex, four loops and six commutator faces.
Each quotient direction cochain pulls back to the constant direction cochain,
which pairs by3 with a source coordinate loop. Consequently H¹ pullback is
3I and H1 pushforward is3I. Over Z this is injective with cokernel `(Z/3)^4`;
over Q it has rank4; over F3 its rank is0. The square filling removes the old
240-dimensional graph kernel but not this integral fold residual.

A bare bouquet admits the degree-two-zero abelian chain map, but no topological
extension of those commutator disks: the free-group attaching commutator remains
nontrivial. Thus chain-level vanishing, a target complex with freely adjoined
faces, and the actual native deck quotient stay separate. A rational rank match
is not a native algebraic-cycle producer, an integral homology equivalence, or
a permission to divide a Chow class by3.

The full metric and labelled incidences are retained alongside these numerical
fingerprints. They are durable coordinates of this versioned finite receiver,
not global-atlas spectra or evidence of any standing benchmark solution.
