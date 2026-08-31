# Theory 40 — Higher-jet homological sieves and quadratic depth transport

Status: promoted synthesis after Works 566–578. Date: 2026-08-31.

## 1. The higher-jet threshold

Theory 39 found a prime-switched pair that ordinary homology, every residue
field, and reduced support fail to distinguish, while first formal
neighborhoods do.  It also left a precise counterexample to first-jet
completeness.  The present campaign turns that reopening into a bounded
theory.

Put

\[
R=\mathbb Z[z,z^{-1}],\qquad q=z-1,
\qquad D_{p,n}=\mathbb F_p[q]/(q^{n+1}).
\tag{40.1}
\]

The governing architecture is

\[
\boxed{
\text{typed object}
\longrightarrow
\text{prime-labelled derived jet tower}
\longrightarrow
\text{constructor-relative visibility}
\longrightarrow
\text{external exact proof}.}
\tag{40.2}
\]

A difference under a functorially preserved observer is an obstruction.  A
finite agreement is not an equivalence theorem unless reflection has been
proved on a declared category.  The campaign therefore freezes evidence and
scope, not a universal ontology.

## 2. Exact derived jet kernel

For a prime (a) and (m\geq1), define

\[
B_{a,m}=R/(a,q^m).
\tag{40.3}
\]

Its complete Koszul resolution is

\[
0\longrightarrow R
\xrightarrow{(-q^m,a)^T}R^2
\xrightarrow{(a,q^m)}R
\longrightarrow B_{a,m}\longrightarrow0.
\tag{40.4}
\]

Literal base change of this complex to (D_{p,n}) is contractible when
(p\ne a).  When (p=a), let (t=\min(m,n+1)).  Exact finite-field linear
algebra gives

\[
\boxed{
\bigl(\dim H_0,\dim H_1,\dim H_2\bigr)=(t,2t,t).}
\tag{HJS-1}
\]

Thus ordinary tensor product is only (H_0); the two Tor degrees are retained
as different typed outputs.

The quotient (D_{p,n}\to D_{p,n-1}) induces directional ranks

\[
\boxed{
\left(
\min(m,n),
\min(m,n)+\min(m-1,n),
\min(m-1,n)
\right).}
\tag{HJS-2}
\]

The top Tor map can lose rank while the cokernel map is surjective.  A table
of dimensions is consequently not the same object as the derived inverse
system.

## 3. A candidate-free virtual grammar

The discovery grammar fixes prime colours (2,3), two positive blocks per
prime, total (q)-length six in each prime sector, and block lengths at most
five.  Only permutation of the two blocks within a fixed prime is quotiented.
Prime colours are not exchanged.

There are 25 ordered objects and nine quotient objects.  Every one has
underlying group

\[
(\mathbb Z/2)^6\oplus(\mathbb Z/3)^6
\tag{40.7}
\]

and the same (q=0) profile.  The census contains neither a target pair nor
a candidate score.  It is a finite virtual complex: nine symbolic records
stand for the complete declared family and retain all labelled jet and
transition data.

## 4. The unseeded delayed collision

After the census was sealed, all 36 unordered quotient pairs were tested.
Eligibility required equal underlying groups, equal prime-labelled towers
through first order, equal complete prime-forgetting towers including
transition ranks, and a later reciprocal separation at both primes.

Exactly one pair qualifies:

\[
\begin{aligned}
M&=B_{2,4}\oplus B_{2,2}\oplus B_{3,3}\oplus B_{3,3},\\
N&=B_{2,3}\oplus B_{2,3}\oplus B_{3,4}\oplus B_{3,2}.
\end{aligned}
\tag{40.8}
\]

At quotient power (q^3), equivalently jet order two, their (H_0) lengths
are

\[
\begin{array}{c|cc}
&p=2&p=3\\ \hline
M&5&6\\
N&6&5.
\end{array}
\tag{40.9}
\]

