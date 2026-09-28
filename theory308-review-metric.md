# Theory308 independent review — integral CW receiver and literal interfaces

Verdict: **no blocking mathematical or implementation issue found** in the
reviewed versions. This is a bounded receiver-local review, not a new claim
of regular realization, global homotopy preservation, or formal proof.
`automatic_promotions=0`. No metric, interface, atlas, grammar, or other
global file was edited by this reviewer.

## Frozen review inputs

Mathematical baseline: `bb98b7ce939f06e44336e30786961497075bd31a`.

| File | SHA256 |
| --- | --- |
| `theory308-metric.md` | `d69f3001253b6cf4b0419e05b5d812e3ff6f70e1696d2f824b7a89e8251561a6` |
| `theory308-metric.json` | `9e7a9c9701ce17f6fabcd635bff287bd8e4b40b102b02932b611656eeb040bbc` |
| `apoly/theory308_metric.py` | `b1a607186bd8f72f37931e7c6872813d8f82d98a3fe7773a8bf792751dfcfe0e` |
| `apoly/test_theory308_metric.py` | `73b3b5e95ae94fe5409b8be1da30ad1b22ac722328526c6d5ed2e72ea61ff38a` |
| `apoly/theory308_interfaces.py` | `5d6866d5f91613e5074fdff195e7a9f815e47525b55fb0a32f40900162ce17a0` |
| `apoly/test_theory308_interfaces.py` | `43f48fba92d107bd69956371e0d2431b4d2b8e3e338460d62d36b73f6b739351` |
| `apoly/theory308_carry.py` | `bd1044565d948a4cea646cf0f1114c3df9bedb5d8160d42e5f9a8fe11582151f` |
| `theory173-k7-incidence-carrier.json` | `3d96cf5ab319e9c80b2405ec4c5351ee852f21a98389e1b36e28ef0d69038011` |

All seven dependency pins embedded in `theory308-metric.json` matched their
actual files. The carrier loader additionally rejects a changed native
digest before using the addressed matrices. This review does not infer the
old carrier's topology from Smith matrices alone: the inherited native
K7 boundary is the pinned CW 4-sphere input.

## Mathematical reconstruction

1. The row-extension theorem is an integral short exact sequence of chain
   complexes. Its connecting map really is `[x] -> [Rx]` in `coker S`.
   The stated top truncation removes any hidden quotient by higher old
   boundaries. The obstruction `Rb+Sc=0` is an integral image condition,
   with a separate explicit warning that generic cellular cycles need not
   be spherical.

2. The finite CW realization is constructive. For n>=3 the sphere-domain
   pinch sum supplies actual attaching maps into the connected old
   skeleton wedged with the new spheres. Degree signs and integer
   multiplicities produce the claimed cellular rows. The old n-cell
   attaching maps have genuinely changed; the old space need not remain
   a subcomplex. The review finds no hidden regular-polyhedral or
   homology-preserving-gluing inference.

3. For the unit facet spring, the p and q rows force the scalar coefficient
   to vanish in any top cycle. Then `Ax=0` gives `x=tB`, and the r row
   forces `t=0`. Thus the new d4 is injective and there is no nonzero
   allowable next cellular boundary. In particular `D(B,t)` has new-sphere
   coordinates `(t,t,1-t)` and cannot vanish over Z, Q, or R.

4. The Smith and homology claims are integral, not rank-only. The old A has
   unit nonzero Smith divisors, so its image is saturated. Together with
   the rank comparison and `d3*A=0`, this gives `ker d3=im A` over Z.
   For the extension, `coker D / H3 = im d3'` is free, so the torsion of
   coker D is exactly the torsion of H3. This justifies the executable
   torsion extraction. The unit receiver has H3=Z and H4=0.

5. The homotopy type S3 uses more than homology. The native 3-skeleton is
   2-connected since attaching 4-cells to obtain S4 does not alter pi1 or
   pi2. Wedging 3-spheres and attaching more 4-cells keeps that property.
   Hurewicz then represents the H3 generator by S3->Y, an integral homology
   equivalence of simply connected CW spaces, hence a homotopy equivalence.

6. The balanced top lift has the required relative-Hurewicz hypotheses.
   Its augmented 3-skeleton Z is 2-connected, and the pair `(Y_ell,Z)` is
   3-connected because it is formed by attaching 4-cells. Relative
   Hurewicz identifies the first relative group with the free group on
   those 21 cells; absolute Hurewicz identifies pi3(Z) with H3(Z).
   Since Z has no 4-cells, H3(Z) is literally `ker d3'`, not a quotient
   hiding a potential boundary. The relative homotopy connecting map is
   therefore the stated cellular attaching matrix. Exactness lifts the
   vector `(B,0)` to pi4(Y_ell). Attaching a 5-cell along a representative
   realizes precisely that d5. The existence proof does not claim a
   canonical map or retain the original top attaching map unchanged.

7. The equal-Gram hostile is genuine. With unit C4 metric,
   `D_1^t diag(I120,1,1,m^2) D_1` equals `D_m^t D_m` exactly. But the
   primitive scalar column yields connecting map `B -> m r`, so the two
   H3 groups differ by Z/|m| for |m|>1. They cannot be integrally chain-
   homotopy or spatially homotopy equivalent. The old addressed B remains
   a load for the spectral comparison, not a cycle in the changed space.
   Filling the balanced receiver adds the upper Hodge term and is rightly
   excluded from the unfilled lower-energy spectral identity.

## Exact execution and interface review

The following combined suite passed: 13 tests, 4.867 seconds.

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly:/home/ogi-agent/github/poly_complex /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python -m unittest -v apoly.test_theory308_metric apoly.test_theory308_interfaces
```

The suite recomputes all original adjacent boundary squares, native Smith
data, changed-chain homology, the exact energy and characteristic polynomial,
transfer receipts, degree2/3/-2 torsion hostiles, balanced cycles, and literal
coefficient/metric rejection. The generated metric receipt exactly equals
the frozen JSON, including its source pins.

Additional reviewer-only read-only probes exhausted all32 admitted native
API inputs: degrees1,...,8, modes incidence/weight, and ports facet/balanced.
For each, H3 torsion, H3/H4 ranks, and top-cycle survival matched the direct
mathematical formulas. Another23 malformed-input probes were rejected with
ValueError: nonrecords, missing/extra fields, boolean/float/string/SymPy or
out-of-range public degree values, and malformed or unknown mode/port labels.

The low-level integer constructor separately accepts exact rational literals
only after checking their integrality; fractional, approximate, boolean,
irrational, expression-bearing, and nonpositive-metric inputs are rejected.
The public CW receiver is more narrowly bounded to literal Python integer
degrees1..8 and the two addressed port choices. The abstract carry receiver
declares its finite binary scope and explicitly refuses a lattice-minimum
claim without a separate actual-frame binding. The source-scoped Chow proof
schema is not silently exposed as one of these native constructors.

## Scope retained and nonblocking debt

No repair is required for the reviewed claims. Publication should retain
the existing distinctions: changed versus retained attaching maps; unfilled
versus filled energy; cellular versus regular/polyhedral realization;
integral incidence versus cell metric; spherical top lifts versus arbitrary
chain cycles; and spectral equality versus topology.

The balanced top lift is existential, not an explicit coordinate formula
for a map S4->Y_ell. Regular/operadic realization and interpretation of the
dense reduced11-state system as native cells remain open. The tests certify
the algebraic receipts, not the homotopy argument in a proof assistant.
Any change to the hashes above requires a changed-dependency review, not
retrospective reuse of this verdict.
