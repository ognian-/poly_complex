# Identical finite matrices with different native higher actions

This is a new receiver-local hostile pair on the actual native X3. It uses the
constructed rank-one F with A=ones*e0 from native-rank-one-proof-v1.md. Both
maps are continuous cellular maps X3->X3. Their pi1 matrices, ordinary
integral cellular matrices in every degree, cohomology maps and ordinary cup
comparisons agree. Their full Laurent pi3 maps differ, and only one extends
over a specified original four-cube.

Choose the source three-cell e=[(0,0,0,0);123]. Let C be the target lifted
four-cube [(0,0,0,0);0123] in the comparison cubulation of R4. Its boundary
sphere alpha lies entirely in the actual lifted X3. Retain its orientation
as the boundary of the increasing axes0123, and a basepoint on this boundary.
Choose the positive coordinate0 loop of three original grid edges as the
whisker t0. Form the based sphere

    beta=(t0 dot alpha)-alpha,
    z=[beta]=(t0-1)d4 C.

The two summands are literal target four-cube boundary spheres with opposite
signs, joined using the declared whisker. Thus beta is a topological sphere
map with specified attachment data, not an inference from a boundary matrix.
Its lifted cellular three-chain consists of the16 signed faces of C+3e0
minus those of C. These face sets are disjoint, so z is nonzero. It is a
cycle because d3d4=0. The inherited universal cover is2-connected: attaching
all four-cubes yields contractible R4 and changes neither pi1 nor pi2.
Hurewicz therefore identifies its pi3 with H3, and the inherited injective
lifted d4 identifies this z with the nonzero (t0-1)e_C in Lambda^81.
After reduction to the ordinary torus cellular chains, all16 terms cancel.

Modify F on the interior of the selected source three-cell only. Pinch a
small interior ball to an S3, leaving the boundary fixed, and insert beta
along a chosen path from F of that interior ball to the target basepoint.
The usual pinch map of a ball to that ball wedged with S3 is relative to
its boundary; thus the modified characteristic map glues to F on every
face. Choose the path so that the based bubble is exactly beta. Call the
result F'. Lift it equivariantly with the original pi1 homomorphism A.
The only changed fundamental-domain chain column is

    F'_3(e)=F_3(e)+z=z.

All other original3cell columns and all degrees0..2 are unchanged. Since z
is a cycle, every required native boundary square still commutes. Since
its ordinary reduction is zero, all1215 finite cellular columns remain
identical to those of F. The checker verifies these claims at every cell.

Now take the source four-cube D=[(0,0,0,0);0123]. In its oriented boundary,
the omitted-axis0 lower face e has sign−1; its positive counterpart at
(1,0,0,0) has sign+1 and is a different native cell, which was not changed.
The other six faces also were not changed. Consequently

    F'_3(d4 D)=−z,             F_3(d4 D)=0.

Thus F'_*(the marked source puncture sphere)=−(t0−1)e_C is nonzero in
pi3(X3), although it is invisible to every ordinary compact/puncture period
and to the complete finite cellular matrix. F' cannot extend across this
particular four-cell, since its attaching S3 has nonzero pi3 image. F does
extend, by its circle factorization. This supplies an actual paired-map
falsifier for replacing the full Laurent/homotopy data by ordinary chains.

For a global four-extension comparison, the source k-class is represented
by the sum of all81 cube generators. Summing the local modified boundary
images cancels adjacent faces and leaves (t^v−1)z with the appropriate
based convention; this lies in the image of the restricted augmentation
ideal and represents zero in H4(Z4;A^*M). Hence the individual nonzero
puncture image does not contradict A^*k=0. Naturality of the actual F'
holds; vanishing of the global obstruction does not force each local
four-cell to extend under a fixed partial map.

The distinction matters for the inherited object, Fold, compiler, recorder,
Work2 and higher-filler questions. A receiver retaining the literal paths,
whiskers and full Laurent attaching columns can distinguish F from F'. An
ordinary integral period or finite-chain observer cannot. This refutes the
specific proposed loss of attachment data. It does not rule out a richer
native adapter, and does not provide an original Fold transition, a general
five/seven-filler, or an unbounded group/building comparison.

Source trigger: the freshly read pinned2609.32733 signed-cover passage
(lines1118..1209, source-primary-spans-v1.json.gz action30) separates actual
attaching maps from incidence. The present pair is independently constructed
on the original receiver rather than imported from that source example.
Automatic promotions=0; root adjudication is required.
