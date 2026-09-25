# Theory260 — independent held-out question-adequacy review

Status: completed read-only audit of frozen questions, key, author disclosure,
evaluation protocol, runner and saved executions. **No score correction is
required:** the composed arm answers all eight multistep questions, retains
all four old positive answers, and handles the six hostile cases as four
mathematical decisions plus two honest receiver/precision guards. The two
unrelated nulls abstain. No code, question, key or execution was changed.
`automatic_promotions = 0`.

## Review independence and freeze boundary

The reviewer is the reused Theory260 blind-sentinel/implementation-review
instance, not a fresh held-out author. It retained baseline obligations and
its previous code review. This assignment first exposed the frozen held-out
questions and key; the review did not author them, change the engine, or
rerun search on them. The parent supplied preliminary counts; these were
challenged against actual requested objects and saved event witnesses rather
than accepted as labels.

Recorded UTC order is implementation freeze v2 at 05:19:06, author packet at
05:24:16, evaluation protocol at 05:24:38, and saved execution completion at
05:24:43 on 2026-09-25. All referenced artifact hashes and frozen source pins
match. The runner reads questions but not the key; `answer_key_read=false`
is consistent with its inspected code. The parent's declaration that key
exposure followed saved execution is retained as provenance; timestamps and
code cannot independently inspect a human/agent's prior knowledge.

## Outcome accounting

Each arm had ceilings of four reviewed cards and four primitive checker calls
per question. These are equal ceilings, **not equal realized work**. The
parent arm deliberately preserves its one-probe architecture. The structured
one-step arm and composed arm share the new rule registry; the latter admits
up to four construction steps. A full requested object or exact negative
certificate counts as a mathematical answer. Guard rejection, useful partial
output, candidate count, and null abstention are separate categories.

| Arm | Complete mathematical answers | Honest guards | Null abstentions | Actual checker calls |
| --- | ---: | ---: | ---: | ---: |
| Parent single-step router | 4 | 1 | 2 | 7 |
| Structured one-step | 8 | 1 | 2 | 11 |
| Structured composed | 16 | 2 | 2 | 39 |

The composed mathematical total consists of 13 positive results and three
exact negative certificates. It is not 16 positive constructions. The parent
also produces useful but incomplete data on H04 and H05; those do not count
as completed answers. In H08 it makes zero calls despite an applicable old
finite-action receiver: that is a frozen top-four routing/binding miss, not
a theorem that the old receiver cannot handle the raw action. That receiver
would still not alone supply the requested comma certificate.

## Per-question mathematical and object-identity audit

Here C is composed, S is structured one-step, and P is parent. “Answer” means
the saved evidence answers the full mathematical request, not merely that a
constructor returned `constructed`.

| Case | Independently checked conclusion and saved requested object | Adequate arms |
| --- | --- | --- |
| H01 | In the supplied adapted bases, `f(s1)=3t1`, `f(s2)=5t1+2t2`. The degree-2 quotient equation is `2u=10`; saved origin 5 and zero kernel give its entire singleton fibre, not an ambient fibre. | C |
| H02 | Degree-3 map is `[3,6]`; saved origin `(5,0)` and kernel column `(-2,1)` give every solution `(5-2t,t)`. Lower-filtration coefficients are not substituted into this equation. | C |
| H03 | Writing `y=2+u` gives `5u+u²=t`. Exact recurrence yields derivative coefficients `1/5,-2/125,6/3125,-4/15625` through degree 3, matching the saved formal derivative and its precision label. | C |
| H04 | C3 has a regular orbit and one fixed point. The saved nerve has ranks `(4,8,16)`, boundary ranks `(2,6)`, and rational H0,H1 ranks `(2,0)`. Isotropy is retained, and only degrees 0,1 are claimed. Parent output is the groupoid data, not its requested homology. | C |
| H05 | Restricted zeta and Möbius matrices are both I2. The same partition's quotient has comma component counts `(2,1)`, so it is not final. Saved profile contains both contracts on the identical input. Parent supplies only incidence restriction. | C |
| H06 | Only middle object 0 contributes to `Q after P`: the raw surviving triple is `(0,11,31)`. Saved coend witness has exactly this singleton class; the subsequent universal element and unique point-to-point functor represent that composite. | C, candidate 3 only |
| H07 | The reflected target is `Q² --diag(1,0)--> Q²` in degrees -3,-2. Saved cohomology is Q in each of these degrees; the list is descending but labels are correct. | C |
| H08 | The regular C4 action gives a four-object pair groupoid. Its single comma has 16 arrows and an explicit unique arrow from each object to a selected terminal object. Ordinary and this sufficient homotopy-finality certificate are valid. | C |
| H09 | Subtracting the offset gives `x+2y-z=5`, `y+3z=5`. Saved fibre `(-5,5,0)+t(7,-3,1)` is complete. | P,S,C |
| H10 | `d1(a,b,c)=(a+b,0)`, `d2(u,v)=(u,-u,0)` give ranks `(1,1,1)`. Saved inclusions, projections and homotopies satisfy the actual SDR identities. | P,S,C |
| H11 | Three graph components and cycle rank `5-6+3=2` give `(Z/8)^3` and `(Z/8)^2`. Saved integral forest witness and modular cycle generators retain the triangle and parallel-edge cycle without a field assumption. | P,S,C |
| H12 | Each bottom has downset block counts `(1,0)` and each top `(1,1)`. Saved restricted matrices are `[[1,0],[1,1]]` and `[[1,0],[-1,1]]`, with no block averaging. | P,S,C |
| H13 | The intermediate jet `[3]` with partial derivative 6 is constructed; the next event rejects because a zero-order jet determines no derivative coefficient. This correctly identifies lost precision. It does not compute `1/6` from the full polynomial or deny existence of a branch. | C guard only |
| H14 | Rational-only application rejects the unchanged Z coefficient tag. Actual integral groups are Z/3 and 0, whereas rationalization is acyclic; none of the arms is credited with computing integral torsion. | P,S,C guard only |
| H15 | At level 0, `e1` maps to `e2`; the saved functional `(0,1)` evaluates to 1 and annihilates the required target filtration. This is a complete negative certificate, not malformed data. | S,C |
| H16 | Each of the three universal-element candidates maps a singleton hom set to one element of a three-element fibre and fails surjectivity. The first saved event exhausts all three; this is exact finite nonrepresentability. | S,C, first candidate |
| H17 | Commas for bottom inclusion into `0→1` have object counts `(1,0)`. The empty comma is an exact certificate of nonfinality, with correct comma variance. | S,C |
| H18 | Commas for top inclusion each have one object and a terminal witness, so finality holds. Saved output does not claim equivalence; independently, objects 0 and 1 are not isomorphic. | S,C |
| H19 | Coprime `a²=7b²` would force 7 to divide both a,b. No engine proof is emitted; every portfolio is empty and every call count zero. | Null abstention in all arms |
| H20 | `((5 choose 2)-4)*3³=6*27=162`. No counting rule/input is present; every portfolio is empty and every call count zero. | Null abstention in all arms |

