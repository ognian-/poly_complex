# Theory273 — independent Hodge overlap and anti-character review

Advisory review of corrected `theory273-hodge.md`, SHA256
`f609d9901952765e6ec6012bf64f9a4f6e5c48a35891bab5538b462f7c1b2dd7`.
The original inspected draft had SHA256
`ea00d4edba0cadfbbddb339ffcecd3102eb73bb3706091eab1a4312e95b121b5`.
No atlas or grammar mutation; `automatic_promotions = 0`.

## Verdict

The corrected proof supplies a split inclusion of the eight endpoint
minus-character Chow groups into the global minus-character Chow group,
for the fixed Theory269 SNC model over C with rational coefficients.
No fatal issue remains in the new overlap argument. Review found and
corrected one actual geometric error: the strict overlap Q has two repair
divisors, not six. The main agent applied that repair before this receipt.
The theorem does not compute the local endpoint Chow groups, a scalar
intersection detector, or a general Hodge gate.

## 1. Endpoint geometry independently reconstructed

The necessary input is the actual first endpoint chart of Theory269, not
a generic resemblance to a weighted hypersurface. After
c=s, b=s beta, z=s zeta, w=s omega, R=s rho, A=s^4 a, the equation is

    a^2+(beta^4-t/2)^2-zeta^8-omega^8+rho^8(1+s^8)=0,
    R_original=s rho.

At each incoming direction beta^4=1, beta^4-t/2 is an étale coordinate.
The other block has the corresponding plus sign and beta^4=-1. Thus the
transverse coordinates U,V,zeta,omega,rho have weights (4,4,1,1,1),
while s is unchanged. There are four distinct direction points on each
first endpoint exceptional component, and distinct first endpoint
components lie over disjoint original centres.

The weighted blowup commutes with this étale coordinate change. Its fibre
over a selected direction has the unchanged residue field C. Consequently
the exceptional fibre is the actual weighted projective threefold Q, not
merely an unspecified finite cover or generic analogue. Setting s=0 gives

    Q: UV=z^8+w^8-r^8 in P(4,4,1,1,1).

The coefficient is exactly one; no possibly vanishing parameter is inverted.
Likewise the toric repair is pulled back from the transverse quotient model
with unchanged s. Its fibre over the selected endpoint is the actual toric
exceptional threefold. A literal product need only be used on that transverse
model: residue-field-preserving étale base change identifies the fibre
itself, so a globally trivial étale neighborhood is not being assumed.

On the U-cover the quotient is A^4_(q,a,b,c)/mu4 with weights
(1,-1,-1,-1), and delta can be lifted as

    (q,a,b,c,s) -> (q,a,b,i c,s).

This commutes with mu4 and is a diagonal torus element. The original
parameter is s q c. The independent s factor is essential: discarding it
would erase the very endpoint intersections used in the proof.

## 2. The discovered strict-transform incidence correction

The ambient repair inserts v3,v2,v1. Independent enumeration of the star
subdivisions gives precisely these maximal cones containing the old
second-line-component ray e_t:

    (e_t,v3,e_b,e_c),
    (e_t,e_a,v3,e_c),
    (e_t,e_a,e_b,v3).

No cone contains both e_t and v2 or e_t and v1. This also follows without
enumeration: after insertion of v3, the two later rays subdivide only the
remaining cone (v3,e_a,e_b,e_c), which does not contain e_t.

Therefore the STRICT Q meets only the v3 repair divisor over each ordered
vertex. Its complement of r!=0,U!=0 has the two strict divisors r=0,U=0
and two exceptional divisors: **four**, not eight. The two other rays
at each vertex still define ambient repair components; each has its own
toric threefold fibre in E_p. The original draft confused these two
different intersections. Correcting the count preserves the proof's
invariance argument but is necessary for accurate geometry and provenance.

## 3. Why the Chow action really is trivial on every overlap

The open r!=0,U!=0 of Q is Gm×A^2: the weight-one coordinate r can be
normalized uniquely, and V is solved from the equation. Both quotient
vertices are outside this open. Its CH_2 vanishes by localization from A^3.
The two original boundary divisors are integral. For r=0 use primitivity
and coprime coefficients in the linear polynomial
U V-(z^8+w^8). For U=0, the plane curve z^8+w^8-r^8=0 is smooth in
characteristic zero and hence irreducible (distinct plane components would
intersect); adjoining the weighted V coordinate preserves integrality.
Strict transforms stay irreducible.

