# Work 920 — witness defects extend to a Cech comparison nerve

Status: complete. Date: 2026-09-03.

The independent reconstruction is
[apoly/condensed_cleanroom_reconstruction.py](apoly/condensed_cleanroom_reconstruction.py),
with evidence in
[evidence/condensed-cleanroom-reconstruction-v1.json](evidence/condensed-cleanroom-reconstruction-v1.json).
It imports no campaign module and reconstructs every matrix and chain map
from frozen artifacts and definitions.

## 1. The missing higher object in Theory 59

Theory 59 assigned a finite witness map `w:W->T` the two-term complex

\[
\mathcal D(w)=[k[W]\xrightarrow{\partial}k[T]].
\]

Work 920 discovers that this is canonically the first truncation of a larger
object.  Add the set of ordered comparisons between witnesses of the same
target:

\[
W\times_TW,
\qquad
\delta(e_{(a,b)})=e_b-e_a.
\]

Then

\[
\boxed{
k[W\times_TW]\xrightarrow{\delta}
k[W]\xrightarrow{\partial}k[T]}
\tag{920.1}
\]

is a chain complex, and

\[
\boxed{\operatorname{im}\delta=\ker\partial.}
\tag{920.2}
\]

The proof is fibrewise and characteristic-independent.  On a nonempty
fibre choose `s`.  Its sum-zero space is spanned by `e_x-e_s`, and

\[
e_x-e_s=\delta(e_{(s,x)}).
\]

Thus the old degree-one ambiguity becomes the boundary of explicit
witness-comparison cells.  Target noncoverage is unchanged:

\[
H_1(920.1)=0,
\qquad
H_0(920.1)=k[\,T\setminus\operatorname{im}w\,].
\tag{920.3}
\]

This is checked on every one of 5,699 maps between sets of sizes at most
five, over `F_2`, `F_3`, and `F_5`: 17,097 exact field panels.

## 2. Ambiguity is lifted, not erased

Stopping at (920.1) leaves `ker(delta)` in its new top degree.  Those classes
record relations among pairwise comparisons.  Triples in
`W times_T W times_T W` bound them; relations among triples occupy the next
degree, and so on.  The full augmented Cech nerve is contractible on every
represented target fibre.

This gives object-per-dimension a much stronger relative meaning:

\[
\boxed{
\begin{array}{c|l}
0&\text{targets / augmentation}\\
1&\text{witnesses}\\
2&\text{comparisons between witnesses}\\
3&\text{relations between comparisons}\\
n&\text{higher coherence of the witness presentation.}
\end{array}}
\tag{920.4}
\]

An apparent obstruction in the highest observed degree is provisional until
the next face maps are supplied.  Persistent proof paths are therefore not
duplicates to delete: they are vertices of a comparison nerve whose higher
cells express their coherence.

## 3. Presentation refinement acts by chain maps

For two finite covers `U->X` and `V->X`, their common refinement
`P=U times_X V` projects to both.  Applying each projection coordinatewise
to a Cech simplex commutes with deleting a coordinate, hence with the
alternating boundary.  Therefore there is a canonical span

\[
\boxed{
C_\bullet(U/X)\longleftarrow C_\bullet(P/X)
\longrightarrow C_\bullet(V/X).}
\tag{920.5}
\]

The clean-room checker verifies every such pair with target size at most
three, source sizes at most three, and degrees zero through two.  The
projections are surjective, every projected simplex remains legal, and all
boundary squares commute.

This is the finite mechanism behind presentation-independent descent: keep
presentations and connect their nerves by refinement maps.  It does not by
itself prove diamond presentation independence or completed-solid
`v`-hyperdescent.

## 4. Reflection verdict

All twelve blind requests were reconstructed and all 28 withheld attacks
were caught.  Two finite theorems are new in this campaign, and the grammar
admits one new production:

\[
\mathsf{ComparisonNerve}(w).
\]

One tempting relation remains held: numerical similarity between an
annihilator receipt and an observer-reconstruction deficit does not produce
an ideal-linear native map.

The completion, tilting-observer, almost, HN, and profinite results survive
with their guards.  The prismatic satellite remains held, the Kahler
spherical-completeness question remains open, and no historical Work is
replayed.

> **Freeze evidence, not ontology.**
