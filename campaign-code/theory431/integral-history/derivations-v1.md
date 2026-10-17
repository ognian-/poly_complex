# Theory431 integral/history mathematical derivations

This is an advisory record on the actual installed Theory431 scope. All original
completion predicates, coefficients, markings and completed operands survive.
Only root can admit or publish these results. Automatic promotions are zero.
Computational checks below are separated from universal written arguments.

## 1. Actual initialized-history map extends to all arities over Q

Let A be the original rational cubical cochain complex, with the actual cup
product used in430, and F and h the actual429 maps. Cochain variance is essential:
F is the transpose of the cellular chain map; h is the transpose of H0 and has
cohomological degree -1. The exact inherited identity is F-id=dh+hd. The cup is
an associative unital DGA product: the interval diagonal is
Delta(e)=v0 tensor e+e tensor v1 and Delta(v)=v tensor v. It is a chain map,
coassociative and counital by expansion on the two vertices and edge. Signed
tensor products of this diagonal have the same properties. Restriction to the
actual3-skeleton preserves them, because every face of an existing cube is
present. Dualization supplies the Leibniz identity, associativity and unit used
below. This argument, rather than selected numerical probes, supplies the DGA
hypothesis.

Set |sa|=|a|-1. On the reduced tensor coalgebra T^c(sA), define the degree1
coderivation b by b1(sa)=-s da and b2(sa,sb)=(-1)^|a| s(a cup b).
The DGA identities just established give b^2=0, including the Koszul signs.
Let hbar=-s h s^-1 (degree-1). We construct a degree0 coalgebra map Fbar and a
(id,Fbar)-coderivation H with only nonzero core hbar. Thus H on a tensor is the
sum of id-prefix tensor hbar tensor Fbar-suffix terms, with the usual Koszul
sign for moving hbar past the prefix. Coalgebra maps are determined by their
cores f_n; the coderivation identity is
Delta H=(id tensor H+H tensor Fbar)Delta.

Inductively choose the core of Fbar-id equal to that of bH+Hb. On length1 this
requires f1-id=b1 hbar+hbar b1=s(F-id)s^-1, exactly the actual429 relation.
For n>=3 the only contribution to the length1 output is
f_n=b2(hbar tensor f_(n-1)); at n=2 the extra term H b2 and the
id-prefix term are present. Expanding the latter gives
f2(sa,sb)=(-1)^|a| s B(a,b), where

B(a,b)=h(a) cup F(b)+(-1)^|a| a cup h(b)-h(a cup b).

This is the inherited actual arity2 correction. In ordinary unsuspended
A-infinity conventions the arity3 component is
C(a,b,c)=(-1)^|a| h(a) cup B(b,c).

Here is the induction proving all equations, rather than extrapolating from
arity5. Put E=Fbar-id-(bH+Hb) and D=bFbar-Fbar b. Since b^2=0, D=bE-Eb.
The coalgebra and coderivation identities give
Delta E=(id tensor E+E tensor Fbar+H tensor D)Delta
(the last sign is positive because H has odd degree). Suppose E and D vanish
on all tensors shorter than n. On length n every reduced coproduct term on the
right vanishes: all its factors have shorter input length. Hence E on length n
is primitive. Its core is zero by the recursive definition, so E itself is
zero. The formula D=bE-Eb then makes D zero on length n, since b only preserves
or lowers tensor length. This proves by induction Fbar-id=bH+Hb and
bFbar=Fbar b on every finite tensor. Conilpotence means each calculation is
finite; no convergence or completed-bar hypothesis is needed.

Since f1 is homotopic to id, this is an A-infinity quasi-isomorphism. It is
strictly unital: h(1)=0 and F(1)=1, so B(1,a)=B(a,1)=0; the recursive formula
then vanishes whenever an arity>=2 input is1. No strict inverse is asserted.

The new exact executable checks use both actual429 history maps and94 changed
inputs across arities2,3,4,5, with varied degrees and rational coefficients.
Fourteen sampled arity3 inputs have nonzero defects if f3 is omitted (the file
retains two witnesses per original map). These are computational evidence
for sign/implementation correctness; the induction above is the universal
proof. The failed first implementation used Python negative integer powers,
which introduced floating coefficients; v2 uses Sage integer powers throughout.