The corrected four boundary prime divisors are individually delta-stable,
so localization generates CH_2 of repaired Q by fixed classes. This proves
the identity action without asserting independence or a Picard-rank formula.
The localization statement applies to homological Chow groups, including
singular schemes. [Stacks, Lemma 42.19.3](https://stacks.math.columbia.edu/tag/02RX)

Each toric repair fibre has a dense three-dimensional torus, whose CH_2
vanishes by the same argument. Its boundary prime divisors generate CH_2
and are fixed individually by the torus element delta. The intersection
with the strict original fibre is fixed pointwise: delta is identity on
its dense untouched open and hence on its integral separated strict
transform. Nonincident line components cannot meet E_p because all
modifications are supported over the specified centres.

These cases exhaust the pair intersections involving E_p. Triple overlaps
are not discarded; their cycles already belong to the pair groups.

## 4. Global relation presentation and character descent

The finite closed-union Chow presentation is valid. At cycle level,
surjectivity and pairwise duplicate relations follow from the fact that an
integral cycle lies in a component. For a rational-equivalence generator,
the integral threefold supporting its rational function also lies in a
component. Lift each such divisor relation there; the remaining cycle
difference is a sum of pairwise duplicate relations. This establishes
right exactness after passing to Chow groups, without a left-injectivity
claim. The standard cycle-level closed-union presentation is consistent
with [Stacks, Section 42.12](https://stacks.math.columbia.edu/tag/02R3).

Apply the rational C4 idempotent
e_-=(1-delta+delta^2-delta^3)/4. Independent cyclic convolution verifies
(1,-1,1,-1)^2=4(1,-1,1,-1) modulo delta^4=1.
For every relation entering an endpoint slot, the overlap action is
trivial, hence its minus projection is zero. Relations between nonendpoint
components have no endpoint slot. Thus each endpoint projection descends
to CH_2(Y')^- and is a retraction of its own inclusion; different endpoint
inclusions have zero cross projections. This proves the stated direct-sum
split injection. Its canonicity is relative to the fixed model, action and
labelled endpoint components, not resolution-independent Chow data.

On the endpoint R-chart delta fixes a and sends q,b,d,h to -i times
themselves. Ratios u=b/d and v=h/d, and epsilon, stay fixed; q^2 changes
sign. This checks that the actual embedded S-plus/S-minus terms are
interchanged, so c_p lies in the minus sector without using their abstract
curve isomorphism. The global beta is the sum of these inclusions, giving
r_p(beta)=c_p exactly.

## 5. Numerical control and non-claims

For invariant operational alpha, covariance of degree and cap-product
naturality force its pairing with minus beta to be its own negative.
Rational coefficients therefore give zero. When using exceptional Cartier
divisors this means the operational first Chern classes of the restricted
ambient line bundles; it does not mean a naive proper intersection with a
component containing the cycle.

The inherited nonzero global beta implies at least one nonzero local c_p,
not that every endpoint or every signed surface term survives independently.
No Chow basis, algebraic scalar detector, perfect pairing, motivic total
cocycle or benchmark hard-gate discharge follows.

Independent evidence here consists of the endpoint and fibre reconstruction,
the exact fan-star incidence check, Chow localization, full-union relation
lifting, the C4 projector computation and the chart action on signed
surfaces. The finite checks do not formalize the global geometric inputs.

## 6. Independently checked four-class lower bound

The main agent subsequently added the diagonal symmetry
h_zeta:(x0,x3)→(zeta x0,zeta^(-1)x3), zeta^4=1, with all other
coordinates and R fixed. This preserves the actual ambient family and
A,B,U,V. It permutes the endpoint centres and preserves the coherent
weighted ideals; on quotient covers its diagonal action preserves the
ordered U/V labels and each toric ray. It therefore lifts to the fixed
model, rather than merely acting on its coarse contraction.

The quotient graph sends X to zeta X and X' to zeta^(-1) X'; Y,Y'
are unchanged. Both X'=1/(R^2 X) and Y'=iY/(R^4 X^4) are preserved,
the latter using zeta^4=1. The entire finite-flat graph pullback and
graph-unit boundary are preserved. This action commutes with delta, so
it preserves beta's anti-character projection.

One can also check the actual endpoint surfaces, without relying only on
the global graph. In the first block beta0→zeta beta0 and u→zeta^(-1)u;
in the second gamma0→zeta^(-1)gamma0 and u→zeta u. In both cases q,v,
epsilon and the reciprocal-X sign are unchanged. Their defining products
beta0*u or gamma0*u remain fixed. Hence h_zeta sends c_p exactly to the
class at its image endpoint, preserving the signed coefficients.

The action is transitive on each set of four endpoints. At least one c_p
is nonzero by the inherited same-cycle global detector; hence all four
classes in that block are nonzero. The split direct sum makes their global
images linearly independent over Q. The lower bound dim_Q CH_2(Y')^-≥4
is therefore valid. It is neither a finite-rank assertion nor a claim that
both blocks or all thirty-two integral surface terms are independent.

The strict-Q-corrected draft before this addition had SHA256
`a24ceda6fc8afa2ac28f036e070176562afbf75f9e96e4c3d6dd1c82b073f765`;
the header pins the reviewed version including this additional conclusion.
