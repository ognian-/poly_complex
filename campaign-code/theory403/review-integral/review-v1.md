# Theory403 skeptical integral/history review

The reviewed receiver-local claims pass in the scopes stated below. Six record bundles require qualifications because the bounded review did not independently reproduce their large computations or because the frozen question contains an additional, still-pending construction clause. No primary evidence or authority file was changed. This review is advisory; `automatic_promotions = 0` and `formal_kernel_checked = false`.

The review independently reconstructed the actual Work2 matrix from its cubical chains, checked the exact saved certificates, and independently checked changed inputs and arithmetic identities. It read the pinned Hesselholt primary text and the listed source windows directly. It did not rerun historical top-level producers. Source digests and the reviewed proposal digest are recorded in `review-v1.json`; executable checks are `reconstruct_v1.py`, `supplemental_v1.py`, and `linear_guards_v1.py`, with corresponding JSON receipts.

## Witt: PASS, with a fully explicit stable-ideal argument

Let `S=F3[e]`, `R_N=S/(e^N)`, and use the ordinary p-typical Witt complex truncated at levels one and two. Hesselholt Definition 2.1 gives the relevant initial category. Theorem 4.6 gives the polynomial direct-sum decomposition; Proposition 5.2(iii) together with Theorem 5.6 identifies the truncated initial object with the corresponding levels of the usual Witt complex. Thus this is a valid finite-length argument, without assuming any extension to a derived or Nygaard construction.

At level two, write `a_j=[e]^(j-1)d[e]` and `b_j=dV(e^j)` for `3∤j`. The degree-one polynomial group is the direct sum of `Z/9 a_j` and `F3 b_j`. Give these weights `j` and `j/3`. The degree-zero basic terms have the corresponding weights; all weights are nonnegative. The source product formulas add weights, `d` preserves them, `F` multiplies them by three, and `V` divides them by three. Restriction preserves weight on integral basic terms and kills fractional basic terms at this length. These assertions are also directly visible in the source formulas (4.1)–(4.4). Coefficient forms over F3 vanish.

The important repair to a naive cutoff proof is to retain restriction explicitly. Let `P_s^{≥c}` be the subgroup of all basic summands at weights at least `c`, in all degrees, and set

```
J_1 = P_1^{≥N},
J_2 = P_2^{≥N/3} ∩ R^{-1}(J_1).
```

Both are graded ideals and differential ideals: weights are nonnegative and `R` is a differential graded ring map. Frobenius carries `J_2` into `J_1` by its weight change. Verschiebung carries `J_1` into the weight cutoff for `J_2`, and its restriction is zero at length two. Hence `(J_1,J_2)` is stable under all `d,F,V,R` operations. This proves the required bound on the genuinely generated ideal; it does not kill arbitrary integral-weight summands between `N/3` and `N`.

The degree-zero Witt kernels belong to these ideals. At level one the kernel is `(e^N)`. At level two, if both coordinates vanish modulo `(e^N)`, subtracting the Teichmüller representative of the first coordinate leaves `V(g)` with `g∈(e^N)`. A Teichmüller representative of a polynomial whose monomials all have exponent at least `N` has polynomial basic weights at least `N`: the Witt carry polynomials are homogeneous for the weighted coordinates. `V(g)` has weights at least `N/3`, and the restriction of every original kernel element lies in `(e^N)`.

Let `K` be the smallest stable differential graded ideal containing these degree-zero kernels. The quotient `WΩ(S)/K` is a Witt complex over `R_N`. Every Witt complex over `R_N`, viewed over `S`, kills those kernels, hence kills `K`. Its universal property identifies the quotient with `WΩ(R_N)` in the truncated category. Since `K⊂J`, no relation in the quotient can meet a polynomial summand of level-two weight below `N/3`. This proves injection jointly, not only injection of individual elements.

