# Theory328 — independent trace/Artin attacker review of spectral, runtime and geometry

Fresh cross-assigned review after the blind freeze. Reviewer developed the
trace/Artin lane, not these spectral, compiler/runtime or geometric arguments.
Baseline `be948d40a09af157bb23d0d8cbea1f9b420e8962`.
Advisory only; `automatic_promotions=0`. No reviewed implementation was edited.

## 1. Nearzero mixed operator and reduced Green receiver

The displayed refinement is correct. For t=abs(e)<=R<Delta/2,
t/(Delta-2t) is increasing; the inherited actual Schur inequality therefore
implies

`lambda2-lambda1>=t*(2c-R/(Delta-2R))`.

The positive default slope certifies every nonzero coupling without an
artificial floor. It does not certify a positive zero-coupling gap. This
uses the actual ground-state overlap and common-domain exterior separation,
not an eigenvalue list fitted to a finite Ritz matrix. Ground simplicity
and the spectral theorem identify the reduced Green inverse on the actual
orthogonal complement, with L2 norm bounded by the reciprocal of this gap.
The range is in the actual common operator domain; no new operator extension
or geometric K3 conjugacy is supplied.

The rank-two cluster projector has the different, uniform exterior-gap
denominator16/gamma². It remains defined through the internal crossing.
Using the individual-ground denominator in that cluster bound, or declaring
the interval Green norm to be a Kummer/Ricci-flat metric inverse, would fail.

Concrete wording issue sent to root: an upper bound1/(kappa*abs(e)) tending
to infinity does not itself prove the actual norm diverges for every (a,b).
Actual divergence requires approaching a specified uncoupled crossing; a
detuned family may retain a positive gap. The theorem is valid, but prose
about the Green operator "blowing up" must retain this crossing guard or say
that its certified bound degenerates.

Executed the three focused spectral tests: all pass. They include nonzero
coupling1/4096, zero coupling and refusal of an unknown K3 metric norm.
These tests are companions, not an independent proof of the inherited
infinite-domain spectral foundations.

## 2. Compiler and reviewed services/interfaces

The general producer-span theorem is a correct scoped rational linear-algebra
statement once the complete cohomology comparison and Hodge dimension are
supplied. Counting twenty squarefree Jacobian monomials is not by itself the
Griffiths comparison; the proof correctly leaves that comparison source-scoped.
The Fermat plane ideals are genuine: three independent linear generators,
termwise cubic vanishing, and field Q(zeta3) embedded in C are retained.

The full405-column Gram reconstruction is stronger than agreement at two
intersection observers. Twenty-one independent actual Hodge classes plus the
source-scoped h22=21 bound supply the full H22 span. This is not an integral
saturation result or completeness for arbitrary cubic fourfolds. The runtime
receives actual ideal-defined signed cycles, so it does not promote a Boolean
Hodge flag or an unbound numeric pairing list. Pairings outside H22 could
leave a transcendental ambiguity, which is explicitly excluded.

The self3, point1, common-line-1 and empty0 pairing formulas agree with the
written normal/excess calculations. In particular the excess line has degree-1,
not an erased positive intersection. The proper linear section decomposes
as P0+P1+P2 with multiplicity1; 3P0-h² is the actual signed primitive class
of square24. Rational coefficients and primitive-projector denominators are
not integral effectivity certificates. Class equality is not a singular
triangulation or bounding chain.

Executed the eight focused compiler tests: all pass, including all405 relations,
the primitive square, multiplicity, same-Hilbert-polynomial/different-class,
positive-only refusal, short-panel and unbound-target hostiles. This does not
repeat the main agent's external primary-source Hodge/lattice audit; those
source premises remain distinctly attributed.

The supplied rules/interfaces use named input/output sorts and preserve all
parent interfaces; none maps a declaration contact to a native certificate.
The service decorator first checks the immutable dependency closure, then the
literal envelope, and deep-copies input/output. At the inspected PENDING stage
and absent dependency manifest, a trace service call raised
`ValueError: unreviewed Theory328 closure`, as designed. This is an expected
unreviewed state, not an executable theorem or a mathematical obstruction.

Concrete provenance issue sent to root: direct spectral and cubic compiler
APIs returned `input:p` by mutable alias. The spectral identity
`out["input"] is p` was freshly observed true. Mutation could relabel a
standalone receipt's input without recomputing its result. The public service
deep-copy wrapper prevents this at the reviewed runtime boundary, but direct
APIs should copy inputs or explicitly restrict the immutability guarantee to
that wrapper. Root-owned files were not changed by the reviewer.

Dependency installation, final manifest hash and post-install service replay
remain root responsibilities; PENDING must not be reported as a callable
reviewed current service.

## 3. Projective chart and full-inertia coarse bundle

