# Independent integral deck and rational-weight comparison

This follow-on advisory review is separate from the immutable main period
review. Its questions and inputs were frozen in `prospective-v1.json`; the
explicit support/weight proof and physical source context are preserved in
`premise-context-v1.json`. Root alone adjudicates, `automatic_promotions=0`.

The four integral deck matrices, the actual period-character intertwiner,
the primitive cumulative cohomological lattices of ranks10,40,60,84 and
the separate pure-weight intersection index `3^73` pass independent exact
reconstruction. The accepted obstruction is integral deck-equivariant
splitting along the specified rational weight sectors. It is distinct from
the actual cycle-producer index729 and from a classification of integral
mixed-Hodge extensions. Gamma powers were not used as a proof of weight.

I reconstructed the deck action without the primary basis constructor.
An attachment generator `B_v` translates to `B_(v+e_i)`, with the omitted
root represented by minus the sum of the other80 attachments. A native
torus basis cycle runs over all27 faces in its three increasing axes and
has its omitted coordinate0. Translation along a varying axis merely
permutes those faces. For the missing axis i, summing the oriented formal
four-cube boundaries in the slab `v_i=0` cancels every varying-axis face
and gives `(-1)^i*(T_i(1)-T_i(0))`. Consequently

`g_i T_i = T_i + (-1)^i sum_(v_i=0) B_v`.

This formula is a relation between retained3-cycles; its naming slab does
not add original C4 cells. Each perpendicular torus column has27 signed
attachment coordinates, with signs `+,-,+,-`. All336 resulting integral
columns, comprising28,224 entries, agree with the proposed matrices. Their
order3 and six pairwise commutation identities hold exactly. Replacing
their torus columns by an invariant coordinate summand would lose these
actual couplings.

The previously independently reviewed actual84-by160 period matrix is a
necessary new-proof input. I selected a fresh independent84-column minor
of its integral class matrix C and solved
`Q=P_minor*C_minor^(-1)`. The unique result agrees with the proposed
cohomological functionals and satisfies `Q*C=P` on every160 columns.
Each homogeneous projective character supplies its explicit eigenvalue
`ζ^(a_i)` under the corresponding deck pullback. All53,760 entries of
`Q*D_i*C=diag(ζ^(a_i))*P` agree. This uses cohomological row variance;
it does not identify a homology weight lattice with the same rows.

The support-to-weight step needed an explicit new mathematical argument,
because Theory357 had proved the rational SNC dimensions while leaving
their deck-character decomposition open. The appended
`weight-support-sector-proof.md` supplies that argument with its imported
premises isolated. It is valid in this exact smooth projective Fermat
compactification. A compact stratum on r remaining coordinates has
Jacobian algebra `C[Z_i]/(Z_i^2)`. The imported Griffiths primitive residue
description gives precisely the all-nonzero projective characters, each
one-dimensional, with sumzero modulo3. The reduced H0 of the three-point
stratum is the elementary degree-zero case. Ambient projective cohomology
has trivial character.

For nontrivial character α with zero-coordinate set J, every SNC stratum
containing a nonzero-character coordinate contributes zero because the
corresponding rotation fixes that stratum and its oriented normal Thom
class. A proper subset of J leaves a zero-character coordinate, so its
primitive character space is zero; its ambient space is also zero for α.
Only the stratum indexed by J survives. With p=|J|, its primitive middle
degree is `3-p`, twisted by `(-p)`, and its weight is `3+p=8-r`.
Equivariance and absence of any other term in that character prohibit all
incoming/outgoing differentials. The counts are10,30,20,20 for supports
5,4,3,2. Four independent actual triple dlogs account for the remaining
trivial character and have pure weight6. This proves the stated rational
weight-sector identification from the named rational SNC/purity and
primitive-residue premises, not from a numerical dimension coincidence.

The physical Looijenga logical text and its exact selected range were
checked against `weight-source-context-v1.json`. Its complex-character
description corroborates the imported primitive-character premise. The
2010 raw integral-norm quotient and its later correction are not used;
the source's precise Hodge-type formula is not needed here. The complete
Griffiths and Deligne proofs are imported rather than independently proved
or Lean-verified by this review. This boundary should remain explicit in
the atlas.

Galois conjugation preserves support, so each weight sector is defined over
Q. I obtained its full primitive integral intersection by a different
method: expand the cyclotomic rows over Q, take their rational orthogonal
constraints, clear denominators, compute their integer Smith form, and
take the unimodular null columns. This yields the entire integer kernel,
not merely scaled rational generators. The cumulative ranks are10,40,60,84;
all elementary divisors are1. Their row modules equal the published step
lattices, are nested, and are stable under all four integral deck matrices.

Applying the same method to each separate pure-weight sector produces a
rank84 direct-sum image with Smith factors `1^35,3^30,9^14,27^5`.
Its determinant is
`67585198634817523235520443624317923 = 3^73`.
Thus the sum of the four separate primitive intersections is a proper
sublattice, although every cumulative filtration step is primitive. In
the rational deck representation the four weight sectors contain disjoint
sets of irreducible characters. Any deck-equivariant section must therefore
land in the unique corresponding rational sector. Its integral image lies
in that sector's integral intersection, so the index prohibits an integral
deck-equivariant splitting of the full filtration. Ordinary abelian-group
complements can exist for primitive steps; this is not an obstruction to
all conceivable Z-module splittings. The same calculation alone does not
classify integral MHS extensions or produce a Hodge target cycle.

A reviewer script initially had compressed conditional-expression spacing
that caused a syntax error before executing any mathematics. It was fixed
and the changed independent script passed once; its failed-run history is
preserved. The first period review and every primary mathematical artifact
remain unchanged.
