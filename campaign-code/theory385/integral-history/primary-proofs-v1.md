# Theory385 integral/history: changed receivers and full boundary classes

Advisory only. Baseline c8165ff56db26598f423b0965f8768276d168f59. The
Theory384 mathematical inputs are its root v1 coverage/decisions and assembly
v2 role map. Every predecessor theorem is an input with its original guards.
There are no automatic promotions, native ports, or whole-parent closures.
Exact-source anchors and transitive code inputs are separately pinned.

## A. Original Work2: adjacent chamber and the entire weighted wall fibre

Keep the original 324 top coordinates, 486 primitive coordinates and all 85
periods, with the one puncture relation. The four varying puncture periods are
(-a,-b,a,b) at 0,1,40,41; the compact periods remain
(1/9,-1/10,1/11,-1/12). On the triangle with vertices
(7/20,2/5),(2/5,9/20),(39/100,41/100), the exact radius is (a+b)/14.
This crosses the old a=b edge and lies on its b>a side. If all puncture
integers vanish, the adjacent-star sum has period a+b and norm14. If any
puncture integer is nonzero, one star has residual at least1-b and norm8.
Throughout this triangle, 4a+11b<=7, so (a+b)/14 <= (1-b)/8.
These cases exhaust all integer sectors, including compact integers. The
three retained rational primal/dual vertex certificates attain the lower
bound in the zero sector. Their affine interpolation proves the upper bound
at every point of this triangle, with all period equations retained.

For w_j=1+(j mod3)/4 and t=69/151 the radius is8/151. The prior weighted
star proof gives its global lower bound. The new calculation exhausts all
162 admissible integer period sectors at this radius: exactly105 have
minimum8/151; the other57 have a strictly larger exact primal/dual optimum.
No sector outside the enumerated integer boxes is possible, because
|p_i-n_i| <= R sum_j |C_ij|w_j is necessary for each literal period equation.
The balanced puncture recursion enforces sum_i n_i=0, and the four compact
coordinates are independently exhausted. No numerical optimizer supplies
mathematical authority: each result has exact rational primal feasibility,
dual norm<=1, and equal primal/dual objectives.

The entire correction fibre has an exact finite H-description. For each of
the105 minimizing period vectors n, let

    P_n={r in R^324 : C r=p-n, -R w_j<=r_j<=R w_j for every j}.

Every point of P_n, not only a returned vertex, is allowed. Take the original
integer section J_n, then all integer corrections are J=J_n+delta b with
integral b, and all real primitives are
h=k(f-J-r)+z, delta z=0. Conversely every minimizer has exactly this form:
its periods determine n; exactness of the zero-period difference gives k;
the difference of two integer corrections with equal periods is an integral
coboundary because the original marked integral cohomology is torsion-free.
The original arithmetic contraction checks every coordinate. This describes
continuous residual directions and integral gauge directions explicitly.

The literal object metric g_w=diag(w_j^-2) gives energy
E(r)=sum_j(r_j/w_j)^2 on each P_n. Its vertex values are saved; they are not
constant across the complete fibre. The period observer p-n also separates
sectors. Thus a common optimum radius does not determine the retained metric
observer. Changed weight laws with denominators5 and3 give certified exact
radii9/166 and27/550 at t=9/20. No arbitrary84-period phase theorem follows.

## B. Seventh ordered comparison and genuinely nontrivial coefficients

Write f1=F,f2=H,f3=Q,f4=R,f5=V,f6=W, degrees0 through5. The next defect is

    U7=E6 W-FW+HV-QR+RQ-VH+WF,

where juxtaposition means tensor product after the ordered diagonal and
(A tensor B)(l tensor r)=(-1)^(|B||l|) A(l) tensor B(r). Thus the displayed
sign of the i|(7-i) split is (-1)^i, and its evaluation includes the
additional Koszul sign (-1)^((6-i)dim(l)). The differential of U7 is zero in
the Hom complex. To verify this, differentiate each ordered insertion.
Two adjacent diagonal insertions cancel by coassociativity. Internal
insertions in the left or right block cancel those produced by E6W; moving
a right insertion past the left block gives precisely its Koszul sign.
Every remaining triple split (a,b,c) occurs twice, with signs differing by
one, from (a+b)|c and a|(b+c). There is no commutation of ordered factors.
The lower six identities are the necessary inputs to this proof.

