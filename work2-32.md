# Work 2-32 — The full graded surface-chain rewrite interface

Status: complete.  Thirty-first implementation chunk of the lineage-2 charter
(`work2-1.md` paths **P4** and **P12(v)**; execution of the recommendation in
`work2-31.md` §9).  The complete typed surface-chain scope was implemented,
enumerated at the declared factor and quotient levels, independently reviewed,
and logged here.  One additive ledger row was inserted
(`homology.graded-combined-rewrite-interface`, now 137 records); all 136 prior
records and artifact entries remain value-identical to `git HEAD`.

Date: 2026-08-22

Artifacts:

- `apoly/graded_combined_rewrite.py` — the typed
  `C_2 direct-sum C_1 direct-sum C_0` state, full Poincare-dual transport,
  degree-correct boundary rules, factor certificates, full residual,
  explicit normalizations, finite graded quotient, peak censuses and
  anti-forgery replay;
- `experiments/exp231_graded_combined_rewrite.py` — deterministic fail-fast
  experiment (§A–§G, 38 gates, digest
  `c58f6e3727e207afbb1b73f344a0e3468bddab131d75abd17cc1ac8305f6c694`);
- `experiments/review231_probe.py` — independent read-only attack (eight
  findings, §7);
- `work2-32.md` (this log);
- `theorem-ledger.json` — append-only insertion of the computed row.

---

## 0. Executed scope and stopping rule

Work 2-31 left a precise four-part recommendation:

1. replace the one-cycle state by a typed
   `C_2(T^2;F_2) direct-sum C_1(T^2;F_2) direct-sum C_0(T^2;F_2)` state;
2. transport the entire arithmetic defect through the already certified
   Poincare-duality table;
3. add edge boundaries in degree zero, face boundaries in degree one and the
   explicit absence of degree-two pushes on a surface;
4. certify sixteen full residual classes and enumerate every degree-correct
   mixed peak.

That scope is now complete.  Its finite stopping rule is unchanged from Work
2-31 on the arithmetic side: the closed base torus, all 315 guarded forward
moves, their 315 guarded inverses and no deeper arithmetic paths.  The full
graded cycle space has `2^29` elements, so its classification is certified as
the Cartesian product of three exhaustive factors rather than falsely
described as a materialized `2^29`-state traversal.  The much smaller
316-carrier quotient over all sixteen residuals is explicitly materialized
and BFS-partitioned.

Arithmetic/arithmetic peaks remain outside this cut.  Consequently the result
is a full graded *interface and mixed-peak certificate*, not a global
confluence theorem.

## 1. Typed state, full duality and the preserved residual

For the frozen 3x3 simplicial torus, a combined state is

```text
(K, Z_2, Z_1, Z_0),     Z_d in Z_d(T^2; F_2).
```

`GradedCycle` retains the three chain masks separately, and every public
constructor checks the chain widths and the cycle equations.  Coordinates
are deliberately aligned with the frozen ring payload order:

| ring coordinate | Poincare dual | graded coordinate |
|---|---|---|
| `1` | the all-face fundamental cycle `[T^2]` | `H_2` |
| `beta` | `z_a` | first `H_1` bit |
| `alpha` | `z_b` | second `H_1` bit |
| `alpha*beta` | the named odd point cycle `[pt]` | `H_0` |

Thus the homology coordinate order is

```text
(H_2, H_1[z_a], H_1[z_b], H_0),
```

and an arithmetic move with full measured defect `Delta` acts by

```text
(Z_2,Z_1,Z_0) -> (Z_2,Z_1,Z_0) + PD(Delta).
```

All sixteen four-bit payloads were replayed: the constructed transport is a
cycle and has exactly the requested four homology coordinates.  The public
arithmetic step then preserves

```text
rho(K,Z_2,Z_1,Z_0) = [Z_2,Z_1,Z_0] + Phi_M(K)
                    in H_2 direct-sum H_1 direct-sum H_0.
```

This is defect transport, not move invariance of `Phi_M`.

## 2. Degree-correct homological rules and the full factor certificate

The primitive homological menu has exactly 45 rules:

| degree acted on | generator | rules | effect |
|---:|---|---:|---|
| `C_0` | ambient edge boundary | 27 | toggle the edge's two endpoints |
| `C_1` | ambient face boundary | 18 | toggle the face's three edges |
| `C_2` | boundary of a 3-cell | 0 | absent on this surface fixture |

`apply_homological_move(..., degree=2, ...)` fails with the explicit reason
that a surface has no 3-cell boundary rule.  It is not treated as a silent
identity move.

The factor census is:

| factor | cycle states | rules | components | component size |
|---|---:|---:|---:|---:|
| `C_2` | 2 | 0 | 2 | 1 |
| `C_1` | 524,288 (`2^19`) | 18 | 4 | 131,072 (`2^17`) |
| `C_0` | 512 (`2^9`) | 27 | 2 | 256 (`2^8`) |

