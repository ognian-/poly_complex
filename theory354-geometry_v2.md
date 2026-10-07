# Theory354 — actual filtered cycles, periods and scheme lengths on fixed Q

The new local construction joins actual algebraic cycles, normalized integral
periods and the Hodge filtration on the named Segre quadric. It also produces
the nonreduced ramification fibers as finite algebras with their actual
multiplication operators. The filtered cycle-class square uses the inherited
global U/W primitives and the newly constructed scheme lengths. Repeating
the Theory352 graded matrices would not supply these producers.

Baseline is `9ef0e2609e53f266b7eb6433288313f7a7193581`. The fresh blind halo
was frozen before conditioned intake as `theory354-blind-halo.json`, SHA256
`536d997013d5d5f5adc0e76b754a6ecfc1761e6a06179fe0dcc96edb910f1148`.
The implementation is [theory354_geometry_v2.py](apoly/theory354_geometry_v2.py),
independent finite checks are
[test_theory354_geometry_v2.py](tests/test_theory354_geometry_v2.py), and full
construction receipts and source/code/proof pins are retained in
[theory354-geometry_v2-evidence.json](theory354-geometry_v2-evidence.json).
This is an advisory receiver-local packet. Root alone adjudicates its
authority; `automatic_promotions=0`. No Lean/kernel claim is made.

## Named schemes and actual holomorphic graphs

Work over Q embedded in C, with

    Q={x0*x1+x2^2-x3^2=0},
    S([a:b],[c:d])=[2ac:2bd:ad-bc:ad+bc].

The rank-one inverse matrix is
`[[x0,x2+x3],[x3-x2,x1]]`. Each nonzero matrix-entry chart recovers a
nonzero column and row, so their separate projective rescalings glue the
inverse. Retain the Theory352 actual positive sphere K, its constant caps
and the ordered shuffle representative Omega=S_*(K x K). The algebraic
cycles and their analytic fundamental cycles are

    L1={d=0}, [a:b] -> [2a:0:-b:b], ideal (x1,x2+x3),
    L2={b=0}, [c:d] -> [2c:0:d:d], ideal (x1,x2-x3),
    P={b=d=0}=[1:0:0:0], ideal (x1,x2,x3),
    [L1]=S_*(K x [1:0]), [L2]=S_*([1:0] x K), [Q]=Omega.

All these schemes are defined over Q. Orient their complex points positively,
with first factor before second. Signed integral linear combinations are
cycles; effectivity is asserted only for nonnegative coefficients.
The native output retains each full singular representative as a finite
ordered-shuffle descriptor containing the complete affine factor maps of K
and the literal point, with all coefficients and constant caps. The pinned
`whole.expand_terms` deterministically expands these descriptors; their
nonlinear maps are evaluated as `[(1-u)^e:u^e exp(2*pi*i*phase)]` followed
by S. Their previously proved sphere fundamental-class authority is an
explicit input to this period comparison.

For positive integers m,n the actual map is

    f_(m,n)=S o (p_m x p_n) o S^-1,
    p_k([a:b])=[a^k:b^k].

In the product of source and target factors, with target pairs [A:B],[C:D],
its graph has the literal bihomogeneous equations

    A*b^m-B*a^m=0, C*d^n-D*c^n=0.

The code retains these as sparse polynomials in the eight named coordinates,
the source and target Segre tuples, and all four inverse-Segre charts. The
projective ideal is understood after saturation by the four irrelevant
ideals `(a,b),(c,d),(A,B),(C,D)`. Since neither pair of powers vanishes
together, each target pair is uniquely proportional to its specified powers.
Thus these equations are the actual graph, with no spurious component.

On the chart a=c=A=C=1 set z=b/a,w=d/c,Z=B/A,W=D/C. The graph is
`Z-z^m=W-w^n=0`; its affine ring map is `Z->z^m,W->w^n`. Monic division
in the two independent variables gives the free basis

    Q[z,w] = direct_sum_(0<=i<m,0<=j<n) Q[Z,W] z^i w^j.

Existence follows by division. Independence follows by collecting monomials
according to their two exponents modulo m,n. The same proof in reciprocal
charts covers target zero and infinity. The map is therefore finite flat of
degree mn. It is proper and holomorphic, and the actual maps compose strictly
as `f_(p,q) after f_(m,n)=f_(pm,qn)`. Unequal powers do not assert an ambient
endomorphism of P3.

## Scheme fibers and generic divisor multiplicities