For each source cube c, define Z(c)=k(U7(c)+Z(dc)) in its sevenfold lifted
carrier. Induction and the preceding closedness show that the argument is a
cycle; its positive degree gives zero augmentation. Therefore

    dZ-Zd=U7.

This is an integral seven-input comparison on the declared lifted cubical
carrier. The power2 degree3 computation is exact and returns zero for this
particular defect. The power3 degree3 attempt has a180-second sparse
arithmetic cap; its actual result is saved separately. A nonzero witness is
not asserted if that capped computation stops. This remains a specifically
registered residual, rather than being replaced by the written existence
proof or another low-degree zero example.

For the sign system chi=(-1,1,1,1), a simply connected lifted cube does have
a contraction: trivialize coefficients at its lower vertex by parallel
transport and conjugate the ordinary cubical contraction. This construction
has no path ambiguity on the cube. Descent to the quotient is a distinct
question. On the torus one-cell Koszul complex, d(e0)=-2, so augmentation to
ordinary Z cannot be a chain map. After adjoining1/2, h=(-1/2)e0 wedge is a
contraction: i_a(e0 wedge)+e0 wedge i_a=a0=-2. This supplies a concrete
nontrivial-local-system carrier and a precise integral descent obstruction.
There is no arbitrary-local-system integral formality claim.

## C. Actual X3 Fox/Laurent coefficients, powers and changed relative sequence

Use the original 3-subdivision of the four-torus, with all81 vertices and
all cells through degree3 retained; the81 labelled four-cubes give the
relative chain group. For cell(v,I), the i-th upper face receives chi_i if
v_i=2 and coefficient1 otherwise; the lower face receives-1, with the
usual ordered sign(-1)^position. This is the actual local coefficient
complex, not an ordinary incidence matrix relabelled as twisted.

For power m, set source character chi^m and target character chi. Sum over
0<=s_i<m on axes in I. The term beginning at w=mv+s has cell w mod3 and
coefficient product_i chi_i^floor(w_i/3). This formula gives F_k in every
degree0..4. Internal translated faces cancel in pairs. The final upper face
compared with the initial lower face differs by chi_i^m on the source and
by the total target transport on the image. Hence

    d_chi F_k = F_(k-1) d_(chi^m).

The saved matrices check this identity on every original cell for m=2.
Changed characters and m=3 are separately callable checks. In the one-cell
model the first coefficient correction is the geometric series
S_m(chi_i), satisfying (chi_i-1)S_m(chi_i)=chi_i^m-1. For chi_i=-1,m=2 it
is0, not2; this is precisely why the source and target cannot be treated as
the same coefficient module.

The attaching square on axes0,1 carries [g0,g1]. Its abelianized Fox row is
(1-g1,g0-1,0,0). For the chosen sign character this is(0,-2,0,0), whereas
the trivial attaching word with the same ordinary exponent sums has zero
Fox row. Thus equal ordinary incidences do not determine this local
coefficient attaching map. All puncture labels and relative power columns
remain visible, but the ranks necessarily change: d1,d2,d3,d4 have ranks
81,243,243,81. Consequently H3(X3;chi) is free of rank81, and the81 labelled
puncture boundaries have80 unit Smith factors and one2. The relative exact
sequence is

    0 -> Z^81 -> H3(X3;chi)=Z^81 -> H3(T4;chi)=Z/2 -> 0.

The compact twisted H4 is0. One can also derive the compact twisted groups
from the tensor complex [-2:Z->Z] tensored with three zero-differential
circle complexes; in degree3 it gives Z/2. The original untwisted
0->Z->Z81->Z84->Z4->0 is retained unchanged only as the trivial-coefficient
input. An even power does not preserve84/80/81 as equal local-system ranks.

## D. A larger stabilizer orbit with a nonzero retained period

Translate the old two-edge half-coboundary simultaneously in axes2 and3,
forming three disjoint copies. Add the integral constant(2,3)-cochain h.
The resulting f is invariant under the order6 group generated by this
order3 translation and the old order2 reflection in axes0,1. Its(2,3)
period is9, so this is a changed nonzero-period receiver.

