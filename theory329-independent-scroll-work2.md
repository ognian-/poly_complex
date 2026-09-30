# Theory329 — independent scroll and Work2 reconstruction

Fresh orthogonal/native-completion role cross-assigned after its own
completion proof. Advisory review only; main integration retains authority.
Baseline `57bdceed7c490a302806eb0b39db406251657984`, blind freeze
`29290e6a6342aacb890fbfb594ea39196e25e98e`. `automatic_promotions=0`.
No main proof, receiver, code or evidence was modified by this review.

## Pins and actual checks

| Reviewed artifact | SHA256 |
|---|---|
| `theory329-scroll.md` | `01161cb8c10c9792bd6c7771ea390e7f19628d1ad82a85e4a00358dfbdfd8316` |
| `theory329-scroll-receiver.json` | `52136f8d117b00f4398deafb2b879514986c0532301fab64cec8e523fe8aebaf` |
| `apoly/theory329_scroll_cas.py` | `c6756c4447ae627f5ae9f3f59826bb3bd1641cbcaafdebfb70ca8e058585c283` |
| `theory329-work2.md` | `0bfcce6bf72642f1cf7b6592ea42802ebac8e778dc4a43e22f85120f90b3d4b0` |
| `apoly/theory329_work2.py` | `85841e1888d9972c27ef02d009a731933c3ed4573e135159450e29059cef23d9` |
| `tests/test_theory329_work2.py` | `0bc68e1c0e527349666e8e6d86f2637ad20bb9de4a3c48ef60643243e430f77c` |

The read-only call `theory329_scroll_cas.verify()` was run in Sage, using
its lex ring independently of the producing degrevlex ring. All six literal
gradient identities and five inclusion identities passed. No Groebner
dimension was substituted for those polynomial equalities, and the review
did not run the file-writing CLI. The host's Sage launcher needs `sage -c`
with the absolute apoly path inserted into sys.path; `sage -python` is not
supported by this launcher. This operational correction has no mathematical
effect. Six scroll tests and the latest eight Work2 tests passed.

## 1. Actual scroll and characteristic-zero smoothness

The projective gradient scheme over Z is the right object for the transfer.
A generic point in its image would force the whole of Spec Z into that image
because the map is proper and the image is closed. Six identities placing
positive coordinate powers in the gradient ideal over F101 exclude every
geometric projective point, not merely F101-rational points. This contradicts
nonempty generic fibre. No flatness of the gradient scheme is required.
Euler with 3 invertible correctly identifies the gradient and hypersurface
singular loci in the two relevant characteristics. The pinned integral
equation, not a generic probability statement, is the receiver.

I independently reconstructed four affine charts of the surface scheme:

```text
x0=1: x2=x1^2,       x4=x1*x3;       free x1,x3;
x2=1: x0=x1^2,       x3=x1*x4;       free x1,x4;
x3=1: x1=x0*x4,      x2=x0*x4^2;     free x0,x4;
x4=1: x1=x2*x3,      x0=x2*x3^2;     free x2,x3.
```

They cover the projective minor scheme: on D(x1), q1 makes both x0,x2
invertible. Thus the charts give a smooth reduced surface, including the
line where the conic block vanishes. Its weighted ruling recovers
P(O(2)+O(1)), not an unweighted P1 product. The standard height-two
Hilbert–Burch presentation eliminates an irrelevant embedded component;
together with these overlapping irreducible charts it supports the stated
prime/saturated ideal. No missing scroll point or singular chart appeared.

The normal calculation independently gives
`c1 N_(S/P5)=6H+K`,
`c2 N_(S/P5)=15H^2+6HK+K^2-c2(TS)`.
Dividing by `1+3H` yields `6H^2+3HK+K^2-c2(TS)=7`.
Smooth S and X make the rank-two normal exact sequence and oriented
self-intersection applicable. With H=e+2f and K=-2e-3f, the numbers
`H^2=3, KH=-5, K^2=8, c2(TS)=4` reproduce7.

The Gram determinant12 proves independence of the two actually produced
classes and its inverse reconstructs only their declared span V. It does
not make the pairings conservative on full H4 or prove full Hodge rank2.
The nonexhaustion flag, signed-rational/effectivity distinction, pinned
receiver digest and coefficient guard remain necessary and are present.

## 2. Proper trace, central degeneration and orientation

