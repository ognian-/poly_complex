# Theory259 — independent finite-incidence and routing review

The finite-receiver agent reviewed the root-owned
`apoly/theory259_incidence.py`, `apoly/theory259_routing.py`, their focused
tests, `theory259-incidence.md`, and the inherited interpretation/feedback
implementation. No Theory259 blind questions, key, halo packet or corpus
material was read. This is a bounded independent reconstruction, not a
benchmark grade or an atlas-promotion decision. `automatic_promotions=0`.

The new `apoly/test_theory259_independent.py` suite has 12 passing tests.
It runs in about one second with no atlas-database initialization and no
Smith subprocess. A local parent search stub supplies ordinary metadata
cards while real interpretation packets, real receiver routing, real
instantiation and real feedback are exercised. Thus wrapper-contract tests
do not claim a second run of the full global index.

## Receiver-local mathematical review

The poset convention is consistent: input entry `(x,y)` means `x<=y`, while
the returned zeta matrix has row y and column x. Independent enumeration
covered all 40 upper-triangular four-element posets and all 15 set
partitions, for 600 actual constructor calls. The expected acceptance
condition was computed separately as constant source-block downset counts
across each target block. Every constructed case satisfied independent
matrix checks `ZI=IB`, `BB^-1=1`, and `Z^-1 I=I B^-1`; every obstruction
recomputed the two unequal counts. The nilpotent restriction proof is valid
without imposing an order on block labels or dividing by block cardinality.

All 729 assignments of three partial maps on two states were independently
classified by equality of partial composition domains and values. With all
three label pairs declared independent, every accepted cube had all source
and shifted faces actually present, and all boundary products were zero.
Endpoint-only agreement cannot replace the partial-map equation. Separate
hostiles confirm domain-mismatch and endpoint-mismatch outcomes. The face
argument in the proof is valid: commuting partial maps permit moving any
selected label to either end of a defined word; the two resulting prefixes
establish both faces. This is an integral chain construction, with explicitly
separate rational homology ranks.

The graph DPO review independently checked the two pushout squares on vertex
and edge sets for a relabelled interface, a nontrivial matching, retained
loops and newly created parallel edges. Each pair of summand images covered
the stated pushout, their intersection was exactly the interface image,
and both legs commuted on the interface. Returned graph maps preserved
incidence. These setwise universal properties yield the graph pushout
because incidence is compatible. The monic and dangling hypotheses are
genuinely necessary for this particular complement construction; the
boundary-retention requirement is correctly an additional client guard.

No mathematical defect was found in these three bounded receiver arguments.
They do not prove arbitrary hypergraph, SCFA, analytic or completed claims.

## Concrete defects found and corrected before freeze

The review reported the following to the main agent; the main agent changed
the owned implementations, and regression tests now pass:

1. Trimming a cap-16 baseline interpretation packet to four cards retained
   its stale signed digest. The wrapper now recomputes that native baseline
   packet at cap four; the inherited verifier accepts it.
2. Fused selection was capped at four, but feedback reported sixteen manual
   cards from the internal proposal pool. Feedback now exposes that pool
   separately, records the actual four-card review boundary, retains
   excluded candidates as alternatives, and restricts follow-up portfolios
   to four. The real constructor test confirms one probe and four cards.
3. The unavailable-backend feedback branch accepted an issued receipt from
   another question. It now checks the receipt digest and both question and
   interpretation cross-links. The original cross-question exploit is a
   regression that must reject.
4. Returned top-level source versions aliased the live engine's pin map.
   Output mutation could therefore mutate engine state before re-signing a
   packet. The wrapper now returns a deep copy. Tests verify independent
   engine pins and rejection of a re-signed altered output.
5. A malformed partition label could force `set(range(max(label)+1))` to
   allocate far beyond the 64-element pilot bound. Labels are now bounded
   by the supplied element count before constructing that range; a label
   of `10^100` is rejected immediately.
6. The DPO output validator reused the 128-vertex/512-edge input cap and
   rejected valid disjoint-union outputs. It now permits the mathematically
   necessary sum bound of 256 vertices and 1024 edges. The extremal empty-
   interface construction is tested with actual output data.

Additional checks establish that ranking calls no constructor, ambiguous
many-family atlas mappings preserve a separate record contact, candidates
outside the actual four-card fused portfolio cannot execute, and a second
constructor probe for the same frozen packet is rejected. Cue matches add
no mathematical guard facts, and exact finite success explicitly leaves
identification with the original question undischarged.

## Scope of the review

Run:

```sh
PYTHONPATH=apoly python3 -m unittest discover -s apoly -p test_theory259_independent.py -v
```

This suite independently verifies the listed local invariants. It does not
certify all possible input sizes, all retrieval rankings, future source
versions, or blind-answer performance. The finite-receiver agent did not
edit root-owned implementation files. Its own seven receiver APIs and
eleven native/adapted examples are separately documented in
`theory259-receivers.md` and frozen in
`adjudication/theory259/receivers-native-v1.json`; the main agent separately
reviewed those proofs and 22 focused tests. No Lean authority is claimed.
