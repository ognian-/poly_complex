# Polynomial factorization controls valuation walls and proof paths

Status: exact finite synthesis at Work 2242.

The relation disk uses

\[
P(y,z)=y^2+yz=y(y+z),\qquad Q(z)=z^2=z\cdot z.
\]

These factorizations are simultaneously visible in four structures:

1. the polynomial ring records exact multiplication and coefficients;
2. the Newton support records exponent geometry;
3. a weight \((b,c)\) gives
   \(\deg_{b,c}P=b+\max(b,c)\) and \(\deg_{b,c}Q=2c\);
4. the ETP cell records the two automorphism factorizations
   \(B\circ A=C\circ B\).

The wall \(b=c\) changes the leading monomial of \(P\), while coefficient
cancellation on that wall is information below the Newton support.  Thus
factorization gives the valuation apartment a finite wall arrangement, and
the valuation selects which factor/monomial controls a reduction.

No unique factorization claim is transferred to automorphism composition:
the whole point of the relation disk is that two distinct compositional
factorizations coexist.  Ring factorization and proof-path factorization are
adjacent but typed differently.

