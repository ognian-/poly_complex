# Reproducing the octic calculations

`manuscript-v2.md` is a review draft, not a submitted or user-accepted paper.
It uses the exact field
\(\mathbf Q(\zeta_8,c)\), \(\zeta_8^4=-1\),
\(c^2=\zeta_8+\zeta_8^3\), and rational/integer matrix arithmetic.

| Claim | Main exact artifact |
|---|---|
| Six-by-six CI determinant and its compact factorization | [orbit_core_v1.py](../octic/orbit_core_v1.py) |
| Saturation, global linkage, boundary support and two-sheet scroll origin | [linkage-scroll-certificate-v1.json](../octic/linkage-scroll-certificate-v1.json), [producer](../octic/linkage_scroll_certificate_v1.py) |
| Full S and residual orbits, Gram/Smith data and relative saturation | [orbit-lattice-output-v1.json](../octic/orbit-lattice-output-v1.json), [producer](../octic/prove_orbit_lattice_v1.py) |
| Degree-four map from Aoki curve products | [map certificate](../../theory435/octic/aoki-shioda-map-comparison-output-v1.json), [proof](../../theory435/octic/aoki-shioda-map-comparison-v1.md) |
| Source versions and exact passage references | [source-execution-v1.json](../octic/source-execution-v1.json) |
| Artifact SHA-256 hashes | [manifest-v1.json](../octic/manifest-v1.json) |

The larger receipts include the actual integer matrices. In the orbit
receipt verify `U_A M_A = H_A`, `C_A H_A = M_A`, the Gram reconstruction,
and the unimodular change from the eight S rows to the saturated kernel
of all outside-character columns. In the linkage receipt, each printed
saturated generator has an explicit `T^n*g = sum(a_j*Q_j)` witness with
`n <= 2`; the global ideal equalities include lifts in both directions.

The checked runtime is SageMath 10.9. From any directory, run the supplied
phase checker with absolute paths:

```sh
/home/ogi-agent/.local/bin/glibc-local-run \
 /home/ogi-agent/.local/sage-10.9/bin/python \
 /home/ogi-agent/github/poly_complex/campaign-code/theory436/octic/phase_orbit_checker_v1.py \
 --input /home/ogi-agent/github/poly_complex/campaign-code/theory436/octic/positive-request-v1.json
```

It emits JSON to stdout; `--output NEW_FILE` creates a file exclusively.
The positive request returns the eight-generator S form `1024 I8`.
`changed-request-v1.json` supplies three Z_c phases and full classes,
returning Gram diagonal 320 and off-diagonal 32. Wrong Ω, wrong receiver,
Boolean phase and extra promotion-key requests reject. Exit codes are 0
for PASS and 2 for REJECT. The exact contract and fixture hashes are in
[service-contract-v1.json](../octic/service-contract-v1.json).

The mathematical producer scripts deliberately refuse to overwrite frozen
outputs. To repeat them, first make a separate repository checkout or
copy preserving the relative paths, then remove only that copy's intended
output receipt before running its producer. No network access is needed.
The PDFs and extracted source texts are the pinned files under
`campaign-code/theory435/octic/sources/`; the external literature mirror is
not modified or required by these computations.

The first scroll run failed because a target coordinate collided with the
number-field generator name. The corrected target names are `y0,...,y5`;
`linkage-scroll-run-v2.log` records the successful exact computation. The
failed log is retained for provenance. This was an implementation failure,
not an alternate mathematical result.

These are exact computational and source-based certificates. They are
not a formal proof-assistant verification, and they make no assertion of
ambient primitive saturation in integral Betti cohomology.

The frozen first manuscript remains in `manuscript-v1.md`; its original
reproducibility text is preserved byte-for-byte as `README-v1.md`.
The current manuscript corrects one form-feed corruption in formula (15)
and adds editorial spacing to prose and references. No mathematical claim
was changed. `draft-manifest-v2.json` pins the current draft and this guide.
