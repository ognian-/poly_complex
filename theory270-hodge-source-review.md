# Theory270 — exact-source challenge and exceptional-support reopening

Advisory exact-source reader, rotated after the blind packet was frozen at
JSON SHA256 `9493e3ba5cd27201941ce42d131f43796db7189e17f7807b6ebba2974c89afaf`.
Baseline `7aec3ae1f505b951c3fca1d8a63b52b3f71a7b2b`.
`automatic_promotions = 0`. The mirrored sources were read in place; no
downloads, extraction, or corpus writes occurred.

## Exact sources and their authority

The companion JSON pins all three TeX files and archives.

1. Del Angel–Doran–Iyer–Kerr–Lewis–Muller-Stach–Patel,
   *Specialization of cycles and the K-theory elevator*,
   [arXiv:1704.04779v2](https://arxiv.org/abs/1704.04779v2), mirrored
   `Kelevator082418.tex`. Sections read: introduction 312–349; cubical
   cycle definition 442–489; specialization 873–1040; motivic/Deligne
   double complexes 1346–1438; normal functions and `limThm` 1438–1705.
2. Sasaki, *Limits and Singularities of Normal Functions*,
   [arXiv:1809.05633](https://arxiv.org/abs/1809.05633), mirrored
   `Limits_and_Singularities_of_Normal_Functions.tex`, lines 380–500.
   The mirror does not certify a v-number; none is invented.
3. Kerr–Lewis–Muller-Stach, *The Abel-Jacobi map for higher Chow groups*,
   [arXiv:math/0409116v1](https://arxiv.org/abs/math/0409116v1), mirrored
   `AJKLM.tex`, lines 950–1035, 1054–1080, 1090–1140. The `n=1` current
   is logarithmic, and the regulator is constructed as a chain map with
   product compatibility. Rational authority only is used here; the older
   broad integral moving assertion is not promoted.

The source does not compute the named octic, its finite-flat degrees,
involution, cone cycles, or exceptional support. Those are receiver-local
arguments, not consequences of source proximity.

## Functoriality: do not overstate the smoothness scope

The elevator's `Sp` proposition, lines 902–959, proves proper and flat
compatibility for regular total schemes. Its following remark drops
relative smoothness, retaining smooth generic fibres; it does not authorize
replacement of the regular total scheme by the singular original octic.
The proposition's proof uses proper compatibility of the localization
boundary and the projection formula.

For the present singular receiver the sufficient argument is more direct.
Pull the actual graph along Theory264's finite locally free product map;
it stays flat over the base. Close the actual unit graph, and use the
`0-minus-infinity` face convention. Flat pullback preserves the lengths of
the face cycle, and proper pushforward of each face is its field degree
times its image, or zero on dimension drop. These operations applied to
the cubical unit graph give precisely the required boundary square, without
an intersection ring on the singular octic. This is a local reconstruction
for the supplied cycle, not a new general localization theorem.

The ordinary cycle identities were checked in the live primary Stacks
pages on 2026-09-25: [proper pushforward, 02R3](https://stacks.math.columbia.edu/tag/02R3),
[proper-flat base change and degree formula, 02RF](https://stacks.math.columbia.edu/tag/02RF),
and [general-scheme Chow localization, 02RX](https://stacks.math.columbia.edu/tag/02RX).
These are tag/date locators, not immutable source-version hashes.

## A stronger source-conditioned consequence: the resolved class is nonzero

The candidate coarse calculation yields `beta_X=0`; Theory269 gives
`beta' in im(CH_2(E)_Q -> CH_2(Y')_Q)`. This does not by itself determine
`beta'`. However the now-available smooth total model permits the following
independent inference from the inherited nearby detector.

Retain the exact punctured higher cycle `Xi_U` and Theory266's nonzero
admissible Kummer singularity. Work on the smooth projective-over-the-base
Theory269 total model `X'`, shrinking around the central fibre as necessary.
If `beta'=partial Xi_U` were zero, higher-Chow localization would provide
an extension `Xi_ext in CH^3(X',1)_Q`. Its higher cycle class restricts to
the class of `Xi_U`. Consequently the cohomological residue of that class
would vanish by the cohomological localization sequence.

The elevator's theorem `limThm(a)`, lines 1632–1652, states that zero
cohomological residue implies zero singularity for the associated higher
admissible normal function. Apply it with `p=3`, higher degree `r=1`, and
total dimension `d=5` (fibre dimension four). Its ambient hypotheses are a
proper dominant morphism of smooth complex quasi-projective varieties,
smooth over the punctured base, and the supplied higher cycle/admissibility
data. Theory269 and the inherited Theory266 cycle supply those hypotheses.
There is no `p >= fibre dimension` requirement in this theorem.

The conclusion would contradict Theory266's nonzero singularity. Therefore,
conditional on retaining those already-adjudicated inputs,

    0 != beta' in im(CH_2(E)_Q -> CH_2(Y')_Q),
    pi_* beta' = 0, and beta' restricts to zero on Y' minus E.

This is a source-conditioned, receiver-local deduction, not a computation
of exceptional components or a kernel-checked theorem. It uses only the
one-way implication of `limThm(a)`, by contraposition; it does not invent
its converse. A full extension of `Xi_U` to the smooth total model is now
excluded, while an extension in homological higher Chow on the singular
coarse total space is not excluded. The ambient distinction is essential.

Sasaki's `Zucker` theorem supports admissibility without a dimension guard.
His later `cd for sing` proposition requires `n >= p` or `p >= d` with
`d` the fibre dimension. Neither holds at `(p,n,d)=(3,1,4)`, so that later
proposition must not be used to shortcut this argument.

## Orthogonal reopening: exactly what a motivic refinement would need

The elevator, lines 974–1038, distinguishes homological Chow from Chow
cohomology defined through a smooth proper hyperresolution. The comparison
`theta` forgets higher simplicial information and may have a kernel.
This does not identify the present boundary with a nonzero element of that
kernel. In particular, its easy `Y times nodal rational curve` example has
a vanishing difference of the two restriction maps; the octic has no such
proved two-column degeneration.

A concrete next construction would choose the actual central SNC strata
`Y'^[ell]` (or a compatible smooth proper hyperresolution of the coarse
`Y`), specify the specialization of a chosen closure of the ordinary
codimension-two cycle `A`, and produce a total cocycle. At `p=2,r=0` its
pieces have types

    a_ell in Z^2_#(Y'^[ell], ell),

with every Bloch boundary cancelled by the alternating restriction of the
preceding piece. One must then give a detector or compute the relevant
spectral-sequence edge class. A dual-complex cycle, a homological support
class, or the number of exceptional components is not this total cocycle.

For `Xi_U` itself, the standard elevator route requiring extension to
`CH^3(X',1)` is obstructed by the nonzero `beta'` just detected. A relative
or support-valued motivic construction would therefore need a named
localization/cone complex and explicit correction data, not an assertion
that the same cycle extends. Moreover the elevator's stated proper
covariance for Chow cohomology has a smooth-target guard; arbitrary push
from `Y'` to the singular coarse `Y` is not supplied. A compatible map of
the relevant double complexes is another exact missing input.

These are reopening conditions and concrete types, not newly constructed
hypercover classes. No standing Hodge gate is discharged, and no atlas or
grammar change is authorized by this packet.
