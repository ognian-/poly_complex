# Theory 253 — finite two-term HPL and addressed ETP proof-fibre advisory

Status: **receiver-local mathematical derivation plus exact finite tests**, not
an atlas or grammar promotion. `automatic_promotions = 0`. This packet answers
the bounded second-client and ETP-diagnostic tasks in the FilteredSPC handoff.
It does not change the Theory 249/252 records or claim a general HPL theorem.

## Frozen local baseline and authority

The inspected repository HEAD was `8573f5667dc0f54621b6f72e75a077221db72993`.
The inherited Theory 249 advisory had SHA-256
`b748acd58733e36e9eae0fdb51c4ee6467dabd78e0d8d6db80542502138e9d09`;
the Theory 252 Hensel and proof-fibre notes had SHA-256
`c9f344fca066f4dd9898754878059fe4f35aaa31a63a694e5226d7578103e8c8`
and `e21bb066f3f6beae76b1b3ca255e8db7b10047cfe3049a1c9cdd4d679b8e1879`.
The three read-only ETP evidence artifacts are the Matrix–Schubert archive
`4820ad363653809a3b42d2f49f47da07885345b80a6ecdba03a5946960803aea`,
the tame relation cell
`df6ccf73bd8a1c170d0d3e66a3dc09d5da9fa1dd40e7e460eb1686e1d468267b`,
and the recursive SCC archive
`e41f2712c2908b1167974f39da89276797d81d01d4468aed8ad4e41fd907d21e`.
The proof obligations and computations are implemented in
[`apoly/theory253_hpl_etp.py`](apoly/theory253_hpl_etp.py) and tested in
[`apoly/test_theory253_hpl_etp.py`](apoly/test_theory253_hpl_etp.py).
No external source claim or model-theoretic authority is imported here.

## Quotient-effective unlike client: a coupled two-term chain retract

For each integer `A≥1`, set `R_A=Q[t]/(t^A)`. Its canonical representative
is an `A`-tuple of exact rational coefficients. Addition is coordinatewise,
and multiplication is the finite convolution

`(uv)_k=Σ_{j=0}^k u_j v_{k-j}` for `0≤k<A`.

Projection `R_A→R_B` (`1≤B≤A`) keeps the first `B` coordinates; equality is
tuple equality. A scalar with nonzero constant coefficient has a terminating
triangular inverse. Matrices are finite rectangular arrays over this ring,
with ordinary exact addition and multiplication. These operations and the
target quotient are implemented, not left as formal power-series notation.

Take a two-term complex in degrees 1 and 0,

`C_1=R_A e ⊕ R_A a_1 ⊕ R_A a_2`,
`C_0=R_A f ⊕ R_A b_1 ⊕ R_A b_2`,

and the unperturbed differential `d(a_j)=b_j`, `d(e)=0`. Its retract onto
`H_1=R_A e`, `H_0=R_A f` has the obvious inclusion `i`, projection `p`, and
`h(b_j)=a_j`; thus `dh+hd=1-ip`, `hi=ph=h²=0`. The **perturbed**
differential, in these ordered bases, is the nontrivially coupled block matrix

```text
        [ alpha   B ]       alpha = t,       B = [t, t²],
    D = [           ],      C = [t, t]^T,   U = I + M,
        [   C     U ]       M = [[t, t], [t², 0]].
```

`D` has degree `−1`; it vanishes on `C_0`. Hence `D²=0` **by the two-term
typing**, not by a nontrivial matrix cancellation. The grade is the `t`-adic
filtration `F^r=t^r R_A²` on the correction block. The local degree-zero
solver is `U(0)=I`, namely the original contractible-pair inverse. Writing a
corrected inclusion as `(1,z)^T`, its contractible residual is `C+Uz`, and the
finite fixed-point return is

`z ↦ -C - Mz`, with `z_0=0`.

