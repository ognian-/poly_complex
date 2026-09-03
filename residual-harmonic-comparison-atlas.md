# Residual-enriched harmonic comparison atlas

Status: Theory 65 operational interface. Date: 2026-09-03.

This atlas chooses the smallest typed construction needed to test a relation
among nonlinear incidence equations, folds, cycle and action residuals,
perfectoid/solid descent, Kähler source objects, EML, ETP, and higher
attachments.  It is a routing surface, not an automatic theorem prover.

## 1. Packet and species selector

Start by writing the proposed object as

\[
\mathcal H(P)=
(\operatorname{Sol},\mathbb T,R_{\rm cyc},R_{\rm Tate},
 R_{\rm den},R_{\varprojlim},\operatorname{Obs}_{\partial},\Gamma).
\]

Do not omit a coordinate merely because it vanishes in one example.

| question | inspect | required guard |
|---|---|---|
| which assignments solve the nonlinear law? | `Sol` | domain, branch, ramp, source scope |
| which infinitesimal deformations survive? | `T` | a supplied regular point and gauge quotient |
| can edge data be integrated to vertices? | `R_cyc` | coefficient category and incidence presentation |
| does finite-action norm descent fail? | `R_Tate` | actual action and stabilizers |
| was division introduced? | `R_den` | unit/localization statement |
| does a tower pass to its limit? | `R_lim` | derived-limit or compactness hypothesis |
| what did a fold preserve? | `Obs_partial` | declared interface and cost/metric observer |

Reject a comparison that identifies any two of these solely by dimension,
rank, or a successful finite panel.

## 2. Incidence and harmonicity selector

For an oriented presentation, compute

\[
u=Bx+c,\qquad y=f'(u),\qquad B^Ty=\theta.
\]

Use two independent tests:

1. **local balance:** `B^T y = theta`;
2. **global integrability:** `(f')^{-1}(y)-c` lies in `im B`.

Over a finite real field model, the second is equivalent to

