# Marked-grove response-information theorem

Let \(G\) be a connected finite graph with positive edge conductances and
ordered boundary \(B\).  Write \(I=V\setminus B\),
\(\Phi_B=\det L_{II}\), and let \(\Psi_{ij\mid B}\) be the weighted sum of
spanning forests whose induced boundary partition has the single nonsingleton
block \(\{i,j\}\).

For distinct \(i,j\in B\),

\[
 \boxed{-\Lambda_B(i,j)=\frac{\Psi_{ij\mid B}}{\Phi_B}.}
\]

Indeed, the bordered determinant of \(L_{II}\) is
\(\Phi_B\Lambda_B(i,j)\) by the block determinant identity, while the
oriented all-minors matrix-tree theorem identifies its negative with
\(\Psi_{ij\mid B}\).  The diagonal follows from
\(\Lambda_B\mathbf1=0\).

In log-conductance coordinates, wherever \(\Psi_{ij\mid B}>0\), every
derivative order is therefore

\[
 \boxed{
 \partial_{e_1}\cdots\partial_{e_k}\log(-\Lambda_B(i,j))
 =\kappa_{\Psi_{ij\mid B}}(e_1,\ldots,e_k)
  -\kappa_{\Phi_B}(e_1,\ldots,e_k).}
\]

Repeated edge indices are allowed.  If \(\Psi=0\), the rational identity is
retained but logarithmic coordinates are not introduced.

There is a second factorization.  Regard \(\Lambda_B\) as the Laplacian of
the effective boundary graph with conductances
\(q_{ij}=\Psi_{ij\mid B}/\Phi_B\).  Applying the matrix-tree theorem to that
graph and using
\(\det\Lambda_B^{\widehat b}=\tau_G/\Phi_B\) gives

\[
 \boxed{
 \tau_G\Phi_B^{|B|-2}
 =\sum_{T\text{ spanning tree on }B}
   \prod_{\{i,j\}\in T}\Psi_{ij\mid B}.}
\]

Thus the global tree partition factors as a tree assembled from pair-marked
grove channels, with the rooted-forest partition correcting their shared
interior denominator.  This is the exact factorization bridge between the
full response operator and its scalar relative-information determinant.

The executable certificate is
[evidence/marked-grove-response-theorem-v1.json](evidence/marked-grove-response-theorem-v1.json).

> **Freeze evidence, not ontology.**