Every prime-aggregated profile remains equal because the two partitions have
merely exchanged prime placement.  The tournament nominated the pair; it did
not prove the theorem.

## 5. Exact delayed-pair theorem

As an (mathbb F_p[q])-module, (B_{p,m}) is one nilpotent Jordan block of
length (m).  For a partition (lambda), write

\[
V_{p,\lambda}=\bigoplus_iB_{p,\lambda_i},
\qquad
j_\lambda(k)=\dim_{\mathbb F_p}V_{p,\lambda}/q^kV_{p,\lambda}.
\tag{40.10}
\]

Then

\[
j_\lambda(k)=\sum_i\min(\lambda_i,k).
\tag{40.11}
\]

The characteristic (p)-primary subgroup is intrinsic, and an (R)-linear
isomorphism must commute with (q).  The reciprocal values in (40.9)
therefore prove

\[
\boxed{M\not\cong_RN.}
\tag{HJS-3}
\]

Both modules nevertheless have cardinality (46656), underlying group
(40.7), and reduced support

\[
V(6,q)=V(2,q)\cup V(3,q).
\tag{40.13}
\]

There are independent local witnesses.  A two-block sector of type ((a,b))
has

\[
\operatorname{Ann}=(p,q^{\max(a,b)}),
\qquad
\operatorname{Fitt}_1=(p,q^{\min(a,b)}).
\tag{40.14}
\]

Hence ((4,2)) and ((3,3)) differ at both their maximum and minimum local
depths.

## 6. Reconstruction and the exact reflection boundary

The first differences of (40.11) satisfy

\[
j_\lambda(k)-j_\lambda(k-1)
=\#\{i:\lambda_i\geq k\}.
\tag{40.15}
\]

The multiplicity of blocks of exact length (k) is therefore

\[
2j_\lambda(k)-j_\lambda(k-1)-j_\lambda(k+1).
\tag{40.16}
\]

This yields the campaign's positive reflection theorem:

\[
\boxed{
\text{the full prime-labelled jet profile classifies finite direct sums of }
R/(p,q^m).}
\tag{HJS-4}
\]

If every block length is at most (L), powers through (q^L) suffice.  All
271 integer partitions of totals at most twelve were reconstructed exactly.
Within this category the derived dimensions and transition ranks enrich the
meaning of the profile but add no classification power once the partition is
known.

The hypotheses matter.  The theorem does not classify arbitrary Laurent
modules, nonsplit extensions, or (p^a)-primary coefficient thickness.

## 7. Arbitrarily delayed failure

There is no uniform finite horizon when block lengths are unbounded.  For
every (d\geq1), put

\[
\lambda_d=(d+2,d),\qquad
\mu_d=(d+1,d+1).
\tag{40.17}
\]

Their profiles agree through (q^d) and first differ at (q^{d+1}).  If the
two partitions are assigned to distinct primes and then exchanged, the
resulting modules are nonisomorphic while every prime-aggregated derived
dimension and transition profile agrees at every order.

\[
\boxed{
\text{bounded jet reflection and unbounded delayed separation coexist.}}
\tag{HJS-5}
\]

The first fact licenses a scoped positive observer.  The second forbids
promoting any fixed finite truncation to a global equivalence test.

## 8. Whitehead \(\Gamma\) as a quadratic depth transform

Whitehead's universal quadratic functor obeys

\[
\Gamma(A\oplus B)
\cong\Gamma(A)\oplus\Gamma(B)\oplus(A\otimes B).
\tag{40.19}
\]

Because (M) and (N) have the same underlying abelian group, forgetting
deck action gives in both cases

\[
\Gamma(M)_{\mathrm{ab}}\cong\Gamma(N)_{\mathrm{ab}}
\cong
(\mathbb Z/4)^6\oplus(\mathbb Z/2)^{15}
\oplus(\mathbb Z/3)^{21}.
\tag{40.20}
\]

The induced deck action restores a distinction.  At the odd-primary layer,
the symmetric-square quotient profiles for ((4,2)) and ((3,3)) are

