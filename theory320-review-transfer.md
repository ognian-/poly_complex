# Theory320 — independent review of the relative filtered homotopy

Cross-lane skeptical review, baseline
`07fb516882d521767740fe84b78531e2f5c42384`; automatic_promotions=0.
Reviewed the full written proof, universal algebra and six tests. No frozen
transfer files were edited. The JSON pins the reviewed versions.

Verdict: accept the independently reconstructed relative F-filtered
existence argument and C/b homotopy signs, with one explicit calibration:
omega must be pulled back from CP2, so omega^3=0 pointwise and Ha=0
respects da=X^3. The free universal checker does not impose w^3=0;
it checks the C/b sector, not that separate geometric base relation.

## Geometry and relative primitives

For the quotient convention on Z=P_CP2(O+O(1)), the image of the O
summand is nowhere zero on an open neighborhood of the section D given
by quotient O. It trivializes the tautological quotient there. Smooth
Hermitian metrics constant in this trivialization exist by extending
positive smooth metrics with a partition of unity; their curvatures
vanish near D. The relation c1(Q)^2-pi^*h c1(Q)=0 is the appropriate
projective-bundle relation for this convention.

On compact Kahler Z and D, filtered de Rham strictness identifies the
cohomology of F^p smooth forms with F^p de Rham cohomology. Thus the
globally exact (1,1) delta has a global F1 degree-one primitive kappa.
Its restriction to D is d-closed of type(1,0), hence holomorphic, and
vanishes because H10(CP2)=0. This supplies the relative kappa without
assuming an unproved relative ddbar lemma.

The relation eta_j^2-omega eta_j is globally exact and type(2,2).
Strictness gives a global F2 degree-three primitive. Its restriction to
D is closed, and H3(F2 Omega(D))=F2 H3(D)=0, so it is d of a relative
boundary correction of type(2,0). Such forms extend preserving type by
local holomorphic submanifold charts and a partition of unity. Subtracting
the differential of an extension produces the required relative beta_j.

Restriction of smooth Fp forms to D is degreewise surjective by the same
extension argument. Therefore the short exact relative sequence really
is a sequence of complexes, and its long exact sequence contains

    H2(F2 Omega(D)) -> H3(F2 Omega(Z,D)) -> H3(F2 Omega(Z)).

Both outer terms vanish: the first is H20(CP2), the second is F2H3(Z),
and the projective bundle over CP2 has no odd cohomology. Hence the
claimed relative filtered H3 vanishing follows, with no need to posit
purity or strictness for the relative object itself.

For polynomial eta(t), coefficientwise relative primitives give an
initial quadratic beta(t). If its endpoint differs from the supplied
beta1, the difference is closed relative F2; adding t times that closed
difference fixes the endpoint without altering d beta. This justifies
the endpoint-adjustment phrase and does not claim canonical choices.
The same coefficientwise relative H3 vanishing gives polynomial xi(t)
from d xi=(omega-2eta)kappa+beta'.

## Right-positioned dt, filtration, and code boundary

With dt on the right, a degree-k form alpha(t) has total differential
d_Z alpha+(-1)^k alpha' dt. Therefore

    d(eta-kappa dt)=delta dt-delta dt=0,
    d(beta+xi dt)=R+(-beta'+d_Z xi)dt
                =R+(omega-2eta)kappa dt.

This is exactly `(eta-kappa dt)^2-omega(eta-kappa dt)`. Each correction
has the declared F filtration. Since eta,kappa,beta,xi restrict to zero
on D, the homotopy fixes the restriction, while X remains the nonrelative
base form. The proof correctly does not call the entire map relative.

The universal checker retains Koszul signs, tests all11 generator d²
identities and all121 generator-pair Leibniz identities, and rejects both
omitting the C correction and the wrong b-dt sign. Its type and literal
receiver guards reject a Boolean masquerading as filtration0. All6 tests
pass in0.030s under Python exact rational arithmetic.

The free universal algebra has nonzero w³, as independently checked.
Consequently it cannot itself certify the source relation da=X³ with
Ha=0. Recommend explicitly declaring omega=pi^*omega_CP2 and recording
`base_cubic_relation_authority=geometric dimension of CP2`, or separately
quotienting the universal algebra by w³. Merely requiring omega to lie in
the pulled-back cohomology class is weaker: a different representative
can have nonzero cube as a form. This is a precise guard, not an objection
to the actual pulled-back construction.

No runtime smooth primitive solver, rational W/F/DB comparison, canonical
homotopy, integral refinement, or higher relative coherence is established.
The new result is the written existence of a complex F-filtered homotopy
over the fixed section plus a finite sign certificate. Main integration
retains all promotion authority.
