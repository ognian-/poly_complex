# Theory 242 read-only mirrored-source intake

The corpus reader inspected pinned local source archives under
`../poly-assist/sources/arxiv`; this campaign did not alter that mirror.

| Primary source | Pinned source archive SHA-256 | Useful scoped method | Missing guard here |
| --- | --- | --- | --- |
| Davis–Yang, arXiv:2605.25314v3 | `4745695b3d66e3dbf45141019387e1bb058c07ce7527553a6c445ff9e50fe214` | Multivariate real-indexed `V` filtration, strict morphisms and proper direct image, Malgrange–Mellin and guarded monomial base change; see `source/severalvariable.tex` near lines 345–445 and 497–535. | Construct the actual holonomic Gauss–Manin module and simple-normal-crossings divisor after semistable reduction. The four summands `y_i^8` are *not* four SNC divisors. |
| Malmendier–Schultz, arXiv:2108.06873v2 | `e6829a428e107d28ed6233dcd99292570345a5f3da33b349adb50e38fb0e05c9` | Mellin–Barnes contours, branch sectors, and convergence for mirror Fermat pencils; see `source/20220503_MalmendierSchultz.tex` near lines 700–760 and 1200–1260. | Their mirror pencils are not the Theory 240 octic fourfold; do not import a period identity or contour into our receiver. |
| Saito, arXiv:2306.13038v2 | `9b7876394b320a03e25a938a6c2b17424c8371cc0e498ba12db21bdd805be8cb` | Rational-index nearby/V and non-unipotent monodromy guard; inherited from Theory 240. | Need the actual filtered nearby comparison for the selected rational Chow packet. |
| Karpishpan, alg-geom/9405005v1 | pinned in `theory241-corpus.json` | Second period differential method; inherited from Theory 241. | General method does not supply our matrix without receiver-local Griffiths calculation. |
| Movasati, arXiv:2502.19988v2 | pinned in `theory241-corpus.json` | Smoothness questions for plane combinations and Hodge loci. | A conjectural or source-scoped question is not a proof of our local ring. |

The new local Gamma–Fourier integral is derived directly in
`theory242-mellin-fourier.md`; neither the Davis–Yang nor the
Malmendier–Schultz source is used to assert a global period comparison.
Likewise, `theory242-second-response.md` is a smooth-fibre IVHS receiver,
and the collision local period is a separate receiver. Their connection is
an open same-family Gauss–Manin/filtered comparison, not a source-proximity
promotion.

**Outcome:** one source-scoped possible `V`/Mellin adapter and one explicit
non-applicable mirror-pencils contour. No source alone upgrades the
selected local period to a rational cycle, a Fox H contour packet, or an
arbitrary-class Hodge theorem.
