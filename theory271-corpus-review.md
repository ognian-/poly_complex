# Theory271 — source challenge, odd support quotient, and global detector

Advisory post-blind exact-source/surprise packet. Baseline
`5ae54e5242d25db93bb6edf98750a9483f1044e6`; `automatic_promotions = 0`.
The blind JSON was frozen at
`469d74fea27b166a400cc54b2f04b2249737594887cbc32a45bb9b9934579168`
before any source exposure. Four independent receiver questions were then
frozen at
`1f495031a8a086eae59833fd7879099183161eeabb7dd549c28837aff7823363`
before seeing any new search ranker implementation or results. Their questions
use mathematical inputs/guards, not literal atlas IDs or expected retrieval
labels. No corpus download, extraction, rewrite or global-record edit occurred.

The source lane initially worked independently from the main local equations.
The main agent subsequently supplied its evolving line-interior calculation
and then the deck-transformation argument. Section 4 checks that supplied
proposal; it does not claim independent discovery of the deck argument.

## 1. Exact source and scope

Read in place: del Angel–Doran–Iyer–Kerr–Lewis–Müller-Stach–Patel,
*Specialization of cycles and the K-theory elevator*, arXiv:1704.04779v2,
`../poly-assist/sources/arxiv/1704.04779v2/source/Kelevator082418.tex`.
The TeX digest is
`2dc32cb203c499ef7980fe3d6a63c224b310dfef37998b18f5b506fcf65b909e`;
the archive digest is
`8477ec03d5944657006acb118aba737538c2ce7b38f2bda60ce3dce6da3f13f3`.
Read source lines 870–1045 (localization, specialization, proper/flat
functoriality and the two different descent spectral sequences), 1320–1448
(examples and the SNC motivic/Deligne complexes), and 1448–1710
(admissibility, limits, `limThm`, and its proof). The inherited Theory269
model and Theory270 final Hodge proof were read, together with the older
reciprocal and line-chart formulas needed for the proposal check.

The source supplies rational-coefficient comparison mechanisms; it does not
enumerate this octic's surfaces or prove that a local odd component survives
in the whole central fibre. Its proper specialization proposition retains
regular total spaces after the following remark drops relative smoothness.
Its Chow-cohomology covariance has a smooth-target guard. Neither statement
allows arbitrary motivic pushforward onto the singular coarse octic.

## 2. A stronger existing detector, without an exceptional enumeration

Let `Xi_U` be the same named punctured higher cycle and `beta'=partial Xi_U`
on the smooth-total Theory269 model. Retain the inherited nonzero admissible
singularity from Theory266. In the notation of `limThm(a)`, use `p=3`,
`r=1`, total dimension `d=5`. The theorem says zero cohomological residue
implies zero singularity. Contraposition gives directly

    Res(cl(Xi_U)) != 0.

This is already implicit in the Theory270 source argument; it is not a new
exceptional-cycle computation. Naturality of the higher cycle class with
localization identifies this residue with the ordinary cycle class of
`beta'`. A convention-safe target is the support-cohomology receiver

    H^6_(Y')(X', Q(3)).

Its underlying rational Borel–Moore receiver is degree four on `Y'`.
With standard duality conventions the twist is `Q(3-5)=Q(-2)`; one should
not copy a compressed source homology notation while dropping this cycle
class convention. Thus the inherited inputs imply a nonzero *global*
degree-four cycle class, not merely nonzero rational Chow class.

This gives a falsifier for proposed representatives: their image must reach
this same global residue. A class supported on an exceptional component may
be nonzero there and zero after inclusion. Conversely the residue does not
identify which component or stratum carries it. There is no automatic lift
of the global detector to a preferred local summand. A rational global
linear functional detecting the nonzero class exists by finite-dimensional
duality, but no explicit such functional or intersection number is produced
in this packet.

The same source excludes the naive extension route for `Xi_U`: a class in
`CH^3(X',1)_Q` restricting to it would have zero localization boundary and
zero residue. The elevator construction for extendible higher cycles cannot
simply be applied to this nonextendible class.

## 3. The correct odd quotient for exceptional strata

