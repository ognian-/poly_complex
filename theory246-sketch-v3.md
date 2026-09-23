# Theory 246 — driven V3 construction search and manual adjudication

`apoly/theory246_sketch_v3.py --write` ran the common
`common-atlas-search/v3` driver against the **published Theory 245 atlas**
and grammar, with a small explicit Theory 246 preview overlay.  It loaded
three exact content-addressed parent payloads (`t245-client-join`,
`t189-theory`, `t213-theory`) and checked their payload digests.  The
overlay is not retrospectively inserted into the parent atlas.

The same-\(X\) query found a three-input route through the parent join
record and the proposed curve-product and filtered-comparison faces.
Its preview higher-cell horn had all incidence IDs present.  Typed
ConstructionSketch composition then produced one complete **plan**:
`RanCurveJoin → PairCurveClosure → FilteredFermatSquare`.  Completion means
that the declared interfaces and guards fit.  The actual mathematical
authority comes from the separate receiver-local proof in
[the join closure](theory246-fermat-join-closure.md) and
[same-\(X\) comparison](theory246-same-x-period.md), not from search.
This route is retained alongside Ran's independent geometric argument
and Shioda's known broader Fermat result; it does not replace them with
a shortest path.

The arbitrary-octic chart remains a partial plan with precisely
`NonsplitHodgePersistence` and `NativeReplacementCycle` missing.
The explicit nonsplit IVHS separator shows that persistence is false
for one labelled class and one tangent; it does not fill the other hole.
The prime/Fox/factor query found the virtual prime tower but its
preview horn is incomplete at `t246-unconstructed-uniform-mass`.
Typed construction independently reports a
`UniformExceptionalMassCertificate` hole.  The rising-factorial
gamma-ratio encoding is a complete **algebraic encoding** with the
explicit residual `no-digit-normality-from-gamma`.

Hostile variants were executed: changing the curve-divisor object to
`other-X` blocks the special-fibre complete route, and deleting the
`same-Fermat-X` hard guard also blocks it.  Eight receipt checks pass.
The preview Hodge horn's `complete` field asserts only incidence
existence.  Neither a retrieved horn nor a syntactically complete plan
constitutes a Chow, period, or asymptotic proof.

This search was useful as a **visibility and missing-input test**: it
kept the 3+3 join in the same-object diagram, resisted the false
gamma-to-normality promotion, and exposed the precise nonsplit and
uniformity ports.  The all-pair 5701 count and 180 closure were found
by mathematical/finite-character analysis, not by the V3 ranker.
Search bounds are the frozen Theory 245 atlas, this overlay and rule
table, depth eight, three holes, and 24 retained routes per chart.
`automatic_promotions=0`.