\[
\begin{aligned}
(4,2):&\quad5,10,15,17,19,20,21,\\
(3,3):&\quad7,14,21,21,21,21,21.
\end{aligned}
\tag{40.21}
\]

They separate at (q^1), jet order zero.  At the full two-primary layer the
two (q^1) quotients both equal

\[
(\mathbb Z/4)^2\oplus(\mathbb Z/2)^5,
\tag{40.22}
\]

but the (q^2) quotients are

\[
\begin{array}{c|c}
(4,2)&(\mathbb Z/4)^3\oplus(\mathbb Z/2)^{10}\\
(3,3)&(\mathbb Z/4)^4\oplus(\mathbb Z/2)^9.
\end{array}
\tag{40.23}
\]

This is separation at jet order one.  Yet the complete mod-two
divided-square profiles agree:

\[
7,13,17,21,21.
\tag{40.24}
\]

If (delta_O(X,Y)) denotes the first order at which observer (O)
distinguishes a pair, with (\infty) for no separation in its complete
profile, the selected pair gives

\[
\boxed{
\delta_J(M,N)=2,
\quad
\delta_{J\Gamma_2}(M,N)=1,
\quad
\delta_{J\Gamma_3}(M,N)=0,
\quad
\delta_{J(\Gamma_2\bmod2)}(M,N)=\infty.}
\tag{HJS-6}
\]

Thus (Gamma) is not merely another invariant.  It transports visibility
depth, while reduction after (Gamma) can erase the transported distinction.
Low-jet equivalence is not a congruence under this quadratic constructor.

## 9. Amplification is characteristic-sensitive

The depth movement in (HJS-6) is exact for the displayed pair, not a monotone
law for all partitions.  For the smaller pair ((3,1),(2,2)), the complete
odd-primary symmetric-square profiles coincide in characteristic three but
separate at order one in characteristic five.  Modular binomial cancellation
can therefore suppress a quadratic distinction.

\[
\boxed{
\text{constructor depth transport depends on the object, functor, and
coefficient characteristic}.}
\tag{HJS-7}
\]

This replaces the tempting slogan “quadratic functors amplify jets” by a
testable, typed relation.

## 10. Consequences across the unified lineages

The higher-jet tower gives ten adjacent readings without identifying their
ontologies.

1. **Poly.**  A factor ((z-1)^m) becomes a cyclic attachment whose root
   multiplicity is reconstructed from all formal neighborhoods.
2. **Fold.**  For deck action (T), (j(k)) is both
   (dim\operatorname{coker}(T-I)^k) and
   (dim\ker(T-I)^k).  It is a generalized fixed-cycle filtration.
3. **ETP.**  Each truncation is a typed observer and failure to lift a coarse
   comparison is a higher obstruction.  Constructor stability is additional
   proof data.
4. **EML/action.**  Jets provide the finite local carrier used by derivative
   propagation, but nonlinear EML germs, domains, and branches are not
   reconstructed by the linear deck calculation.
5. **Systems.**  The Koszul complex records specialized solutions, first
   relations, and second obstructions for ((p,(T-I)^m)).
6. **Factorization.**  Reduced root locus, total length, annihilator depth,
   first-Fitting depth, and prime placement are distinct layers.
7. **Object-per-dimension.**  Topological cell degree and coefficient depth
   form independent axes; (Gamma) acts on the coefficient object without
   pretending that jet order is a new cell dimension.
8. **Work2 topology.**  Residual holonomy acquires a complete formal fixed
   filtration, while Whitehead's functor supplies a conditional quadratic
   homotopy layer.
9. **Whitehead products.**  Deck-equivariant (Gamma) can reveal a
   distinction earlier than its source, but it becomes (pi_3) only after a
   suitable cellular realization.
10. **Reflective discovery.**  A bounded positive reflection and a negative
    constructor-stability example can coexist in one proof complex.

