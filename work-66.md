# Work 66 — exact minimal geometry, Newton/tropical data, and circuit complexity

Status: implementation and independent adversarial review complete
(2026-08-14).  Disposition: accept the parametric separation and the complete
frozen finite classifications at the exact scopes below.  The reviewer did
not edit the shared ledger, Audit-3 coverage record, or global Lean aggregator.

This work executes the bounded Audit-3 cut for theory Sections 25.4, 25.5,
and 25.11.  It proves one parametric flat-face/circuit separation, computes
the corresponding Newton and tropical data exactly, and exhausts one complete
finite geometry/Morse panel.  It does not edit the shared theorem ledger,
Audit-3 coverage table, `exp62`, or the global Lean aggregator.

Owned artifacts are:

- `apoly/complexity.py` — the parametric family, shared DAGs, frozen carrier
  metrics, semantic-fibre Pareto classification, and Morse/circuit panel;
- narrow exact additions to `apoly/newton.py` and `apoly/morse.py`;
- `env-lean/EnvLean/CarrierSignature.lean` — the genuine coefficient-count
  theorem and displayed linear DAG bound;
- `experiments/exp81_geometry_complexity.py` — 62 deterministic fail-fast
  checks, including complete and reverse matching recounts;
- this work record.

## 1. The parametric family and the literal-face theorem

Fix

```text
p_n = product_(i=0)^(n-1) (1+x_i).
```

Distributivity expands this product as one distinct squarefree monomial for
every subset of `{0,...,n-1}`.  Every coefficient is `+1`, so

```text
support size = coefficient l1 = 2^n.
```

In the literal signed-monomial face-sum model, let `positive(S)` and
`negative(S)` count active faces carrying the subset monomial `S`.  If the
coefficient is one, then

```text
positive(S) - negative(S) = 1,
1 <= positive(S) + negative(S).
```

Summing this inequality over all `2^n` subsets proves that every literal
presentation has at least `2^n` active faces.  One positive face per subset
attains equality.

`CarrierSignature.lean` formalizes exactly this argument.  Its
`FlatLiteralSignature` includes `otherActive`, the number of active faces on
monomials outside the squarefree target support, so those faces cannot be
silently discarded from the lower bound.  The compiled theorem surface is:

```text
product_one_add_expansion
cubeCoefficientL1_eq_two_pow
coefficientL1_le_activeFaces
cube_activeFaces_lower_bound
expandedSignature_activeFaces
sharedDAGSize_exact
sharedDAGSize_lt_two_pow
flat_face_vs_shared_dag
flat_face_strict_gap
sharedDAGSize_lt_activeFaces
```

The product expansion holds in every commutative semiring.  The signed count
is over integers.  There is no `axiom`, `sorry`, theorem ending in `True`, or
quarantined compatibility marker in the file.
The strict-gap theorem proves `sharedDAGSize n < 2^n` for every `n>=3` and
combines it with the literal active-face lower bound.  The final theorem states
the resulting strict inequality against `activeFaces` directly.

## 2. The concrete linear shared/factored DAG

The displayed binary DAG uses one shared constant-`1` leaf, one variable leaf
per coordinate, `n` binary additions to make the factors, and `n-1` binary
multiplications to combine them.  Thus, for `n>0`,

```text
operation size = n + (n-1) = 2n-1,
reachable nodes = 3n.
```

If the shared constant fan-out is made explicit through copy nodes, the
operation size is `3n-2`, still linear.  This is a concrete circuit upper
bound; no circuit-minimality theorem is claimed.

The exact experiment rows are:

| `n` | literal active minimum / support | factored operations | explicit-copy operations | expanded operations | normal-fan cones |
|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 1 | 1 | 2 | 3 |
| 2 | 4 | 3 | 4 | 4 | 9 |
| 3 | 8 | 5 | 7 | 8 | 27 |
| 4 | 16 | 7 | 10 | 16 | 81 |
| 5 | 32 | 9 | 13 | 32 | 243 |
| 6 | 64 | 11 | 16 | 64 | 729 |
| 7 | 128 | 13 | 19 | 128 | 2,187 |
| 8 | 256 | 15 | 22 | 256 | 6,561 |

