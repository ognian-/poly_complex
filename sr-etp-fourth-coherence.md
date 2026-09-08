# Fourth-rank SR/ETP external-product coherence

Status: general Koszul mechanism with finite exact audit at Work 2080.

For disjoint addressed generator lists `L` and `R`, the external-product
Koszul complex splits by bidegree:

\[
K(L\sqcup R)_n
=
\bigoplus_{p+q=n}K(L)_p\otimes K(R)_q.
\tag{ETP.80.1}
\]

A mixed four-generator wedge has type `(1,3)`, `(2,2)`, or `(3,1)`.  Its
oriented boundary is the alternating sum of four degree-three cells, and the
next boundary vanishes by pairwise cancellation:

\[
d_3d_4=0.
\tag{ETP.80.2}
\]

Across the 64 bounded SR pairs there are 673 mixed degree-four cells: 192 of
type `(1,3)`, 289 of type `(2,2)`, and 192 of type `(3,1)`.  Their boundaries
contain 2,308 mixed and 384 pure factor faces.  The pure faces are
load-bearing in the `(1,3)` and `(3,1)` strata; discarding them would not be a
subcomplex.

Three disjoint blocks supply a complementary associativity test.  All 512
bounded triple joins have the same addressed generator list under either
parenthesization, and all 4,096 degree-three cells using one generator from
each block satisfy `d^2=0`.  Thus the SR join and its Koszul/ETP realization
carry the same strict external-product associator as the Stanley proof fibre,
although the two proof species are not identified.

Flipping one boundary sign breaks `d^2=0`, confirming that the orientation is
structural.  The theorem applies to Koszul complexes over commutative rings;
it does not identify an external join with the direct-sum subword complex.

Evidence: [coherence certificate](evidence/SR-ETP-fourth-coherence-v1.json).
