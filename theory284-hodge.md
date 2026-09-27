# Theory284 — the full projected infinity support and its Hodge classes

ADVISORY receiver-local proof, pending independent reconstruction and main
admission. Baseline `98e56028ecf097520d1746e9d0a3da106a7d81a4`.
The design and its H3 refinement were frozen before finite execution.
`automatic_promotions=0`. All cohomology and Chow groups below have rational
coefficients. No Theory282 intersection is recomputed.

## 1. The actual receiver, not the six-curve replacement

Retain Theory283's smooth projective equivariant log resolution
Ytilde -> {a^2+(b^4-d^4)^2-q^8-h^8+t^8=0} in P(4,1,1,1,1,1),
with X={t!=0}, and FULL reduced SNC divisor D=Ytilde minus X.
Write D=union_(i in J) D_i for all irreducible boundary components,
including every exceptional divisor. Each D_i is a smooth projective
threefold. Pair intersections D_ij are smooth projective surfaces, possibly
disconnected; triple intersections are smooth projective curves. Empty
intersections contribute zero. Nothing here asserts these varieties or
their Picard groups have been explicitly computed.

The finite diagonal group G consists of (B,D,Q,H) in (Z/8)^4 satisfying
2(Q+H)-B-D=0 mod8; it fixes a and scales b,d,q,h by the corresponding
eighth roots. It has order512. Retain tau:q->i*q and

    e=((1-tau*)/2)(1/512) sum_(g in G) g*.

The same rational idempotent acts on the boundary, supports, ordinary
cohomology, and Chow groups. Inverse-stability makes the cycle pushforward
convention agree with the cohomological convention after averaging.
Theory283 already proves

    A=eH^4(X)=Q(-2)^2,
    0 -> I_e -> eH^4(Ytilde) -> A ->0,                 (1)

with an algebraic Tate section S spanned by alpha0=cl(e[Kbar]) and
alpha1=cl(e[rho_q Kbar]). We use this specific result, not an unnamed
projective endpoint. The six curves of Kbar at infinity do not replace D.

## 2. A native symmetry removes the affine H3 obstruction

The necessary inherited result is Theory278's global equivariant
Thom--Sebastiani comparison, independently reviewed and admitted there:

    H^3(X)=Htilde^2(F_f) tensor Htilde^0(F_g),
    f=a^2-q^8-h^8,        g=(b^4-d^4)^2,              (2)

where F_g=C_+ disjoint-union C_- with b^4-d^4=+1,-1.
Htilde^2(F_f) has dimension49 and Htilde^0(F_g) has dimension1.
Only this actual equivariant topological comparison is needed for the
following vanishing; no ordinary tensor of Hodge filtrations is assumed.

Take gamma=(B,D,Q,H)=(1,7,0,0). Its congruence is -8=0 mod8, so
gamma belongs to the ACTUAL stabilizer G. It fixes a,q,h, and sends
b^4-d^4 to -(b^4-d^4). Thus gamma fixes the F_f factor and interchanges
the two connected components of F_g. It acts as -1 on its reduced H0,
and hence as -1 on all of H^3(X). Consequently

    H^3(X)^G=0,                    eH^3(X)=0.          (3)

This is not inferred from Theory283's local singularity-character inventory.
It is a global statement about the inherited affine receiver. The support
localization sequence now gives, after the exact rational idempotent,

    0 -> eH_D^4(Ytilde) -> eH^4(Ytilde) -> A ->0.      (4)

Therefore I_e is canonically eH_D^4(Ytilde). The latter injects into pure
weight4 cohomology, so is itself pure weight4. We have removed the possible
ambient assembly kernel in this projected degree, not erased the boundary.

## 3. Full SNC descent: explicit source and incidence maps

Let D^[p] be the disjoint union of all intersections of p+1 distinct D_i,
ordered once and for all. Compatible triangulation of all these algebraic
subsets gives the augmented Cech complex of simplicial chains

    ... -> C_q(D^[1]) -> C_q(D^[0]) -> C_q(D) ->0.

It is exact: for a simplex in D, the indices of components containing it
form a nonempty simplex, whose augmented simplicial complex is acyclic.
The total complex, with total homological degree p+q and the usual
alternating signs, therefore computes H_*(D). The corresponding proper
SNC descent spectral sequence in mixed Hodge structures is

    E1_(p,q)=H_q(D^[p])  => H_(p+q)(D).               (5)

