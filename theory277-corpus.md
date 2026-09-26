# Theory277 — bounded post-blind vanishing-cycle challenge

ADVISORY exact-source, atlas-adapter and orthogonal packet.
Baseline `c94227d06f53c51fafcf741b5cd1ff0f49ddc5b5`;
`automatic_promotions=0`. Intake followed the durable blind freeze
`theory277-blind-halo.json`, SHA-256
`75c716f10afdd733890e4ac7e6202dbeea726e936997191af22b6a8b40a5103e`.
The mirror was read only. No download, source rewrite or corpus management
occurred. No whole paper is certified.

## Selected pinned mechanism

Morihiko Saito, *Thom-Sebastiani Theorem for Hodge Modules*,
arXiv:2605.05782v1, dated 2026-05-07 in mirrored metadata.

- TeX: `../poly-assist/sources/arxiv/2605.05782v1/source/TS0n.tex`,
  SHA-256 `bc1a4025cb4d819498ea7d50569de3a07e19ae252281ec1e6279921629bb18e8`.
- Archive: `../poly-assist/sources/arxiv/2605.05782v1/source.tar`,
  SHA-256 `7951b2c27ab37bbb78d93329a07e89bcf065bd638910ba38e01a2ffde6b216b6`.
- Metadata: `../poly-assist/sources/arxiv/2605.05782v1/metadata.md`,
  SHA-256 `9a7c10a10a15366a51895492dd2c2d14c1c6ac4a39316ce36c45776dfa30500a`.

Exact selected statements: Theorem 2.5 at lines 691-699, and Theorem 5.3
at 1581-1588. Context read: 105-245, 459-740, 1308-1495 and 1550-1602.
The source's abstract and introduction do not replace these hypotheses.

Theorem 2.5 uses complex analytic spaces X_a, holomorphic functions f_a,
and bounded constructible complexes K_a over a commutative noetherian
coefficient ring A. It identifies the shifted vanishing-cycle complex of
f_1+f_2 on K_1 external-tensor K_2 with the external tensor of their shifted
vanishing cycles on f_1^-1(0) x f_2^-1(0). Here the shift is phi[-1], and
monodromy on the target is the tensor product of the two monodromies.
The required guard is vanishing of phi_(f_a-c)K_a at every nonzero c,
after the permitted neighborhood restriction. An isolated singularity is
NOT a hypothesis of this statement.

Theorem 5.3 is the mixed-Hodge-module version for bounded derived objects,
with A a subfield of R and the same nonzero-value support guard. Its target
is a TWISTED exterior product. Equations (5.1)-(5.3), in the read context,
retain eigenvalue-dependent Hodge/weight shifts and a beta-function
comparison correction involving the nilpotent monodromy logarithms.
Consequently an ordinary unshifted tensor product of Hodge filtrations is
not licensed by the source. These are source-scoped statements; the whole
proof of the mixed-Hodge-module theorem was not reconstructed here.

## Receiver-local adapter and missing map

The actual affine fourfold is the fibre f+g=-1 with

    f(a,q,h)=a^2-q^8-h^8,
    g(b,d)=(b^4-d^4)^2.

Both are weighted homogeneous of degree eight (weight four on a and one
on the other variables). Direct differentiation gives Crit(f)={(0,0,0)}
and Crit(g)={b^4=d^4}; every critical value is zero. Thus, for constant
rational sheaves, the nonzero-value vanishing-cycle guard is satisfied.
The source supplies a legitimate candidate local sheaf-theoretic receiver
even though g is nonisolated. The finite algebra

    C[a,q,h]/(2a,-8q^7,-8h^7)

has dimension 49. The fibre g=1 is the disjoint union of the two actual
affine quartics b^4-d^4=+1 and -1. These facts identify inputs; they do not
compute the image of the given residual surfaces in a global join model.

Missing adapters: a precise global/local comparison for the selected affine
fibre with all monodromy conventions; a comparison carrying the actual
proper maps P_+,P_- from `theory277-hodge.md`; and, for a Hodge response,
the filtered and rational comparison with the source's twists intact.
No Betti-number product is substituted for these maps. No global topology,
same-cycle response, Chow vanishing, or ambient nonvanishing is claimed.

Cheapest falsifiers for a proposed transport are: a nonzero critical value
in the named coefficient complex, use of phi without the shift, omission
of an eigenvalue-dependent Hodge/weight correction, or inability to identify
the two actual embeddings rather than only their common abstract source.
The last is active here: K_+ and K_- have isomorphic normalizations and a
common product-curve cover, so an invariant of that abstract source alone
annihilates their difference. It cannot supply the required -64 ambient
extension value.

## Orthogonal/historical challenge and intake bounds

The blind finite-equational observer-separator question stays inactive:
no concrete old countermodel or changed realization contract was supplied.
No ETP or AC search/replay ran. A distinct historical boundary is sharpened:
identical abstract sources with two maps to one receiver are not identical
cycle pushforwards. The new common product cover therefore challenges any
genus/Betti-only observer without reopening or refuting old mathematics.

One additional 2026 source was screened only: Kloosterman,
arXiv:2609.18313v1, *Nodal deformations of hypersurfaces with an ordinary
m-fold point*. Its metadata and one commented Thom-Sebastiani reference
(TeX line 169) were inspected; no theorem was imported. All other local
search hits were filename-only screening, not source reads. The companion
JSON records this boundary and the screened-file pins.

Pipeline: mirrored -> screened -> selected exact statements and conventions
read -> native critical-value guard verified -> guarded candidate adapter.
The normalization, product torsor, and proper-graph Chow presentation were
manually discovered; they are not literature-originated constructions.
All fifteen standing hard gates remain open, and no unaffected benchmark
receives a fabricated connection.
