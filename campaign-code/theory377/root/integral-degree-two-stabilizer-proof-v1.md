# Integral degree-two stabilizers and their minimum choice laws

This is a root-authored candidate following the frozen question, actual506-record
queries and primary reading. Independent reconstruction and exact cellular
controls are required before admission. No native executor is installed.

Let n>=3, N>=1, and X be the three-skeleton of the product N-grid on
T^n=R^n/Z^n (for n=3 it is the full torus). Its actual translation group is
G=(N^-1 Z^n)/Z^n. Give cells their increasing-axis orientations. Fix an
integral alternating matrix A, with entries A_ij (i<j) the compact two-periods.
The sample space consists of integer cellular two-cocycles on X with exactly
these periods at every atom. Degree-two cohomology and cocycles are unchanged
by adding cells of dimension>=4. Probabilities below are on this countable
set, not von Neumann algebra states.

For H<=G write L_H=Z^n+H, where H is lifted in N^-1 Z^n. The following are
equivalent:

1. There is an H-invariant integer cellular cocycle with period matrix A.
2. The rational bilinear extension of A takes integer values on L_H x L_H.
3. For integral representatives h,k of elements of H in (Z/N)^n,
   A h is componentwise divisible by N, and h^T A k is divisible by N^2.
   It suffices to check a generating list for H and all its generator pairs.

For 1<=>2, H acts freely on oriented open cells. Cochains constant on its cell
orbits are exactly integral cochains on X/H, with the actual quotient
coboundary. The full quotient torus is R^n/L_H. Its integral cohomology is
naturally the exterior dual lattice, so the degree-two pullback image is
Lambda^2 L_H^* inside Lambda^2 (Z^n)^*. An integral quotient class has an
integral cellular representative; pull it back to the original grid. This
proves sufficiency without averaging or changing the original cells. The
source inputs are Milne I.2 Theorem2.3 and Hatcher Theorem3.15/Example3.16.
The equivalence 2<=>3 follows by pairing the generators e_i and h/N of L_H.
Changing a representative by N times an integer vector leaves the condition
unchanged once the first divisibility requirement holds.

This is a complete subgroup feasibility test, not just a mod-p radical test.
For example N=3,A_12=3 with other periods0 and H=<e1,e2> fails: A mod3 is0
but A(e1/3,e2/3)=1/3. The cyclic subgroup <e1>, however, is feasible.

## Largest stabilizer

Write the integral alternating normal form as

    U^T A U = diag(d1 J,...,ds J,0_r),
    J=[[0,1],[-1,0]], 0<d1|...|ds, 2s+r=n, U in GL_n(Z).

Then the largest possible stabilizer order is

    M(A,N)=N^r product_i gcd(N^2,di).

For n=4 one may append zero elementary divisors and use
M=gcd(N^2,d1) gcd(N^2,d2), with gcd(N^2,0)=N^2. For a nonzero four-dimensional
form, d1 is the gcd of its six entries; in rank4 d2=abs(Pfaffian(A))/d1.
In rank2 d2=0. The zero form has d1=d2=0. Thus the formula can be computed
from all six literal periods, without constructing a physical grid map U.

For completeness the normal form is obtained by integral simultaneous
row/column operations. Move a nonzero entry to positions1,2. Euclidean
operations decrease its positive absolute value until it divides the first
two rows and columns. If it fails to divide a remaining entry, adding the
corresponding outside basis vector to the first vector exposes that entry in
the first row and forces a further Euclidean decrease. This terminates with
an entry d dividing all entries. Replace each outside e_j by

    e_j + (A_2j/d)e1 - (A_1j/d)e2.

These unimodular changes kill its pairing with e1,e2. The residual alternating
matrix still has entries divisible by d. Induction gives the asserted ordered
blocks, including any zero block. This also proves the rank4 Pfaffian formula
since Pfaffian changes by det(U)=+/-1.

Here is a bound allowing arbitrary subgroups, including diagonal subgroups
which do not respect the blocks. Let

    K={h in (Z/N)^n : A h=0 modulo N}.

There is a well-defined alternating pairing on K with values in Q/Z,

    b(h,k)=h^T A k/N^2 modulo Z.

