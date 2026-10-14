# Theory410 fresh geometry and marking review

This review starts from commit `e75655eaac64d1431cc09ae1f9b03b33b9396e29` and
the frozen geometry packet and marking seal. It addresses all 27 geometry
records and marking ordinals 83, 88, 89. It makes advisory mathematical
judgments; root alone may publish atlas changes. `automatic_promotions = 0`.
The old primitive NS18 and fixed integral Hodge40 constructions are necessary
inputs, not discoveries credited again here. Full original questions and
their exact reference pointers remain attached to every per-record review.

## Conic equations, source normalization, and the common place

I read the actual `cycleclass` and `15.5.2018.2` theorems in `intro.tex` of the
pinned 1812.03964v5 archive. The order of the functions and variables matters.
On the smooth ordinary sextic `F=y^6+u^6-P(t,z)`, write

    F=q H+(y^3-B)(y^3+B).

For row order `(q,H,y^3-B,y^3+B)` and variable order `(t,u,z,y)`, the
four-variable Jacobian determinant is

    -6 y^2 det(d(q,H,B)/d(t,u,z)).

Adding the third row to the fourth leaves the final entry `6y^2`; the
remaining third row is `-dB`, giving the minus sign. Thus the producer's
`-6 det` is the factor after removing `y^2`, not a different normalization.
My independent code restores `y^2` in both the period representative and
test polynomial, reduces in the complete four-variable Jacobian ideal, and
normalizes by its Hessian socle. This independently recovers rank 19 on the
28 degree-six monomials. These span the primitive `(1,1)` test space; algebraic
classes have no `(2,0)` or `(0,2)` component.

For each named target I parsed the actual final quadratic and sheet, then
rebuilt its source period from literal catalog equations and its signed
recipe. I did not accept the stored `PASS` booleans. Exact division checks
`P-u^6-B^2` is divisible by `q`; the symmetric quadratic matrix is nonsingular;
the annihilator matrix has quadratic kernel dimension one and cubic kernel
dimension four; all 28 residue differences vanish. Negating the sheet fails
the primitive-period test, giving an orientation-sensitive hostile control.
The signed recipe recovers the specified NS class. The old integral marking
identifies its original 22 coordinates.

Projection of `(q,V-B)` onto the smooth plane conic is an isomorphism. The
ideal therefore defines a geometrically integral, saturated, multiplicity-one
curve. Its degree is two, and adjunction on the K3 gives self-intersection
minus two. Equal degree and primitive class give the named class. The sextic
cover does not create an injectivity gap: pullback is rationally injective by
the trace identity, and the K3's integral second cohomology is torsion-free.

The field is the existing degree-64 base with the cubic root of three adjoined.
The cubic is irreducible there: a degree-three subfield cannot lie in a
degree-64 extension. I reconstruct the original relative cyclotomic tower and
its fixed complex place, check exact polynomial membership for each of the
four first-family roots, and identify its unique root by certified complex
balls. This is not a second independent place. The useful root has index two.
The interrupted producer inverse-v1 with the wrong handwritten tau convention
has zero result authority; inverse-v2 evaluates the actual catalog equations.
Likewise the original orbit script's omitted infinity line is superseded by
its version two. The 180-class symmetry orbit's failure is bounded by the
three stated automorphisms and 174 seeds; the successful inverse construction
is a different route. Neither result gives a 1620-equation census or family
monodromy.

## Additive Chow equality on the literal catalog

Write a catalog relation as

    a[point×A]+b[S×point]+D×F1+E×F2+cW+d sigmaW.

The two primitive transverse graph components have determinant one in their
rank-two marking. A zero cohomology class forces `c=d=0`. Künneth separates
the two axes from the divisor-product component; independence of the two
classes `F1,F2` then forces `a=b=0` and `c1(D)=c1(E)=0`. On this complex K3,
`H^1(O)=0`, so the exponential sequence injects Picard into integral second
cohomology. Both divisors are principal. Exterior product preserves rational
equivalence, so the original relation is zero in `CH^2`.

This proof is integral and unbounded in coefficients. The independently
reconstructed integer kernel of the 352-by-40 class matrix has rank 312 and
equals the two embedded copies of the 156 divisor relations. It is saturated
as a kernel of a map between free integer groups. The catalog's integral
right inverse and the transverse determinant are also checked. Opposite
sheet pairs give the concrete function `q_anti0/q_anti1`, with divisor
`anti0+anti6-anti1-anti7`; the two equations have the same quadratic and
opposite sheet, so this retains actual multiplicities.

The service checks the stated bounded integer coefficient vectors against the
same bytes whose digest it verifies. The separately owned runtime lane adds
hostile parser/dependency checks. Such a checker is valid only for the fixed
352 generators, fixed axes, points, and varieties. A translated correspondence
or Picard-twisted sheaf does not enter that catalog just because its
cohomological character agrees. No arbitrary `CH^2` equality, explicit full
basis of principal functions, multiplicative section, or correspondence
composition follows.

