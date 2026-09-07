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

## 2. The tangent complex resolves the two extension directions

The infinitesimal gauge action is the hereditary-quiver complex

\[
 C^\bullet_{a,b}=
 \left[
 k^3\xrightarrow{d_{a,b}}k^2
 \right],
\qquad
 d_{a,b}=
 \begin{pmatrix}
 -a&a&0\\
 0&-b&b
 \end{pmatrix},
\tag{A3D.4}
\]

in degrees \((-1,0)\).

### Proposition 2 (degree-resolved deformation ranks)

There are canonical identifications

\[
 H^{-1}(C^\bullet_{a,b})=\operatorname{End}(M_{a,b}),\qquad
 H^0(C^\bullet_{a,b})=\operatorname{Ext}^1(M_{a,b},M_{a,b}),
\tag{A3D.5}
\]

and \(\operatorname{Ext}^{q}=0\) for \(q\ge2\). If
\(s=|\operatorname{supp}(a,b)|\), then

\[
 \operatorname{rank}d_{a,b}=s,\qquad
 \dim\operatorname{End}=3-s,\qquad
 \dim\operatorname{Ext}^1=2-s.
\tag{A3D.6}
\]

Proof. For a quiver without oriented cycles, the standard projective
resolution gives the two-term deformation complex
\(\bigoplus_i\operatorname{End}(V_i)\to
\bigoplus_{e:i\to j}\operatorname{Hom}(V_i,V_j)\), with differential
\((\xi_i)\mapsto(\xi_jM_e-M_e\xi_i)\). This gives (A3D.4), identifies its
kernel and cokernel with End and Ext1, and proves hereditary vanishing above
degree one. Its two nonzero rows have distinct endpoint pivots and are
linearly independent, so the rank is exactly the number of supported
arrows. \(\square\)

The Euler difference

\[
 \dim\operatorname{End}-\dim\operatorname{Ext}^1=1
\tag{A3D.7}
\]

is constant and therefore blind to both rank jumps. The separate
cohomological degrees retain them.

## 3. The split Kodaira--Spencer map remembers characters

Let \(\chi_{12}(g)=g_2g_1^{-1}\) and
\(\chi_{23}(g)=g_3g_2^{-1}\). At the split point, both the normal
representation and the extension space split as

\[
 N_0\mathbb A^2
 =k_{\chi_{12}}\oplus k_{\chi_{23}},\qquad
 \operatorname{Ext}^1(S_1\oplus S_2\oplus S_3,-)
 =\operatorname{Ext}^1(S_1,S_2)\oplus
  \operatorname{Ext}^1(S_2,S_3).
\tag{A3D.8}
\]

### Proposition 3 (character-split Kodaira--Spencer isomorphism)

For the displayed universal family, the Kodaira--Spencer map is the
\(\mathbb G_m^3\)-equivariant isomorphism

\[
 \operatorname{KS}_0(\alpha,\beta)
 =\alpha\delta_{12}+\beta\delta_{23}.
\tag{A3D.9}
\]

The two summands are intrinsic weight spaces because
\(\chi_{12}\ne\chi_{23}\). Once generators of the two normal and Ext lines
are requested, character-preserving framings form the diagonal torsor
\((\mathbb G_m)^2\). If the character splitting is discarded, arbitrary
vector-space identifications instead form a \(\operatorname{GL}_2\)-torsor.

Proof. Pull back along
\((a,b)=(\alpha\varepsilon,\beta\varepsilon)\) over dual numbers.
Infinitesimal gauge terms multiply arrows already divisible by
\(\varepsilon\), so they vanish modulo \(\varepsilon^2\). Baer addition and
scalar multiplication agree coordinatewise with the two arrow
coefficients. Under a vertex re-framing, both the arrow coordinate and its
extension class transform by the same character, which proves
equivariance. The distinct exponent vectors
\((-1,1,0)\) and \((0,-1,1)\) prevent an equivariant mixing of the lines.
\(\square\)

At the \(a\)-axis only the transverse \(b\)-direction survives in Ext1;
at the \(b\)-axis only the transverse \(a\)-direction survives. On the open
stratum Ext1 vanishes. Thus the same statement restricts correctly to every
support stratum, rather than asserting a constant rank-two classification.

## 4. The composite path is a second-response detector

The length-two path carries the derived coordinate

\[
 c=ba,\qquad \chi_{13}=\chi_{12}\chi_{23}.
\tag{A3D.10}
\]

For \(a(t)=a_0+\alpha t\) and \(b(t)=b_0+\beta t\),

\[
 b(t)a(t)=b_0a_0+(b_0\alpha+a_0\beta)t+\alpha\beta t^2.
\tag{A3D.11}
\]

### Proposition 4 (response order jumps with support)

The differential \(dc=(b,a)\) has rank zero at the split point and rank
one on either axis and the open stratum. At the split point, the first
nonzero response is the mixed Hessian

\[
 d^2c\big((\alpha,\beta),(\alpha',\beta')\big)
 =\alpha\beta'+\alpha'\beta,
\qquad
 \operatorname{Hess}(c)=
 \begin{pmatrix}0&1\\1&0\end{pmatrix}.
\tag{A3D.12}
\]

Consequently the composite is invisible to the rank-two linear
Kodaira--Spencer observer at the origin but is recovered by its symmetric
second response. On the \(a\)-axis it sees the transverse \(b\)-class with
coefficient \(a\), and on the \(b\)-axis it sees the transverse \(a\)-class
with coefficient \(b\).

This order statement is sharp. The families \((a,b)=(t,t)\) and
\((t,2t)\) have the same zero composite first jet, but composite
second-order coefficients \(1\) and \(2\). Thus the linear composite jet
cannot replace the arrow-wise KS pair.

> **Freeze evidence, not ontology.**
