# Work 284 — Independent Differential Constraint Synthesis

Status: complete.

Date: 2026-08-28.

## 1. Fresh reconstruction before comparison

`apoly/differential_constraint_review.py` imports no Work-271–283 campaign
module while constructing and sealing its independent object.  It rebuilds:

- guarded relation composition and domain-loss control;
- Jacobian, dual-number, conormal, ramification, and singularity panels;
- generic Koszul boundaries and independently constructed simplex incidence;
- the tetrahedral cup DGA, Stokes, FTC, and integration by parts;
- finite ODE jets and the characteristic-two obstruction;
- EML forward/reverse pairings and occurrence cotangent accumulation;
- connected and trivial double-cover homology and monodromy;
- the symbolic trillion-fiber counts;
- the frozen tournament and ontology veto.

The reconstruction performs 2,062 substantive exact checks with zero
failures.  Only after its digest is sealed does it import Work 283; all 12
compared promotion fields agree.

```text
review identifier  Coh_poly/work284-clean-differential-constraint-review/v1
review digest      fa548e59ee4c3a12ffa363ba008d803bc7855f08672b59b50ca69eddd67f1ba8
review source      c2e1227a80e8895054344d89820827d9026bd64cf5b2a63ce1acda324fa7b40e
```

## 2. Published theory

`theory-17.md` promotes the Typed Constraint–Koszul–Simplex Duality Theorem
and its differential companions.  Its central chain is

```text
guarded equations
  -> Jacobian/conormal tangent
  -> Koszul constraint/syzygy tower
  -> coefficient-one simplex adapter
  -> cellular Q/H/K
  -> dual cochain DGA and Stokes.
```

EML/occurrence AD and relative solution topology join as typed companions.
They do not turn the chain into one undifferentiated calculus operator.

Publication pins:

```text
d43843e071b06442bc18861fc96654decd6ac0d5262857e9fd0f5636dc7ccd0f  theory-17.md
87d35f23e6f336224eb69cbb367da2f722c18c11097665ec0df3518a58d4cc21  theorem-ledger-17.json
ec78a74af89477ee92182ec0378cb52497835c8c2b50a8d6f2105f8774c0b04c  differential-constraint-atlas.md
```

Ledger 17 contains 23 additive records:

```text
definition  2
computed    2
proved     11
refuted     8
```

## 3. Read-only capstone

`apoly/differential_constraint_capstone.py` executes no campaign builder or
predecessor experiment.  It checks the exact linear Work-270–283 history,
thirteen work narratives, source and publication identities, unique ledger
IDs, resolved dependencies, report digests, and retained types.  All 13
focused attacks pass.

```text
capstone identifier  Coh_poly/work284-differential-constraint-capstone/v1
capstone digest      0e278542071f03cd1559432791393951d128cde5bb169639b47eebab7f4bbb08
capstone source      4e0fa258d2e0b5877073e4f250db1170cdaeb891c306a81871c848f8e8423c21
```

Experiment 299 combines the independent mathematical reconstruction and the
read-only publication certificate with exact seven-file scope control.

## 4. Result and frontier

This campaign answers the questions that started it.

1. Differential operations now have substantial object-per-dimension
   evidence: constraint/Koszul degrees compare to cellular dimensions, while
   cochain degrees carry a genuine DGA and Stokes pairing.
2. Integration is present as definite chain–cochain evaluation, subdivision,
   FTC, and integration by parts—not as unrestricted antiderivation.
3. Systems of equations now carry guarded solution relations, tangent and
   conormal data, syzygy resolutions, formal differential constraints, and
   relative solution topology.
4. Factorization, EML, fold/HDAG, and the Work2 topology line are linked by
   explicit typed maps with known nonreflection boundaries.

The most valuable continuation is a derived relative solution complex:
compare conormal/cotangent homology with the cellular topology and monodromy
of solution families at regular, branch, and singular strata.  Algebraic de
Rham, constructible sheaf, non-complete-intersection, and Hessian-fold probes
should remain cheap and orthogonal until one exact bridge emerges.

> **Freeze evidence, not ontology.**
