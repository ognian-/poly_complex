# Theory272 — exact-source and orthogonal-surprise review

Advisory post-blind packet, written only after main acknowledged the freeze of
`theory272-blind-halo.json`. The mirror was read-only; no download or corpus
mutation occurred. Source authority and proposed receiver transfer are separate.
`automatic_promotions = 0`.

## 1. The inherited higher-cycle detector remains correctly scoped

Re-read del Angel–Doran–Kerr–Lewis–Iyer–Müller-Stach–Patel,
*Specialization of cycles and the K-theory elevator*, arXiv:1704.04779v2,
mirrored `Kelevator082418.tex`, exact setup at lines 312–321, 1342–1359 and
1575–1631, and the complete `limThm` statement/proof at lines 1632–1701.
The source uses rational coefficients, a proper dominant map from a smooth
total space to a smooth curve, smooth punctured family, an actual higher
cycle, and its admissible higher normal function. Part (a) states that zero
cohomological residue implies zero singularity. There is no `p >= d` guard
on this implication. Here `d` is the dimension of the total space.

For the inherited octic receiver, `d=5,p=3,r=1`, so the residue has
Borel–Moore degree `2(d-p)+r-1=4`. If the actual Chow boundary vanished,
localization would extend the same higher cycle across the central fibre;
its class would then have zero residue. Part (a), followed by the inherited
nonzero nearby singularity detector, gives the contradiction already used
in Theory270. It says nothing about individual endpoint surface coefficients,
their independence, or a full motivic stratum cocycle. A new explicit surface
formula must still identify the **same** boundary before using this detector.
Part (b)'s zero-singularity limit formula is not substituted for part (a).

## 2. A 2026 surprise: enlarge the observations before declaring detection

Wave36's pinned RSS candidate `2609.28945v1` led to the already mirrored
source of Beren Sanders, *The Serre–Grothendieck Finiteness Theorem for the
cohomology of coherent sheaves*. Read `thm:main`, the hostile
`exa:no-reflect`, the proof of `thm:proper-pseudo`, `lem:whatever-twist`, and
the main-body statement/proof (lines 485–535 and 847–991).

The exact source theorem concerns a finite-type separated morphism of
noetherian schemes. Properness is equivalent to preservation of
pseudo-coherent complexes by derived pushforward, and to the characterization
of pseudo-coherence by pushforward after tensoring with **all perfect
complexes**. It is not a theorem about arbitrary solid categories, perfection,
dualizability, or tensor/limit exchange. In the noetherian receiver,
pseudo-coherent means bounded-above coherent cohomology, not finite amplitude.

The hostile example is concrete: for `f:P1_k -> Spec(k)`, derived global
sections annihilate `O(-1)`. An unbounded direct sum of its shifts is likewise
annihilated while failing pseudo-coherence. Thus a lossy observer does not
reflect finiteness merely because the map is proper. Twists matter.

### Independently reconstructed two-probe pilot

There is a very small exact consequence in the **scheme** receiver. For
`A in D_qc(P1_k)`, the two observations

    RΓ(A), RΓ(A(-1))

jointly detect zero. On `P1 x P1`, with projections `p,q`, use the actual
diagonal resolution

    0 -> O(-1) external-tensor O(-1) -> O -> O_Delta -> 0.

Tensor with `p* A` and apply `Rq_*`. Projection formula and flat base change
give a triangle

    RΓ(A(-1)) tensor O(-1) -> RΓ(A) tensor O -> A -> .

Both zero observations therefore imply `A=0`. This is a complete local
argument, including the native reconstruction triangle, not an inference
from a finite observer sample. The control `A=O(-1)` has first observation
zero but second `RΓ(O(-2))=k[-1]` nonzero. The diagonal equation
`x0*y1-x1*y0` has bidegree `(1,1)` and is a non-zero-divisor, supplying the
displayed resolution; ordinary cohomology of line bundles on `P1` gives
the control.

This pilot is a candidate mechanism for the independently frozen completion
detector question: a proof-bearing family of twisted observations can detect
what one observer kills. **No adapter to the solid completion defect is
supplied.** Such an adapter would require the actual native probe family,
comparison functors, and a reconstruction or joint-detection theorem in that
receiver. The `P1` triangle cannot be transported by naming the same pattern.

## 3. Bounded conclusions and remaining debt

The exact historical source supports only the inherited global nonvanishing
detector after same-cycle identification. The 2026 source supplies a guarded
detector/reconstruction mechanism and a hostile observer counterexample in a
different native receiver. The two-probe pilot is independently reconstructed;
the broad properness theorem remains source-scoped, not a new local proof of
all its foundations. No standing benchmark obligation is discharged and no
atlas, grammar, default or corpus file is changed. Main adjudicates any use.
