# Independent skeptical geometry review, Theory377

This is an advisory review. Root alone admits mathematical records. No atlas,
grammar, commitment, mirror or native implementation was changed here;
automatic_promotions = 0. The four scoped candidates are supportable with the
qualifications below. No blocking mathematical defect was found.

## Complete cubic plane exclusion

I independently authored `independent_cubic_v1.py` before inspecting any of the
author's substitution scripts. It parses the literal Theory329 integral cubic
from its frozen source, constructs every identity-minor chart from its exponent
dictionary, and extracts all ten coefficients in nine unrestricted parameters.
The complete twenty-chart calculation used Sage10.9's Singular slimgb backend
with four processes and took53.2 seconds. It reproduces unit ideals013,124,345
and seventeen rank-nine affine-linear point ideals. Every original chart
coefficient vanishes at the recovered point. The twenty Plucker minors of
all seventeen matrices give the same normalized point:

    (1,0,4,3,3,6,6,2,5,6,1,0,4,3,4,2,1,6,3,0).

Since these charts cover Gr(3,6), the whole scheme fibre is Spec F7. This is
scheme-theoretic reducedness and geometric completeness, not a rational-point
count. Independently reconstructed chart012 has the point
(1,0,4,4,1,1,0,4,3). Its ten integral equations have values
(-56,-126,-154,-42,-84,-308,-98,-84,-168,0). In coefficient order
(t0^3,t0^2t1,t0t1^2,t1^3,t0^2t2,t0t1t2,t1^2t2,t0t2^2,t1t2^2,t2^3),
the Jacobian has rank9 and its augmentation by -f/7 has rank10 overF7.
The supplied left vector (0,1,2,6,3,1,0,3,4,4) annihilates the Jacobian
and pairs with the right side to2. Thus no Z/49 section exists.

The global implication is valid. The plane parameter scheme is a projective
zero locus over R=Z_(7). Stacks02OH applies because R is Noetherian and its
closed fibre is finite; an open neighbourhood of the closed point in this
local base is all of Spec R. Its coordinate algebra B is finite. The finite
cokernel of R->B is zero modulo7, so Nakayama makes this map surjective.
Writing B=R/I, generic nonemptiness forces I=0, since every nonzero DVR ideal
becomes the unit ideal in Q. B=R would produce a Z/49 section, a contradiction.
The entire generic scheme is empty and stays empty over every characteristic-
zero field extension. Ramified and residue-extension families are covered.

The two guards are essential: R[t]/(t^2-7) is proper finite with a nonreduced
special point and a ramified generic branch despite no Z/49 section; and
Spec R[1/7] disjoint union Spec F7 shows that omitting properness invalidates
the conclusion even with a reduced singleton fibre. A chart alone also would
not control points escaping that chart.

Authority remains an independently repeated exact computation combined with
an explicit geometric proof and the imported finiteness theorem. Both runs
use the same Sage/Singular backend, so this is independent input/code, not an
independent CAS or a kernel-checked proof. No separate Buchberger/lift trace,
QQ Bezout multipliers, or terminal depth for each old Hensel branch is claimed.
No nonplane surface, marked cycle residual, or target Hodge membership follows.
Old finite surviving branches stay valid historical evidence; they cease to
be open routes to characteristic-zero planes once root admits this theorem.

## CM15 common sufficient level

The new local-group argument closes the prior good-prime gap. Independent
arithmetic gives disc(Q(zeta15))=1265625 and Norm(detH)=1638400. With the pinned
actual chart/switch denominators, the exceptional rational primes are exactly
2,3,5,31. The conductor-zero lattice-line and honest source unitary splitting
remain explicit Weil-theoretic imports, for the actual rank3/rank2 receiver.
The comparison takes place inside the same Schrödinger operator circle
extension; unique normalization fixing a nonzero vector gives a homomorphism,
so its ratio with the source homomorphism is a smooth character.

At a good inert factor, independently multiplying the stated unitary root
matrices gives

    [diag(c,1,c^-1),u(a,b)]
      =u((c-1)a,(c^2-1)b+(c-1)bar(a)a).

For c different from plus/minus1 this is a bijection on U, including its
center, and the Hermitian constraint is preserved. Such c exists for every
good residue size q>=7. The finite simply connected twisted-A2 generation
statement was checked in Steinberg Theorem33, Lemmas63–64 and their corollary.
Thus U and its opposite lie in the commutator group and generate the full
SU3, including the center. Split SL3 is elementary perfect. The adjoint
trace pairing is nondegenerate in characteristic not3, and commuting with
the two extreme root groups and one noncentral root element forces a matrix
to be scalar. Trace-zero scalars vanish. Hence congruence-quotient
coinvariants vanish. A smooth character kills some congruence level; descent
through these zero coinvariants then through the perfect residue group kills
it on the whole good compact group. This is a uniform proof, not induction
from the finite pilots.

The prior Theory376 commutator inclusion is an explicitly imported necessary
proved input at the four bad primes. Its depths23,10,15,10 combine with the
new good-prime conclusion to give

    M=2^23*3^10*5^15*31^10
     =12389947063789905471744000000000000000.

This is a sufficient common level for the two actual finite inputs. It
computes neither minimal conductors nor individual local scalar values and
produces no H1 maps, nonzero ordered four-form period or exceptional CH2 cycle.
The full U3 variant is rejected by its determinant character, and the q=3
root-torus argument is inapplicable; that prime belongs to the prior bad-prime
argument. The entire assertion remains relative to the stated source splitting,
line-preservation, original switches and earlier local commutator theorem.

