# Theory345 root lanes: independent bounded review

Advisory skeptical review of `theory345_uniform`, `theory345_pole` and
`theory345_cross`, their written arguments and tests. No author files, atlas,
grammar, source mirror or commits were changed by this reviewer.
`automatic_promotions = 0`. This is not review of the reviewer's own
normalization lane.

Campaign baseline is `098a568df5635a33613ebea6368ca7bc76ac10b4`.
During review the parent advanced HEAD to
`b4ef124053d89c68382dcad66a1323c54c1daf3f` (constructive successor/blind
deck freeze); the three lanes were still untracked working artifacts.
The review started on their initial versions and records corrections rather
than rewriting the initial finding into retrospective approval.

## Findings and disposition

1. **Storage admission gap, repaired before freeze.** The initial uniform
   reader bounded each decompression, but trusted the declared aggregate
   before loading chunks and checked actual totals only after accumulating
   the rows. Manifest and packed-file reads were also unbounded. Thus its
   stated storage bound was not enforced at the allocation boundary. This
   finding was sent promptly to the author. The revised implementation uses
   bounded reads (256,000 manifest bytes; 1,000,000 packed chunk bytes),
   strict descriptor/digest/count checks, at most128 chunks/100,000 rows,
   descriptor aggregate preflight, and actual incremental aggregate caps
   before extending the retained row list. Each decoded chunk is at most
   700,000 raw bytes, the total admitted raw payload at most64,000,000 bytes.
   The existing twelve frozen chunks are unchanged. Independent malformed
   digest/preflight and bounded-read probes reject; the author's hostile
   aggregate tests reject before any chunk read. These are payload and
   finite-allocation bounds, not a64MB resident-memory promise: decoded
   Python containers have overhead and rows are retained for verification.
2. **Exact input type and scope wording, repaired.** Uniform non-dictionary
   packets originally reached `.get` and raised `AttributeError`. The added
   exact dictionary guard now gives the expected `ValueError`; independent
   probes of `[]`, `None`, `True`, `3` and a string reject. The phrase “every
   output may now reenter” was narrowed to this frozen witness-closure
   output. There is no generic arbitrary-hierarchy capture compiler claim.
3. **Analytic authority boundary, clarified.** Pole's runtime accepts bounded
   rational parameters and named assumptions; it does not accept/evaluate
   an arbitrary phi or current, verify its sup bound, or compute the variable
   operator. Its new explicit conditional theorem-parameter receipt and
   negative runtime fields preserve this distinction. The written analytic
   argument is independently reconstructed below; it is not established by
   the jet unit test.
4. **Source dimension label, repaired.** The toric no-map source constructs
   complex fourfolds X,Y over a complex threefold base B. The initial cross
   proof called the source example a threefold; the author corrected this.
   No native implementation of those fourfolds or all ring isomorphisms is
   present or accepted.

No unrepaired mathematical contradiction was found in the bounded native
claims reviewed here. This conclusion does not promote the source-scoped
category/gluing recipes or discharge standing benchmark hard gates.

## Uniform: what the complete capture actually checks

The retained capture has8,127 addressed columns and8,092,950 raw source
bytes in12 deterministic gzip chunks. Its five-dimensional/five-stage
witness closure is larger than344's original6,456-address checkpoint.
That checkpoint was not a lossless reusable input; the new capture includes
the additional input-face/residual dependencies needed for admission.

The verifier decodes each actual native simplex and its signed input faces,
checks canonical unique addresses and ordered integral tensor coefficients,
and substitutes a stored-only lookup for H. Missing recursive occurrences
therefore reject instead of invoking a hidden H producer. Bar residuals
retain both outer actions. The checked equation is
`dH - (-1)^n H(input-boundary) = C`, with the actual degree n and sign.
The carrier check keeps the left native simplex, total degree and unique
right lift sheet. The degree-one AW order-homotopy and each higher
sheet-local tensor cone are reconstructed and compared to the stored H.
Hence the acceptance condition is stronger than “some solution of the
boundary equation exists”: the prescribed contraction gauge is retained.
Native minima, lift signs, sheet addresses and full input-face payloads are
also compared, not inferred from a digest.

Completeness means all stored equations plus the explicitly required frozen
witness/face/stage closure and its looked-up dependencies. It is not all
columns of the global mesh, all dimensions, or an independent proof of every
inherited344 helper. The local checks use the actual344 cell/lift/AW kernels;
the written all-finite recursion has a different authority from this finite
8127-column computational receipt. The unchanged inline literal cap is not
bypassed: the small declared capture envelope enters a separately bounded
storage interface, while each retained row still passes literal validation.

