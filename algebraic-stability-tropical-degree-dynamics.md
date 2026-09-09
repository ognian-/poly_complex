# Algebraic stability is a tropical degree recurrence

Status: exact theorem and hostile control at Work 2240.

The polynomial automorphism

\[
H(x,y)=(y,y^2-x)
\]

has inverse \((x^2-y,x)\).  If the coordinate degrees before an iterate are
\((a,b)\) with \(2b>a\), then the next degrees are

\[
(a,b)\longmapsto(b,2b).
\]

Starting from \((1,1)\), after the first step the strict inequality persists,
so induction gives

\[
\deg H^n=2^n.
\]

This is algebraic stability read as a max-plus/tropical Lyapunov recurrence.
Exact expansion through six iterates confirms degrees through 64 and the
predicted leading support.

The triangular shear \(T(x,y)=(x+y^2,y)\) is the hostile control.  It has
degree two but every positive iterate still has degree two, not \(2^n\).
Matching the first iterate therefore cannot establish algebraic stability.

