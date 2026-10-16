# Theory 427 blind benchmark advisory packet

Role: fresh sentinel. Status: sealed advisory evidence awaiting root
adjudication. `automatic_promotions = 0`.

The blind slice contains the four standing v31 specifications and the standing
protocols. It excludes Theory 426 conclusions, Theory 427 priorities, all new
corpus suggestions, and the `../poly-assist` corpus. The live search configuration
was used only for top-level metadata and opaque file pins. No route search was
run and no claim is made that the full atlas lacks a route. The exact input
commit, file hashes, and restricted search bounds are in `baseline-v1.json`.

This pass introduces fresh specification-derived hostile instances with positive
controls. It does not replay a previous campaign's computational receipt. Its
purpose is to make the guard requirements concrete before seeing the new
frontier. The computations use Python integer and rational arithmetic only.

## Mathematical controls and derivations

**Classical Hodge — coefficient transport.** In
`Q[s]/(s^2-2)`, the element `s` has square `2` but is outside the rational
coefficient subspace. The script checks its exact multiplication and compares
it with the rational positive control `5`. For completeness, if
`s=a/b` were rational in lowest terms, `a^2=2b^2` forces `a` even; writing
`a=2c` forces `b` even, a contradiction. Thus positive rational squared norm
cannot establish rational coefficients. This guards against an elementary
coefficient substitution only: the example is not a transcendental Hodge class
and says nothing about the existence of algebraic cycles on a variety.

Hypothesis challenged: positivity or complex scalar data suffices for a
coefficient-correct cycle-class passage. Falsifier: the exact element above.
Guard: rational cycle and Hodge class on the same declared variety and grading.
Residual: all three Hodge obligations remain pending; no `CycleClassMap`,
`AlgebraicCycleFamily`, or `FilteredPeriodComparison` is constructed.

**Categorical Kähler — off-diagonal and nonlinear information.** The matrices
`R0=I_2` and `R1=[[1,2/5],[2/5,1]]` have equal diagonals and positive leading
principal minors; the determinants are `1` and `21/25`. Their off-diagonal
entries differ. The polynomials `f(x)=x` and `g(x)=x+x^7` have equal jets through
order six at zero, but values `1` and `2` at one. The full identical matrix is
the positive equality control. These computations separate the diagonal,
finite-jet, and nonlinear requirements without interpreting a matrix as a
native categorical Kähler carrier.

Hypotheses challenged: positive diagonal data determines full response; a finite
jet proves a nonlinear identity. Falsifiers: the displayed matrices and
polynomials. Guards: same native carrier, explicit coefficients and response
order, native geometric arrow, and naturality. Residual: all four categorical
Kähler obligations remain pending.

**Discrete-Lie — incidence does not enforce equivariance.** Use the two-term
complex `C1 -> C0` over `Q`, with both spaces `Q^2` and
`d=[[1,-1],[0,0]]`. Let the generator of `C2` act on the source by
`S1=[[0,1],[1,0]]` and `S0=diag(-1,1)`. Both are involutions and
`d S1 = S0 d`. Give the target the same differential but trivial actions.
The identity in both degrees is a chain map, yet its equivariance defects are
`S0-I=[[-2,0],[0,0]]` and `S1-I=[[-1,1],[1,-1]]`, both rank one. When the target
uses the same `S0,S1`, the identity is equivariant, providing the positive
control. The finite group and rational complex do not supply a lattice,
measurable boundary, building gluing, or rigidity hypotheses.

Hypothesis challenged: a chain comparison automatically respects the registered
action. Falsifier: the nonzero exact defects. Guards: declared coefficient
module, action in every degree, incidence, augmentation if required by the
receiver, and global/measurable compatibility. Residual: all four discrete-Lie
obligations remain pending.

**Condensed-perfectoid — uniformity before tensor/product exchange.** Work in
ordinary rational vector spaces, with `V=direct_sum_{j>=1} Q e_j`. Consider
the canonical map

`Phi : (product_{i>=1} Q) tensor_Q V -> product_{i>=1} V`.

If an element is a sum of `r` simple tensors `a_k tensor v_k`, all of its rows
lie in the span of the finitely many `v_k`, and thus in a subspace of dimension
at most `r`. The diagonal family whose row `i` is `e_i` has arbitrarily many
linearly independent rows. It cannot lie in the image of `Phi`. Each finite
`n` by `n` truncation is an ordinary tensor and has rank `n`; the script checks
the cases `1 <= n <= 8`, including the failure of rank bound seven at eight.
The universal obstruction follows from the displayed finite-sum argument,
not from extrapolating the finite checks. A twelve-dimensional basis permutation
gives a literal finite-free comparison positive control. Neither this ordinary
module obstruction nor the finite positive control identifies the completed or
solid tensor product.

Hypothesis challenged: validity at each finite stage suffices for unrestricted
tensor/product exchange. Falsifier: the infinite diagonal, with finite ranks
checked exactly. Guards: named category, completed tensor, continuity,
completeness, topology, descent, and chosen tower. Residual: all four
condensed-perfectoid obligations remain pending.

## Sentinel result and reopening

`output-v1.json` retains one compact receipt for each client, including the
original obligation IDs, full type guards, identical residual ASTs before and
after, the client-specification byte hash, and its internal digest. The pass
preserves all fifteen hard obligations. No new typed native input is exposed in
this restricted blind slice; no deep-attack trigger fires and no deep attack is
authorized by this packet. This is not a negative result about other atlas
interfaces or the eventual campaign frontier.

Reopen a client when a new output has one of its named expected types with
receiver-local evidence; when its guards or normalized residual materially
change; or when a source theorem supplies an exact missing hypothesis. In
particular, a type name alone, finite-dimensional coincidence, source proximity,
or agreement among agents is insufficient. The parent should compare these
frozen requirements with the actual frontier delta in the conditioned pass.

The only cross-client commonality supported here is the need to retain declared
coefficient/action/receiver information when passing from partial observations
to a target. These four controls do not prove a single shared mathematical
adapter and do not justify anti-unifying their different native residuals.

## Authority, provenance, and effort

- Exact arithmetic receipts: rational matrices, polynomial coefficients,
  finite-dimensional ranks, and quadratic-algebra multiplication.
- Written elementary arguments: irrationality of `sqrt(2)` and the ordinary
  tensor/product obstruction; independently derived here and advisory pending
  root review.
- Native compositions: zero. Separately callable checker: `run_sentinels.py`.
  Formal verification: none. Full atlas/backend route search: none.
- Source inputs: the pinned repository specifications and protocols only.
  External sources and new source execution: none.
- Estimated substantive effort: 9 agent-minutes, comprising specification and
  guard interpretation (2), concrete mathematics/hostile construction (3), and
  checker implementation and validation (4). This is an estimate, not a timer
  measurement. Documentary sealing is excluded. Protected paper-to-execution
  effort: **0 agent-minutes**.
- All modifications are inside the assigned blind packet directory. No atlas,
  grammar, config, ledger, or git mutation is performed by this sentinel.

Reproduction after restoration:

```sh
python campaign-code/theory427/blind/run_sentinels.py --repo . --out /tmp/theory427-blind-recheck
```

The arithmetic output is deterministic. A new execution deliberately records
its own current baseline rather than overwriting this sealed baseline. File
pins in `seal-v1.json` bind the present script, output, baseline, packet, and
snapshots; the seal excludes itself to avoid a circular digest.
