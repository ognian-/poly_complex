# Work log — natural 3-cells and finite rewrite 3-coherence

Status: implementation complete and independently adversarially reviewed.
The strengthened deterministic exact gate passes `63/63` locally; the review
finding described in §11 has been fixed and rechecked.

This stage executes Work 50 of `audit-3.md` on the stable finite tower from
Work 49.  Its isolated artifacts are:

- `apoly/polygraph3.py` — stable normal sections, occurrence-level van Kampen
  fillers, natural spherical comparisons, integral/twisted chain complexes,
  and exact controls;
- `experiments/exp65_rewrite_3coherence.py` — the 63-check fail-fast gate;
- this work log.

No shared theorem ledger or Audit-3 coverage file is edited here.  Exact
proposed ledger wording is recorded in §10 for the integration owner.

The result is deliberately finite.  It does not promote the broad
`rewrite.fdt` record, prove coherent normalization of unrestricted terms, or
turn an arbitrary vector in a cellular kernel into a higher rewrite cell.

## 1. Frozen input

The input is the independently reviewed Work-49 tower with nearest-join disks:

```text
U_(4,3)  ->  U_(5,3)  ->  U_(5,4).
```

Its cell counts and integral two-dimensional homology are:

| bound | vertices | edges | genuine 2-cells | rank `d2` | Work-49 `H2` |
|---|---:|---:|---:|---:|---:|
| `U_(4,3)` | 50 | 111 | 83 | 62 | `Z^21` |
| `U_(5,3)` | 179 | 522 | 580 | 344 | `Z^236` |
| `U_(5,4)` | 265 | 770 | 845 | 506 | `Z^339` |

Every edge is keyed by source and target terms, rewrite rule, constructor
path, and operand slot.  Every 2-cell is keyed by its source and unordered
pair of full outgoing occurrence keys.  Its ordered left/right paths and
common target remain explicit witness data.  Work 50 never replaces these
objects by endpoint pairs or aggregate boundary vectors.

## 2. Stable deterministic normal sections

Let `x` be the unique normal vertex.  Process the directed acyclic rewrite
graph in reverse topological order.  At a new nonnormal vertex `a`, choose the
lexicographically first outgoing *stable occurrence key*

```text
n_a : a -> a'
```

and define recursively

```text
eta_a = n_a ; eta_a'.
```

The alternate control uses the lexicographically last stable occurrence key.
Neither choice uses numeric vertex or edge ids.

At a larger tower stage, paths on every old vertex are translated through the
literal stable-edge inclusion and retained exactly.  Only newly born vertices
receive a new choice.  Thus both the lex-first and lex-last sections form
strictly persistent section families, rather than three unrelated shortest-
path computations.

The normal-section witness records, for every source term, the full ordered
stable-edge path.  Replay requires that it is composable, ends at `x`, uses
the declared deterministic first edge on new vertices, and has the already
recorded target path as its recursive suffix.

## 3. Edge naturality from actual branching disks

For every occurrence edge

```text
e : a -> b
```

we construct a van Kampen filler

```text
N_e : e ; eta_b  ==>  eta_a.
```

If `e=n_a`, the two paths are literally equal and `N_e` is the empty filler.
Otherwise Work 49 supplies the genuine occurrence-branching disk between
`e` and `n_a`.  Orient its stored paths so that

```text
d C = e + p_e - n_a - p_n,
```

where `p_e` and `p_n` are the two ordered tails to the recorded common
target.  Downstream fillers have already been constructed, so define

```text
N_e = C - N(p_e) + N(p_n).
```

If the stored disk has the opposite first/second orientation, use `-C` and
swap the two tails.  Here `N(p)` is the ordered sum of the already constructed
edge fillers along `p`.

This is not an integer-kernel solve.  The witness stores:

- `e` and the chosen section edge as full stable occurrence keys;
- the stable branching-cell key and its full Work-49 witness;
- the orientation;
- the ordered `e`-tail and section-tail dependency paths;
- the recursively obtained stable 2-chain as a checkable cellular shadow.

