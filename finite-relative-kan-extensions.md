# Finite relative Kan extensions with visible comma witnesses

Status: ordinary pointwise theorem; exact finite `Set` laboratories at Work
2121.

For `K:C->D` and `F:C->Set`, the pointwise formulas are

\[
 (\operatorname{Lan}_K F)(d)
   =\operatorname*{colim}_{(K\downarrow d)}F\pi,
 \qquad
 (\operatorname{Ran}_K F)(d)
   =\operatorname*{lim}_{(d\downarrow K)}F\pi .                     \tag{2121.1}
\]

The campaign stores each tagged colimit witness and each compatible limit
tuple before taking cardinality.  The unit `F -> K* Lan_K F` and counit
`K* Ran_K F -> F` are part of the packet; a completed endpoint is never
mistaken for a native source object.

## Endpoint-inclusion laboratory

Let `C={0}` include as the initial object of `D={0<1}`, and let `F(0)` have
two elements.  The left comma category is a singleton at both targets, so
the left extension carries the two elements forward.  The right comma is a
singleton at `0` and empty at `1`, so the right extension has two elements at
`0` and the one-element terminal set at `1`.

The asymmetry is structural:

\[
 \operatorname{colim}_{\varnothing}F=\varnothing,
 \qquad
 \operatorname{lim}_{\varnothing}F=1.                              \tag{2121.2}
\]

## Disconnected-comma laboratory

Map two discrete source objects to one target.  For fibres of sizes two and
one, the left Kan value is their tagged coproduct of size three, whereas the
right Kan value is their Cartesian product of size two.  Merely recording
that both source objects reach the target loses which totalizer is being
used.

## Boundary

Equation (2121.1) is standard where the required (co)limits exist.  The
executable implements finite posets and finite sets only.  It does not claim
derived, enriched, sheaf, or scheme-valued Kan extensions.

> **Freeze evidence, not ontology.**  Empty and disconnected comma
> categories remain first-class carriers, because they explain extension
> residuals rather than representing exceptional errors.