At `n=0`, `p_0=1`, the literal minimum is one and the factored circuit is a
constant leaf with zero operation nodes.

## 3. Exact Newton cube, widths, tropical polynomial, and fan

The exponent support is literally

```text
{0,1}^n,
```

and every support point is a vertex.  Therefore

```text
Newt(p_n) = [0,1]^n
          = [0,e_0] + ... + [0,e_(n-1)].
```

`apoly.newton` reconstructs this Minkowski sum by exact lattice hulls.  Its
coordinate lattice widths are all one, and in an arbitrary integral covector
`u` the exact width is

```text
width_u([0,1]^n) = sum_i |u_i|.
```

With trivial coefficient valuation, the tropical polynomial is

```text
trop(p_n)(w)
  = min_(alpha in {0,1}^n) <alpha,w>
  = sum_i min(0,w_i).
```

The implementation stores all `2^n` linear terms and evaluates them over exact
rationals.  It also records the factorized formula as `n` one-coordinate
summands.  The complete minimum-convention normal fan has `3^n` cones, one for
each coordinate state “fixed at zero / free / fixed at one,” and `2^n`
maximal cones.  Experiment 81 checks every cone of the three-cube against its
exact tropical active face and the complete face-count distribution of the
four-cube.

These quantities see different things:

| quantity | what it sees on `p_n` |
|---|---|
| coefficient `l1`, support size, tropical term list | the `2^n` expanded monomials |
| Newton vertex count, maximal normal cones | the same `2^n` extreme support points for this family |
| complete normal fan | all `3^n` cube faces/cones |
| coordinate widths | only the cube geometry; every width is one |
| displayed Minkowski decomposition | `n` coordinate segment summands, hence a compatible factorization |
| factorized tropical formula | `n` min-summands |
| shared/factored DAG | `2n-1` operation nodes and the actual syntax/fan-out |

The Newton polytope itself does not remember whether the input syntax was
expanded or factored.  A displayed Minkowski decomposition permits a
factorization but does not prove that a chosen polynomial factorization or
circuit is minimal.  The unit triangle is retained as an indecomposable
Newton control, while deleting one coordinate segment from the cube
decomposition fails exact reconstruction.

Work 66 also repairs one support seam in the Work-47 Newton contract: an
explicit zero coefficient in a signed-signature dictionary no longer creates
a spurious Newton/tropical support point or ambient variable.  Signature
coefficients must be exact integers; floats and Booleans fail closed.

## 4. Frozen finite geometry problem

The finite problem is exactly the complete Work-62 universe:

```text
declared used-vertex counts n = {4,5},
four unlabelled B3 carriers,
1,470 labelled isomorphism classes,
298 exact Phi fibres,
digest 601c3a79e5201b9c5e19419315a9059512c07d2e7ec736b2c14fd10af37d1073.
```

For each labelled presentation, Work 66 defines:

- `total_faces`: all distinct two-dimensional simplices of the full carrier,
  including interior triangles;
- `vertices`: the full carrier `f0`;
- `zero_scaffolding`: boundary triangles whose literal vertex product is zero
  because at least one vertex has label `0`;
- `maximum_face_valence`: the maximum number of vertices of a two-face, equal
  to three throughout this simplicial panel;
- `cell_counts=(f0,f1,f2,f3)`: all nonempty carrier simplices.

Maximum vertex degree in the full one-skeleton is separately recorded as a
diagnostic (three on the tetrahedron rows and four on the other 1,400 rows),
but it is not substituted for the theory's face-valence coordinate.
Cancellation between nonzero faces is not zero scaffolding.  Every record
satisfies

```text
active boundary faces + zero scaffolding = boundary triangles,
coefficient l1 <= active boundary faces.
```

The four carrier rows are:

| tetrahedra | vertices | boundary triangles | `(f0,f1,f2,f3)` | total faces | maximum face valence |
|---:|---:|---:|---:|---:|---:|
| 1 | 4 | 4 | `(4,6,4,1)` | 4 | 3 |
| 2 | 5 | 6 | `(5,9,7,2)` | 7 | 3 |
| 3 | 5 | 6 | `(5,10,9,3)` | 9 | 3 |
| 4 | 5 | 4 | `(5,10,10,4)` | 10 | 3 |

