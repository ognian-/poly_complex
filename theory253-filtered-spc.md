# Theory 253 — concrete filtered receivers and the ETP boundary

Status: bounded mathematical adjudication. The formal rational-jet result is
Lean kernel checked; the coupled chain receiver is an algebraic derivation
with exact finite checks; the addressed ETP experiment is an exact finite
diagnostic. None asserts a general filtered theorem for ETP or arbitrary
complete local rings. Automatic promotions: **zero**.

## A concrete simple-root branch

[`FilteredSPC253.lean`](env-lean/EnvLean/FilteredSPC253.lean) defines
`Jet A = Fin A → ℚ`, finite convolution for multiplication in
`ℚ[t]/(t^A)`, Horner polynomial evaluation, and a divided difference. For a
chosen rational constant root `a` with nonzero constant derivative `d`, the
frozen-derivative return `x ↦ x − d⁻¹P(x)` remains on the `a`-branch. Its
difference factor has zero constant coefficient, so agreement through grade
`r` improves through grade `r+1`. This supplies the *concrete* branch-causal
hypothesis of the conditional Theory 252 kernel. After `A−1` returns, the
residual is zero in the target quotient, and the root is unique within that
branch. The module contains explicit counterexamples to a multiple-root
claim and to unguarded global gain.

The finite roots are compiled independently at every `A` from **one fixed
formal polynomial**, and `finiteRootAt_restrict` proves their projections
agree for all positive `B≤A`. Coefficientwise completeness and separation of
`ℚ⟦t⟧` then yield `formalSimpleRoot_isRoot`, its constant term, and
branch-local uniqueness. This is formal algebraic inverse-limit passage, not
analytic convergence or a general Hensel theorem. The proof does not assert
compatibility for unrelated finite input polynomials. The Lean build
`./lean-env.sh build EnvLean.FilteredSPC253` completed successfully with no
`sorry`, `admit`, axioms, or `native_decide` in this module.

## Unlike client: coupled two-term transfer

The independently checked receiver in
[`theory253-hpl-etp-advisory.md`](theory253-hpl-etp-advisory.md) is a two-term
chain retract over `R_A=ℚ[t]/(t^A)` with a two-dimensional contractible block.
For

```
D = [ t  B ],   B=[t,t²], C=[t,t]^T,
    [ C  U ]    U=I+M, M=[[t,t],[t²,0]],
```

the correction `z ↦ −C−Mz` gains one `t`-adic grade, since every entry of
`M` lies in `tR_A`. It reaches the exact quotient solution after at most
`A−1` steps. A finite Neumann solver, coefficientwise triangular solver, and
the `2×2` adjugate solver agree. The transferred differential is

`D_H=t−(t²+t⁴−t⁵)/(1+t−t³)`.

Corrected inclusion, projection, and homotopy satisfy both chain-map and
retract identities; the target residual and all maps were checked exactly
at `A=1,2,3,4,7,11`, including projection compatibility. A constant
perturbation with zero gain and a singular degree-zero block are explicit
hostiles. The square-zero identity uses the two-term typing; it does not
prove a general HPL result for longer complexes. Eight independent Python
tests pass.

## Addressed ETP fibre

For `ETP-Coh-4-1-4-3-2-0-2`, the native reduction fork retains the distinct
ordered histories `[2,0]` and `[2,3]`, their common endpoint, and the
addressed higher comparison. The finite free module on its four addressed
prefixes admits a *post-enumeration search grade* `(0,1,2,2)`. Extending a
prefix by native edges gains one grade; the effective quotient drops basis
coordinates above the requested grade. The endpoint-forgetting kernel is
stable under this return, so descent is valid while the sidecar preserves
both histories. The exact overlay recovers `2/2` routes and matches the
archived `1/1` higher-comparison address with zero false merges. The local
whiskered polynomial-difference boundary identity is independently checked;
the complete higher-cell payload is **not** independently reconstructed.
The overlay performs the same 12 divisibility
checks and three reductions in either traversal order, so no speedup is
claimed.

This does **not** provide an additive filtration or return on the ambient
polynomial/proof system. Total polynomial degree stays 4 across a legal
reduction. An explicit perturbation with the same leading monomial leaves
its lower-monomial difference unchanged after reduction, refuting a
leading-rank difference-gain claim. The omitted `1342` generator has a
nonzero two-term remainder; tame paths with different intermediate maps
remain distinct; the seedless recursive SCC has empty least fixed point.
Thus the useful path-search grade and the native ETP FilteredSPC obligation
remain separate. Enlarging the fibre requires fresh effectivity, gain,
kernel-stability, and higher-cell tests rather than extrapolation.

## Authority and next cut

The rational-jet theorem is kernel checked; HPL and ETP are finite exact
receivers backed by receiver-local derivations and hostile tests. The
strongest next mathematical cut is a *native* path-sensitive ETP or other
proof-history return whose gain is established before finite graph
enumeration, or a longer-chain transfer with a genuinely nontrivial `D²=0`
check. The present results do not license either claim.
