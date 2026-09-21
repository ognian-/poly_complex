# Theory 230 normalizer/Weil independent report

Role: fresh normalizer--parahoric--Weil attacker. The role made no repository edits and had proposal-only authority.

## Exact receiver

For the eight chambers \(C\) of the selected \(W(3,3)\) apartment, its order-32 normalizer fits into the nonsplit sequence

\[
1\to K\cong C_2^2\to N\to D_8\to1.
\]

The full arrow-faithful transformation-groupoid algebra over \(R=\mathbf Z[1/3]\) is

\[
A_{\rm full}=R^C\rtimes N,
\]

of rank 256, noncanonically \(M_8(R[K])\). Each Hom set has four arrows and each chamber has isotropy \(K\).

The ambient graph homology \(H=H_1(W(3,3),R)\) has rank 81 and action kernel \(Z=\{\pm I\}\subset K\). Therefore the observer-minimal faithful receiver is

\[
A_{H_1}=R^C\rtimes(N/Z),
\]

of rank 128, noncanonically \(M_8(R[C_2])\). The residual extension \(1\to C_2\to N/Z\to D_8\to1\) is still nonsplit. The bare \(D_8\) algebra has rank 64 and cannot receive the ambient action.

The exact kernel character is \((81,9,9,81)\). Over \(\mathbf Q\),

\[
H|_K\cong45\mathbf1\oplus36\varepsilon.
\]

For a trace-nine kernel element, \(a-I\) has integral rank 36 with 36 unit Smith factors, and retains rank 36 modulo 2, 3, and 5. Thus even where the characteristic-two trace gap disappears, the action remains nontrivial.

## Weil and Newton guards

On the split finite \(\mathbf F_3\) fixture Frobenius is trivial, so the constant-Weil Lefschetz values on \(K\) are

\[
1-\chi_H=(-80,-8,-8,-80).
\]

This is only a bounded control. Apartment isotropy \(K\) is not Galois inertia. A hostile tame-inertia model \(C_4\) has

\[
\sigma\gamma\sigma^{-1}=\gamma^3=\gamma^{-1},
\]

so replacing a semidirect Weil law by a direct product fails.

Because \(N/Z\) acts transitively on \(C\), an equivariant diagonal idempotent internal to \(R^C\) is only zero or one. A Newton selector must be attached on an external label factor \(C\times B_\mu\), where \(1_C\otimes\delta_b\) is a pointwise multiplier, not a convolution idempotent.

## Source-interface verdict

The parahoric paper proves a canonical convolution-monoidal equal-/Witt-characteristic equivalence for constructible motives and a realized Satake comparison, geometrically over an algebraic closure. The Newton paper proves, under its abelian-type, good-prime, hyperspecial, simply-connected-derived and central hypotheses and for sufficiently large \(n\), a stabilized Frobenius--Hecke formula on one Newton stratum.

They have a meaningful \(G=\mathrm{GSp}_4,p=3\) common specialization but do not directly compose. Missing are a full-normalizer finite-link restriction, finite-field/Weil descent, a normalized sheaf--function map, enriched-to-scalar Satake transport, genuine \(B(G,\mu)\) labels, and local-to-global trace passage. The enriched receiver must feed the local \(p\)-factor \(h_p\chi_{b,n}\), not the away-from-\(p\) operator \(f^p\).

Source tree pins: `2609.05123v1` = `9ed74125...2ba60d349`; `2609.18665v1` = `82f7b4a4...02b1f864`. The main agent independently reconstructs the finite groupoid in `apoly/theory230_inertial_weil.py`.
