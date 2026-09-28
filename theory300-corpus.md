# Theory300 exact-source and orthogonal-surprise packet

Advisory, after the blind packet was frozen. Baseline
`92b9639a989c7bb8b37701ece169ad56fb0c5ca2`;
`automatic_promotions=0`. All mirrored material was read-only. File and archive
hashes, exact source locations, and explicit authority distinctions are in
`theory300-corpus.json`.

## Outcome and novelty boundary

The proposed conclusion concerns the **specific smooth complex Fermat octic
fourfold**, not a general variety or an arbitrary deformation. Rational Hodge
algebraicity for this variety is not a new open-conjecture solution. The pinned
Martelotte–Miranda–Movasati–Villaflor manuscript, *Lengths of Hodge characters in
Fermat varieties*, explicitly attributes all degrees at most 20 to Shioda and
prime-power degrees to Aoki (`sections/s01.tex`, lines 1–7). Its fourfold
statement attributed to Kang is not needed for degree 8.

The possible campaign advance is an independently checked constructive atlas
reconstruction: cover the exact rational Hodge-character set by actual
inherited zero-pair and complete-intersection cycle receivers, transport their
graphs with signed-model automorphisms, and justify rational span without
confusing projector ranks with rational Hodge dimensions. Neither historical
attribution nor the finite census itself proves those native receiver inputs.

