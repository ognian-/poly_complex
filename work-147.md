# Work 147 — minimal composable-adapter experiment record

Status: complete.

Date: 2026-08-27.

First work of the Composable Adapter Atlas / Second Bridge campaign.

## 1. Outcome

Work 147 implements the smallest record needed to ask whether adapters exist
and compose.  It freezes six probes:

1. the existing Work-146 colored-to-neutral map as calibration;
2. colored \(P_4\);
3. algebraic roots and EML;
4. factorization and chain/tensor realization;
5. Work2/current history coefficients; and
6. branching witness reconstruction.

The executable result is asymmetric:

- the Work-146 calibration is the only present complete adapter;
- colored \(P_4\) is the only new lane already sharing an integral chain type
  and coefficient object with its target;
- root/EML first needs a common branch cover;
- factorization first needs a chain or tensor realization;
- Work2/current first needs a nontrivial coefficient span; and
- branching first needs a sufficient restricted hypothesis.

This orders the experiments without freezing any lane as impossible.

## 2. Artifacts

- `apoly/composable_adapter_atlas.py` — production record, frozen candidate
  corpus, verifier, and focused overpromotion attacks;
- `apoly/composable_adapter_atlas_review.py` — independent clean
  reconstruction and lazy public comparison;
- `experiments/exp162_composable_adapter_atlas.py` — release gate;
- `composable-adapter-atlas.md` — campaign charter; and
- this report.

The production identifier is

```text
Coh_poly/work147-composable-adapter-atlas/v1
```

with report digest

```text
defbe6c7fb9c1bea348999fc2e8b87c0545fcb8885f23b7c681ba14fe4c9d764
```

and source SHA-256

```text
9475e53dab69027b0c3496046b8de478df020f95d69aad1487be3c0fd889d3a0
```

## 3. Evidence order

The record distinguishes:

```text
typed object
  -> compatible coefficients/domains/branches
  -> literal arrow
  -> checked semantic or chain square
  -> kernel/cokernel and connecting data
  -> checked composition/naturality
  -> supplied higher comparison cell.
```

No implication between adjacent rows is built into the record.  This matters
immediately:

- colored \(P_4\) has `id_Z` available at the coefficient level but no degree
  maps;
- factorization has a common polynomial denotation but no chain map;
- Work2/current has shared history vocabulary but no coefficient map; and
- the proposed composition triangles have `commutes=None`, not `False` and
  not `True`.

## 4. Calibration

The Work-146 map is retained with:

\[
\operatorname{id}_{\mathbb Z},\qquad
F_0,F_1,F_2,qquad
\operatorname{rank}K_\bullet=(0,3,0),
\qquad
\delta(1)=(1,-1,1).
\]

It proves that the protocol holds real map-level evidence.  It does not count
as the second adapter sought by this campaign.

## 5. Candidate corpus

| lane | readiness | literal boundary |
|---|---|---|
| colored \(P_4\) | chain-ready source missing | neutral \(P_4\) exists over \(\mathbb Z\), with \(H_2=\mathbb Z/2\); colored source and degree maps are unbuilt |
| root/EML | shared branch cover missing | no selected relation branch or named-patch EML compiler |
| factorization | chain/tensor realization missing | equal typed values do not supply the target realization |
| Work2/current | nontrivial coefficient map missing | \(\mathbb F_2^4\)/XOR and \(\mathbb Z^3\)/addition remain separate |
| branching | restricted hypothesis missing | common descendants do not reconstruct joint display |

The corpus is explicitly not complete.  It is sufficient to route the next
six works without inventing arrows.

## 6. Composition boundary

Two composition candidates are registered:

\[
C^{\rm fine}_{P_4}\to C^{\rm coarse}_{P_4}\to P_4
\]

and

\[
\{y^2=x\}\to\widetilde{\mathbb C\setminus\{0\}}
\to\text{EML root macro}.
\]

Every structural arrow in these candidates is currently unbuilt, except that
the direct relation-to-EML arrow is explicitly absent on the frozen evidence.
Neither triangle is declared commuting and neither has a supplied comparison
cell.

## 7. Exact absences

Nine arrows are retained as missing evidence:

- fine-to-coarse and coarse-to-neutral \(P_4\) maps;
- root relation to cover and cover to EML macro;
- circuit to chain/tensor realization;
- Work2 and current weights to a common coefficient target;
- branching terminal carrier to joint display; and
- candidate boundary to a higher comparison cell.

Every absence has a designated next work and
`permanent_impossibility=False`.

## 8. Independent review

The clean implementation imports no Work-147 production code before sealing
its result.  It reconstructs the source-pin boundary, seven decisive object
states, all six lane statuses, both unknown composition candidates, the
priority order, and the nine-arrow absence count.  Its lazy phase then checks
sixteen production projections.

The frozen seals are:

```text
review source  6413415ade0a5ae0fc1164b56ab21bb68d463d6652de2f7396d9c4c5ee7c8f33
clean          b5ce81e66cd19481132a5ac3f366ca9eae7c671797bc4a3d139e3644380dce23
public         67b3a71a8441b715fbc3e62f4a6068b156e7cb0d27f1add939b1aab167026d31
combined       1187173e260f65278b21b2b7a251ffb0bbd79e25e94f282a7db236bb01cb57cc
```

Eleven production mutations and eight clean-review mutations reject false
promotion of the protocol, candidate arrows, coefficient maps, branch
selection, commuting squares, and higher cells.

The release gate adds one independent resealing attack and passes in full:

```text
71 passed, 0 failed; 20 attacks rejected
```

## 9. Promotion boundary

Work 147 promotes the experiment record and priority ordering.  It does not
promote:

- a global adapter category;
- completeness of the corpus;
- a colored explanation of \(P_4\) torsion;
- a root branch or cover;
- a factorization chain realization;
- a Work2/current coefficient span;
- a branching converse;
- a commuting composition triangle; or
- a supplied higher cell.

Those are experiments, not assumptions.

## 10. Verification

The release gate replays all six proportional source pins, verifies both
frozen implementations, compares sixteen independently reconstructed public
projections, checks the typed readiness and absence boundaries, and reads the
charter/report surfaces.  Work 147 introduces no Lean theorem because it is a
schema and candidate-corpus work; the first generic statement is gated on the
literal tower sought in Work 149.
