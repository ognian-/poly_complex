# K3 paper: claims and proof dependencies

The paper is `manuscript-v2.md`. Its proof is written mathematics supported
by exact computations. No proof-assistant verification or external peer review
is asserted.

| Statement | Proof in this package | Essential source or independent evidence |
|---|---|---|
| The specified complex K3 is the Kummer of the specified cyclic-three quotient | §§2–3 and Appendix A | Actual graph maps and integral extension; Kummer comparison and Huybrechts Corollary 14.3.10 |
| \(T(A)=U+U(3)\), \(T(Y)=U(2)+U(6)\) on the nonisogenous locus | §3 and Appendix A | Actual quotient lattice; fibre height calculation; Morrison Theorem 2.2 |
| Comparison extends to smooth rank jumps | End of §3 | Relative graph and integral local systems, restricting to the extra algebraic classes' orthogonal complements |
| Explicit sextic function field | §4 | Translation, inversion, universal resolvent and stabilizer-generation proof |
| Radical-free rational correspondence | §5 | Actual polynomial substitution and differential trace; rational coefficients versus integral action distinguished |
| Specialized and generic arithmetic nonisomorphism | §5 and Appendix B | Good reduction, resolved counts, Rybakov's Kummer formula and lisse specialization |
| The carrier lies in the known \((1,3)\)-polarized Kummer model class | §6 and [source comparison](../k3-source/receiver-comparison-v1.md) | Actual ample divisor, marked period matrix and corrected HNS model theorem |
| Known methods versus candidate contribution | Introduction, §6 and [priority matrix](../k3-source/priority-matrix-v1.md) | Three pinned primary model texts; exact-object priority remains unresolved |

`reproduce_v1.py` checks the polynomial, finite group and point-count
calculations. The [reproduction guide](REPRODUCIBILITY.md) states the execution
and authority boundaries.

The original double-plane donor marking and the individually computed CM
lattice remain available in the historical Theory439 packet. They are not
additional theorem claims of this focused paper. The current source adapter
accepts a CM parameter only for the polarization calculation.

The remaining construction problem is an explicit coordinate comparison over
a specified sufficient field, with its full divisor descent cocycle. The
analytic theta substitution supplies an intermediate model but does not solve
that algebraic problem. Integral Chow coefficients and further CM classifications
remain distinct extensions. These are retained in the campaign's complete
frontier; the paper does not claim to settle them.
