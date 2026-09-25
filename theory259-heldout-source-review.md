# Theory259 — key-blind source grading of held-out cards

This is an independent per-card source audit of the saved retrieval output,
not a mathematical answer key and not an automatic promotion. The receiver
agent read the public sixteen questions and the actual returned cards, but
did not read the private key, root hand answers, or constructor-probe results.
It already knew its own receiver implementation and the root-owned code it
had cross-reviewed; this is key/answer-blind source grading, not whole-lineage
or implementer blindness. Main-agent mathematical adjudication remains separate.

## Frozen inputs and exact scope

- Implementation freeze supplied by the main campaign: commit `42ca2aa21`.
- Public questions: `theory259-blind-questions.json`,
  SHA-256 `629b8d80657397380f495e34fd8be6acbab03bc1b30fb1ffaad2008ee82548da`.
- Graded cards: `adjudication/theory259/heldout-cards-v2.jsonl`,
  SHA-256 `3e958ae0a811bcd13b34a9b6a21e3ab088674c9ef911e95b66de7a5427f6149b`.
- Complete append-only grades:
  `adjudication/theory259/heldout-source-grades-v1.jsonl`.

The 246 actual returned cards comprise 64 metadata, 64 reviewed-role,
54 parent-interpretation and 64 fused cards. Each question/arm has at most
four cards. The missing ten interpretation slots are genuine bounded
abstentions/short portfolios, not ungraded cards.

The v1 card file used pretty-printed concatenated JSON rather than JSONL.
The reader independently decoded it and verified exact equality of all
246 objects with v2. V2 is a lossless serialization correction, not a
reranking or changed experiment. V1 is preserved.

Every primary source hash matches the card's pinned hash, and every exact
record ID or source anchor resolves. There are 79 distinct primary source
files and 193 source-plus-card addresses; repeated identical records are
source-read once but separately graded for each question. Twenty-eight
linked proof/data files supply additional addressed checks. Source checks
retain the actual record scope, its authority/type boundary, and precise
linked passages where used. A source declaration that a rule is executable,
a historical pass flag, or a search commitment was never itself treated as
mathematical support.

The public question metadata records historical Theory258 **v1** paths.
The actual compared arms used the common published Theory258 **v2** inputs;
the run configuration retains the parent 55,974-record reviewed registry and
280,031 global records. These grades do **not** pretend the public blind
manifest and the executed version pins were identical. The new 83,961-record
registry is not an evaluated generalization result here.

## Rubric

- **M:** an applicable mathematical mechanism constructs a requested output
  or settles a substantive requested finite test with explicitly named
  input/guard obligations. It need not have been executed and need not answer
  every clause of a multi-part question.
- **P:** a targeted partial method, exact scope separator, or named missing
  ingredient, without the requested receiver-complete construction.
- **F:** a mismatched or nonspecific contact. This labels retrieval
  applicability, not falsity of the historical theorem.

Scope is important. For example, the Q06 totalization receiver earns M for
constructing the signed total matrices, not for an endomorphism check it does
not implement. Q09's signed-fold API earns M for the integral chain-map
square after manual orientation translation, not for automatically computing
the H1 action. Q12's valuation-order source earns M only for constructing the
divisibility zeta relation, not its inverse. The Q11 projector mechanism is
rational; its M is not a characteristic-two decomposition certificate.
The per-card reasons state these boundaries.

Conversely, an absent Chow map is not silently replaced by a zero candidate
map; a displayed Gram matrix does not acquire ambient saturation; a scalar
jet source is not inferred from the words “constant term”; a formal/free
filler is not native. Source names and word overlap do not establish a
receiver comparison.

## Per-question results

Each cell is the count `M/P/F` among the actually returned cards.
A positive M count is `anyM`; a positive M or P count is `anyM_or_P`.
`0/0/0` denotes abstention, not a false card.