Primary-source mechanism: Bandiera--Schaetz, arXiv1607.03654v2, AppendixA,
cofree bar construction and suspended signs. The recursive actual-history
extension is derived here; it is not attributed to a source theorem about our
particular map. This remains rational, sometimes negative, and separate from
integral/positive, cyclic, filtered, metric and native physical constructions,
and from the distinct full original95 algebra and its absent comparison.

## 2. Actual marked H3 filtration and logarithmic local residue charts

Retain the original84 homology basis (four coordinate3-tori, eighty puncture
boundaries), the admitted429 matrix K, and430 full affine matrix A84. The target
basis is the translation-pushed F0 basis from430; it is not an independently
chosen standard zero-puncture basis. The homology projector is
[[I4,0],[K,0]]. Its cohomological dual is its transpose. Consequently the
residue section in cohomology is [-K^t;I80], not the covariant graph [I;K]. Its
least denominator is3. The actual324-cell cochain representatives built from
averaged compact forms have denominator81. These are different invariants;
the first development assertion confusing them is retained in the v1 log and
corrected in v2.

Over Q(sqrt(-3)) with positive-imaginary embedding and tau=(1+sqrt(-3))/2,
put dz1=M_row0+tau M_row1 and dz2=M_row2+tau M_row3. The two compact F2
classes dz1 wedge dz2 wedge dbarz1, dz1 wedge dz2 wedge dbarz2 have rank2;
joining their conjugates gives rank4. Integrals over H_i=(-1)^i times the
coordinate3-torus are the corresponding signed3-minors. Combining those two
columns with [-K^t;I80] gives F2 rank82 in the actual84 marking; F1 has rank84,
F3 is zero. W3 has rank4 and W4 rank84; F2 intersection W3 has rank2. The
literal full84 contravariant pullback square is checked exactly. Actual324-cell
representatives of all82 columns are written, using the inherited Whitney and
averaging representatives. The Hodge interpretation of the residue section
uses the root-admitted rational MHS splitting; this calculation does not
reprove that uniqueness claim.

At each puncture blow up the actual complex surface coordinates. The two
charts are z1=u,z2=u*v and z1=s*t,z2=s. Their overlap is u=s*t,v=1/t. A direct
Jacobian calculation gives

    du/u wedge dv/v = -ds/s wedge dt/t.

This local logarithmic2-form is a Cech degree1 class: dv/v on the overlap of
the two charts of the exceptional P1 is its residue. On the second chart that
residue is -dt/t. Each iterated circle period is normalized by (2*pi*i)^2.
The retained original real residue orientation is opposite the chosen complex
orientation, so -eta_j+eta_0 has original residue e_j-e_0. The global Gysin
row on the81 exceptional classes is [1,...,1]; its kernel is primitively
spanned by those80 differences (exact Smith1 eighty times). A single isolated
residue is rejected by the nonzero sum1.

This constructs actual local logarithmic charts and global cohomological
Gysin/filtration data. It does not glue the local Cech representatives into a
global filtered logarithmic chain comparison. In particular the displayed
local2-form alone is not a global algebraic differential on U, and the Cech
shift is essential. A global comparison, multiplicative compatibility,
exceptional intersections, and original95/V/Work2 maps remain pending.

The new source adapter uses2609.19341v1, hodge_realization.tex lines409--574:
boundary cone Cone(K->B)[-1], its F bookkeeping and shifted W. The source
receiver is a curve with a unipotent variation. Its theorem is not imported
onto our surface; the charts, orientations and Gysin matrix are constructed
here. This is an implemented partial adaptation with its global gap retained.

## 3. Exact Work2 extension and a genuine competing sector

The inherited local release13 affine KKT solution remains the candidate.
Keep all324 coordinates,85period equations and original weights
w_i=1+(i mod3)/5. The new all-sector certificate covers [57/100,59/100].
Exact integer boxes and the zero-sum residue constraint yield192 candidate
sectors. Each has an exact feasible dual support with norm at most1 throughout
the interval; the inherited sector has its actual primal/KKT solution.
The remaining191 sectors have strictly positive exact secondary-energy gaps.
The output retains all affine coefficients, duals, interval inequalities and
KKT checks, so this is a global certificate on that interval, not just a local
active-set continuation. 0.59 is a certificate budget endpoint, not a wall.