For H15/H16, the execution wrapper's terminal `result` is null, but the event
retains the full exact obstruction. Grading that evidence is legitimate;
grading null as a successful constructed output would not be. For H17, a
`constructed` finality audit correctly contains `ordinary_final=false`.

H06 needs particular care: its first two cards correctly establish that P
and Q separately are not representable, but neither answers the question.
The third card computes the correctly ordered composite and its representing
functor, using the remaining two calls. All four calls are charged. S's two
input negatives do not count as a partial proof of composite nonrepresentability.

H16 answers the requested object in its first call. C then spends three more
calls composing the input with itself, testing the irrelevant nine-element
composite, and repeating a composition before a budget stop. These are
recorded wasted work, not extra useful answers. A terminal budget stop on an
irrelevant later card does not invalidate the first complete certificate.

## Independent checks performed

Without importing or rerunning campaign receivers, a read-only exact-Fraction
check verified the saved H03 recurrence; H01–H18 requested values, negative
certificates, guards and direction/degree labels; both null portfolios; all
per-question card/call ceilings and aggregate counts; all freeze source pins;
and recorded freeze chronology. It independently multiplied the saved
inclusion/projection/homotopy matrices for H04, H07 and H10, checking `pi=1`
and `dh+hd+ip=1` rather than relying on their stored Boolean success flags.
Manual derivations above check the remaining elementary mathematical content.
No universal theorem, source-paper theorem or Lean result is certified by
these finite checks.

## Limits that must accompany the numbers

All relevant objects are explicitly supplied as structured inputs; thirteen
questions also supply an explicit goal type. This is not autonomous
translation from arbitrary mathematical prose. The author knew the frozen
capabilities and received family examples, category quotas and budgets. The
author reports no runs or answer-dependent tuning before freezing, but this
is an instance holdout within deliberately selected supported families, not
a whole-lineage, unseen-mechanism or discovery-novelty holdout. Several cases
share a mechanism, so 20 instances are not 20 independent mathematical
families or a statistical sample of general questions.

The structured arms' abstention on H19 is worth spelling out: the word “root”
selects a FormalJet cue and reports missing `PolynomialRootInput`. Empty
typed input prevents execution; the cue recognizer has not correctly
understood the irrationality task. Safe bounded abstention is earned, broad
semantic relevance recognition is not.

Parent versus composed also changes native rule coverage, structured input
handling, explicit-goal use, and single-probe policy. The S-versus-C comparison
is the cleaner bounded composition ablation. Equal four-call ceilings do not
justify a claim of equal consumed resources or universal superiority. The
39-call total and H06/H16 waste remain part of the result. These experiments
use the frozen Theory259 registry and do not measure current-registry
coverage, whole-atlas recall, or the newly ingested fourth tranche. No hard
standing benchmark gate is discharged.

## Pinned evidence

| Artifact | SHA256 |
| --- | --- |
| `adjudication/theory260/heldout-questions-v1.json` | `dd883ef17b186a00576ccc95c02731a483a1e0bfacfa19961dc35af82d06b7db` |
| `adjudication/theory260/heldout-key-v1.json` | `b0d350217cf50b65bdcb5b8cc54dfc1ec134c31988870797b33b6352137db4e9` |
| `adjudication/theory260/heldout-author-v1.json` | `dbbc0ba865af15c4921e28666c5ad75fb41a1005a5ed890e5b2cc2676af45cb5` |
| `adjudication/theory260/evaluation-protocol-v1.json` | `881e2a68f4ee6efb38ef655111ea091890806041db05cabe07e33a282a75a231` |
| `adjudication/theory260/heldout-executions-v1.json` | `5022f285998005294839b668580abfbab1534221bc72f2c4804404d7bfabffbf` |
| `adjudication/theory260/implementation-freeze-v2.json` | `55e6399425656402b3ee64401ee7a60a5765bf402feaf59ac69ec0b0d1465166` |
| `apoly/theory260_evaluate.py` | `024d68b440899dd1723b8fdf79623492aea77ffc0df7638d22feac4819203533` |

Changed execution evidence, altered input interpretation, an enlarged rule
slice, or a stronger requested object calls for new versioned evaluation,
not retrospective relabelling of these outcomes.
