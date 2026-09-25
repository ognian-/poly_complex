# Theory271 — the deck-fixed weighted receiver and a smaller support locus

Work over C with rational Chow coefficients, on Theory269's fixed smooth
model of the signed split octic near t=2, R^8=1-t^2/4. Use precisely the
generic odd graph-unit cycle of Theories264–270. This refines its support;
it does not enumerate its exceptional coefficients or solve a Hodge conjecture.

## The useful intermediate receiver

Remove the eight endpoints of the sixteen singular lines from the original
family. On this open, let X^w be the weighted modification with weights
(4,4,1,1,1) on (U,V,z,w,R) from Theory268. Do **not** yet make the U/V
quotient-chart toric repairs. Its only singular loci are the 32 disjoint
quotient sections, two over each line interior. The final smooth model X'
is isomorphic to X^w off these sections on this open.

Let A_U be the unsigned joined reciprocal graph cycle. Define the deck
automorphism delta by R -> iR, fixing t and all six projective coordinates.
It preserves the family and the weighted ideals. It therefore lifts to X^w.
The reciprocal on quotient curves is

    X' = 1/(R^2 X),    Y' = iY/(R^4 X^4).

Changing R to iR changes the first equation's sign and leaves the second
unchanged. The actual first-plane involution tau changes X to -X and fixes
Y. Consequently delta_* A_U = tau_* A_U as cycles, with multiplicities,
not merely as cohomology classes. This uses the finite-flat pullback of the
whole graph, not a selected irreducible lift. For the unit, multiplication
of R by a nonzero constant contributes no localization divisor.

## Every exceptional limiting component lies in a deck-fixed locus

On a line interior choose x1=1, x4=eta != 0, with x0,x3 units. Set
z=x2,w=x5, and choose c^4=2. The plane quotient coordinates are

    X=c x0/z^2,    X'=c x3 eta/w^2.

Every component of the unsigned generic graph therefore satisfies

    F=z^2 w^2-c^2 R^2 x0 x3 eta=0.                 (1)

In the weighted blowup, the two summands have weights 4 and 2. The second
has a unit coefficient on this entire line-interior neighborhood. Thus the
intersection of the strict graph closure with the exceptional divisor is
contained set-theoretically in R_hom=0. One can check this on every weighted
chart: after dividing the pullback of F by the exceptional factor of weight
2, its restriction is a nonzero unit times R_hom^2. On the finite quotient
covers this calculation is equivariant and hence descends. It does not
divide by z, w, U, V or 1+eta^8 on the exceptional divisor.

Delta fixes R_hom=0 pointwise; on the nonexceptional central locus it fixes
the original R=0 fibre pointwise. Hence it fixes every integral surface in
the central divisor of the unsigned cycle closure. Its action preserves
the orders of R as well. If b^w is that unsigned boundary cycle, then

    delta_* b^w=b^w,    tau_* b^w=delta_* b^w,
    (1-tau_*)b^w/2=0                               (2)

as a literal cycle on the whole intermediate central fibre over the
endpoint-complement. Singularities of X^w do not obstruct closing unit
graphs or proper homological localization. Crucially (2) is NOT the claim
that delta acts trivially on the whole exceptional divisor: it need not do
so when R_hom is nonzero.

## The surviving class is concentrated in the repair locus

Let Z be the reduced closed subset of Y'=X'_0 consisting of:

* the complete preimage of the eight original endpoints;
* the closure of the preimages of the 32 quotient singular sections of X^w.

Away from Z, the final model agrees with the intermediate receiver just
examined. Proper localization compatibility and (2) show that the actual
boundary beta' restricts to zero there. Therefore

    beta' in image(CH_2(Z)_Q -> CH_2(Y')_Q).        (3)

This follows from the Chow localization exact sequence; see
[Stacks, Tag02RX](https://stacks.math.columbia.edu/tag/02RX).
Theory270's source-checked nonvanishing of the same beta' remains a necessary
input. Thus (3) gives a NONZERO image from this smaller closed support,
not just a formal freedom to attach an exceptional cycle. It rules out a
detector that factors only through the deck-fixed weighted receiver.

We deliberately do not replace Z by just the endpoint preimages. The toric
repairs can remember the lost deck direction, and the calculation does not
annihilate their contributions. Nor does a list of 8+32 centers give the
number, coefficients, independence or Betti numbers of surface cycles.

## What the tempting explicit leading calculation does not establish

On the z-chart put z=e,w=ea,R=eb. Equation(1) gives
e^2 a^2=c^2 b^2 x0 x3 eta; normalization suggests b=e kappa and
kappa^2=a^2/(c^2 beta gamma eta^2), beta^4=-1,gamma^4=1.
At generic directions a subsequent equation suggests Abar=+/-1 and
Bbar=epsilon a^4 Abar, epsilon=i beta^2 gamma^2. That calculation loses
possible components at 1+a^8=0 and at quotient-chart ends. It is retained
only as a candidate for constructing coefficients, not used in (2) or (3).
Likewise, a nonzero class on one component need not survive inclusion into
Y'; rational-equivalence relations through other components must be retained.

The exact remaining problem is a surface representative in Z with a global
compatible detector or motivic stratum cocycle. Deck symmetry has made the
receiver smaller; it has not supplied those missing inputs.
