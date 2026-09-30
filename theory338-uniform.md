# Theory338 — abstract splitting of the actual ordinary comparison

Baseline is the committed Theory337 closure3355aa3a12d488787c5e0efb7a75437ddb0d9ece.
Prospective questions were frozen before this constructor. Keep the actual
ordinary modules and support topologies from Theory333/337, with compact T,
k=F_ell, A=k[[x]], K=k((x)), and D=direct-sum_j K/A. No topological quotient
or solid category is substituted. `automatic_promotions=0`.

## 1. Support-preserving divisibility, not an A-linear division operator

Every principal part has a unique finite negative Laurent representative.
Define R_x by replacing each exponent e<0 by e-1, independently in every
inner and outer copy. Then x R_x d=d. R_x is k-linear and preserves all
inner/outer supports, including zero values. It is continuous on globally
discrete D and on the declared coordinate-discrete product subspace D_w;
the same holds for W_u/W_w. Composition with a continuous section therefore
preserves Xu, Xw, Wu, Ww, and Y=Ww intersect Xu^N. Coordinatewise application
on products supplies a preimage under x of every element of each module.

Crucially R_x is not A-linear: for d=x^-1, R_x(xd)=0 but xR_x(d)=d.
It does descend k-linearly to Hu/Hw: it preserves the uniform/weak support
denominators and commutes with the diagonal. This proves actual x-preimages
in the ordinary quotients. It is not an A-linear division section; the
finite companion's A-linearity obstruction already excludes that inference.
For the quotients themselves when T is nonempty, take alternating constant outer rows0,d with
d=x^-1. Their evaluation at a parameter point is not eventually constant,
so the same difference survives the finite-support-plus-diagonal quotient.
For empty T all section modules vanish; division and splitting are trivial,
and no nonlinearity witness is asserted in their zero quotients.

Every nonzero a in A is x^n u with u a unit. Its inverse u^-1 acts on each
copy and preserves supports and section continuity. Thus every listed module,
its quotients Hu,Hw,Y/Wu,Xw/Xu, and any image of a divisible module are
divisible by every nonzero a. Quotient and image assertions follow by lifting
one element and dividing the lift; no exactness of a chosen R_x is required.

## 2. Why divisibility implies injectivity here

For completeness, prove the principal-ideal Baer argument rather than infer
it from a finite Laurent test. Every ideal of the DVR A is0 or(a). An A-linear
map f:(a)->M is determined by f(a). If M is divisible, choose m with
am=f(a); g:A->M, g(r)=rm extends f.

To pass from ideals to arbitrary submodules, let N subset P and f:N->M.
Order extensions by inclusion of their domains. Unions of chains are
consistent extensions, so choose a maximal extension (N',f') by Zorn. If
p notin N', let I={r:rp in N'}, an ideal, and h(r)=f'(rp). Extend h to A,
with h(r)=rm. Then f''(n+rp)=f'(n)+rm is well-defined: differences have
r in I and are corrected by h. This strictly extends the domain, a
contradiction. Therefore M is injective. This uses ordinary algebraic choice;
it gives no effective algorithm, continuity or solid realization.

## 3. Native comparison normal form

The existing compact kernel proof identifies
kerF=(Y/Wu) direct-sum (Xw/Xu), for F:Hu->Hw. Both summands are divisible,
so their finite sum is divisible/injective. ImF is a quotient of Hu, hence
divisible/injective as well. Therefore both exact sequences split:

0->kerF->Hu->ImF->0,
0->ImF->Hw->cokerF->0.

There is also a direct kernel route, retained as a useful alternate proof.
The support-preserving k-linear R_x commutes with F because the latter is
induced by the same coordinatewise inclusion. Thus if F(v)=0, then
F(R_x v)=R_x F(v)=0 and xR_x v=v. Units preserve kerF. This independently
proves its divisibility, without identifying its two compact kernel summands.
It does not make R_x module-linear or supply a module-linear comparison section.

Explicit logical construction: injectivity extends the identity on the kernel
to a retraction r:Hu->kerF. The complementary submodule ker r maps
isomorphically under F to ImF; its inverse supplies a chosen algebraic section.
Likewise extend Id_ImF to a retraction Hw->ImF. Its complementary kernel maps
isomorphically to cokerF. These are existence constructions, not selected
native outputs of the executable finite companion.

With these choices, F is the matrix map
(k,i) in kerF direct-sum ImF |-> (i,0) in ImF direct-sum cokerF.
For the actual omega+1 parameter, the already proved onto theorem gives
cokerF=0 and Hu is abstractly kerF direct-sum Hw. This reopens a previously
withheld assertion without contradicting it: surjectivity alone did not
prove a split; newly established kernel injectivity does.

For a general compact parameter the split-image statement remains valid,
but onto need not hold. The independent product obstruction from Theory334
persists. A nonzero coker cannot be removed by a change of splitting.

## 4. The comparison complex, not an unbounded derived claim

The ordinary two-term cochain complex Hu --F--> Hw, in degrees0,1, now
decomposes into kerF in degree0, cokerF in degree1, and the contractible
pair ImF --Id--> ImF. On the latter pair the degree-minus-one homotopy is
Id from degree1 to0. Hence dh+hd=Id on the image pair and0 on the homology
summands. The chosen projections and inclusions give a homotopy equivalence
to its cohomology with zero differential.

This is the actual bounded comparison complex. It does not split the
unbounded original tower, commute Rlim with products, or produce a condensed
base-change adapter. Injective modules can appear in a split-monic tower with
ordinary lim0 and nonzero R1lim, as the preceding source hostile control shows.

## 5. Finite companion and authority

The strict literal executor computes finite principal-part x^n preimages,
checks x^nR_n=Id, preserves copy addresses and records an exact A-linearity
counterexample for R_x. It separately reports the written abstract split
and bounded-complex normal form with its named choice/category guards; it
does not manufacture a chosen infinite A-linear section. Changing to a solid,
canonical, effective or continuous output is rejected, not tolerated as a
near match. General injectivity is the proof in sections1–3, not inferred
from sampled divisibility.

Strongest successor: investigate whether useful actual subreceivers admit
chosen sections compatible with maps, and retain the obstruction to natural
splitting under shear symmetries. Ordinary abstract existence has advanced;
functorial or geometric realization remains the missing producer.