Every entry of `M` lies in `tR_A`, so `M(F^r)⊆F^{r+1}`; `C∈F¹`. Thus this
return stays in the branch `tR_A²`, gains exactly at least one grade on
differences, and the Theory 249 finite-target bound gives `N=max(0,A−1)`
iterations. The resulting `z_N` has `C+Uz_N=0` in `R_A²`. The local solver is
also explicitly

`U⁻¹ = Σ_{j=0}^{A−1}(-M)^j`, `z=-U⁻¹ C`.

The independent 2×2 adjugate solve uses
`det(U)=1+t−t³`, a unit in every `R_A`, and the code separately solves the
equation coefficient by coefficient. All three constructions agree at
`A=1,2,3,4,7,11`; projections from `A=11` agree with all smaller listed
targets. The transferred differential is the Schur complement

`D_H = alpha − B U⁻¹ C = t − (t²+t⁴−t⁵)/(1+t−t³)` in `R_A`.

At `A=7`, this is `t−t²+t³−2t⁴+2t⁵−t⁶`; the correction is
`z_1=−t+2t²−2t³+t⁴+t⁵−3t⁶`,
`z_2=−t+t³−2t⁴+2t⁵−t⁶`. The coefficient-by-coefficient check gives
`C+Uz=0` exactly modulo `t⁷`, not merely a small numerical residual.

The full corrected maps, not only `D_H`, are

```text
 i_1=[1;−U⁻¹C],    i_0=[1;0],
 p_1=[1,0],         p_0=[1,−BU⁻¹],
 h=[ [0,0], [0,U⁻¹] ] : C_0→C_1.
```

Direct block multiplication gives `D i_1=i_0 D_H`, `p_0 D=D_H p_1`,
`p_1 i_1=p_0 i_0=1`, `i_1p_1+hD=1_{C_1}` and
`i_0p_0+Dh=1_{C_0}`. Also `h i_0=p_1 h=0`; `h²=0` by graded typing.
The code checks all these identities over each target quotient. This is a
genuinely different receiver from the Hensel root lift: it transfers a chain
differential and both chain maps/homotopy, with a two-dimensional coupled
contractible block. It is not a theorem for arbitrary complexes, general
complete rings, or nontrivial three-term square-zero perturbations.

Two hostile boundaries are explicit. With `M(0)=diag(1,0)`, the proposed
return has zero grade gain, even though `I+M` is invertible: a new horizontal
solver would have to absorb that constant block. With
`U(0)=diag(0,1)` and forcing `C=(t,0)^T`, the first equation is
`0·z_1=−t`; the degree-zero block is unsolved and no false inverse is issued.

## One addressed ETP fibre: positive *path-search* grade, not polynomial gain

For the archived fibre `ETP-Coh-4-1-4-3-2-0-2`, the exact native reducer
enumeration from its `1432` S-pair reconstructs precisely the two complete
histories `[2,0]` and `[2,3]`, three native polynomial states, and three
reduction edges. The unique fork uses reducers `0,3`; its exact local peak
difference equals the recorded monomial/scalar whiskering of their S-pair.
The archive's one higher comparison remains addressed. No other archived
fibre is replayed.

There is a **bounded auxiliary receiver** on the free rational module `X`
with ordered basis `e_∅,e_2,e_20,e_23` of *addressed prefixes*. Its return
extends a prefix by every legal native reduction:

`R(e_∅)=e_2`, `R(e_2)=e_20+e_23`, `R(e_20)=R(e_23)=0`.

The grade is coheight in this frozen exact reduction DAG, converted to an
increasing grade: `g=(0,1,2,2)`. Every edge strictly decreases the native
leading monomial and increases this coheight grade by one. On this finite
linearization, `F^rX` is the span of addressed basis vectors with `g≥r`;
quotienting simply drops coordinates of grade `≥A`. Thus `R(F^r)⊆F^{r+1}`
and the finite target compiler for `x=e_∅+Rx` has residual zero modulo
`F^A` after `A` returns (`A=1,2,3`). At `A=3`, the result is
`e_∅+e_2+e_20+e_23`, so both complete histories survive.

