# Theory340 — chosen splitting transport and a native loop obstruction

Parent closure e1264655d5101306ff0989996aa358b5b85b6a3a. Prospective
questions were frozen at69d4a6e45. Fresh blind JSON
04a566db635762c21750a38717a5a26fc872df721a9fedc608234f3297a60679 preceded
constructors. Everything below is ordinary A-module mathematics; no
continuous, solid, unbounded or canonical comparison is inferred.

## 1. Augmented extensions form a genuine transport receiver

Choose short exact sequences 0→K_i --i_i--> E_i --F_i--> B_i→0 and
A-linear sections s_i. An extension arrow f consists of maps
(β_f,A_f,α_f) satisfying A_f i_i=i_j β_f and F_j A_f=α_f F_i.
Its defect is the uniquely defined A-linear map

    i_j h_f=A_f s_i−s_j α_f,   h_f:B_i→K_j.

Existence follows by applying F_j, uniqueness by injectivity of i_j.
For composable f,g, insert and subtract A_g s_j α_f to obtain

    h_gf=β_g h_f+h_g α_f.                              (1)

This is transport with BOTH kernel and quotient actions, not an
unweighted scalar telescoping rule. After changing s_i to s_i+i_i u_i,

    h_f'=h_f+β_f u_i−u_j α_f.                          (2)

Substitution into(1) cancels precisely the middle u_j terms, giving
h_gf'=h_gf+β_gβ_f u_i−u_k α_gα_f. Hence changing chosen splitting data
and composing arrows commute. Identity arrows have zero defect; the
composite law is associative. No arrow here is claimed to preserve a
section unless its actual defect vanishes.

In the chosen decompositions E_i=K_i⊕B_i, A_f has block form
[[β_f,h_f],[0,α_f]]. Equations(1),(2) are actual block-map identities.
This realizes the augmented-splitting category proposed in339, rather
than merely attaching another grading label to an abstract existence claim.

## 2. Loop defects that no choice of section can remove

For a loop with α=β=Id, (2) leaves h unchanged. A nonzero such loop
prevents an invariant section in this specified arrow category, regardless
of the original choice. This is the ordinary shear obstruction339, now a
descent obstruction for chosen data. It does not exclude smaller geometric
categories that omit the obstructing arrow.

An exact coefficient-sensitive version occurs on D_B=x^{-B}A/A in one
inner copy, A=F_ell[[x]]. As proved339, End_A(D_B)=R_B=A/(x^B), not all
F_ell-linear matrices. A loop has scalar α,β,h in R_B and gauges u in R_B:

    h'=h+(β−α)u.

Put c=β−α and r=ord_x(c), with r=B when c=0. The image of
multiplication by c is the ideal(x^r), its kernel has F_ell-dimension r,
and a loop can be made section-preserving exactly when the first r
coefficients of h vanish. Its obstruction is h mod(x^r). If solvable,
the gauges form a torsor for ker(c), with ell^r elements. Proof: factor
c=x^r v with v a unit in the truncated power-series ring; multiplication
by v is an automorphism. The coefficients below r cannot change, while
successive triangular division determines the first B−r coefficients of
u, leaving r free. Thus this result is for every B and prime ell; the
bounded executable check is a companion, not that universal proof.

At B=2,ell=3,α=1,β=1+x, h=1 is not killable, whereas h=x is killable
by u=−1 and has three gauges. For α=β=1, h=1 is unchanged by every
gauge. Erasing α/β would conflate these two different obstruction types.

## 3. Realization inside the actual omega+1 section comparison

For the actual339 comparison F:Hu→Hw on T=N∪{∞}, choose an ordinary
section s. Retain its proved injections j_alt:D→Hw and j_esc:D→kerF,
and the Baer retraction p with p j_alt=Id. Set h_c=j_esc c p. In the
chosen decomposition Hu=kerF⊕Hw, the block map

    (k,v)↦(b k+h_c(v),a v)

is an actual ordinary extension arrow with kernel b and quotient a.
On j_esc D⊕s j_alt D it is exactly [[b,c],[0,a]]. Thus the finite D_B
receiver below computes named restrictions of actual comparison arrows;
it does not execute the unspecified s or p on all classes. Their existence
was a necessary input339, not replayed merely to acquire another receipt.
Products of such arrows and scalar gauges obey(1),(2) on the full
ordinary modules. A nonzero identity loop h_c is a genuine obstruction
when its restriction is nonzero. Zero on a single principal-part vector
does not imply that the infinite map vanishes.

There is also an actual NONidentity coefficient loop that no ordinary
choice can repair: take b=1+x, a=1 and c=1. For any ordinary gauge
u:Hw→kerF, its defect is h_1+xu. Choose a nonzero d in one D_1 copy
and v=j_alt(d), so xv=0. Module-linearity implies x u(v)=u(xv)=0,
while h_1(v)=j_esc(d)≠0. Hence this arrow preserves NO ordinary section,
even allowing gauges beyond the finite scalar family. The B2 h=1
control is a named finite shadow of this genuine infinite obstruction.
The proof uses the actual nonzero escape embedding, not a truncation test.

## 4. Executable and formal authority

The literal receiver uses 1≤B≤4, prime ell≤31 and coefficient arrays of
exact length B. It computes two actual block arrows, three gauges, their
transport square, and a selected loop obstruction in R_B. All bindings
are supplied native literals; no old atlas record is silently cast to a
Hom input. It rejects field-linear replacements, topology/choice erasure,
and unsupported category changes. The independent tests evaluate the
block maps on vectors and compare dense matrices commuting with the
actual nilpotent x action. Lean verifies the stable noncommutative algebra
of transport/gauge composition, identity-loop invariance and block law;
it does not formalize the infinite Baer realization.

The successor is global chosen-data descent over a graph or incidence
diagram: retain coefficient actions, cycle defects, gauge freedom and
overlap relations, and determine when one choice works on all arrows.
Neither local solvability nor vanishing of a scalar observer suffices.