## Same-W Ext and the genuine local overlap

The receiver is the normalization-pushforward module on the same fourfold W,
not the nodal-curve compactified-Jacobian chart. Let `B=k[[r,k]]`, with the
characteristic-zero convention, and let `T` be the companion matrix for
`k^m=v`. After applying Hom to the inherited exact matrix Koszul resolution,
put `D=(kI-T)^t` and `e=(1,k,...,k^(m-1))`. Recursion on the rows gives
`ker D=Be`. Since the first entry of `e` is one, `P/Be` is free.

The degree-one cocycle equation says `k^m a-r b` lies in `Be`. Modulo `Be`,
the syzygies of the regular sequence `(r,k^m)` are multiples of `(r,k^m)`.
This gives the stated presentation. Eliminating its unit pivots leaves
`B^3/(m k^(m-1),-r,-k^m)`. The third coordinate splits after adding `k/m`
times the first coordinate. The map `(a,b) -> r a+m k^(m-1)b` identifies
the remaining quotient with the ideal `(r,k^(m-1))`. Consequently

    Ext^1_R(B,B) ≅ B ⊕ (r,k^(m-1)).

An independent check computes all maximal nonzero minors, obtaining precisely
that Fitting ideal for actual `m=2,3` and a new control `m=5`. Its colength is
`m-1`, hence the four m=2 and two m=3 points give total local defect eight.
Characteristic dividing m is excluded. Reflexive hull, local defect, and
global Ext dimension are different objects.

On `r!=0`, the generator is cyclic with `k=u/r`; the relations become
`v-(u/r)^m` and `s-(u/r)^(m+1)`. The displayed identities in the producer code
give an actual comparison to that graph Koszul resolution. They do not cover
the omitted locus, all global overlaps, spectral-sequence differentials,
Atiyah data, or a reduced obstruction map.

## Twisted Hermitian trace and exact norm

All maps start from the existing integral correspondence half-map, whose
division by two was a factorization by a quotient. It is not division of
rational functions. Over F729, `j(x,y)=(alpha^2 x,alpha^3 y)` maps
`y^2=x^3-x` to `y^2=x^3+x`. Coefficient conjugation of order two over F27
fixes `psi=j phi+(j phi)^(27)`, so the Weil-restriction adjoint is an actual
F3 homomorphism to `Res_F27/F3(Eprime)`.

I independently form the trace matrix and its three conjugate blocks, using
the inherited marked source Frobenius. The descent identity, rank six, and
intertwining with the cyclic twisted target Frobenius all hold. If the kernel
had a positive-dimensional reduced abelian identity component, it would have
nonzero geometric two-torsion in characteristic three. Rank six excludes this.
Thus the map is an isogeny, and its finite kernel has odd length. Possible
three-primary inseparability is allowed. The descent is to the twisted
Weil-restriction target; replacing it with the old untwisted product changes
the claim.

For the norm I independently evaluated all 5488 deck products by the lengths
of their fixed schemes, without the producer's semisimple eigenspace shortcut.
This gives mixed H1 trace minus twelve, Rosati pairing minus six, and

    (36+36+2*(-6))/4=15.

This is the scalar norm of the one elliptic trace map. It is not the degree of
the threefold isogeny. The full quaternionic matrix, exact threefold degree,
expanded half-map equations, delta7 quotient, and original NS/state comparison
remain uncomputed.

## Other geometry families

The two D30-to-C15 maps have degree two. Their pullback holomorphic characters
are the even and odd members of 1 through 14. The involution `x -> -x` makes
their cup cross terms vanish. Therefore their adjoint composite is `2I` and
the 14-dimensional isogeny has degree `2^14`. Four H1 maps on the product of
the donor with itself really exist. For the declared integral combinations,
the pushed curve form is `2(a^2+b^2)` times the old form, so their Pontryagin
surface family stays in the old paired-support span. This does not create
the exceptional CM15 cycles.

For all 189 stored CM19 residue traces I recompute the nonsquare-discriminant
and nonintegral trace-squared/determinant conditions. The only survivor is
96. The second condition rules out a root-of-unity eigenvalue ratio, since
such a ratio would make the displayed expression an algebraic integer. The
first excludes an E-valued eigenline. Together they are the stated
finite-extension obstruction. All 36 relabelings of the two harmonic CM types
fail the target type. This excludes the historical exact lambda=1/2 donor;
it does not exclude every rational lambda reducing to 96 or other families.

