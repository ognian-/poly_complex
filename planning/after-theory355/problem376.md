# Problem376: actual computation construction and guarded adapters

Read-only source baseline: OpenAI math commit
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`.
Scope document: [376.md](../../../openai/math/lean/docs/376.md).
The [source audit](problem376-source-audit.json) pins the local import closure
and comparator mappings. This packet is advisory source inspection.

**Yes: the release contains an implemented construction encoding arbitrary
finite-machine computation in externally forced incompressible Navier–Stokes
flows.** A machine has a finite rule table but unbounded tape. The result is
not merely a simulation of finitely many predetermined steps.

The main solution is
`OAI.MathematicalPhysics.NavierStokes.BalancedTransport.MainResult`, theorem
`OAI.BalancedTransport.balanced_three_stack_realization`, with an explicit
proof at lines36–83. For each machine and input it constructs a smooth velocity
on R3 starting from rest. The particle initially at (4,0,0) enters the fixed
box (-1,2)^3 if and only if the machine halts. The velocity has compact spatial
support and bounded mixed derivatives. The same velocity works for every
positive viscosity, with pressure zero and force

`f = f0 + nu*f1`, `f0 = U_t + (U·grad)U`, `f1 = -Delta U`.

The input is loaded initially; subsequent transport executes encoded rule
steps. Producing the forcing program does not first decide halting. Velocity
and force are periodic after time one, and the repeated velocity depends only
on the machine. Force computability requires computable viscosity (or a name
oracle for a general real viscosity). The claimed velocity uniqueness is in
the stated smooth energy/Sobolev comparison class, including
`C_t H_x^2 ∩ C_t^1 L_x^2`, bounded velocity and gradient on finite intervals,
and pressure modulo a function of time in `C_t H_x^1`.

The six comparator names map to five distinct theorem families:

| Family | What its solution source supplies | Boundary |
| --- | --- | --- |
| Solenoidal sheet programs | Whole-sheet positive diagonal maps; divergence-free, mean-zero forcing, periodic from time zero | The sheet theorem itself does not provide its paper's halting detector or solid-box reciprocal maps |
| Alternating-coordinate memory | Particle halting detector with velocity and forcing, including all mixed derivatives, decaying faster than every inverse power | Common compact support; stated energy uniqueness class |
| Velocity detection | Halting by a torus vertical-velocity threshold or cylindrical vertical-mass threshold | Distinct domains, observation functionals and support conditions |
| Balanced box routing | Determinant-one positive diagonal maps on neighborhoods of entire rational solid boxes | Disjoint source family and disjoint target family; cross-family overlap allowed |
| Balanced three-stack / forced computation | Fixed-particle detector from rest described above | Two comparator names alias the same theorem, not two independent proofs |

Only the sheet-program result here explicitly supplies solenoidal, mean-zero
**forcing**. Divergence-free velocity in another variant does not make its
residual force divergence free. Periodicity from time zero, eventual
periodicity and rapid decay are properties of different constructions.

The solution import closure has 286 local modules. A comment/string-aware
source audit found no `sorry`, `admit`, additional `axiom` or `unsafe` tokens
in those modules. Comparator challenge files contain deliberate `sorry`
templates; the JSON mappings point to separate implemented solution modules.
Their permitted axioms are `propext`, `Quot.sound`, `Classical.choice`.
These checks do **not** establish successful compilation or comparator
equivalence. No fresh Lean build or comparator ran here: the mirror requires
Lean4.34.1, while the located toolchains do not match, and no compiled cache is
present. The intake catalogue's inherited “Partial progress / unchecked”
metadata remains intact; this more detailed audit is an additional record.

The construction concerns deliberately designed external forcing, exact real
computation and unbounded-time reachability. It supplies neither a uniform
finite-precision/noise margin for unbounded tape nor a finite-time decision of
nonhalting. It does not settle unforced Navier–Stokes regularity.

## Receiver-local questions for our lines

These are new candidate adapters, not automatically executable atlas claims.
They are recorded individually in the frontier ledger.

| Line | Source mechanism and first concrete probe | Required guard or missing bridge |
| --- | --- | --- |
| EML | Encode one radix affine branch `F_j = e(alpha'_j) + B^(len(alpha_j)-len(alpha'_j))*(x_j-e(alpha_j))`; compare exact values, diagonal Jacobian, zero Hessian, determinant and prefix guards against Theory306's shared DAG | `rhoJet` is a flat smooth-cutoff jet, not an ordinary analytic exp/log EML gate. Review a separate cutoff port before global-flow compilation; finite jets do not decide halting |
| RDIC | On a new normalized-Lebesgue flat-T3 carrier check `<U·grad f,g> = -<f,U·grad g>` and `<nu Delta f,f> = -nu||grad f||²` on a named smooth core | Theory348's `M2 L∞(e^-x dx)` receiver is different: `div(e^-x1 U) = -e^-x1 U1` is a hostile. Core skew symmetry does not prove a closed skew-adjoint domain; forcing does not imply entropy contraction, detailed balance or a Gamma bridge |
| Original poly | Give one whole-box affine map its oriented cubical chain map and check boundary commutation on all faces and tails | A local R3 branch is not the original 81/324/486/324 cubical complex, nor its rank84 top homology. The algebraic-cover comparison remains a separate question |
| Object-per-dimension | Retain coordinate scales, prefixes, machine state, branch ports, degree and history in actual transition objects; compare two transitions with the same geometric dimension | Geometric dimension3, stack count3, arity and chain degree are distinct. Volume balance does not classify the object's law |
| Fold | Test two rules with the same visible output: forgetting a distinct rule-history symbol collides; retaining it must supply an inverse on every admitted tail | Initialized-orbit agreement is weaker than full-domain injectivity. Work compression needs the actual history fibre/inverse, and does not resolve Theory355's parallel-choice obstruction |
| Geometric compiler / Work2 | Transport a literal oriented cube C along the source's positive diagonal flow; triangulate its prism P(C) and check `boundary P(C) + P(boundary C) = F#C - C`, including seams and orientation signs | Smooth volume-preserving transport is not an algebraic or holomorphic correspondence and does not grow a Hodge producer span. Keep chain realization separate from period/class equality |

Start with the history-fold probe and one affine EML branch. A small prism
test is justified if those probes supply a usable producer. Full smooth-cutoff
compilation and RDIC operator closure stay queued until their missing inputs
are actually supplied. The independent algebraic Hodge track remains primary.

Source locations for reopening include `BalancedTransport/NumericPrograms.lean`,
`NumericJets.lean`, `NumericDifferentiation.lean`, the mapped theorem files,
and the box-transport preprint's `build/{introduction,balanced,geometry}.tex`.
The audit pins the Lean sources; source-anchor pins for any new mathematical
campaign must also cover the exact preprint passages it uses.
