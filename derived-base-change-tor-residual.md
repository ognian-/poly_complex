# Derived base change and the Tor residual

Status: established at Work 2202.

The free resolution `P_d=[Z --d--> Z]` of `Z/d` gives an exact one-cell
model of nonflat base change.  Tensoring it with `F_p` yields

`F_p --(d mod p)--> F_p`.

If `p` divides `d`, both `H1` and `H0` have dimension one.  The degree-zero
class is `(Z/d) tensor F_p`; the degree-one class is
`Tor_1^Z(Z/d,F_p)`.  Replacing derived tensor by ordinary tensor keeps the
first and silently deletes the second.  If `p` does not divide `d`, both
groups vanish.  Tensoring with `Q` is also acyclic, as flatness predicts.

For `d=6`, the exact bad-prime locus is `{2,3}`.  This supplies a concrete
derived Beck--Chevalley residual: a coefficient square may agree after
ordinary degree-zero observation while its derived comparison carries an
extra Tor class.  The calculation is bounded and perfect; no unbounded or
arbitrary-stack base-change theorem is claimed.
