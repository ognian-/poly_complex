# Theory351 independent skeptical reconstruction

This is an advisory reconstruction against baseline
`7e8b24b60cf16e7ae44a801cecb7752e6b986376`. Root alone adjudicates and
publishes. The written claims below are mathematical arguments accompanied
by selected exact checks; neither the checks nor this review are a formal
kernel proof. `automatic_promotions=0`. The review producer is retained at
[independent-review.py](campaign-code/theory351/independent-review.py), with
a main guard and refusal to overwrite frozen evidence.

## Four-flux branch and lower-bound argument

I reconstruct the integer branch lemma without an assumption on which of
the four fluxes vanish. Centered signed phases lie in `[-1/2,1/2]`. If their
sum is `s`, the centered combined phase is `S`, and `k=s-S`, then the required
interval for each representative is

    I_S = [(2S-9-|S|)/12, (2S+9+|S|)/12].

It contains the entire centered interval. For `k=1`, the largest component
is at least `(1+S)/4`. If `S<=0`, this is exactly the lower bound needed
after subtracting one; if `S>=0`, it exceeds the required `1/4+S/12`.
For `k=2`, `S<=0` and `s>=3/2`. With components decreasing, the second
largest is at least `(s-1/2)/3`, hence at least `(s-1)/4=1/4+S/4`.
Subtracting one from each of the two largest therefore stays inside `I_S`.
The changed entries are at most `-1/2`, so their upper bounds are automatic.
The negative cases follow by the exact identity `I_-S=-I_S`. This reflection
uses the closed centered interval, which includes the half-phase endpoint
omitted by a particular executable centering convention. No endpoint is
lost. Ties retain an axis order and do not become a natural choice.

The reflected flow must use the **forward endpoint** of each edge. Its
color increases by one; a negative native axis therefore evaluates the
forward value at `chi(v)+1`, then negates it. Summing the four direction
values gives `1/3+S/27,-1/3+S/27,S/27`, so native divergence is exactly
`-2/3,1/3,1/3`. A primitive torus slice contains nine vertices of each
color and has signed period `sigma_j*u_j`. The branch lemma thus enforces
all four flux phases and the sharp coefficient bound simultaneously.
Independent cubical incidence checks confirm all85 periods and actual324
equalities `g-f=J+delta h`, with J integral, on perturbed representatives
for the wrapped example, sharp half-phase example, and all-half ties.

For the lower bound, norm below `2/21` restricts attachment periods to
`1/3` or `-2/3`, and their sum forces27 negative vertices. Two adjacent
negatives pair an actual14-cell cycle to `-4/3`, so they cannot occur.
Every coordinate3-clique then meets the negative set exactly once.
Projecting along an axis gives an order3 quasigroup. A permutation of F3
is affine; distinct slopes in parallel rows would make their difference
vanish in a column. Each two-dimensional slice therefore has fixed nonzero
slopes. A coordinate slope is independent of each other coordinate, so the
entire quasigroup is affine with signed slopes. This is a proof of the
particular rigidity hypothesis; it is not a generic phase-pattern classifier.

Color-slice divergence sums force parallel primitive fluxes to agree. The
three literal closed108-cell layer cycles have pairings
`9+S',-9+S',S'`, where `S'=sum sigma_j*Phi_j(g)`. They yield lower bound
`(9+|S'|)/108`, hence the minimum signed combined phase bound for every
integral repair and every retained curl. Norm at or above `2/21` already
exceeds the entire family's maximum `19/216`. The construction and lower
argument therefore prove the stated unrestricted **family** distance
`1/12+min_sigma dist(sum sigma_j*t_j,Z)/108`.

The bounded region stress covers all five integer-wrap counts. A fresh
permuted486-prime representative has entered coefficients of at most192
bits and a constructed primitive denominator of901 bits. The independent
324-cell equality and native JSON transport still pass. This verifies the
changed producer's uncapped derived arithmetic; it does not widen ingress.
The global rank84 bounds `[10/81,55/162]`, C4=0, polynomial completion
guards, and old retained-choice obstruction remain untouched.

## Integral four-filler and complete map identity

I reconstruct the filler as three chain identities. First the oriented
product of the capped sphere cycle with the scalar triangle `[1,k,kl]`,
with the stated minus sign, has boundary

    P(kl;1,kl)-P(kl;k,kl)-P(kl;1,k).

Second, the exponent prism over the angular correction for l gives

    C_l^k(k)-C_l^k(1)-P(kl;1,k)+lP(k;1,k).

