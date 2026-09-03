# Work 968 — amplitude, Cech, and refinement form a typed braided tricomplex

Status: complete. Date: 2026-09-03.

The exact model is
[apoly/typed_q_cech_refinement.py](apoly/typed_q_cech_refinement.py), with
frozen evidence in
[evidence/typed-q-Cech-refinement-v1.json](evidence/typed-q-Cech-refinement-v1.json).

## Result

Amplitude degree `a in {0,1,2}`, Cech degree `c in {0,1}`, and refinement
degree `r in {0,1}` remain separate coordinates on a 12-dimensional object.
The amplitude differential cubes to zero but does not square to zero; the
other two square to zero.

Over `Q[q]/(q^2+q+1)`, choose the order

\[
  \mathrm{amplitude}<\mathrm{Cech}<\mathrm{refinement}
\]

and introduce the corresponding degree clocks:

\[
 C(a,c,r)=q^a(a,c+1,r),\qquad
 R(a,c,r)=q^{a+c}(a,c,r+1).
\]

Then `CA=qAC`, `RA=qAR`, and `RC=qCR`.  Consequently

\[
 D=A+C+R,\qquad D^3=0,\qquad D^2\ne0.
\]

This is a genuine braided 3-complex totalization.  Removing the clocks makes
the cube nonzero over `Q`, so a primitive cubic root alone is insufficient.

## Interpretation

The primary object is the trigraded family, not its totalization.  A braided
total differential appears only after choosing an axis order and clock
transport.  The ordinary Cech/refinement bicomplex and its Koszul sign remain
valid as a separate square-zero sector; that rule cannot silently absorb the
3-nilpotent amplitude axis.

This closes the first exact typed interaction among q-amplitude, descent, and
refinement while preserving all three projections.  It does **not** claim
that every geometric Cech or refinement map comes with this cyclotomic clock;
that is additional structure to be constructed in each realization.

> **Freeze evidence, not ontology.**
