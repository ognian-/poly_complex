# Work 213 — the preregistered evidence tournament

Status: complete.

Date: 2026-08-28.

Ninth work of the Interacting Resolution Base-Change campaign.

## 1. Outcome

Work 213 applies the Work-205 rubric without changing its seven criteria or
25-point weight total.  The seven probes become six declared lanes by
aggregating Works 206 and 211, which operate on the same factor/COPY carrier.
No other probes are merged or dropped.

The result is:

| lane | works | score | rank |
|---|---:|---:|---:|
| interacting index | 208 | **24** | 1 |
| factor | 206, 211 | 22 | 2 |
| guarded EML | 207 | 22 | 2 |
| branch | 209 | 21 | 4 |
| observer/extraction | 212 | 21 | 4 |
| proof repair | 210 | 18 | 6 |

The interacting-index lane wins because it is the only lane combining a
literal base-change family, exact hypothesis controls, actual shared
incidence, and finite observation at ambient size (10^{12}).

The theorem candidate is not inferred from the score.  It must be constructed
in Work 214 and reviewed independently in Work 215.

## 2. Scoring discipline

The frozen criteria are:

| criterion | weight |
|---|---:|
| literal base change | 5 |
| exactness | 5 |
| hypothesis discrimination | 4 |
| cross-lineage recurrence | 3 |
| obstruction quality | 4 |
| lazy scalability | 2 |
| construction cost | 2 |

Each component records both supporting evidence and the datum needed to
reopen its shortfall.  No lane receives points for a field merely because
another lane possesses it.

## 3. Why interaction wins

Work 208 supplies literal common source and target states between neighboring
blocks, rather than a disjoint pointwise lift.  Every observed fold,
subdivision, collapse, and homotopy square is exact.  The disjoint control
changes (H_0), and the missing-halo control ceases to be a subcomplex.  A
trillion-sized ambient family requires zero ambient scans.

Its one-point shortfall is equally important: the generic abstraction has
not yet been proved, and the indexed construction itself has only the factor
resolution sector.

## 4. Why the runners-up are necessary

The promotion rules require two independent typed sectors.  The factor and
EML lanes provide them:

* the factor fold survives geometric subdivision with compatible deformation
  retracts;
* the guarded EML fold survives a unimodular target-plus-kernel splitting.

Their very different vertical comparisons expose the two natural theorem
variants:

1. strict chain-isomorphism base change;
2. compatible deformation-retract base change.

Both retain noncommuting controls with otherwise plausible vertical maps.

## 5. Selected theorem target

Work 214 is authorized to attempt:

> **Typed interacting resolution base change.** For a strictly commuting
> square of finite free integral chain folds, vertical chain isomorphisms
> induce kernel and cone isomorphisms; compatible vertical deformation
> retracts induce kernel and cone deformation retracts. Incidence-closed
> finite observations of a symbolic interacting family inherit the result
> objectwise without ambient enumeration.

The mandatory hypotheses separately name:

* the chain complexes and horizontal folds;
* strict forward and collapse squares;
* vertical isomorphism or deformation-retract data;
* fold-compatible homotopies;
* semantic guards and typed interfaces; and
* incidence closure for indexed observation.

The mandatory controls are a noncommuting square with good vertical maps, a
disjoint equal-semantic family, and an observation missing its boundary halo.

## 6. What does not enter the theorem

Branch transport, proof constructors, factor completeness, canonical cost,
and dimension ontology are excluded.  This is not because those lanes are
dead:

* branch has the affine (pi i) correction and jet/value separation;
* proof has a clean additive constructor discipline;
* factor has a prime conormal direction and modular refinements;
* observer extraction has typed admissibility and Pareto selection.

They remain independent decorations, possible corollaries, or future theorem
targets.  The tournament freezes evidence, not their ontologies.

## 7. Verification

The gate pins all seven probe sources and report digests, checks every score
against the frozen maximum, verifies the unique winner and tied runners-up,
and attacks rubric drift, silent probe loss, winner manipulation, theorem
preclaim, sector erasure, falsifier erasure, and ontology collapse.

The report identifier is

```text
Coh_poly/work213-base-change-evidence-tournament/v1
```

with digest

```text
6752069f0a670277738972dcca98f4acf0689a4c1610eb77476e94632814862c
```

Work 214 must now prove the selected bounded theorem and its indexed
corollary, not merely restate the tournament result.
