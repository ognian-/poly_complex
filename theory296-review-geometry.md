# Theory296 — independent integral and coherence review

Advisory skeptical review; `automatic_promotions=0`. Reviewer owns neither
the integral construction nor the coherence construction. Baseline is
`d4e7d57b680e3e63533b83b3830dd0bb9b1f069a`. All source inspection here was
after the parent campaign's blind freeze; the corpus mirror was read-only.

## Integral packet: substantive pass

The exact saturation claim `Lambda=8(ZA+ZB+ZC+ZD)` survives independent
review, conditional only on the explicitly inherited Theory293 cycle
columns and Gram32I. The integral-Chow consequence is the weaker, correctly
typed statement that the obstruction quotient is killed by2.

The reviewer inspected the primary
[Degtyarev--Shimada v2](https://arxiv.org/pdf/1405.4683v2), §2 pp5--6:
the displayed sphere is the inverse-deck-difference simplex, with the stated
orientation, and Theorem2.1 is integral module generation. In dimension4
the four negative real tangent vectors change orientation by+1. Rotating
the positive simplex and applying `1-g=-g(1-g^-1)` in five coordinates
therefore gives the unit `-U`, not a hidden integer multiple. Nonzero
character support alone would not have justified this step.

The separate affine-to-projective bridge was checked directly in
[Looijenga v1](https://arxiv.org/pdf/1005.1733v1), §2 pp3--4. It identifies
the primitive homology as an integral quotient of the affine group; the
full middle intersection lattice is perfect, whereas the primitive one
has discriminant8 here. The packet does not confuse these two assertions.

Normalization was independently reconstructed from the inherited absolute
period formula and read-only Villaflor v5 `s1.tex`/`s4.tex` inside
`../poly-assist/sources/arxiv/1812.03964v5/source.tar`. The coboundary formula
has one factor2pi*i, and the intersection formula uses `(2pi*i)^-n` for
products of two middle cycle classes. Thus one codimension-two cycle class
requires `(2pi*i)^-2`. Duplication and reflection give the displayed Gamma
products `(4,2,4,2)*sqrt(2)*pi^3`; the residue factorial is independently2.
Together with the inherited Omega sign this yields the packet's eight
pairing rows, not twice those rows. The independent projected Pham norm
`1/2048` agrees with Gram32I and would detect the missing factorial.

The potentially fatal sufficiency issue was attacked explicitly: pairing
integrally with primitive homology would normally prove only membership
in its dual. Here the literal plane `x2=x0, x5=x1, x4=eta*x3` has degree1,
is contained in F0, and is annihilated by e because its `(3,4)` pair would
require two equal odd character entries to sum to0 modulo8. Therefore
every v in the marked four-space pairs0 with this plane. Subtracting
`deg(h)*Pi` from any integral middle cycle lands in primitive homology.
The affine generators plus Pi test the FULL unimodular lattice, proving
sufficiency. No primitive-unimodularity or uncomputed gluing shortcut occurs.

For the new Chow bound, the reviewer independently expanded all512 group
pullbacks of the three actual ideal generators and compared them with the
claimed r-labelled ideals. Every comparison vanished in Q[zeta8]/(zeta8^4+1).
The conditions give `r=B-2Q`, `D-2H=-r`, and equal B,D,r parities. Each of
eight schemes occurs64 times; the tau-shifted eight schemes change only the
first quadratic sign and are disjoint. Hence `16A=sum([Z_r]-[tau^*Z_r])`
is an equality of rational Chow classes with an integral signed-cycle right
side, and automorphic transport gives16B,16C,16D. Since Lambda=8L0, its
integral-algebraicity quotient is a quotient of `(Z/2)^4`. Neither nonzero
obstruction nor integral representatives for8A,...,8D follows.

All10 integral tests passed in0.965s with the pinned audited Python. An
additional independent exact check compared the512 ideal triples and
verified the displayed plane containment. One documentation-only issue was
sent to the author: exact fourtuple validation cannot authenticate a user's
Betti marking, so tests should not be described as rejecting arbitrary
unmarked exact tuples. Marking is an external receiver premise. This does
not affect the source-calibrated mathematical lattice theorem.

## Coherence packet: substantive pass with a repaired parser finding

The arbitrary finite dimension/arity proof was reviewed independently of
its bounded computations. In the radial commutator, evaluation terms other
than the leftmost are annihilated by a further homotopy on a constant. The
surviving ordered-cone integral has the stated orientation. In the sum
`(-1)^k omega_I h_I`, the derivative contribution and the adjacent omitted-
vertex contribution have opposite signs. The top integration term follows
by including the identically zero length-(d+1) homotopy. This proves the
all-polynomial contraction, rather than extrapolating from the72 monomials.

The normalization `J=qH0q`, `H=JdJ` is valid: `dJ+Jd=q`, `qJ=Jq=J`, and
`dJ^2=J^2d` imply both the contraction identity and `H^2=0`. The remaining
side conditions follow from Iq=qW=0. On the old dimensions, the proved
IH0=H0W=H0^2=0 force H=H0, so the preservation claim is literal. The reviewer
also reread the named primary transfer input
[Cheng--Getzler v2](https://arxiv.org/html/math/0610912v2), Theorems6/10.
The shift `D=-d` and signed wedge match its contraction and product
conventions. Its printed radial signs are not used as a shortcut.

The arity-then-dimension recursion is well-founded: same-arity dependencies
strictly reduce dimension, and remaining dependencies reduce arity. The
boundary extension is an explicit assignment of simplicial coefficients on
each proper face, so no unsupported extension theorem for differential forms
is involved. Lower-dimensional naturality makes the assignments compatible.
Subtracting this boundary term leaves a normalized, closed obstruction in
the top relative cochain line. The reduced input complex is contracted by
minus the first-factor cone homotopy, with other tensor-factor terms canceling
by Koszul signs. Its sign produces exactly the displayed top correction.
This solves the full comparison equation without changing any prescribed
face. Inverses, strict units, vertex augmentations, and mixed-dimensional
gluing then follow by finite ordered partitions and joint facet restriction.

The completed target is correctly the restricted product M[[h]], not the
old unrestricted word product. Modulo each h^N there are finitely many
words, although no uniform length bound is imposed across N. Every original
Q-linear map M->M therefore extends coefficientwise. Reducing the proposed
completed tensor product modulo h^N yields
`(M tensor_Q M) tensor_Q Q[h]/h^N`, which verifies the stated coproduct
target after inverse limit. The comparison and inverse remain differential
coalgebra maps with unchanged Taylor components; h is not a covert
length-dependent rescaling. The old constant-coefficient infinite word
family is still excluded, and h=1 is not a continuous specialization.

Six coherence tests independently passed in58.291s before the parser-only
repairs: complete dimension3
binary225 and ternary3375 bases, dimension4 binary961, both comparison and
inverse directions,72 polynomial monomials,336 face checks,247 cone basis
checks through dimension6, strict units, mixed facets, higher-arity fixtures,
and adic jets. These are corroboration, not the quantifier justification.

The review found one real input-boundary bug: `adic_jet(1,[{(2,):0.1}],1)`
silently converted the float into its large dyadic Fraction, while an empty
word could retain the float. The author repaired `bar_map` and
`bar_differential` to use the existing exact-rational parser and added a
hostile test. Independent postpatch checks reject float, bool and complex
coefficients in both empty and nonempty words, across both bar operations
and adic jets (18 rejections). This changes validation, not the mathematics.
A further minor guard note was sent: an invalid dimension with entirely
empty word dictionaries must be checked at the adic entry point, since no
word-level validator is then reached. The author repaired that omission
and added explicit dictionary and Boolean-direction guards. A final
independent run rejected all31 hostile cases (the18 coefficient cases,
nine empty-dictionary dimension cases, and four container/direction cases),
while retaining the valid empty jet. The author also reports a second full
six-test run in57.949s after the coefficient-parser repair; this last full
run is author-reported, not an additional independent review run.

No mathematical blocker remains in either reviewed packet. All promotions,
cross-lane substitutions, atlas integration, and commits remain the main
agent's responsibility. Neither packet proves a universal Hodge statement,
an integral Chow basis for Lambda, or a geometric partial-cochain adapter.