The actual preimage scheme of the Q-rational P lies in the a=c=1 chart and is

    A_(m,n)=Q[z,w]/(z^m,w^n).

Division gives the basis z^i w^j, `0<=i<m,0<=j<n`. Every nonconstant basis
monomial belongs to the nilpotent ideal (z,w); the quotient by that ideal is
Q. Thus A is local Artin, with one geometric support point, residue field Q,
and length mn. For m>1 or n>1 it is nonreduced. For m=n=1 it is Q.

The producer orders the basis first by i then j and emits sparse multiplication
matrices. Multiplication by z sends (i,j) to (i+1,j) when i+1<m and to zero
otherwise; multiplication by w analogously increases j. Columns are input
basis vectors. They commute and satisfy

    Mz^m=Mw^n=0, Mz^(m-1)!=0, Mw^(n-1)!=0.

The assertions include m=1 or n=1, where exponent zero is the identity.
Independent checks reconstruct polynomial reduction and dense operators,
rather than using the producer's sparse multiplication routine.

The preimage of the target affine point (1,1) instead has algebra

    Q[z,w]/(z^m-1,w^n-1).

Its basis has the same length, but the multiplication operators wrap each
index around and satisfy `Mz^m=Mw^n=I`. Its Jacobian
`mn z^(m-1) w^(n-1)` is a unit: z,w are units and mn is nonzero in
characteristic zero. It is finite etale over Q, and after base change to C
has mn distinct reduced points. It need not split into Q-rational points.
The code retains both schemes; replacing the zero fiber by its reduced
support would lose its length and the flat-pullback cycle.

The divisor pullbacks follow from actual graph/fiber polynomials. The target
L1 equation D=0 becomes d^n=0. At the generic point of source L1 the quotient
is `Q(z)[w]/(w^n)`, with basis 1,w,...,w^(n-1) and length n. The target L2
equation B=0 similarly becomes b^m=0, giving `Q(w)[z]/(z^m)` of length m.
The emitted generic nilpotent multiplication matrices retain these lengths.
Consequently

    f_flat^*L1=n L1, f_flat^*L2=m L2, f_flat^*P=mn P,
    f_flat^*Q=Q.

On the other hand the actual restrictions to L1,L2 have function-field
degrees m,n, respectively. The whole map has degree mn and fixes P as a
Q-rational point. Proper cycle pushforward therefore gives

    f_*Q=mn Q, f_*L1=m L1, f_*L2=n L2, f_*P=P.

This is where the opposite variance and ramification multiplicity enter;
coincident diagonal numbers in a different basis do not erase them.

## Full cycle ring on this carrier, with its coefficient scope

This paragraph concerns CH*(P1_Q x P1_Q) transported by S. It is not inferred
from the complex CW structure. Apply the projective bundle formula first to
P1_Q and then to the trivial projective rank-two bundle over it. If H1,H2
are the pullbacks of O(1) from the first and second factor, respectively,
the two trivial bundles have vanishing positive Chern classes, giving

    CH*(Q)=Z[H1,H2]/(H1^2,H2^2), H1=L2, H2=L1, H1 H2=P.

Explicitly the projective bundle decomposition gives one Z basis element
in codimension zero, the two fiber divisors in codimension one and their
intersection in codimension two; no other positive codimension remains.
The intersection of the two displayed divisors has local algebra
`Q[z,w]/(z,w)=Q`, so its multiplicity is one. Two fibers of one factor are
rationally equivalent by the actual functions b/a or d/c on that P1;
distinct fibers are disjoint, so each self-intersection is zero. These
functions and ideals independently identify the multiplication in the
projective bundle presentation. This supplies the needed algebraic Chow
argument, including CH0 over Q; the native ingress still constructs only
the named integral combinations, not arbitrary presented input schemes.

The pre-existing Theory328 split quadric fourfold and Fermat cubic fourfold
cycles remain in the repository. This is a new filtered local component on
the fixed surface Q, with no claim to the first algebraic cycle construction.

## Normalized integral periods and Hodge filtration

Use the inherited actual global positive form on each factor:

    d^c=i/(4*pi)*(barpartial-partial),
    eta=dd^c log(1+|z|^2)=dx wedge dy/(pi*(1+|z|^2)^2),
    eta1=pr1^*eta, eta2=pr2^*eta, vol=eta1 wedge eta2.

The reciprocal-chart formula glues smoothly. Polar integration gives

    integral_P1 eta=integral_0^infinity (1+t)^(-2) dt=1,
    integral_P1 p_k^*eta=integral_0^infinity k^2*t^(k-1)/(1+t^k)^2 dt=k.

