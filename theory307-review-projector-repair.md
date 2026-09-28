# Theory307 independent attack — noncommutative cumulative-projector repair

Advisory ring-level review, based only on the identities in the main agent's
bounded question. No source-current Chow identities were inspected or
verified in this review. No corpus mirror was read. This packet creates no
atlas/grammar promotion; `automatic_promotions=0`.

## Verdict and exact hypotheses

The proposed repair is correct. Let R be an associative ring, and let
E,P_1,P_2 be elements satisfying

    E^2=E, P_i^2=P_i,
    EP_i=P_iE=P_i,
    P_2 P_1=P_1.

No commutativity, transpose, scalar division, positive metric, or characteristic
assumption is needed. Equivalently work in the corner ring ERE, whose unit
is E. In a geometric application all products must be defined as composition
in the SAME endomorphism ring, with the same variance and grading conventions.
The hypotheses must hold at the authority level of the desired conclusion;
identities only after realization give projectors only after realization.

Set

    D_1=P_1,
    D_2=(E-P_1)P_2,
    D_3=E-D_1-D_2=(E-P_1)(E-P_2).

Then all D_i are idempotent, D_iD_j=0 for BOTH orders when i!=j, and
D_1+D_2+D_3=E.

## Direct proof, with multiplication order retained

Let Q=E-P_1. Then Q^2=Q and QP_1=P_1Q=0. Therefore

    D_2^2 = QP_2 QP_2
          = Q(P_2-P_2P_1)P_2
          = Q(P_2-P_1)P_2
          = QP_2 = D_2.

The two orthogonality checks are distinct:

    D_1D_2=P_1QP_2=0,
    D_2D_1=QP_2P_1=QP_1=0.

Hence S=D_1+D_2 is idempotent. E acts as identity on S, so E-S=D_3 is
idempotent and orthogonal to S on both sides. Since SD_i=D_iS=D_i for
i=1,2, this gives D_3D_i=D_iD_3=0 separately. The sum identity is definitional.

The absorption condition P_2P_1=P_1 is a convenient sufficient hypothesis
that also encodes the intended increasing image filtration. It is NOT the
weakest hypothesis for orthogonalization alone. Under the other corner and
idempotence assumptions, the exact additional condition for the D_1,D_2
pair to be orthogonal is

    (E-P_1)P_2P_1=0.

Indeed D_2D_1 is that expression, D_1D_2 is automatically zero, and
D_2^2-D_2=-(E-P_1)P_2P_1P_2. Vanishing of the first expression therefore
also guarantees idempotence and the D_3 conclusion. The stronger absorption
is retained below because it is needed for the claimed original image
filtration. For example P_2=0 need not contain im(P_1), although it satisfies
the weaker condition and gives a valid but differently interpreted splitting.

## What happens to the original cumulative projector

In general S=D_1+D_2 is NOT P_2. Its correction is

    S=P_2+P_1(E-P_2).

Nevertheless the exact absorption identities are

    SP_2=P_2,    P_2S=S.

For any module or vector-space realization these imply im(S)=im(P_2).
Moreover

    im(D_1)=im(P_1),
    im(D_2)=im(P_2) intersect ker(P_1),
    im(P_2)=im(P_1) direct_sum im(D_2).

For the middle identity, P_2D_2=D_2 and P_1D_2=0 give one inclusion; if
v=P_2v and P_1v=0, then D_2v=v, giving the reverse inclusion. Inside im(E),
the image of D_3 is a chosen complement to im(P_2) and represents the
quotient im(E)/im(P_2). It is generally NOT ker(P_2). In fact

    D_3P_2=0,
    P_2D_3=P_1P_2-P_1,

and the second expression need not vanish. Thus changing the kernel of the
cumulative projector is essential; demanding S=P_2 or im(D_3)=ker(P_2)
would add an unjustified two-sided compatibility condition.

In an additive idempotent-complete category the argument is about direct
summands rather than abelian quotients. The objects (M,S) and (M,P_2) are
isomorphic: the morphisms represented by S:(M,S)->(M,P_2) and
P_2:(M,P_2)->(M,S) compose to the respective identities by P_2S=S and
SP_2=P_2. Hence the repair produces a direct-summand splitting of the
cumulative object, without asserting that a categorical quotient exists.

## The triangular A_i hypotheses really suffice

Suppose finitely many A_1,...,A_m satisfy, exactly in R,

    sum_i A_i=E,
    A_iA_j=0 whenever i>j,
    EA_i=A_iE=A_i.

Then E^2=sum_i EA_i=E. For P_k=sum_(i<=k) A_i, the corner identities are
immediate. If l>=k, then

    (E-P_l)P_k=sum_(i>l,j<=k) A_iA_j=0,
    P_lP_k=EP_k=P_k.

