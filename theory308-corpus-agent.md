# Theory308 — exact-source and graph-projector adversarial audit

Advisory packet, not an atlas promotion. Baseline
`bb98b7ce939f06e44336e30786961497075bd31a`; `automatic_promotions=0`.
The blind gate opened only after `theory308-blind-agent.md/json` were frozen.
Their SHA256s remain respectively
`8176161cd58f71d78cb402389080ae5f770583bfe03bdb474524c4cc2d02c305`
and `575a8f318f9850ab7b5b408f004724e2162d54253a3219b82c4676aa3e8d440c`.
The literature mirror was read-only throughout.

## 1. Primary source and exact authority

Source: *Fourier duality on compactified Prym fibrations*,
`2609.31604v1`, mirrored `source/main.tex`, SHA256
`24b4cc69754b913bd8d21679d640fd46b58e2a5d15abcc725835b3ea38c49df8`.
The following are source-scoped premises, not independently reproved deep
geometry: normalized compactified Poincaré kernel and unique descent
(1254–1262, 1930–1949); stack theorem of the square (1958–1968); inertia
eigenvalue (1526–1544, 1982, 2021–2023); stack tau module compatibility
(535–541); Chow translation formulas (2006–2015); Fourier inversion
(1367–1370); graph composition (1690–1694).

Our receiver is the existing good double-cover family over A1 of Theory306,
with Gamma=J(C)[2] and rational correspondence preimages supplied by Theory307.
The source defines relative correspondences over C at 1041–1045. Any rational
conclusion below uses those explicit rational preimages and faithful scalar
extension, not the inference that every complex cycle is rational.

## 2. Stack torsion audit: the apparent base-twist debt closes

Let S=M^vee and M^circ=Prym(X/B), including every component of the line-bundle
Prym, not merely its connected identity component. The source square is an
actual coherent-sheaf isomorphism on S×_B M×_B M^circ:

    (1×mu)^*P ≅ p12^*P tensor p13^*(P|_(S×_B M^circ)).

For any sections u,v of M^circ put L_u=P|_(S×_B{u}). The line-bundle assertion
is explicit at 1982 and follows from the Poincaré line-bundle locus at 1254.
Restriction of the square gives an isomorphism of line bundles ON THE STACK

    L_(u+v) ≅ L_u tensor L_v.                           (A)

The restrictions are in the invertible locus. Ordinary pullback preserves an
isomorphism and commutes with tensor; no claim of exact pullback for arbitrary
singular coherent sheaves is needed. Source1120–1122 identifies beta's action
with tensoring by c^*beta. For beta in J(C)[2], its pullback is a global
line-bundle section of M^circ: the norm is beta^2=O, and twice the section is
zero in the relative Picard group. This does not require choosing a coherent
system of trivializations of beta^2.

Now set u=v=0 in (A). Since L_0 is invertible, L_0≅L_0^2 implies L_0≅O by
tensoring with its inverse. Set u=v=c^*beta. Then

    L_beta^2 ≅ L_0 ≅ O                                (B)

as a stack line bundle, including its descent/linearization. This argument
does not merely observe that the underlying line is topologically trivial,
and does not require Pic(A1)=0. It even removes a need to select a new
normalized trivialization: existence of (B) is enough for the Chow statement.
The source's unique-descent proof ensures (A) is not a coarse-space identity.

Hostile twist: replacing P by P tensor pr_S^*N for an arbitrary stack/base
line N would force at u=v=0 that N≅N^2. Therefore a nontrivial N does not
preserve the exact source square. One cannot import such a twist while still
claiming (A). Coherent choices of the isomorphisms, or a general new
biextension rigidification theorem, are not asserted.

## 3. Chow-level eigenrelations, with inertia and variance retained

Pulling (B) to any inertia sector S_gamma gives 2c1(L_beta|S_gamma)=0. Thus
c1 vanishes in rational operational Chow, and all positive-degree components
of its ordinary Chern character vanish. The twisted character is not
necessarily 1: the inertia action is the source's scalar
kappa_gamma(beta)=<gamma,beta>, so

    tch_gamma(L_beta) = kappa_gamma(beta),
    tch_gamma(L_beta^dual) = kappa_gamma(beta)^(-1).     (C)

The BC2 sign line is the hostile control: it has square O and ordinary
rational Chern character 1 but twisted character -1 on the nontrivial sector.
Torsion does not erase stack characters.

The source already writes the translation formulas in CHOW at 2008–2015,
including the higher-degree mixing terms. Substitution of (C) removes these
terms rather than discarding them by realization. It gives, degree by degree,

    (1×sigma_beta)^* G_(gamma,i) = kappa_gamma(beta) G_(gamma,i),
    (sigma_beta×1)^* Ginv_(gamma,j)
        = kappa_gamma(beta)^(-1) Ginv_(gamma,j).        (D)

