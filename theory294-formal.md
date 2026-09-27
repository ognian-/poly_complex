# Theory294 selective Lean kernels

`env-lean/EnvLean/Theory294Core.lean` was checked with the repository's
SETUP.md toolchain, Lean4.33.0 and Mathlib v4.33.0:

    ./lean-env.sh lake env lean EnvLean/Theory294Core.lean

Exit code0. Four actual proofs are present, with no `sorry` or added axioms:

- `commutator_factorization`: if s=a+b theta and X commutes with a,b in a
  possibly noncommutative ring, then [X,s]=b[X,theta].
- `commutator_compatibility`: commuting s,theta imply
  [[X,s],theta]=[[X,theta],s].
- `extension_coefficient_separation`: for a subfield L and b outside L,
  an equation ell*b+m=0 with ell,m in L forces both coefficients to zero.
- `product_secondary_filler`: from dF=2Z, dC=-2eta, dZ=deta=0 and the
  three explicitly supplied signed product laws, W=F eta-Z C is closed
  and d(-FC)=2W.

`#print axioms` reports `propext` for the two commutator lemmas and
`propext, Classical.choice, Quot.sound` for the other two. These are
ordinary Lean/Mathlib foundational dependencies, not additional campaign
axioms. The exact file/toolchain hashes and stdout are in the paired JSON.

Authority boundary: these are algebraic kernels with explicit hypotheses.
Lean does not construct the native fields or Psi, prove b transcendental,
verify I-adic continuity/separation, construct the geometric cubical cycles,
establish admissibility, prove cycle nontriviality, or verify the whole f5
table. Those claims retain their written/exact-computational authority.
In particular, signed Leibniz premises are not silently proved by naming a
symbol “boundary.” No standing benchmark is discharged by this file.