Every feasible H is an isotropic subgroup of K, and conversely. Let R be the
radical of b. The induced pairing on Q=K/R is nondegenerate. Its map to the
character dual Hom(Q,Q/Z) is injective and hence bijective, since a finite
abelian group and its character dual have equal order. For any subgroup J of
Q, |J^perp|=|Q|/|J|: restriction of characters onto J is surjective. One can
verify the latter directly by extending a character across one cyclic
extension at a time, solving m*x=a in Q/Z, which is always possible.
If J is isotropic then J<=J^perp, so |J|^2<=|Q|. Apply this to the image of
H+R. Consequently

    |H| <= |R| sqrt(|Q|) = sqrt(|K| |R|).

The integral normal-form change induces an automorphism of (Z/N)^n and of
this pairing; no assertion about a cellular U-map is needed. In a dJ block
put g=gcd(N,d), delta=gcd(g,d/g). K consists of h=(N/g)a with
a in (Z/g)^2, and its pairing is (d/g) a^T J c/g modulo Z. Thus this block
contributes g^2 to |K| and delta^2 to |R|. A zero coordinate contributes N to
both. Prime by prime, g*delta=gcd(N^2,d). This proves |H|<=M.

The bound is attained constructively on the lattice. In each dJ block choose
cyclic coordinate subgroups of orders g and delta. Their representatives are
(N/g)e1 and (N/delta)e2. Since g*delta divides d, the resulting lattice pairings
are integral. Take every zero-coordinate subgroup of order N. Their product
has order M; carry it back by U modulo N. The subgroup criterion supplies an
actual integer cellular cocycle invariant under it. Its full stabilizer can
have no larger order, hence is exactly this subgroup. The zero form is also
attained by the zero cochain. This handles composite N, repeated valuations,
rank degeneracy and N=1.

The proof furthermore classifies every maximizing stabilizer: it is exactly
a feasible H containing R whose image in K/R is a Lagrangian subgroup
(J=J^perp). Indeed equality in the preceding cardinality bound forces both
properties, and conversely these properties give |H|=M. This classifies
stabilizer subgroups, not all cochains realizing one subgroup.

## Entropy and equality

Every G-invariant law decomposes into uniform finite orbits with masses w_O.
The nonnegative countable entropy identity is

    H(law)=H(w)+sum_O w_O log|O|.

Every orbit has |O|=N^n/|Stab|>=N^n/M. The sharp minimum is therefore

    log(N^(2s) / product_i gcd(N^2,di)).

Equality holds exactly for the uniform law on one orbit with a maximizing
stabilizer as above. Existence on the original cells was proved through
integral quotient cochains. No averaging over rational coefficients enters.
The four-dimensional primitive decomposable and symplectic examples from376
are necessary inputs/special cases: at N=3 they give log9 and log81. The new
nonprimitive profile 3e12+9e34 gives log3, although its mod3 form vanishes.
The profile 3e12 alone also gives log3; 9e12 gives zero.

An explicit native witness for 3e12+9e34 at N=3 is

    a((1,2),v)=1 if v2=0, otherwise0;
    a((3,4),v)=1 for every v;
    a(other pairs,v)=0.

Its six periods are (3,0,0,0,0,9); every three-cell coboundary vanishes.
Its stabilizer is all translations except the second coordinate, of order27.
Thus its orbit has three elements. The accompanying exact controls will
check all486 coefficients, all324 coboundaries, all6 periods and all81
translations, as well as independent Smith feasibility across subgroups.

## Receiver boundaries and next operations

Integral coefficients and fixed periods are atomwise conditions. Real or
rational averaging changes the problem. Nonzero degree-three puncture charges
are not degree-two cocycle data. A symmetric metric, CP channel, full-history
inverse, native HSI/EML operation, Work2 minimax radius or RDIC constant is not
supplied by this entropy formula. A source with an actual polarized complex
torus has an additional line-bundle descent interpretation, addressed in a
separate proof with its Riemann-form and actual-map guards. These results do
not construct a CM19 exceptional mixed Chow cycle.

The remaining productive tasks concern actual original operation adapters,
transport of minimizing laws under singular/nonlinear maps, variable classes
and full retained histories. The precise full integral six-period subgroup
and minimum-law question is answered by this proof if the independent checks
succeed; broader parent questions retain all other clauses.