The virtual Todd factors and singular tau/refined-Gysin setup are unchanged.
Translation is over B and preserves the virtual tangent data by isomorphism.
If using the source's complex formulation of tau, (D) descends for the
Theory307 rational cycles because CH_Q injects into CH_Q tensor_Q C.

Graph check: write T_beta=[Gamma_(sigma_beta)] in the source-to-target
correspondence convention. By 1692/1694, target pullback of G is
T_beta^T composed with G; source pullback of Ginv is Ginv composed with
T_beta. As sigma_beta is an involution, T_beta^T=T_beta. As kappa is a sign
character, kappa^-1=kappa. Therefore

    T_beta G_(gamma,i) = kappa_gamma(beta) G_(gamma,i),
    Ginv_(gamma,j) T_beta = kappa_gamma(beta) Ginv_(gamma,j).  (E)

The double-cover/exponent-two guard is doing real work. These printed
formulas must not be copied to non-involutive actions without restoring
inverse/transpose conventions and coefficient-field guards.

## 4. Diagonal completeness identifies E_gamma exactly

For h=2 set E_gamma=sum_i G_(gamma,i)Ginv_(gamma,4-i). Because composition
adds correspondence degrees, the degree-zero part of source1369 gives

    sum_gamma E_gamma = Delta_M.                      (F)

For any character lambda put

    e_lambda = (1/16) sum_beta lambda(beta)^(-1) T_beta.

Equations (E) and sign-character orthogonality imply

    e_lambda E_gamma = E_gamma e_lambda
                    = delta_(lambda,kappa_gamma) E_gamma.

Multiply (F) by e_lambda and use the nondegenerate Weil pairing from
1145–1150. The result is E_gamma=e_(kappa_gamma) in actual rational relative
Chow. One-sided eigenrelations and (F) would already suffice; no hidden
faithfulness, nilpotence, or independent idempotent classification is needed.
Empty sectors simply imply the matching graph average is zero.

For the named nodal eta-sector, the predecessor's dimension argument removes
the endpoint terms, so E_eta=A1+A2+A3. The repaired D1,D2,D3 lie in this
E_eta-corner and inherit both-sided native character equivariance. Their
realized ranks/degrees remain the predecessor's point-support result, not a
new all-base shift. No claim of canonical, self-dual, multiplicative or
integral graded splitting follows.

## 5. Audit of the main draft

Read all `theory308-prym.md` at SHA256
`f67bbaeabac843bfb70a729f4633462886446ca7254503139685f1058f80b370`.
No blocking mathematical issue was found. Suggested precision only: cite
graph composition 1690–1694 directly and explicitly state the rational
coefficient passage when invoking the source's CH_C formulas. The proof's
central improvement is a derived source corollary on a named receiver, not
a new claim that the source was wrong or a first-in-literature assertion.

## 6. Bounded orthogonal/historical reopening

Sixfold: read the actual cycle and intersection proof `theory306-family.md`,
SHA256 `df5fdfd0c6e421745e33e004bee0f154e6eb8cdbbb53d8d9453633350614dd0c`.
It constructs eight integral codimension-three cycles on a smooth Fermat
octic sixfold, proves their excess intersections and an eight-rank generated
block, and explicitly leaves ambient saturation and other-family pairing
open. This is a genuine different native cycle receiver. Nothing in the
Prym square or graph-character calculation constructs a correspondence from
that sixfold to the compactified Prym family. A bridge needs the actual
cycle on the product, degree/variance, and a verified class-map image. No
typed bridge or new mixed intersection was supplied in this bounded check.

EML: read `2603.21852v2/source/EML.tex`, SHA256
`691dc89693b691494f462e05e20eabeb33d99ec23c8e511d274516cc280bb060`,
at 146–205 and 311–349 (with a bounded keyword survey). The scope is the
specified scientific-calculator primitive list, not arbitrary algebraic
adjunctions or universal elementary-function theorem inference. The source
explicitly distinguishes heuristic numerical expression search from later
verification. It also identifies a logarithmic branch issue: the expression
e-log(e^e/z) has the opposite sign from principal log(z) at negative real z
under the usual principal-argument convention. At z=-1 it yields -i*pi
rather than i*pi. This exact branch check is useful as an analytic guard,
but no expression-tree similarity builds a Chow cycle, geometric arrow, or
sixfold/Prym correspondence. The compiler and supplementary completeness
proof were not ingested or independently verified in this cheap reopening.

## 7. Authority and remaining debt

Recommended to the main integrator: accept the written receiver-local
derivation of stack 2-torsion, exact Chow eigenrelations and E_gamma=e_kappa,
with all named source premises and the prior rational-coefficient audit.
The reviewer does not promote it. No Lean proof, broad Hodge discharge,
integral Chow descent, base-field descent, or sixfold/EML native bridge is
claimed. The exact-source, atlas-adapter, proof-adversary and bounded
orthogonal-reopening roles ran; full additional corpus ingestion was not
needed for the scoped question.