For `N=10`, all three `a_1,a_2,a_3` lie below `10/3`; therefore their `3a_j` are independent elements of order three. The projection identity gives `V(e^(3j-1)de)=3a_j`. Applying `F` to a relation among the nine literal lifts forces its coefficients to be divisible by three, since `Ω¹(R_10)` has basis `e^i de`, `0≤i≤8`. The three independent multiples then force divisibility by nine in the three exceptional positions. This establishes the asserted group `(Z/9)^3⊕(Z/3)^6` for the subgroup of the nine fixed lifts.

There is a useful independent alternate route. The nine literal Theory401 lifts themselves have weights `1/3,2/3,1,4/3,5/3,2,7/3,8/3,3`, all below `10/3`. The I–IV product formula rewrites the six forms `[e]^r dV(e^j)` with `j=1,2` as nonzero F3-unit multiples of `b_(3r+j)`. The remaining three are `a_1,a_2,a_3`. The protected polynomial direct sum therefore injects outright and has the claimed elementary divisors. Neither path assumes that V is injective on a singular ring.

The changed hostile is independently reconstructed from the projection formula:

```
V(e^7)dV(e^2) = V(e^7 FdV(e^2))
               = 2V(e^8 de)
               = 6a_3.
```

In `R_7`, the left side vanishes, so `6a_3=0`, hence `3a_3=0` because multiplication by two is invertible on a group of exponent nine. Its weight is now above `7/3`, so there is no contradiction with the protection theorem. The finite 27-case enumeration is an arithmetic check in the polynomial summands, not itself a faithful singular de Rham–Witt model. The theorem concerns the specified subgroup, not a presentation of all `W_2Ω¹(R_10)`.

## Work2 and cable: PASS on the saved closed interval

The independent checker rebuilt the 85×324 matrix from the actual cubical boundaries and coordinate cycles and confirmed that it is the transpose of the cable mark matrix. It checked all 324 coordinate identities and all 85 affine period constraints. At both endpoints, exact dual multipliers satisfy stationarity on every free coordinate, the correctly signed active multipliers, and every box bound. Affine interpolation proves these conditions throughout the interval.

The integer boxes reconstructed from the 85 period bounds contain exactly the same 81 balanced sectors as the supplied cover. Every saved radius dual has weighted norm at most one and nonnegative gap on the whole interval. For all 80 competing sectors, the review verified the inherited 2800-point KKT input and independently regenerated the affine supporting energy bound. Subtracting the new quadratic energy gives a concave polynomial positive at both endpoints. Thus the same sector is the unique global secondary minimizer on the claimed closed interval, approximately `[5871.512197100566,7151.435713368499]`. No positive gap outside a nonexistent 82nd sector is invented; the null outside-gap field is correct. This review does not independently reproduce the LP assertion that the entire KKT branch interval is maximal to the left.

For the cable, `H=diag(w_j^-2)` really is the same energy metric. The reviewer checked the projected current against the entire kernel of the 84-mark map, not merely against the one saved detail vector. This establishes constrained energy minimality, all marks, and the orthogonal decomposition. The hidden energy quadratic has strictly positive minimum over the whole closed interval, strengthening the producer's midpoint-only executable check. The closed-operator identity `(λ+dd*)^-1=λ^-1(I-d(λ+d*d)^-1d*)` justifies the written cable resolvent with the actual vertex source; replacing the cable DtN matrix by static graph L is not supported.

## Other high-claim adjudications

The Q8 check reconstructs the actual relation module `Z/5⊕Z/5⊕Z/15`, the quotient action modulo that module, all 512 twisted cocycle identities, and all 64 integral Hermite coboundary certificates. Summing `c(g,h)+c(gh,k)=g·c(h,k)+c(g,hk)` over k yields `8c(g,h)=S(g)+g·S(h)-S(gh)`. Since eight has inverse two modulo fifteen, `b=2S` is correct. This is the abelian factor-set class in `H²(Q8,H1N)`. It does not compute the requested higher coefficient-one transgression. The source localization theorem's odd-abelianization condition and its statements up to powers of two do not erase the missing two-primary information.

