# A derived spectral-category receiver

Status: finite algebraic construction with guarded metric shadows. Date:
2026-09-10.

## Definition

For a finite augmented algebra \(R\to k\), the project-native **Derived
spectral-category receiver** is the packet

\[
 \mathfrak S_N(R)=
 \bigl(\operatorname{Perf}_{dg}(R),\mathcal D_{sg,dg}(R),
 B_{\le N}(R),D_N,\operatorname{Tr}D_N^{2j},L_{R/k},
 \operatorname{Tor}^R(k,k),R_{C^*}\bigr).
\]

Here \(B_n(R)=R\otimes\bar R^{\otimes n}\) is the **normalized bar**
resolution, and a declared basis and inner product produce
\(D_N=d+d^\dagger\) on its finite truncation.  The even power sums are exact
singular-value data.  The dg categories, Tor, and cotangent types carry
invariant content; the adjoint and finite Hodge numbers depend on the chosen
basis.  Nilpotent multiplication is not a bounded faithful star
representation, so this is **not a Connes spectral triple**.

The normalized bar differential is functorial under augmented algebra maps
and satisfies \(d^2=0\) by associativity.  The dg singularity receiver is the
Drinfeld quotient

\[
 \mathcal D_{sg,dg}(R)=D^b_{dg}(\mathrm{mod}\,R)/
 \operatorname{Perf}_{dg}(R).
\]

## The Theory 112 Artin pair

For the **lci Artin fibre**
\(R_{ci}=\mathbb Q[x,y]/(x^2,y^2)\), tensoring the two rank-one hypersurface
resolutions gives

\[
 P_k^{R_{ci}}(z)=(1-z)^{-2},\qquad \beta_n=n+1.
\]

This is **linear Betti** growth (complexity two), while its cotangent complex
is perfect of amplitude \([-1,0]\).

For the **square-zero Artin fibre**
\(R_{sq}=\mathbb Q[x,y]/(x,y)^2\), the minimal first-letter resolution has
degree \(n\) basis the words of length \(n\) in \(x,y\).  Hence

\[
 P_k^{R_{sq}}(z)=(1-2z)^{-1},\qquad \beta_n=2^n,
\]

giving **exponential Betti** growth and a nonperfect cotangent tail.

The cutoff-two **finite Hodge fingerprints** compute exact ranks, nullities,
\(\operatorname{Tr}(D_N^2)\), and \(\operatorname{Tr}(D_N^4)\).  They
separate the two chosen based algebras.  This is useful computational data,
but it is explicitly **basis-dependent** and is not promoted to a derived
invariant.

In the **dg quotient**, the residue field remains nonperfect in both cases.
Its self-extension/Tor growth distinguishes polynomial complexity from
exponential complexity, even though ordinary self-adjoint C-star
representations reduce both schemes to the same point.

> **Freeze evidence, not ontology.**
