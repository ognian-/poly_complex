# Theory316 — literal native services and one composed spectral path

The service layer exposes eleven native constructors/analyses and twelve
interfaces, retaining Theory315's rule, interface and raw-object registries
unchanged. The new totals are212 rules and224 interfaces. There are zero
atlas-record-to-port bindings and automatic promotions remain zero.

## Typed receiver map

| Primitive | Literal input sort | Output sort |
|---|---|---|
| common-field-cycle-descent | CommonFieldCycleInput | NativeCommonFieldCycleDescent |
| three-face-coherence | NativeThreeFaceChainInput | NativeThreeFaceCoherentComplex |
| differential-filtered-transfer | DifferentialFilteredTransferInput | NativeDifferentialFilteredTransfer |
| relative-higher-Hom | RelativeHigherHomInput | NativeRelativeHigherHom |
| unimodular-lattice-transport | UnimodularLatticeTransportInput | NativeIntegralLatticeTransport |
| integral-Schur-minimum | IntegralSchurInput | NativeIntegralSchurMinimum |
| multiplicative-octonion-fold | OctonionFoldInput | NativeMultiplicativeFoldAnalysis |
| local-octonion-repair | OctonionRepairInput | NativeLocalOctonionRepairBound |
| diffuse-law-spectrum | DiffuseLawSpectrumInput | NativeDiffuseLawSpectrum |
| diffuse-law-Mellin | NativeDiffuseLawSpectrum, **derived only** | NativeDiffuseLawMellin |
| invariant-polynomial-primitive | InvariantPolynomialFormInput | NativeInvariantPrimitiveAnalysis |

The composed interface `diffuse-law-to-Mellin` first constructs the supplied
measured spectrum, then feeds that exact derived packet to the Mellin
constructor. Its checker cost is two, and a one-checker run must retain a
partial construction. The consumer reconstructs the spectrum from its input
and compares the complete literal packet, so a forged branch, trace, flag,
tuple or extra field cannot stand in for a spectrum certificate.

No other output sort is registered as a new raw sort. The `include_new=False`
engine has exactly the predecessor's declarations and raw types. Adding316
does not reinterpret a315 input or replace an inherited rule.

## Runtime and input boundaries

Every wrapper first verifies
`theory316-runtime-dependencies.json` against SHA256
`abd2a925a7c2907196df8e40c3be013153bf3b6759f0a7f50139ed933611ad7e`, then
rehashes every pinned native dependency. There is no persistent successful-
verification cache. A changed closure or native source fails closed.

The wrapper accepts only literal JSON data, with depth≤24,100000 nodes,
list length≤5000, dictionary size≤128, string keys≤256 characters, string
values≤4096 characters, integers≤512bits and total JSON size≤1000000
characters. Floats, tuples, symbolic objects and nonstring keys are rejected
before native parsing. These are operational caps, not mathematical bounds.
Each native receiver then enforces its stronger field, grading, arity,
matrix, degree, domain and coefficient requirements. Both input and output
are deep-copied, including cached native certificates.

The exact input packets come from `theory316_probe.fixtures()`:

- Hodge uses `theory316_hodge.example_packet('shared-degree1')`, containing
  literal source maps, number fields, embeddings, normalization roots,
  complete automorphisms and a requested class combination.
- Geometry, transfer, Hom, metric transport and quotient use the respective
  module's `fixture()`, preserving their distinct coefficient/receiver IDs.
- Schur fixes the native eliminated coordinate and accepts the literal
  retained pair; its example is `[1,0]`, with correction16/3.
- Fold uses an8×8 rational identity block; repair uses matrix(17/16)I and
  the checked anchorI. Spectrum uses trace parameter`2/3` on its actual
  positive central measured support. These rational entries are literal
  canonical strings, not expression-language input.

`fixtures(include_hodge=False)` supports lightweight non-Sage inspection;
it does not change any service or production example. `composed_fixture()`
supplies the raw spectrum input for the two-step path. The primitive Mellin
rule has no raw fixture: its input must be a constructed spectrum.

## Construction versus analysis

A successfully checked output is not necessarily a positive realization:

- Hodge retains whether the requested class descends over the supplied base,
  the precise minimal intermediate field and nonclaims about Chow equality
  or native quotient descent.
- Hom requires invertible **first unary chain map**, not merely a quasi-
  isomorphism. The second map may have singular unary part, yielding a valid
  noninvertible target endomorphism.
- Fold analysis can prove coisometry and fail multiplicativity. The output
  remains an analysis certificate; it is not relabelled a positive fold.
- Repair supplies a guarded distance bound, not a constructed nearest
  automorphism. Quotient analysis can return a nonclosed form with no exact
  primitive without deciding against its possible Kähler realization.
- Transfer retains the actual nonzero differential and endpoint sub-CDGA;
  it does not return a geometric DB identification. Geometry's named finite
  carrier is not silently the old non-product four-ball or a Thom realization.

## Probe, examples and validation

`apoly/theory316_probe.py` stages its complete question→proposal→probe→feedback
packet in memory. Only after all checks pass does it publish readable
`search-examples/t316-*-inputs.json`, `*-request.json`, `*-goal.json` and
`theory316-native-probes.json`. Existing files may be reused byte-for-byte;
different content requires a new version instead of overwriting old evidence.
The probes are post-proof execution checks, not prospectively discovered
mathematics. The root campaign separately owns its frozen discovery deck.

The intended packet has ten raw positive examples, two honest negative
analyses, one two-stage spectral result, twenty field/domain guard rejections
and one one-checker partial. The test suite additionally checks live closure
failure, per-receiver hostiles, literal operational caps, cached-data
isolation, exact315 inheritance and prohibition of raw derived spectra.
Actual run outcomes are reported in the generated receipt and campaign
validation; this declaration alone is not an execution receipt.

Use absolute paths under the audited wrapper, with the documented Sage
environment when loading the number-field client or inherited Singular
clients:

```bash
PATH=/home/ogi-agent/.local/sage-10.9/bin:$PATH \
SINGULARPATH=/home/ogi-agent/.local/sage-10.9/share/singular/LIB \
SAGE_LOCAL=/home/ogi-agent/.local/sage-10.9 \
PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly \
TMPDIR=/home/ogi-agent/.cache/poly-complex-t316.qmLBq9 \
/home/ogi-agent/.local/bin/glibc-local-run \
/home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python \
/home/ogi-agent/github/poly_complex/apoly/theory316_probe.py
```

The cache directory is campaign-local scratch; no mathematical statement
depends on its name. Runtime closure verification cannot be bypassed by a
supplied success flag or a source-record identifier.
