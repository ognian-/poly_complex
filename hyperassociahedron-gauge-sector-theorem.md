# Hyperassociahedron gauge-sector theorem

Status: promoted finite/general quotient observation at Work 1787.

The multiplicative subgroup `G` acts diagonally on coherent source tuples:

\[
 g\cdot(a_1,\ldots,a_n)=(ga_1,\ldots,ga_n).              \tag{GS.1}
\]

Every partial sum is multiplied by `g`, so its quotient class is unchanged.
Consequently every bracketing history is fixed, and a diagonal `G`-orbit
lies inside one connected component of the source/history incidence graph.

The converse fails.  In the 120 disconnected `F_7/{+-1}` panels:

- 75 have two components, each containing one global sign orbit;
- 45 have two components containing respectively one and two sign orbits.

Thus reduced `H_0` is not merely the orbit count of the original quotient
gauge.  It detects a relative-history sector formed after several partial
sums have been observed.

This is a useful fold distinction.  The global gauge is a source symmetry;
the history component is an observer-dependent residual after composition.
Object-per-dimension should store both:

\[
 (r_{\rm gauge},r_{\rm history},r_{\rm component})
\]

rather than calling all three the fibre of the same quotient.

