# Work 68 — Detour-1 terminology, source, and comparison-contract gate

Status: complete and independently reviewed.

This Work opens the bounded Detour-1 campaign without promoting any proposed
cross-lane analogy.  It gives every object a type, every numerical tuple an
explicit coordinate order, every imported theorem a version-qualified primary
source, and every allowed comparison a relation kind.  It also migrates the
live theorem ledger so the completed 70-record Audit-3 snapshot remains exact
while eleven Detour-1 records are added visibly.

Artifacts:

- `apoly/detour_dictionary.py` — pure-Python immutable object, source,
  relation, and Work-68--78 stage contracts;
- `experiments/exp83_detour_contracts.py` — deterministic exact and
  adversarial contract gate;
- `detour-1.md` — implementation specification;
- `detour-1-coverage.md` — cumulative live parity and Detour stage gates;
- `theorem-ledger.json` — the 70 frozen historical plus eleven Detour records;
- this Work log.

No source theorem is reproved here.  Imported statements are hypotheses with
their source and nonclaim stored.  The finite polygon, GKZ, and Work-65
certificates are independently replayed through project code.

## 1. The typed object boundary

The dictionary contains 23 distinct objects and refuses to infer a relation
from equal counts.  The load-bearing distinctions are:

| object | exact Work-68 data |
|---|---|
| labelled hexagon triangulations | finite set of size 14 |
| hexagon flip graph | 14 vertices, 21 edges, degree three |
| Work-55 primal GKZ associahedron | dimension 3; `(vertices,edges,facets)=(14,21,9)`; six pentagons and three squares |
| its normal/secondary fan | 9 rays, 21 two-cones, 14 maximal cones |
| type-`A3` cluster complex | simplicial 2-sphere with `(vertices,edges,triangles)=(9,21,14)` |
| type-`A3` exchange graph | 14 clusters and 21 mutations |
| reduced positive tropical `Gr(2,6)` | intrinsic dimension 3 and 14 maximal planar-tree cones |
| reduced full tropical `Gr(2,6)` | intrinsic dimension 3, link `(25,105,105)`, and 105 maximal labelled-tree cones |
| full Pluecker Groebner fan | 15 weight coordinates, lineality 6, quotient ambient dimension 9 |
| one real `Mbar_(0,6)` chamber | a 3-cell with the associahedral face poset; `K5` in Devadoss's convention |
| whole `Mbar_(0,6)(R)` | 60 chamber closures with boundary identifications |
| one real `Mbar_(0,5)` chamber | a pentagon; `K4` in Devadoss's convention |
| whole `Mbar_(0,5)(R)` | 12 pentagonal chambers |
| Work-65 base | complex `M_(0,4)=P1-{0,1,infinity}` with rank-two Legendre `H1` fiber |
| fixed four-punctured surface | a topological surface, not the Work-65 parameter curve |
| fixed-surface `PGL2` X-moduli | dimension-six framed-local-system/cluster X-space, not the dimension-one cross-ratio base |

The tuple `(9,21,14)` is therefore not banned globally.  It is the correct
f-vector of the dual simplicial cluster boundary.  It is rejected only when
attached to the primal Work-55 polytope, whose ordered f-vector is
`(14,21,9)`.

`DimensionSpec` separately stores ambient coordinate dimension, lineality,
reduced ambient dimension, intrinsic fan dimension, and link dimension.  This
prevents the three-dimensional tropical subfan from being renamed as the
nine-dimensional quotient ambient Groebner fan.

## 2. Source manifest and imported boundaries

Sixteen primary-source pins are stored with exact versions and locators.  The
initial thirteen were frozen at Work 68; Works 76--77 resolved the one
deferred source obligation by adding the final three versioned pins.

