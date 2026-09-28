# Theory313 — independent review of the integral graph Thom-cap packet

Reviewer: the finite-Hom/algebra lane, independent of the geometry/source
construction. Baseline `7c3180e319b03915b24ea2b0dbb0f32ff07733f0`.
Advisory review only; `automatic_promotions=0`.

## Verdict

The receiver-local integral theorem is supported by the supplied topology,
explicit orientations and exact chain calculation. No unresolved blocking
mathematical fault was found. One executable exact-envelope guard defect was
found, reported, repaired by the owning lane, and independently retested.
This review does not promote Kimura's general limit comparison, arbitrary
integral cap interchange, a Chow return, or a repaired raw staircase.

## Independent mathematical reconstruction

The parametrization really is the compactified graph: the inverse Mobius
matrix is [[b,-a],[1,-1]], of determinant a-b, and z=1 maps to x=infinity,
z=infinity to x=b. Nonzero complex determinant preserves the real complex
orientation; its order on the real line is irrelevant. Applying f and g to
the first two ambient coordinates makes the graph u=z,v=w. The diagonal
vertex map (i,j)→(i,j,i,j) is simplicial in the four-fold ordered product:
any such monotone chain can be refined to a maximal ambient staircase chain.
Thus the graph embedding is supplied, not guessed from the desired faces.

The octahedron orientation signs agree with outward normals. North-pole
stereographic coordinates are orientation-positive. At the south pole,
the reciprocal coordinate reverses the ambient planar y-coordinate,
matching the outward sphere orientation. Therefore the coefficient -1 of
[015] in the sphere chain and the value -1 of the south Thom cocycle multiply
to +1, as required. A signless south cocycle would give the wrong normal
orientation and fails the stated face formula.

The Thom interpretation is not justified merely by testing evaluation one
on a global sphere. Here there is additional supplied relative data: the
subcomplex excluding either pole is the opposite closed hemisphere C, a
disk. Both C and S² minus the pole are contractible, and the inclusion
C⊂S² minus the pole gives the isomorphism

    H²(S²,S² minus pole;Z) → H²(S²,C;Z) → H²(S²;Z).

The explicitly supported cocycle evaluates +1 on the oriented sphere, so
it is the image of the positive local generator. Pullback along the z or w
projection consequently gives the actual integral normal class of the
ambient coordinate divisor, not only a conveniently normalized graph
cochain. Transversality of the graph to that coordinate normal direction
identifies its restriction with the graph's pole cocycle.

Weakly order-preserving projection of a product simplex correctly evaluates
a repeated projected vertex as zero. The front-face cap formula then has
the standard identity

    delta(T cap c)=(-1)^2(T cap delta c-dT cap c)=T cap delta c.

The good partial ordering ensures that once a coordinate reaches a pole it
stays there on the remaining vertices. Hence the cap tail is a chain in the
literal coordinate face. I independently checked this support assertion on
all 10,000 graph-simplex/cocycle pairs, beyond the existing boundary tests.
I separately checked 204 cases whose input lies in the deleted-support
subcomplex: every nonzero cap remains in that subcomplex. This validates
the relative quotient step used in the finite receiver.

The two surviving extreme shuffles are XXYY and YYXX, each with positive
shuffle sign. The cap therefore yields precisely each eight-triangle face
sphere; iterated caps yield each oriented corner with multiplicity one.
The four-fold ambient simplex count 8^4·8!/(2!^4)=10,321,920 is consistent
with the combinatorial specification, but was not exhaustively enumerated
by this reviewer or by the native checker. The ambient proof uses the
projection/pullback construction, not an unperformed finite audit.

Admissibility applies to the **whole** fundamental chain and its boundary,
not to each of its top-dimensional summands separately. The graph support
meets codimension-r faces in dimension 4-2r and has zero topological
boundary. Its face spheres satisfy the corresponding residual-face
condition. The supplied hostile simplex is admissible as a 4-simplex but
its 3-dimensional boundary meets a codimension-two corner, violating the
bound -1. Its two cap orders differ. This correctly prevents extending the
product-fundamental-chain interchange statement to arbitrary chains.

For n remaining cube coordinates and chain degree k, p=2-n and q=2n-k
make face and delta respectively of degrees (1,0) and (0,1). Because the
degree-two cap commutes with delta, D=face+(-1)^p delta has cancelling cross
terms. Face² vanishes on the named product-fundamental submodule by corner
cancellation. It does not vanish for arbitrary chains with these literal
AW caps; the packet keeps that scope distinction. In particular the
topological boundary of the graph is zero while its signed cubical boundary
is a nonzero direct sum of face chains.

## Source and authority audit

Independently rehashed the read-only Kimura TeX and read lines 470–835.
The local cap formula and even-degree boundary sign match the packet.
The displayed source double complex has chain degree 2m-2p-q; setting m=4
and p=2-n shifts the packet's intrinsic q by +4, as stated.
The source does change displayed coefficients from local Z statements to
the Q inductive-limit/commuting-face statements and back to Z in the double
complex. The geometry proof avoids inferring an integral global comparison
from that transition. Its unimplemented good subdivision for all face
unions and its choice/limit independence debt are explicitly retained.

The rational tame-symbol shadow agrees with the signed cubical faces by
the elementary valuation formula: +g,-g,-f,+f. That sign check does not
provide a backwards integral cycle map. The source-contact campaign record
was inspected for relevant scope, not treated as 24 independent mathematical
premises or as an independently reconstructed general source theorem.

## Executable review and retained failure history

The seven native tests pass through the documented audited Python runtime.
The wrapper changes the working directory, so the test-discovery path must
be absolute; an initial relative-path invocation failed before test import.
The absolute-path rerun passed. This was operational, not a mathematical
failure.

The initial adapter used dictionary equality for its reconstructed packet.
At code hash eb9c6b1674c2b4fd62fa131b45ceebb345f69ee655d5fd939b2859f11af8f5bd,
it accepted True as corner coefficient 1, False as corner coordinate 0, and
float 1.0 as coefficient 1. This did not alter the reconstructed output,
but contradicted the claimed exact native service envelope. I reported the
three concrete counterexamples without editing the owner's files.

The owner changed comparison to canonical JSON equality with non-JSON and
NaN rejection and retained structural equality/type guards. At code hash
ab5f10ea033b4faa995652fa6f5245656b07730910a120754f8a57efd2efa994,
the nested boolean/float cases are covered by hostile tests and rejected;
all seven tests pass again. The final exact envelope includes status,
output_kind and automatic_promotions, and extra claimed metadata rejects.

## Closure conditions and successor

Accept as a finite integral realization of the actual Theory312 graph and
its product fundamental face chains, with the written ambient Thom proof
kept distinct from finite checks. Preserve the supplied normal orientations,
coordinate ordering, relative deleted support and native packet envelope.
Do not export the commuting result on all chains, erase delta-admissibility,
or promote a topological cap equality to Chow equality.

The strongest next falsifiable frontier remains a non-product admissible
chain with nonzero ordinary boundary, an explicit good common subdivision,
and transported integral cocycle tables. Such a client would genuinely test
the mixed differential part outside this fundamental-cycle submodule.