Each stratum is smooth projective, so E1_(p,q) is pure of weight -q.
d1 is the alternating proper inclusion map and preserves that weight.
Its homology E2 remains pure of weight -q. For r>=2, d_r has target
(p-r,q+r-1), of weight -q-r+1, so it is zero as a morphism between
different pure weights. This proves degeneration at E2 and identifies
the resulting filtration with the weight filtration in this SNC model.

On total degree4, the only possible terms are

| p | q | stratum | homology weight | support weight after (-4) |
|---:|---:|---|---:|---:|
| 0 | 4 | boundary threefolds | -4 | 4 |
| 1 | 3 | double-intersection surfaces | -3 | 5 |
| 2 | 2 | triple-intersection curves | -2 | 6 |
| 3 | 1 | quadruple-intersection points: zero | -1 | 7: zero |

Poincare duality with supports in the smooth fourfold is

    H_D^4(Ytilde) = H_4(D)(-4).                       (6)

In particular its weight4 part has the exact presentation

    R := directsum_(i<j) H^0(D_ij)(-2)
        --delta--> P := directsum_i H^2(D_i)(-1)
        --> Gr_4^W H_D^4(Ytilde) ->0.                (7)

For a connected component C of D_ij, delta(1_C) has +[C] as a divisor
class in H^2(D_i)(-1), -[C] in H^2(D_j)(-1), and zero elsewhere.
These are actual intersection-divisor Gysin maps, not unknown generic
linear maps. Their matrix entries in bases, Picard ranks and dependencies
are not yet evaluated. The group permutes D_i; on the ordered-pair source
R its action also includes the orientation sign when a pair is reordered.
With this Cech sign the map delta is equivariant. A bare permutation
representation on unoriented pairs would be a different, incorrect model.

Combining (4), purity, exactness of e, and (7), we obtain the new actual
projected support presentation

    I_e = coker[ eR --delta--> eP ].                  (8)

There is NO additional ambient Gysin kernel beyond these incidence
relations in the e-summand: (3) and localization prove this, not a dimension
count. The ordinary unprojected Gysin map can have a further kernel.

For clarity, the remaining unprojected support graded pieces in degree4 are

    Gr_5^W H_D^4 = ker[H_3(D^[1])->H_3(D^[0])](-4),
    Gr_6^W H_D^4 = ker[H_2(D^[2])->H_2(D^[1])](-4).   (9)

There are no incoming terms here: H_3 of the triple curves and H_2 of
quadruple points vanish. Equations (3)-(4) imply that e kills the two
KERNELS in (9). They do not say that e kills each individual stratum
group or that all attachment maps are zero. All intersections remain in
the model, including the relations in (7).

An alternative image-only argument, useful without (3), is strictness:
the map H_4(D)->H_4(Ytilde) to a pure weight -4 target has image equal
to the image of W_-4 H_4(D). Thus ordinary support images are sums of
the divisor Gysin images, even when their ambient assembly kernel is
nonzero. The stronger cokernel identity (8) specifically uses (3).

## 4. Rational Hodge classes of the entire projected kernel are algebraic

Write Hdg^4(V)=V_Q intersect V_C^(2,2) for a weight4 Hodge structure.
The surjection eP -> I_e is a morphism of polarizable pure rational Hodge
structures. Its kernel is a rational sub-Hodge structure. Choose a
polarization on eP (or average a compatible polarization over the finite
group before projecting). Its restriction to the kernel is nondegenerate;
the rational orthogonal complement is a sub-Hodge structure and maps
isomorphically to I_e. Thus every rational (2,2) class of I_e lifts to a
rational (2,2) class of eP, not just to an arbitrary rational vector.

After undoing (-1), such a lift has rational (1,1) components in H^2(D_i).
Lefschetz (1,1) on each smooth projective threefold D_i supplies rational
divisor classes representing them. Push those divisors into Ytilde and
apply the rational algebraic correspondence e. The result is a rational
codimension-two cycle supported on D with exactly the prescribed class.
The boundary is group-stable, so e does not move this support into X.

More explicitly, NS(D_i)_Q is the rational divisor-class image in H^2(D_i),
and (8) yields an exact algebraic presentation

    eR --delta--> e directsum_i NS(D_i)_Q(-1)
         --> Hdg^4(I_e) ->0.                        (10)

