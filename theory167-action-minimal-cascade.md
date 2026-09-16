# Minimal occurrence-fibre cascade controller

Claim 167.18.  After changing the upper component to the count cuboid, the
named system has an exact cascade cover.  Among uniform finite controller
sets capable of recovering every named transition, the least possible
cardinality is

\[
 C_{\min}(\mathbf e)
 =\max_{\mathbf a}\prod_i {e_i\choose a_i}.
\]

Necessity follows because, inside a fixed exponent fibre, the enabledness
vector of the named add/remove alphabet distinguishes every labelled subset.
Any deterministic controller that merged two of them would give an incorrect
definedness answer for a letter on which they differ.  Hence it needs at
least the size of the largest fibre.

Sufficiency is constructive.  Lexicographically enumerate each fibre and
reuse controller symbols (0,ldots,C_{\min}-1) across different exponent
states.  From a valid pair ((\mathbf a,c)), decode its subset, apply the
named letter, and re-encode the target in its new fibre.  The valid pairs are
in bijection with the (2^k) detailed states and form an invariant partial
subsystem.

The minima are (2,2,1,4) for (12,18,30,36).  This improves the full-subset
controller used in the initial probe, while preserving its warning: the
formal product includes invalid pairs and is a cover, not an isomorphism.
Equivalently one may retain the varying family of fibres and avoid padding;
that is the action-groupoid formulation.

> **Freeze evidence, not ontology.**
