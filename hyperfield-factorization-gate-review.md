# Polynomial, factorization, and matroid gate review

Works 1791--1799 now support one coherent coefficient picture.

The positive spine is:

\[
 \text{exact coefficients}
 \longrightarrow
 \begin{cases}
 \text{sign}\to\text{Krasner support},\\
 \text{valuation}\to\text{tropical coefficients},
 \end{cases}
\]

with zero relations transported to sign/Krasner hyper-sums and tropical
minimum ties.  This natively reconstructs one `Gr(2,4)` Pluecker circuit and
the `U(2,3)` Bergman tripod.

Five controls prevent over-promotion:

- hyperfield convolution is not an ordinary associative polynomial ring;
- a quotient hyperroot need not lift to the fixed source polynomial;
- sign multiplicity may strictly exceed real-root multiplicity;
- sign plus first valuation/residue data may miss a collision;
- support and trivial valuation do not recover orientation.

The resulting architecture is stronger than either a scalar invariant or an
untyped multivalued operation.  It consists of a coarse coefficient object,
a relational zero condition, and a witness/residue tower recording what the
coarse relation cannot reconstruct.

The [gate certificate](evidence/hyperfield-factorization-gate-review-v1.json)
audits the nine predecessor artifacts without replaying historical Works.

> **Freeze evidence, not ontology.**
