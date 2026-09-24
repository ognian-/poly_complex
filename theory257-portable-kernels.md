# Theory257 — portable kernels recovered by source adjudication

These are reusable mathematical arguments, not an assertion that the surrounding
analytic or categorical clients have been solved. Existing discoveries retain
their original provenance. The relational-square correction is append-only.

## K1. Relational transfer, saturation and genuine descent

Let q:X→Y be surjective and m:X×X→X. Define

\[
 R(y_1,y_2)=\{q(m(u,v)):q(u)=y_1,\ q(v)=y_2\}.
\]

The relational direct image is exactly
`R = q ∘ m ∘ (q × q)^op`. This is immediate by unpacking relational
composition. In particular every output has an addressed pair of witnesses.
The subsets of witness pairs giving the different outputs partition the full
input fibre. Forgetting witness pairs generally loses multiplicity.

For the original, unsaturated square the correct law is

\[
 \{q(m(x_1,x_2))\}\subseteq R(q(x_1),q(x_2)).
\tag{257.1}
\]

Equality for every pair holds if and only if

\[
 q(x_i)=q(x_i')\ (i=1,2)
 \Longrightarrow q(m(x_1,x_2))=q(m(x_1',x_2')).
\tag{257.2}
\]

For sufficiency, every representative pair has the displayed output. For
necessity, take both outputs in the same singleton. Surjectivity ensures that
all fibres are nonempty, so the relation then is the graph of a unique
operation on Y. This proves precisely when lax transfer upgrades to genuine
functional descent. Without surjectivity the assertion is restricted to im(q).

The sign quotient of F7 gives the hostile witness. Over inputs ([1],[1]),
(1,1) yields [2], while (1,6) yields [0]. Thus (257.1) is strict. The direct
image and the witness-partition theorem from
`relational-residual-transfer-theorem.md` survive unchanged; the sentence
claiming unconditional commutation of the original square in Rel does not.
The valid saturated identity explains why the older finite tests passed: they
tested the direct image, not unsaturated square equality.

Search consequence: propose a relational receiver when scalar descent fails;
retain the congruence defect and require (257.2) before offering a scalar map.
This is useful for hyperfields, operation folds and factor-occurrence quotients,
without equating their objects or coefficients.

## K2. Affine fibres: obstruction first, kernel second

For a homomorphism f:A→B of abelian groups, f^-1(b) is nonempty exactly when
[b]=0 in coker(f). Once a lift a0 is provided, a↦a-a0 identifies the fibre
with ker(f); before choosing a0 it is a torsor, not a canonically pointed group.
Both assertions follow directly from f(a-a0)=0.

For multiplication by c on Z/n, Bezout gives solvability of cw=a exactly when
gcd(c,n) divides a, and the nonempty fibre has gcd(c,n) elements. In particular
cw=1 requires c invertible. A nonzero homogeneous kernel cannot remove a
nonzero affine obstruction. This recovers P198's mathematical mechanism and
explains the cycle-lift translation-groupoid pattern at P2012. It does not
compute membership in the image of a general Chow cycle-class map.

## K3. A finite occurrence fold retains a canonical kernel, not a canonical basis

For a surjection of finite sets q:S→T and a commutative ring R, let q_*:R[S]→R[T]
send e_s to e_q(s). Choose one b_t in each fibre. The elements
e_s-e_b_t for s≠b_t form an R-basis of ker(q_*): the zero-sum condition in
each fibre uniquely eliminates the base coefficient. Consequently its rank is
|S|-|T|. A different base changes the basis, not the submodule.

For chain complexes the degreewise kernel becomes a subcomplex only when
q_* commutes with the differentials. Rank counts do not establish that square.
This is the common finite kernel behind occurrence folds and signed TL
collision kernels; signs require the actual oriented chain map and adjusted
fibre basis. It is not a theorem about arbitrary topological quotient maps.

## K4. Totalization is natural for actual bicomplex maps

Use cochain bidegrees (p,q) and commuting horizontal/vertical differentials
d_h,d_v, with D=d_h+(-1)^p d_v. Then D²=0 because the two mixed terms have
opposite signs. If f preserves bidegree and commutes with both differentials,
then fD=Df, term by term. A family of named refinement operations supplies
neither f nor these identities. The Theory149 scalar fixture illustrates the
sign law but is not an all-refinements naturality certificate.

## K5. Coefficiented P1 recovery versus a bare fold

The source at `exceptional-p1-coefficient-recovery.md` displays
C2=Z, C1=Z, C0=Z², d2=0 and d1(e)=L-R. Its retraction to Z in degrees0,2
has p0=(1,1), i0=(1,0)^t, p2=i2=1, h0(L)=0, h0(R)=-e.
The equations pi=1 and id-ip=dh+hd follow on each basis vector. A projection
to the ordinary contractible V-shaped incidence graph kills the degree2
generator. Thus the coefficiented carrier supplies a real recovery mechanism
while the bare fold does not. This is an integral chain statement, not an
identification of schemes or a universal geometric blow-up theorem.

## K6. Positivity is a separate obstruction from linear incidence

The Hall–Farkas receiver argument requires nonnegative rational marginals of
equal mass. On the connected support {(0,0),(1,0),(1,1)}, a=(2/3,1/3),
b=(1/3,2/3) passes component balance, but A={0} has Hall slack -1/3.
No nonnegative transport exists. A negative coefficient solves the linear
equations; forbidding it is exactly the additional cone obstruction.
`hall-farkas-receiver-theorem.md` gives the max-flow sufficiency argument.
Search must ask for positivity, not discharge it with a homology/rank match.

## K7. Observer-created curvature has a signed leakage formula

For a unital completely positive map E, set
D_L=E(xx*)-E(x)E(x)* and D_R=E(x*x)-E(x)*E(x).
Expanding both sides proves

\[
 [E(x),E(x)^*]=E([x,x^*])+D_R-D_L.
\]

Complete positivity supplies the Schwarz inequalities D_L,D_R≥0; the displayed
identity itself is algebraic. Their difference need not have one sign. This
retains the distinction in the Theory147 observer result and avoids replacing
two positive leakage terms by an unsigned scalar norm.

## Authority

K1–K5 and the algebraic identity in K7 have explicit arguments here. Native
finite checkers exercise witnesses and hostile neighbours; they are not proofs
of analytic/global extensions. K6's general existence criterion is inherited
from its named finite rational max-flow argument; this campaign separately
checks the exact hostile witness. Formal proof coverage is reported in its own
receipt. No result is promoted by matching text, record count or agent agreement.
