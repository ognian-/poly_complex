# Theory266 — Hodge source and receiver review (advisory)

This source-review assignment began only after the blind halo was frozen
(JSON SHA256
`96e20cf1171eae513ad258e3e0914541ae7969bdfdaafe4fb7af32c4b2adaca2`).
No authoritative atlas, grammar or benchmark record is changed here.
`automatic_promotions = 0`.

## Disposition

The relative join can inject monodromy coinvariants, provided it is established
as a rational morphism of polarizable pure variations, not merely as a
fibrewise injection. The polarization gives the required equivariant
retraction. Separately, Sasaki's dimension restriction excludes his
residue/singularity comparison proposition at \((p,n,d)=(3,1,4)\), but does
**not** exclude the earlier general admissibility theorem. For a genuine
decomposable relative cycle, an explicit Kummer extension supplies a
dimension-independent route to both admissibility and its topological class.

## Sources actually read and pinned

1. [Ziv Ran, *Cycles on Fermat hypersurfaces*, §4, printed pp. 138–141](https://www.numdam.org/item/CM_1980__42_1_121_0.pdf),
   browser read only, no local mirror. §1 declares complex coefficients.
   §4 constructs the ruled-cycle correspondence using a projective-line
   bundle over the product of two smooth same-degree hypersurfaces. Theorem
   4.8 proves injectivity on primitive homology, by a map of universal local
   systems and deformation from Fermat fibres. This is not stated there as a
   coinvariant theorem. The source supports the geometric input; the
   retraction proof below is a separate reconstruction. Remote content digest
   was not exposed by the browser; the URL, title and page range are the
   locator, not a claimed immutable hash.

2. Mirrored Sasaki, arXiv:1809.05633,
   `Limits_and_Singularities_of_Normal_Functions.tex`:
   SHA256 `4cb32cbd2a536929c1af343b464813b75705534b341904843c0e19364e384764`.
   Archive SHA256
   `713b6778cfd9544312598c2af1e6c03a81418a4dd15d8ed53210e00e0626a8a1`.
   The mirror identifies an unversioned arXiv ID; do not invent a v-number.
   Read §§2 and 4, especially lines 384–391, 416–449, 466–491.

3. Mirrored Kerr–Lewis–Müller-Stach, arXiv:math/0409116v1,
   `AJKLM.tex`: SHA256
   `b1abf974da5472e55c0b83549280e93d03730b4e1c31c03e1e771ee74cc8634e`.
   Archive SHA256
   `00e2648e24e7752d4d15ea8db7e49895f56c3c0c9b24e054b76ceafb2a41cbd6`.
   Read §5.3–5.6, particularly lines 1059–1078, 1094–1138,
   1160–1231.

4. Mirrored del Ángel–Doran–Iyer–Kerr–Lewis–Müller-Stach–Patel,
   arXiv:1704.04779v2, `Kelevator082418.tex`: SHA256
   `2dc32cb203c499ef7980fe3d6a63c224b310dfef37998b18f5b506fcf65b909e`.
   Archive SHA256
   `8477ec03d5944657006acb118aba737538c2ce7b38f2bda60ce3dce6da3f13f3`.
   Read introduction lines 312–349, rational KLM statement 529–540,
   §5.2 lines 1438–1501 and theorem labelled `limThm` 1632–1697.

The three mirrored directories under `../poly-assist/sources/arxiv/`
were read-only. No source was mirrored, changed or refreshed.

## Reconstructed polarization splitting lemma

Let \(A,B\) be rational polarizable pure VHS of equal weight on a connected
smooth base \(S\), and \(J:A\to B\) an injective VHS morphism. Put \(W=J(A)\).
Choose a flat rational polarization \(Q_B\) of \(B\).

The restriction \(Q_B|_W\) is nondegenerate. Indeed \(W_s\) is a sub-Hodge
structure at every fibre. Its Weil operator preserves it; the
Hodge–Riemann positive Hermitian form restricts positively to it. A vector
in the radical of \(Q_B|_{W_s}\) is therefore zero. This is a Hodge
argument, not the false assertion that every subspace of a nondegenerate
bilinear space is nondegenerate.

Consequently \(B=W\oplus W^{\perp_{Q_B}}\). Because \(Q_B\) and \(W\) are
flat rational data, the complement is a rational sub-local-system and a
sub-VHS. The orthogonal projection followed by \(J^{-1}\) gives
\(r:B\to A\), with \(rJ=1\). It commutes with every monodromy operator.
For one puncture with monodromies \(T_A,T_B\),

\[
 \bar r\,\bar J=1:
 A/(T_A-1)A\longrightarrow B/(T_B-1)B
 \longrightarrow A/(T_A-1)A.
\]

Thus the first map is injective. For unipotent monodromy it similarly
injects \(N\)-cokernels; \(T-1=N\,u(N)\), where \(u(0)=1\), so the images
of \(T-1\) and \(N\) agree over \(\mathbb Q\). On admissible geometric VHS
the maps extend functorially to LMHS; the singularity target retains the
Tate twist in \(\operatorname{coker}(N:V_{\lim}\to V_{\lim}(-1))\).

For the proposed join, the required types are
\[
 A=(R^1f_*\mathbb Q\otimes R^1g_*\mathbb Q)(-1),\qquad
 B=R^4h_*\mathbb Q_{\rm prim},
\]
both weight four. On a smooth locus of the family
\(F_s(x)+G_s(y)=0\), let \(p:P\to C\times_S C'\) be the relative
projective-line bundle and \(q:P\to X\) the proper incidence map. Then
\(J=q_*p^*\) has the stated degree and twist. Its algebraic definition is
rational and Hodge-compatible; complex injectivity implies rational
injectivity. The entire construction must be relative over the same base.
A pointwise choice of splittings cannot replace this.

Hostile control: let \(B=\mathbb Qe_1\oplus\mathbb Qe_2\),
\(T(e_1)=e_1,\ T(e_2)=e_2+e_1\), and \(A=\mathbb Qe_1\).
The inclusion is equivariant and fibrewise injective, but its map on
coinvariants is zero. Here no nondegenerate polarized sub-VHS structure
with this inclusion is supplied. This proves why the polarization guard
is substantive.

## Exact Sasaki scope separation

Sasaki's theorem labelled `Zucker` at lines 384–391 takes a smooth
proper family and a global higher cycle in
\(CH^p(\mathfrak X^*,n)_{\rm prim}\), meaning fibrewise zero generalized
Hodge class. It states admissibility without \(p\ge d\) or \(n\ge p\).
For smooth projective fibres and rational coefficients, the relevant
generalized cycle class vanishes when \(n>0\) by weight.

The later proposition labelled `cd for sing` at lines 466–478 explicitly
requires \(n\ge p\) or \(p\ge d\). The proof at line 483 uses this to remove
\(\Omega_{Z_t}\). Neither inequality holds for \((3,1,4)\).
Therefore this proposition cannot be cited as a dimension-independent
residue/singularity equality. The proof would need an actual vanishing or
a correction term, not just the formal substitution of indices.

KLM's general current construction and its §5.6 primitive
\(\Xi\), satisfying \(d\Xi=\Omega_Z\), explain what must be retained outside
the simplified range. Also, the v1 moving assertion is broader than the
rational statement used by the later elevator paper. This review uses
\(\mathbb Q\) throughout and makes no integral moving-lemma claim.

## Direct decomposable Kummer route

Assume a smooth proper projective family \(X\to S\), a global relative
codimension-two algebraic cycle \(Z\), and a regular invertible parameter
\(t\) on the punctured base. Then \((Z,t)\) defines a relative class
\(\xi\in CH^3(X,1)_{\mathbb Q}\). The function has no zero or pole on the
punctured total space. Its global existence must be checked; separately
choosing cycles on fibres is insufficient.

Let \(V=R^4h_*\mathbb Q(3)\). The normalized class of \(Z\) gives a flat
Hodge morphism \(\mathbb Q(1)\to V\). Push out the Kummer extension
of \(t\) along this morphism. Its local lift has the form
\[
 \widetilde\nu(t)=\frac{\log t}{2\pi i}\,\beta,\qquad
 T_E(e)=e+\beta,\quad T_E|_V=T_V,
\]
where \(\beta\) is the image of the chosen rational Tate generator;
Tate normalization and positive-loop orientation must be fixed together.
Thus the underlying local-system extension class is
\([\beta]\in V_{\mathbb Q}/(T_V-1)V_{\mathbb Q}\).
When the target monodromy is unipotent so that its rational logarithm is
defined, \(T_V\beta=\beta\) gives \(N_Ee=\beta\), with no higher correction.
This logarithmic statement is not an assumption of ambient unipotence from
semistability of the curve source. If a further cover \(R=u^e\) is used to
make the target unipotent, the Kummer branch increment is also multiplied
by e. Without that extra guard, the preceding T-coinvariant computation
remains the stated receiver. This clarification records the independent
Theory266 review; it does not broaden the source theorem.

This has three distinct authority components:

- **Topological computation:** the logarithmic branch increment is the
  displayed coinvariant class. Alone it does not prove admissibility.
- **Hodge/admissibility input:** the actual global higher cycle satisfies
  the source-scoped geometric admissibility statement in Sasaki and,
  independently, the elevator introduction. Equivalently, the explicit
  Kummer variation is admissible and a Hodge pushout preserves this.
- **Identification as regulator:** KLM's \(n=1\) current is
  \(\log(t)\delta_Z\); the regulator respects products. On a fixed fibre
  \(d_{\rm rel}\log t=0\), so the relevant \(\Omega\) vanishes for this
  *specific* decomposable cycle even though \(p<d\). This is not a
  general dimension-based vanishing theorem.

A nonzero flat algebraic \(\beta\) is a Tate sub-VHS. The polarization
lemma then splits it off, so \([\beta]\ne0\) in coinvariants. Alternatively,
if the source class is already detected in its own coinvariants, the
relative join retraction transports that nonvanishing. This conclusion
requires a Hodge subvariation, not just an invariant vector.

KLM's current definition is by pullback followed by pushforward; for the
specific decomposable cycle proper functoriality also follows directly
from \(q_*(\log t\,\delta_D)=\log t\,\delta_{q_*D}\), with
cycle multiplicities and codimension shifts retained. Under the join
\(p^*:CH^2(C\times C',1)\to CH^2(P,1)\) and
\(q_*:CH^2(P,1)\to CH^3(X,1)\); this is the correct target grading.
No assertion of regulator indecomposability follows: this route is
deliberately decomposable.

## LMHS foundation and limits of this review

The elevator §5.2 treats the weight-\((-r-1)\) VHS
\(R^{2p-r-1}\pi_*\mathbb Q(p)\). It defines the higher admissible extension
and identifies its singularity with \([N\nu_{\mathbb Q}]\) in
\(\operatorname{Hom}_{\rm MHS}(\mathbb Q,\operatorname{coker}N(-1))\).
This is applicable to \(p=3,r=1\) once the geometric/admissibility guards
are supplied. Its general theorem `limThm` proves vanishing residue
implies vanishing singularity, and computes limits for cycles that extend.
Do not infer the converse, nor nonzero-residue detection, from that
one-way implication alone.

No named Theory266 family's smoothness, divisor existence, primitive
projection, coinvariant value, or proper-map degree was audited in this
source assignment. These remain receiver-local checks for the integrator.
No classical Hodge universal gate is discharged by these conditional
constructions. The strongest exact next test is to supply the actual
relative \(p,q,Z\), verify all source/target gradings, and then apply the
split-injection plus decomposable-Kummer calculation.
