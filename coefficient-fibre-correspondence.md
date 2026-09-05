# Coefficient-fibre correspondence for nested forests

Let (L) and (R) be the direct and staged configuration sets of a nested
grove identity. Each configuration has a labelled-edge exponent vector
(mu), and contributes the monomial (x^mu) with coefficient one. Theory 74
implies

\[
\sum_{\ell\in L}x^{\mu(\ell)}=
\sum_{r\in R}x^{\mu(r)}.
\tag{1}
\]

Hence (L_mu) and (R_mu) have the same finite cardinality (c_mu) for
every exponent vector. This yields two explicit refinements.

1. Given total orders on labelled configurations, match the (k)-th member of
   (L_mu) with the (k)-th member of (R_mu). The resulting span has
   bijective projections and works over every coefficient ring. It is
   canonical relative to the orders, but not invariant under arbitrary
   relabelling.
2. Over coefficients in which (c_mu) is invertible, use the full fibre
   (L_mu\times R_mu), assigning every pair weight (1/c_mu). Both
   pushforwards give unit weight to every source configuration. This coupling
   is symmetric under every permutation of either fibre, but is a weighted
   correspondence rather than a bijection.

Both refinements preserve the entire original-edge multiset and can retain
the two factor histories. Neither supplies a local edge-switching algorithm:
the monomial fibre is a global observer. This distinction is part of the
theorem, not a defect hidden by scalar equality.

For any finite family (A^0,\ldots,A^k) of unit-coefficient expansions of
the same polynomial, the symmetric construction extends to

\[
\prod_i A^i_\mu
\quad\text{with weight}\quad c_\mu^{-k}.
\tag{2}

Every projection has fibre size (c_mu^k), so it pushes forward to unit
weight. These multiway fibres will provide the higher coherence of three or
more nested parenthesizations.