Falsifiers/reopening: a missing stored dependency, changed oriented face,
Boolean coefficient, bar/Koszul sign error, different sheet gauge or carrier,
loss of actual chunk bytes, or changed native recipe requires rejection and
review. A new witness, dimension, stage family, storage policy or checker
dependency needs a newly pinned capture and validation; this review does not
extrapolate the frozen data to that changed client.

## Pole: independent analytic reconstruction

Let Omega be the actual four-real-dimensional Abel cube; keep one relative
or absolute Hodge form boundary choice and baseline constant smooth metric g.
Take real smooth phi supported strictly in the interior, `|phi| <= M`, and
`f = epsilon phi`, `g_e = exp(2f)g`. The q-form inner-product density is
`exp((4-2q)f)`. Thus on degree2 the Hilbert inner product and star are
unchanged, and `delta_e,2 = exp(-2f)delta_g,2`. Combining the degree3 norm of
domega and the degree1 norm of delta_e omega yields exactly

`q_e(omega) = integral exp(-2f)(|domega|_g^2 + |delta_g omega|_g^2)`.

The coefficient is positive, bounded above/below and equals1 near the
boundary. The same smooth boundary core has equivalent graph norms; taking
closures gives the same relative/absolute form domain. This proves common
form domain, not equality of operator domains. Adding the unchanged mass1
gives the positive selfadjoint closed-form operator `A_e >= 1`. The sandwich
`exp(-2|epsilon|M) q_0 <= q_e <= exp(2|epsilon|M) q_0` and Taylor remainder
`2 epsilon^2 M^2 exp(2|epsilon|M) q_0` follow pointwise and then by integration.
This proof uses no unchanged Fourier eigenbasis or homothety clock law.

For fixed marked functionals the degree1 metric-dual adapter is
`F_R,e = exp(-2f)F_R`, while the degree2 adapter is unchanged. For finite-order
distribution currents this statement is interpreted on smooth test forms
and extended by duality, not as a claim that every such current is a bounded
L2 functional or has an L2 Hilbert Riesz representative. Smooth multiplication
and the distributional Leibniz rule give the exact additional gradient term:

`B_e = exp(-2f)B - 2epsilon exp(-2f)dphi wedge F_R`,

`Q_e = Q + (1-exp(-2f))B + 2epsilon exp(-2f)dphi wedge F_R`.

Taking an interior patch with `F_R = dy2` and `dphi = dy1` exhibits a nonzero
wedge term; a constant phi near the actual support is a legitimate zero
control. No claim that it is universally nonzero is accepted. Compact support
and finite order survive, but a uniform variable-coefficient heat/Schur
expansion, leading constants, Mellin residue and cross-term estimates do not
follow from the form sandwich and remain missing.

The source connected-sum reverse-Riesz theorem has complete model manifolds,
Ricci lower bounds, a common Sobolev dimension nu>2 (or Nash at nu=2), and
model reverse estimates in `1 < p < nu`. This bounded cube has not been
equipped with those inputs. Source proximity supplies no gluing theorem.

## Pole: universal quaternion identity and loop bound

For quaternion columns `(u1w1,u1w2,u2w1,u2w2)`, left multiplication by
`u1^-1` and right multiplication by `w1^-1` when nonzero reduces them to
`(1,w,u,uw)`. Subtracting real parts leaves
`(1,Im w,Im u,Im u cross Im w)`; its determinant is
`-|Im u cross Im w|^2`. The positive determinant scales cancel the norms in
the imaginary adapters, yielding the stated exact identity with
`Im(conj(u1)u2)` and `Im(w2 conj(w1))`. Zero cases follow by polynomial
continuity. This independently fixes the orientation sign. The Sage check
also verifies the16-variable polynomial identity, but the written reduction
is the universal argument.

For a=1/4,b=1/8 write the unscaled loops as
`A=(cos s,sin s,a+sin3s)`, `B=(cos t,sin t,b+sin3t)` and
`K=|A cross B|`. Replacing B by -B if necessary changes b to -b and t to
t-pi, without changing K. The horizontal angle delta then lies in
`[-pi/2,pi/2]`. Its cross coordinate gives `|sin delta| <= K`; therefore
horizontal separation is at most`sqrt(2)K` and `|delta| <= pi K/2`.
The horizontal cross coordinates and `|A_z| <= 5/4` give
`|A_z-B_z| <= (1+(5/4)sqrt(2))K`. The sin3 difference contributes at most
`3pi K/2`. Thus

