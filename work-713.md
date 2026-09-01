# Work 713 — Orientation is the missing residue adapter

Status: complete. Date: 2026-09-02.

The apparent tension between commuting coefficient residues and
antisymmetric differential-form residues is now resolved by one explicit
exterior orientation line.  The executable complex is
[apoly/oriented_residue_hodge_complex.py](apoly/oriented_residue_hodge_complex.py),
with archive
[evidence/oriented-residue-Hodge-complex-v1.json](evidence/oriented-residue-Hodge-complex-v1.json).

## Deletion without and with orientation

For an ordered wedge basis

\[
e_I=e_{i_1}\wedge\cdots\wedge e_{i_p},
\]

deleting the entry in position \(r\) has oriented sign \((-1)^r\).  Thus
the exterior deletion operator is

\[
\delta(e_I)
=\sum_{r=0}^{p-1}(-1)^r e_{I\setminus i_r}.
\tag{713.1}
\]

It is contraction by the all-ones covector and satisfies

\[
\boxed{\delta^2=0.}
\tag{713.2}
\]

In ambient basis sizes two through seven, all 21 consecutive boundary
matrix products vanish.  All 27 matrix ranks equal
\(\binom{q-1}{p-1}\), the exact rank of this augmented simplex/exterior
complex.

The unsigned deletion control fails every one of the same 21 square-zero
tests over \(\mathbb Z\): each twice-deleted face is counted twice rather
than cancelled.  Orientation is structural data, not presentation polish.

## Why the two residue laws differ

A coefficient residue deletes a pole label but carries no wedge order.  For
distinct labels \(i,j\),

\[
r_i^{\rm coeff}r_j^{\rm coeff}
=r_j^{\rm coeff}r_i^{\rm coeff}.
\tag{713.3}
\]

A differential-form residue also contracts the ordered normal orientation.
Consequently

\[
R_i^{\rm form}R_j^{\rm form}
=-R_j^{\rm form}R_i^{\rm form}.
\tag{713.4}
\]

The adapter is simply

\[
\boxed{
R_{i,j}^{\rm form}
=r_{i,j}^{\rm coeff}
\otimes(\epsilon_i\wedge\epsilon_j).}
\tag{713.5}
\]

The coefficient factor in (713.5) commutes; the orientation factor changes
sign.  Neither prior result needs to be weakened.

The generic panel checks all 1,023 two-label deletions in wedge subsets of
basis sizes two through seven.  Every coefficient pair commutes and every
oriented pair anticommutes.  For all 5,912 permutations of the full bases,
the completely nested residue sign is exactly the permutation sign.

## Hodge identifies normals with facet orientations

For the oriented volume basis

\[
\mathrm{vol}=e_0\wedge\cdots\wedge e_{q-1},
\]

one has

\[
\boxed{
\iota_{e_i^*}\mathrm{vol}
=(-1)^i e_0\wedge\cdots\widehat{e_i}\cdots\wedge e_{q-1}
=*e_i.}
\tag{713.6}
\]

The sign is also the coefficient of the \(i\)-th facet in the cellular
boundary of the top simplex.  All 27 normal-to-facet comparisons in the
panel agree.  Hodge therefore provides the precise bridge

\[
\text{normal/pole label}
\longleftrightarrow
\text{oriented tangent facet}
\longleftrightarrow
\text{cellular boundary sign}.
\tag{713.7}
\]

## Transfer to the frozen geometries

The adapter preserves all earlier distinctions:

- Work 697's 82 nested associahedral **coefficient** residues still commute;
  tensoring their ordered normal line supplies the form sign.
- Work 707's 411 cyclic-polygon vertex checks still realize
  \(\partial^2=0\).
- Work 710's six ordered wall pairs remain antisymmetric, with four signed
  unit physical residues and two incidence-gated zeros.
- Work 712's 111 tetrahedral flip fillers and 66 square/pentagon shells
  remain separate proof objects.

This gives object-per-dimension a differential form: degree descends under
residue, orientation is transported by Hodge contraction, and relations
among successive descents are controlled by the exterior boundary complex.
It also places the ETP/exterior sector directly inside positive-geometry
boundary recursion.

## Boundaries retained

- Equation (713.5) is an orientation adapter; it does not claim that every
  rational coefficient is already a canonical differential form.
- A zero residue from non-incidence is distinct from antisymmetry.
- Hodge here uses a declared oriented basis; a metric Gram matrix alone
  cannot recover its sign.
- Proof fillers remain source cells, not consequences of \(\delta^2=0\).
- The exact generic panel is finite even though its formulas are exterior
  identities.
- Reflection has still inspected no candidate.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import oriented_residue_hodge_complex as m; print(m.self_check())'

Frozen report digest:

    ff84ea7e706bae8420d2d7bbc557b92bd4affb500108baa0b2c7c7e39c567eae

> **Freeze evidence, not ontology.**