The C11 Kummer cover has exact order four because `x-s` has valuation one
along the generic diagonal. On the indicated open its derivative is a unit.
Frobenius inverts the mu4 orientation. A quartic character evaluated only on
F243 scalars after extension to F59049 is identically one; this cannot select
the global class. Direct fresh counts recover 364 and 124 for C11 and its
quadratic twist. Their inversion quotients can agree while their F3
Jacobians differ. The 55-term proper Gysin and integral Bockstein realization
remains missing.

The new degree-six unramified extension control checks the A5 and C11
operators as F3-linear additive maps, not Fq-linear maps. Positive exterior
degrees on A5 are nilpotent; degree zero is `1-sigma` with kernel and cokernel
of F3-dimension one, even when the extension degree is divisible by three.
The finite-field trace remains a nonzero linear map in that case. C11's
F and V are nilpotent modulo three; completeness gives additive Neumann
inverses. The specified linear Nygaard parametrization gives
`3^(r-1)V-1`. No total filtered crystalline or singular-Witt construction is
implied.

For the actual octic ideal `(q,z^8)`, the normal blowup has an A7 chart.
The resolved exceptional chain has weights 8 through 1 and square minus
eight. Independently rebuilding the chain intersection matrix also verifies
the general exponent formula and reduced-support square minus one. These are
local transverse data, not the global 24 marked columns.

For the local moment carrier, the Koszul differential is wedge multiplication
by `(q-1)e1`. Its homotopy after inversion proves generic acyclicity. There
are 32 torsion cohomology summands, and the UCT shift gives 64 special-fiber
generators. I check the equality degree by degree, not just its total.
The missing 32 are Tor terms. Ambient Floer hypotheses, physical insertions,
and the quilt/Cech comparison remain separate.

For the fixed nodal theta chart I check the translation equation and
involution. `div(x)=2q-2O` supplies the required order-two line identification.
The two restrictions of `O(1) tensor pi*O(O)` match after translation and the
chosen scalar gives descent through this fixed pinch. `O(1)` alone fails.
This does not address cusp jets or the whole family/stack. Finally, proper
complete-intersection linkage preserves the old cubic scroll span by the
cycle identity `[S]+[residual]=de h^2`, including multiplicities. Induction
applies to every finite proper CI chain, but not arbitrary selected
components or excess constructions.

## New elliptic bridge and the current residual

The late append-only bridge is a real change in the producer. Its twelve
literal conics have `q=u^2+Q` and sheet `B`, with `B^2-Q^3=P`. Thus
`X=Q/v^2`, `Y=B/v^3` are rational functions on the original curve
`v^6=P(x)` satisfying `Y^2=X^3+1`. I independently check these identities,
all five finite branch values, the differential identity, and the nonzero
minor for indices 24, 27, 48, 51.

The five finite ramification points each give an X pole of order two. At the
unique infinity, `ord(x)=-6`, `ord(v)=-5`, and the quadratic numerator gives
another pole of order two. No other poles occur. Since X has degree two on
the elliptic curve, the extended morphism has degree six. The differential is

    (B Q'-(2/3)Q B') dx/v^5.

The quartic term cancels. Four such numerators are independent in the cubic
polynomials, giving a surjection of Jacobians onto Eomega^4 and rational H1
rank eight. Independence does not prove a primitive integral image or a
connected whole kernel.

The old compiler equation is explicitly `Yomega^2=Xomega^3-1`, in Theory409
geometry section one. The concrete conversion is

    Xomega=-X, Yomega=iY, dXomega/Yomega=i dX/Y.

I check that equation identity as well; i already lies in the common field.
Thus the equation-model isomorphism is supplied. What remains is normalized
periods and the original Betti/P identification, not the existence of some
conversion between the two j-zero equations. Pairing one of these maps with
the separately reviewed even-sector degree-eight Eplus map gives explicit
fixed-fiber equations and rational H1 rank four toward the compiler product.
The breadth reviewer independently reconstructs the primary P, its type
(2,12), and the Eplus differential. I consume that check as a crosslane
operand, not as a second independent proof of its whole lane.

Every mixed per-record residual below is updated accordingly. The earlier
sealed phrase about all Eomega equations being unavailable is retained as
historical text and superseded for these twelve maps. Specific P-marked
components, integral image indices, polarization, original 20/134 marks,
higher cups, puncture avoidance, and family transport remain. No compound
parent is closed by any local result in this review.

## Verification limits and retained failures

The initial reviewer conic script hit a Sage quotient-to-rational coercion
error before checking a target. Its second run checked both targets, then an
unnecessary exact-QQbar compositum operation was stopped. The final run uses
exact root polynomial membership and certified balls. These implementation
attempts are retained with zero theorem credit. The fresh outputs are
computational evidence combined with the arguments above, not formal Lean
proofs. Runtime admission, native composition, and root atlas adjudication
remain distinct boundaries.