`|a-(+/-b)| <= (1+(5/4)sqrt(2)+3pi/2)K < 8K`.

The last numerical inequality can be bounded rationally using
`sqrt(2) < 10/7` and `pi < 22/7` (the resulting sum is15/2<8).
Since `|a-(+/-b)| >= 1/8`, `K >= 1/64`. The actual positive loop scalar
factors are at least1/2 and3/4, yielding
`|r_a cross r_b| >= 3/512`, hence the global determinant upper bound
`-9/262144`. No grid minimum is used in this argument.

The source's gamma first coordinate has absolute value at most
`1+3a/4 < 3/2`, so the supplied Hopf arguments have xi1>=1 and
`rho+xi1 >= 2`; the positive square-root branch is globally admissible.
Free product seeds `f,g:T2 -> R5` are not supplied. The free
`F=(f,g,h):T4 -> R14` statement is therefore conditional, not a native full
free-map output. Quaternion associativity creates neither octonion nor
von Neumann nor fractional point-set cell inputs.

## Cross: reconstruction and category boundaries

For every admitted integer a in[-8,8], adjacent rays
`(1,0),(0,1),(-1,a),(0,-1)` have determinant1 and form a complete fan.
Rows of the inverse ray-column matrix are dual tangent covectors; inversion
recovers the original ray columns. Permuting cones or rays does not lose
their unordered marked pairs. The independently checked dual pairings and
all17 admitted parameters support the finite implementation. A global
lattice change must transport weights contravariantly, not erase the marking.
The equal Betti vector `(1,2,1)` of H_0,H_2 loses information retained by
their distinct marked packets. This is an actual smooth toric surface fan
client, not arbitrary quasitoric reconstruction or a local-resolution cast.

The SL3 middle-cell three-summand formal control has K0 character
`j_st-(t+t^-1)j_s`. Duality sends J_st to J_ts and reverses both shifts and
weights, so the proposed object is not self-dual. It cannot be the image of
self-dual L_s under a functor preserving that supplied duality. This finite
formal calculation does not construct the actual sheaf/module category;
the source's module-category repair is not an executable monoidal functor.

The other cross-source guards survive exact-source review: twisted Satake
uses its finite-field/characteristic and half-Tate context; its active
de-equivariantized Ext-formality theorem at2344–2354 is genuinely active,
unlike the older duplicate inside an ignored macro. Its abelian equivalence
is not a supplied monoidal/benchmark receiver. Ekedahl/Raynaud canonical
representatives require the bounded coherent/two-band setting, actual
finite-interval compatibility and Hom vanishings, not generic derived
strictification. The toric bundle no-map separator is source-scoped, and its
displayed product formula for p1 at242 has the wrong degree; native use must
use the standard sum of squared divisor classes. The source's specified
ring isomorphism preserves total Chern classes, and its actual no-map
argument uses a pulled-back nowhere-zero section excluded by spin/Rohlin.

Albanese recognition extends a rational map to the abelian target without
asserting an empty common base divisor; the source explicitly retains its
effective common divisor. No huge computation was replayed. The comass
source's exact region is `sum lambda_i^2/(1+lambda_i^2) <= 1`; rank>=3
pairwise area constraints alone are weaker. A calibration/minimal-graph/PDE
receiver and algebraic cycle effectivity are still not supplied here.

## Executed checks and provenance

Actual backend: Sage10.9 Python3.12.13 through
`/home/ogi-agent/.local/bin/glibc-local-run`; read-only test execution used
`PYTHONDONTWRITEBYTECODE=1` and the repository apoly/tests PYTHONPATH.
The revised uniform suite passed8 tests in25.227s; pole/cross passed11 tests
in0.819s after the conditional-receipt clarification. Additional independent
preflight/malformed-digest, bounded-read and five non-dictionary envelope
probes passed. A final uniform replay after the small dictionary-guard edit
was running at this draft freeze and is recorded below on completion.
The initial storage failure was established by code inspection; an attempted
old-version allocation probe raced the author's repair and did not execute
against the old implementation. It is not represented as a reproduced
allocation measurement.

Files read: AGENTS.md, benchmark-halo-protocol.md and corpus-observatory.md;
all three author modules/proof notes/test files in this review; relevant
`apoly/theory344_overlap.py` indexed hierarchy/cell/gauge sections425–598;
`theory344-pole.md` domain/Riesz/homothety sections38–92; and the complete
literal guard in `apoly/theory316_services.py`24–53. The pinned capture
manifest and all12 chunk contents were read by the native test verifier.

Read-only mirror source passages (not whole-paper independent validation):

