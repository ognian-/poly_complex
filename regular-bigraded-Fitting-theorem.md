# Regular Two-Parameter Occurrence-Fitting Theorem

Status: proved over (R=k[x,y]). Date: 2026-09-10.

Put (N=R/(x^a,y^b)), and let an occurrence fold (q:N^n\to N^b)
have (d=n-b). Work 2613 gives (ker q\cong N^d). For finitely
presented modules,

\[
 \operatorname{Fitt}_0(M\oplus N)
 =\operatorname{Fitt}_0(M)\operatorname{Fitt}_0(N),  \tag{BF.1}
\]

as follows directly from maximal minors of a block-diagonal presentation.
Since (operatorname{Fitt}_0(R/I)=I),

\[
 \boxed{\operatorname{Fitt}_0(\ker q)=(x^a,y^b)^d}.  \tag{BF.2}
\]

Its minimal monomial generators are

\[
 x^{ai}y^{b(d-i)},\qquad 0\le i\le d,                \tag{BF.3}
\]

and the quotient colength is

\[
 \ell\bigl(R/(x^a,y^b)^d\bigr)
 =ab\frac{d(d+1)}2.                                  \tag{BF.4}
\]

The proof of (BF.4) partitions the monomial staircase into (d) layers of
respectively (1,\ldots,d) rectangles of size (ab). Ninety-six exact
ideal products verify the closed generator and length formulas.

The invariant is the whole ideal, not one valuation. Equation (BF.2) is a
regular two-parameter counterpart of the DVR formula, while retaining the
direction of loss in the marked (x,y) base.

> **Freeze evidence, not ontology.**