Antiderivatives are `-1/(1+t)` and `-k/(1+t^k)`. On the retained K, put
R=u/(1-u); the actual positive pullback is
`2 R R'/(1+R^2)^2 du wedge dtheta`. Integration is one, and the constant
caps contribute zero. Fubini on the ordered shuffle representative Omega
gives `integral_Omega vol=1`. Constant restriction to the other ruling gives
the zero periods. The complete matched-degree pairing is

    basis of cohomology: 1; x=[eta1],y=[eta2]; xy=[vol],
    basis of homology:   P; L1,L2; Omega,
    period matrix:      diag(1,1,1,1).

The inherited actual product CW has cells in dimensions 0,2,2,4 and zero
differentials, proving integral torsion-free groups of ranks 1,2,1. The
period matrix therefore identifies their full integral lattice with the
integer normalized coordinates. An integral class cannot have a nonintegral
period on either displayed integral ruling.

The representatives have complex types (0,0), (1,1), (1,1), (2,2).
They span the full complex cohomology by these periods. Hodge decomposition
then gives H0 of type (0,0), H2 of type (1,1), and H4 of type (2,2), with
no other groups. The filtration F^p on H_dR(Q_C) retains the basis elements
whose type (r,r) has r>=p. Thus F1 retains x,y,xy; F2 retains xy; F3 is
zero. Saying that the integral groups have these types means the associated
pure Hodge structure after complexification; F is not an extra integral
subgroup-valued functor.

The analytic forms eta are smooth representatives of algebraic de Rham
classes after base change to C. In the untwisted positive Betti convention,
their normalized periods are one. The algebraic codimension-p cycle class
uses the corresponding `(2*pi*i)^p` comparison factor; the normalized
analytic class divides this factor explicitly. Multiplying by this nonzero
complex scalar does not alter the Hodge filtration. No assertion identifies
eta itself with a rational algebraic differential over Q.

## Actual cycle-class square and coefficient obstruction

Poincare duality, determined by the intersection and period pairing, gives

    cl(u Q+c L1+d L2+e P)=u+d x+c y+e xy,
    PD(c L1+d L2)=d x+c y.

For example eta1 evaluates to one on L1, while the cycle class of L1 is y:
its intersection with L2 is one. This exchanges the divisor cycle and form
bases instead of silently identifying them.

Every rational H2 class on this fixed carrier is of type (1,1). Given
`alpha x+beta y`, put `D=lcm(den(alpha),den(beta))`. The producer first emits
the actual integral cycle

    C_D=(D beta)L1+(D alpha)L2,
    cl(C_D)=D alpha x+D beta y.

Only in `CH^1(Q) tensor Q` does it form C_D/D and compare with the original
class in H2(Q,Q). This produces signed algebraic cycles when needed; it
does not assert effectivity for arbitrary coordinates. The original class
has an integral cycle in this basis exactly when alpha,beta are integers.
If either is nonintegral, its corresponding ruling period obstructs any
integral realization, independent of the proposed constructor. The native
integral port requires literal integer coefficients and rejects rational
strings, floats, booleans and rational objects. The rational port names its
division receiver explicitly and rejects division in CH over Z.

For C=u Q+c L1+d L2+e P, the literal normalized pullback representative is

    f^*cl(C)=u+d p_m^*eta1+c p_n^*eta2+e f^*vol.

The new fiber schemes give
`cl(f_flat^*C)=u+md eta1+nc eta2+mn e vol`. From the pinned Theory353
actual global primitives

    d_dR U_k=p_k^*eta-k eta,
    d_dR W_(m,n)=f^*vol-mn vol,

the difference is the actual smooth differential

    f^*cl(C)-cl(f_flat^*C)
      =d_dR( d U_m(first)+c U_n(second)+e W_(m,n) ).

The producer retains these weighted one- and three-form primitives and
their exact rational local derivatives, with pi and pi^2 normalization kept
separate by degree. Each class lies in the indicated filtration; the
primitives supply smooth exactness, not integral singular-chain fillings.
The strict identity
`U_(pm)=p_m^*U_p+p U_m` comes from the actual global potential identity.
For W, the composition residual is `d_dR T_(g,f)` with the actual T from
Theory353. Thus the class square is compatible with strict actual map
composition, retaining its form correction before taking periods.

## PD, Gysin, period and projection naturalities

In cohomology basis 1,x,y,xy the operators are

    f^* = diag(1,m,n,mn),
    f_! = diag(mn,n,m,1).