Substituting the two literal moving hyperplanes gives the displayed G_t.
Its x5-leading coefficient1 makes the affine graded algebra free over
C[t,x1,x3,x4] with basis1,x5,x5^2; grading separates free pieces, so the
flatness explanation added to the proof is sound. It is not an assertion
that every proper section family is automatically flat.

For t>0 the plane-cubic derivative equations force x5=0. If x4=0 they
force x3=0, impossible in P2; otherwise x3=-t*x4/2, and the remaining
derivative is `3(1-t^3/4)x4^2`. Thus no extra singular fibre occurs for
0<t<=1. Each positive fibre has only its stated cone vertex. At t=0 the
three reduced planes meet on the stated complex line, whose real dimension
is2. The vertex trace has real dimension1. There is no unexamined interior
real-four-dimensional singular stratum that could contribute a new boundary
component to the oriented five-trace.

At a generic central plane point away from the shared line, the simple
factor gives a smooth limiting complex surface with multiplicity1. The
orientation `dt followed by complex fibre` induces +Y1 at the upper end
and minus each central plane at the lower end. The boundary sign and all
three +1 multiplicities therefore reconstruct correctly. Projection to X
is proper and commutes with the singular-chain boundary.

The added triangulation citation was independently checked in the primary
[Ohmoto–Shiota v2 PDF](https://arxiv.org/pdf/1505.03970), dated7 August2017.
Theorem1.1 gives C1 realization; Theorem2.2 gives compatibility with finitely
many subsets, and Theorem3.1 smooths a chosen triangulation while preserving
its simplices. Proposition4.2 retains the fundamental-cycle hypothesis.
Thus endpoint/stratum-compatible triangulation should be cited via2.2/3.1,
not silently inferred from1.1 alone. The proof's native orientation and
codimension analysis supplies the fundamental relative chain, rather than
asking Proposition4.2 to produce it. This is a nonblocking citation
refinement, sent to main, not a discovered failure of the trace.

The native geometric chain/current is constructed under those premises;
its finite singular triangulation is not emitted. The API explicitly keeps
that effectivity distinction. An abstract class equality is not promoted
into an enumerated five-chain or an all-cycle moving lemma.

## 3. Marked singular cap and subdivision degenerates

The integer graph map sends the24 signed Freudenthal four-simplices to
literal singular simplices of the original marked real torus. Integer
translations cancel opposite cube faces. The transverse r1=r2=0 inverse
image is the actual two-torus, not a rank shadow. The negative sign in
`nu_f=-dr1 wedge dr2` compensates the swap from (r1,r2,gamma1,gamma2) to
the complex orientation (r1,gamma1,r2,gamma2). The gamma orientation is
therefore positive, and the final 2x2 minor of B_gamma is1-4=-3.
The degree-four bare projection factors through a two-dimensional image;
it cannot replace this degree-changing cap-plus-push.

I additionally tested repeated-vertex simplices `(p,p)`, `(p,p,q)`,
`(p,p,p)`, `(p,q,p,q)` and `(p,p,q,q)` in dimensions1–3. Each independently
satisfied `d^2=0`, `d Sd=Sd d`, and `dH+Hd=Sd-id`. In particular
`d[p,p,p]=[p,p]`, not0: the nonnormalized singular chain complex retains
constant higher simplices. The corrected additive boundary accumulator is
essential; overwriting coincident faces would fail exactly here.

Coning at the barycentre and the induction for H work on these affine
singular maps despite degeneracy. Global integer lift normalization in
torus_push identifies genuinely equal torus simplex maps; it is not an
arbitrary quotient of chains. The general dimension-four argument is
written induction, distinct from the finite dimensions1–3 tests.

The current fixture copies GRAPH, rejects bool/float matrix entries, and
rejects a changed matrix without mutating the global graph. The API's
receipt is not a serialized list of every simplex, but the public finite
cube/push/subdivision constructors retain exact vertices and coefficients.
This supports a recoverable finite marked construction, not the unimplemented
generic cap-naturality or semialgebraic triangulation compiler.

## Disposition

No mathematical counterexample to the scoped scroll or Work2 conclusions
was found. The added literal identities, native chains and guards survive
independent reconstruction. Acceptable authority remains written geometric
proof plus exact finite companions and separately stated source premises;
no formal geometric proof, full exact-fibre Hodge exhaustion, arbitrary
singular chain compiler or broad benchmark discharge is inferred.