The source R is Tate of type(2,2); hence the relations in (10) are exactly
the e-projected signed intersection-divisor relations. Rationality and
polarizability, not an arbitrary vector-space splitting, justify taking
Hodge classes through this quotient.

For any beta in Hdg^4(eH^4(Ytilde)), subtract its lift through the inherited
algebraic Tate section S in (1). The remainder lies in Hdg^4(I_e), which
is algebraic by the preceding argument. Therefore

    cl: e CH^2(Ytilde)_Q -> Hdg^4(eH^4(Ytilde,Q))
                    is surjective.                 (11)

This is rational Hodge-cycle surjectivity on the SPECIFIED projected
projective receiver, for every equivariant SNC choice allowed by Theory283.
It is not the Hodge conjecture for the full unprojected fourfold, for an
old different endpoint, or for arbitrary varieties. It does not prove
e[K]=[K] in affine Chow: we deliberately use e on cycles, not a lifted
cohomological eigenrelation. Signed rational combinations are allowed;
no integral saturation or effective representation is asserted.

## 5. Exact source authority and provenance

All source bytes are pinned in `theory284-hodge.json`; mirror read-only.
The support presentation and its application above are receiver-local
reconstructions, not claims that the sources compute this fourfold.

- Inherited TS: `theory278-hodge.md:105-126` and its independent review and
  main admission. Its equivariance is necessary for the new gamma action.
  Saito `2605.05782v1/source/TS0n.tex`, Theorem2.5, lines691-699, is the
  original constructible comparison; we do not recalculate its old MHS.
- Kimura `1907.01699v2/source/20190509.tex`, lines371-398, supports compatible
  triangulation; lines655-683 construct supported cycle classes and cap
  maps. These are a chain-model aid, not the proof of (11).
- Dimca--Saito `0810.4896v3/source/main.tex`, lines503-519, explicitly states
  weight strictness and semisimplicity of polarizable pure Hodge modules.
  At a point these give the corresponding Hodge-structure statements.
- Virk `2509.03700v2/source/clemens-schmid.tex`, lines291-314, explicitly
  identifies Hodge modules at a point, strictness, proper purity, and the
  closed/open localization triangle. This is a source-local verification
  of the functorial weight inputs, not use of its degeneration theorem.
- Vial `0907.3535v3/source/coniveau11.tex`, lines534-544, proves the
  nondegeneracy of a polarization on a sub-Hodge structure. Only that lemma
  is used; no standard conjecture/property B from neighboring text is
  imported into our receiver.
- Voisin `1107.2600v1/source/main.tex`, lines247-263, reconstructs the
  supported-Hodge-class mechanism and its Lefschetz(1,1) consequence in
  codimension2. Her printed lemma starts with an already algebraic class;
  it is not quoted as (11). We supplied the lift of an arbitrary rational
  Hodge class through a polarizable quotient above. This independent
  mechanism match corroborates, but does not replace, that proof.

First origin: manual receiver-local support/weight proposal, sharpened by
the necessary inherited global H3 representation; exact-source readings
then verified the classical inputs. Wave38 supplied the triangulation
prompt, not the new H3 vanishing or projected algebraicity theorem.

## 6. Validation, falsifiers and remaining frontier

The companion checks the actual stabilizer action, all49 H3 characters,
SNC bidegrees/weights, and small exact incidence/projector hostiles. It
does not compute any D_i, Gysin/Picard matrix, MHS functor or Chow group,
and is not a formal proof of (5)-(11). The written argument and independent
review govern admission. The companion's abstract non-Tate inventory is
not an assertion that the actual I_e has those Hodge types.

Falsifiers include failure of the inherited equivariance in (2), a G-fixed
H3 vector, an omitted exceptional divisor or Cech sign, a supported Hodge
class without a Hodge lift, or a missing support localization map. The
proof separates each required input. Replacing P by its rank, by the six
curves, or by a naive modulus group would invalidate it.

Remaining: explicitly resolve the four singularities and compute the full
boundary components, their Picard/H2 groups and the incidence matrix delta;
evaluate dim I_e and exhibit generators in (10), rather than only prove
existence. Determine non-(2,2) pieces separately. Integral saturation,
effectivity, actual Chow eigenrelations, the older support-pushforward
kernel and complementary/projective-endpoint transports remain open.
All fifteen standing global benchmark gates are unchanged unless the
main integrator verifies their ORIGINAL broader discharge criteria.
