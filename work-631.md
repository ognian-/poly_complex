# Work 631 — ETP proof-filler fibres

Status: complete. Date: 2026-09-01.

ETP now has an exact fibre theory rather than only a geometric analogy.

For

\[
C_3\xrightarrow{d_3}C_2\xrightarrow{d_2}C_1,
\qquad d_2d_3=0,
\]

and a proof boundary \(z\in\operatorname{im}d_2\), the set of fillers is

\[
\mathcal F_z=d_2^{-1}(z).
\]

Translation by \(Z_2=\ker d_2\) is free and transitive. If fillers differing
by a higher proof \(d_3u\) are identified, then

\[
\boxed{\mathcal F_z/B_2\text{ is an }H_2
=\ker d_2/\operatorname{im}d_3\text{-torsor}.}
\tag{ETP.1}
\]

The operation graph forgets both \(d_2\) and \(d_3\). Retaining proof
boundaries \(d_2\) still does not retain which differences among proofs are
filled by \(3\)-dimensional coherences.

The complete frozen rank-at-most-two panel contains 944 complexes:

| field | complexes | nonzero \(H_2\) | \(H_2\)-dimension histogram |
|---|---:|---:|---|
| \(\mathbb F_2\) | 144 | 56 | \(88,52,4\) in dimensions \(0,1,2\) |
| \(\mathbb F_3\) | 800 | 168 | \(632,164,4\) in dimensions \(0,1,2\) |

After that enumeration, the first property-defined coherence pair occurs
over \(\mathbb F_2\):

\[
d_2=\begin{pmatrix}0&1\end{pmatrix},\qquad
\mathcal F_1=\{(0,1),(1,1)\}.
\tag{ETP.2}
\]

With

\[
d_3=\binom00,
\]

the two fillers remain inequivalent and \(H_2\cong\mathbb F_2\). With

\[
d_3=\binom10,
\]

their difference is filled, so there is one proof class and \(H_2=0\).
The operation graph, proof cells, and proof-boundary map are identical; only
the higher coherence changes.

The comparison with the \(X_A\) secondary residue is now precise:

\[
\begin{array}{ccl}
\text{ETP}&:&
H_2(C_\bullet)=\ker d_2/\operatorname{im}d_3,\\[1mm]
X_A&:&
H^1\!\left(
\operatorname{Hom}_R(C_3,\Gamma M_A)
\to\operatorname{Hom}_R(H_3,\Gamma M_A)\right)\\
&&\cong\operatorname{Ext}^1_R(B_2,\Gamma M_A).
\end{array}
\tag{ETP.3}
\]

Both are quotients of fillers by higher changes, but one is chain homology
and the other is a derived cochain obstruction. This is an explicit adapter,
not an identification.

The coefficient ring matters decisively. Every short exact sequence of
vector spaces splits, so the corresponding Ext\(^1\) vanishes over the
fields used by the ETP census. The nonzero \(X_A\) pinch residue is
arithmetic and nonsemisimple. Thirty-three integral controls recover

\[
\left|\operatorname{Ext}^1_{\mathbb Z}
(\mathbb Z/N,\mathbb Z/L)\right|=\gcd(N,L).
\tag{ETP.4}
\]

Thus ETP gained a genuine higher-coherence classifier, while the comparison
also explains why a field-valued proof model cannot reproduce the
arithmetic attaching obstruction by itself.

~~~text
proof complexes                 944
integral Ext controls            33
checks                           22 / 22
~~~

> **Freeze evidence, not ontology.**
