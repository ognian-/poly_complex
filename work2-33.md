# Work 2-33 — Graded arithmetic path lifting and disjoint square coherence

Status: complete.  Thirty-second implementation chunk of the lineage-2
charter (`work2-1.md` paths **P4**, **P6** and **P12(v)**; execution of the
recommendation in `work2-32.md` §9).  The reusable path-transport identity and
the complete bounded support-disjoint arithmetic-square layer were
implemented, enumerated, independently reviewed and logged here.  One
additive ledger row was inserted
(`homology.graded-arithmetic-square-lifting`, now 138 records); all 137 prior
records and artifact mappings remain value-identical to `git HEAD`.

Date: 2026-08-22

Artifacts:

- `apoly/graded_arithmetic_squares.py` — arbitrary certified arithmetic-path
  telescoping and graded lifting, the exact root descriptor/support census,
  guarded two-order squares, creator-based endpoint maps, all residual lift
  witnesses, the complete square/homological interaction census, streaming
  semantic replay and anti-forgery seals;
- `experiments/exp232_graded_arithmetic_squares.py` — deterministic fail-fast
  experiment (§A–§G, 37 gates, digest
  `a6548fc1f5274f057a9e650b35d9d40936860bd3c3b7ec4d5e2bb9742ac71784`);
- `experiments/review232_probe.py` — independent read-only attack (six
  findings, §7);
- `work2-33.md` (this log);
- `theorem-ledger.json` — append-only insertion of the computed row.

---

## 0. Executed scope and finite stopping rule

Work 2-32 completed two of the three primitive critical-pair families on the
full graded torus interface:

```text
homological / homological       complete
arithmetic / homological        complete
arithmetic / arithmetic         omitted
```

Its recommendation was the smallest safe first part of the missing family:

1. reuse the 315 forward arithmetic descriptors at the frozen root carrier;
2. select pairs only when their closed old-vertex supports are disjoint;
3. construct both guarded two-move orders and identify their endpoints;
4. compare their composed complete-PD transports over all sixteen residuals;
5. interact every admitted arithmetic square with all 45 homological rules.

That exact scope is complete.  The stopping rule is deliberately strict:

```text
one named 3x3 torus root
315 forward descriptors only
unordered root pairs
two move orders only
disjoint closed old-vertex supports only
no residual arithmetic search
```

All overlapping pairs are counted and classified, but none is silently
admitted as a square or declared unresolvable.  This work therefore advances
the arithmetic/arithmetic interface without claiming root-local or global
confluence.

## 1. The reusable arithmetic-path lifting theorem

The central reusable object is a nonempty composable path of replayed
arithmetic move certificates

```text
p : K_0 -> K_1 -> ... -> K_n,
Delta_i = Phi_M(K_i) + Phi_M(K_{i-1}).
```

`GradedArithmeticPath` retains every move digest and defect, both endpoint
carriers, the total defect and its complete Poincare-dual cycle.  Replay
checks every move certificate, exact carrier composability and the identity

```text
Delta(p) = XOR_i Delta_i
         = Phi_M(K_n) + Phi_M(K_0).
```

The induced path action is

```text
Z_i = Z_{i-1} + PD(Delta_i),
Z_n = Z_0 + PD(Delta(p)).
```

`GradedPathLift` retains all `n+1` graded cycles and checks at every
intermediate carrier that

```text
[Z_i] + Phi_M(K_i) = [Z_0] + Phi_M(K_0).
```

This constructor works for any supplied finite nonempty composable sequence
of the frozen arithmetic certificate type.  The experiment exercises both a
two-step square branch and a forward/inverse roundtrip: the latter has total
defect zero and returns the graded cycle literally.

This is a path-lifting identity, not a claim that all paths have been
enumerated or that distinct endpoints admit a unique lift.

## 2. Exact root-pair census

The semantic descriptor menu strips only the root-specific fresh vertex id
from a stellar certificate:

```text
stellar descriptor = (1-3, root face, new-label payload)
flip descriptor     = (2-2, root edge).
```

It reproduces the parent menu exactly:

| kind | count |
|---|---:|
| `1-3` | 18 faces x 16 labels = 288 |
| `2-2` | 27 guarded edges = 27 |
| **total** | **315** |

Closed old-vertex support is defined independently of `Phi_M`:

- a stellar move uses the three vertices of its subdivided root face;
- a flip uses the vertices in the two root faces incident to its diagonal.

All `C(315,2)=49,455` unordered pairs are classified:

| pair kind | support-disjoint | overlapping |
|---|---:|---:|
| `1-3 / 1-3` | 11,520 | 29,808 |
| `1-3 / 2-2` | 864 | 6,912 |
| `2-2 / 2-2` | 0 | 351 |
| **total** | **12,384** | **37,071** |

Disjointness is the generator predicate.  Endpoint agreement and defect
agreement are replay screens; neither is used to select 2-cells.

## 3. Both guarded branches and their endpoint identification