Replaying the actual branching cell followed by the inverse/forward tail
fillers gives an explicit recursive van Kampen diagram.  Its boundary is
checked independently as

```text
d2 N_e = e + eta_b - eta_a.
```

The nonempty filler counts are `62`, `344`, and `506`.  The remaining
`49`, `178`, and `264` fillers are the literal section edges and hence empty.

## 4. Natural spherical comparisons

For every genuine Work-49 2-cell `C : L ==> R`, compare the induced fillers
around its two ordered paths:

```text
S_C = C - N(L) + N(R).
```

The occurrence witness retains the source disk, its full ordered left/right
stable paths, and all recursively referenced edge fillers.  Direct expansion
gives

```text
d2 S_C = 0.
```

One candidate is retained for every genuine 2-cell.  Some comparisons are
degenerate: when `C` is the disk used to define one of the edge fillers, the
two recursive pastings cancel literally in the cellular shadow.  Work 50
records these zero candidates but does **not** attach each as a new free
3-generator.  Doing so would manufacture convention-dependent `H3` from
identity comparisons.

Only the nonzero natural spheres are attached:

| bound | candidates | degenerate zero candidates | attached natural 3-cells |
|---|---:|---:|---:|
| `U_(4,3)` | 83 | 62 | 21 |
| `U_(5,3)` | 580 | 344 | 236 |
| `U_(5,4)` | 845 | 506 | 339 |

The attachment API accepts only replayed `NaturalSphere` values generated by
this construction.  A Sage vector, even one known to lie in `ker(d2)`, fails
closed.  A changed orientation, path, disk witness, coefficient, duplicated
sphere, or degenerate candidate also fails closed.

## 5. The projector relation and integral classification

Let

```text
H : C1 -> C2
```

be the cellular shadow of all edge fillers.  The complete candidate matrix is

```text
P = I - H d2.
```

The edge-boundary identity implies

```text
d2 H d2 = d2,
d2 P = 0,
P^2 = P.
```

Moreover, if `z` is any integral 2-cycle, then

```text
Pz = z - H d2 z = z.
```

Therefore `im(P)=ker(d2)` over `Z`, not merely after tensoring with a field.
This is the central classification relation.

In the declared tower, every nonzero column of `P` has a private unit
coordinate at the 2-cell from which it was constructed; all other nonzero
candidate columns vanish in that coordinate.  Consequently the attached
columns form an integral basis of `ker(d2)`.  No Smith-form extrapolation or
failure-to-find argument is involved.

Thus for the attached three-dimensional chain complex at all three bounds,

```text
H2 = 0,
H3 = 0,
```

with no integral torsion.  `H2=0` follows because `im(d3)=ker(d2)`, while
`H3=0` follows because the private unit coordinates make `d3` injective.

For any explicit integral cycle `z`, the coefficient on the natural
3-generator sourced at cell `j` is simply the `j`th private coordinate of
`z`.  The implementation verifies `d3(fill(z))=z` before returning the
stable-key 3-chain.

All 21 retained Work-49 basis representatives at `U_(4,3)` receive nonempty
natural fillings.  Their literal images under both Work-49 inclusion maps do
as well.  Since every cycle satisfies `z=Pz`, no persistent class lies outside
the generated natural boundary module; the exact-obstruction obligation is
therefore empty for the full attachment, not unresolved.

## 6. Persistence of the natural 3-cells

Retaining the old normal section makes the recursive construction itself
stable:

- every old normal path is unchanged as a stable-key path;
- every old edge filler retains the same branching disk, ordered dependencies,
  and stable cellular shadow;
- every old candidate sphere is identical;
- every old attached nondegenerate sphere remains attached.

The resulting `F3` maps are literal coordinate inclusions and satisfy

```text
d3_large F3 = F2 d3_small.
```

The candidate projectors satisfy the stronger naturality equation

```text
P_large F2 = F2 P_small.
```

