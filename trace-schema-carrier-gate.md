# The finite trace carrier reopens all four `R07/R09` instances

Status: guarded carrier review complete at Work 2103.

Works 2099--2102 supply the actual receivers that Wave III lacked.  The gate
therefore admits four guarded instances:

| candidate | receiver | exact guard |
|---|---|---|
| `R07::jet` | fixed finite pull--push with jet coefficients | fixed finite fibre and finite jet order |
| `R07::descent` | equivariant pullback witness span | finite action groupoids; representatives and arrows retained |
| `R09::dual` | reversed representative span | relation/correspondence dual, not an inverse function |
| `R09::descent` | orbit-to-target trace relation | all representatives retained; functional only under the target guard |

The descent guard contains a new separator.  For equivariant finite maps,
the diagonal group action transports the literal pullback witness bijection,
so Beck--Chevalley is a cell of action groupoids.  Coarse orbit sets need not
preserve the pullback.  If `T` and `X` are free `C2` torsors over a fixed
point, then

\[
 \#((T\times X)/C_2)=2,
 \qquad
 \#((T/C_2)\times(X/C_2))=1.                              \tag{TG.1}
\]

The missing coordinate is the relative group element.  It is retained by
the representative/action-groupoid span and erased by coarse quotienting.

This is a genuine reopening: the old rows explicitly said that no trace
base-change carrier or relational trace quotient had been identified.  The
new dispositions cite those carriers.  The global recursive parent schemas
remain prospective outside finite correspondences and finite action
groupoids.

Evidence: [gate certificate](evidence/Trace-schema-carrier-gate-v1.json).

