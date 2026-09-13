# Solid regular concentration without ambient duality

Claim 138.108. The ambient group satisfies condition (FF), despite having
infinite $2$-cohomological dimension.  To see this, take the normal core of a
torsion-free analytic open subgroup.  Its finite-coefficient cohomology groups
are finite; the quotient is finite; and the Lyndon--Hochschild--Serre spectral
sequence has finite entries in every fixed total degree.  Hence every
$H^q(G,M)$ is finite for finite continuous $M$.

The archived profinite-to-solid theorem therefore identifies the profinite
cohomology from Claim 138.106 with the internal solid object

\[
\mathbf H^q_{\underline{\mathbf Z_2}}
  (G,\underline{\Lambda_G})\cong
\begin{cases}
\underline{\mathbf Z_2},&q=3,\\
0,&q\ne3.
\end{cases}
\]

Nevertheless, the solid-duality paper defines Cohen--Macaulayness using three
conditions together: finite cohomological dimension, regular-coefficient
concentration, and flatness of the top object.  Its equality of profinite and
solid cohomological dimensions leaves the ambient dimension infinite.
Therefore $G$ is not solid Cohen--Macaulay and Theorem A cannot make it a
solid duality group.

This supplies the exact separator

\[
\boxed{\text{regular concentration}\;\not\Rightarrow\;
       \text{Cohen--Macaulay}\;\not\Rightarrow\;\text{duality}}
\]

when the finite-dimension guard is absent.  The first implication sign denotes
failure of inference, not failure of the computed concentration.

> **Freeze evidence, not ontology.**