Taking l=k proves P_k^2=P_k. Thus the exact hypotheses used in the repair
follow without assuming that each A_i is itself idempotent. Indeed individual
A_i need NOT be idempotent, as the nilpotent hostile below demonstrates.
The ORDER of the triangular vanishing is critical; reversing it changes
which side of the repair must be used.

The repair also extends to the whole finite filtration. Let P_0=0,
P_m=E, S_0=0, and recursively define

    D_k=(E-S_(k-1))P_k,
    S_k=S_(k-1)+D_k.

Then D_1,...,D_m are pairwise orthogonal idempotents summing to E, and

    S_kP_k=P_k,    P_kS_k=S_k.

Proof by induction: assume S_(k-1) is an idempotent orthogonal sum and
P_(k-1)S_(k-1)=S_(k-1). The filtration relation gives
P_kS_(k-1)=P_kP_(k-1)S_(k-1)=S_(k-1). Apply the two-projector calculation
to S_(k-1),P_k. It yields idempotent D_k orthogonal to S_(k-1) on both
sides, hence orthogonal to every earlier D_j, and gives the displayed
absorption identities for S_k. At k=m, D_m=E-S_(m-1) and S_m=E.
An equivalent order-sensitive closed formula is

    D_k=(E-P_1)(E-P_2)...(E-P_(k-1))P_k.

For module realizations im(S_k)=im(P_k), so the corrected summands split
exactly the original cumulative image filtration. For finite-dimensional
vector spaces rank(D_k)=rank(P_k)-rank(P_(k-1)); repeated filtration steps
produce a zero corrected summand rather than a spurious nonzero grade.

## Exact hostiles and checks

For E=I_2, P_1=[[1,0],[0,0]], P_2=[[1,b],[0,0]], both cumulative matrices
are idempotent and P_2P_1=P_1, while P_1P_2=P_2. The naive difference is

    P_2-P_1=[[0,b],[0,0]],

which is nonzero and square-zero when b!=0 over Q. The repair instead gives
D_1=diag(1,0), D_2=0, D_3=diag(0,1), exactly as the identical cumulative
images require. Here ker(P_2)=span((-b,1)) while im(D_3)=span((0,1)).
The A_i=(P_1,P_2-P_1,E-P_2) satisfy all the stated triangular hypotheses,
yet A_2 is nilpotent. This rules out silently promoting triangular summands
themselves to idempotents.

Dropping even the weaker preservation condition can break the repair. Take
E=I_2, P_1=diag(1,0), P_2=[[0,0],[1,1]]. Both P_i are idempotent, but
D_2=P_2 and D_2D_1=[[0,0],[1,0]]!=0; D_3=[[0,0],[-1,0]] is nonzero
square-zero. Sum E alone does not certify a decomposition.

An independent exact SymPy check also used four rational cumulative matrices
with images span(e_1,...,e_k), respectively with nonzero top-right blocks:

    P_1 first row = (1,2,3,4), other rows zero;
    P_2 first rows = (1,0,5,6), (0,1,7,8), other rows zero;
    P_3 first rows = (1,0,0,9), (0,1,0,10), (0,0,1,11), last row zero;
    P_4=I_4.

These are genuinely noncommuting: P_1P_2-P_1 has first row (0,0,16,18).
Exact checks confirmed all triangular A_iA_j vanish for i>j, all repaired
products D_iD_j are delta_ij D_i, the sum is I_4, both cumulative absorption
identities hold, and the corrected ranks are (1,1,1,1). The audited Python
wrapper was used with bytecode disabled. These finite checks corroborate
but do not replace the ring proof.

## Realization and Chow authority boundary

To obtain actual graded Chow projectors, the main lane must verify that the
input A_i/P_i/E are correspondences in the relevant endomorphism ring and
that the hypotheses hold modulo rational equivalence there, with the correct
composition order and coefficients. A citation to source proximity, a
cohomological identity, or a numerical check alone does not establish these
Chow identities. This review has not inspected the source and makes no such
promotion.

An additive realization functor preserving composition carries this algebraic
construction to orthogonal realization projectors. Their cumulative images
agree with the original cumulative images by the absorption identities. To
identify individual images with specifically NAMED graded pieces, one needs
an independent source identification of the cumulative filtration and its
grading, or the realized cumulative projectors' full actions. If the realized
P_i already commute and satisfy the usual cumulative action, then the repair
realizes the usual differences P_k-P_(k-1); the correction terms vanish after
realization. If only cumulative images are known, the repair gives a splitting
whose factors are isomorphic to successive filtration quotients, not a proof
that those images equal previously chosen canonical subspaces.

No automatic self-duality, multiplicativity, polarization compatibility,
canonicality under changing the cumulative projectors, family compatibility,
integral lift, or motivic realization of an independently named graded object
follows from this ring argument alone. These are separate guards/reopening
questions. Algebraic conclusion: the repair is valid under the displayed
identities and provides a concrete route from one-sided cumulative choices
to honest orthogonal direct summands, with all source-level authority still
to be checked by the main lane.
