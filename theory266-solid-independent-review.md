# Theory266 solid lane — independent skeptical review

Baseline `7f8af1f48d5d5d54c1e6497b3935e9834229eb29`.
Reviewed the complete `theory266-solid.md`, native implementation and tests,
and the entire read-only pinned `general_solid.tex` source. Its SHA256 is
`ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`,
matching the construction packet. [The review receipt](theory266-solid-independent-review.json)
pins the exact reviewed files. This is advisory; `automatic_promotions=0`.

**Verdict:** no blocking mathematical gap found in the claimed scope.
The central infinite assertions have local all-index proofs; the finite
checker is correctly not represented as evaluating the solid category.
No corrections to the author's mathematics or code were made.

## Source authority and bounded-amplitude compactness

The exact source has four relevant imports: static finite-type base and the
fully faithful, colimit-preserving symmetric monoidal discrete embedding
(lines 15–26); solid products of the unit as compact generators and their
tensor formula (27–34); preservation of uniformly cohomologically
bounded-above products by tensoring with a **compact** coefficient
(117–125); exact products and filtered colimits (137–138). It explicitly
warns against arbitrary product preservation by the discrete embedding.

The chosen base satisfies the source hypothesis:
`B = Z[t,s]/((1+t)s-1)`. For a uniformly `[u,v]`-supported tower of finite
free complexes, each term of its degreewise solid product is one product
of copies of B, even when finite ranks are unbounded in the tower index.
It is therefore compact. There are finitely many degrees, so the resulting
complex is a finite exact construction of compact objects. Its Roos fiber
is compact as well. No step says the discrete embedding preserves the
infinite product. Uniform amplitude is essential to this *proof*; no
necessity theorem for arbitrary towers is inferred.

For `[B --t^n--> B]`, regularity of t identifies the finite complex with
the discrete quotient and the maps `(t,1)` agree with quotient reduction.
Consequently the manuscript's compactness of E is an object-level corollary,
not a mistaken assertion that `Z[[t]]` is compact as an ordinary B-module.

## Canonical reduction, idempotence, and tails

For fixed a, finite exact constructions commute with limits. The kernel of
`t^a:B/t^n -> B/t^n`, on the cofinal tail `n>=a`, is `B/t^a` with bond t;
the cokernel is the constant identity-bond quotient. The kernel shift has
`S^a=0` on the **entire** solid product, not only on finite windows. Therefore
`1+S+...+S^(a-1)` is a two-sided inverse to `1-S`, and the derived kernel
limit, including its possible lim¹ term, vanishes. The canonical unit map
then gives `E/t^a ≃ iota(B/t^a)`. This is not merely an abstract agreement
of cohomology groups.

Compactness of E now permits the source product theorem on the uniformly
degree-zero quotient family; tensor is exact, so it also commutes with the
Roos fiber. Hence `E⊗E ≃ lim_n E/t^n ≃ E`. The equivalence identifies the
canonical multiplication, not just some noncanonical object isomorphism.
It does not imply that tensoring with E computes derived t-completion of
every solid object.

The analogous completed growing degree-minus-one tower has bonds `t r_m`.
Writing E as a limit of its quotient system and commuting these two limits
is legitimate without a tensor/limit exchange. At each fixed precision a,
the shift's ath power is zero regardless of growing ranks. The same finite
inverse therefore kills this entire derived tail. Finite checker windows
are consistent pilots, not the basis of that all-index conclusion.

## Coherence, actual nonstationarity, and the limit object

I independently reconstructed the unsheared two-by-two block formulas.
The transferred single bond is `(t r_m,r_m)`, whereas the binary filler is
`r_m r_(m+1)` with coefficient one; its boundary components are exactly
`t^(m+2) r_m r_(m+1)` and `t^m r_m r_(m+1)`. These are actual nonzero
polynomials. Reducing below the respective degree hides the defect but
cannot make it an all-index identity. The stage shears have integral
inverse and do not create the nonstationarity: the minimal quotient itself
has rank m modulo t and annihilator `(t^m)`.

The key global comparison does not rely merely on separate levelwise
homotopies. Put `R_F=[[D,0],[1-F,-D]]`, `R_G=[[D,0],[1-G,-D]]`, and let
`b(T)` have lower-left block T and other blocks zero. Direct multiplication
gives

```
R_F (1-b(T)) = (1-b(T)) R_G
```

