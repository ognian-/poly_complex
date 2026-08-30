# Work 460 — ETP stable proof dynamics

Status: complete. Date: 2026-08-30.

## Outcome

ETP passes the independent higher-dynamics transfer, but not as a term-level
terminal attractor.  The relevant object is the **vertical proof-choice
fiber** over fixed source and target terms.

Two parallel proof paths give a rank-one path cycle.  The exact panels are:

~~~text
panel                                      (H0,H1,H2,H3)
Work126 macro / literal expansion            (1,0,0,0)
Work126 E4 short / long                       (1,1,0,0)
Work126 E46 Peiffer siblings                  (1,1,0,0)
two external fillers, no comparison           (1,0,1,0)
two fillers plus Work453 rewrite:3             (1,0,0,0).
~~~

The declared Work126 macro-expansion `rewrite:2` kills its proof-path cycle.
No cell is inferred for the short/long or Peiffer pairs, so their cycles
remain.  Two parallel `rewrite:2` fillers create a secondary class; the
declared direct-versus-pasted `rewrite:3` kills exactly that class.

All five panels have the same term-level directed SCC profile.  Higher proof
cells therefore change stable proof alternatives while remaining invisible
to terminal SCC analysis.

## Boundary

No frozen Work126 magma constructor is added.  The Work453 cells retain their
external dg signature.  Equality of semantic endpoints continues to infer
no proof cell.

The ETP result strengthens the attractor proposal into a two-level form:

~~~text
term dynamics
    with a vertical cellular fiber of derivations and higher comparisons.
~~~

~~~text
report  Coh_poly/work460-etp-stable-proof-dynamics/v1
digest  03c2780f03bc0d16a101a84c778372c897e9a1f9f8793861579745d0fd0df434
~~~

> **Freeze evidence, not ontology.**