Both adjacent maps and the direct first-to-third map are checked, and the
direct `F3` equals the two-step composite.  Since `H2=H3=0` after attachment,
this is a strict bounded cellular persistence statement, not a global
coherence theorem.

## 7. Alternate section and twisted controls

### 7.1 Lex-last section

The lex-last control changes respectively `42`, `163`, and `247` normal paths
and changes all three displayed `d3` matrices.  It is therefore not a renamed
copy of the primary section.

For each bound, private coordinates express the lex-last natural basis in the
lex-first basis and conversely.  The two exact integer matrices multiply to
the identity in both orders.  Hence the basis change is unimodular and the two
sections generate exactly the same integral boundary lattice.  Both give
`H2=H3=0`.

### 7.2 Selected sign local system

The selected rank-one sign transport assigns to a term `t`

```text
g(t) = (-1)^(leaves(t)+constructors(t))
```

and to an edge `a -> b` the transport `g(b)g(a)`.  It is nonconstant: the
numbers of negative-transport edges are `42`, `301`, and `335`.

Cell bases are placed at their branching sources.  Conjugating `d1`, `d2`,
`d3`, `H`, and `P` by the resulting diagonal sign gauges gives exact twisted
integral matrices.  Around every genuine 2-cell the two path transports agree,
and the twisted identities

```text
d1^g d2^g = 0,
d2^g d3^g = 0,
P^g = I - H^g d2^g,
(P^g)^2 = P^g
```

hold.  Since all diagonal changes are unimodular, twisted `H2=H3=0` over
`Z` at all three bounds.

This chosen connection is explicitly a coboundary and is gauge-equivalent to
the ordinary complex.  It is an honest nonconstant transport control, not a
claim that a nontrivial character was found or that all local systems were
classified.

## 8. Remove-one obstruction and adversarial controls

At each bound, remove the stable-key-first attached natural 3-cell.  The
remaining columns keep their private coordinates, so they remain independent.
The omitted boundary is primitive and the exact result is

```text
H2 = Z,
H3 = 0.
```

If the omitted sphere is sourced at cell coordinate `j`, the coordinate
functional

```text
lambda_j : C2 -> Z
```

annihilates every retained `d3` column and evaluates to `1` on the omitted
cycle.  It is therefore an exact dual-cocycle obstruction in the quotient,
not a failed filler search.

Experiment 65 also requires all of the following controls:

- reversed numeric vertex enumeration reproduces the same stable normal
  paths, recursive fillers, candidates, and 21-generator first-stage basis;
- lex-last changes the chosen paths and matrices but not the boundary lattice;
- a malformed branching orientation is rejected;
- a malformed sphere shadow is rejected;
- an arbitrary kernel vector is rejected as a 3-cell;
- a degenerate comparison and a duplicate attachment are rejected;
- a malformed normal path and a noncycle filling request are rejected;
- an undeclared sign gauge is rejected;
- removing one genuine 3-cell produces the exact separated class above.

## 9. Reproduction and evidence boundary

Run the exact gate with:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-work50-pycache \
  python -u experiments/exp65_rewrite_3coherence.py
```

It passes `63/63` checks.  The Work-49 predecessor gate is:

```bash
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-work50-pycache \
  python -u experiments/exp64_rewrite_tower.py
