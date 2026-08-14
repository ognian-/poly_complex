# Work log — audit-2 definition and theorem ledger

Date: 2026-08-14

Status: complete and independently adversarially reviewed.

This is the first implementation log after `audit-2.md`.  Its purpose is not
to add another invariant.  It repairs the definitions on which works 40--46
depend, preserves minimal counterexamples to every high-severity overclaim,
and makes the allowed theorem wording executable.

## 1. Phase gate and review campaign

Three independent review tracks were run before implementation:

1. semantic/geometric: move defects, one-seed BFS scope, carriers and
   Orlik--Solomon data;
2. rewrite/braid: actual rewrite cells, FDT/contractibility boundaries,
   Reidemeister terminology and arity-changing braid maps; and
3. state-sum/classification: the work-36 scheme, rank-two associator scope,
   tetrahedral symmetry and work-38's purported projection.

Their findings were converted into deterministic regressions before any
historical claim was retained.  A second review of the combined implementation
then certified the corrected tree; its disposition is recorded in Section 7.

The human-readable coverage map is `audit-2-coverage.md`.  The parallel
machine-readable object is `theorem-ledger.json`.  Every machine record has a
stable identifier, status, mathematical object, hypotheses, quantifiers,
scope, evidence and permitted wording.  Exp54 rejects missing fields,
duplicate identifiers, unknown statuses and missing headline records.

## 2. Three exact move semantics

The source-minus-target defect remains

`D(e : K -> L) = Phi(K) - Phi(L)`.

`apoly/semantics.py` now gives separate types for:

| notion | exact condition |
|---|---|
| edgewise sound | `D(e) = 0` |
| quotient sound | a supplied exact ideal normal form sends `D(e)` to zero |
| balanced debt | individual path defects may be nonzero, but their ordered sum returns to zero |

For defects `(D1,...,Dr)`, `debt_profile` returns

`(0, D1, D1+D2, ..., D1+...+Dr)`.

Thus the telescope is retained as an identity but no longer promoted to
local soundness.  Exp54 freezes `[x,-x]` as the minimal balanced-debt witness.
Exp46 additionally finds a real path in the stored move graph whose endpoints
have equal `Phi`, whose accumulated debt is zero, and whose individual edge
defects are nonzero.

`BallGraph` now records `scope="seed_component"`, `truncated`,
`search_exhausted` and `ambient_universe_enumerated=False`.  A one-node cap
provides the minimal regression: a within-budget target is absent although the
stored graph is connected.  The queue-exhausted 274-node and 10,485-node
components remain useful finite objects, but their connectedness is no longer
called completeness.  Work 31--34 and exp46--49 carry explicit correction
notices and use “seed component” or “queue exhausted” rather than ambient
enumeration.

## 3. Corrected theorem boundaries

### 3.1 Rewrite theory

The historical `apoly.squier` API is retained so prior experiments reproduce,
but its object is now named honestly:

- edges are undirected endpoint pairs, not rule-and-occurrence-typed rewrite
  steps;
- two-cells are stored closed vertex lists, not pairs of typed parallel paths;
- the higher tower is an ambient simplex on subsets of distinct reduct
  endpoints, not an Anick or polygraphic resolution;
- finite-field Betti numbers do not compute `pi1`, FDT or contractibility; and
- merging distinct two-cells with the same boundary is not homotopy safe
  without an explicit three-cell.

Two minimal mathematical regressions make the logical failures independent of
the implementation.  The alternating group `A5` is nontrivial and perfect, so
`H1=0` does not imply `pi1=1`.  Two disks with the same attaching circle have
a rank-one `H2` kernel, so equal boundaries do not make the disks redundant.

Work 15--20 and the corresponding Lean files now state that their valid chain
identities and cone contractions concern an ambient full simplex.  The Lean
`Squier2Cell` used in work 21 is more permissive than the first draft of this
log recognized: it stores two arbitrary 1-chains with equal boundaries, not
ordered/composable paths.  The new Lean theorem `universalCycleFiller` takes
any cycle as `pathA` against `pathB=0`; `universalCycleFillerO` does the same
in the oriented model.  Hence their degree-one exactness is tautological by
the generator definition, not an FDT theorem.  Separately, the historical
`Squier2Cell` in `Squier.lean` still has no `WalkValid` field; the theorem
`squiertower_contractible : True := trivial` is explicitly documented as
vacuous.  `Capstone.pi0_confluent` remains a correct conditional implication
whose well-foundedness and local-confluence hypotheses are separate
obligations.  The full Lean build succeeds after these documentation-only
formalization corrections.

### 3.2 Braids and arity