The `C_0` factor was enumerated directly from all raw masks.  It has 13,824
transitions, every transition is an involution, and all 179,712 unordered
local peaks join.  BFS finds exactly the even- and odd-parity components,
with canonical minima 0 and 1.  Its sealed component digest is
`bd5d56b1d472d16144e0c5bdda285790d3091e5438565be3fbdfeeb043a35365`.

The `C_1` factor is the complete Work-2-4 enumeration, rerun in this work;
the `C_2` factor is checked directly from the torus boundary matrix.  Their
Cartesian product therefore has

```text
2 * 2^19 * 2^9 = 2^29 = 536,870,912 cycles,
2 * 4 * 2 = 16 homology components,
1 * 2^17 * 2^8 = 2^25 = 33,554,432 cycles per component.
```

This is an exhaustive factor theorem.  The product itself is not
materialized, a distinction enforced in the module documentation, experiment
and ledger wording.

## 3. All full graded transports retain explicit witnesses

The frozen Work-2-31 arithmetic menu and digest are reused without mutation:

```text
315 forward moves + 315 guarded inverses = 630 oriented moves
parent digest = 847deed9f50bdc0f697bbacda04f2dc4ef42b4a9d3cfe0b206763d0cef5fb304.
```

For each oriented move and each of sixteen residuals, the new certificate
retains one `GradedTransportWitness`:

1. choose the canonical graded source cycle for `rho+Phi_before`;
2. XOR the complete three-degree `PD(Delta)` chain;
3. choose the canonical target cycle for `rho+Phi_after`;
4. retain the exact ambient edges normalizing the transported `0`-cycle;
5. retain the exact ambient faces normalizing the transported `1`-cycle;
6. require literal equality of the transported and target `2`-cycle, since
   no degree-two boundary normalization exists;
7. replay both boundary histories and the residual at both endpoints.

There are **10,080** witnesses.  The normalization counts are:

```text
nonempty degree-zero edge histories     4,928
nonempty degree-one face histories      5,120
nonempty degree-two histories               0
```

The zero in degree two is structural, not omitted evidence: full fundamental
cycle transport already makes the two canonical `H_2` representatives
literally equal.  Witness keys must be exactly the complete
`315 x 2 x 16` set; deleting one row, changing a target or moving a rule to
the wrong degree is rejected even after recomputing the outer digest.

## 4. The explicit sixteen-component quotient and all peak rows

The declared quotient has nodes `(arithmetic carrier, full residual)`.  It is
explicitly built and traversed:

```text
arithmetic carriers       316
full residuals             16
quotient nodes           5,056
quotient edges           5,040
components                 16
component sizes           316 each
```

Every component is residual-pure.  The sealed quotient digest is
`6453f5050429eff1b0bd4efa4657afebb0c5aaac7f1b4076866b207eeb290c91`.

All representative homological peaks use the complete 45-rule menu:

| degree pair | per-residual pairs | all 16 residuals |
|---|---:|---:|
| `(0,0)` | `C(27,2)=351` | 5,616 |
| `(0,1)` | `27*18=486` | 7,776 |
| `(1,1)` | `C(18,2)=153` | 2,448 |
| **total** | 990 | **15,840** |

All 15,840 join and preserve the full residual; their digest is
`1c358f41ed8de5fd3597b21cf0943647a24afe53ad835003a6ce0ac783f4bc38`.

The mixed census covers

```text
630 oriented arithmetic moves x 16 residuals x 45 homological rules
  = 453,600 peaks.
```

Every peak joins by exact chain XOR and has the required target residual.
Every row enters the sealed census digest
`f25e2eeeb07d7de059f018d30ba0eee05a75e144423bceba6a4fa69f5aba3de6`.
The complete certificate digest is
`c58f6e3727e207afbb1b73f344a0e3468bddab131d75abd17cc1ac8305f6c694`.

## 5. Process log and implementation decisions

1. **D1 — full grading, not four parallel untyped bits.**  Chain degrees are
   separate fields, and every rule declares the degree it acts on.  The
   public API rejects cross-degree and nonexistent degree-two rules.
2. **D2 — crossed torus basis retained.**  The Work-2-3 convention
   `PD(beta)=z_a`, `PD(alpha)=z_b` remains exact; only the missing `H_2` and
   `H_0` coordinates were added.
3. **D3 — factorized exhaustive claim.**  Directly traversing `2^29` states
   would add no information over independent rule factors and would obscure
   the resource boundary.  Each factor is exhaustive; multiplication gives
   the full state and component counts; only the 5,056-node quotient is
   explicitly traversed.
4. **D4 — explicit witness asymmetry.**  `C_0` retains bounding edges,
   `C_1` retains bounding faces, and `C_2` requires equality.  No fictitious
   3-cell witness was introduced to make the schema look uniform.
5. **D5 — measured peaks despite algebraic commutation.**  Every declared
   homology/homology and arithmetic/homology row is counted and hashed even
   though XOR commutativity supplies the join identity.