The attempted extension to0.60 enumerates576 sectors and one support fails.
That failure alone would not prove a phase change. We therefore solve the
actual primal problem in the failing sector at3/5, retain all85 exact period
equalities and bound every signed coordinate by its returned radius. The
radius is approximately0.060412477694236244, strictly smaller than the old
candidate3/49 approximately0.061224489795918366. The exact rational difference
is retained. Thus the old candidate really loses by0.60. The first crossing,
its active set and a global certificate for the successor still remain to be
constructed. This norm is not the retained geometric Q8 metric or the cable
operator norm.

## 4. Nonconstant-frame twisted cup-i descent

Use the actual affine Q8 action on finite-support functions F2[P], with
pointwise multiplication, from430. Given local vertex frames g_i, transport
from frame j to i is rho(g_i g_j^-1). The explicit twisted simplicial
coboundary transports the first face from v1 to v0; the remaining faces are
already in the v0 frame. To compute cup_i, transport each participating face
value to the common initial-vertex frame before applying the exact subset
formula of Medina-Mardones2105.08025v3, Definition7/Theorem10.

Conjugating vertex values by rho(g_v^-1) reduces this formula to the ordinary
one. Therefore delta^2=0 and, for kappa=delta c,

    delta(c cup_1 c+c cup_2 kappa)=kappa cup_2 kappa.

The gauge-conjugacy proof is for every flat frame cocycle of this form, not
just constant frames. Six changed exact cases use two nonconstant7-vertex
frame systems and three seeds. Kappa cup_2 kappa is nonzero; omitting the first
face transport gives a nonzero delta^2 hostile, and a curved triangle violating
the cocycle is rejected. These are actual local coefficient/descent identities.
They do not supply the original globalP3, its k4 cocycle, the needed Sq2
nullhomotopy, or global twistedk5. Completed pi4/pi5 modules remain inputs.

## 5. Curved rank8 iterated integrals with metric control

Use the actual429 induced rank8 connection and its8 affine-Q8 lifts. For the
three changed paths x(t)=(a*t,b*t^2,0,0), the connection is
M(t)=aD0+2b*t*D1. Set V0=I and Vk(t)=integral_0^t M(s)V_(k-1)(s)ds.
The exact polynomial recursion through amplitude degree8 computes the ordered
iterated integrals. At degree2 its difference from the straight path with the
same endpoints is ab*(D1D0-D0D1)/6, nonzero. Thus endpoint data alone do not
specify transport.

Splitting at1/2 gives the exact ordered convolution Vfull_k=sum Vright_j
Vleft_(k-j). All9 coefficients and all8 gauge conjugacies are checked for each
path. If L=int_0^1 ||M(t)||dt is bounded by ||aD0||+||2bD1||/2, the simplex
estimate gives ||Vk||<=L^k/k!. The remainder beyond8 is at most
exp(L)*L^9/9!, bounded rationally by3^ceil(L)*L^9/9!. This proves a separate
operator-norm bound; distinct linear maps on an unbounded fibre still have
infinite whole-fibre supremum distance, so the general metric sewing theorem
of2609.23831 is not invoked without its missing metric hypothesis.

Source1607.03654v2 Theorem1.3 supplies the iterated-integral mechanism; the
curved polynomial matrix recurrence, subdivision and estimates are derived
on our actual connection. Curvature remains nonzero, so this is thin/path
transport, not an ordinary pi1 representation or a Floer/period/physical map.

## 6. Actual signed PBW comparison coherence

The actual integral contractions on strands22--25 are retained, with every
needed solve using the admitted unit-pivot factors. Define, for a degree0
chain map T_i, alpha_i=hT_i-T_i h and K_i=h alpha_i. In the homological Hom
complex delta(f)=d f-(-1)^|f| f d, so delta alpha_i=0 and delta K_i=alpha_i.
For each anticommuting pair T_j T_i+T_i T_j=0, put

    R_ij=K_j T_i+T_j K_i+K_i T_j+T_i K_j,  Q_ij=h R_ij.