For every selected pair `(A,B)`, the implementation constructs

```text
K --A--> K_A --B_A--> K_AB
K --B--> K_B --A_B--> K_BA.
```

The root moves come from the pinned Work-2-31 certificate.  Both residual
moves are rebuilt through the public guarded `phi_m` constructors.  Each
branch is summarized as a certified arithmetic path, and both path defects
are recomputed from their actual move certificates.

Two stellar moves allocate fresh ids in different creator order.  Raw
endpoint equality would therefore be the wrong comparison.  The retained
endpoint map:

1. fixes every surviving old vertex;
2. maps the vertex created by `A` on the `AB` branch to the vertex created by
   `A` on the `BA` branch;
3. does the same for `B`;
4. replays as a bijective face- and label-preserving carrier isomorphism.

The endpoint profile is:

```text
literal identity maps             864   (stellar / flip)
nonidentity creator swaps      11,520   (stellar / stellar)
```

Every square satisfies

```text
Phi_M(K_AB) = Phi_M(K_BA),
Delta(A)+Delta(B_A) = Delta(B)+Delta(A_B),
PD(total_AB) = PD(total_BA).
```

All sixteen total defect payloads occur.  Their complete profile is:

| payload `(1,beta,alpha,top)` | squares |
|---|---:|
| `0000` | 1,184 |
| `0001` | 1,184 |
| `0010` | 868 |
| `0011` | 852 |
| `0100` | 652 |
| `0101` | 652 |
| `0110` | 1,016 |
| `0111` | 1,016 |
| `1000` | 612 |
| `1001` | 612 |
| `1010` | 608 |
| `1011` | 624 |
| `1100` | 616 |
| `1101` | 616 |
| `1110` | 628 |
| `1111` | 644 |

The 12,384 reconstructible square rows have digest
`915c076cc374515e20bea3befc87c9bdab88c2afd09adb35e203b615d6078475`.

## 4. Every square lifted over every residual

Each square retains one `SquareResidualWitness` for each of the sixteen full
graded residuals:

```text
12,384 squares x 16 residuals = 198,144 witnesses.
```

For a canonical source cycle `Z_rho`, both branches compute

```text
Z_AB = Z_rho + PD(Delta_AB),
Z_BA = Z_rho + PD(Delta_BA).
```

Since the measured total defects agree, `Z_AB=Z_BA` literally as a typed
`C_2 direct-sum C_1 direct-sum C_0` mask.  The witness nevertheless records
the three degree cases explicitly:

```text
degree-zero edge normalization history     empty on all 198,144 rows
degree-one face normalization history      empty on all 198,144 rows
degree-two comparison                      literal equality on every row
```

The empty histories are a measured conclusion, not omitted fields.  A
re-sealed witness with one endpoint bit changed is rejected by rebuilding its
entire square from the root descriptors.

## 5. Every interaction with the homological rule family

An admitted arithmetic square and a homological rule form a cubical/prismatic
interaction: translate the source, both first-move nodes and the common
endpoint by the same boundary rule, and require all four mixed side squares
and the translated arithmetic square to agree.

The exhaustive interaction count is

```text
12,384 squares x 16 residuals x (27 degree-zero + 18 degree-one rules)
  = 8,916,480 rows.
```

The type profile is:

| arithmetic square | homological degree | rows |
|---|---:|---:|
| `1-3 / 1-3` | 0 | 4,976,640 |
| `1-3 / 1-3` | 1 | 3,317,760 |
| `1-3 / 2-2` | 0 | 373,248 |
| `1-3 / 2-2` | 1 | 248,832 |

Every row joins at raw chain level, and the residual is checked at the
source, both first-move nodes and the final node.  Every row enters the digest

`a33d4d671cd87bf83f78251365351d34cff7b33f15dafd04c6d6ad84ec20db81`.

This proves full compatibility of the admitted arithmetic 2-cells with the
degree-correct homological rule family on the declared finite cut.

## 6. Process log and verification decisions

1. **D1 — reuse the criterion, rebuild the coefficient-specific cells.**
   Work 2-25 supplied the correct closed-support idea but lives in the
   separate integral move graph.  This work reuses the criterion and builds
   every `F_2` branch directly through `phi_m`; no integral certificate is
   coerced into the graded interface.
2. **D2 — semantic stellar descriptors.**  A root stellar certificate names
   fresh id 9.  Reusing that raw tuple after another stellar move would be
   wrong.  The new descriptor stores face and label; the guarded constructor
   allocates id 9 or 10 at the actual branch node.
3. **D3 — creator maps, not numeric-id equality.**  The 11,520 two-stellar
   squares swap fresh numeric ids between orders.  Their endpoints are
   identified by creator, then screened as labelled carrier isomorphisms.
4. **D4 — a generic theorem plus a finite census.**  Path telescoping applies
   to any supplied certified path.  Only the root support-disjoint paths are
   enumerated.  The two quantifiers are kept separate in code, log and ledger.