```

This work proves and computes only the three named finite cellular objects.
In particular, it does not establish:

- a normal section on the unrestricted syntax;
- occurrence-complete critical unification modulo AC;
- a finite global homotopy basis;
- coherent completion of the four-rule binary presentation;
- finite derivation type for that fragment or for the broader project rewrite
  relation;
- unrestricted evaluation-fiber connectivity;
- classification of all local systems.

No focused Lean file is added.  The load-bearing higher-cell evidence here is
the replay of finite stable occurrence witnesses and exact integral matrix
identities; no universal syntactic coherence theorem is being promoted.

## 10. Exact proposed ledger update

After independent review, the integration owner may replace the existing
`rewrite.persistent-higher-cells` record by the following wording:

```json
{
  "id": "rewrite.persistent-higher-cells",
  "status": "computed",
  "object": "natural occurrence-level 3-cells in the stable bounded rewrite tower",
  "hypotheses": [
    "the Work-49 nearest-join stable cell tower",
    "the declared U_(4,3), U_(5,3), and U_(5,4) x-fibers",
    "tower-stable lex-first normal paths",
    "only replayable nondegenerate natural spherical comparisons are attached"
  ],
  "quantifiers": "every edge, genuine branching disk, 2-cycle, and retained Work-49 class in the three named finite stages",
  "scope": "candidate counts are 83, 580, 845; degenerate comparisons are 62, 344, 506; attached natural 3-cells are 21, 236, 339; their integral boundary columns form bases of ker(d2), so ordinary and the selected gauge-equivalent sign-transport H2 and H3 vanish at every stage; all 21 original persistent classes have explicit natural fillings; removing one attached cell yields H2=Z separated by a primitive dual cocycle; this is bounded cellular 3-coherence, not unrestricted coherent normalization or FDT",
  "evidence": [
    "apoly/polygraph3.py",
    "experiments/exp65_rewrite_3coherence.py",
    "work-50.md"
  ],
  "permitted_wording": "in the three declared bounded rewrite complexes, replayable normalization-natural spheres form an exact integral basis of every identity-among-relations module and are stable under the stated inclusions",
  "forbidden_wording": "the bounded natural spheres prove global coherent normalization, unrestricted evaluation connectivity, or finite derivation type"
}
```

The independent review in §11 approves this exact bounded disposition.  The
shared ledger remains the integration owner's artifact and is not edited by
this work log.

## 11. Independent adversarial review

The independent review reconstructed the lex-first contraction directly from
the stable Work-49 cells rather than trusting the Work-50 constructors.  At
all three stages it independently reproduced every normal path, recursive
edge-filler column, projector column, retained sphere index, and `d3` column.
It then checked over `Z`

```text
P = I - H d2,
d2 H d2 = d2,
d2 P = 0,
P^2 = P.
```

Because `Pz=z` for every integral `z` in `ker(d2)` and every column of `P`
is a cycle, this also independently proves `im(P)=ker(d2)`.  Idempotence gives
the complementary identity `ker(P)=im(I-P)=im(Hd2)`.  The nonzero columns
have distinct private unit coordinates, so they are an integral basis rather
than merely a rational spanning family.  Consequently `d2*d3=0`, `d3` is
injective, `im(d3)=ker(d2)`, and both `H2` and `H3` vanish without torsion.

The review independently checked naturality of `H`, `P`, and `d3` under both
adjacent inclusions and the direct first-to-third inclusion, including
functoriality of `F3`.  Every one of the 21 old Work-49 classes has a nonempty
filling at all three stages.  It also independently reconstructed the
lex-last section and its integral lattice equality with the lex-first basis.
For every possible single-sphere deletion, not only the selected deletion,
the omitted private-coordinate functional is an explicit primitive dual
cocycle; the stable-key-last deletion was exercised as an additional control.

One validation defect was found.  `validate_natural_sphere` previously checked
only the number of supplied edge fillers and replayed the fillers referenced
by the selected sphere.  An unrelated stage edge could therefore be replaced
by a foreign filler key without invalidating that particular sphere.  This
did not affect any reported matrix or count, but it weakened the claimed
occurrence provenance.  The validator and attachment API now require the
exact stage edge-key set and replay the complete filler family against the
declared normal section.  Deterministic negative tests cover both entry
points.

The strengthened gate passes `63/63`; the Work-49 tower regression passes
`50/50`, its finite-fiber predecessor passes `53/53`, and both Work-50 Python
artifacts pass `py_compile`.  The review disposition is **approved for the
three declared bounded cellular complexes only**.  No evidence here supports
global coherent normalization, unrestricted critical completeness, a finite
global homotopy basis, or finite derivation type.
