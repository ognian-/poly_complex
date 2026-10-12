# Independent reconstruction of the filtered-extension hostile

This addendum follows the frozen CM source read and primary packet. It does not
modify that packet or promote a new classification theorem.

Let B=k[[t]], K=k((t)), with k of characteristic0, and V=k e1+k e2.
For an integer m>0 retain the lattice

    Lambda=B e1+B(t^(-m)e1+e2) ⊂ V tensor K.

Its intersection with K e1 is B e1 and its projection to K e2 is B e2.
Thus inclusion and projection give a strict exact lattice extension with trivial
endpoint lattices. The determinant of its displayed basis is1, while the
smallest entry valuation is−m. Its elementary-divisor valuations relative to
the standard lattice are therefore−m,m.

Compute the induced decreasing filtration directly, using
Fil^j V= image(t^j Lambda intersect B² → B²/tB²). Write a general vector as
(t^j a+t^(j−m)b,t^j b), with a,b in B.

* For j≤−m, both residue coordinates can occur, so Fil^j V=V.
* For −m<j≤m, integrality forces the second residue to vanish, and e1
  still occurs; hence Fil^j V=k e1.
* For j>m, both residues vanish.

In particular gr^0 V=0. Both endpoint lines have gr^0=k, so the graded
sequence has the nonexact form0→k→0→k→0. This is an explicit rank-two
calculation; no inference about exactness comes from ranks of the unfiltered
sequence. For m=0 the lattice is the standard lattice and the hostile disappears.

The construction works with B_dR^+, its residue C, and t the period parameter.
The source's extension/rigidification result realizes m=1 in its BKF category.
That geometric realization is a source import; the filtration computation above
is independent. Its exact range also fixes the convention without relying on
an extracted PDF's typography. The source erratum preserves CM classification
because its rational CM subcategory is semisimple. This non-CM extension does
not contradict that restriction, admissible Dieudonne exactness, or an explicitly
strict receiver-local filtration map.
