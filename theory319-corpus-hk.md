# Theory319 — hyper-Kähler sources and orthogonal DB-Massey intake

Advisory source/comparison packet; automatic_promotions=0. Baseline
`1d72a693f0d4f70f5b0ef6819bb10860c16190ac`. This source-only agent reviewed
the handoff before the campaign and is reused transparently, not relabeled
as a fresh blind sentinel. Theory319's fresh blind geometry/RDIC packets
were frozen before these campaign source contacts. The `poly-assist` mirror
was read only; nothing there was downloaded, repaired or rewritten.

## 1. Authority and provenance

The external papers below are pinned by arXiv version and precise inspected
sections, not claimed fully proof-audited. No local mirror copy of the four
hyper-Kähler references was found by bounded filename inspection. They were
read from their primary arXiv pages; no source archive was installed. The
orthogonal source is the existing unversioned mirrored DB-Massey TeX, pinned
by its literal raw-file digest. Its pass1 digest is different and is not
substituted for the TeX bytes. Machine metadata gives approximate global
theorem numbers although the TeX resets numbering by section, so anchors
below use author-supplied labels.

The handoff itself is `/home/ogi-agent/tmp/hyper-kahler-hodge.md`, raw SHA256
`eda75e81d1931f36f5995d62bb260e811ce4fea28d73b567d9aec9e9ca1e1b51`.

## 2. Source-scoped mechanisms

