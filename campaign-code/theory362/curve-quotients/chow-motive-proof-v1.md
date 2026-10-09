# A rational-Q curve-motive passage, with actual graphs and retained 3-denominators

This is a separate advisory successor probe. The question and proposals are pinned in `reverse-isogeny-motive-prospective-v1.json` before the new checks. The previous sealed manifest-v1 and curve-quotient-proof-v5 are immutable. Automatic promotions=0. This proof strengthens selected curve results to explicit rational Chow-motive statements; it does not turn a Betti identity into a Chow identity, and it does not authorize integral-Z_(3) conic motives or a standing Hodge target cast.

## 1. The reverse Q-degree-nine isogeny is literal

Let Eminus be y²=x³-480x+4048. Its point P=(12,4) has order3. Applying the actual pair-kernel Vélu formulas from the sealed proof gives

    x1=x-96/(x-12)+64/(x-12)²,
    y1=y[1+96/(x-12)²-128/(x-12)³],

with target Eprime:y1²=x1³+11664. On Eprime the point(0,108) has order3. The second pair-kernel map and rational scaling are

    x2=[x1+46656/x1²]/9,
    y2=[y1(1-93312/x1³)]/27.

They satisfy y2²=x2³-432, the actual original E. Both displayed maps have degree3; their composed x-rational map has degree9 and rational coefficients. All16 new polynomial/order/field/degree checks pass in `reverse-isogeny-exact-v1.json`. The kernels are genuinely Q-rational in this reverse direction. The first forward Q-degree-nine map in the sealed packet need not be confused with a Q-degree-three map; none is being asserted.

Thus f:Eminus→E is an actual degree-nine isogeny over Q. On h1 Chow motives it has an inverse with coefficient1/9, constructed below. This is a rational-Q passage, not a3-local isomorphism. The sealed endomorphism-order obstruction at3 is unchanged.

## 2. Explicit point projectors and compatible zero cycles

We use rational Chow motives with correspondences composed by intersection and proper pushforward. For a smooth projective curve D with a degree-one zero-cycle α_D defined over Q, write

    π1,D = Δ_D - α_D×D - D×α_D.

The two omitted summands are the usual h0 and h2 point projectors. Any claim below is a statement in rational Chow groups/correspondences with these projectors, not just in realization. The standard curve-Chow formalism is used: point projector identities follow from degree(α)=1; correspondences of finite curve quotients are their actual graph cycles.

On the genus-two curve C:y²=64k⁶-20k³+1 choose

    α_C=¼[(0,1)+(0,-1)+∞+ +∞-],

where y/k³=±8 distinguishes the two rational infinity points. This cycle is invariant under the hyperelliptic involution ι, the actual bielliptic involution h(k,y)=(1/(4k),y/(8k³)), and the deck action ρ(k,y)=(ζ₃k,y). In particular h exchanges the pairs at zero and infinity; no unrecorded point choice is needed.

For fτ:S→C choose α_S=½ fτ*α_C, where here the star is divisor pullback. Its full Q-defined support is

    α_S=⅛[2P+ +2P- +Z+ +Z-],
    P±=(±1,0),
    Z+=the closed divisor w=0,s²+s+1=0,
    Z-=the closed divisor w=0,s²-s+1=0.

Each Z has degree2. The two P's are the ramification points of fτ and occur with multiplicity2; the other four geometric points are unramified. Thus α_S has degree1 and is invariant under σ,τ,στ andρ. This is an algebraic zero-cycle over Q, not an assertion that the four quadratic points are individually Q-rational.

For any degree-two quotient f:S→D of this Klein four action set α_D=f_*α_S. Then f^*α_D=2α_S and f_*α_S=α_D, so its graph and transpose commute with the corresponding π1 projectors. For fτ the choice is exactly the specified α_C. For the other quotient B=E and for the elliptic quotient S/σ, the descended remaining involution is inversion and fixes a rational origin. Their degree-one cycles are inversion-invariant; the difference from that origin is2-torsion in Pic0 and vanishes with Q coefficients. Thus the usual rational-origin h1 projectors agree in CH0_Q. Similarly set α_D±=(f±)_*α_C for the two genus-two bielliptic quotients; they agree with their rational origins(u=∓2,v=0) in CH0_Q. All coefficient and point-choice changes are accounted for explicitly.

## 3. Quotient graph identities hold in Chow, including ramification

For a finite degree-two quotient f:D→D/a by an involution a, let u_f be its transpose graph and v_f its graph, each sandwiched by the compatible π1 projectors. The actual fiber-product cycle has precisely the two graph components Δ_D and Γ_a with multiplicity1. Ramification points make the components meet but create no additional dimension-one component. Consequently, before realization,

    v_f u_f = 2 π1,D/a,
    u_f v_f = π1,D(Δ_D+Γ_a)π1,D.

These are rational Chow correspondence identities obtained from the actual finite morphism. This is the requisite stronger premise; an identity only on free Betti operators would not suffice.

The full V4 quotient of S is P1 with coordinate k. Its degree-four graph identity similarly gives the sum of the four action graphs. Since h1(P1)=0, their average vanishes on h1(S) as a Chow projector, not only as a rank-zero cohomology space. Hence the usual three character projectors give a genuine decomposition

    h1(S) ≅ h1(S/σ) ⊕ h1(C) ⊕ h1(B).

Let Mminus=(S,π1,S(1-Γ_σ)/2). On this actual anti motive the quotient pullbacks from C and B=S/(στ) have inverses the respective pushforwards divided by2:

    U=(u_fτ,u_fστ),
    V=(v_fτ/2,v_fστ/2).

