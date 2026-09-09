# Valuation arithmetic needs a cancellation residual

Status: exact finite theorem at Work 2224.

For a positive rational weight vector \(\alpha\), the laboratory uses the
monomial valuation

\[
\nu_\alpha(P)=-\max_{m\in\operatorname{supp}P}\langle\alpha,m\rangle.
\]

On a bounded family of rational polynomials it verifies

\[
\nu(PQ)=\nu(P)+\nu(Q),\qquad
\nu(P+Q)\geq\min\{\nu(P),\nu(Q)\}.
\]

The second relation can be strict.  With weights \((2,1)\),

\[
P=x+y,qquad Q=-x-y+1
\]

have valuation \(-2\), while \(P+Q=1\) has valuation zero.  Define the
finite cancellation excess

\[
\kappa(P,Q)=\nu(P+Q)-\min(\nu(P),\nu(Q)).
\]

Then \(\kappa=2\) for this pair.  Tropical minimum gives the lower bound;
the residual says how much the leading face cancelled.  This is precisely
the information that a hyperaddition or leading-coefficient fibre must keep.

Newton support, leading face, valuation, and cancellation are therefore four
different resolutions of one polynomial cell.  None alone replaces the
others.

