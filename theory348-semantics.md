# Theory348 polynomial pairings, whole-diagram choices and a field-sensitive adapter

The carriers are the actual retained marked three-skeleton and its separately
constructed four-torus completion in [theory348-integral.md](theory348-integral.md).
The coefficient, orientation and attachment inventories remain distinct.
The results below are receiver-local written proofs with exact cellular
companions in [theory348-semantics-evidence-v2.json](theory348-semantics-evidence-v2.json).
The original phase evidence remains frozen; v2 adds the source module/algebra
guard found during independent primary-source review.
They are not smooth polynomial realization, a general Lefschetz theorem, or a
rational DG-model theorem. `automatic_promotions=0`; no formal proof is claimed.

## Polynomial closure and the actual attachment defect

Write a cell as (v,I), with v in {0,1,2}^4, periodic vertex coordinates and
increasing oriented axes I. On three-cells define

    phi(v,123)=product_{i=1,2,3} v_i(v_i-1)/2,
    f(v,123)=v_0,

and set both cochains to zero on other axis sets. These are literal polynomial
values on the finite marked cell set. They are not globally periodic smooth
polynomials. The first cochain has three nonzero cells. Only differentiation
in the missing axis0 can contribute to its degree-three coboundary, and its
values do not depend on that axis. Thus delta3 phi=0 in the completion. Its
period on the coordinate123 torus is1; its other three torus periods are0.

For every one of the81 actual four-cells e_v, put B_v=partial4 e_v. The signed
boundary gives

    phi(B_v)=0,
    f(B_v)=delta3 f(e_v)=(v_0+1 mod3)-v_0,

so the defect is1 on the first two vertex layers and−2 on the last. All81
identities are checked against actual signed incidence columns, including the
periodic seam. Each B_v is a nonzero retained integral class, yet an actual
boundary in the completion. In the retained source f is a top cocycle because
there is no C4. It fails to extend as a closed cochain after attachment.

More generally the primitive splitting

    ker partial3 = im partial4 direct-sum Z^4

implies that restriction of completed H3 cohomology is exactly the annihilator
of the80 attachment classes. Indeed a retained top cochain is closed in the
completion precisely when it annihilates every B_v. Cellular Stokes also gives
the full homotopy defect f(z'-z)=delta f(q) whenever z'-z=partial q. Polynomial
degree alone supplies no homology invariance; the actual receiver and closure
condition decide it. This supplies both a positive polynomial period witness
and an explicit original-poly obstruction on the same marked carrier.

## Whole-diagram choices and an unrestricted parallel obstruction

Let R=F2[epsilon]/(epsilon^2), with right-module convention, and use the
coefficient quotient q:R^2→R, q(u,v)=u. On each cell c consider the declared
diagonal cellwise section j_c(u)=(u,k_c u), where k_c is one of the four
elements of R. Every nonzero native boundary incidence is the central unit
+1 or−1. The chain-section identity therefore holds on that incidence
exactly when k_c=k_face. The actual cell-incidence graph is connected in both
receivers: the retained source has1215 cells and4536 nonzero incidence
occurrences; the completion has1296 and5184. The evidence includes a native
connecting forest with N−1 edges, whose signs and endpoints are checked.

Consequently the entire declared diagonal cellwise family has exactly four
global natural sections j_k, rather than independent4^N objectwise choices.
This is not a census of arbitrary nonlocal chain sections. The same argument
works with k in any unital ring because the incidence signs are central units.
For each selected k, qj_k=1, P_k=j_kq is idempotent, and1−P_k is its retained
complement. No choice is canonical. Changing just one higher cell by epsilon
gives an actual nonzero face residual, stored in the evidence.

Every actual integer chain map F between these coefficient carriers obeys

    (F tensor I2) j_k = j_k F,      q(F tensor I2)=Fq.

This follows entry by entry from the central integer coefficients. It applies
to the retained inclusion, integral fold and transfer. The integral fold
indices1,3,9,27,81 remain integral evidence; their reduction modulo2 is a
separate coefficient operation.

There is a stronger negative control. Define coefficient chain endomorphisms
T_h(u,v)=(u,h u), with h=0 and epsilon. If any common section J of q, including
an unrestricted linear section on all cells, satisfied T_h J=J, its upper
block would be the identity and its lower block would be h times the identity.
The two values of h are incompatible on a nonzero coefficient carrier.
Hence the simultaneous fibre is empty even beyond the diagonal family.
Individual sections still exist. Connected-incidence naturality and parallel
compatibility are separate obligations.

The rational H-diagram source2609.34822 requires its good category,
characteristic-zero coefficient category and compatible full multiplication.
Its heredity criterion is source-scoped. It asserts neither a canonical
splitting nor multiplication preservation, and its Ext2 obstruction does not
identify the finite characteristic-two parallel example above. The primary
source spans and these boundaries are pinned in the root source packet.

## A family carrier with an exact characteristic-two adapter

The selected source2609.09534 constructs weight slices of
H3_(y)(k[x0,x1,x2,y0,y1,y2]), with the specified shifted grading. Its weight
(1,1,1) slice is a cyclic k[T]-module generated by1/(y0^2 y1^2 y2^2),
identified as a module with the finite commutative quotient algebra

    A=k[T0,T1,T2]/(T0^2,T1^2,T2^2),

whose Hilbert profile is(1,3,3,1). The quotient algebra's multiplication is
used under that specified module identification; no native unital
local-cohomology multiplication is supplied. Reconstruct this slice from the
monomial basis e+d=(1,1,1). Multiplication by T0+T1+T2 from degree1 to2 has
rows indexed01,02,12:

    [1 1 0]
    [1 0 1]       determinant −2.
    [0 1 1]

Its ranks are3 over Q and F3, and2 over F2. This finite reconstruction does
not import the source's global incidence-cohomology identification.

On the actual completed four-torus, let xi_i be the integral seam one-cochain
supported on i-directed edges whose i-coordinate is2. The native cubical
Alexander–Whitney product, including its orientation sign and shifted right
factor, gives square-zero xi_i and xi_i xi_j=−xi_j xi_i for distinct axes.
The eight increasing words on axes0,1,2 are actual closed cochains and have
identity periods on the corresponding coordinate tori. Thus they form a
primitive integral subalgebra with exterior multiplication. The evidence
stores every word and its complete native period vector, as well as all nine
middle multiplication pairings and the commutator period2 controls.

Left multiplication by xi_0+xi_1+xi_2 has middle matrix

    [−1  1  0]
    [−1  0  1]       rank2 over Q,F2,F3.
    [ 0 −1  1]

Over F2 the seam generators commute, their squares vanish, and the eight
independent words give an algebra isomorphism from A to this actual three-axis
subalgebra. Over Q and F3 the commutator period2 is nonzero, so the same proposed
algebra adapter is rejected. Equal Hilbert profiles do not identify
multiplication or Lefschetz behavior. The variable count3, polynomial degree,
homological degree and geometric dimension4 remain separately typed.

The public receiver accepts only the supplied literal modes, declared
coefficient branches, orientation and actual carrier inventory. A successful
adapter is recorded only for F2; Q/F3 return the proved obstruction. The
strongest successor asks which actual polynomial construction respects the
closed-cochain extension criterion and whole-diagram choices, rather than
substituting a dimension profile for the missing multiplication map.