The characteristic-three Smith and filtration claims pass as basis-independent consequences of the inherited actual degree-27 isogeny killed by three. Its crystalline cokernel has length three and is killed by three, hence Smith invariants `1,1,1,3,3,3`. Both actual Hodge restriction ranks were rechecked as one. Polarization/Serre duality identifies the quotient-Hodge rank with the opposite Hodge rank; therefore image dimension three and quotient image dimension one give intersection dimension two, versus Hodge-image dimension one. The displayed abstract normal form is not an embedded crystalline matrix. F/V and nearby/characteristic-zero transports remain pending.

The signed Fermat octic containment was independently reduced over `Q[a,i]/(a^4+2,i^2+1)`. The smooth octic contains the two complete-intersection schemes. The divisor factorization on the two-quadrics threefold gives `[W+]+[W−]=4h²` with scheme multiplicities. The normal bundle sequence gives `c2=20h²`, degree sixteen and self-intersection 320. The complete ordered Gram on `(h²,W+,W−)` is

```
[  8,   16,   16]
[ 16,  320, -256]
[ 16, -256,  320].
```

Its rank is two and its relation is `(-4,1,1)`. In coordinates `(h²,p)`, where `p=W+−2h²`, the Gram is `diag(8,288)` and `W±=(2,±1)`. Thus signed rational alternatives are mathematically justified in this fixed span. The reviewed integral packet only checks fixed examples; a geometry-facing callable constructor and the requested wrong-K-class hostile are additional clauses of frozen discussion79. The root has proposed a separate constructor; its future receipt must be reviewed separately. Composition with saturation, exceptional corrections, descent and image multiplicities remains pending even after that constructor.

All 175 new sphere addresses were reconstructed from the actual puncture set difference. Their centers have strictly positive barycentric coordinates, their determinant orientation is positive, the entire simplex lies in one fundamental chart, and its boundary misses every puncture. All 224000 segment/puncture tether tests passed; the fundamental-chart bounds also exclude periodic translates. The inherited K and L tensor chains have only proper-face simplex factors, so none attempts to fill the missing center. Their boundary identities were independently reconstructed. Hence local pushforward and the marked linear shear are valid; the latter is a change of actual cycles, not a global native DGA automorphism. The new links bound in U, so the sequence of ranks and kernels `Z259→Z84→Z4`, with kernels 175 and 80, has the stated interpretation. The point `(1/52)^4` lies in V and multiplication thirteen sends it to the removed point `(1/4)^4`, even though thirteen fixes every removed point modulo three.

The index-nine residue enlargement and exact split were independently checked, including the changed Gram determinant `1/81`. Its minimality follows because `C-I=-3E20-3E31` forces the enlarged lattice to contain `B0/3,B1/3`, independent modulo the old lattice. The original lattice is not split by this result.

The declared Hamiltonian defect was independently recalculated as `12672484/16875`. This tests `ad_(L81⊗I2)` on the declared finite matrix receiver. The new finite trace retraction does not identify that commutator with the original classical Markov semigroup. The force ODE, all twelve x-coordinate endpoint obstructions, and the Fourier/Laplacian defect `−144π⁴ε²` were independently checked. The machine constructor was checked against the source FiniteMachine semantics and challenged on fresh binary inputs 66,67,127,128 and new unary arithmetic pairs. A complete shared-tape compiler and physical/source-fluid theorem are not consequences of these individual machines.

## Per-record grades

`PASS` always concerns the stated receiver-local proposition and its guards, not closure of the whole persistent question. `QUALIFY` identifies a specific limit of this review or a remaining frozen clause.

