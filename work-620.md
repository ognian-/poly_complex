# Work 620 — Spherical-lift visibility boundary

Status: complete. Date: 2026-09-01.

The noncanonical four-cell choice is now located exactly.

Let \(Y_A\) be the three-skeleton after the \(2d\) three-cells and before
the \(d\) four-cells. Then

\[
\pi_2(Y_A)=M_A,\qquad H_3(\widetilde Y_A)=\operatorname{im}S_A\cong R^d.
\]

Because \(Y_A\) is three-dimensional, Whitehead's exact sequence gives

\[
\boxed{
0\longrightarrow\Gamma(M_A)\longrightarrow
\pi_3(\widetilde Y_A)\xrightarrow{h}H_3(\widetilde Y_A)
\longrightarrow0.}
\]

The spherical preimages of one prescribed column of \(S_A\) therefore form
a torsor under \(\Gamma(M_A)\). The ordered \(d\)-tuple of raw four-cell
lifts forms a

\[
\boxed{\Gamma(M_A)^d\text{-torsor}.}
\]

There is no preferred origin. Relative coordinates
\(\delta\lambda\in\Gamma(M_A)^d\) require a reference lift, and compatible
self-equivalences or four-cell basis changes may identify raw tuples.

The size is already substantial. With \(M_A=(\mathbb Z/N^2)^d\),

\[
|\Gamma(M_A)^d|=
\begin{cases}
N^{d^2(d+1)},&N\text{ odd},\\
2^{d^2}N^{d^2(d+1)},&N\text{ even}.
\end{cases}
\]

At rank one this gives 8 raw lifts for \(N=2\), 9 for \(N=3\), and 288
for the \(N=12\) spaces.

Cellular boundaries see only Hurewicz images. Hence \(D_4=S_A\) for every
lift tuple. Integral homology, Smith data, finite cyclic base changes,
incidence graphs, unit or fixed-weight Hodge spectra, Fourier blocks, and
chain torsion are all constant on this torsor.

This blindness can hide real topology. The classical pair

\[
S^2\vee S^4=S^2\cup_0e^4,qquad
\mathbb{CP}^2=S^2\cup_\eta e^4
\]

has identical cellular chain complexes and identical unit cellular Hodge
spectra. Yet, for generators \(x\in H^2\) and \(y\in H^4\),

\[
x^2=0\quad\text{on }S^2\vee S^4,qquad
x^2=y\quad\text{on }\mathbb{CP}^2.
\]

Thus the first legitimate datum beyond chains is the attaching-lift orbit in
the Hurewicz fibre. Its first computable shadows are cup/Hopf and Whitehead
products, followed by the next Postnikov invariant, \(\pi_4\), and secondary
operations.

The Hopf control proves that chain blindness can matter; it does not prove
that distinct raw lift choices in the \(X_A\) family yield distinct homotopy
types. That classification remains open rather than frozen either way.

> **Freeze evidence, not ontology.**