The cross terms vanish in Chow because the two quotient summands have opposite involution characters; the exact action graph relations and 2 invertibility give this without any Betti conservativity assumption. On Mminus, (1+τ)/2+(1+στ)/2=1, so UV=1; the individual degree-two graph identities give VU=1. Therefore

    Mminus ≅ h1(C) ⊕ h1(B).                         (3.1)

For the genus-two curve, the hyperelliptic quotient C→P1 similarly gives Γ_ι=-1 on h1(C) *as a Chow correspondence*. The actual h and h'=ιh quotients give the same graph-composition construction:

    h1(C) ≅ h1(E+) ⊕ h1(Eminus),                  (3.2)

with inverse coefficients1/2. Combining the explicit Q-isomorphisms E+=E and B=E gives

    Mminus ≅ h1(E)⊕h1(E)⊕h1(Eminus)               (3.3)

in rational Chow motives over Q. The finite-kernel and polarization data from the sealed packet accompany these maps; they are not being discarded by choosing rational coefficients. In particular the h splitting is not deck-equivariant: hρh=ρ^-1 remains true. There is no diagonal CM-marked identification implied by (3.3).

## 4. The actual odd-degree isogeny gives a rational h1 inverse

For an isogeny f:Eminus→E of degree9 with rational origins, the graph/transposed-graph composition on E is9Δ_E. The opposite composition is the sum of translation graphs over the finite kernel. After inserting h1 point projectors, each translation graph acts as the identity. This last statement is an algebraic curve-Chow fact: translation leaves a divisor's Néron–Severi class unchanged, and the difference of the translated diagonal line bundle from the diagonal lies in Pic0(Eminus×Eminus)=pr1*Pic0(Eminus)⊕pr2*Pic0(Eminus), whose vertical/horizontal correspondences are killed by π1 on both sides. Equivalently it is the standard fully faithful correspondence description of h1 of curves via their Jacobians. It is not inferred from translation's cohomological action. If individual kernel points require extension, the sum descends, and rational transfer makes the same identity over Q.

The odd-order kernel has sum zero, so f^*[O_E]=9[O_Eminus] in CH0_Q; the graph compatibility with point projectors is valid. Thus with u=π1,Eminus Γ_f^t π1,E and v=π1,E Γ_f π1,Eminus,

    vu=9π1,E,   uv=9π1,Eminus.

Hence v:h1(Eminus)→h1(E) is an isomorphism with inverse u/9. A dual-isogeny proof is an alternative: use f^∨f=[9] and ff^∨=[9], and the algebraic h1 Jacobian functor sends [9] to9. Both routes keep the factor9 visible. Neither is a Z_(3) isomorphism, and neither cancels the noncommuting marked-deck choices.

## 5. Conditional adapter to the actual conic threefold

This section is explicitly conditioned on root's independent adjudication of the conic-source audit. The frozen audit is `campaign-code/theory362/conic-source/conic-source-audit-v1.md`; its exact source is Nagel–Saito arXiv:0806.1507v2, now pinned physically in this campaign. The relevant primary statement is Theorem1 (source.tex lines153–160): for base S with H1(S)=0, it gives an isomorphism of rational Chow motives

    h3(Y) ≅ ⊕_j Prym1(D_j/C_j)(-1).

Here Y=Bl_L X is the actual smooth projective conic bundle over P2. Theorem2 and Proposition2.5 construct the anti incidence maps, projectors and their rational Chow compositions; they are stronger than the isolated free-Betti lift. On each geometrically connected normalized component cover the Prym1 motive is the anti h1 motive with the point projectors above. The conic audit must supply the actual receiver, all seven glued nodes, incidence variance/transpose signs and completeness. We do not infer these hypotheses from (3.3).

Under those premises, its actual normalized components are the two retained T≅E line covers and S. Thus (3.3) supplies an explicit rational-Q source-motive adapter

    h3(Y) ≅ h1(E^4×Eminus)(-1).                  (5.1)

The maps consist of the literal quotient graphs above composed with the source's actual incidence correspondences and their signed inverses. The two T factors remain the already-known cone families, not new independent mathematical examples.

Passing from Y to the literal cubic X retains the standard **compatible blowup Chow-motive/Chow–Künneth decomposition** as a named premise. The blowup center L=P1 has no h1; in a compatible decomposition the middle summand therefore identifies h3(Y) with h3(X). Matching that decomposition to a pre-existing marked X projector, if demanded, is an additional receiver-local obligation. No weight/Betti dimension argument supplies this compatibility by itself. Conditional on this standard compatible unmarked choice, (5.1) gives

    h3(X) ≅ h1(E^4×Eminus)(-1),

and composing the actual Q-degree-nine Eminus→E graph gives

    h3(X) ≅ h1(E^5)(-1)                          (5.2)

in rational Chow motives over Q, with an inverse involving1/9. This is a motive h1(E^5)(-1), not the whole motive h(E^5), not a principal-polarization equivalence, and not a diagonal deck/CM-marked isomorphism. It is also not the standing KS/cubic329/octic Hodge benchmark target. The native realization, physical compact GL10 marking, affine seam, integral CHM_Z_(3), and old nonsplit/weight defects remain pending.

The previous CP construction q=Bπ3,X A/9 from the degree-nine domination, with its actual pre-existing hyperplane π3,X and graph operands A,B, is preserved verbatim. The possible source-defined compatible h3(X) in (5.2) is not automatically that projector. An exact comparison of those Chow idempotents is recorded as separate receiver debt; agreeing Betti realizations or equal ranks cannot discharge it. The rational graph-motive statement above does not rewrite q, its field guards, or its3 denominator.

The strongest successor is to root-review the exact conic Chow operators and compatible middle projector, then use E^4×Eminus as the source at3 while reserving (5.2) for rational coefficients. This distinguishes a real unmarked rational-Q compiler passage from its integral3 and marked-action obstructions.