Write `Y'=union Y_i` for its SNC components and suppose, as on the actual
exceptional-divisor locus, `E` is a union of some of these components. Let

    C_0(Y') = direct_sum_i CH_2(Y_i)_Q,
    C_1(Y') = direct_sum_(i<j) CH_2(Y_i intersect Y_j)_Q,

with `d` the difference of the two proper pushforwards. Then

    C_1(Y') --d--> C_0(Y') --> CH_2(Y')_Q --> 0

is exact. This particular right-exact Chow presentation has an elementary
proof: every integral surface lies in some component; every rational
equivalence comes from a rational function on an integral threefold, which
also lies in some component; different choices for a surface contained in
several components differ by a pairwise-intersection transfer. This proves
the cokernel claim without assuming a whole higher-Chow descent sequence
degenerates. The same proof applies to `E`.

Embed `C_0(E)` as its direct summand in `C_0(Y')`. The actual supported image
is therefore

    im(CH_2(E)_Q -> CH_2(Y')_Q)
      = C_0(E) / (C_0(E) intersect im(d)).

Using the actual proper-support exact sequence from Theory269, this is
`ker(pi_*:CH_2(Y')_Q -> CH_2(Y)_Q)`. It is generally *not* enough to divide
only by relations internal to `E`: a combination of intersections involving
nonexceptional components may vanish in their summands and still impose a
relation in `C_0(E)`.

The first-plane involution preserves the model, `E`, and all maps. Over `Q`,
the projector `e^-=(1-tau_*)/2` is exact. Consequently the odd supported
quotient is exactly

    C_0(E)^- / (C_0(E) intersect im(d))^-
      = ker(pi_*)^-.

Component permutations require the corresponding orientation signs in
`C_1`; writing an unlabelled incidence matrix loses this action. The
nonzero `beta'` lives in this quotient, but the argument does not enumerate
a preimage in `C_0(E)^-`. Proper push to the coarse fibre annihilates this
entire quotient, so that push cannot itself detect the nonzero odd class.

A narrower closed support `Z` need not be a union of the full SNC components.
For it retain `im(CH_2(Z)_Q -> CH_2(Y')_Q)` directly, or use a separately
justified proper component presentation. Do not reuse the displayed `C_0(E)`
description without checking its new geometry.

This homological presentation is different from the source's Chow
*cohomology* double complex. A motivic total cocycle at `p=2,r=0` has pieces
in `Z^2_#(Y'^[ell],ell)`, with Bloch boundaries cancelled by alternating
restrictions. A tuple of surface classes in `C_0(E)` is not that cocycle.
The source's nodal example degenerates for a special difference-of-pullbacks
reason; no such degeneration is proved for this octic. A dual-complex
cycle or odd component orbit is not a substitute for the missing corrections.

## 4. Challenge to the supplied deck-transformation support argument

The following is an independent check of the main agent's supplied proposal,
not an atlas admission. On the line-interior open retain `x1=1`,
`x4=eta != 0`, and `x0 x3 != 0`. The actual quotient coordinates give
`X=c x0/z^2`, `X'=c x3 eta/w^2`, `c^4=2`, and `r=R^2`.
The reciprocal graph identity `XX'=1/r` therefore gives exactly

    F = z^2 w^2 - c^2 R^2 x0 x3 eta = 0.

The deck transformation `delta:(R,t,x)->(iR,t,x)` preserves `R^8`, sends
`r` to `-r`, and changes the sign in `X'=1/(rX)` while leaving
`Y'=iY/(r^2X^4)` unchanged. Thus it carries the unsigned graph to its
first-factor involution translate. This is an equality for the actual
generic correspondence, not just its cohomology class.

For the line weighted blowup of weights `(4,4,1,1,1)`, use any uniformizing
chart and write `z=e zhat`, `w=e what`, `R=e rhat`. The strict closure of
the generic graph satisfies, after cancelling `e^2` on its dense generic
locus,

    e^2 zhat^2 what^2 = c^2 rhat^2 x0 x3 eta.

This is a necessary equation of the closure; it need not be its full
defining ideal. Because `x0 x3 eta` is a unit, `e=0` implies `rhat=0`
set-theoretically. This suffices to locate the support of every boundary
cycle component. It applies on the `z,w` charts and the `U,V` quotient
covers; the `R` chart has `rhat=1`, so has no exceptional graph support.
On the quotient covers `delta` fixes the chosen `U`- or `V`-root, `zhat`,
`what`, and the line parameter, multiplying only `rhat` by `i`. It commutes
with the finite quotient action and fixes `rhat=0` pointwise downstairs.
The nonexceptional strict-central locus is fixed as well.

In particular this support argument divides by neither `1+a^8` nor
`1+eta^8`. Their special roots are not omitted and cannot create a
counterexample to this *support* conclusion. A leading-equation calculation
that did divide by either factor would instead need saturation/flatness and
special-locus checks; it could not be used alone to exclude extra components.

The weighted centers are stable under `delta`; their normalized blowups
therefore carry the action. Normalization of the graph closure and divisor
multiplicities are transported by the resulting isomorphism. Replacing the
base function by `iR` or `R/i` does not change any divisorial valuation.
Since the boundary support is fixed pointwise, its unsigned boundary cycle
is fixed, including multiplicities. The odd boundary consequently vanishes
on this intermediate line model.

The last toric repair is different: its exceptional divisors over the
`U,V` quotient sections need not be fixed pointwise. The map is an
isomorphism off those sections. Thus, provided the main's model comparison
is the stated one, localization puts the final odd boundary in the image
of the union of their preimages and the eight endpoint preimages. There
are two quotient sections per sixteen lines; taking their closures also
keeps their endpoint incidences. This is a valid *candidate narrowed
support*, not an endpoint-only assertion, a surface enumeration, or a
proof that any individual toric sector survives globally.

The global residue from Section 2 must still survive from this candidate
support. That compatibility is a useful independent stress test on a
future explicit boundary calculation.

## 5. Bounded outcome and remaining inputs

Source-scoped facts and their guards are verified at the pinned TeX.
The odd Chow quotient has a direct rational-equivalence proof. The source
detector is a consequence of inherited same-cycle admissibility and
nonzero singularity, not a fresh proof of those inputs. The deck argument
is an independently checked version of a proposal supplied after question
freeze; its authoritative integration remains with the main agent.

Missing: an enumerated boundary with actual surface multiplicities on the
final model, all relations needed for its inclusion into the whole central
fibre, an explicit global residue/pairing calculation, and any support-valued
or relative motivic total cocycle. No Hodge hard gate is discharged. The
four independent questions are a pre-ranker probe deck, not four new
mathematical families or successes. No source or authoritative repository
manifest was changed.
