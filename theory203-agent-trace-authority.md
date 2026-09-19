# Theory203 trace/authority Lean lane

## Modules

- `EnvLean.ClaimAuthority` separates kernel proofs, external exact receipts,
  finite exhaustion, numerical probes, source-scoped claims, and proposals.
- `EnvLean.TraceSupertraceSeparation` formalizes the signed graded trace
  envelope and the positive-trace/Lefschetz-supertrace no-go theorem.

Both modules build with Lean 4.33.0 and Mathlib 4.33.0.  They contain no
`sorry`, `admit`, theorem assumptions, or vacuous `Prop := True` markers.

## Theorem inventory

The authority kernel provides:

1. elimination and implication/conjunction transport for genuine
   `KernelClaim`s;
2. promotion of a Lean-decided `ReflectedClaim` through
   `of_decide_eq_true`;
3. an explicit Theory202-to-new-authority vocabulary map;
4. no-universal-promotion theorems for external exact, finite exhaustive,
   numerical, source-scoped, and proposal packets.

The trace kernel provides:

1. a trace polynomial whose values at `1` and `-1` are total trace and
   supertrace;
2. an adapter from actual finite-dimensional `LinearMap.trace` families;
3. the one-even/one-odd identity witness with total trace `2` and
   supertrace `0`, including its realization by real one-dimensional linear
   maps;
4. the Theory202 three-eigenvalue witness with total trace `8` and
   supertrace `0`;
5. strict positivity of the unit for a faithful positive trace;
6. the general theorem that such a trace cannot equal a functional vanishing
   on the unit;
7. a concrete faithful positive trace on `ℝ × ℝ` and its inequality
   with parity supertrace;
8. a `KernelClaim` publishing that separator.

## Hostile controls

- In characteristic two, parity collapses and supertrace equals total trace.
- An even-only packet can have equal total trace and supertrace, so the theorem
  is not overstated as pointwise universal inequality.
- The zero functional is nonnegative but nonfaithful and agrees with the
  parity supertrace on the unit, showing faithfulness is essential.
- Each metadata-only authority packet can annotate `False`; hence no uniform
  eliminator from such packets to their propositions exists.

## Validation

```text
lake build EnvLean.ClaimAuthority
lake build EnvLean.TraceSupertraceSeparation
```

Both pass.  `#print axioms` confirms that all authority no-promotion theorems
use no axioms; the trace-polynomial and ordered-real theorems use only
Mathlib's standard `propext`, `Classical.choice`, and `Quot.sound` foundations.