## Actual CM19 family and finite-cover obstruction

Riemann–Hurwitz on the normalized four-branch cover y^19=x(x-1)(x-lambda)^5
has four totally ramified branch points, so genus18. The differential order
calculation correctly uses eigencharacter k=-j. Independent enumeration
reproduces5526 ordered residue quadruples,1842 passing the necessary E-line
multiplicity test and89 unordered multisets. This sieve is only necessary.
At lambda=1/2, tau(t,y)=(-t,-y) has two fixed points, quotient genus9, and
invariant functions u=t^2,v=y/t give v^19=u^-7(u-1/4). Independent differential
parity gives quotient type{1,2,4,5,7,8,10,13,16} and Prym type
{1,2,3,4,5,6,8,9,12}. Neither equals the fixed target type under any of the
18 field automorphisms. This rejects the particular E-compatible splitting;
it does not prove an exclusion of arbitrary nondeck correspondences.

For j=3 the differential dx/y^3 is holomorphic and gives the stated Euler
integral in z=1/lambda with a=15/19,b=16/19,c=32/19 and scalar branch factor.
I independently checked the rational logarithmic-derivative identity
L_z w = d_t[-a*t*(1-t)/(1-z*t)*w]. The endpoint powers16/19 are positive;
the beta constant and nontrivial deck-difference closure factor are nonzero.
Beukers–Heckman Propositions3.2–3.3 and Theorem3.5 identify the full rank-two
system from these disjoint numerator/denominator eigenvalues. The companion
matrices independently reject both A eigenlines and have projective orders19.

The root supplement's finite-orbit proof is correct. A finite-index invariant
line would have a finite full orbit; an orbit of size1 contradicts
irreducibility, size2 is pointwise fixed by the odd-order generators, and
size>=3 makes the projective group finite by faithfulness on three points.
Finite PGL2(C) subgroups are cyclic, dihedral,A4,S4,A5. The exceptional three
have no order19 element; odd-order elements in a dihedral group are rotations
and share its fixed lines. Both remaining possibilities contradict the
computed irreducibility. Theorem3.1 of Hu is the explicit classification
import; its publication date is January8,2025 (the DOI contains2024).

The actual rank-two local system is therefore strongly irreducible after any
finite dominant base change on the smooth punctured base. Scalar twists do
not change lines. An E-rank-one flat factor would supply such a line and is
excluded. Individual special-fibre Hodge projectors, other exponents,
nonflat isolated period conditions, surface maps and proper mixed CH2 seeds
remain unexcluded. The lambda=1/2 splitting is compatible with this theorem
because an individual fibre decomposition need not be horizontal.

## Full ruled E3,5 module

A newly authored symbolic reconstruction computes all30 weighted monomials
in ordinary first/second/third derivatives and both infinitesimal unipotent
reparametrization derivations. Their combined rank is19, so the displayed11
independent invariants give the full weight-five kernel in characteristic0.
Direct third-derivative chain rules for Y=g(x)y and Y=1/y reconstruct both
entire11x11 matrices; every entry matches the author's receipt. Both full
inverse cocycles pass symbolically. The lower9 submodule is preserved and
the top2 transition is det(J)*J; the inverse-fibre chart gives
(-y^-2,y^-4). Thus the actual quotient is Omega_S tensor K_S.
On the ruling fibre, 0->O->Omega_S|F->O(-2)->0 splits since H1(O(2))=0,
and K_S|F=O(-2), giving O(-2)+O(-4). A negative quotient after restriction
rules out ampleness of E3,5. Genuine theta line factors glue the ruled surface.

This establishes the full geometric weight-five clause, including lower
terms. It supplies no all-weight completeness, positive-characteristic
recursion, native376/EML map or retained metric/Floer response comparison.
The pinned source gives the related Schur-symbol mechanism; the rank-two
weight-five construction here is independently checked on the actual surface.

## Coverage and recurrent lanes

All88 files in the geometry seal match their hashes. There are16 parent
passes,633 unique parent/facet bindings,217 unique facets,12 literal GLOBAL
actions at ordinals0,1,2,9,10,11,31,35,36,37,41,42 and9 completed-input policies.
Every retained binding equals its frozen input-payload incidence exactly.
Every binding points to its matching authored facet pass and every evidence
hash checks. The ten auxiliary proof families execute new exact models:
monodromy Smith torsion, branched spin/metric map, ordered Clifford operators,
rigidified product cycles, cyclotomic centering, odd/even blowup multiplicity,
flat toric bi-Rees, Pic0/Gram denominator controls, Hopf/derived ghosts and
retained metric/UCP maps. Their written receiver tests evaluate necessary
premises and explain why a new local object does not supply each missing
original operand. Repeated uses are one mathematical family, not633 independent
experiments. Completed-input no-replay policies are appropriate absent a
changed dependency. The source-action guards remain receiver-specific.

The conditioned halo records all four standing clients after the sealed blind
pass. Written Hodge and categorical-Kähler residuals change locally; no hard
gate or native output is discharged. Discrete-Lie and condensed-perfectoid
receive compact unchanged-native receipts. The native427-rule/439-interface
backend remains unchanged and no expensive replay is justified. The blind
pass completed13 selectors; TensorLimitExchange and PerfectoidRealization
remain unrun/unknown, not negative results. The learned-policy lane is outside
this reviewer assignment; no learned result supplies mathematical authority.