The fixed-arity Sage/Garside normal form is retained.  The statement
`sigma_i^2 != 1` is now described correctly as the distinction between the
braid group and its symmetric quotient; Reidemeister I needs twist/framing
data.

The historical generatorwise merge sends the equal `B3` words

`sigma0 sigma1 sigma0 = sigma1 sigma0 sigma1`

to the unequal `B2` words `sigma0` and `sigma0^2`.  Hence neither merge nor
deletion is a braid-group homomorphism, and downstream BF keys are only unsafe
word transformations.  The work-45 stage is assigned to replace them with
typed arity-changing PROP/PROB nodes.

### 3.3 Carriers and CatPhi

The honest carrier APIs are now:

- `has_trivial_reduced_homology`;
- `boundary_has_sphere_homology`;
- `passes_homology_ball_screen`; and
- `passes_homology_3sphere_screen`.

Historical names remain compatibility aliases.  The screens do not compute
links, the fundamental group or a recognition certificate.  Sage's actual
Poincare homology sphere passes the closed screen with `|pi1|=120`; deleting
one tetrahedral facet gives a puncture that passes the ball screen and still
has `|pi1|=120`.  Exp22, exp45 and exp46 now report screen results only.

`CatPhi` is likewise retained as a zero-differential graded table whose Euler
characteristic equals `Phi`.  Exp54 compares `2(+ab)` with
`3(+ab)+1(-ab)`: the two values and Euler characteristics agree, while the
tables and zero-differential homology differ.  It is presentation data, not a
move-invariant categorification.  Explicit chain maps and homotopies are the
work-46 obligation.

## 4. Corrected algebra and classification data

### 4.1 Orlik--Solomon

`apoly.incidence.orlik_solomon` now constructs broken circuits and the
no-broken-circuit basis from the represented circuit matroid.  The exact
vectors are:

- `U(2,3)`: `(1,3,2)`;
- `U(2,4)`: `(1,4,3)`; and
- the actual six-hyperplane `A3` braid arrangement: `(1,6,11,6)`.

Thus `beta1` is not the circuit count.  Exp24 and exp54 reproduce all three
vectors.  Circuit coefficients and the Orlik--Terao layer are intentionally
left to work 40.

### 4.2 Restricted pentagon scheme

The 74 cubics in the binary, unweighted, geometric-`S4`-constant 11-coordinate
ansatz define a zero-dimensional **nonreduced** scheme:

`length(R/I)=113`, `length(R/rad(I))=20`, and `I != rad(I)`.

The 20 primary components have local lengths

`42^1, 15^2, 5^5, 2^4, 1^8`.

The 20 rational points are only the reduced support.  Work 36 and exp51 now
state this restricted scope, and no longer call the primary components
maximal.  The full local Artin/tangent analysis and normalized `1<->4` scheme
are work 42.

### 4.3 Rank-two associator slice

Exp52 exactly solves the normalized pentagon equations for two fixed
multiplicity-free rules, `X^2=1` and `X^2=1+X`.  It recovers the two pointed
cocycles and the Fibonacci/Yang--Lee roots.  Work 37 now says what is absent:
the computation does not derive the exclusion of all rings `X^2=1+nX` and
does not supply rigidity, pivotal, spherical, braided or ribbon data.

### 4.4 Tetrahedral symmetry and the work-38 retraction

`apoly/sixj.py` fixes the convention

`(a,b,c,d,e,f)=(g01,g12,g23,g03,g02,g13)`

with display `{a b e; c d f}` and opposite-edge columns
`(a,c),(b,d),(e,f)`.  The standard tetrahedral action has order 24 and equals
the geometric action induced by vertex permutations.  Exp54 preserves the old
wrong order-12 action as a failing witness and the corrected `(24,24)` result.

Exp53 now performs only a literal coordinate comparison between four selected
raw fixed-gauge `F` tables and the reduced support of the restricted exp51
scheme.  One raw table matches one support point.  No spherical `6j` map,
one-point image theorem, lift obstruction or “19 artifacts” conclusion is
drawn.  Work 38 was rewritten as a concise corrected audit record.

## 5. Reproducible results