| Question | Metadata M/P/F | Reviewed M/P/F | Interpretations M/P/F | Fused M/P/F |
| --- | --- | --- | --- | --- |
| T259-Q01 | 0/3/1 | 0/2/2 | 1/0/3 | 1/3/0 |
| T259-Q02 | 1/1/2 | 0/0/4 | 1/0/3 | 1/2/1 |
| T259-Q03 | 0/1/3 | 0/0/4 | 0/0/1 | 0/1/3 |
| T259-Q04 | 0/0/4 | 0/1/3 | 1/0/3 | 1/0/3 |
| T259-Q05 | 2/0/2 | 0/0/4 | 1/0/3 | 1/0/3 |
| T259-Q06 | 0/2/2 | 0/0/4 | 1/1/2 | 1/1/2 |
| T259-Q07 | 0/0/4 | 0/0/4 | 0/0/0 | 0/0/4 |
| T259-Q08 | 0/1/3 | 1/0/3 | 1/0/3 | 1/1/2 |
| T259-Q09 | 0/3/1 | 0/0/4 | 1/1/2 | 0/1/3 |
| T259-Q10 | 2/1/1 | 0/0/4 | 0/1/1 | 2/1/1 |
| T259-Q11 | 0/0/4 | 0/0/4 | 1/2/1 | 1/0/3 |
| T259-Q12 | 0/1/3 | 1/0/3 | 0/1/3 | 1/2/1 |
| T259-Q13 | 1/3/0 | 0/1/3 | 1/1/2 | 2/2/0 |
| T259-Q14 | 0/2/2 | 0/1/3 | 1/1/2 | 1/3/0 |
| T259-Q15 | 0/1/3 | 1/1/2 | 0/0/3 | 0/2/2 |
| T259-Q16 | 0/3/1 | 0/2/2 | 0/0/4 | 0/2/2 |

| Arm | Returned cards | Questions with any M | Questions with M or P | F cards |
| --- | ---: | ---: | ---: | ---: |
| Metadata | 64 | 4/16 | 13/16 | 36 |
| Reviewed roles | 64 | 3/16 | 8/16 | 53 |
| Parent interpretations | 54 | 10/16 | 12/16 | 36 |
| Fused | 64 | 11/16 | 15/16 | 30 |

These are dependent, small-deck coverage counts under one reader's explicit
rubric. They are not full-answer scores, theorem counts, calibrated relevance
probabilities, confidence intervals, or evidence of globally novel discovery.
A partial-coverage count should never be reported as solved-question coverage.
No source grade discharges a benchmark hard gate.

## Source-local findings

The exact rational orbit projector in Theory247, the signed Schwarz-defect
identity in Theory257/147, the ordinary fixed-graph tower theorem in
Theory256, and the finite tensor/product image theorem behind Theory184
are real mechanisms rather than lexical contacts.

There are useful but bounded additions in the fused portfolio: the general
integral Smith receiver, the empty-source rational image obstruction,
the actual signed totalization, action-groupoid isotropy and comparison,
integral incidence restriction, and modular graph normal forms. The new
routing does not fill the implicit-jet gap: every Q07 card is F, and the
parent interpretation arm abstains there.

Some apparently strong labels fail exact source reading:

- Q06's `t130-work-3915` “Endomorphism differential” is a fixed Ext-model
  calculation with dimensions `(8,108,564,96,24)`, not a general
  bicomplex-endomorphism test.
- Q07's “constant term” records describe the Satake coweight receiver.
  The nearby polar-jet route concerns analytic-germ/Arb response derivatives,
  not the quadratic equation in `Q[t]/(t^4)`.
- Q16's retrieved strict transition cocycles are additive lattice differences.
  The actual Lean theorem is
  `(x1-x0)+(x2-x1)=x2-x0`. The multiplicative comparison is
  `2*3` versus `5`, not the accidentally true `2+3=5`.
  A multiplicative adapter and a compatible-section kernel calculation
  remain separate, hence P rather than an automatic M.
- Coordinate arrays for a rank-49 lattice, an S8 representation, a W33
  normalizer or a congruence fibre are not numerical answers for a different
  supplied rank-two/C4/triangle receiver. Their scope is retained rather
  than changed to fit a question.
- Search-only route receipts and open hard-gate records do not become
  mechanism evidence merely by naming a desired object.

The four-card fusion also has concrete losses. Q09 retains only targeted
partials while the parent interpretation portfolio contains the applicable
signed-fold receiver. Q15 drops the reviewed-role arm's exact finite-support
positive mechanism, retaining only the completed-tensor scope separator.
The union remains bounded; it does not preserve every useful source contact
inside its four-card portfolio.

## Authority and follow-up

The machine grading artifact contains one row per actual card with
`question_id, arm, rank, id, grade, reason, source_checks`. Primary hashes,
exact record/anchor addresses, linked proof hashes, and scoped explanations
are retained. Main may append a disagreement/adjudication rather than
rewriting this independent evidence.

`automatic_promotions=0`. No private key or root hand answer was read.
No implementation, public question, key, root mathematics, atlas, grammar or
authority record was changed. The strongest identified retrieval successors
are a genuine finite implicit-jet/branch receiver, a direct supplied filtered
linear-map test, multiplicative scalar descent with its own cocycle/zero
section distinction, and budget-aware retention of already-recovered
orientation and finite-support mechanisms.
