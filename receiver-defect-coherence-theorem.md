# Receiver-defect coherence theorem

Status: proved for finite positive rational receivers. Date: 2026-09-06.

Receiver failure has two different degrees.

1. A negative Hall slack is a dual-cone certificate that no nonnegative
   receiver exists.
2. When receivers exist and a natural section (s) is chosen, its
   composition curvature

   \[
   \kappa(f,g)=s(f)\star s(g)-s(fg)
   \tag{1497.1}
   \]

   is a signed transport with zero outer marginals.  It therefore lies in
   the circulation kernel of the composite marginal complex.

Associativity of (\star) forces the exact higher identity

\[
 \kappa(fg,h)+\kappa(f,g)\star s(h)
 =\kappa(f,gh)+s(f)\star\kappa(g,h).
\tag{1497.2}
\]

Thus selector curvature is not arbitrary error: it is a coherent
kernel-valued two-cell.  It vanishes for all 49 composable pairs of feasible
active (2\times2\) uniform supports.  The (2\times3\times2) panel of Work
1495 is the first tested active-support size at which it is nonzero.  A
nonuniform third stage makes every term of (1497.2) executable and leaves a
nonzero common side.

The smallest connected (2\times2) Hall obstruction uses three edges and
has slack (-1/3).  It cannot be a curvature because no section exists.
Existence obstruction and section coherence therefore occupy distinct ranks
in the receiver complex.

> **Freeze evidence, not ontology.**
