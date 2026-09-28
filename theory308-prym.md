# Theory308 — the Fourier sector equals graph averaging in rational Chow

Main proof, with a separate exact-source adversarial audit. Geometry remains
the good all-A1 compactified Prym receiver of306; rational construction is307.
Source: *Fourier duality on compactified Prym fibrations*,
[arXiv:2609.31604v1](https://arxiv.org/abs/2609.31604v1), mirrored read-only at
`../poly-assist/sources/arxiv/2609.31604v1/source/main.tex`, SHA256
`24b4cc69754b913bd8d21679d640fd46b58e2a5d15abcc725835b3ea38c49df8`.
The theorem of square, kernel descent, inertia eigenvalue and Fourier inverse
identities are source-authorized premises, not reproved here. This is a direct
receiver-local corollary, not a first-in-literature claim or a source erratum.

## 1. Stack torsion, not merely topological triviality

Let S=M^vee, M^circ be the line-bundle Prym group, and P the actual descended
Poincaré sheaf. Source lines1958–1966 assert an isomorphism on the STACK

    (1×mu)^*P ≅ p12^*P tensor p13^*(P|_(S×_B M^circ)).

On S×_B M^circ it is a line bundle. In particular pulling back along two
sections u,v of M^circ gives line bundles L_u with

    L_(u+v) ≅ L_u tensor L_v.                         (1)

These restrictions take place in the open where all sheaves are invertible;
no unjustified exact pullback of a singular coherent sheaf is used. In our
receiver beta∈Gamma=J(C)[2] gives the global section c^*beta of M^circ. It is
norm-zero since Nm(c^*beta)=beta²=O, and has order dividing two as a section.

Setting u=v=0 in(1) gives L_0≅L_0². Tensoring with its inverse gives an
actual stack line-bundle isomorphism L_0≅O. Setting u=v=beta gives

    L_beta² ≅ L_0 ≅ O.                               (2)

This bypasses any need to guess a trivialization from cohomology. The exact
source square has no additional base factor. Thus no unnoticed base twist
or stack linearization character may be inserted into(1). Its source proof
uses unique honest descent, not an identity solely on a coarse quotient.
We prove existence of these isomorphisms, not a new global rigidification or
all higher coherence of arbitrary choices.

On every inertia sector S_gamma, restriction preserves(2); hence
2 c1(L_beta|S_gamma)=0 and c1=0 in rational Chow. All positive-degree Chern
character components vanish. The twisted Chern character must still retain
the inertia action: source lines1982 and2017–2023 identify its scalar as the
Weil character kappa_gamma(beta). Therefore

    tch_gamma(L_beta) = kappa_gamma(beta),
    tch_gamma(L_beta^dual) = kappa_gamma(beta)^(-1)     (3)

in actual rational Chow, not just after cycle-class realization. Stack
torsion does NOT mean the inertia scalar is forgotten: on BC2 the sign line
has square trivial and ordinary rational Chern character1, but twisted
character−1 on the nontrivial sector. This is the key hostile projection.

## 2. Exact equivariance of the Fourier correspondences

Use307's explicit rational G_gamma and G_gamma^inverse, with their unchanged
singular tau, virtual Todd and refined-Gysin guards. Source2006–2015 gives
their translation formulas already in Chow, before it passes to realization.
These source formulas use complex Chow coefficients. They hold for307's
specified rational preimages by injectivity CH_Q→CH_Q tensor C, not by
descent of arbitrary complex correspondences.
Substituting(3) removes every positive-degree correction term:

    (1×sigma_beta)^*G_(gamma,i)
        = kappa_gamma(beta) G_(gamma,i),
    (sigma_beta×1)^*Ginv_(gamma,j)
        = kappa_gamma(beta)^(-1) Ginv_(gamma,j).        (4)

Todd factors are the exact source ones; no smooth replacement of singular
tau is made. Rationality is inherited from307, not inferred from numerical
matrix eigenvalues. All beta are involutions, so graph push/pull and inverse
conventions agree. Define T_beta=[Graph(sigma_beta)] in Corr_B^0(M,M)_Q with
the usual source-to-target composition convention. Equation(4) then says
by the source's graph-composition lemma1690–1694

    T_beta G_(gamma,i)=kappa_gamma(beta) G_(gamma,i),
    Ginv_(gamma,j) T_beta=kappa_gamma(beta) Ginv_(gamma,j).

This fixes variance explicitly; outside exponent two one must reinstate the
inverse character and transpose conventions rather than copying the formula.

## 3. Character orthogonality identifies the actual Chow projector

Put E_gamma=sum_i G_(gamma,i) Ginv_(gamma,4-i). The degree-zero part of the
source Fourier inverse identity1367–1370 gives

    sum_gamma E_gamma = [Delta_M].                    (5)

For a sign character lambda define e_lambda=1/16 sum_beta
lambda(beta)^(-1) T_beta. Equations(4) and character orthogonality give

    e_lambda E_gamma = E_gamma e_lambda
       = delta_(lambda,kappa_gamma) E_gamma.           (6)

Multiplying(5) by e_lambda and using the nondegenerate Weil pairing proves

    E_gamma = e_(kappa_gamma) in Corr_B^0(M,M)_Q.       (7)

If a sector is empty the same equation simply makes its graph average zero.
No faithfulness of cohomological realization is invoked. Equation(7) uses
the actual kernel, exact stack torsion, Chow translation and diagonal identity.
For eta at a nodal point,307 already showed only i=1,2,3 contribute, so its
E=A1+A2+A3 is exactly this ordinary graph-average projector.

## 4. Consequences and non-claims

The three307 repaired projectors D1,D2,D3 now give an orthogonal rational
relative Chow splitting of the NAMED graph-character summand e_kappa h(M),
with point-supported realized degrees2,3,4 and ranks1,2,1. They satisfy
e_kappa D_j=D_j e_kappa=D_j and T_beta D_j=D_j T_beta=kappa(beta)D_j.
Thus the splitting is compatible with the native finite group action at
Chow level, not merely at the Betti observer. It is not canonical,
self-dual or multiplicative merely because these identities hold.

The previous debt E_eta=e_kappa is discharged on this receiver. The octic
does not acquire a map to it: an actual correspondence with the specified
smooth projective target and the correct class-map image is still missing.
All broad Hodge/Kähler benchmark obligations remain open. No integral Chow
descent, base-field descent, or arbitrary torsion-free character statement
is asserted. The elementary BC2 hostile,307's nonfaithful-projector hostile,
and the distinction between line-bundle isomorphism and chosen coherent
trivialization remain available to future search.
