# Nested Multigraded Loss-Cocycle Theorem

Status: proved. Date: 2026-09-10.

Let \(\pi:n\to b\) and \(\rho:b\to c\) be adjacent-block occurrence
coarsenings over a filtered module \(N\). Their sum maps fit into a split
exact sequence

\[
 0\to\ker q_\pi\longrightarrow\ker(q_\rho q_\pi)
 \longrightarrow\ker q_\rho\to0.                    \tag{NC.1}
\]

Surjectivity follows by applying any block-coordinate section of \(q_\pi\)
to an element of \(\ker q_\rho\). Its kernel is \(\ker q_\pi\). The maps are
strict for componentwise filtrations, so

\[
 L_{\rho\pi}=L_\pi+L_\rho.                            \tag{NC.2}
\]

For \(N=k[x,y]/(x^a,y^b)\), three consequences coexist:

\[
\begin{aligned}
H_{\ker(q_\rho q_\pi)}&=(n-c)H_N,\\
\operatorname{Fitt}_0\ker(q_\rho q_\pi)
 &=I^{n-c}=I^{n-b}I^{b-c},\\
\dim\operatorname{Tor}(-,k)&=(n-c)(1,2,1).
\end{aligned}                                        \tag{NC.3}
\]

Hilbert series add, Fitting ideals multiply, and Koszul Tor vectors add.
They are distinct observers of the same split sequence. The existence of a
coordinate section makes the sequence split, but that section is not
canonical under block symmetries; the relift lane retains its choice fibre.

All \(3^{n-1}\) nested adjacent coarsenings for each \(1\le n\le9\)—9,841
chains in total—satisfy the three laws exactly.

> **Freeze evidence, not ontology.**