## 5. Exact semantic-fibre Pareto classification

Only presentations with the same exact sparse `Phi` key compete.  The Pareto
vector is the declared eight-coordinate tuple

```text
(total faces, vertices, zero scaffolding, maximum face valence,
 f0, f1, f2, f3).
```

The repetitions `vertices=f0` and `total faces=f2` are retained deliberately:
they make the named optimization questions and the complete cell vector both
machine-visible.  Strict dominance means coordinatewise `<=` with at least
one strict inequality.

The exhaustive result is:

```text
298 Phi fibres,
298 nondominated metric classes (one per fibre),
336 presentations realizing those classes,
1,134 dominated presentations,
349 separate (n,Phi) slice frontiers.
```

Experiment 81 independently recomputes all pairwise dominance relations from
the raw metric vectors and obtains the identical frontier.  A retained
alternative-presentation witness has

```text
Phi = -4,
one-tetrahedron vector  (4,4,0,3,4,6,4,1),
four-tetrahedron vector (10,5,0,3,5,10,10,4).
```

The first strictly dominates the second.  The zero-polynomial fibre has the
unique frontier vector `(4,4,0,3,4,6,4,1)`.

## 6. Exhaustive Morse matching census

Discrete Morse theory is applied to the triangulated boundary `S2`, matching
the existing `apoly.morse` convention.  Work 66 adds a compact bit-mask
catalogue that enumerates every underlying Hasse matching, rejects exactly the
cyclic ones, and filters the complete catalogue for frozen active faces.  It
does not select one greedy seed.

The exact unfiltered catalogues are:

| carrier tetrahedra | boundary `(V,E,F)` | all matchings | acyclic | cyclic rejected | optimal critical vector |
|---:|---:|---:|---:|---:|---:|
| 1 | `(4,6,4)` | 5,097 | 4,333 | 764 | `(1,0,1)` |
| 2 | `(5,9,6)` | 277,928 | 234,732 | 43,196 | `(1,0,1)` |
| 3 | `(5,9,6)` | 277,928 | 234,732 | 43,196 | `(1,0,1)` |
| 4 | `(4,6,4)` | 5,097 | 4,333 | 764 | `(1,0,1)` |

The one- and four-tetrahedron full carriers differ, but their boundaries are
both tetrahedral spheres; the interior fifth vertex of the four-tetrahedron
carrier is not a boundary cell.  Likewise the middle two boundaries share the
five-vertex sphere counts.  Each exact carrier presentation is nevertheless
enumerated in the production panel.  A separate reverse traversal reproduces
the canonical catalogues.

For **relative** Morse reduction, every nonzero boundary face is frozen.  The
minimum total critical-cell distribution across all 1,470 labelled records is

```text
minimum total critical cells : record count
2  : 500
4  : 200
6  : 160
8  : 210
12 : 400
```

The number of nonzero-decorated relative critical faces is exactly the number
of active input faces:

```text
decorated faces : record count
0 : 300
1 : 200
2 : 200
3 : 160
4 : 210
6 : 400
```

For **unrestricted algebraic transfer**, every sphere has an acyclic matching
with one critical two-cell.  Equation (37) then places the whole `Phi` on that
cell.  Consequently the minimum number of nonzero transferred critical faces
is zero on the 366 zero-polynomial records and one on the other 1,104 records.
Experiment 81 runs the actual symbolic transfer on a perfect witness and
checks that its one decoration is exactly the sparse `Phi` expression.

## 7. Circuit comparison and retained failed bounds

For each of the 298 `Phi` values, Work 66 constructs a deterministic
two-variable arithmetic DAG that shares variable leaves, power chains, and
equal constants.  Its operation count is a reproducible upper bound, not the
minimum circuit size.  Across the 1,470 presentations the operation-size
distribution is:

```text
operations : record count
0 : 526     3 : 116     6 : 34
1 : 188     4 : 228     7 : 4
2 : 276     5 : 96      8 : 2
```

Making every excess fan-out explicit adds exactly one copy node per excess
reader.  The separately retained operation-size distribution is:

```text
explicit-copy operations : record count
0:526  1:168  2:116  3:144  4:68   5:72
6:88   7:114  8:42   9:50   10:22  11:24
12:16  13:8   14:10  17:2
```

Both naive directions relating the reported implicit-fan-out count to Morse
data fail in this complete panel.  Literal retained witnesses include:

- `Phi=a^2*b+a*b^2`: minimum relative critical total `4`, shared-DAG
  operations `5`, refuting `critical >= circuit`;
- `Phi=-4` on the all-`-1` tetrahedron boundary: minimum relative critical
  total `8`, constant-leaf circuit operations `0`, refuting
  `critical <= circuit`;
- `Phi=3a-3`: one unrestricted transferred decorated face versus two circuit
  operations, refuting `transferred decorated >= circuit`;
- the same `Phi=-4` presentation: four relative decorated faces versus zero
  circuit operations, refuting `relative decorated <= circuit`.

The finite-panel operation convention is the repository's `apoly.circuit`
node count: one reachable `k`-ary addition or multiplication counts as one,
variables and constants are leaves, and fan-out is implicit in the reported
`shared_circuit_operations`.  The profile separately records fan-out excess
and the size after inserting explicit copy nodes; those alternative counts are
not substituted into the four inequalities above.  Changing fan-in or copy
conventions changes the numerical comparisons, which is another reason these
finite failures are not promoted to universal laws.  The parametric
`p_n` circuit in Section 2, by contrast, is explicitly binary and its
explicit-copy count is displayed separately.

## 8. Adversarial controls

Experiment 81 retains all required controls:

- expanded versus factored circuits through `n=8`, including explicit fan-out;
- variable-coordinate reversal and `a<->b` label swaps;
- explicit zero signature coefficients and malformed floating coefficients;
- the full cube segment decomposition, a missing-summand failure, and an
  indecomposable unit-simplex control;
- equal-`Phi` alternative carrier presentations and a literal vertex
  permutation;
- independent exhaustive all-pairs Pareto dominance;
- lexicographic versus reverse complete matching enumeration;
- surgical deletion of every optimal matching, with the omissions relabelled
  as cyclic, plus forged family, tropical, geometry, Pareto, matching-profile,
  matching-catalogue, and whole-panel records;
- repeated-cell matchings, out-of-range frozen cells, Boolean dimensions,
  duplicate variable names, noncanonical sparse keys, zero directions, and
  floating tropical weights or numerically equal floating report fields;
- direct Lean compilation and a source sweep against `sorry`, `axiom`, and
  theorem-shaped `True` placeholders.

## 9. Verification record

Run in the pinned environments:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONPYCACHEPREFIX=/tmp/apoly-work66-pycache python -m py_compile \
  apoly/newton.py apoly/morse.py apoly/complexity.py \
  experiments/exp81_geometry_complexity.py
