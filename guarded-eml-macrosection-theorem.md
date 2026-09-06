# Guarded EML macrosection and arithmetic-carry comparison

Status: proved for positive-real and finite root-of-unity charts. Date:
2026-09-06.

Write the EML operation as

\[
 E(x,y)=e^x-\log y.
\]

After the usual EML compilation of the constants and arithmetic macros, the
derived macro

\[
 \operatorname{Log}(y)=1-E(0,y)
\tag{EM.1}
\]

is exactly the chosen local logarithm.  It must be typed by a domain avoiding
zero and by a branch section of the exponential cover.  It is not a new
global logarithm and it does not make raw EML associative.

## Section curvature

On a multiplication chart closed under the products being used, let
\(s\) be the branch supplied by (EM.1).  Its factor set is

\[
 c_s(a,b)=\frac{s(a)+s(b)-s(ab)}{2\pi i}\in\mathbb Z.
\tag{EM.2}
\]

The section-curvature theorem immediately gives

\[
 c_s(a,b)+c_s(ab,d)=c_s(b,d)+c_s(a,bd).
\tag{EM.3}
\]

For \(s'=s+2\pi i q\),

\[
 c_{s'}=c_s+q(a)+q(b)-q(ab).
\tag{EM.4}
\]

On \(\mathbb R_{>0}\), the real logarithm is a strict group homomorphism and
the curvature is zero.  On a root-of-unity chart, the least-angle section has
nonzero integer carry.

## Exact arithmetic bridge

For every \(n\ge2\), there is a commuting extension diagram

\[
\begin{array}{ccccccccc}
0&\to&n\mathbb Z&\to&\mathbb Z&\to&\mathbb Z/n&\to&0\\
&&\downarrow nk\mapsto2\pi ik&&
\downarrow m\mapsto2\pi im/n&&
\downarrow[m]\mapsto e^{2\pi im/n}\\
0&\to&2\pi i\mathbb Z&\to&\mathbb C&\xrightarrow{\exp}&\mathbb C^\times.
\end{array}
\tag{EM.5}
\]

The top ordered-residue factor \(n\lfloor(a+b)/n\rfloor\) maps to the bottom
logarithmic carry \(2\pi i\lfloor(a+b)/n\rfloor\).  Thus arithmetic carry and
logarithmic carry are not merely analogous: on this guarded chart they are
transported by an exact morphism of extensions.

For overlapping branch charts, their transition \(t_{ij}\) and operation
curvatures satisfy the existing mixed law

\[
 c_j-c_i=d_{\rm op}t_{ij}.
\tag{EM.6}
\]

This places branch degree and operation degree in one bicomplex without
collapsing them.

## Negative control

Raw EML is not associative even on positive real inputs:

\[
 E(E(0,1),1)=e,
 \qquad E(0,E(1,1))=0.
\]

Therefore (EM.3) belongs to the guarded logarithm macrosection, not to
arbitrary reassociation of EML trees.  The macro also supplies no
differentiation or integration constructor.

> **Freeze evidence, not ontology.**