At radius1/2 every half-integral coordinate has two possible integers, every
integral coordinate is fixed, and every zero coordinate stays0. Solve the
complete next-differential equations by exact rational row reduction; only
three binary parameters remain. Enumeration gives eight and only eight
minimizers. The translation cyclically permutes the three choices and the
reflection complements them. Their orbits have sizes2 and6. No minimizer
is fixed by the full group. For every R in[1/2,1), precisely the same integer
coordinate sets occur, so no fixed correction appears. At R=1 the integral
cochain h is invariant and feasible. Thus the sharp equivariant loss is2
on this larger group, including a six-element minimizer orbit and a nonzero
original period. This is a bounded domain result, not a universal selector.

## E. The full weight10 boundary image kills the declared subgroup defect

The predecessor300 columns span a subgroup of index8 in the rank300 full
integral face kernel. That statement remains correct. The missing question
is the image of all allowed degree3 elements, not their rational rank.

Use the entire free integral Lie algebra in degree3 on the retained
x,y,R1..3,S1..3,T0..2,U0..5 and the actual weight8,9,10 attached generators.
The rational attachment columns are cleared by their recorded individual
denominators, exactly as in the predecessor's declared integral model.
Weights are1,3,4,7,8,9,10 respectively. Retain all four actual face maps and
all three actual degeneracies. On the underlying simplicial abelian group,

    P3=(1-s0 d1)(1-s1 d2)(1-s2 d3)

is an integral retraction onto N3=intersection_(i=1)^3 ker(di); rightmost
factor acts first. Indeed, killing dn with1-s_(n-1)dn preserves previously
killed higher faces by the simplicial identities. Repeating downwards gives
all lower-face equations, and P3 is identity on N3. Therefore all Moore
boundaries are generated by d0 P3(w), with w ranging over the full integral
Lyndon basis of the declared weight10 degree3 free Lie algebra. This proves
generator completeness; restricting to brackets of selected old fillers
would not prove it.

Expand P3 into its eight ordered face/degeneracy terms and evaluate every
weighted Lyndon word. Exactly720 nonzero boundary columns result. Every
column has all degree2 faces zero. Express them in the previously saturated
rank300 kernel basis K; the exact equation K X=M holds over Z. The full
image has rank300 and all Smith factors1. More strongly, the saved integral
720 by300 matrix R satisfies X R=I300. Thus every primitive face cycle is
an actual allowed boundary. All three order-two classes of the old
300-column subgroup are killed by omitted admissible boundaries. The old
index8 is not rewritten as an erroneous calculation, and no all-weight
homology theorem is inferred.

The complete weight11 face matrix has shape28986 by3822 in the associative
coefficient embedding of the entire integral Lyndon basis. The original
91-term face [z,x] remains a labelled column, with both0000 and1111 cylinder
endpoints. The first direct integer-kernel algorithm exceeded its exact
PARI1GiB stack bound. The alternate rational-kernel/saturation attempt and
its final outcome are separately retained. Only an actual full kernel and
full-image certificate can settle the weight11 question; a single91-term
cycle or a rational rank does not do so.

## F. Non-unimodular third relation and actual coefficient-graded X3 map

Let E=Lambda_Z(x,y,z) and impose ax,by,c(x+y+qz), with q>=2. The putative
basis change z'=x+y+qz has determinant q, so the predecessor's unimodular
shear cannot be used integrally. Build the full left-multiplication matrix
E^3->E, with all exterior signs, and compute each homogeneous kernel over Z.
Each block saves its complete kernel and unimodular Smith transformations;
this gives the entire homogeneous kernel, not a field syzygy transplanted
to Z. At(a,b,c,q)=(4,6,10,2), the quotient is Z in degree0;
Z/2+Z/2+Z/120 in degree1; (Z/2)^3 in degree2; and Z/2 in degree3.
Rational scalar extension kills all positive degrees; mod2 all relation
coefficients vanish and the quotient becomes the full exterior algebra.
This strict change records the Tor contribution rather than commuting
kernel formation with a nonflat scalar extension.