PYTHONDONTWRITEBYTECODE=1 python experiments/exp81_geometry_complexity.py
./lean-env.sh lake env lean EnvLean/CarrierSignature.lean
```

Observed after independent review:

```text
exp81: 62/62 checks passed
exp62 Work-47 contract gate: 56 PASS, 0 FAIL
exp77 frozen Work-62 census: 50/50 checks passed
exp08 Newton baseline: pass
exp13 circuit baseline: pass
exp17 tropical/Newton baseline: pass
exp23 carrier Morse baseline: pass (including 50/50 random stress)
CarrierSignature.lean: exit 0
Certs.lean focused regression: exit 0
focused py_compile: exit 0, cache redirected to /tmp
```

No generated bytecode is retained in the repository.

## 10. Independent adversarial review gate (2026-08-14)

The reviewer independently checked the coefficient-count argument, the
`n=0,1` edge rows, binary factored operation counts, explicit-copy convention,
exact cube hull/decomposition/width/fan data, all 1,470 carrier metrics, every
Pareto dominance relation, all four matching catalogues, raw active-face
counts, and the exact polynomials carried by all four failed-bound witnesses.
The Lean source compiles after adding the direct theorem
`sharedDAGSize_lt_activeFaces`; no axiom, `sorry`, or proposition-shaped
compatibility marker is present.

One material completeness defect was found.  The original
`AcyclicMatchingCatalogue.verifies()` checked that each stored mask was
acyclic and that the three aggregate counts balanced, but did not replay the
catalogue by default.  Deleting every six-pair optimal tetrahedral matching
and increasing `cyclic_matchings` accordingly still returned `True`; the
forged profile then changed the minimum critical-cell count from `2` to `4`.
The public verifier now performs the complete reverse-order recount and uses
type-sensitive recursive comparison.  Public profile construction first
requires that replay; the production panel uses an internal fast profile path
only after each freshly enumerated catalogue has passed the full recount.

The same review closed adjacent evidence seams.  Family, geometry, Pareto,
matching-profile, and whole-panel reports now use source-backed,
type-sensitive replay, so `True == 1` and `4.0 == 4` cannot forge evidence.
Sparse `Phi` keys must have the exact canonical order and exact integer data;
duplicate coefficient coordinates and floating inputs fail closed.  A raw
boundary recount independently reproduces all 1,470 decorated-face counts.
All finite totals, the Work-62 digest, the Pareto frontier, Morse
distributions, and circuit distributions remain unchanged.

Disposition: the Work-66 exit condition is met.  Root integration may record
the parametric flat-face/shared-DAG separation and the frozen finite
geometry/Morse/circuit classifications with the nonclaims below.

Recommended shared-ledger disposition:

```json
{
  "id": "complexity.minimal-geometry-circuit",
  "status": "computed",
  "object": "flat signed-monomial presentations of p_n=product_i(1+x_i) versus a concrete shared binary DAG, together with the complete frozen Work-62 geometry/Morse/circuit panel",
  "hypotheses": [
    "integer signed literal faces, including an explicit count of active monomials outside the squarefree target support",
    "binary operation size for the parametric DAG; the declared k-ary apoly.circuit implicit-fan-out convention for the finite comparisons, with explicit-copy size retained separately",
    "the exact Sage-QQ Newton backend, trivial-valuation minimum tropical convention, and the frozen Work-62 census digest 601c3a79e5201b9c5e19419315a9059512c07d2e7ec736b2c14fd10af37d1073",
    "discrete Morse theory on the triangulated boundary S2 with every Hasse matching enumerated"
  ],
  "quantifiers": "all n>=0 for the formal coefficient-l1 lower bound and displayed linear DAG bound, with a strict gap for n>=3; exact Newton/tropical rows through n=8; all 1,470 frozen labelled presentations, 298 Phi fibres, and every acyclic boundary matching",
  "scope": "the exact cube support/decomposition/width/fan formulas, one semantic-fibre Pareto classification, relative and transferred decorated Morse minima, and retained failures of four naive shared-circuit/Morse inequalities",
  "evidence": [
    "apoly/complexity.py",
    "apoly/newton.py",
    "apoly/morse.py",
    "env-lean/EnvLean/CarrierSignature.lean",
    "experiments/exp81_geometry_complexity.py",
    "work-66.md"
  ],
  "permitted_wording": "the product family has a proved exponential flat-literal active-face lower bound and a concrete linear shared DAG, while the frozen Work-62 panel has a complete exact Pareto and exhaustive Morse/circuit classification in the declared conventions",
  "forbidden_wording": "a minimum circuit theorem, an efficient or canonical optimizer for arbitrary carriers, a universal Morse/circuit bound, or an unrestricted extension-complexity, persistence, genus, embedding, or crossing-number result"
}
```

## 11. Exact nonclaims

Work 66 establishes the parametric signed-monomial separation and the complete
finite classifications above.  It does **not** establish:

- a canonical or efficient solution to any unrestricted minimal-geometry
  problem;
- minimum circuit size for the finite panel or for arbitrary polynomials;
- a universal lower or upper bound between circuit size and Morse-critical
  cells;
- that Newton decomposability is equivalent to polynomial factorization, or
  that a displayed decomposition is unique;
- extension-complexity, persistence, genus, embedding, or crossing-number
  bounds;
- a global classification beyond the frozen Work-62 bounds;
- a typed Lean theorem about arbitrary polyhedral carriers.  The Lean result
  is exactly the flat signed-monomial counting theorem stated in Section 1.
