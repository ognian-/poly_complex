# Work 2-34 — Orbit-quotiented graded overlap diamonds

Status: complete.  Thirty-third implementation chunk of the lineage-2
charter (`work2-1.md` paths **P4**, **P6** and **P12(v)**; execution of the
recommendation in `work2-33.md` §9).  The complete declared one-residual-step
search on all 37,071 overlapping forward root pairs was implemented,
enumerated, closed over every semantic-label orbit member, independently
reviewed and logged here.  One additive ledger row was inserted
(`homology.graded-overlap-diamonds`, now 139 records); all 138 prior records
and artifact mappings remain value-identical to `git HEAD`.

Date: 2026-08-22

Artifacts:

- `apoly/graded_overlap_diamonds.py` — exact torus automorphisms, overlap
  orbit inventory, complete birth-aware residual menus, labelled endpoint
  maps, representative templates, semantic-member closure, sixteen-residual
  graded lifts, homological interaction stream and anti-forgery seals;
- `experiments/exp233_graded_overlap_diamonds.py` — deterministic fail-fast
  experiment (§A–§G, 41 gates, digest
  `423e62436821c5a8f5cbfdeca0c3a58cb8d8ff7f1d3e4ce6dd3642a28df10adf`);
- `experiments/review233_probe.py` — independent read-only attack (six
  findings, §7);
- `work2-34.md` (this log);
- `theorem-ledger.json` — append-only insertion of the computed row.

---

## 0. Executed scope and one necessary refinement

Work 2-33 partitioned all `C(315,2)=49,455` unordered forward root pairs:

```text
support-disjoint, already squared       12,384
overlapping, passed to this work         37,071
```

This work executes its recommended bounded overlap layer exactly:

1. quotient the 37,071 overlaps by torus geometry, root move kind and stellar
   payload before search;
2. after each first root move, enumerate every legal `1-3` (all sixteen
   labels), `2-2` and `3-1` residual whose old support lies in the union of
   the root supports and whose non-old support uses only recorded births;
3. take exactly one residual on each branch;
4. admit only guarded branches with an old-identity-fixing, label-preserving
   endpoint isomorphism, allowing birth permutation;
5. close each representative result over every orbit member, recomputing its
   actual nonsymmetric old labels;
6. lift all admitted diamonds over sixteen graded residuals and interact
   them with all 45 degree-correct homological rules.

One refinement was necessary and is part of the declared stopping rule:
**immediate root returns are excluded**.  The primitive arithmetic moves are
reversible.  If `A;A^-1` and `B;B^-1` were permitted as residual resolutions,
every peak would join vacuously back at the source and the search would say
nothing about local coherence.  Equivalently, this is the depth-one
non-backtracking cut.  No longer return or adjacent backtrack is present at
this depth.

The exact finite boundary is therefore:

```text
one named 3x3 torus root
315 forward root descriptors
37,071 overlapping unordered pairs
one residual move on each branch
old support inside the root-support union
first-branch births only
immediate source returns excluded
```

## 1. Exact geometric quotient without false label symmetry

The frozen unlabelled triangulated torus has exactly 108 affine simplicial
automorphisms.  They are generated constructively by all invertible affine
maps of the `3 x 3` vertex grid and screened against the complete face set.
Acting on root descriptors, while retaining stellar payloads and move kinds,
gives 615 overlap orbits:

| orbit size | orbit count | represented pairs |
|---:|---:|---:|
| 18 | 120 | 2,160 |
| 27 | 35 | 945 |
| 54 | 291 | 15,714 |
| 108 | 169 | 18,252 |
| **total** | **615** | **37,071** |

The representative kinds are:

| root kind | orbits |
|---|---:|
| `1-3 / 1-3` | 528 |
| `1-3 / 2-2` | 80 |
| `2-2 / 2-2` | 7 |

This quotient is geometric, not a declaration that the nine old semantic
labels are symmetric: those labels are pairwise distinct.  Every promoted
template is therefore transported and replayed on every one of its actual
members.  Old vertex identities are fixed in endpoint maps, only births may
permute, and all actual branch defects and `Phi_M` nodes are recomputed after
transport.  The quotient saves search; it does not erase semantic data.

## 2. Complete residual menus and endpoint admission

For a first branch `K -> K_A`, the menu generator reads the actual target
carrier.  It proposes:

- all of its triangular faces with each of the sixteen new payloads;
- all of its edges for a guarded flip;
- all of its vertices for a guarded removal.

Each proposal is screened by the exact old/born support predicate, then by
the local move guards.  Endpoints are canonically keyed under permutations of
born vertices while every surviving old vertex remains named.  There are 177
distinct cached `(first root, union footprint)` menus.

Two branch candidates match only when their canonical labelled endpoint keys
agree.  Admission then reconstructs an explicit bijection and checks the full
face set and every label.  `Phi_M`, the XOR-total defect and the complete
Poincare-dual transport must all agree.  No defect or curvature value is used
to select a path.

Representative search gives:

| representative outcome | orbit count |
|---|---:|
| no admitted depth-one template | 138 |
| exactly one template | 461 |
| exactly two templates | 16 |
| **resolved orbits / templates** | **477 / 493** |

