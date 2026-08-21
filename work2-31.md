# Work 2-31 — The combined arithmetic/homological rewrite interface on the torus

Status: complete.  Thirtieth implementation chunk of the lineage-2 charter
(`work2-1.md` paths **P4** and **P12(v)**; the corrected execution of
`work2-30.md` §9).  Scope audited, corrected against the existing lineage,
executed, independently reviewed, and logged here.  One ledger row inserted
(`homology.combined-rewrite-interface`, now 136 records); all 135 prior
records and artifact entries compare value-identically with `git HEAD`.

Date: 2026-08-21

Artifacts:

- `apoly/combined_rewrite.py` — the typed state `(K,Z)`, degree-one defect
  projection, explicit Poincaré-dual cycle transport, residual invariant,
  public arithmetic and face-push step certificates, complete guarded
  one-move/inverse census, explicit boundary normalizations, finite quotient,
  mixed-peak census, anti-forgery seals and replay;
- `experiments/exp230_combined_rewrite.py` — deterministic fail-fast
  experiment (§A–§G, 33 gates, digest
  `847deed9f50bdc0f697bbacda04f2dc4ef42b4a9d3cfe0b206763d0cef5fb304`);
- `experiments/review230_probe.py` — independent read-only attack (eight
  findings, §7);
- `work2-31.md` (this log);
- `theorem-ledger.json` — append-only insertion of the one computed row.

---

## 0. Scope correction: Work 2-30 recommended an already completed P4

Work 2-30 §9 proposed implementing the `F_2` face-push system on the frozen
torus, enumerating all local peaks, identifying its four `H_1` classes and
retaining explicit witnesses.  Repository inspection found that this exact
scope was already completed in **Work 2-4**, with a registered ledger row
`homology.local-move-rewrite` and the exhaustive Experiment 203:

```text
T^2:   2^19 cycles, 18 rules, 9,437,184 transitions,
       80,216,064 peaks, four components of size 131,072
RP^2:  2^10 cycles, 10 rules, 46,080 peaks, two components
S^2:   2^3 cycles,   4 rules, 48 peaks, one component
```

Reimplementing it under a second module or ledger identifier would have
duplicated a frozen result and obscured lineage provenance.  I therefore:

1. reran Experiment 203 in the current tree and pinned environment — every
   full-state-space result and adversarial control passed again (§6);
2. took the first genuinely unimplemented instruction in Work 2-30 §9(4):
   **formulate and execute the combined homological/arithmetic move
   interface required before P12**;
3. kept arithmetic/arithmetic coherence outside this cut: Works 2-23--2-30
   already give its separate bounded `Z`-coefficient analysis, and this work
   does not relabel that bounded result as global confluence.

This is a scope correction, not a change to Work 2-30 or Work 2-4.  Both
logs remain immutable.

## 1. The typed combined state and its invariant

The ambient manifold is the frozen simplicial grid torus `M=T^2`.  A state is

```text
(K, Z)
```

where `K` is a fully `H^*(T^2;F_2)`-labelled arithmetic `CupCarrier` and `Z`
is an `F_2` 1-cycle on the ambient torus fixture.  The arithmetic value is

```text
Phi_M(K) in H^*(T^2;F_2)
          = F_2[alpha,beta]/(alpha^2,beta^2).
```

Only its degree-one part is type-compatible with a 1-cycle.  In the frozen
monomial order `(1,beta,alpha,alpha*beta)` the degree-one coordinates are
`(c_beta,c_alpha)`, and the crossed Work-2-3 Poincaré-duality certificate is

```text
PD(beta)  = z_a,
PD(alpha) = z_b.
```

For an arithmetic move certificate `m:K->K'` with measured defect
`Delta=Phi_M(K')+Phi_M(K)`, the combined transport is therefore

```text
Z' = Z + PD(Delta_H1).
```

A homological move toggles one ambient face boundary and leaves `K` fixed:

