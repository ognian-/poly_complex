# Reproducing the primitive octic orbit and descent calculation

[manuscript-v2.md](manuscript-v2.md) is a review draft, not a submitted or
user-accepted paper. It extends the frozen
[Theory436 manuscript v2](../../theory436/paper/manuscript-v2.md) with
ambient primitivity, arithmetic Galois action, rational cycle descent and
the exact boundary of necessary integrality tests.

| Claim | Main artifact |
|---|---|
| Global linkage, saturated ideal, coordinate multiplicities and scroll | [Theory436 linkage certificate](../../theory436/octic/linkage-scroll-certificate-v1.json) |
| Normalized determinant, Gram forms and full actual orbit | [Theory436 orbit certificate](../../theory436/octic/orbit-lattice-output-v1.json), [arithmetic core](../../theory436/octic/orbit_core_v1.py) |
| Exact integer-kernel proof of relative saturation | [Theory436 orbit proof](../../theory436/octic/orbit-and-marking-proof-v1.md) and the orbit certificate |
| Aoki–Shioda product maps and generic degree four | [Theory435 map certificate](../../theory435/octic/aoki-shioda-map-comparison-output-v1.json) |
| Actual integral Pham cycles, normalization and ambient splitting | [full proof](../octic/ambient-pham-and-descent-proof-v1.md), [period probe](../octic/pham-probe-v1.json), [producer](../octic/pham_probe_v1.py) |
| Arithmetic conjugation, fixed lattices and trace indices | [exact output](../octic/galois-ambient-output-v1.json), [core](../octic/arithmetic_pham_core_v1.py) |
| Primary sources and exact passage-to-implementation boundaries | [source adapters](../octic/source-to-execution-v1.json), [source pins](../octic/sources/pins-v1.json) |
| Frozen new octic artifacts | [octic manifest](../octic/manifest-v1.json) |

The inherited computations use SageMath 10.9 and the exact field
\(\mathbf Q(\zeta_8,c)\), with \(c^2=\zeta_8+\zeta_8^3\).
The new arithmetic core works in \(\mathbf Q(\zeta_8)\); the independent
period reconstruction uses \(\mathbf Q(\zeta_{16})\). All integer lattice
and rational coefficient arithmetic is exact.

From the repository root, run the new separately callable checker:

```sh
bash campaign-code/theory361/run-python.sh campaign-code/theory437/octic/pham_descent_checker_v1.py --input campaign-code/theory437/octic/requests/changed-valid.json
```

It takes the fixed signed receiver, source differential form, ordered b
basis, arithmetic Galois action, subgroup, rational coordinates and Pham
indices. It returns exact pairings, subgroup images and transfer data.
The changed valid request represents \(c_1+3c_2\) and uses
\(\{1,3\}\). The nonintegral-separator request accepts the rational
class \(b_{000}/2\), then reports its failure of ambient integrality.
The [contract](../octic/service-contract-v1.json) gives all exact fields and
bounds. [Validation](../octic/validation-v1.json) records three accepted
requests and seven hostile schema rejections.

The ambient-integrality output depends on the written theorem identifying
the actual integral Pham pairings. The checker establishes the bounded
finite arithmetic conditional on that geometric theorem. It does not
infer the integral Betti lattice from polynomial coefficients, mark an
arbitrary external class, or decide the image of all integral Chow cycles
over a number field.

The period receipt compares all 64 entries of the proposed dual pairing
using the unsimplified pole-reduction formula and its short Fourier form.
Six plane controls check exact normalization against [DS], Theorem 2.2.
The manuscript also gives the symbolic Fourier calculation, so the
normalization does not depend on those samples alone. The analytic Gamma
identities are stated and derived by duplication and reflection; no
floating-point constant fitting enters the proof.

Use a disposable copy with the same relative paths to rerun producer
scripts that write frozen outputs. The source PDFs and extracted texts
remain in their earlier campaign locations. The external corpus mirror
was read only for pinned source passages and is not required to run the
finite checker. No old evidence was rewritten for this revision.

The manuscript and its dependencies are pinned in `draft-manifest-v2.json`.
The separate independent paper review determines review status; an earlier
review of the underlying ambient proof alone is not a review of the whole
revised manuscript. These are mathematical arguments with exact finite
certificates, not proof-assistant verification.


The second draft adds the moving reconstruction in § 8. The reviewed
first draft, its guide and manifest remain unchanged. The new section
uses the [complete geometric derivation](../root/curved/marked-cycle-derivation-v1.md),
the [source-graph seed](../../theory418/root/octic/native-source-graph-output-v1.json),
and its [exact parameter dependency](../../theory418/root/octic/exact-moving-isogeny-output-v1.json).
The seed's older residual-status fields are historical; the new derivation
and [final geometric review](../review-math/curved-final-review-v1.json)
supply the precise marked-coordinate completion.

The [recipe checker](../root/curved/marked_cycle_checker_v2.py) takes
[the basis-target request](../root/curved/requests/recipe-original.json)
and emits at most 2048 exact translated ideal specifications, with
rational cycle coefficients. For a changed target, use
[recipe-changed.json](../root/curved/requests/recipe-changed.json).
Its [independent recipe review](../review-math/marked-recipe-review-v1.json)
checks five targets, all four phase cosets, and seven hostile cases.
The finite output is an equations-and-saturation recipe; no expanded
Gröbner bases for all translates or arbitrary Hodge inverse is asserted.
The source seed and its parameter dependency are both pinned in the new
paper manifest. Native public-wrapper admission is separate from the
mathematical statement and the separately callable finite checker.