5. **D5 — retain residual witnesses, stream interaction rows.**  All 198,144
   residual witnesses remain explicit.  The 8,916,480 interaction rows are
   enumerated and hashed but not retained as millions of Python objects.
6. **D6 — performance repair without weakening replay.**  The first full run
   had already completed construction and entered verification, but its inner
   loop replayed each newly built two-step path even though both guarded move
   constructors had just replayed their steps and the outer certificate would
   rebuild every square.  It was interrupted before accepting a result.
   Census construction now checks composition, endpoints, telescoping and PD
   transport directly; the public arbitrary-path constructor still replays
   every nested move.  Final certificate verification streams a complete raw
   reconstruction against all stored row seals without retaining a second
   200-MB row set.  The optimized fresh run passed.
7. **D7 — explicit overlap inventory.**  The 37,071 overlapping pairs are a
   measured next input, not failures and not evidence of nonconfluence.
8. **D8 — additive ledger discipline.**  No frozen module was edited.  One
   new id is added, with all earlier ledger values preserved.

Experiment 232 passes 37 gates.  Its checks include both pinned predecessor
digests, the exact descriptor and pair partitions, public path and roundtrip
lifts, every retained square/residual profile, all interaction counts and
digests, path/row/witness/omission forgeries, overlap and malformed-descriptor
refusals, exact dependencies, explicit nonclaims, pyflakes and the final
certificate seal.

Immediate predecessor regressions also pass in the activated `apoly`
environment:

- **Experiment 231:** all 38 Work-2-32 gates, digest
  `c58f6e3727e207afbb1b73f344a0e3468bddab131d75abd17cc1ac8305f6c694`;
- **Experiment 230:** all 33 Work-2-31 gates, digest
  `847deed9f50bdc0f697bbacda04f2dc4ef42b4a9d3cfe0b206763d0cef5fb304`.

## 7. Independent review record

`experiments/review232_probe.py` produced six findings:

| id | finding | disposition |
|---|---|---|
| R1 | locally rebuilt the root descriptors/supports and recounted 12,384 disjoint plus 37,071 overlapping pairs | recorded |
| R2 | independently reconstructed both guarded orders and creator maps for every square; all endpoint isomorphisms and total defects agree | recorded |
| R3 | raw full-PD arithmetic replayed all 198,144 residual lifts and all explicit identity normalizations | recorded |
| R4 | raw bit arithmetic independently recomputed all 8,916,480 interactions and the exact interaction digest | recorded |
| R5 | independently reproduced the sixteen-value total-defect profile and `864/11,520` endpoint-map split | recorded |
| R6 | a re-sealed endpoint-map forgery fails; source dependency and nonclaim boundaries are exact | recorded |

The review does not call the module's square or interaction builders for its
independent recounts.  It uses the frozen guarded move constructors, local
support/isomorphism logic and raw mask parity.

## 8. Nonclaims

- The generic result concerns any *supplied certified path*.  It does not
  enumerate every arithmetic path, prove endpoint uniqueness or establish
  path-space contractibility.
- The square census covers only support-disjoint unordered pairs from the 315
  forward root descriptors.  None of the 37,071 overlapping pairs is resolved
  here.
- Root inverse interactions, deeper arithmetic paths, other carriers and
  residual support enlargements remain outside the cut.
- The raw move families are reversible.  No orientation, well-founded order,
  termination, normal form, completion or global confluence theorem is given.
- `Phi_M` remains non-invariant.  Telescoping transports its measured defect;
  it does not repair or erase it.
- This is the named torus over `F_2`.  The bounded integral arithmetic
  coherence of Works 2-23--2-30 remains a separate coefficient system.
- No other-manifold, cover, embedding, dimension-3, `Phi`-recovery or
  succinctness claim is made.

## 9. Recommended next scope

The next logical cut is the **bounded overlapping critical-pair resolution
layer on this same graded `F_2` interface**:

1. start from the exact 37,071 overlapping root-pair inventory and quotient
   it by identical local footprint, move kind and label payload before any
   path search;
2. after each root branch, enumerate the complete legal residual-move menu
   whose old support lies in the union of the two root supports, permitting
   only the explicitly recorded branch births;
3. stop after one residual move on each branch; admit a diamond only when
   both guarded residual moves replay and an explicit labelled endpoint
   isomorphism exists;
4. lift every admitted diamond through the generic path theorem over all
   sixteen residuals, retaining degree-zero/degree-one normalizations and
   literal degree-two comparison;
5. enumerate its interactions with the 45 homological rules and publish every
   unresolved overlap orbit without inferring nonconfluence.

That would attack the remaining root arithmetic/arithmetic family with a
clear finite bound.  If the bounded overlaps all resolve, the result would be
root-local confluence modulo the named homological rules—not termination or a
global theory.  Deeper roots and a categorical completeness theorem would
still remain separate obligations.