The 493 representative template kinds are:

| root kind -> residual kind | templates |
|---|---:|
| `1-3/1-3 -> 1-3/1-3` | 408 |
| `1-3/1-3 -> 2-2/2-2` | 16 |
| `1-3/2-2 -> 2-2/1-3` | 64 |
| `2-2/2-2 -> 2-2/2-2` | 5 |

No `3-1` template remains after the non-backtracking screen.  Legal removals
are still enumerated in the complete branch menus; at this depth their
endpoint matches are precisely the vacuous root returns that the declared
cut excludes.

## 3. Closure over every semantic member

Every representative template was reconstructed on every member of its
geometric orbit.  The weighted result is:

| overlap-pair outcome | pairs |
|---|---:|
| at least one admitted diamond | 33,966 |
| unresolved in this cut | 3,105 |
| **all overlapping pairs** | **37,071** |

The sixteen doubly resolved orbits add 432 second diamonds, hence 34,398
retained member-diamond rows:

| root kind -> residual kind | member diamonds |
|---|---:|
| `1-3/1-3 -> 1-3/1-3` | 27,648 |
| `1-3/1-3 -> 2-2/2-2` | 432 |
| `1-3/2-2 -> 2-2/1-3` | 6,048 |
| `2-2/2-2 -> 2-2/2-2` | 270 |

Endpoint maps split as 6,750 literal identities and 27,648 nonidentity birth
permutations.  Every one of the sixteen torus-ring total defects occurs.  The
orbit-row and semantic-member digests are respectively

```text
c44cba67c22b51a1510758aeb9fe076243ad4f68e80d2f57489fe0c4a7f053e8
ae00e177670cad7deff0efc6160dcf1c409d5c52df14d8795184a36ca8646429
```

Together with Work 2-33, the rooted forward-pair coverage is now

```text
12,384 support-disjoint squares + 33,966 overlap diamonds
  = 46,350 / 49,455 root pairs = 93.72%.
```

The remaining 3,105 pairs are positive inputs for a deeper search, not
counterexamples.

## 4. Complete graded lifts

Each of the 493 representative templates retains all sixteen explicit
`OverlapResidualWitness` objects:

```text
493 x 16 = 7,888 representative witnesses.
```

For every semantic member, all sixteen lifts are reconstructed and sealed in
its lift digest:

```text
34,398 x 16 = 550,368 member lifts.
```

Each branch translates the canonical source graded cycle by the complete PD
of its two measured move defects.  Equal total defects make the branch
endpoints literally equal as typed `C2 direct-sum C1 direct-sum C0` masks.
The measured normalization profile is again

```text
degree-zero nonidentity edge histories   0
degree-one nonidentity face histories    0
degree-two nonliteral comparisons        0
```

This is a consequence of exact endpoint/defect agreement plus Work 2-33's
path theorem.  It does not supply arithmetic endpoint joins by itself.

## 5. Homological interactions

Every member diamond was interacted with every graded residual and every
homological rule:

```text
34,398 diamonds x 16 residuals x (27 degree-zero + 18 degree-one rules)
  = 24,766,560 rows.
```

The degree profile is:

| homological degree | rows |
|---:|---:|
| 0 | 14,859,936 |
| 1 | 9,906,624 |

All 24,766,560 join at raw chain level and preserve the residual at the
source, both first-move nodes and the endpoint.  Every row enters interaction
digest
`38965c9c1da114228be593eddf56f67a9f5b8659e4505d689f254a338b7b9b46`.

## 6. Replay, performance and security decisions

1. **Representative search uses public guarded constructors.**  Every legal
   representative menu candidate is built by `stellar_subdivide`,
   `edge_flip` or `vertex_remove`; endpoints and defects come from the
   resulting certificates.
2. **Orbit closure repeats the construction half exactly.**  The closure has
   68,796 distinct transported residual branches, so constructor memoization
   cannot help.  It repeats the same local guards, rebuilds the complete
   closed carrier, recomputes the changed local face contribution to `Phi_M`,
   creates the common sealed move certificate, and omits only the public
   constructor's redundant reconstruction of the certificate just created.
   Experiment 233 cross-checks both surviving residual kinds against the
   public constructors; review 233 independently repeats all branches and
   performs full-`Phi_M` spot replays on every resolved orbit.
3. **Old provenance is rigid.**  Endpoint keys/maps fix every surviving old
   id; births alone are permuted.  Thus an unlabelled automorphism cannot
   silently rename the pairwise-distinct root semantics.
4. **No formula selects diamonds.**  Legal residuals and labelled endpoint
   equality select; defects, `Phi_M`, PD transport and residual preservation
   are replay screens.
5. **Retain witnesses where diagnostic, stream products.**  Representative
   witnesses and all member rows remain explicit.  Member lift families and
   24.8-million interaction rows are deterministically replayed into digests
   rather than retained as millions of objects.
6. **Fail closed.**  Parent seals, row seals, branch descriptors, endpoint
   maps, defects, transports, lift digests and complete census digests replay.
   Re-sealed semantic forgeries are rejected by reconstruction.