The projective chart uses the correct sign and scaling:
P(t)=t^4 F(1/t), so on the root locus P'(t)=-t² F'(1/t);
A=z*a and A²=-F'(z). At simple infinity the p=0 source has q=0 and
r=-1/x²!=0. Double/triple infinity with A=0 remains a real source-class
obstruction, not a bounded-search conclusion.

The remaining-coefficient determinant1 in the projective inverse is legitimate
after matching b,c and the fixed linear coefficient. Generic overlap agrees
with the finite inverse. The marked local length2m at a multiple root is
also correct: adjoining A with one monic quadratic equation gives a free
rank-two algebra over the length-m root algebra. It is not a count of reduced
markings or the affine polynomial degree.

For the stack bundle, O(-1) has the stated component convention and character
zeta^-1, cancelling the scalar tangent character zeta. The explicit twisted
transition matrices are invariant on the coarse overlap rings, invertible
there, and satisfy the triple cocycle. Thus the coarse rank-two bundle is
actually constructed; trivial determinant alone would not suffice.
End(T)=End(E) descends as the split Azumaya algebra End(E_Y), not a Brauer
obstruction or necessarily a globally trivial matrix algebra.

The k=2 determinant/full-inertia hostile and nonscalar mu3 End hostile are
genuine independent discriminators. Pullback of a split coarse E_Y would
split the inherited tangent after twisting, so its nonsplitting is retained.
Chern coefficients and integration degrees are separate: h² degree1/k gives
coarse c2(E_Y) degree1, and End degree4-k, not the unnormalized coefficient
k(4-k). No building classification or ambient Lie extension follows.

## 4. Actual patched metric and special-forcing Green solution

The geometric argument supplies a metric rather than assuming a missing one.
The ambient Euclidean-plus-FS pullback on the A1 resolution is positive on
the exceptional curve and has the displayed determinant identity. The cutoff
is constant near that curve, so nonsmoothness of a downstairs radial function
at the exceptional locus does not enter the glued metric.

The selected balls have radius<=1/16, inside the forcing-free y1-neighbourhood
of radius1/8. Phi is locally constant there, while the currents and its
derivatives vanish. Hence patching creates no derivative/Laplacian error:
outside the balls the metric is the specified s²-flat metric and inside all
forcing and nonconstant derivatives are zero.

Thus Delta_g Phi=-s^-2 k globally, and subtraction of the actual geometric
volume mean gives the unique mean-zero solution to this supplied forcing.
The construction is a special-family inverse, not a uniform inverse for all
forcings. The Haar-circle mean and the circle eigenvalue4*pi² are not imported
as geometric mean or spectral gap. The metric is Hermitian, not asserted
Kähler/Ricci-flat; irrational periods remain unchanged.

The energy factor s²/2 and two-form norm factor1/2 follow from real dimension4,
norm scaling and the free quotient on derivative support. The shell comparison
5R²+4/R² is justified by the derivative of the invariant quadratic embedding
and the FS projection. Integrating the determinant over
|u|²<a^4/(1+|v|²)^2 gives the coefficients2/3 and5/6 in the A1-ball volume.
The global volume majorant counts16 inner balls and quotient shell volume;
the resulting potential L2 bound is a norm of this actual solution, not a
Green-operator spectral theorem.

Executed all eighteen focused geometric tests: all pass. The Laurent identities,
full-inertia/coarse checks, marked multiplicities, metric scaling, geometric
mean and exceptional-radius hostiles are covered. I did not independently
reaudit the external Alper PDF; the explicit coarse gluing independently proves
the stated local instance, with the general criterion remaining attributed.

## 5. Bounded verdict

No mathematical blocker was found in the scoped constructions under their
stated receiver/source hypotheses. Preserve the two exact findings above:
crossing-specific versus upper-bound Green divergence, and direct receipt input
aliasing. Their root fixes or explicit scope qualifications should be recorded
append-only before closing. No consensus, test count or source proximity
promotes a theorem. Native building/perfectoid/global geometric comparisons,
integral saturation and unrestricted Green estimates remain outside this packet.

## 6. Root disposition before publication

Root accepted and corrected the nearzero proof wording before authoritative
publication, with draft evidence pins refreshed. The resulting statement is
that the certified individual-ground upper bound degenerates as coupling
vanishes; actual norm divergence additionally requires approach to an actual
uncoupled crossing. The uniform exterior-cluster bound remains distinct.

For the observed direct input alias, root clarified the intended contract:
direct mathematical helpers are internal computational APIs, not immutable
frozen records. Immutability is guaranteed at the public reviewed service
boundary, which already deep-copies input and output. No direct-helper mutation
patch is requested or needed under this explicit authority boundary. The
observed alias and this resolution are both retained above, not erased.
