# Work 649 — A conservative arithmetic Gram subcategory

The arithmetic Gram frontier now has both a stronger nonreflection result and
a genuine conservative subcategory.

The complete panel again contains all 15,024 full-rank \(2\times3\) integer
matrices with entries in \([-2,2]\), under right signed permutations.

## What the refinements see

The row-lattice discriminant form is determined entirely by

\[
G=DD^{\mathsf T}.
\]

It is therefore constant on every Gram fibre and cannot distinguish
different integral embeddings within one such fibre.  Discriminant duality
is powerful, but it answers an intrinsic-lattice question rather than an
ambient-embedding question.

The Smith invariants of the map \(D:\mathbb Z^3\to\mathbb Z^2\) do refine
the Gram.  In the bounded panel they resolve some of the 34 split Gram
fibres, but explicit collisions remain with equal Gram and equal Smith data.
The signed orbit of the Plücker/minor vector also remains incomplete for
marked rows in general.

## The conservative sector

Assume the row lattice is primitive and

\[
\operatorname{Aut}(G)=\{\pm I\}.
\]

Its primitive normal vector \(n_D\) determines the saturated row lattice:

\[
L_D=n_D^\perp\cap\mathbb Z^3.
\]

If \(D\) and \(E\) have the same Gram and their primitive normals are related
by a signed coordinate permutation, their row lattices agree after that
ambient transformation.  Thus \(E=UDP\) for some \(U\in GL_2(\mathbb Z)\).
Gram equality forces \(UGU^{\mathsf T}=G\), hence \(U=\pm I\); the global
minus sign is itself an ambient signed permutation.  Therefore

\[
\boxed{
(G,[n_D]_{\mathrm{signed}})
\text{ completely classifies the integral orbit}.}
\]

This is a general theorem for the stated subcategory, not an inference from
the bounded absence of collisions.  The panel contains many such matrices
and confirms zero collisions.

The hypotheses are sharp enough to matter.  Primitive examples with extra
Gram automorphisms still have the same Gram and normal orbit but distinct
marked matrix orbits.  Outside the conservative sector, the frontier remains
open rather than frozen.

The executable certificate is
[`apoly/arithmetic_Gram_reflection.py`](apoly/arithmetic_Gram_reflection.py),
with evidence in
[`evidence/arithmetic-Gram-reflection-v1.json`](evidence/arithmetic-Gram-reflection-v1.json).

> **Freeze evidence, not ontology.**