| Ordinal | Grade | Reason and remaining boundary |
|---|---|---|
| 1 | PASS | Exact global Work2 certificates independently reconstructed on saved interval. |
| 2 | PASS | Actual V addresses, local chain supports and power-map hostile checked. |
| 3 | PASS | New 175 links die under V→U; compact map removes old 80. |
| 4 | PASS | Actual abelian factor coboundary and action checked; higher transgression remains. |
| 5 | QUALIFY | Degree14 script uses integral lattice equality, not rational rank alone; full large lattice computation not independently rerun. No untruncated claim. |
| 6 | PASS | Twelve original endpoints and finite machine constructions checked within their declared receivers. |
| 7 | PASS | Exact nonzero Fourier/Laplacian defect reconstructed; full metric/domain transport remains. |
| 16 | PASS | Proper-face local K/L and addressed cycle shear checked; global attachments remain. |
| 25 | QUALIFY | Finite-building code and fixed-object coefficient obstruction reviewed; full 373-object computation not independently rerun. Complex building/source receiver remains distinct. |
| 28 | PASS | Declared finite Hamiltonian exact defect and force obstruction independently checked. |
| 36 | PASS | Force ODE and twelve stationary-shear endpoint failures verified; other flows remain. |
| 37 | PASS | Same-metric full-mark projection and strict positive detail verified; physical clock remains. |
| 38 | QUALIFY | V/Laurent receiver distinction passes; full historical product-chain counts not independently reconstructed. |
| 39 | PASS | Minimal index-nine lattice repair, exact split and Gram cost checked. |
| 40 | PASS | Individual source-semantic machines and changed inputs pass; integrated tape layout remains. |
| 42 | PASS | Basis-independent Smith and filtration proof passes; no embedded crystalline matrices. |
| 44 | PASS | Source machine construction does not by itself admit HSI/EML/native primitives; sources confirm distinction. |
| 46 | PASS | Local singular addresses and forgetting map pass; original global attachment comparison remains. |
| 48 | PASS | Written universal-property/weight proof and independent alternate proof establish nine-lift subgroup; e7 hostile checked. |
| 53 | QUALIFY | Signed EZ product and target/degree guards are mathematically appropriate; full 4284/3570 chain audit not rerun. |
| 54 | PASS | Global branch certificate passes; 81 deck transformations are a bounded tested family, not all symmetries. |
| 55 | PASS | Same-metric detail and written closed resolvent pass; no original physical clock. |
| 58 | PASS | Exact finite declared-Hamiltonian range defect checked; original PF/H common core remains. |
| 67 | QUALIFY | Finite state obstruction independently checked; building full computation only code-reviewed and source graph receiver pending. |
| 79 | QUALIFY | Actual class relation/full Gram pass; callable geometry-facing constructor, wrong-K hostile and composition clauses need separate evidence. |
| 83 | PASS | Smooth Betti/deRham/exterior comparison is correct on marked elliptic product; rational algebraic deRham/K3 comparison remains. |

## Coverage and source accounting

All 720 literal bindings preserve their original producer ordinals. Exactly 52 have original producers exclusively in other lanes. Each is marked `crosslane_original_producer_pass_still_required=true` and `literal_predicate_fully_executed=false`; no full parent is closed. This is honest partial conservation, not execution of those 52 original producer clauses. Root integration must bind actual owner evidence or retain them pending. Family association is not an independent experiment.

Primary source windows support the stated hypotheses: noncommutative signed LEFT multiplication over a field; odd abelianization and two-primary caution for S-integer homology; complex reductive building versus the finite Q2 carrier; actual HSI signature versus ordinary integer arithmetic; EML's analytic primitive formalism; and the exact finite-machine one-tape semantics. The source correspondence is appropriately weaker than native composition. The effort ledger declares its 35% paper-to-execution share as retrospective normalized effort, not measured telemetry; this review confirms real source-dependent implementations exist but does not independently certify that numerical effort allocation.

There are no REJECT grades for the bounded mathematical propositions as worded. The forbidden stronger identifications would be rejected: all of singular Witt from the nine lifts; derived/Nygaard from ordinary Witt; the higher Q8 transgression from the abelian factor set; literal thirteen as a V self-map; full W+ and W− classes from their common primitive annihilator; original classical clock from the declared matrix commutator; or completed producer execution for the 52 cross-lane-only rows. No such promotion is authorized by this packet.