- `2609.23172v1/source/freeMapsOnTori.tex`:337–432,482–565; SHA256
  `3b6db242402c9f1e0e3e6a7c72d0b83333d4ac536dd6fcaafefc57883f28ece9`.
- `2609.21399v1/source/main.tex`:242–279; SHA256
  `cbcbc2fcf2dade08fd0201ae0066367426255159083a3d85862acb64293729cd`.
- `2609.27412v1/source/Equivariant_boridsm_rigidity_2.tex`:175–250,365–417;
  SHA256 `decd904d9430c0d5f7c34c82e54afa32abcf1d43997cdb464ca62f6f3d87eaa8`.
- `2609.39721v1/source/text.tex`:1175–1215; SHA256
  `1583b9e64ea2448662e93b7081c5fdfae9ba663bcc93e31bea302676058e5be0`.
- `2609.39079v1/source/Twistor_Satake.tex`:126–170,430–500,2160–2378,
  2415–2448,2460–2510,2644–2686; SHA256
  `0c4543d9c7b1f46cc0ef5a055a25f98cc705cccc53103958d81af22f2180973b`.
- `2609.39293v1/source/ekedahl-equivalence-paper.tex`:1549–1629; SHA256
  `2b1da3d3ee8d04b44f513e51067fe8091d55c27f4755052dcd77ed238fa958d0`.
- `2609.39707v1/source/main.tex`:160–270,298–327,330–379,612–634; SHA256
  `1eed0039788ee2899d6d5893fae6c712449e9311eb678f096f45fa1e07b6b0bf`.
- `2609.39159v1/source/The_Exact_Comass-One_Region_and_Contact_Geometry_revised.tex`:
  85–147; SHA256 `2b1551e2030cfa619feb5b3315d3d3a6e5495fb17c6d0dd669bffab29d9ce96e`.
- `2609.23124v1/source/SurfaceNew.tex`:468–563; SHA256
  `906d20a02826e2db2671acdcba9c70c59c604d355c6f6af89d2c1df8a7b724fe`.

Reviewed artifact pins at2026-10-01 11:45 UTC, after author corrections:

- Uniform module `322302b87699a464c0e21c75ae97704de62b65eb2722f5910a3914e09b7a7977`;
  proof `8e0b76b6b0323902dd3bdd2e62743e742f7f3b05007302d68661e334c9c248be`;
  tests `93f3a9e702ed9945f1890298c3503df627809fba2281de941ac92bbfbd9f3523`.
- Pole module `eb3b116837758ad5f4bb945c99e70550f68366972d97cdd07d01d91a3ad55643`;
  proof `0ab0fd2e6cdc53c71c1b2676eb8891204c76e4f98d99aae2e32673d0275e6e12`;
  tests `ab6e4211ada431118dc06f186072433045ba9358e2e78f86a2b4199111bf3d71`.
- Cross module `f7ce97ed66c19763550d565f62c894356b93c3aeddb5e0324254ce57eae03691`;
  proof `f5681cbd90aeabb88689ca02734a4aa0aabccd741005693846e01876831ccb23`;
  tests `44ab773b71e88a63378122695f21364f14f3546b69909e145943b1fdd0f32eb6`.
- Capture manifest `ccc6b1e3df81ccdfa537614f0f844471d62c61d1fb14b8e4a6b5006ca1e4607c`.

Bounds survive only under the stated coefficient, native realization,
domain, branch, variance, support, marking and storage guards. Analytic
parametrix, actual free seeds, actual category inputs, global toric bundle
construction and all-column mesh exhaustion remain separate reopening debt.

## Final review freeze — 2026-10-01 11:49 UTC

The final uniform replay, after the exact dictionary guard, passed8 tests
in25.802s. Pole/cross replay after the final distribution-adapter clarification
passed11 tests in0.857s. Thus all19 relevant tests pass on the final reviewed
code. The second uniform replay was needed for the changed guard; this is
not evidence of19 mathematically independent families. The extra independent
probes noted above also pass. No further author proof/test edit was requested.

The author additionally made the distributional interpretation explicit in
both pole code and proof: `current_adapter_scope` excludes an automatic L2
Riesz representative. Final pole module SHA256 is
`1fa4168240fe938cffa7667a44937c6114474d25d309e1ac8b7f2136256e932a`;
final pole proof SHA256 is
`bc9649d867d62f54dd51b3fef98d7c950c91a0edb87c8804c817f91c5d71d5b5`.
Other11:45 artifact pins above are unchanged. These append-only correction
pins retain the original author construction and independent reviewer
finding origins. This packet is frozen advisory evidence, not promotion.
