# Marked-grove minor, total-unimodularity, and factorization theorem

Status: proved for generalized labelled marked groves and all 215 frozen
matroidal supports. Date: 2026-09-06.

## Minor closure

If a homogeneous marked-grove support is the basis set of a matroid \(M\),
the two terms in deletion--contraction realize its abstract minors with the
following typed cases:

- for an ordinary element, specialization realizes \(M\setminus e\) and
  differentiation realizes \(M/e\);
- for a loop, deletion realizes both minors and differentiation is zero;
- for a coloop, contraction realizes both minors and specialization is zero.

Because boundary labels are allowed to remain distinct on a contracted
vertex, the resulting object stays in the generalized marked-network
category.  Hence

\[
 \boxed{\text{matroidal generalized marked-grove supports are minor-closed}.}
\tag{MU.1}
\]

This is support-matroid closure.  It does not say that the original injective
boundary embedding survives contraction.

## Maximal certificates are actually totally unimodular

Every Work 1499 certificate contains a displayed identity basis and has all
maximal minors in \(\{0,\pm1\}\).  Consider any nonzero \(k\times k\) minor,
using row set \(R\).  It cannot contain an identity column supported outside
\(R\).  Adjoin the complementary identity columns indexed by
\(R^c\).  The resulting maximal determinant equals the original determinant
up to sign.  Therefore every square minor lies in \(\{0,\pm1\}\):

\[
 \boxed{\text{all 215 frozen positive certificates are TU}.}
\tag{MU.2}
\]

Deletion transports a TU representation by deleting a column whenever rank
is retained.  Contraction pivots on a unit entry and removes its row and
column.  Loops use deletion; coloops use the contraction representation for
both abstract minors.  TU is preserved in every case.

The executable artifact checks every square minor of all 215 matrices and
all 1,170 single-element deletion/contraction representations against their
abstract basis supports.

## Factorization

Loops are absent variables and coloops are monomial factors.  More generally,
for a direct sum on disjoint edge sets,

\[
 P_{M_1\oplus M_2}(x)=P_{M_1}(x_{E_1})P_{M_2}(x_{E_2}).
\tag{MU.3}
\]

The frozen `G010`, partition `0|12`, has edge zero a loop and edge three a
coloop:

\[
 P=x_3(x_1x_2+x_1x_5+x_2x_4+x_2x_5+x_4x_5).
\tag{MU.4}
\]

A two-component parallel-edge marked network realizes

\[
 (x_0+x_1)(x_2+x_3),
\]

providing an exact direct-sum control.  These factorization ports connect the
marked-grove polynomial ring to matroid components without claiming that
every irreducible polynomial factor is a graph component.

> **Freeze evidence, not ontology.**