The common structure is an operation arranged in a complex, viewed through a
labelled tower, and then transported by a constructor.  The adapters preserve
this pattern while retaining their loss contracts.

## 11. Orientation and proof-carrying stability

Fold reversal satisfies exactly

\[
z^{-1}-1=-z^{-1}(z-1).
\tag{40.27}
\]

Because the multiplier is a Laurent unit, it preserves every ideal
((p,q^m)) and hence every block partition and jet length.  This is the first
certified `stable_under` claim.

Reflective r3 additively requires every observer with `reflects=true` to name
a nonempty scope and an externally discharged obligation.  Every declared
constructor in `stable_under` requires the same.  The positive instance is
(HJS-4) on blocks of length at most five; orientation reversal is its single
proved stability constructor.  No stability under (Gamma) is asserted—in
fact (HJS-6) proves the relevant coarse relation unstable.

Four comparison cells, six obligations, and four trusted roots reify lower
collision, aggregate collision, exact separation, and quadratic instability.
The represented archive remains structurally checked but externally
certified.

## 12. Attacks and independent reconstruction

Seventy-four attacks in fifteen categories preserve all twelve promoted
parts.  They check truncation conventions, nonflat homology, tower direction,
quotient scope, unseeded selection, exact witnesses, reconstruction,
quadratic arithmetic, lineage losses, r3 obligations, and theorem nonclaims.

A standard-library clean room imports no campaign module, executes no builder,
uses no subprocess, and makes no network call.  From twelve sealed inputs it
independently reconstructs the nine-object census, all 36 pairs, the unique
winner, 271 partitions, eight delay depths, the odd and full two-primary
(Gamma) calculations, the mod-two collapse, the r3 boundary, all theorem
scopes, and all attacks.  All 37 reconstruction checks pass.

This is independent finite reconstruction, not a second mathematical
authority and not an environment-trust ritual.

## 13. Two constructive reopenings

First, the complete (mathbb F_2) (q)-profile does not distinguish

\[
R/(2,q)\qquad\text{from}\qquad R/(4,q).
\tag{40.28}
\]

A larger local classifier must retain both (p)-adic and (q)-adic depth.
The coefficient axis is naturally bifiltered.

Second, (HJS-7) shows that symmetric-power resonance must be analyzed by
characteristic rather than described by a universal amplification slogan.
These are mathematical reopenings, not failures of the bounded theorem.

## 14. Whitehead boundary

Whitehead's exact sequence conditionally gives

\[
H_4=H_3=0
\quad\Longrightarrow\quad
\pi_3\cong\Gamma(\pi_2)
\tag{40.29}
\]

in the relevant simply connected universal-cover setting.  The campaign
computes the deck-equivariant quadratic modules but constructs no CW complex
realizing (M) or (N) with these vanishing groups.  It therefore does not
claim an unconditional (pi_3) theorem, a Whitehead product realization, or
that (Gamma) is a homology theory.

## 15. Maturity verdict and frontier

The homological sieve now has a rigorous operating regime:

\[
\boxed{
\begin{array}{l}
\text{locally complete on a declared bounded block category},\\
\text{globally open under deeper formal refinement},\\
\text{and constructor-relative under nonlinear transport}.
\end{array}}
\tag{HJS-8}
\]

The highest-value successor is a bifiltered quadratic-realization campaign:

\[
\boxed{
(p\text{-adic depth},q\text{-adic depth})
\times
\Gamma/\text{Whitehead realization}
\times
\text{transition-sensitive nonsplit extensions}.}
\tag{40.31}
\]

It should first compute elementary (R/(p^a,q^m)) blocks and modular
symmetric-power resonances, then seek an actual cellular realization before
promoting any (pi_3) claim.  Nonlinear EML cotangent germs, a dedicated r3
proof opcode, and metric/persistent crossings remain orthogonal live lanes.
No unsuccessful route is frozen permanently.

> **Freeze evidence, not ontology.**