precisely because `F-G=DT+TD`. The inverse is `1+b(T)`, since the block
shape makes `b(T)^2=0`. Thus the Roos comparison is object-level and has
no convergence premise. The G-tower's contractible summands have compatible
contractions, leaving exactly the H-tower. The claims `K²=0` and vanishing
degree-minus-two higher filler are graded statements; the displayed
two-by-two matrix for K is not itself square-zero under ungraded squaring.
The manuscript's named binary/triple scope respects this distinction.

After augmentation to `(B/t^m)^m`, commuting products and limits gives one
copy of E per row, using the cofinal tail starting when the row appears.
Compact P and the right-bounded quotient family identify this actual object
with `P⊗E`. Completion with E retains the same integral matrices, and the
canonical quotient equivalences intertwine the bonds. This establishes the
completed F-tower's actual limit, not just its global sections.

## Denominators and non-conservativity

Gamma preserves limits by representability and filtered colimits by
compactness of B. Applied to the quotient towers, exact discrete quotient
identification and surjective bonds yield the claimed ordinary modules with
no hidden negative or lim¹ terms. Applied to the p-localization colimit,
Gamma gives one p-power denominator for the entire product.

For the intermediate object `P⊗E_p`, compact P permits quotient-limit
exchange. At each finite t-precision its Gamma has one denominator uniform
over all rows; lifting by zero coefficients preserves that denominator and
proves surjectivity of the precision bonds. The inverse limit therefore has
a bound uniform over rows at each fixed degree, but not necessarily one
bound for all degrees. The unrestricted target has neither bound. The two
all-index families `p^-j` and `p^-(a-1)` separate these inclusions exactly.

The resulting Gamma nonisomorphisms **obstruct** object equivalences:
every functor preserves equivalences, so no conservativity hypothesis is
needed for this direction. The manuscript never deduces an object
equivalence from Gamma alone. Similarly it explicitly distinguishes the
uniform t-adic filtration from the coarser diagonal finite-rank/precision
filtration. No discrete identification of E or R with their section modules
is used. The noncompactness proof for L applies the compact-coefficient
lemma contrapositively to a specific failed comparison, not as a universal
classification of noncompact objects.

## Independent finite validation and frozen native requests

All 11 author test suites pass. A separate integer-polynomial convolution
kernel, not using `PolyMatrix`, reconstructed the scalar block chain
equation, filler one, and both binary-defect degrees at
`m=1,2,7,13,37`. The `m=37` reconstruction is a finite scalar calculation
outside the native constructor's stage cap, not a new native certificate or
a replacement for the all-index proof.

[Ten independent requests](theory266-independent-native-freeze.json) were
frozen before their execution and before the new SearchEngine bindings.
The freeze SHA256 is
`0a5849c65508da6e06ca81c46558d2b22c55c9b4d27832f6f0daaa46c5934558`.
The reviewer knew the mathematics and code; this is not a blind whole-lineage
holdout. Results in the review receipt are:

| Request | Result |
| --- | --- |
| Solid four-stage window starting at 13 | Exact polynomial checks pass |
| Solid inverse at precision 33, 35 rows | Both finite inverse checks pass |
| p=5, c=2, row-growth r=1, s=0 | Outside global/per-degree bounds; explicit exponent-17 falsifier |
| Solid four-stage window starting at 14 | Typed stage-cap rejection |
| Boolean solid stage | Typed rejection |
| Raw AC row swap | Acquired and sibling-audited 43-atom empty-target certificate |
| Raw AC inverted helper | Acquired and sibling-audited 44-atom certificate |
| Raw nonunique tuple `(x²y³,x³y⁵)` | Determinant one, honest bounded acquisition stop |
| Boolean AC letter | Typed rejection |
| AC native quota one | Acquisition retained; incomplete compilation rejected |

One nonblocking interface warning: `PolyMatrix` is internal arithmetic, not
a complete hostile serialized-matrix schema validator; malformed non-dict
`data` can raise `AttributeError`. Bind the already typed closed stage and
denominator constructors, or add an explicit schema boundary before exposing
arbitrary matrices. The existing named native operations reject the frozen
malformed requests. Stage 13 is the final supported four-stage window;
stage 14's rejection is an implementation cap, not a mathematical obstruction.

No authoritative files, sibling sources, models or external services were
modified by this review. Final mathematical adjudication remains with the
main campaign.