| pin | imported statement used here |
|---|---|
| Billera--Filliman--Sturmfels, DOI `10.1016/0001-8708(90)90077-Z` | dimension and regular-triangulation vertices of secondary polytopes |
| Fomin--Zelevinsky, `math/0208229v2` | exchange graph, generalized-associahedron duality, and type-A polygon diagonals |
| Fomin--Zelevinsky, `hep-th/0111053v1` | type-A Stasheff face structure |
| Speyer--Sturmfels, `math/0304218v3` | full tropical `Gr(2,n)` as tree space and the `n=6` link counts |
| Speyer--Williams, `math/0312297v1` | positive tropical `Gr(2,n)` as the associahedral fan and its Groebner-subfan status |
| Kapranov, `alg-geom/9210002v1` | index-preserving `Gr(2,n)//H ~= Mbar_(0,n)` Chow quotient |
| Devadoss, `math/9807010v2` | chamber face posets, source-specific `K` indexing, and real chamber counts |
| Fomin--Shapiro--Thurston, `math/0608367v3` | fixed punctured-surface cluster combinatorics as a distinct object |
| Fock--Goncharov, `math/0311149v4` | fixed-surface framed-local-system X-moduli and positive cluster atlases |
| Squier--Otto--Kobayashi, DOI `10.1016/0304-3975(94)90175-9` | homotopy bases and FDT under convergent/finite hypotheses |
| Dupont--Malbos, `1810.08184v3` | coherent confluence and completion modulo with explicit square/normalization hypotheses |
| Fiorini--Kaibel--Pashkovich--Theis, `1111.0444v2` | slack nonnegative rank, extension complexity, and `xc(cube_d)=2d` |
| Lipshitz--Sarkar, `1112.3932v6` | the framed-flow-category Khovanov spectrum and its precise input boundary |
| Rowell--Stong--Wang, `0712.1377v4` | rank-two modular forms and the fixed semion/Fibonacci/Yang--Lee source data |
| Proudfoot--Speyer, `math/0410069v2` | circuit-polynomial/NBC degeneration and reciprocal-plane Hilbert boundary |
| Adiprasito--Huh--Katz, `1511.02888v2` | matroid Chow Poincare duality and Hard Lefschetz/Hodge--Riemann boundary |

Kapranov's theorem is stored with its dependency on the separate
Veronese-curves result visible.  The source pin does not identify the Work-55
GKZ polytope with the Chow quotient.  The one source obligation deliberately
left at Work 68 never supported a relation.  Work 77 has now resolved it with
separate Proudfoot--Speyer and Adiprasito--Huh--Katz pins; Work 76 likewise
records its Rowell--Stong--Wang comparison boundary.

## 3. Allowed and rejected comparison edges

The 17 dictionary relations use only the following explicit kinds:

```text
bijection,
graph isomorphism,
face-poset isomorphism or anti-isomorphism,
combinatorial fan equivalence,
subfan,
imported algebraic isomorphism,
open-subspace isomorphism,
planned comparison,
strict distinction.
```

Every endpoint also carries a typed view: whole object, vertex set,
one-skeleton, face poset, or boundary face poset.  Thus a graph-isomorphism
claim cannot type-check between two moduli spaces, and a finite-set/polytope
bijection must explicitly target the polytope's vertex set.  Comparisons that
join an imported abstract associahedral theorem to the particular Work-55
realization carry composite imported-and-replayed evidence rather than source
authority alone.

The exact positive statements are intentionally narrow:

- triangulations index GKZ vertices;
- flips form the GKZ one-skeleton and the type-`A3` exchange graph;
- the cluster complex is face-poset dual to the primal associahedron;
- the positive tropical fan and the GKZ normal fan are combinatorially
  equivalent, without a coordinate-linear fan map;
- positive and full tropical fans are subfans of the full Pluecker Groebner
  fan;
- the positive tropical fan is a strict subfan of the full tropical fan;
- one real `Mbar_(0,6)` chamber has the associahedral face poset;
- Kapranov identifies the complex index-six Chow quotient with complex
  `Mbar_(0,6)`;
- Work 65 replays the open index-four cross-ratio quotient.

The open and compact forgetful maps from six to four markings were obligations
left to Work 71 at this stage.  Work 71 subsequently constructed and reviewed
all fifteen retain-four maps while keeping their source and target
fields/loci separate.  In particular, no GKZ coordinate is fed to a
cross-ratio formula and no complex `F2` monodromy is inferred from one
contractible real chamber.

## 4. Exact project replay

Experiment 83 independently checks:

- all 14 recursively enumerated triangulations and 21 flips;
- a second diagonal-set enumeration giving 9 mutable diagonals, 21 compatible
  pairs, and 14 maximal triples;
- exact Sage/QQ GKZ dimension three, augmented f-vector
  `(1,14,21,9,1)`, 21-edge one-skeleton, and facet-size multiset
  `Counter({5:6,4:3})`;
- the Work-65 quotient certificate, its three projective punctures, and its
  ordered `F2` presentation;
- all immutable source/object/relation/stage contracts and the frozen
  dictionary digest.

