# Theory343 — post-blind corpus mechanism packet

Advisory, read-only, `automatic_promotions = 0`. This is the same agent instance as the frozen blind sentinel, now assigned a new corpus role; it is **one sample, not an independent vote**. The blind JSON digest `08d580ac227a432459d80010647640d8b9bca596e26296b44239eae7bd98d7b2` was frozen before any mirror exposure. Only three primary mirrored sources were inspected. No Theory343 native frontier file was read, no mirror was modified or downloaded, and no atlas/grammar or benchmark claim is proposed.

Exact source/archive/metadata and passage hashes are in `theory343-corpus-reader.json`. All passages used for an admission must be read by the root. Whole-file hashes are raw bytes; passage hashes use universal-newline-normalized UTF-8 text.

## 1. Wei: obstruction first, then a relative filler torsor

Source: 1504.05055v3, Zhaoting Wei, *Twisted complexes on a ringed space as a dg-enhancement of perfect complexes*. Mirror main TeX: `../poly-assist/sources/arxiv/1504.05055v3/source/Twisted_complexes_on_a_ringed_space_as_a_dg-enhancement_of_the_derived_category.tex`.

Required passage ranges: 270–336 (types/signs); 342–391 (MC/differential); 563–587 (Hom acyclicity); 1142–1185 (p-good hypotheses); 1235–1264 (actual recursion). These are fresh reads of a prior342 lead because the new task asks about naturality/choice, not endorsements or replay.

The useful mechanism is to establish that the higher obstruction is closed in the **specific relative subcomplex** Hom(E[1],Cone(phi)), then use that subcomplex's acyclicity to solve its signed differential equation. It does not require full endomorphism acyclicity. Its hypotheses include bounded-above finitely generated locally free E, quasi-coherent acyclic cone, higher-cohomology vanishing on the required intersections, actual lower components, and p-good intersections for the twisted-resolution theorem.

Important variance defect: line286 defines Hom(E_last,F_first), but the following prose reverses E/F. The displayed formula, composition at298, and morphism differential at363 support last-index source / first-index target. Do not copy the conflicting prose into a native rule.

A receiver-local elementary consequence, **not attributed to the source**, is that solutions of d a=o form a torsor under closed degree-r maps; quotienting by boundaries leaves H^r. This is not a canonical representative. For the exact sequence 0→k e1→k²→k e2→0, all sections are s_a(v)=(av,v). The shear T_b(u,v)=(u+bv,v) fixes kernel and quotient and moves s_a to s_(a+b). A selector natural for all shears would force a=a+b for nonzero b. A new F5 check verifies that translation by1 fixes none of the five sections.

Cheapest hostile check: compute a nonzero actual obstruction class, detect a degree/endpoint error, or apply a native automorphism which translates a claimed canonical section. A new application must construct the actual Hom complex, prove the needed closure/acyclicity, and transport the **whole torsor** across truncation/base-change. Any natural selector remains additional data or debt. Neither arbitrary covers nor a native categorical/geometric receiver is constructed here.

## 2. Barwick: actual mates and mixed-variance transport

Source directory: 1404.0108v2, Clark Barwick, *Spectral Mackey functors and equivariant algebraic K-theory (I)*; TeX `../poly-assist/sources/arxiv/1404.0108v2/source/mack1.tex`. The mirror directory says v2, but metadata is unversioned. Archive and source are exactly pinned; official released-version binding has not been independently reconfirmed and remains a provenance guard.

Required passage ranges: 812–914 (adequate/disjunctive triples); 1387–1477 (mate, adjoints, completeness); 1483–1539 (fibration hypotheses); 1619–1697 (unfurling and span transport). The full later horn-filling proof was not reconstructed.

For a square s→s', t→t' with horizontal i,j and vertical q,q', the source's mate is

`i_! q^* → q'^* j_!`, both functors X_t→X_s'.

It comes from the unit id→j^*j_! followed by adjunction for i. Ingressive pushforward and egressive pullback require actual adjoints/lifts. On an adequate left- or right-complete triple, with the mate an equivalence on every required ambigressive pullback, unfurling packages actual cartesian/cocartesian lift data into cocartesian transport over the span category. A span s←f u→g t acts by **g_! f^***, not the reversed composite.

The alternate counit display at1416 has an f_! not labelled in its preceding square; use the type-correct unit/mate construction rather than silently repairing that display as evidence. Stronger Waldhausen/Mackey conclusions also need exactness and fiber direct-sum/coproduct conditions.

Possible application: retain a category/groupoid of all native section/filler choices and ask whether genuine push/pull/truncation transports define the needed fibration. A section torsor is not automatically a Waldhausen infinity-category, and underived base change may not preserve images or kernels. Cheapest falsifier: one noninvertible native mate or missing cartesian/cocartesian lift. Constructing a pointwise section or a formal commuting square is insufficient.

## 3. Orthogonal surprise: joint rationalization without dividing by parameter separation

Source: 2609.24248v1, Yixiu Xiao and Hongze Li, *Selberg sieve weights and sign changes of Kloosterman sums. I. Uniform asymptotics for shifted weights*. TeX `../poly-assist/sources/arxiv/2609.24248v1/source/partI.tex`. v1, archive, both metadata files and source are pinned.

Required ranges: 108–194 (exact theorem/guards); 215–283 (moving-profile warning and vanishing difference); 459–491 (axis factorization); 515–587 (outer residue); 717–812 (absolute scaled local error); 882–987 (joint rational inversion). Arithmetic/Euler-product and full tail proofs were not independently verified, so the global source theorem remains source-scoped.

The specified family uses fixed smooth normalized g supported in[1,2], Y→∞, R between Y^(1/5) and Y^(1/3), and independent shifts s,u∈[0,1/2]. The proof first takes an outer Mellin residue, gains a product w1w2 from exact axis vanishing, and bounds local absolute errors by scaling c=1/logR. Double Laplace inversion of rational kernels then uses a common integration variable r≤min(a,b). Its continuity/absolute-convergence argument includes a=b; it never divides by shift separation.

The mechanism is transferable as a proof *architecture*, not as a receiver theorem. In particular, fixed-profile asymptotics do not themselves control a family moving with Y.

A crucial boundary-layer caution follows from the source's difference profile H_t=G_0−G_t:

`Q_theta(H_t)=theta[4(theta−1)t+(12−2theta)t²−(20/3)t³]`.

This vanishes linearly in t, while the source's absolute error stays O(Y/log²Y). Relative leading-term control therefore requires t logY→∞; at t≈c/logY that error is comparable to the main term. No crossover coefficient follows from the bound alone. At exactly t=0 the profile is identically zero, an exact statement stronger than the generic error bound. A fresh nine-case Fraction check validates the displayed polynomial from the two bilinear-form integrals; it is not verification of the infinite arithmetic asymptotic.

A new analytic application would need its own joint kernel, crossover scaling, parameter-uniform domain/cutoff/force data, and tail/remainder estimates. If the leading term vanishes, either improve the error relative to that scale or leave the critical layer unresolved. The number-theory min(a,b) formula is not a new heat/forcing law.

## Bounded conclusion

The strongest shared construction question is transport of the **full native choice torsor** with correctly typed base-change mates; coherent choice of a representative is separate. The strongest orthogonal stress test is relative error in a joint vanishing regime, not merely absolute uniformity.

Three primary mechanisms were read, fifteen precise passage blocks hashed, two fresh finite local shadows checked, and zero historical checks replayed. No standing benchmark gate, global construction, or automatic promotion is claimed.

