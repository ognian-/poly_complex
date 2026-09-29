# Theory320 RDIC clarification — full boundary cochain maps versus restricted relations

Append-only review clarification to frozen `theory320-rdic.md` SHA256
`abb3bf0ee4085231b30021aca11186d5c6adf38b13bfafd4d906368465dd39b3`
and `theory320-rdic.json` SHA256
`74dca8664b720d45f94433ef2979eb77d576385e4b17523758f869bd910ad710`.
The original evidence is not rewritten. Independent reviewer:
`/root/t320_hodge_source`; author adjudication agrees with the scope correction.
Automatic promotions = 0.

## Correct scope of the invertibility obstruction

The frozen construction and analytic proofs remain valid. The equation
`J T0=0`, and therefore `rank T0<=1`, holds for a **full ambient boundary
cochain map** from the left boundary complex `(C0 --0--> C1 --S--> C2)`
to the ambient right boundary complex `(C0 --J--> C1 --S--> C2)`.
No invertible degree-zero map exists in that class.

This is not a necessity theorem for every matching domain cut out by a
matrix T. In the supercritical power regime a>=1/2, and for every flat
weight, the actual image of the right degree-zero trace is only P0 C0:
the Q0 weighted residue is automatically zero. Consequently a displayed
identity matching matrix need not act as a cochain map on the full ambient
boundary spaces to yield an invariant relation on the realizable traces.

## Explicit additional valid extension

In those regimes put T0=T1=T2=identity in the trace relation, but do not
assert the ambient boundary-chain equation JT0=0. The degree-zero matching
then says

    (P0 u_+)(0)=P0 u_-(0),       Q0 u_-(0)=0.

The right Q0 weighted trace already vanishes. Match ordinary degree-one
and degree-two traces by identity as before. This is a closed dense domain
by continuity of the same trace maps. Its zero-form d0 image has trace
zero on both sides, so it satisfies degree-one matching; d1=S preserves
the next matching. The signed mixed terms still cancel. Therefore this is
a closed Hilbert-complex extension containing the minimal cut domain.
It is a restriction of the canonical frozen extension, because it additionally
sets the left Q0 trace to zero.

Thus **an identity matrix can describe a valid restricted matching relation
without being a full ambient boundary cochain map**. This does not create
invertible transmission of arbitrary degree-zero boundary data: the left
Q0 data are removed, not transported.

For subcritical powers 0<a<1/2, the unmodified identity matching is not
invariant: choose the right u=e1/w near 0 and a left H1 section with
trace e1. Their gamma0 traces match, but the d0 output has right trace
Je1 and left trace zero. Additional residue restrictions could define a
different valid domain; they are not part of this unmodified relation.

## Correct general criterion and receiver boundary

For a degreewise relation Rq in the *actual trace images*, domain invariance
requires

    (B-_q, B+_q)(Rq) subset R_(q+1).

A full boundary cochain-map equation is a convenient sufficient way to
obtain this stability, not a necessary one when trace images are restricted.
The finite service `apoly/theory320_rdic.py` intentionally implements the
full ambient cochain-map schema. Its rejection of identity T at a rank jump
is **schema rejection**, not a proof that every associated trace-restricted
domain fails. No service or atlas schema is expanded by this clarification.

Interpret the frozen output
`singular_no_invertible_degree0_boundary_map=true` only as
`no invertible degree-zero full ambient boundary cochain map satisfying
B+T=TB-`. The test `test_rank_jump_rejects_invertible_degree_zero_match`
likewise tests the literal receiver's stronger algebraic contract. It is
not an exhaustive classification of all closed matching relations.

No part of this correction changes the canonical constructed domain,
weighted-residue threshold, minimal-domain classification, signed
totalization, fixed metric, coefficient guards, or benchmark no-discharge.
