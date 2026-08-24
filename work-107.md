# Work 107 — versioned geometric component map

Status: complete.  Semantic `Phi` descends to exact `v2` components and is
onto its implemented image, but the induced map is not injective.  The former
K0 pair is one component; O0 and `G(empty)` are the decisive distinct classes.

Artifacts:

- `apoly/versioned_geometric_uapoly.py` — stepwise `Phi` soundness, component
  relation, representatives, merged K0 class, O0 noninjectivity witness,
  induced map, and coherence cross-link;
- `experiments/exp122_versioned_geometric_uapoly.py` — independent semantic,
  carrier, quotient, witness, digest, and resealed-attack replay; and
- this Work log.

## 1. Semantic Phi is constant on exact v2 paths

The step theorem covers the complete selected presentation:

- all four Work-82 vertical schemas retain the literal semantic fibre base;
- all four directed horizontal cells carry exact Work-100 semantic
  certificates and preserve `Phi=0`; and
- both structural equations are verified oriented label-preserving cellular
  isomorphisms with equal source and target polynomials.

Empty-path and finite-step induction therefore prove

```text
Path_Mtotal/v2(B,C)  =>  Phi(B)=Phi(C)
```

for arbitrary finite path length and arbitrary intermediate carrier size.
The soundness digest is

```text
d67f15d73dcb30affb2b14ab2c2232326661b498c15e919d9a3fbb0e3e62b085.
```

## 2. Exact component relation

The domain is the declared certified arithmetic-macroball semantic bases with
replayable finite fibre carriers.  Its relation is the reflexive, symmetric,
and transitive closure of all typed vertical occurrences, the four exact
closed-ground horizontal cells, and both structural equations.

The `Phi` step theorem makes `Phi` constant on each exact component.  The
relation digest is

```text
953fbf0299252c7fe748d0a5de4b005e402def8af2de9552c0a1dbe0d3f7872d.
```

## 3. Former K0 witness is merged

The three exact representatives

```text
K0 = 0000,  intermediate = 0001,  G(empty) = 0011
```

have common `Phi=0`, empty occurrence bags, and one common versioned detector
value.  The Work-105 certified path has length two, so K0 and `G(empty)` name
one component class.  The certificate records

```text
former_witness_reused_for_noninjectivity = false.
```

Its digest is

```text
808add9b459dff9d2ced1c5fc4a3b5d80f5953734cbcb74b78576b988b61d208.
```

## 4. Direct replacement noninjectivity witness

The decisive representatives are:

| datum | O0 | `G(empty)` |
|---|---:|---:|
| semantic shape | `(6,12,8)` | `(4,6,4)` |
| occurrence bag | empty | empty |
| semantic `Phi` | `0` | `0` |
| versioned detector | outside exact boundary | selected ground class |

Their detector values differ, and the arbitrary-finite-path invariant proves
that their component classes are distinct.  Their images under component
`Phi` agree.  The witness neither uses K0 nor quantifies over every finite
local presentation.

Its digest is

```text
96753c62ce220e0eb4aa12f955be296cf569d0e69ba0e215563663e3aa093eca.
```

## 5. Exact induced-map disposition

The induced map is

```text
barPhi_v2 : pi0(M_total/v2) -> im(Phi),
barPhi_v2([B]) = Phi(B).
```

It is well defined by step soundness.  It is onto the implemented image by
definition: every value in `im(Phi)` has a certified representative `B`, and
is the image of `[B]`.  This tautological surjectivity does not imply kernel
completeness.

O0 and `G(empty)` directly prove that the map is not injective.  The selected
verdict is

```text
refuted-injectivity-for-Mtotal-v2.
```

The induced-map digest is

```text
f58db640521cfd09c61cc5c9f9f1c1a8a43274b24f9c9de53fbbdfe59ff02e29.
```

## 6. Coherence remains an independent axis

Work 106 is cross-linked with its exact vector

```text
double coherence     OPEN
globular coherence   OPEN
FDT                   OPEN.
```

Component noninjectivity does not prove noncoherence.  Conversely, coherence
or FDT would organize paths and identities already present; neither is used
to create missing component paths or infer injectivity.  The cross-link digest
is

```text
da3b9ab51feca0f56c6931b0f9087a34c67920842cfdd1eabeaab9f717b79194.
```

The complete Work-107 report digest is

```text
9d13a884cadb707d40ad8648694364231e5d532fde846888d12bb560494235e1.
```

## 7. Verification and attacks

`exp122` completed **101 PASS, 0 FAIL**.  It independently checked `Phi`
across every horizontal cell, a live carrier-changing vertical occurrence,
and both structural equations; reconstructed all K0 and O0 representatives;
and replayed the component, map, and coherence dependencies.

Fully resealed mutations disabled each step family, bounded the relation,
altered representative `Phi` and detector values, split the merged K0 class,
reused K0, identified the decisive classes, broadened locality, made the map
ill-defined or injective, replaced definitional surjectivity, inferred
noncoherence, and removed the locality nonclaim.  Every mutation failed
closed.

Source commitments are

```text
production  56d66eb63cf040e84fa6d4a9607fcdcca0e3a493f31e68a2b1e88071c1fce14c
exp122      a441f64ba4c8fd5d0bdc6a4a4083cdac67cf78374e953cb361ac76e608c48bb2
```

## 8. Exact nonclaims

Work 107 does not claim:

- that repairing K0 makes the induced map injective;
- that surjectivity onto `im(Phi)` proves kernel completeness;
- failure for every finite local presentation;
- that component noninjectivity implies noncoherence or non-FDT; or
- that coherence or FDT would imply component injectivity.

## 9. Next scope

Proceed to Work 108.  Create successor surfaces `theory-2.md` and
`theorem-ledger-2.json`, update Audit-5 coverage, collect fresh independent
review records, verify the frozen Audit-4 ancestry, replay `exp114` through
`exp122` from distinct clean cache roots, compare deterministic summaries,
and finish with `exp123` capstone verification.
