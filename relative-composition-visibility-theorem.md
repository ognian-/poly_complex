# Relative Composition and Visibility Theorem

Status: proved for the finite real polynomial family below at Work 2525.

Let (m=m_1+\cdots+m_\ell) be any finite ordered occurrence partition, and
let (q:\mathbb R[t]^m\to\mathbb R[t]^\ell) sum coordinates in each block.
Start with the two-term absolute presentation

\[
 \operatorname{diag}(1,tI_m),
\]

trim its split unit, apply (q) in both chain degrees, and base-change along
(\mathbb R[t]\to\mathbb R, t\mapsto0).

Then:

1. relative trim, occurrence fold, and coefficient base change form exact
   commuting chain-map faces;
2. the label presentation is (tI_\ell), so
   \(\operatorname{Fitt}_0(\operatorname{coker}tI_\ell)=(t^\ell)\), and
   Fitting support commutes with the (t=0) base change;
3. the derived fibre has (H_1=H_0=\mathbb R^\ell), with the upper copy
   supplied by \(\operatorname{Tor}_1\); support alone does not recover it;
4. the target metric `diag(1/m_i)` makes (q) a coimage isometry, and
   (q^*Hq) is the fibre-constant projector.  The complementary variance
   projector has rank (m-\ell);
5. forgetting any of these sidecars is represented by a residual face, not by
   an inverse.

All 127 ordered partitions with (1\le m\le7) were checked exactly.  The
matrix proof is uniform in (m), so bounded enumeration is a hostile audit,
not the theorem's logical basis.

The reflective grammar found the first native route only at length four and
made its thirteen sidecar endpoint types visible.  Native reconstruction then
generalized the fixture to every finite partition.  This is a successful use
of reflection: it proposes where to look and retains all routes, but it never
proves a route.  Predictable e-process wealth likewise schedules checks only;
the chain identities, Fitting determinant, Tor calculation, and orthogonal
projector establish the mathematics.

Disconnected strategy components do not by themselves mean a missing
adapter.  Here most are distinct residual endpoints.  `AttachRelift` and
`OccurrenceRelift` remain genuinely absent because they would have to restore
data erased by relative trim or occurrence aggregation.  The newly exposed
`Fitting-multiplicity` residual and higher Hessian transversality are proper
successor grammar fields.
