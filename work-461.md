# Work 461 — guarded EML representation dynamics

Status: complete. Date: 2026-08-30.

## Outcome

The safe-real EML compiler admits a useful stable-choice interpretation, but
the stable object is a **guarded extraction atlas**, not an intrinsic
attractor of an elementary function.

The frozen Work 127 representations are parallel arrows out of a common
source.  They are not target-to-target rewrites.  Before cost is observed,
the multiplication source has two terminal representation states and the
reciprocal source has five.  Raw terminal SCCs therefore retain dominated
controls as if they were equally stable.

Exact monotone syntax comparison removes two such artifacts:

~~~text
M_opt    = (361, 723, 31, 79)       dominates M_base
Inv_opt  = (2296,4593,56,100)       dominates Inv_base,
~~~

where each vector is `(E gates, tokens, depth, DAG roots)`.  This is an
observer on a typed comparison panel, not a new semantic equality.

## Domain and policy atlas

The reciprocal alternatives expose the genuinely dynamic part:

| environment | selected exact representation |
|---|---|
| `x>0`, gate first | `R_positive`, 22 EML gates |
| `x<0`, gate first | `R_negative`, 186 EML gates |
| `x!=0`, branch forbidden | `Inv_opt`, 2296 EML gates |
| `x!=0`, gate first | two-piece sign atlas, worst branch 186 gates |
| `x!=0`, branch first | `Inv_opt` |
| `x=0` | no admissible reciprocal |

The branch-free and sign-atlas resource vectors are respectively

~~~text
(runtime branches, worst-case E gates) = (0,2296) and (1,186).
~~~

Neither dominates the other.  Two declared policies consequently stabilize
at different exact implementations of the same nonzero-real reciprocal.
The change at zero is a domain boundary, not evidence of a dynamical
bifurcation in the function itself.

## Representation boundary

Work 128's `direct5` target remains the other leg of the cospan

~~~text
safe arithmetic source -> safe-real EML
safe arithmetic source -> direct5.
~~~

No EML-to-`direct5` arrow is inferred.  This keeps language selection,
domain guards, and backend policy separate from semantic identity.

The transfer therefore passes in a qualified but useful form:

~~~text
semantic operation
    with a domain-indexed fiber of exact representations
    and a policy-indexed extraction of stable alternatives.
~~~

~~~text
report  Coh_poly/work461-eml-stable-representation-dynamics/v1
digest  df28f540c9602b2a6692c7a2bf4406524df929e96d72630aab88922521e7b876
~~~

> **Freeze evidence, not ontology.**
