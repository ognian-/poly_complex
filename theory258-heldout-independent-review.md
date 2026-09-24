# Theory258 — independent source-deep held-out card review

The frozen interpretation arm found a directly applicable mathematical
mechanism on **8 of 12 questions**, compared with **5/12** for global metadata
and **2/12** for reviewed-role retrieval. This is a gain in mechanism coverage,
not universal semantic success: **31 of its 47 returned cards are false
contacts**. Including targeted guard-only partials, metadata covers 10/12
questions and interpretations cover 9/12.

All **143 returned cards** were graded individually against their actual
source records and relevant native arguments. The complete per-card reasons,
source addresses, ranks, and independent mathematical controls are frozen in
[the review receipt](adjudication/theory258/heldout-review-v1.json). All 53
distinct directly cited source-file hashes match the frozen search output.
No key or main answer document was read for this review, no search or
implementation was tuned, and no constructor was executed by the reviewers.

## Scope, independence, and grading

The search-output SHA256 is
`9bbee99d47f9363d8c9445f329b5e942442371d981a6e2fd3571abc2cdee00da`.
The public question-deck SHA256 is
`9dc6bea4501aaaf3d5b9a56cc5edd4983d1b23a1ea678d7002b82a318d54c529`.
The constructor-lane reviewer graded Q01–Q06; a fresh bounded reader graded
Q07–Q09 and independently integrated a second bounded reader's Q10–Q12 packet.
All readers withheld the key and main answers. Integration preserves exact
source/receiver distinctions, rather than promoting agreement among readers.

Grades mean:

- **M — mechanism:** a source-backed construction or obstruction argument
  directly applicable to the supplied mathematical receiver. This does not
  mean that a retrieved card executed.
- **P — partial:** a specifically relevant missing-input guard or narrower
  mathematical result, with its comparison debt retained.
- **F — false contact:** thematic, lexical, numerical, or wrong-receiver
  proximity without the requested mechanism.

Generic caution alone is not mechanism credit. Open residuals can receive
partial credit when they name the actual missing native input. Repeated
residuals and companion routes are not independent mathematical families.
A native source's own proved result is not recertified for a different
receiver merely because the card mentions similar words.

## Coverage and yield are different denominators

| Arm | Returned cards | M | P | F | Questions with M | Questions with M or P |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Global metadata | 48 | 7 | 11 | 30 | 5/12 | 10/12 |
| Reviewed roles | 48 | 2 | 16 | 30 | 2/12 | 6/12 |
| Interpretations | 47 | 12 | 4 | 31 | 8/12 | 9/12 |

The cap was four cards per question per arm; Q08's interpretation arm returned
only three. Thus the denominator is **143**, not 144. Mechanism card yield is
7/48, 2/48, and 12/47 respectively. Counting targeted partials gives useful-card
yield 18/48, 18/48, and 16/47. The interpretation arm is better on the strict
mechanism measures, but not on every broader usefulness measure.

Per-question entries below are `M/P/F`; every card remains separately
addressed in the JSON receipt.

| Question | Metadata | Reviewed roles | Interpretations |
| --- | ---: | ---: | ---: |
| Q01 | 0/4/0 | 1/3/0 | 1/1/2 |
| Q02 | 0/0/4 | 0/0/4 | 0/1/3 |
| Q03 | 0/2/2 | 0/0/4 | 1/0/3 |
| Q04 | 0/1/3 | 0/4/0 | 0/0/4 |
| Q05 | 0/1/3 | 0/0/4 | 2/0/2 |
| Q06 | 2/0/2 | 0/4/0 | 0/0/4 |
| Q07 | 0/1/3 | 0/3/1 | 1/1/2 |
| Q08 | 1/1/2 | 0/2/2 | 1/1/1 |
| Q09 | 1/0/3 | 0/0/4 | 3/0/1 |
| Q10 | 2/1/1 | 1/0/3 | 2/0/2 |
| Q11 | 0/0/4 | 0/0/4 | 0/0/4 |
| Q12 | 1/0/3 | 0/0/4 | 1/0/3 |

## What was actually useful

- **Q01:** the reviewed `P2012` cycle-lift source and interpretation
  `T257.affine-lift.v1` give the image-obstruction/kernel-torsor mechanism.
  The supplied rational fibre is
  `(2,0,1)+t(-1,1,-1)`, not a constructed algebraic cycle. The retrieved
  rational SDR is partial only: it would first need an explicit two-term-chain
  encoding and rhs application, not supplied by its raw input schema.
- **Q03:** `T257.totalize.v1` supplies
  `D=dh+(-1)^p dv`. With degree-one order `(1,0),(0,1)`,
  `d0=(2,3)^t` and `d1=(-3,2)`, so the square is zero. This is a
  directly useful source recipe, **not an executable totalization receiver**.
  The metadata hostile-square theorem supplies only a narrower exact check.
