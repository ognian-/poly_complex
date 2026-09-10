# A genuine flat lci/non-lci degeneration

Status: exact over \(\mathbb Q[t]\). Date: 2026-09-10.

Consider the **flat degeneration**

\[
 B=\mathbb Q[t,x,y]/(x^2,xy-t y^2,y^3).
\]

With lexicographic order \(x>y\), the displayed generators are a **Monic
Grobner** basis with leading monomials \(x^2,xy,y^3\).  Its three
**S-polynomials** reduce to zero.  Consequently the standard-monomial
**basis \((1,x,y,y^2)\)** makes \(B\) free of rank four over
\(\mathbb Q[t]\).  This is an exact flatness proof, not a fibre-length
heuristic.

## Generic and special fibres

On the **Generic fibre**, \(t\) is invertible and

\[
 (xy-t y^2)(x+t y)-x^2y=-t^2y^3.
\]

Thus **\(y^3\) is redundant**.  The two remaining quadrics have height two
and form a **regular sequence**, so the generic fibre is lci with cotangent
amplitude \([-1,0]\).

The **Special fibre** is

\[
 B_0=\mathbb Q[x,y]/(x^2,xy,y^3).
\]

Its height-two ideal has **three minimal generators**, so it is **not lci**.
It is the fibre product
\(\mathbb Q[x]/(x^2)\times_{\mathbb Q}\mathbb Q[y]/(y^3)\).  Alternating the
two hypersurface augmentation blocks gives the fibre-product reciprocal
identity

\[
 P_{B_0}(z)^{-1}=P_{\mathbb Q[x]/x^2}(z)^{-1}
 +P_{\mathbb Q[y]/y^3}(z)^{-1}-1=1-2z.
\]

Hence the **Poincare jump** is

\[
 \beta_n(B_{t\ne0})=n+1,\qquad \beta_n(B_0)=2^n.
\]

Both sides have length four and Hilbert function \((1,2,1)\).  Flatness does
not make lci status, cotangent perfection, or residue Tor growth constant.

## Derived Hodge response

The normalized bar matrices are polynomial in \(t\) and specialize
entrywise.  At cutoff two, their **Hodge response** is recorded by exact
**spectral moments** \(\operatorname{Tr}(D_t^2)\) and
\(\operatorname{Tr}(D_t^4)\), each a **polynomial in \(t\)**.  These based
moments see multiplication vary even where the underlying module and C-star
reduction remain constant.  Minimal Tor growth then supplies the intrinsic
wall residual.

> **Freeze evidence, not ontology.**