Third, the raw nested angular residual has pole-edge boundary `U_0-U_1`.
Its pole-edge two-chains have coefficient sum
`(1-kl)-(1-l)-l(1-k)=0`. Coning them within their respective pole edges
produces literal domain corrections with zero unnormalized mapped chain.
After those corrections the parameter-domain three-chain is actually
closed, so its convex-square cone has boundary

    C_(kl)-C_l^k(1)-lC_k.

Adding the first and third boundaries and subtracting the second cancels
all intermediate terms, giving `B_(kl)-p_k#B_l-lB_k`. This uses a convex
parameter domain before evaluating the sphere and Segre maps; it is not a
global contraction of P1. Empty fillers when a power is one respect the
frozen B1=0 convention.

A separate complete-map checker verifies selected pairs in both rulings
and a coprime(4,3) normalization. It compares the emitted boundary with the
actual frozen predecessor's B formula, not only vertices or homology.
It detects the raw nonclosed angular domain, failure of a naive nonpole
cone, cap deletion, and a sign change. Every emitted simplex has positive
exponent and u-vertices in `{0,1}`, so it defines a continuous actual map,
including its interior and collapsed pole faces.

There is a necessary qualification when a map-key calculation establishes
that a chain is nonzero. For arbitrary descriptors distinct keys need not
mean distinct maps: if u is constantly1/2, the projective radial coordinate
does not see the exponent. This does not affect the emitted family. With
u-vertices in `{0,1}`, an actual nonconstant map's pole values at ordered
vertices determine the entire affine u. On the open subset where u is
neither0,1 nor1/2, equality of radial coordinates forces equality of the
affine exponents. Equality of angular coordinates then forces the phase
difference to be a single integer throughout the connected simplex.
Constant0/1 factors are explicitly identified. The checker key is therefore
complete on this emitted family. The selected triple residual has362
nonzero actual-map classes and boundary zero; its nonzero-chain claim is
not merely a descriptor inequality.

All its simplices factor through the same named actual P1. For the selected
normalization the full affine relations `u1+u2=1`, `3e1=4e2`, and
`3phase1=-4phase2` verify that common factorization on every point.
Since H4(P1,Z)=0, this particular residual is null-homologous in Q. There
is no emitted5-filler, and literal coherence of the chosen4-fillers is false.
General ambient four-cycles are not covered by this factorization argument.

## Ambient carrier and transport boundary

I independently reconstruct the96-simplex ordered shuffle image of the two
capped sphere cycles and obtain the emitted Omega, with boundary zero.
For radial coordinate R=u/(1-u), the normalized sphere area pairs by
`integral_0^infinity 2R/(1+R^2)^2 dR=1`; constant caps contribute zero.
The oriented shuffle product and Fubini give product area period1.
Together with the actual Segre integral comparison, Omega generates H4(Q,Z).
Adding any integer multiple leaves a chosen filler boundary unchanged and
changes the difference class by that multiple. Ambient fillers modulo
five-chain boundaries form a Z-torsor, not a unique literal chain.

The actual maps f_(k,1) and f_(k,k) have the same first-ruling restriction
p_k but finite degrees k and k² on the four-dimensional carrier. For k>1
this gives an exact obstruction to recovering ambient top transport from
ruling data alone. Naming a P1 factorization and naming an ambient extension
are separate obligations. None of these geometric singular chains can cast
to the original retained Work2 receiver with C4=0. Chow relations and singular
homotopies remain separate realizations.

The existing maximal envelope audit pins the actual shared plumbing and
constructs twelve maximal prospective cases, with largest derived JSON
receipt7,561,260 bytes. Its pins independently match current code. The raw
one-megabyte/list/node limits apply to supplied input packets; final derived
results need not satisfy those re-ingress limits. The frozen first failure
receipt is retained and its proposed domain narrowing is superseded by the
audit. A compact future re-ingress contract is still absent. This review
does not repeat the64-pair/192-realization constructor census and does not
approve pending service activation.

## Authority and successor

The native theorem scopes pass independent mathematical reconstruction.
The source packet remains bounded, read-only and advisory: graph packing
does not remove the four flux rows, polygraphic coherence does not provide
an actual realization functor, and the positive-a Gamma expression remains
a guarded successor candidate rather than a currently executed producer.
All15 standing benchmark hard gates remain open. No formal kernel proof,
universal covering radius, canonical splitting, strict higher coherence,
explicit five-filler or general geometry-to-poly comparison follows.

The strongest successor is the actual triple five-filling and ambient
extension choice, with nonuniform attachment cuts and the matched-branch
Gamma producer as concrete paired reopenings. Main integration and the
publication route scopes must preserve these restrictions; final service
activation receives a separate changed-runtime audit after publication.
