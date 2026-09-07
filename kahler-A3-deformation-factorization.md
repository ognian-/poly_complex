# The universal \(A_3\) deformation and factorization carrier

Status: active notebook. Date: 2026-09-07.

## 1. Four support strata and their stabilizers

For the equioriented chain \(Q=(1\to2\to3)\), put

\[
 M_{(a,b)}=(k\xrightarrow{a}k\xrightarrow{b}k),\qquad
 (g_1,g_2,g_3)\cdot(a,b)
 =\left(\frac{g_2}{g_1}a,\frac{g_3}{g_2}b\right).
\tag{A3D.1}
\]

### Proposition 1 (support classifies the scalar \(A_3\) orbit)

The quotient stack

\[
 \mathfrak M_{(1,1,1)}(A_3)
 =[\mathbb A^2/\mathbb G_m^3]
\tag{A3D.2}
\]

has four coarse orbits, indexed exactly by
\(\operatorname{supp}(a,b)\subseteq\{12,23\}\). Their stabilizers and
decompositions are

| support | representative | representation | stabilizer |
|---|---:|---|---|
| none | \((0,0)\) | \(S_1\oplus S_2\oplus S_3\) | \(\mathbb G_m^3\) |
| \(12\) | \((1,0)\) | \([1,2]\oplus S_3\) | \(\mathbb G_m^2\) |
| \(23\) | \((0,1)\) | \(S_1\oplus[2,3]\) | \(\mathbb G_m^2\) |
| \(12,23\) | \((1,1)\) | \([1,3]\) | diagonal \(\mathbb G_m\) |

Proof. Every nonzero arrow can be normalized successively along the tree:
choose \(g_1=1\), then \(g_2=a^{-1}\) when \(a\ne0\), and choose \(g_3\)
to normalize \(b\) when \(b\ne0\). Zero arrows remain zero, so support is
both complete and invariant. The stabilizer scheme equations are

\[
 a(g_2-g_1)=0,\qquad b(g_3-g_2)=0.
\tag{A3D.3}
\]

Each supported edge identifies its two adjacent gauge factors. Because a
subgraph of a path is a forest, a support of size \(s\) leaves exactly
\(3-s\) connected components and hence stabilizer
\(\mathbb G_m^{\,3-s}\). This is a scheme proof over every base field;
the finite-field panels below are reconstruction controls, not the source
of the theorem. \(\square\)

The coarse four-point support quotient loses both the stabilizer dimensions
and the specialization order from the open orbit through the two axes to
the split point. Those are retained by the quotient stack.

> **Freeze evidence, not ontology.**