```text
(K,Z) -> (K,Z+partial F).
```

Both preserve the typed residual

```text
rho(K,Z) = [Z] + PD(Phi_M(K)_H1) in H_1(T^2;F_2).
```

For arithmetic moves this is the telescoping identity
`Phi_after,H1 = Phi_before,H1 + Delta_H1`; for face pushes it is the
definition of homology.  `CombinedStep` replays either case from raw carrier,
cycle and move payloads, rechecks both endpoints are cycles, recomputes the
residual at both endpoints and seals the record.  The two cases are exclusive
and fail closed on a foreign ring, non-cycle, wrong source carrier, unknown
face or forged nested certificate.

## 2. The complete finite arithmetic one-move star

The base is the closed nine-vertex/18-triangle torus carrier.  Its nine labels
include `0`, `1`, `alpha`, `beta`, `alpha+beta`, `alpha*beta` and three
inhomogeneous elements; its measured value is
`Phi_M(K)=1+alpha*beta`, so its degree-one projection is zero.

The forward menu is complete for the declared one-move cut:

| forward kind | construction | count |
|---|---:|---:|
| `1-3` | 18 faces × all 16 new labels | 288 |
| `2-2` | every one of the 27 edges (all pass the frozen guard) | 27 |
| **total** | | **315** |

Every endpoint is distinct.  Each forward certificate is inverted through
the frozen guard: 288 `3-1` moves and 27 reverse `2-2` moves.  Thus the
oriented interface contains 630 arithmetic moves.  Forward and inverse
defects agree over `F_2`, their two Poincaré-dual transports cancel exactly,
and both certificates replay.

All 16 full ring defect payloads occur.  Projecting to degree one gives all
four possible transport classes:

```text
Delta_H1    00   01   10   11
count       155  51   35   74       (315 total)
```

The review independently rebuilt all 315 moves directly through `phi_m` and
reproduced their certificate order, full digests and this histogram.  It also
checked directly from the cap-product chains that payload slots one and two
give exactly the recorded `H_1` class.  Distinct defects with equal degree-one
parts transport by the same cycle, confirming that degree-zero and degree-two
terms do not leak into the 1-cycle interface.

## 3. Explicit transports, not rank-only class identification

For each of 630 oriented arithmetic moves and each of four residuals, the
certificate retains a `TransportWitness`:

1. choose the named canonical cycle in the required source class;
2. add the explicit cap-product chain `PD(Delta_H1)`;
3. choose the named canonical cycle in the target class;
4. solve and retain a concrete face set `W` with
   `transported + target = partial W`;
5. replay every face toggle and require every intermediate to remain a cycle.

There are **2,520 witnesses**.  Of these, **1,280** have a nonempty
normalizing face set and 1,240 are identity normalizations.  Thus the exhibit
is not a rank-only or component-count argument, and its nontrivial half is
not vacuous.  Experiment 230 replays every `DerivationCertificate`; the
independent review bypasses that verifier and raw-XORs all 2,520 recorded face
histories against the 18 boundary columns.  Every history reaches its claimed
target.

## 4. The quotient and every mixed local peak

Quotienting the declared one-move star by ambient face pushes gives nodes

```text
(arithmetic carrier, residual rho).
```

The finite graph has:

```text
arithmetic carriers     316  (one base + 315 endpoints)
quotient nodes         1264  (316 x four residuals)
quotient edges         1260  (315 x four residuals)
components                4
component sizes          316, 316, 316, 316
```

Each component has one and only one residual label in
`{00,01,10,11}`.  This is an actual BFS measurement, not an inference from
the label count.  The independent review rebuilt the graph without the
module's quotient helper and reproduced the four components.

All local peaks involving the homological rule family are enumerated:

| peak family | scope | peaks | joined |
|---|---:|---:|---:|
| face / face | 4 named representatives × `C(18,2)` | 612 | 612 |
| arithmetic / face | 630 oriented moves × 4 residuals × 18 faces | 45,360 | 45,360 |