**Van Geemen–Rapagnetta, 2607.18341v1.** Read introduction, Theorems0.1–0.3,
Proposition1.11, sections1.13–1.15, Corollary6.3, Proposition7.2, Lemma7.3
and section7.4. The geometric embedding requires a very general
discriminant-one Weil fourfold, up to isogeny. The arrow to its resolved
Kummer fourfold is rational. The Chern-class route targets Weil classes;
it is not Hodge for the hyper-Kähler sixfold. Section1.13 states only a
nonzero rational proportionality for the BBF dual and c2. Before receiver
promotion, reconstruct its normalization and the algebraic H2 contribution
in section1.14. Section1.15 excludes the required K3-type H2 mechanism for
the general nontrivial-discriminant fourfold and general higher-dimensional
Weil variety. These are guarded exclusions of this mechanism, not a ban on
all maps or correspondences. [Primary source](https://arxiv.org/html/2607.18341v1)

**Verbitsky, alg-geom/9307008v1.** Inspected definitions2.1–2.4,
Theorems2.4–2.5, and the statement/context of6.2. Compactness, an already
existing stable holomorphic bundle and invariant c1,c2 are substantive.
Curvature invariant under the induced SU(2) gives a hyperholomorphic
connection. The quadratic deformation statement is local, not a theorem
that every tangent vector integrates or every rational class is a Chern
class. Root's L⊕L pilot is not stable; its explicit Maurer–Cartan proof
must stand independently. [Primary source](https://arxiv.org/pdf/alg-geom/9307008v1)

**Markman, 2204.00516v2.** Inspected Theorems1.1,1.4,1.5 and Definition1.3.
The receiver is a rational BBF Hodge isometry between K3^[n]-type manifolds;
projective endpoints yield algebraic correspondences. The full-cohomology
lift can reverse degrees, requiring the stated c2 power and rational scalar
when recovering H2. Rank-normalized kappa uses nonzero rank, with
kappa(F)=ch(F)exp(-c1(F)/r); no rank-zero input is licensed. This is not a
general Hodge-class producer. [Primary source](https://arxiv.org/html/2204.00516v2)

**Kaledin, alg-geom/9612016v1.** Abstract/statement-level only: integrability
concerns the genuine hypercomplex twistor construction. No general
point-dependent quaternion rotation, projectivity, or bundle production is
imported. [Primary source](https://arxiv.org/abs/alg-geom/9612016v1)

**Novelty control.** Markman2502.03415v2 already claims algebraicity of Weil
classes for discriminant-minus-one abelian sixfolds and all discriminants
in dimension four. Only its abstract was inspected here, not its96-page
proof. Those cases cannot be casually labeled unresolved targets.
[Primary source](https://arxiv.org/abs/2502.03415v2)

## 3. Receiver-local normalization and falsifiers

The correct resolved-graph formula for an actual isogeny s:B'->B and
embedding i:K(B)->X is

    z=s^* p_* (i q)^* c2(TX) in CH^2(B')_Q,
    p:Bl_(B[2]) B -> B, q:Bl_(B[2]) B -> K(B).

There is no degree-two division in this pullback. A trace or reverse
pushforward would have its own degree normalization. The correct open
domain is B' minus s^(-1)(B[2]), not automatically B' minus B'[2].

Here is an independently reconstructed conditional producer: on that open
domain U, the differential-injective map has rank-two normal bundle N_U and c1(N_U)=0,
because TB' is trivial and TX has c1=0. Hence

    c2(N_U tensor L^m)=c2(N_U)+m^2 c1(L)^2.

If an actual coherent extension, ample twist and regular section are
supplied, let Z be the closure of its codimension-two zero locus. The finite
complement has codimension four, so localization makes CH^2(B')->CH^2(U)
an isomorphism. Therefore [Z]-m^2 c1(L)^2=z in Chow. The missing explicit
embedding/sheaf/section data are not supplied by writing this formula.
The source existence theorem can calibrate it, but a genuinely new
representative requires new constructive data and a novelty comparison.

Cheapest hostiles: take a nonprojective endpoint; use a rational map as a
morphism at its base points; drop the isogeny; divide graph pullback by two;
ignore divisor products in class comparison; use a nonregular section;
assume a fixed smooth-bundle deformation changes its Chern character;
or apply stable-bundle transport directly to L⊕L.

## 4. Orthogonal reader: DB-Massey and the class/Chow boundary

Pedro Magalhães, *Products in absolute Hodge cohomology and mixed Hodge
formality*, mirrored source
`../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex`.
Read the mixed-Hodge convention and comparison sections, labels
`mhc-defi`, `del-vs-bei`, `Pmhalgmodels-prop`, `Mhalgmodel-rema`,
`phi2-theo`, `phi2split-coro`, `double-DB-eq`, `AJdobDel-prop`,
`3db-massey=obs-prop`, and the final Chow–Künneth proposition.

The source's mixed Hodge complex convention is absolute-Hodge: weight p
on H^n Gr_p, versus p+n in Deligne's convention. Its comparison is

    Dec(W)_k A^n = W_(k-n) A^n intersect
                         d^(-1)(W_(k-n-1) A^(n+1)).

Finite type, regularity and strictness are actual hypotheses. In the
bar-cobar model, Hodge filtration is pulled back through the comparison
isomorphism; freely extending it unchanged is not justified. These are
relevant checks for the campaign's filtered endpoint square, not a proof
that its finite sparse model is already the variety's mixed Hodge diagram.

In `phi2-theo`, vanishing of the first obstruction gives algebra formality
in D(MHS); the converse is stated with pure cohomology. It does not remove
all higher formality obstructions. The triple product needs its specified
canonical-lift regime and retains full indeterminacy. The coefficients
are a subfield of R, not an integral torsion detector.

For smooth projective X and cycles A,B whose cohomology product vanishes,
`AJdobDel-prop` identifies the double product with AJ(A.B), interpreted in
the quotient from `double-DB-eq`, not an indeterminacy-free invariant of
the two Betti classes. The example from successive blowups of P3 along
two points and a curve shows why products invisible to cohomology may
remain visible to Abel-Jacobi. A multiplicative Chow–Künneth decomposition
only implies vanishing of the first obstruction in the stated proposition;
it does not prove injectivity of the cycle-class map or full formality.

**New receiver-local negative check.** The actual native smooth octic
fourfold of `theory319-hodge.md` has H^3(X,Q)=0 by weak Lefschetz. Its
ordinary codimension-two Abel–Jacobi target is therefore zero. Thus this
source suggests a useful diagnostic but does not settle the campaign's
explicit homologically trivial Chow residual. This is an exact failed
observer, not evidence that the residual is zero or nonzero. Reopen with
an actual rational equivalence, a suitable higher invariant, or a different
receiver with nonzero odd cohomology and a compatible cycle transport.

No full source theorem is newly proved here. The main campaign decides
which conditional interfaces and independently reconstructed claims to admit.