6. **D6 — replay optimization.**  The first correct certificate build
   rebuilt closure matrices inside the 453,600-row mixed loop and exceeded a
   practical review interval.  It was interrupted without accepting a
   result.  The final version prevalidates all rule and transport cycles,
   then computes endpoint classes by the same frozen parity pairings.  Every
   row remains enumerated and sealed.  A fresh complete build then passed.
7. **D7 — independent raw attack.**  Review231 bypasses the high-level
   verifiers for the state-factor, PD, witness, quotient and mixed-peak
   recounts (§7).
8. **D8 — additive lineage discipline.**  No frozen implementation was
   edited.  The ledger receives one new id and preserves all older values.

## 6. Exact experiment and regression gates

Experiment 231 passes 38 fail-fast gates:

- frozen interface, full Poincare-duality table and all sixteen canonical
  graded classes;
- exact `27/18/0` rule menu and public degree-correct steps;
- the direct 512-state zero-chain census and the pinned two-/one-chain
  factor counts;
- factor-certified `2^29` states and sixteen residual classes;
- the parent Work-2-31 digest, all sixteen arithmetic defect payloads and the
  complete 10,080 witness set;
- the `4,928/5,120/0` nonempty normalization profile;
- the 5,056-node quotient and its sixteen components;
- all 15,840 homological and 453,600 mixed peaks;
- wrong-degree, changed-witness, omitted-witness and changed-summary
  re-sealed forgeries;
- non-cycle `C_2`, malformed residual and unknown-rule refusals;
- exact dependency/nonclaim surface, pyflakes and deterministic digest.

The independent review also passes, followed by both prerequisite
regressions in the activated `apoly` conda environment:

- **Experiment 230:** all 33 Work-2-31 combined-interface gates pass, with
  its parent digest unchanged;
- **Experiment 203:** the complete Work-2-4 cycle spaces pass again, including
  all `2^19/2^10/2^3` states, torus `80,216,064` local peaks and all fixture
  component partitions and adversarial controls.

No predecessor module or log was modified.

## 7. Independent review record

`experiments/review231_probe.py` produced eight findings:

| id | finding | disposition |
|---|---|---|
| R1 | independently enumerated all 512 raw `C_0` masks, edge toggles, peaks and parity components | recorded |
| R2 | rebuilt all sixteen full PD rows from the fundamental, cap-product and point masks | recorded |
| R3 | recomputed the `2^29`, sixteen-component and `2^25` component-size products from the three factor censuses | recorded |
| R4 | raw-XOR replayed every one of 10,080 edge/face witness histories and reproduced `4,928/5,120/0` | recorded |
| R5 | independently rebuilt and BFS-partitioned the 5,056-node quotient into sixteen components of 316 | recorded |
| R6 | recomputed all 453,600 mixed joins and endpoint residuals through raw bit arithmetic | recorded |
| R7 | independently derived the normalization counts from all oriented defect transports | recorded |
| R8 | re-sealed a semantic forgery and checked the exact dependency/nonclaim boundary | recorded |

The review imports only the new module and its frozen dependencies, uses its
own raw adjacency and parity calculations for the independent claims, and
passes all eight findings.

## 8. Nonclaims

- The `2^29` count and its sixteen components are an exhaustive product of
  exhaustive factors; they are not a materialized traversal of every product
  state.
- The explicit quotient covers only the named base carrier, its 315 guarded
  one-move endpoints, their inverses and all sixteen full residuals.
- Arithmetic/arithmetic peaks and deeper arithmetic paths are not handled.
  Therefore there is no global combined confluence, completion, termination
  or normal-form claim.
- A surface has no primitive `C_3 -> C_2` rule in this fixture.  The absence
  of degree-two normalization is part of the theorem, not a missing case.
- `Phi_M` is not made invariant and no correction or universal repair is
  constructed.  Its full measured defect drives the transport.
- The result is over `F_2` for the named 3x3 torus and its named bases only.
  No `Z` coefficient, other-manifold, cover, embedding, dimension-3,
  `Phi`-recovery or succinctness claim is made.
- Works 2-23--2-30 remain the separate bounded `Z`-coefficient arithmetic
  coherence record.  This work neither retracts them nor silently merges
  their coefficient system with this `F_2` interface.

## 9. Recommended next scope

The next logical cut is a **bounded arithmetic/arithmetic square layer for
this same full graded `F_2` interface**:

1. retain the frozen Work-2-31 base carrier and 315 forward move descriptors;
2. enumerate every pair whose supports are disjoint and whose transported
   second move remains guarded after the first, stopping after the two move
   orders (no unrestricted depth search);
3. require the two arithmetic endpoints to be literally or canonically the
   same labelled carrier and replay both composed full-PD transports for all
   sixteen residuals;
4. retain degree-zero and degree-one boundary normalizations between the two
   transported graded cycles, with literal equality in degree two;
5. enumerate the interaction of each certified arithmetic square with the 45
   homological rules, while reporting overlapping pairs as outside this cut.

This directly addresses the only local-peak family omitted here, with a clear
finite stopping rule and without conflating the separate integral
Works-2-23--2-30 analysis or claiming global confluence.
