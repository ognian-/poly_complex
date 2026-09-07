# The valued tower embeds into an existing perfectoid chart

The project already uses the actual perfectoid field

\[
 K=\widehat{\mathbb Q_3(3^{1/3^\infty})}.
\]

For each displayed precision `n=1,2,3`, field inclusion induces

\[
 \mathbb Q_3^*/(1+3^n\mathbb Z_3)
 \longrightarrow
 K^*/(1+3^n\mathcal O_K).
\]

The map is injective on the base-field chart because the extended normalized
valuation gives

\[
 \mathbb Q_3\cap3^n\mathcal O_K=3^n\mathbb Z_3.
\]

Its image has integer valuations.  The target also has fractional strata in
`Z[1/3]`, such as the class of `3^(1/3)`, so the port is proper.  Field
inclusion transports hyperaddition witnesses colaxly; no strong or
surjective morphism is asserted.

This lets the new cancellation-depth tower act as a concrete coefficient
subchart in the already realized perfectoid ComparisonNerve.  It does not
construct perfectoidness, prove inverse-limit effectivity, identify a tilt,
supply completed-solid descent, or manufacture an untilt/period map.

Evidence: [guarded port certificate](evidence/perfectoid-valued-hyperfield-port-v1.json).

> **Freeze evidence, not ontology.**
