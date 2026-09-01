# Work 720 — Wall-circuit clean room, attacks, and formal spine

Status: complete. Date: 2026-09-02.

The reflected results have survived a reconstruction that imports neither the
search nor the independent checker.  The executable clean room is
[apoly/amplituhedron_wall_circuit_attacks.py](apoly/amplituhedron_wall_circuit_attacks.py),
its archive is
[evidence/amplituhedron-wall-circuit-attacks-v1.json](evidence/amplituhedron-wall-circuit-attacks-v1.json),
and the stable algebraic core is formalized in
[env-lean/EnvLean/AmplituhedronWallCircuit.lean](env-lean/EnvLean/AmplituhedronWallCircuit.lean).

## Attack verdict

Fourteen malformed variants were tested and all fourteen were caught.  Five
legal metamorphic changes were also tested and all five survived.

\[
\boxed{
14/14\text{ invalid mutations rejected},
\qquad
5/5\text{ natural transformations preserved}.}
\]

The rejected mutations include:

- replacing the raw Hodge cofactors by their primitive signs while retaining
  canonical normalization;
- reversing orientation, or permuting wall rows without co-transforming the
  circuit;
- deleting the adjoint numerator;
- confusing lift dimension with numerator degree;
- removing residue orientation or replacing \(\det J\) by \(|\det J|\);
- treating raw EML as associative;
- erasing the pentagon's retained \(4\)-simplex;
- perturbing the certificate direction or removing positivity;
- extrapolating a single linear circuit half from quadrilaterals to all
  polygons;
- identifying the length-five source circuit with the length-four wall
  circuit; and
- promoting inactive source Plücker zeros to canonical poles.

The surviving transformations are equally informative.  The wall theorem is
natural under simultaneous wall reordering with recomputed cofactors and
under independent positive rescaling of wall equations.  Positive
certificate identities survive translation along the exact kernel.
Orientation-preserving charts agree in canonical and metric volume, while
the square/pentagon distinction remains intact.

## Exact theorem boundary

The tests sharpen rather than merely endorse the discovery.

### Raw magnitude is semantic

The primitive circuit

\[
(2,1,-1,-2)
\]

controls direction and positivity, but gives only

\[
2h_{01}+h_{12}=3(1-4a).
\]

The raw cofactor circuit is \(150\) times larger and yields the canonically
normalized numerator \(450(1-4a)\).  Thus the sign vector chooses the two
positive supports, the primitive vector controls the residual fiber, and the
raw determinant magnitudes carry residue normalization.  These are three
different observer levels of one circuit.

### The linear adjoint theorem is quadrilateral-specific

For a pentagon, the canonical numerator reconstructed from a fan
triangulation has degree \(2\).  Any single linear combination of affine wall
functions has degree at most \(1\).  Therefore the Work 719 identity cannot
be extrapolated by choosing one vector in the two-dimensional wall-relation
space.  Higher polygons require a higher construction from the relation
space—precisely the kind of next frontier reflection should search for.

### Metric volume is an orientation quotient

For \(J=\operatorname{diag}(-2,3)\),

\[
\det J=-6,
\qquad
\det(J^{\mathsf T}J)=36,
\qquad
\sqrt{36}=6.
\]

The metric observer keeps the magnitude but quotients the orientation.  A
relative fold can retain the missing sign as residual data; it must not be
reconstructed from metric volume alone.

## Formalized core

Twelve Lean theorems, with no `sorry` or `admit`, cover:

- the generic quadrilateral wall syzygy;
- its positive and negative adjoint halves;
- the \(\mathcal A_{5,2,2}\) raw and primitive normalizations;
- invariance of coefficient proofs along the wall kernel;
- the Euclidean and general symmetric-metric determinant identities; and
- an explicit orientation-loss witness.

The file elaborates under the repository's pinned Lean/Mathlib environment
and is imported by the umbrella module.  Positivity chambers, canonical
residues, polygon enumeration, and the amplituhedron interpretation remain
in the exact Sage certificate; they are not disguised as formalized facts.

## Remaining open boundary

The native ETP interpretation remains deferred.  The attacks strengthen the
exterior-algebra resemblance but do not manufacture the missing
interpretation or proof constructor.  Likewise, the five-fixture dimension
bridge remains bounded.  Both stay visible as discovery targets.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import amplituhedron_wall_circuit_attacks as m; print(m.self_check())'

    # In an environment exposing the pinned Lean toolchain:
    cd env-lean && lake env lean EnvLean/AmplituhedronWallCircuit.lean

Frozen report digest:

    40c7c8cfffe997899a8b180c2edc33b6dc8328bcfd57a5de04023f729985b7c5

> **Attack the bridge; preserve the distinctions that make it true.**