Endpoint forgetting `q:X→Y` sends a prefix to the basis element of its
current native polynomial state. In particular `q(e_20)=q(e_23)=s_0`.
The state return counts outgoing reducer edges, and an exact matrix check
gives `qR=R_Y q`. Here `ker(q)=Q(e_20−e_23)`, and `R` kills its generator,
so endpoint descent is **kernel-stable**. The quotient output is
`s_root+s_middle+2s_0`; its coefficient 2 counts two routes, but cannot
reconstruct their order. The sidecar retains both ordered expansions and
their higher cell. Endpoint equality is never used to merge proof histories.

This is a narrow native-*edge* search diagnostic, not a native additive
filtration on the ambient polynomial reduction operator or proof semantics.
The coheight is computed after the finite graph is frozen; it happens to
equal raw hop count here, but raw hop count alone is no certificate. Two
candidate grades fail where a stronger claim would need them:

- Total polynomial degree is 4 before and after the legal root→middle
  reduction, so this native scalar degree gives **zero** gain.
- A leading-monomial rank is well founded for this reduction, but it does
  not give the required *difference gain* on ambient polynomials. Let `p`
  be this fibre's S-pair root, `m=x_{12}²x_{21}x_{23}` its lower monomial,
  and `p'=p+(1/2)m`. Both have the same leading monomial and the same
  reducer 2 with the same reduction coefficient. Their difference is
  `(1/2)m` before **and after** that reduction, so its leading-rank grade
  does not rise. The exact monomial exponents and coefficient are emitted
  in the executable receipt.

The result therefore does **not** remove the Theory 249/252 no-general-
native-grade guard. A larger proof fibre could have unequal route depths,
unbounded branching, or state-dependent side conditions; the coheight
construction, q-stability, quotient effectivity, and higher-cell retention
would all need fresh local verification.

## Lossless overlay and three hostile controls

The optional addressed-prefix overlay is deliberately a diagnostic rather
than an atlas constructor. Reversing reducer enumeration leaves the exact
route set and archived higher-cell address unchanged: recall is `2/2`
complete routes and `1/1` archived higher comparison. The local whiskered
boundary identity is checked independently, but the full higher-cell payload
is not reconstructed independently. Both orders perform 12 divisibility checks and
3 exact polynomial reductions; verified false history merges are `0`.
No speedup is measured or claimed. Sharing the terminal polynomial state
saves a state in the endpoint observer but not an exact edge check; the two
addressed terminal histories remain separate.

The omitted-generator `1342` attack independently recomputes a nonzero
two-term remainder in two reduction steps:

`x_32 (x_12 x_21 − x_11 x_22) ≠ 0`.

The tame relation hostile independently checks both compositions
`B∘A=C∘B`, preserves their different intermediate maps, and reads the
separate peak-degree annotations `2` and `4`; an optimization preference
may not erase either path. For a recorded recursive two-node SCC, the
actual rule premises `R14,R22,R33` yield an empty least fixed point when
external seeds are removed. Its zero-grade swap analogue has many fixed
points; SCC contraction cannot self-support a theorem.

## Validation and nonclaims

Run `python3 apoly/test_theory253_hpl_etp.py -v` (8 tests) and
`python3 apoly/theory253_hpl_etp.py` (deterministic JSON to stdout). The tests
cover finite ring laws on a sample grid, quotient projection, all chain
identities, Neumann/adjugate/coefficient independent reconstructions,
closed rational transfer, target depths, the addressed native reductions,
the fork's exact higher identity, order perturbation, candidate-grade
falsifiers, and the three hostiles. They do not constitute a Lean proof of
the concrete HPL map or an ETP theorem beyond the selected finite fibre.
No search candidate, path grade, or source proximity grants promotion.