## 7. Validation and independent review

Experiment 233 passes 41 gates.  The gates pin both predecessor digests,
recount the automorphism quotient and every overlap member, check complete
menu/search profiles, all representative/member seals, exact endpoint maps,
defect telescoping, all lifts, both public-constructor cross-checks, every
interaction count/digest, re-sealed forgeries, dependencies, nonclaims,
pyflakes and the final certificate seal.

Its complete certificate digest is

```text
423e62436821c5a8f5cbfdeca0c3a58cb8d8ff7f1d3e4ce6dd3642a28df10adf
```

`experiments/review233_probe.py` produced six findings:

| id | independent finding | disposition |
|---|---|---|
| R1 | rebuilt all 108 affine automorphisms and all 615/37,071 orbit members without the module inventory | recorded |
| R2 | regenerated every representative residual menu through public guarded constructors and recovered all 493 joins | recorded |
| R3 | reconstructed all 34,398 semantic member diamonds and performed full-`Phi_M` spot replays on every resolved orbit | recorded |
| R4 | independently rebuilt all 550,368 member lift digests | recorded |
| R5 | recomputed all 24,766,560 interactions and their exact digest with raw masks | recorded |
| R6 | rejected a re-sealed telescope forgery and confirmed dependency/nonclaim boundaries | recorded |

Immediate predecessor Experiments 232 and 231 also pass unchanged in the
activated `apoly` environment, with their frozen digests
`a6548fc1f5274f057a9e650b35d9d40936860bd3c3b7ec4d5e2bb9742ac71784`
and `c58f6e3727e207afbb1b73f344a0e3468bddab131d75abd17cc1ac8305f6c694`.

## 8. What this says about a global theorem

This work provides genuine evidence for a global theory, but not the theorem
itself.

The strongest new evidence is structural:

1. **Most overlaps are shallow.**  The disjoint and one-residual layers now
   join 46,350 of 49,455 rooted forward pairs, or 93.72%, with strict labelled
   endpoints rather than only equal invariants.
2. **The graded layer is functorial once arithmetic joins exist.**  All
   550,368 lifts and all 24,766,560 homological interactions join.  No new
   obstruction appears in degree zero, one or two.  This strongly suggests
   that a future coherence theorem should separate an arithmetic endpoint
   theorem from a formal PD-transport lifting theorem.
3. **Geometric orbit search can coexist with rigid semantics.**  Quotienting
   topology before search is safe provided every semantic member is replayed
   and old provenance is fixed.  That is a plausible finite-local template
   for larger carriers.
4. **Reversibility changes the right theorem shape.**  Immediate inverses
   would trivialize local joining.  Without a well-founded orientation, the
   natural target is coherent groupoid/Squier completion modulo explicit
   backtracks, not a terminating normal-form theorem.

Three obligations still block a global statement: the 3,105 bounded misses,
critical pairs at deeper carriers rather than only the frozen root, and a
completeness argument showing that the chosen 2-cells and higher relations
generate all path coherence.  Termination would additionally require a new
orientation or measure; none is present here.

## 9. Nonclaims

- The 3,105 unresolved pairs are unresolved only at one residual step, in the
  root-support union, with immediate source returns excluded.  They may join
  at greater depth or broader support; no nonconfluence is inferred.
- The 46,350 joined pairs do not establish root-local confluence because the
  remaining pairs are open, and root-local confluence would still not imply
  global confluence on deeper carriers.
- Only forward root descriptors are paired.  Inverse-root critical pairs and
  arbitrary descendant-carrier peaks are outside the cut.
- Primitive arithmetic moves remain reversible and unoriented.  There is no
  termination, normal form, completion, Church-Rosser or global confluence
  theorem.
- The graded lift transports the measured non-invariant `Phi_M` defect; it
  does not repair `Phi_M` or make it move-invariant.
- This is the named torus over `F_2`.  It neither merges with nor supersedes
  the integral bounded coherence of Works 2-23--2-30.
- No other-manifold, cover, embedding, dimension-3, `Phi`-recovery or
  succinctness claim is made.

## 10. Recommended next scope

The next logical cut is the **depth-two escalation of exactly the 3,105
bounded misses**, still orbit-first and still on the same graded `F_2`
interface:

1. quotient the 3,105 pairs into their 138 already sealed unresolved orbits
   and classify their root/residual guard profiles;
2. search residual paths of depth at most two on each branch in two explicit
   tiers: the existing root-support union first, then the closed source
   one-ring only after an exact-tier miss;
3. exclude source returns and adjacent backtracks, retain every first-meeting
   labelled endpoint orbit and publish every remaining miss without a
   nonconfluence inference;
4. replay every promoted witness on all semantic-label orbit members and lift
   it over all sixteen residuals;
5. interact the new polygons with the 45 homological rules and classify the
   resulting path cycles/higher relations instead of assuming that the new
   2-cells are coherently complete.

That scope directly tests whether the remaining 6.28% share the shallow
depth-two behavior seen in the separate integral lineage, while preserving a
strict stopping rule.  Even a zero remaining root census would still require
deeper-carrier critical-pair and higher-coherence arguments before a global
theorem.
