# Work 736 — Higher-corank attacks and formal spine

Status: complete. Date: 2026-09-02.

The promoted spine survives a fresh reconstruction, 21 deliberate mutations,
six metamorphic changes, and 18 Lean theorems.  The executable gate is
[apoly/higher_corank_attacks.py](apoly/higher_corank_attacks.py), its archive is
[evidence/higher-corank-attacks-v1.json](evidence/higher-corank-attacks-v1.json),
and the formal core is
[env-lean/EnvLean/HigherCorankAdjoint.lean](env-lean/EnvLean/HigherCorankAdjoint.lean).

No search or checker module is imported.  The clean room independently builds
a generic symbolic four-wall packet, a new rational heptagon, three linear
residual chains, a target-corank-two lift, the \(\mathcal A_{5,2,2}\) fiber,
and metric/EML controls.  No historical Work is replayed.

## Fresh reconstruction

The heptagon has 42 triangulations, 84 flips, relation rank four, and 84 exact
Koszul fillers.  Shifting the wall-unit certificate by a relation vector
changes the chosen contraction while preserving

\[
\sum_i\lambda_i h_i=1.
\]

This is the right kind of noncanonicity: the filler depends on a choice, while
its boundary does not.  All canonical presentations and their density jets
through order four agree at a guarded interior point.

The target-corank-two lift again has quadratic Plücker coordinates, and the
independent \(\mathcal A_{5,2,2}\) reconstruction again gives
\(f=(1,4,4,1)\).  The split and rejected Work-735 verdicts therefore survive
outside the checker implementation.

## Adversarial gate

All 21 mutations are caught.  They include:

- reversing or permuting cofactor signs;
- dropping addresses or declarations from ETP cells;
- dropping or reversing a pentagon boundary cell;
- corrupting the wall-unit certificate, wedge sign, or circuit sign;
- replacing \(\ker g\cap\operatorname{im}f\) by all of \(\ker g\);
- lowering the rank-two determinant degree bound;
- treating quadratic divisors as affine walls;
- relabeling the A522 quadrilateral as a simplex;
- resetting a transported metric;
- removing the density domain guard;
- asserting raw EML associativity;
- collapsing exterior grade into relative cell dimension; and
- mutating sealed verdict and source commitments.

Six metamorphic controls survive: positive wall rescaling, changing the unit
certificate within its relation affine space, a basis change in the residual
domain, metric pullback, triangulation change, and passage from rank-one to
rank-two lift updates with the degree bound adjusted accordingly.

## Formal core

Lean proves, with warnings as errors and no `sorry`, `admit`, `axiom`,
`unsafe`, `opaque`, or `partial` escape:

- the generic four-wall cofactor identity;
- contextual whiskering and ring-homomorphic restriction;
- preservation of syzygies and ordered residue sign;
- the Koszul contraction coordinates and pair cancellation;
- finite and mixed-jet equality transport;
- surjectivity, kernel identification, and exactness of residual transfer;
- an explicit unreached-residual witness;
- the quadratic two-by-two determinant expansion;
- orientation loss under squaring; and
- qualified metric pullback plus a reset counterexample.

The exact formal sequence is realized by the inclusion of \(\ker f\), the
map induced by \(f\) from \(\ker(gf)\), and the reached residual
\(\ker g\cap\operatorname{range}f\).  Positivity, polyhedral enumeration, and
the nonlinear amplituhedron interpretation remain in exact Sage evidence
rather than being disguised as formal algebra.

## Reproduction

    PYTHONPATH="$PWD/apoly" sage -c \
      'import higher_corank_attacks as m; print(m.self_check())'

The executable invokes the pinned Lean 4.33/Mathlib toolchain through the
workspace's explicit glibc loader and compiles the formal module with
`warningAsError=true`.

Frozen report digest:

    a80ce98eb295367657dd6d16414c8beae5184e808ac1ac437df8fa7e956a3068

> **Freeze evidence, not ontology.**