\[
z\cdot((f')^{-1}(y)-c)=0
\quad\text{for all }z\in\ker B^T.
\]

| carrier | consequence |
|---|---|
| connected tree | balance determines the edge flow; there is no cycle test |
| connected graph | retain one test per cycle-space direction |
| graph with cut interfaces | retain boundary flux on every local chart |
| disconnected graph | use one gauge and one total-balance condition per component |

Local balance never substitutes for the cycle test on a cyclic graph.

## 3. Relative boundary selector

When a graph is covered by subgraphs, first glue the local edge-law
assignments.  Then glue their relative boundary fluxes by inclusion--
exclusion and impose the global `theta` fibre.

| proposed operation | valid local datum | invalid shortcut |
|---|---|---|
| restriction across a cut | edge law plus exposed flux | restrict zero-divergence solutions |
| overlap gluing | equalizer of assignments | compare only total energies |
| global harmonic fibre | glued flux equals `theta` | infer it from locally zero flux |
| cancellation | oriented equal-and-opposite interface terms | erase provenance before gluing |

This is the first place to look when a sheaf claim fails: the missing datum
is often relative rather than absent.

## 4. Mixed-variance morphism selector

For a proposed map `(F0,F1):P -> Q`, verify

\[
F_1B_P=B_QF_0.
\]

Then route the two cycle presentations in opposite directions.

| object | direction | formula |
|---|---|---|
| edge data | forward | `u -> F1 u` |
| cofiber class | forward | `[u] -> [F1 u]` |
| cycle test | backward | `z -> F1^T z` |
| pairing | invariant | `<F1 u,z>=<u,F1^T z>` |

Composition is ordinary matrix composition.  A packet is therefore
dual-indexed; do not advertise it as one unqualified covariant tuple.

For nonlinear solution transport, separately verify that offsets, ramps,
domains, branches, and `theta` commute.  Incidence naturality alone does not
transport a nonlinear solution.

## 5. Tangent and Hessian selector

At an explicitly supplied `C2` point, set

\[
W=\operatorname{diag}(f''_e(u_e)),
\qquad H=B^TWB.
\]

| condition | conclusion |
|---|---|
| `W>0`, connected presentation | `ker H` is the constant gauge |
| gauge fixed | the inverse/Green operator is meaningful |
| `F1 Bp = Bq F0` and weights commute | derivative square can be tested |
| only `C1` ramp supplied | no Hessian conclusion |

Do not form the false chain

\[
C^0\xrightarrow B C^1\xrightarrow{B^TW}C^0,
\]

because its composite is `H`, generally nonzero.  The valid tangent object
is the one-arrow gauge-reduced deformation complex.

## 6. Refinement and presentation selector

For `s` serial pieces use exactly

\[
f_s(v)=f(sv)/s.
\]

Check energy, current, endpoint divergence, tangent conductance, and nesting.
For two serial refinements, use their least-common-multiple refinement rather
than comparing materialized paths ad hoc.

For `s` serial stages and `p` parallel branches, the calibrated branch ramp
is `f(sv)/(sp)`.  Then ask two different questions.

| observer | result |
|---|---|
| endpoint energy/current/Schur response | exactly coarse |
| full incidence packet | changed by `s(p-1)` cycle directions |

Use **boundary-equivalent** for the first and reserve
**presentation-equivalent** for a comparison that also accounts for the
cycle cofiber and all other packet coordinates.

## 7. Metric selector under folding

Select the metric before asking whether it is preserved.

| metric | what survives refinement | what is lost or changed |
|---|---|---|
| raw fine coordinates | all materialized modes | low gap decays and conditioning worsens |
| cell-volume metric | continuum-scaled low modes | high-frequency stiffness remains |
| endpoint Schur metric | exact coarse response | interior modes are folded away |
| nonlinear energy metric | exact infimal value | non-minimizing fine assignments |

An endpoint isometry does not imply an isometry of the full refined complex.
Record the eliminated modes as a residual if later comparisons may need
them.

## 8. Cycle–Tate selector

Ask in this order.

1. Is there an actual group action?
2. Is it induced by a specified cover?
3. Are pushforward and transfer defined at chain level?
4. Does the boundary commute with both?
5. Are Tate objects taken before or after homology?
6. Which stabilizers occur on each orbit?

For a regular cyclic cover `C_(dn) -> C_n`, use

\[
p_*\operatorname{tr}=d,
\qquad
\operatorname{tr}p_*=N_G,
\]

and retain the base orientation.  At homology level the norm cokernel is the
base cycle quotient modulo `d`.  At chain level the free orbit modules can
be Tate-acyclic.

Reject any cycle--Tate identification that has forgotten the action, cover,
transfer, coefficient ring, or derived order.  The correct result outside
the cyclic-cover sector is presently a request, not a zero map advertised as
an adapter.

## 9. Stabilizer and perfectoid selector

Decompose an action groupoid orbitwise.  On `G/H`, inspect multiplication by
`|H|` in the norm map.

| situation | safe conclusion |
|---|---|
| free orbit | local Tate residual vanishes even at a bad ambient prime |
| `|H|` a coefficient unit | that orbit's norm residual vanishes |
| nontrivial inertia at a bad prime | residual support may persist |
| ambient `|G|` nonunit | warning only; inspect stabilizers |

For perfectoid input, keep tilt/untilt, Witt, `A_inf`, valuation, and real
metric semantics separate.  A permitted coefficient map must be supplied,
not inferred from similarity of formulas.

## 10. Valuation and gauge selector

In the admitted rank-one bridge use

\[
c_e=v(\theta(\alpha_e)),
\qquad u=Bx+c.
\]

A basis change by `t` acts as

\[
c\mapsto c-Bt,
\qquad x\mapsto x+t,
\qquad u\mapsto u.
\]

This proves gauge invariance of strain.  It does not prove that valuation is
additive, that tilt addition equals untilt addition, or that real weak ramps
are `A_inf` operations.

## 11. Signed totalization selector

For Čech degree `q`, Witt-cone degree `w`, refinement-cone degree `r`, and
harmonic tangent degree, use

\[
d=d_C+(-1)^q d_W+(-1)^{q+w}d_R+(-1)^{q+w+r}d_H.
\]

Check every pairwise anticommutation square over an integral coefficient
ring.  A characteristic-two panel cannot see a lost sign.

Add a new axis only after supplying:

- its objects and degree;
- its differential or comparison map;
- commutation data with all existing axes;
- a source of the relevant branch, limit, or action information.

The occurrence-sensitive branch axis remains open.

## 12. Nonlinear versus completed-solid descent selector

Use two stages.

| stage | available theorem | unavailable inference |
|---|---|---|
| finite nonlinear associated object | torsor and `G/H` sections are fixed-point data | arbitrary analytic solution `v`-sheaf |
| additive tangent/residual object | admitted natural diagrams descend completed-solidly | descent creates a missing operator |

An invariant functional with a unique minimizer gives a fixed minimizer by
uniqueness, without Reynolds averaging.  Then separately test whether the
fixed class admits a fixed lift; an integral affine `H1` obstruction may
remain.

## 13. Compatible path selector

For a nested scalar mesh tower require:

1. exact restriction at inherited nodes;
2. a fixed gauge value;
3. a uniform discrete Dirichlet bound;
4. one consistent cell-volume normalization.

Then the dense-node profiles satisfy a `1/2`-Hölder bound and converge to a
unique continuous limit.  Use the explicit affine profile directly for the
source rank-one harmonic-line endpoint shadow.

Reject the inference when the tower has unbounded spike energy, drifting
gauge representatives, varying monodromy with no compactness theorem, or a
higher-rank non-Archimedean norm fibre.

## 14. Higher-rank and `Core` selector

Before taking a product of rank-one packets ask:

1. do all arrow maps preserve one common apartment?
2. is the potential coordinate-separable?
3. are wall crossings only Weyl permutations?

If yes, use the split-apartment product packet and conjugate by Weyl
permutations.  Retain collisions as stabilizer strata.

If arrow maps do not commute or preserve a common apartment, stop the product
construction.  Store ordered singular-value filtrations and transition data
at the wall.  Weyl invariance by itself does not establish
`theta-star`-semistability of `Core(E)`.

## 15. EML–factorization selector

For a positive-real exponential ramp use

\[
y_e/q_e=\exp(x_{h(e)}-x_{t(e)}).
\]

Then choose the equivalent representation needed by the task.

| task | representation |
|---|---|
| evaluate locally | EML exp/log macro |
| test infinitesimally | first-jet lift of the same macro |
| test a cycle | sum of logarithmic strains |
| certify multiplicatively | Laurent product equals one |
| retain analytic continuation | branch-history coordinate |

The positive-real theorem does not license a global complex branch identity.
Zeros, crossings, and monodromy must stay explicit.

## 16. ETP constructor selector

Admit the declared harmonic cycle 2-cell only when all of the following are
present:

- an oriented integral edge chain `z`;
- `partial z = 0`;
- a certified exponential-ramp Laurent factor relation;
- constructor and oriented-address provenance;
- branch history.

Its boundary is `z`.  Two cells with the same boundary expose their
difference as an `H2` class.  The declared 3-cell may identify the two only
with that difference as its boundary.

Reject fractional chains, noncycles, failed factor certificates, and claims
that this bounded constructor changes the native one-operation ETP magma.

## 17. Residual-suspension selector

When a map or filler appears to erase a residual, count witnesses before
discarding them.

For one simple cycle and `m` identical-boundary 2-cells:

\[
\dim H_1=0,
\qquad \dim H_2=m-1.
\]

The `m-1` difference-boundary 3-cells kill this `H2` without creating `H3`
in the proved rational model.

Use this pattern to formulate a **request** when duplicate proofs, local
fillers, descent witnesses, or equivalent decompositions are present.  Do
not promote it outside the supplied chain complex without reconstructing the
appropriate boundary maps and coefficient guards.

## 18. Reflective search selector

The search layer may:

- intersect typed signatures;
- retain several proof paths;
- rank a cofiber or first-visible-degree request;
- use a homological sieve to expose a possible higher attachment;
- point to negative controls and required guards.

It may not:

- promote a theorem;
- infer a natural map from equal dimensions;
- erase source or coefficient provenance;
- treat a score as mathematical evidence;
- rerun historical work as an authority ritual.

Independent reconstruction, adversarial controls, and source checking decide
ingestion.  The successful residual-suspension discovery is the model:
heuristic visibility first, exact boundary algebra second.

## 19. Source-status selector

For *Towards Categorical Kähler Geometry* record two counts simultaneously:

| status | count |
|---|---:|
| audited global obligations still open | 29 |
| scoped advances | 10 |
| global source closures | 0 |

The explicit rank-one harmonic line, thin strongly-connected rank-one
Question 6.24 sector, finite equivariant unique-minimizer corollary, and
split-apartment theorem are useful bounded results.  None is a global source
theorem.  Conjecture 3.4 and Question 5.18 remain untouched in this campaign.

## 20. Current open maps

Retain these seven interfaces as named search targets.

| map or theorem sought | data that must not be omitted |
|---|---|
| derived cycle--Tate comparison | action, cover/transfer provenance, derived order |
| buildingwise wall gluing | apartments, Weyl stabilizers, noncommuting transitions, `Core` predicate |
| branch totalization axis | occurrences, branch transport, signs, monodromy |
| nonlinear solution `v`-sheaf | analytic domains, effectivity, source coefficient hypotheses |
| inertia-indexed ETP filler | stabilizer strata, integral boundary, semantic certificate |
| monodromic compactness | energy, gauge, varying fibre, continuation data |
| constructor/flux gluing | overlap law, oriented cancellation, provenance coherence |

Also retain the wider source gates: paired filtrations, universal seminorms,
curvature flow, `Core` semistability, and all unclosed paper conjectures.

## 21. Minimal decision flow

For a new proposed relation:

1. name the semantic species on both sides;
2. choose the presentation and relative boundary;
3. write the actual morphism and its variance;
4. expose the cofiber or higher coherence it forgets;
5. attach coefficient, branch, regularity, action, and source guards;
6. test the smallest hostile control;
7. retain every certified path in the global relation complex;
8. promote only the scope reconstructed independently.

> **Freeze evidence, not ontology.**