The mixed join is exact at chain level:

```text
(Z + partial F) + PD(Delta_H1)
  = (Z + PD(Delta_H1)) + partial F.
```

The census nevertheless replays both intermediate cycles and the endpoint
residual on every row, then seals the complete row digest.  Review230
recomputed all 45,360 joins through raw bit arithmetic and independent
endpoint residuals, without `CombinedStep` or the module's peak helper.

This is local confluence for face/face and exact commutation for the declared
mixed peaks.  It is deliberately **not** a confluence theorem for the full
combined system, because arithmetic/arithmetic peaks are outside this cut.

## 5. Process log and decisions

1. **D1 — duplicate-scope correction.**  Repository evidence, not the
   recommendation wording alone, controls execution.  Work 2-4 already
   implemented Work 2-30 §9(1)--(3); Work 2-31 audits it and executes §9(4).
2. **D2 — degree typing before transport.**  `PD` reverses degree on a
   surface.  A 1-cycle may receive only `PD(H^1)`.  The unit and top parts of
   a general defect are recorded but excluded from this interface, rather
   than silently coerced into an edge chain.
3. **D3 — residual rather than false invariance.**  `Phi_M` is not
   move-invariant.  The combined move transports its measured drift and
   preserves `rho`; it does not repair, cancel or rename the defect.
4. **D4 — explicit normalization.**  Every oriented move/residual row carries
   its bounding faces; canonical cycles remain an order convention, not
   normal forms of the involutive primitive system.
5. **D5 — finite quotient.**  The four-component statement is only for the
   one-move star.  Arithmetic/arithmetic relations are not filled here.
6. **D6 — replay optimization.**  The first correct implementation repeatedly
   reevaluated the same endpoint carrier once per residual and made the
   anti-forgery pass needlessly slow.  Carrier/defect facts are now cached per
   oriented move, while every boundary witness still replays individually.
7. **D7 — static repair.**  An over-broad intermediate patch briefly removed
   an `after` binding in one verifier and left a stale binding in the peak
   loop.  Pyflakes caught both before an experiment result was accepted.
8. **D8 — ledger discipline.**  One new id,
   `homology.combined-rewrite-interface`; 136 records/artifact entries total;
   all prior records, artifacts and top-level markers value-identical to
   `HEAD`.

The first prerequisite audit invocation used the environment's Python by
absolute path but did not activate its executable path; Sage consequently
could not find Singular/`standard.lib` and stopped in §A before a rewrite
measurement.  Rerunning through `conda run -n apoly` supplied the complete
pinned environment and passed.  This launch failure is recorded rather than
misreported as a certificate failure.

## 6. Exact experiment and regression gates

Experiment 230 passes 33 fail-fast gates:

- interface, fixture, exact homology, duality and four canonical classes;
- degree projection and explicit Poincaré-dual class checks;
- all 315 forward moves, 315 inverses, all 16 full defects and four projected
  defects;
- public arithmetic/face steps and representative commuting squares;
- all 612 face peaks and 45,360 mixed peaks;
- all 2,520 explicit boundary normalizations and the 1,280/1,240
  nontrivial/identity split;
- the 1,264-node/four-component quotient;
- digest tamper, re-sealed semantic step, re-sealed target, nested move,
  re-sealed summary and re-sealed omitted-witness forgeries;
- non-cycle, bad face and foreign-algebra refusals;
- exact dependency boundary, pyflakes and deterministic seal.

Prerequisite regressions run in the fully activated pinned environment:

- **Experiment 203**: complete P4 rerun passes — all `2^19/2^10/2^3`
  cycles, 9,447,456 total transitions across the three fixtures and
  80,262,192 total peaks, the four/two/one component partitions, explicit
  derivations, W72 echo and all adversarial controls;
