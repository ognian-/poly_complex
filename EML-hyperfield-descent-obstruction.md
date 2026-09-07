# EML--hyperfield descent obstruction

Status: sharp finite analytic obstruction at Work 1782.

Let `q:C->R_nonnegative` be modulus, the quotient by the unit-circle
multiplicative subgroup.  The induced addition is the triangle hyperfield
relation.  The EML primitive

\[
 E(x,y)=e^x-\Log y
\]

does not descend to a function of `q(x),q(y)`.

Two exact counterexample pairs suffice.  First, `x=1` and `x=-1` have the
same modulus and `y=1`, but

\[
 |E(1,1)|=e,
 \qquad
 |E(-1,1)|=e^{-1}.                                       \tag{ED.1}
\]

Second, `y=1` and `y=-1` have the same modulus and `x=0`, but on the principal
logarithm chart

\[
 |E(0,1)|=1,
 \qquad
 |E(0,-1)|=|1-i\pi|=\sqrt{1+\pi^2}.                      \tag{ED.2}
\]

The first obstruction is phase/real-part information before exponentiation;
the second is phase and branch information before logarithm.  Allowing all
representatives gives an exact relational pushforward, but not a useful
unary macro unless those residuals remain typed.

There is nevertheless a positive local adapter.  Once `exp(x)` and `Log(y)`
have been evaluated in a guarded analytic chart, their final difference
descends through the triangle hyperfield:

\[
 \big||e^x|-|\Log y|\big|
 \le |e^x-\Log y|
 \le |e^x|+|\Log y|.                                     \tag{ED.3}
\]

Hyperfields therefore enrich guarded EML readout; they do not replace EML's
domain, phase, or logarithm-cover semantics.

Works 1775--1782 close the source/quotient foundation gate with three
positive structures—finite quotient hyperfields, residual transfer, and
relational ETP—and two sharp boundaries: strong morphism failure and unary
EML descent failure.

