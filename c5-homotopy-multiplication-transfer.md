# Homotopy transfer of the `C5` Taylor multiplication

Status: established at Work 2199.

The Work 2167 homogeneous matching is replayed over the full polynomial
Taylor DGA, not over its scalar incidence shadow.  Every cancelled pivot is a
monomial unit `+1` or `-1`.  The resulting polynomial matrices `p,i,h`
satisfy

`p i=id`, `p d=d p`, `d i=i d`, `id-i p=d h+h d`

in all six augmented degrees.

The transferred binary operation is `m2=p mu(i tensor i)`.  The first
homotopy correction is the standard two-tree sum

`m3=-p mu(h mu(i-,i-),i-) + (-1)^|a| p mu(i-,h mu(i-,i-))`.

Exact polynomial arithmetic checks the DGA identities for `m2` and the
arity-three homotopy-associativity identity on every reduced basis tuple.
There are 22 nonzero intermediate terms `h mu(i-,i-)`, but their two-tree
projections cancel: the transferred `m3` and the `m2` associator both vanish
on all 1,344 tested triples.  Thus this contraction is strict through arity
three for a non-vacuous reason.  It does not claim that all higher `m_n`
vanish or that the chosen contraction is canonical.
