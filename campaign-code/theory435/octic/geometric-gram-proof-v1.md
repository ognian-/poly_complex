# Independent geometric reconstruction of S²=3072

This addendum checks the intersection number without Villaflor's residue
intersection formula. It uses the already established global Chow identity
S=24h²−ΣZ_c and computes the residual Gram matrix geometrically.

Each Z_c is a complete intersection of degrees(2,2,4) in P5 contained in smooth
X=(F=0). For F=Σf_i g_i, the g_i have no common projective zero on Z_c: otherwise
dF=Σg_i df_i would vanish there, contradicting smoothness of X. This is also
checked as an exact projective ideal saturation. Locally an invertible g_i
allows one f_i to be eliminated modulo F; the other two equations give a regular
embedding Z_c→X, even where Z_c might be singular. The normal sequence is

    0 → N_(Z_c/X) → O_Z(2)⊕O_Z(2)⊕O_Z(4) → O_Z(8) → 0.

Consequently c(N)=(1+2h)²(1+4h)/(1+8h)=1+20h² through degree2. The regular
embedding self-intersection formula gives Z_c²=20deg(Z_c)=320. One precise
source for this formula is the self-base-change case of Stacks
[Lemma42.59.10, tag0FV9](https://stacks.math.columbia.edu/tag/0FV9), read
2026-10-19: the pulled-back morphism is the identity, and the excess bundle is
N_(Z_c/X). Its local-complete-intersection and finite-type assumptions hold.
This does not apply a smooth normal-bundle shortcut to S itself.

If c'²≠c², the two quartic equations give U=V=0, while their different quadratic
coefficients force x0x1=x3x4=x2=x5=0. Then U=V=0 forces every coordinate to
vanish. Thus the projective intersection is empty; the checker verifies that
its irrelevant saturation is the unit ideal.

For c'=−c the intersections have x2=x5=0, x0x1=x3x4=0, and U=tV. Choosing
one zero coordinate from each binary pair leaves a P1, on which U=tV has four
distinct points. Thus there are sixteen support points. At each point the two
surviving coordinates are nonzero. The first Z_c is smooth there with local
parameters x2,x5: its quadrics solve the vanished binary coordinates and its
quartic solves the surviving coordinate ratio. The equations of Z_(−c)
restrict to x2²=x5²=0. Each local intersection length is4, hence total64.
The exact homogeneous intersection has constant Hilbert polynomial64 and
radical Hilbert polynomial16.

Both residual surfaces are local complete intersections, hence Cohen–Macaulay,
and their intersections are proper of dimension0. The restricted two equations
are a system of parameters in a Cohen–Macaulay surface local ring, so the higher
Koszul Tor groups vanish and these lengths are the intersection multiplicities.
Equivalently, Stacks [tag0FF7](https://stacks.math.columbia.edu/tag/0FF7),
Lemma42.59.8, applies to their expected-dimension base change.

In the order c,−c,ic,−ic the resulting Gram matrix is

    [320  64   0   0]
    [ 64 320   0   0]
    [  0   0 320  64]
    [  0   0  64 320].

Its entries sum to1536 and deg(ΣZ_c)=64. Hence

    S²=24²*8−2*24*64+1536=3072,
    (S−16h²)²=3072−2048=1024.

`check_geometric_gram_v1.py` verifies the normal-map surjection, normal Chern
coefficient, all six proper pair intersections, and the final arithmetic. It
matches the previously computed residue Gram exactly. Two implementation-only
first-run failures (a three-row expected matrix and a Sage-integer JSON print)
were corrected; neither changed a mathematical computation. The source adapter
and frozen v1 determinant receipts remain unchanged. Root adjudication remains
pending and automatic promotions remain zero.