- **Q05:** the signed-fold constructor and K3 kernel argument fit the supplied
  path. The edge signs are `(1,-1)`; the kernel generators are
  `v2-v0` and `e0+e1`, with differential 1 and reflection -1 in both
  degrees. No global building action follows. The curvature coordinates of
  the same three-vertex graph are nevertheless false contacts: curvature does
  not determine these signs or chain maps.
- **Q06:** metadata reaches an unusually exact source: the C2 action on
  `{f,a,b}` has stabilizer profile `[2,1,1]`. Restricting to its fixed
  and free components gives the queried isotropy distinction. The source
  TOK03 coarse-singleton/full-faithfulness control is also directly useful.
  The interpretation portfolio misses this receiver.
- **Q07–Q08:** the ordinary finite-graph comparison and product-shift
  obstruction are actual applicable source mathematics. Triangle
  `H1(Z/9)=Z/9` is not perfectoid realization. For the multiplication-by-three
  tower, telescoping gives the nonintegral 3-adic value `-1/8`, a nonzero
  class in `Z3/Z`. The positive surjective-tower card on Q08 receives only
  guard-rejection partial credit; its neighboring obstruction section is not
  silently credited to that different card.
- **Q09:** the valid witnessed relation and functional-descent criterion both
  apply. In F5, `[2]` has witnesses `(1,1),(4,4)`, while `[0]` has
  `(1,4),(4,1)`. The older relational source's false unconditional statement
  about the unsaturated square is explicitly quarantined using Theory257 K1.
- **Q10:** Hall–Farkas gives the strict positive-cone obstruction. The signed
  solution is `(1/4,0,1/2,-1/4,1/2)`; the subset `{0,1}` has Hall
  slack `-1/4`. The incidence-complex card is a useful partial for the
  signed solution, not a positivity certificate.
- **Q12:** the native Theory147 identity and K7 preserve both Schwarz defects:
  `DL=diag(1,0)`, `DR=diag(0,1)`, and
  `0=diag(1,-1)+DR-DL`. Other cards use different meanings of “adjoint,”
  “difference,” or “residual” and are false contacts.

These displayed answers are **independent mathematical controls**, not extra
search successes. They do not turn a failed portfolio into a successful one.

## Hard misses and misleading contacts

**Q02 has no directly retrieved integral-image mechanism.** The rational-SDR
card retains a useful torsion-loss warning, but it does not certify the
integral image `6Z`. The metadata theorem named
`B_target_four_six_factorizations` instead enumerates natural triples
satisfying `2x+2z=4` and `3y+3z=6`. Identical numbers do not identify
that problem with `6c=4`.

**Q04 is a missing-data question, not an invitation to choose a geometry.**
The reviewed-role residuals correctly name the missing off-diagonal response
and native geometric arrow; they are partials, not constructed outputs.
The off-diagonal spectral-jet source gives a narrower warning, with its full
matrix/commutator/gap hypotheses. Hidden Fermat quotients, Pascal valuations,
and building overlaps do not recover the untyped response. Only the supplied
diagonal is known; matrices `[[1,a],[b,1]]` remain undetermined.

**Q11 has zero exact-null coverage in all three arms.** The source
`work2-unit-exchange-generator-census.md` makes a legitimate, nonvacuous
exclusion: four Work2 source species do not supply fourteen specified UX
boundaries. It is not a lexical null answer, but it is also **not** the
empty-exterior-algebra mechanism in Q11. Neither that document nor its
returned card supplies `C3=0` or the zero-column differential argument.
Its broad methodological relevance is recorded separately, not counted as
exact receiver coverage. The actual elementary answer is
`Lambda_Q(empty)=Q` in degree zero only; degree three is zero and its
differential check is vacuous. No nonzero filler follows.

Other source-type collisions are retained in the ledger: a three-logarithm
specialization is not a three-vertex path; a finite trace-fold automorphism
group is not the isotropy of a supplied action category; an addressed
subword-complex link is not a complex-matrix commutator.

## Execution and authority remain separate

The frozen ranking run made **zero constructor calls**. The review made
zero calls. The seven earlier native source-data acceptance cases therefore
do not count as held-out search success.

The root later froze three separate probes in
`adjudication/theory258/heldout-probes-v1.json`: the supplied Q05 signed
path fold, Q09 F5 relation, and Q10 Hall obstruction. Those are distinct,
question-bound execution receipts; this card review does not backfill them
into the zero-execution ranking packet. Q03's useful totalization recipe,
Q01's affine argument, and independent hand-solving of the remaining questions
are not declared native execution.

The deck tests new finite instances and wording with baseline mechanisms
visible; it is not a whole-lineage holdout. Twelve questions, repeated source
families, and guard-only partials do not establish universal semantic
competence or an autonomous discovery rate. The result is narrower and useful:
the source-anchored interpretation layer retrieves more **applicable
mechanisms** at this cap, while many false contacts, several missing receivers,
and all global realization obligations remain.

No atlas authority is promoted by this review. `automatic_promotions=0`.