The second is the integral oriented-manifold Gysin defined by PD and the
actual proper cycle/homology pushforward. In cycle basis Q,L1,L2,P the
operators are instead

    f_*      = diag(mn,m,n,1),
    f_flat^* = diag(1,n,m,mn).

The graph restrictions and scheme lengths prove every entry. PD exchanges
the middle coordinates, so

    cl(f_*C)=f_!cl(C), cl(f_flat^*C)=f^*cl(C).

All these squares preserve each Hodge-filtration projector on the complex
receiver. In the ordered graded homology basis P,L1,L2,Omega, the actual
pushforward is diag(1,m,n,mn); integrating f^*eta on the actual factors and
f^*vol on their product gives
`<f^*omega,C>=<omega,f_#C>` in every degree. No arbitrary cochain producer
is needed or emitted.

The cup ring and actual divisor intersections give the projection formula
`f_!(f^*a cup b)=a cup f_!b`. To see all cases, bilinearity reduces to
1,x,y,xy. The unit cases use the displayed matrices, the self-products
vanish, and the mixed product has unit period; for example
`f_!(m x cup y)=m xy=x cup(m y)`. In H2 write J=[[0,1],[1,0]],
P=diag(m,n) on homology and R=diag(n,m) on divisor cycles. Then
`P^T J=J R` and `R^T J R=mn J`. Finally both cohomological push-pull
composites multiply by mn, and the analogous cycle composites do so in
this complete named basis. The producer does not claim a globally smooth
pointwise pushforward form across the branch locus.

## Native boundary, validation and successor

The callable sort is `Theory354FixedQuadricFilteredCyclePeriodInput`, with
construction sort `Theory354FixedQuadricFilteredCyclePeriodConstruction`.
Three reviewed modes are `integral-filtered-comparison`,
`rational-cycle-construction`, and `actual-scheme-fibers`. The planned
interface name is `fixed-quadric-filtered-cycle-period`. Fixtures,
`receive_packet` and CLI `--fixture`/`--packet` are executable. Supplied
powers are exact integers 1..8, so a supplied fiber has length at most 64;
supplied coefficient numerator/denominator integers have at most 64 bits.
All domain, orientation, variance, filtration, realization and coefficient
guards are frozen in the fixture. Unknown fields are rejected.

Derived powers remain exact and uncapped. Composed graphs and transport
matrices are produced even when a derived scheme dimension exceeds 64.
The native derived basis/operators are then explicitly unallocated, with
their exact dimension and reopening condition retained before allocation.
For f=g=(8,8), the composed map is (64,64) of degree 4096, with that local
scheme allocation debt. This resource boundary is not a mathematical
obstruction or a recapping of actual composition.

The focused checks independently reconstruct actual graph evaluations,
embedded cycles, polynomial quotient operators, nilpotence/etaleness,
generic ruling lengths, the normalized cup/PD/period square, filtered
operator naturalities, weighted U/W derivatives and coefficient hostiles.
They include unequal powers, signed cycles, rational nonintegral periods,
identity powers and before-allocation rejection. These checks supply new
producer validation; old chain/form inputs are reused because they enter
the new proof, without replaying previous campaign grids.

The ramified normalized metric remains semipositive and degenerates where
the power derivative vanishes; no global Kahler isometry or Ricci adapter
follows. General ruling triple five-fillers, general ambient seven-fillers,
generic geometric/integral-cochain/Floer producers and the standing global
filtered Hodge benchmark remain open. All 15 standing benchmark gates stay
open unless root identifies a matching native producer; this fixed split
quadric component supplies no global closure. Original Work2 C4=0 remains
untouched. Root runs and records the recurrent lanes at campaign scope.

The strongest geometric successor is a filtered relative cycle/period
producer on a named nonconstant family, with actual specialization,
monodromy, coefficient and ramified saturation guards. The fixed Q square
does not manufacture that missing producer. Its exact schemes, primitives,
period lattice, alternate algebraic/topological arguments and bounds are
retained as inputs to such future work.

## Independently detected identity-fiber correction

This current version preserves the frozen original advisory proof/code/evidence
as historical inputs. Review found that the unit fiber at m=n=1 is Q itself:
it is both local and reduced. Unit fibers of degree greater than one here are
nonlocal. The corrected receiver changes that metadata predicate and adds an
identity-fiber regression; all scheme operators and cycle/period constructions
are retained. The original draft is not an activated authority. The correction
and actual fresh validation are bound in theory354-geometry-correction.json.