The experiment also forges every principal conflation: primal/dual f-vector
swaps, six total facets, positive/full tropical cone swaps, a one-chamber
whole real moduli space, a rank-one Work-65 fiber, fan equality in place of
combinatorial equivalence, Kapranov index six mapping to `M_(0,4)`, a
  fixed-surface X-moduli identification, an unresolved source obligation,
count-only endpoints, duplicate IDs, and a noncontiguous Work manifest.  All
fail closed.

## 5. Historical and live ledger parity

`audit-3-coverage.md` remains the immutable human snapshot of the exact 70
records and 21 independently reviewed stages completed at Work 67.  At the
Work-68 migration point, the machine ledger stored:

```text
audit3_completed_after_work = 67,
updated_after_work = 68,
70 historical records + 11 Detour records = 81 records.
```

Historical Audit-3 auditors filter the cumulative ledger through the exact 70
snapshot identifiers and continue to require their exact statuses, evidence,
artifact entries, Work logs, and stage gates.  A SHA-256 digest freezes the
complete 70-record, artifact-index, and ordered human-row payload; this is not
merely a cardinality lower bound or identifier digest.  `detour-1-coverage.md`
is the cumulative 81-row parity surface, updated through Work 78 by the final
capstone.  Work 68 remains `definition/corrected`; those later dispositions
do not invalidate this frozen Work-68 gate.

## 6. Reproduction

Run in Environment A:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-work68-pycache \
  python experiments/exp83_detour_contracts.py
```

The proportional historical regression set is:

```bash
python experiments/exp25_secondary.py
python experiments/exp54_definition_ledger.py
python experiments/exp62_contracts.py
python experiments/exp68_defect_resolution.py
python experiments/exp70_secondary_persistence.py
python experiments/exp80_realization_monodromy.py
python experiments/exp82_uapoly_capstone.py
```

The final Work-68 gate is `80 PASS, 0 FAIL`.  The historical regressions pass
with `exp54=56`, `exp62=56`, and `exp82=80` fail-fast checks; the polygon,
defect-resolution, secondary-polytope, and realization-monodromy suites also
complete successfully.

## 7. Exact nonclaims

Work 68 does not prove:

- a coordinate-linear isomorphism between the GKZ and positive tropical fans;
- that the 14 positive cones are all tropical or all Groebner initial ideals;
- that the Work-55 polytope is Kapranov's Chow quotient;
- that the whole real moduli space is one associahedron;
- that `M_(0,4)` is a local-system moduli space on a fixed four-punctured
  surface;
- a forgetful-map interaction with Work-55 potentials or Work-65 monodromy;
- an associahedral comparison-gap invariant, adjacent-`n` family, coherent
  square, FI module, EF/PIT reduction, spatial refinement, KZ bridge, or
  matroid-Hodge theorem;
- or any progress on global geometric-kernel completeness.

## 8. Independent adversarial review

The pre-implementation source audit found and repaired four issues before the
gate was written:

1. `(9,21,14)` is valid for the polar/cluster boundary and must not be banned
   without an object tag;
2. the positive and full tropical fans have 14 and 105 maximal cones, while
   the complete quotient ambient Groebner fan has dimension nine;
3. Kapranov preserves `n`, and the Chow target is complex `Mbar_(0,6)`, not
   Work-65 `M_(0,4)` or the real locus;
4. a viable Work-71 monodromy comparison must use the complex open forgetful
   map, since one real chamber maps into one real interval.

Two independent read-only post-implementation reviewers then ran the gate and
all seven proportional regressions and injected malformed records.  They found
that the first implementation underconstrained several fields even though its
68 checks passed.  The repair round:

1. brought the deferred Work-77 source obligation into the count and canonical
   digest;
2. added typed endpoint views and signature validation, exact required-manifest
   locking, and redundant-count consistency;
3. introduced the actual fixed-surface `PGL2` X-moduli object instead of
   rejecting the trivial parameter-curve/surface equality;
4. added the five missing primary pins, the positive-to-full tropical subfan,
   complete Speyer--Sturmfels/Kapranov locators, and composite project evidence
   for comparisons targeting the specific Work-55 polytope;
5. made the cumulative ledger require 81 unique rows while allowing later
   Works to advance; and
6. froze the full historical Audit-3 payload, not only its 70 identifiers.

The repaired gate passes 80 checks.  Both reviewers re-audited the changes and
returned sign-off; no mathematical, source, type, parity, or reproducibility
finding remained.  The review changed contracts and documentation but did not
promote any proposed bridge to a theorem.
