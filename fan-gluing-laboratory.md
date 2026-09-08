# Fan gluing is a typed totalization of affine toric charts

Status: standard fan-gluing theorem with exact `A1`, `P1`, `A2`, and `P2`
laboratories at Work 2126.

A fan `Sigma` supplies more than a face poset.  To every cone it assigns the
chart `U_sigma`, and to every face inclusion it assigns the localization open
immersion from Work 2125.  The fan axiom

\[
 \sigma\cap\sigma'\preceq\sigma,\sigma'                            \tag{2126.1}
\]

identifies the chart overlap with `U_(sigma intersect sigma')`.  Because all
coordinate rings embed in the torus group algebra `k[M]`, the transition
maps satisfy the triple-overlap cocycle.  Scheme gluing therefore produces
`X_Sigma` with its universal mapping property.

This is a guarded totalization of the affine-chart diagram.  Calling it a
generic colimit in an arbitrary category would discard the open-immersion
and cocycle hypotheses.

## Four exact models

- `A1` has one maximal ray chart `Spec k[x]` and its open torus
  `Spec k[x,x^-1]`.
- `P1` glues `Spec k[x]` and `Spec k[y]` along the torus by `y=x^-1`.
  The exponent cones `N` and `-N` meet only in exponent zero, recovering
  constant global regular functions.
- `A2` has one maximal quadrant chart `Spec k[x,y]`, with ray and torus
  localizations on its boundary.
- `P2` has three smooth quadrant charts.  Their exponent bases

  \[
  ((1,0),(0,1)),\quad((-1,0),(-1,1)),\quad((0,-1),(1,-1))
  \]

  are unimodular.  Exact transition matrices compose to the identity around
  the triple torus overlap.

## Observer--Kan reading

The observer fibre over the abstract `P2` face poset contains additional
objects: lattice embeddings, monoid charts, and compatible localization
cocycles.  Gluing totalizes one such fibre object.  Forgetting those objects
before totalization explains why a face complex alone cannot reconstruct the
toric variety.

## Boundary

Only the displayed ordinary toric schemes are executed.  Stacky fans,
nonnormal gluing, formal schemes, and derived gluing require distinct
carriers.

> **Freeze evidence, not ontology.**  Overlap maps and cocycles are stored as
> cells, not inferred from a shared list of cones.