There is no map sending x,y to the original nonzero primitive H1(X3;Z)
classes: ax and by would remain nonzero. There is a different, explicit
coefficient-graded map. Let chi=(-1,1,1,1) and use coefficient algebra
Z plus Z_chi, with chi tensor chi=1. On actual subdivided X3 let tau be the
cochain1 on positively oriented axis0 edges that cross the wrapping seam
and0 elsewhere. The constant local0-cochain has differential-2tau;
dtau=0. Thus t=[tau] has order2. Sending x,y,z to t kills the three relations
iff a,b,c(2+q) are even. Their cochain nullhomotopies are respectively the
constant coefficients -a/2,-b/2,-c(2+q)/2. The square t^2 lies in ordinary
H2(T4;Z), is2-torsion, and hence vanishes; restriction to X3 preserves this.
Thus the map from the exterior quotient is well-defined in the
coefficient-graded cohomology algebra. It is nonfaithful and does not
preserve the four original primitive degree-one classes. It supplies a
literal changed relation-vanishing map, with those losses explicit.

## G. Initialized length/work/history law and smooth physical controls

Use the literal seven-rule source376 table and the actual Theory384 machine
M1, not a newly invented numerical branch. Initialize frontier r0=2, all
marks0, all other history E, blank work except a head bit a in{0,1}, initial
control S:p and head0. Give the two initial configurations masses p and1-p.
The source table preserves the finite tape support and records each literal
control/read/rule transition. For each finite horizon, retain all complete
symbols from a fixed padded interval, both stack lengths, physical codes and
the full ordered history. Exact blank-tail coding identifies every retained
configuration. The saved12-step paths contain only transitions accepted by
the completed seven-rule validator; the all-seven-rule theorem is an input.

For a cylinder [s0,...,sn], define its mass as the sum of initial masses
whose deterministic trajectory has that prefix. Every cylinder has one
continuation for each compatible initial atom, so summing over the next
state returns its mass. This proves consistency for every horizon; terminal
states may be absorbed in the path-space law after halting. The extension
is simply the pushforward of the original two-point probability space into
complete trajectories. A general random input needs a separately specified
consistent initial product-bit law. These are initialized, time-dependent
laws. Their increasing checkpoint frontier precludes stationarity with that
fixed initialization. They are atomic and singular to filled-rectangle
Lebesgue measure; determinant1 does not identify those laws.

The literal source physical embedding is
G_s(L,R)=(c_s+kappa L,3/8+kappa R), kappa=1/(32N), with separated control
squares. For the two reachable initial branches a=0,1, the target controls
A:p|0 and A:p|1 are actual distinct physical squares. They are adjacent in
the selected two-atom initialization family, not necessarily adjacent among
all allowable noninitialized symbol boxes. Across their intervening gap set
eta(t)=exp(-1/t) for t>0 and0 otherwise and

    theta(t)=eta(t)/(eta(t)+eta(1-t)).

Extend theta by0 and1 outside[0,1]. It is smooth and flat at both endpoints;
on(0,1), theta'=theta(1-theta)(t^-2+(1-t)^-2)>0. Interpolate physical
control position c0+(c1-c0)theta(t), retaining tape coordinates. The inverse
is smooth on the open gap; no smooth inverse is asserted at flat endpoints.
This is an explicit physical control bridge. It does not contradict the
old obstruction to interpolation into a finite discrete control space.

For an actual addressed branch with displacement d, choose source/target
rectangle centres c0,c1 and put c_t=(1-theta)c0+theta c1 and
A_t=diag(exp(-d log(B)theta),exp(d log(B)theta)). Then
F_t(z)=c_t+A_t(z-c0) is a smooth volume-preserving affine isotopy with the
correct full-rectangle endpoint map. Its velocity is

    v=(dot(c_x)+a(x-c_x), dot(c_y)-a(y-c_y)),
    a=-d log(B)theta',
    H=dot(c_x)(y-c_y)-dot(c_y)(x-c_x)+a(x-c_x)(y-c_y).

Thus v=(partial_y H,-partial_x H), and partial_t F_t=v(F_t). A smooth
compact cutoff chi equal1 on an open neighbourhood of the compact swept
tube gives X_(chi H)=v there. Outside, the additional H grad(chi) terms are
retained. This constructs a local smooth route for the actual branch,
including derivatives and inverse domain. Simultaneous routing of every
box, and the source global three-dimensional forcing, remain separate.

## H. Literal swept prism and all lateral faces

