# Independent Theory290 review — spectral decoder and full ETP service

Reviewed from baseline `f54ddfebdbcc52645b670939c9494a1799220f86`.
The reviewer did not implement either original lane. Two spectral API scope
defects were reported before editing; the parent explicitly authorized the
metadata/doc/control patch. No ETP artifact was modified. Post-patch file pins
are in `theory290-review-root.json`.

## Spectral: mathematical argument passes; two API claims needed separation

Independently expanded the native coefficient model. For `B=A_e-20I`, trace
recovers `c²`; determinant gives `-c² f_e²`. The three cases are exactly
`f_e²=16,1,0`. On a short word, `C_w` and `C_(w^-1)` have equal squared
Frobenius norms `16c²`. Their right-support projectors are `P` and `1-P`;
pairing with B gives `c²` and zero. The orientation test is therefore sound
under the declared positive-scale, unit-phase, unitary-frame native model.
It is neither a rounding classifier nor a phase-recovery result.

The lower bound also passes. There are `N=2*3^R-6` centers of lengths2..R.
A fixed addressed coefficient can deviate from the common background for at
most ten centers, since each of its two off-diagonal entries has five
possible support translations. Each all-background answer removes at most
ten centers. Two remaining centers force an additional query; hence the
deterministic worst-case lower bound is `ceil((N-1)/10)`. The proof does not
cover aggregate queries, random average-case guarantees, noise, or a
different representation.

Independent reconstruction used all words of length<=2 and two length3
words, scales `1/7,5/3`, phase `i`, and a nontrivial rational unitary frame:
38 exact recoveries passed. Parent regeneration has 76 checks and two typed
rejections.

Two API defects were found and corrected by agreement:

1. `recover` requires the complete candidate dictionary before branching.
   Its previous `used_addresses` described only inspected entries, not paid
   acquisition. Results now retain `acquired_addresses` and
   `inspected_addresses` separately. A lazy one/five-address interface remains
   unimplemented; the mathematical conditional query argument is unchanged.
2. Native-family membership is assumed, not checked. An explicit fake table
   with `A_e=20I+[[0,4],[4,1]]` and all other B(2) coefficients zero is accepted
   as identity. The counterexample is now frozen, every result declares
   `receiver_precondition_checked=False`, and prose states conditional-decoder
   rather than universal-validator authority. The fake table does not refute
   the correctly scoped reconstruction theorem.

No unresolved correctness defect in that conditional theorem was found.

## ETP: both complete index matrices independently reconstructed

The audit independently decoded both original outcome payloads and compared
every one of their **44,067,272 combined entries** with the dense indexes,
including the codebook and equation-order mapping. Every byte/status agreed.
All source-file hashes matched the manifest.

The general table has 22,033,636 entries and no unknowns. The finite table
has the same number of entries and exactly two unknown ordered pairs:
`(677,255)` and `(2910,47)`. Unknown queries keep `truth=null`, no native
binding, and no expanded derivation. General completion is not finite
completion and not a theorem about unrestricted equation lengths.

The source graph exports also retain conjectures. The general export contains
21 `f?` and 6 `i?` records; the finite export contains 6 `i?` records. The
service accepts only literal `f` and `i` records: 12,305 general and 11,891
finite source entries. This prevents conjectured declarations from becoming
direct certificates. Explicit/implicit positive and negative statuses remain
separate in the five-code index.

Provenance is correctly separated: equation text is pinned to its Git commit;
deployed outcome/graph exports are pinned by content digest, and the manifest
does not pretend that their deployment used that exact equation-source commit.
The query exposes source status and direct source declarations when available,
but does not invent a local Lean replay of closure-only outcomes.

The concrete three-element table was independently checked on all assignments:
`a◇b=2(a+b) mod3` is idempotent and not associative. At `(x,y,z)=(0,0,1)`,
the parsed conclusion sides are `1` and `2`. This confirms the local
Equation3↛Equation4512 countermodel. It supplies no additive/rational vector
space realization: the `magma only` label matters.

The exact three-field query service rejects scope/ID/schema errors, and outputs
`receiver_interpretation=null`, `native_binding=False`, and zero automatic
promotions. Full source lookup is now executable; receiver transport, sum or
product interpretations, and algebraic-cycle meaning still require actual
typed constructions. No ETP mathematical/index defect was found in scope.

> Freeze evidence, not ontology.