I did not locate the original Shioda/Aoki papers in the bounded mirror search.
The official J-STAGE publisher record confirms Aoki's 1987 article and DOI,
but two direct PDF opens failed. This web fallback did not supply original
theorem text and is **bibliographic verification only**. The historical
degree-eight non-novelty conclusion here is attributed to the pinned modern
primary manuscript, not falsely represented as a fresh reading of Shioda.
[Publisher record](https://www.jstage.jst.go.jp/article/jmath1948/39/3/39_3_385/_article/-char/ja).

## Fermat source passages and a necessary correction

The manuscript's source version is the unversioned mirror acquisition of
2026-09-25, identified by archive hash
`d1191c838d52b87c410284652d0e2fc390d47090f85248b972c45cfc690c94d0`.
Do not label it `v1` without further version evidence.

- `s02.tex`, `thmweightedshioda1`, lines 262–281: nonzero primitive character
  eigenspaces have dimension one; Hodge type is determined by the residual
  coordinate sum.
- `s02.tex`, `propgalaction` and `thmweightedshioda2`, lines 449–515:
  coefficient Galois action carries the character alpha to t alpha, and the
  rational Hodge subspace after adjoining roots of unity consists exactly of
  those characters whose every unit conjugate has the required middle type.
  For degree 8, dimension 4, the required residual sum is 24 for
  `t in {1,3,5,7}`.
- `s03.tex`, `defialgchar` and `propHCchar`, lines 5–77: the appropriate input
  is an actual cycle with nonzero projection to a character, not merely an
  abstract character or a same-rank vector space. Diagonal automorphism
  translates of such cycles provide the span mechanism.
- `s03.tex`, `proppermalgchar`, lines 193–228: coordinate permutations preserve
  Hodge/algebraic character support through actual geometric isomorphisms.
  This is a support statement; it does not authenticate the campaign's
  signed-coordinate marking or residue normalization.

There is a genuine flaw in the manuscript's displayed trace-basis/dimension
argument: `s02.tex` lines 499–503 and `s03.tex` lines 59–66 use phi(d) trace
vectors per orbit, and the latter asserts that the number of characters is
the number of Galois orbits times phi(d). Galois action on nonzero character
tuples need not be free. At degree 8,

`alpha=(4,4,4,4,4,4)`

is a primitive Hodge character, fixed by every unit modulo 8. Its eigenspace
is one-dimensional, not four-dimensional. The four proposed trace vectors
cannot be a basis of that one-dimensional space. This invalidates the
displayed free-orbit argument, not the underlying rational character theorem.

Independent enumeration, using no submitted campaign module, gives:

| Item | Count |
|---|---:|
| Rational primitive Hodge characters | 5881 |
| Characters containing an opposite pair | 5701 |
| Pair-free characters | 180 |
| Distinct Galois orbits of size 1 / 2 / 4 | 1 / 70 / 1435 |
| Distinct Galois orbits | 1506 |

The pair-free multisets are precisely `(1,1,5,5,6,6)` and
`(2,2,3,3,7,7)`. Thus `1+2*70+4*1435=5881`, not `4*1506`.
These are finite arithmetic checks, not cycle-construction proofs. Full
middle rational Hodge dimension would add the algebraic hyperplane-square
line, giving 5882, **after** the native span proof is established.

### Receiver-local repair of the rational span argument

Let `G=(mu_8)^6/mu_8`, acting by algebraic automorphisms on the same smooth
complex Fermat fourfold, and let `O` be a set of **distinct** unit conjugates
of one occurring character. Then

`e_O = (1/|G|) sum_g (sum_{alpha in O} alpha(g)^(-1)) g*`

has rational coefficients: the inner sum is a Galois-invariant sum of roots
of unity. It is an algebraic correspondence with Q coefficients, expressed
as a rational sum of actual graphs. Character orthogonality makes it the
projector onto that rational orbit block. This handles short orbits without
any freeness assumption.

If `c` is the class of an actual rational linear combination of complex
algebraic cycles with a nonzero alpha component, then `e_O c` is again
algebraic and nonzero. Its Q[G]-span is the whole orbit block: after adjoining
zeta8, the character matrix separates the distinct one-dimensional
eigenspaces, and rank is unchanged by field extension. Equivalently, that
multiplicity-one rational orbit block is a simple Q[G]-module. Thus this
claim is about **every rational vector** in the block, not only dimension
counting or one complex eigenvector. This reconstruction is elementary
representation theory plus actual algebraic graphs; main adjudication remains
required.

### Non-negotiable native guards

1. The signed model `x0^8+x1^8-x2^8+x3^8+x4^8-x5^8=0` is not preserved by
   every bare coordinate permutation. With `D=diag(lambda_j)` satisfying
   `lambda_j^8=epsilon_j`, the actual automorphism is `D^-1 P_sigma D`.
   The pullback convention must be checked with the inverse permutation;
   nonzero residue scalars do not justify a silently relabelled Betti basis.
2. The algebraicity input must be an actual zero-pair exceptional-divisor
   correspondence and actual complete-intersection cycle classes with
   nonzero required components. Receiver rank alone is insufficient.
3. Q coefficients in the graph correspondence do not mean that every graph
   or cycle is defined over Q. Automorphisms over C (here cyclotomic fields
   suffice) induce Q-linear Betti maps and rational-coefficient Chow
   correspondences on the complex variety. Arithmetic descent is a separate
   assertion and is not needed for the rational Hodge conjecture over C.
4. Rational signed cycle span is not integral saturation, effective cycle
   generation, equality in Chow, or a computable inverse for externally
   supplied uncalibrated periods. Projector denominators and primitive
   hyperplane subtraction are allowed over Q, not silently over Z.
5. A finite union over all coordinate-pair receivers must be checked as a
   union, not summed as disjoint images. Exceptional permutation routes must
   use the whole required orbit support with actual graphs.

## Orthogonal historical reopening: cubical admissibility and integral regulators

The most useful orthogonal contact is **Li's corrected integral regulator
construction**, not a theorem that repairs the campaign's native product.
Sources read together:

- Kerr–Lewis–Müller-Stach, `math/0409116v1`, source `AJKLM.tex`, lines 918–943:
  cubical chains are generated by cycles meeting **all** algebraic subfaces
  properly, then quotiented by degeneracies. Equal boundaries do not imply
  this generator-level admissibility.
- The same old source, lines 994–1027 and 1096–1102, proposes a moving
  comparison, with a derived-category caveat. It must not be imported as an
  integral moving theorem: Kerr–Li `1809.04114v1`, lines 153–160, explicitly
  explains that the old integral moving claim was incorrect and that the
  established older comparison was only rational.
- Li, `1805.04646v2`, *Integral Regulators for Higher Chow Complexes*, lines
  204–224: even an already algebraically admissible curve can meet the common
  phase branch cuts improperly for every sufficiently small phase. Its
  explicit example over Q(i) has
  `F(z)=iz-1`, `G(z)=-(1+z)(1+3z)/((1+iz)(1-2z))`,
  `H(z)=(iz-1)/(3+z)`. At `z=tan(epsilon)` with
  `0<epsilon<arctan(1/2)`, all three values have argument `pi-epsilon`.
  The triple cut meets the real two-dimensional curve in a point, whereas
  properness requires emptiness. This is an explicit all-small-phase
  separator, not failure of one sampled move.
- Li, lines 92–105 and 225–244: separate phases require normalized chains
  because removing different facets otherwise produces incompatible phase
  lists. On normalized subcomplexes the hierarchy
  `epsilon_(i+1)<exp(-1/epsilon_i)` yields exhaustive good-position domains;
  the regulator maps have integral homotopies in degrees below the truncation
  bound. This is a precisely guarded changed receiver.
- Hu, `2609.30022v1`, lines 841–855 and 1120–1151: the stated native
  higher-Chow expression and order-two boundary use **external products on
  different variety factors**, with actual admissible cubical operands.
  The source explicitly does not infer nonvanishing from boundary
  cancellation or use unsupported internal intersections.

These sources distinguish three gates: algebraic face admissibility,
analytic branch-cut properness, and coherent chain-level product/comparison.
Li's phase hierarchy changes the second and third gates on normalized
chains; it does not remove an improper algebraic face intersection of a
fixed staircase graph. Likewise, a formal boundary correction giving
`partial W = partial Z` proves only that `W-Z` is closed where both chains
are admissible. It does not exhibit `W-Z=partial H`, and does not produce an
admissible product or an integral comparison.

The useful successor candidate is therefore conditional: first supply an
admissible normalized replacement plus an actual relative chain homotopy
preserving the required boundary data; then prove properness for every
branch-cut/subface combination in the normalized receiver and transport the
integral regulator. Alternatively factor the product onto genuinely distinct
variety factors as in Hu, but only with an explicit diagonal-pullback/moving
adapter if the desired receiver is internal. Neither source constructs that
adapter for the campaign's graph. The reported staircase collision remains a
receiver-local obstruction until such an adapter is supplied, not a proof
that all higher-Chow products are impossible.

## Authority and residual summary

The exact character theorem, known-result attribution, source proof defect,
corrected rational projector argument, and integral-moving warning are
separate evidence types. No paper is promoted wholesale. Native geometric
producer verification, signed permutation/Betti calibration, full rational
span, product admissibility and any integral comparison remain for main
receiver-local adjudication. All four standing global benchmark claims
remain outside this source packet's authority.