- **Experiment 202**: complete arithmetic/Poincaré-duality rerun passes —
  guarded `1-3/3-1/2-2`, defect telescoping, full single-move
  classifications, `PD(alpha)=z_b`, `PD(beta)=z_a` and all forgeries.

No frozen module was modified.

## 7. Independent review record

`experiments/review230_probe.py` produced eight findings:

| id | finding | disposition |
|---|---|---|
| R1 | rebuilt all 288 stellar and 27 flip moves directly through `phi_m`; order and all forward digests agree | recorded |
| R2 | raw coefficient-slot projection plus raw cap-product masks reproduce `(((0,0),155),((0,1),51),((1,0),35),((1,1),74))` | recorded |
| R3 | bypassed `DerivationCertificate.verifies` and raw-XORed all 2,520 face histories; every target reached, 1,280 nonempty | recorded |
| R4 | independently rebuilt/BFS-partitioned the 1,264-node graph; four components of 316, each residual-pure | recorded |
| R5 | recomputed all 45,360 mixed peaks by raw bit arithmetic and fresh endpoint residuals; every one joins | recorded |
| R6 | found full defects differing in `H^0/H^2` but sharing `H^1`; their raw transports agree | recorded |
| R7 | independently re-sealed a target forgery; semantic replay rejects it | recorded |
| R8 | dependency and nonclaim surface is exact | recorded |

One probe-side error occurred after R1--R7 had passed: R8 searched for one
prose phrase as a contiguous string although the module wrapped it across a
line break.  The literal source probe was corrected to test the two semantic
fragments; the complete review was rerun and all eight findings passed.  No
module result or claim changed.

## 8. Nonclaims

- The quotient/component result is exhaustive only for the declared base
  carrier, its 315 one-move endpoints, their inverses and ambient torus face
  pushes.  It is not global combined confluence, completion or termination.
- Arithmetic/arithmetic peaks are not handled here.  Works 2-23--2-30 remain
  the separate bounded arithmetic-coherence record; none is retracted or
  promoted to universality.
- Only the degree-one part of `Phi_M` is transported as a 1-cycle.  No
  statement here transports `PD(H^0)` as a 2-cycle or `PD(H^2)` as a
  0-cycle.
- `Phi_M` is not made invariant and no correction term, universal patch or
  repair is constructed.  The measured defect drives the transport.
- Canonical representatives are conventions, not normal forms reached by a
  terminating strategy; the primitive face pushes remain involutions.
- `F_2`, the named 3×3 torus fixture and the named ring basis only.  No `Z`
  coefficient, other-surface, cover, embedding, dimension-3, `Phi` recovery
  or succinctness claim.
- No cone contraction or Squier-fibre contraction is used, built or
  transferred (the Work-2-4/W18 banner remains in force).

## 9. Recommended next scope

The next logical cut is the **full graded surface-chain interface**, not a
deeper arithmetic search:

1. replace the 1-cycle-only state by a typed
   `C_2(T^2;F_2) direct-sum C_1(T^2;F_2) direct-sum C_0(T^2;F_2)` state;
2. transport the complete defect through the already certified table
   `PD(1)=[T^2]`, `PD(beta)=z_a`, `PD(alpha)=z_b`,
   `PD(alpha*beta)=[pt]`;
3. add the degree-correct homological rules — edge-boundary toggles on
   0-cycles, the existing face-boundary toggles on 1-cycles, and the explicit
   absence of 3-cell pushes on surface 2-cycles — retaining witnesses in
   every degree;
4. enumerate the finite graded quotient and test whether its components are
   exactly the **16** residual classes corresponding to all elements of
   `H^*(T^2;F_2)`, then enumerate every degree-correct mixed peak.

That would realize the cohomology-ring-element target of P12(v) across all
surface degrees.  Arithmetic/arithmetic global confluence should remain a
separate question with an explicit finite stopping rule; it should not be
silently folded into the graded extension.