The initialized work0 path begins with actual rules1,2,3. For rules1 and2,
use the addressed first source rectangle and its actual first image as the
second addressed subrectangle. Rule1 is a stay write and its full image has
the exact next read prefix; rule2 is the validated mark-and-right move. Thus
there is actual source membership and composability, not only a numerical
matrix product.

For sigma=I_u times I_v with its ordered orientation, put
P=(F_t)_#(I_t times sigma). The product boundary is

    dP=F1#sigma-sigma-P(d sigma).

All six signed faces are saved: t=1 positive,t=0 negative,u=1 negative,
u=0 positive,v=1 positive,v=0 negative. At the shared transition, the first
terminal face and the second initial face cancel with their parameterized
addressed cells equal. The four lateral faces of each prism remain; omitting
them would give a false chain identity. The physical acceleration is
(ddot(c_x)+(a'+a^2)(x-c_x),ddot(c_y)+(-a'+a^2)(y-c_y)). On the uncut tube,
i_v(dx wedge dy)=dH. For each smooth1-form omega, Stokes equates the integral
of d omega over the swept rectangle to the two endpoints and the four
signed lateral integrals. These give actual local chain and forcing-face
equations. They do not produce the global source velocity, pressure or a
native whole-machine transition interface.

## I. All mixed third jets and a literal HSI congruence obstruction

The same three validated branches are composed through the two nonlinear
charts C1(u,v)=(u/(1-u),v/(1-u)) and
C2(u,v)=(u/(1-v),v/(1-v)). The intermediate chart maps cancel only with their
actual inverse and denominator guards. The resulting two components are
N/D with affine N,D in the starting chart coordinates. All eight ordered
third partials for each component are checked against

    partial_ijk(N/D)=2(N_i D_j D_k+N_j D_i D_k+N_k D_i D_j)/D^3
                     -6N D_i D_j D_k/D^4.

This includes mixed xxy,xyx,yxx,xyy,yxy,yyx and both pure derivatives.
Original coded points are evaluated exactly and lie away from every chart
divisor. The retained pair signature consists of integer constants,
addition,multiplication,negation,nonzero inversion,fixed integer powers and
cross-multiplication equality. These rational operations respect simultaneous
nonzero scaling of each numerator/denominator pair. There is no scalar
readout primitive, variable exponentiation primitive, or original EML scalar
multiplication theorem hidden in this external pair receiver.

There is also a sharper literal source-congruence hostile. In N[X], let
theta be evaluation at X=2. Its1-class is exactly{1}; X theta 2. The displayed
large-exponential rule in IdempotentHSI2.tex line773 gives2^X=infinity and
3^X=infinity, while2^2=4 and3^2=9. An exponential congruence extending theta
would therefore imply4 equivalent9, which contradicts evaluation at2.
Thus the singleton1 condition alone does not make this literal quotient
compatible with exponentiation. Additional hypotheses controlling constant
versus nonconstant exponent classes are necessary for this proposed receiver.
This is a directly checkable qualification of the stated source adapter,
not a wholesale conclusion about HSI algebras. The older equal-projective-pair
4 versus64 hostile remains a distinct original-signature obstruction.

## J. Signed transpose with torsion and an actual valued framing functor

Retain the actual seven ordered SL3 representatives and their transported
right sign. Over M=Z/14, the changed signed Schreier matrix still satisfies
S(g)^t=S(g^-1). Tensoring the actual ordered cellular boundary with this
coefficient action commutes exactly with the chain action. On the original
induced sign coinvariants, T is the integral induction/Shapiro isomorphism
and Tdagger=7T^-1, so no7-inversion is needed. On a cyclic Z/14 coefficient,
ker(Tdagger)={0,2,4,6,8,10,12}, image={0,7}, and cokernel has order7. The
changed Z/21 instance similarly retains its coefficient-dependent torsion.
A normalized projector is not installed over either ring.

A genuine category change supplies the missing valued object. Let
K=C((t)),O=C[[t]]. For the framed trivial principal SL3(C) bundle with
cocharacter diag(z,z^-1,1), pull back along formal punctured arcs z=t^n.
The retained frame identifies the resulting lattice

    L_n=diag(t^n,t^-n,1) O^3.