Environment A is required for Sage/Singular and the faithful braid normal
form:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
python experiments/exp22_carrier.py
python experiments/exp23_morse.py
python experiments/exp24_incidence.py
python experiments/exp41_genuine_braid.py
python experiments/exp43_braided_frobenius.py
python experiments/exp45_pachner.py
python experiments/exp46_completeness.py
python experiments/exp47_strong_version.py
python experiments/exp48_canonical_labelling.py
python experiments/exp49_symbol_alphabet.py
python experiments/exp51_pentagon_variety.py
python experiments/exp52_fsymb_pentagon.py
python experiments/exp53_spherical_6j_projection.py
python experiments/exp54_definition_ledger.py
```

Focused reproduced summaries at this stage are:

| artifact | result |
|---|---:|
| exp41 fixed-arity genuine braid layer | 32 PASS, 0 FAIL |
| exp43 historical BF word-map reproduction plus invalid-descent control | 20 PASS, 0 FAIL |
| exp45 guarded/local Pachner fixtures | 43 PASS, 0 FAIL |
| exp46 move semantics and one-seed provenance | 27 PASS, 0 FAIL |
| exp47 finite path-size formulas | 17 PASS, 0 FAIL |
| exp48 canonical-label equivalence and budget-7 component | 13 PASS, 0 FAIL |
| exp49 symbolic-alphabet finite search | 19 PASS, 0 FAIL |
| exp51 restricted pentagon scheme | 28 PASS, 0 FAIL |
| exp52 two-rule associator solve | 26 PASS, 0 FAIL |
| exp53 convention/raw-coordinate comparison | 32 PASS, 0 FAIL |
| exp54 definition/theorem ledger | 54 PASS, 0 FAIL |
| Lean project | 8,723 build jobs succeeded; linter warnings only |

Exp22--24 also exit zero with the corrected carrier, presentation-data and OS
wording.  Python compilation, JSON validation and `git diff --check` pass.

## 6. Honest non-results

This stage does not prove ball-move completeness, a polynomial path-size
bound, rewrite confluence/FDT/contractibility, PL recognition, move-invariant
categorification, a classification of all rank-two fusion categories, or a
spherical-state-sum projection.  It supplies the definitions and failing
regressions that prevent later work from accidentally assuming those claims.

The work-39 result is therefore a theorem boundary, not a replacement grand
theorem: every retained result now names its finite object, hypotheses and
evidence.

## 7. Adversarial review and disposition

An independent combined-tree review found eleven actionable groups.  None was
left as an undocumented caveat.

| finding | disposition |
|---|---|
| work-21/23 2-generators fill every cycle by definition | exposed by `universalCycleFiller`/`O`, renamed in Lean prose, frozen in exp54 and the ledger |
| cross-arity braid reindexing still advertised descent/coherence | exp43 gained a Yang--Baxter negative control; exp43/44, `bfrob`, `bfsquier`, and exports now say word-level only |
| compiled and executable comments still promoted confluence, FDT, Anick towers, or contractibility | corrected across `Certs`, `Confluence`, `Generation`, `Capstone`, `SquierComplex`, source modules, and the historical experiments |
| work-35/exp50/Pachner degree-three solve promoted to all degrees | explicitly restricted to total degree at most three; the all-degree obligation is work 41 |
| ledger statuses/evidence/parity were not mechanically closed | added a total Markdown disposition map, exact live headline-ID set, per-ID artifact index, existence checks, and Markdown/JSON parity checks; later stages extend that same set |
| work 10/12/14/22/27 and related earlier logs overstated coherence or universality | prominent correction banners delimit pentagons versus square faces, five joins versus local confluence, genuine cycles versus formal fillers, and presentation braid values |
| older braid modules/experiments claimed a free braided category | retained only fixed-arity Garside facts; presentation-only scope is explicit in modules, work logs, and exp27/41/42 |
| later works were described in the present tense before implementation | changed references to explicit future stage assignments |
| exp49 inferred no new symbolic-alphabet obstruction universally | restricted to two exhausted seed components and one capped probe |
| historical regression totals became stale | preserved them as revision-local counts and recorded the corrected current totals |
| carrier realization prose and exp46 used recognition/vacuous screen wording | renamed as a necessary homology screen; exp46 now checks a nonempty full 1,500-node component and its provenance |

The strengthened executable gate is 54/54, the corrected focused regressions
pass, and the expanded Lean root imports every newer formal module and builds
8,723 jobs.  The final read-only closure pass found one stale `Capstone.lean`
comment group, which was corrected to distinguish five named joins from local
confluence and to keep branching exhaustion and modulo-AC coherence open.
The same reviewer then reread the correction and certified no remaining Work
39 blocker.

## 8. Phase gate

The final closure gate passed, so the coverage ledger marks work 39 complete
and independently reviewed.  Work 40's isolated implementation was allowed to
run in parallel with this review campaign and was integrated only after its
own review gate.  Its scope is the first constructive opportunity portfolio
from audit 2: universal face valuation, exact defect cochains and
semantic-debt height, coefficient-sensitive circuit/Orlik--Terao invariants,
and the signed-signature toric map with Markov/Graver macro-moves.