Expanding delta R telescopes to h(T_jT_i+T_iT_j)-(T_jT_i+T_iT_j)h=0.
Consequently delta Q=R wherever the finite target contraction is available.
Whisker Q by the actual outer multiplication maps. Alternating sums along
the two adjacent-swap paths012->102->120->210 and012->021->201->210 have the
same Hom differential; their difference is a degree3 cycle and is filled by
actual h to degree4. This is a PBW-relator coherence, distinct from merely
associating the same word.

Three new degree0 inputs and six degree1 pair inputs satisfy the exact Hom
identities. Their displayed pair and braid defects happen to vanish: this is
recorded honestly, and the failed attempt to require a nonzero overlap is kept
in v1. Six wrong-unsigned-relation controls are nonzero. The universal finite
formula uses the exact chain/action/contraction identities, while the samples
check the implementation. No uniform resolution, module-linear contraction,
H4 exactness, native diagonal or arithmetic4-cell is claimed. The integral
filling mechanism of2610.02987 is adapted only with actual Z unit solves;
field-only solvability is not promoted to integrality.

## 7. Mixed CM15 deletion: analytic openness versus algebraic openness

The mixed order-minus60 complex structure on the doubled compact8-real-
dimensional carrier sends either old deleted real4-plane W to a complementary
plane: rank[W,CW]=8. Thus each old deleted real4-torus is totally real of maximal
real dimension in the complex4-fold. This does NOT say its complement fails
to be complex analytically open: any open subset of the underlying topology
inherits the complex structure.

It does imply a precise algebraic obstruction. A holomorphic function vanishing
on an open piece of a maximal totally real linear plane has every real Taylor
coefficient zero, hence every complex Taylor coefficient zero. Local defining
functions of any proper analytic subset cannot contain such a real piece.
Thus each connected old deleted torus has analytic and Zariski closure equal
to the whole compact carrier. If a nonempty Zariski open were contained in the
old complement, its proper analytic closed complement would contain those
tori, a contradiction. This is scoped to this fixed mixed complex structure.

A legitimate but different algebraic replacement deletes the3^8=6561 torsion
points of the mixed abelian4-fold. Its H3 rank is binomial(8,3)=56. The old
punctured surface has Betti polynomial1+4t+6t^2+84t^3; its square has H3 rank216.
Their Euler characteristics are respectively-6561 and+6561. This proposed
replacement cannot be homotopy equivalent to the old product. Other altered
carriers or comparison correspondences remain live. Mandatory consumers38/60
retain this guard, order-minus60, and the pending primitive mixed factor and
polarization maps.

## 8. Scoped actual-boundary globalization obstruction

The changed430 constant-generator relation motivates trying a freely orbit-
indexed source Gamma x actual373 coefficient fibre, with Gamma the declared
GL3 group generated by g=diag(2,1,1), h=I+E12, l=I+E21. A continuous equivariant
probability kernel from the original P2(Q2) to this source cannot exist. Every
generator fixes e3; a kernel defined there would produce an invariant
probability on Gamma x373. Push it along the group character v2(det):Gamma->Z.
Since g maps to1, the resulting probability would be shift invariant. Equal
masses on all singletons are impossible both when positive and when zero.

This statement uses GL3, not an unqualified projective determinant character.
It concerns kernels defined at e3, in particular continuous ones; an a.e.
measurable construction avoiding that point, a different action with
stabilizers, or an arbitrary correspondence is not ruled out.

Tensor the actual373 faithful state with uniform windows[-m,m]. For four new
window sizes the exact L1 shift defect is2/(2m+1), but mass on every fixed
finite index set tends to zero. Thus approximate equivariance does not yield
a tight normal probability on this orbit index. This is a new failed
full-generator globalization attempt, not a replay or closure of the actual
373 operator/core/rank3/PF, original fullbuilding or physicalclock interfaces.

## 9. Source376 seven-rule lowering of the actual joint machine