This is an actual lattice functor on these framed equivariant arc objects,
with transition g_ab=diag(t^(a-b),t^(b-a),1); g_ab g_bc=g_ac. The two stacky
rays2,-3 give their literal lattices, and a changed ray4 is also computed.
Each L_a and L_b has colength |a-b| relative to their intersection; the total
relative length is2|a-b|. Thus a valued framing comparison exists in the
C((t)) apartment. It is not a map to the old Q2 building: a field embedding
C->Q2 would send i to a square root of-1, which Q2 does not contain.
The old sign-extension and state/core/metric residuals are unchanged.

## K. An oriented changed carrier with faithful retained history

Construct N_H as the mapping torus of the torus shear(z,y)->(z,z*y).
Its monodromy matrix[[1,1],[0,1]] has determinant1. The actual fundamental
group presentation has relators[x,z],[x,y]z^-1,[z,y]. The oriented3-cell is
the fundamental torus square times[0,1], with top glued to bottom by this
shear and lateral strips attached along those relators. Its cellular ranks
are(1,3,3,1); the only nonzero ordinary boundary entry is the coefficient-1
of z in the middle relator. Hence H1=Z2,H2=Z2,H3=Z, with the displayed
oriented3-cell generating H3. This is actual relation and attaching data,
not the exponent-sum row by itself.

Faithful history requires a larger receiver. Set Y=N_H times Q times X3,
where Q is the original3-skeleton of B(F570) times T3. The inclusions
q->(identity,q,basepoint) and x->(identity,basepoint,x) preserve every
original reduced history word and every original X3 cell/puncture label.
The cycle N_H times{q0}times{x0} pairs1 with the pulled-back orientation
class. The span Q times X3 <-Y->N_H is an oriented3-dimensional
correspondence: integrating the pulled-back orientation over the compact
N_H fibres gives1. Projection to N_H alone forgets history; the combined
product receiver retains it faithfully. This does not create a faithful
homomorphism from the original free-times-torus group to Heisenberg, nor
invalidate the predecessor's universal zero-H3 theorem for that category.
It isolates the exact price of adding an independent orientation producer.

## L. Remaining source controls and authority

Fresh source probes include a length9 Thompson status collision with a new
five-step continuation; a6-crossedge two-block graph law with retained fine
profiles; an incoming differential[[4,2,0],[0,6,0],[0,0,0]] with its exact
unimodular Smith data; and the two-dimensional prior chart
(x,y)=(u,v)/(1-u-v) from u,v>0,u+v<1/2. Its source density8 becomes
8/(1+x+y)^3 on x,y>0,x+y<1, with integral1. Neither the initialized tape law
nor that geometric prior is inferred from a determinant alone.

For the actual full group(Z/17)^4, the norm satisfies N_G^2=17^4 N_G;
the coefficient17 belongs only to a cyclic order17 subgroup. Characteristic17
makes either norm square0 and prevents the corresponding averaging projector.
The full-group distinction is retained in every inseparable/coefficient
binding. The original SL2 filtration, Fermat selection, source Conduche
unique lifting, ambient geometric cells and whole native forcing remain
registered missing producers. Shared mathematical families count once;
per-binding applications do not create independent proofs or training data.

## M. Final bounded outcomes and cross-lane application

The weight11 alternative was stopped at929 observed wall seconds after the
announced900-second bound (the29-second overrun is recorded). RSS at stop
was1643740KiB. It had not returned a full rational kernel, so neither an
integral kernel basis nor a full weight11 boundary image is claimed. The
entire28986 by3822 integer face matrix, its Lyndon words and face labels are
frozen for an efficient successor algorithm. The power3 sevenary attempt
stopped at its180-second bound without a nonzero witness. These are bounded
computational outcomes, not nonexistence theorems. The written sevenary
carrier proof and the fully certified weight10 result have separate authority.

The analytic lane consumed the initialized recorder law. Its proposed
extension adds an explicitly independent uniform U and conditions on U<eta,
giving Y=-log(U/eta). That yields a normal state-preserving map on the
extended probability space, but the recorder transition fixes U while the
Gamma/CIR generator acts on Y, so the original generator square is still
missing. This is the exact residual carried into affected law/core/metric
bindings. Geometry consumed the sign-character calculation as a variance
hostile: its ordinary bilinear power prism cannot use the same contraction
after this coefficient change. Neither cross-lane use alters the ordinary
84/80 markings or converts an external probability coordinate into physical
source randomness.
