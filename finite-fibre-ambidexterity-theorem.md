# Finite-fibre ambidexterity theorem

Status: proved for finite sets with rational weights. Date: 2026-09-05.

Let (p_i:X_i\to Y), (1\le i\le m), be finite maps. Suppose that over
each (y\in Y) every fibre has the same cardinality (c_y>0):

\[
|p_i^{-1}(y)|=c_y
\quad\text{for every }i.
\tag{1}
\]

Form the fibre product

\[
P=X_1\times_Y\cdots\times_YX_m.
\]

## Theorem

Give every tuple over (y) weight

\[
c_y^{-(m-1)}.
\tag{2}
\]

Then pushforward along every projection (P\to X_i) is the unit weight on
(X_i). Equation (2) is the unique weight constant on each product fibre
with this property.

Indeed, fixing one coordinate leaves (c_y^{m-1}) choices, so its total
weight is one. Uniqueness follows from the same count.

Equal fibre cardinality is necessary for simultaneous unit pushforward. For
two finite fibres of sizes (a,b), any common weighted correspondence has
total mass (a) when pushed to unit weight on the first side and (b) when
pushed to unit weight on the second. Hence (a=b).

## Two native realizations

1. In Theory 75, direct and staged coefficient expansions over a monomial
   (mu) have equal cardinality (c_mu). The theorem gives the complete
   bipartite (1/c_mu) filler and its (m)-way
   (c_mu^{-(m-1)}) associator.
2. Over (mathbb F_q), every realization of a derived relation endpoint is
   an affine torsor for an excess space (E). Its fibre cardinality is
   (q^{\dim E}), so (2) gives (q^{-e}) and the full-flag normalizer.

Thus the coefficient and trajectory fillers are instances of one
ambidextrous finite-span law. The theorem uses ordinary finite cardinality;
it does not yet assert groupoid cardinality, infinite-field measure, or
positive semantics for signed packets.

> **Freeze evidence, not ontology.**