The compiler input is the literal430 initialized two-law finite machine, with
its request-independent transition, bounded registers and two retained input
tracks. New cases change the history and bit streams. We apply the primary
source376 seven rules, retaining an instruction label r=(q,a), an independent
history track and one temporary mark. The seven-rule AST is in recorder_v2.py.

At the start of original step n (zero based), the unique frontier is g=2+n,
all marks are zero and head h<=n. The original transition moves to h'=h+d<=n+1,
so h'<g. Rule1 writes the original symbol; rule2 marks h'. Rule3 then crosses
exactly g-h'-1 unchanged cells. Rule4 replaces the frontier with the complete
instruction label, rule5 installs the new frontier at g+1, and rule6 returns
across exactly g-h' unchanged cells. Rule7 erases the mark and restores the
new original state at h'. The local step count is therefore2(g-h')+4.
The inductive invariant proves every skipped scan cell has the required
nonfrontier, unmarked symbol. The implementation evaluates these unchanged-cell
runs exactly by their lengths; it does not claim to enumerate billions of
individual scan transitions. Each original transition, retained instruction,
macro inverse and count formula is checked. History retains enough information
to recover q,a,h from the new state, written symbol, move and last history
entry. This is faithful reversible lowering with compressed scan evaluation.

Two changed valid inputs use80573 and47647 original steps, corresponding to
6491285350 and2269946986 seven-rule transitions. They agree with independent
direct execution of the original transition function. Empty bits yield a
nested REFINE; dependent DPP conditioning yields nested REJECT. Outer PASS
certifies the lowering, so neither nested result is promoted to success.
The source and bit tracks remain unchanged outside their specified writes;
there is no host arithmetic injection after initialization.

The rule AST is a separately callable compiler body. The historical native
6-state/4-symbol validator does not admit this enormous intensional finite
alphabet automatically, and no global native Source registration is made.
Latency varies with the retained history frontier and work head. Therefore a
fixed duration for every original step is not supplied: a physical realization
needs its own source force, readout, clock rescaling and endpoint constraints.
Analytic Gamma/Beta prefix receipts are separate inputs with their own source
independence and tail semantics, not silently lowered by this rational sampler.

## 10. Conditional geometric Q8 bridge reopened by root's C49 cover

Root's new candidate is an actual unramified Q8 cover C49->B7. Conditional on
that precise smooth, compact, connected, free deck-action statement, lift a
finite cellular decomposition of the genus7 base. Every cellular chain group
is a sum of regular Q[Q8] representations. The Euler-characteristic identity
in the rational representation ring gives

    [H0]-[H1]+[H2]=(2-14)[Q[Q8]],
    H1(C49,Q) = Q^2 plus Q[Q8]^12.

Here H0,H2 are trivial because the action is connected and orientation
preserving; rational semisimplicity turns the character identity into an
isomorphism type. Thus the character is98 at identity and2 elsewhere. The
rational decomposition has trivial dimension14, three nontrivial character
spaces of dimension12, and quaternionic isotypic dimension48. The actual old
rank4 Q8 matrices have character4,-4,0 on identity, center and other elements.
Their rational Hom-space into this98-dimensional type has dimension48,
equivalently twelve quaternionic copies with4-dimensional division endomorphism
algebra. An abstract98 model and its projector ranks are checked exactly;
they are expressly not the actual full98 marked matrices.

Candelori's primary Chevalley--Weil formula, SIGMA14(2018)071, Theorem3.1,
with no ramification or orbifold terms, gives holomorphic multiplicities
7,6,6,6,12 for complex irreducibles of dimensions1,1,1,1,2. Total dimension49
and Riemann--Hurwitz96=8*12 agree. The source uses contravariant pullbacks and
Gop; allQ8 characters are invariant under inversion, so dimensions agree with
homology without conflating matrix variance.

This removes a representation-size obstruction and supplies a concrete
cross-line question, but selects no canonical oldrank4 copy, integral lattice,
period map, polarization, Jacobian morphism or original84 interface. The old
affineQ8 and new deckQ8 also require an explicit identification. Any ramification
would invalidate the free-cell argument and add the source's local terms.
