# Work 199 — lossy folds, kernels, and mapping cones

Status: complete.

Date: 2026-08-28.

Seventh work of the Interacting Semantic Carrier Atlas campaign.

## 1. Outcome

Work 199 puts three genuinely different folds into integral chain form.  The
comparison gives a useful negative theorem for the unified direction:

\[
\boxed{\text{mapping-cone homology is typed to the chosen chain presentation; it is not a universal meter of forgotten history.}}
\tag{199.1}
\]

The expanded-to-shared EML map and a one-coordinate factor release are both
lossy on occurrence data, but their displayed cellular maps have acyclic
kernels and acyclic cones.  The bounded HDAG word-realization map, represented
as a map of discrete lineage sets, instead has

\[
H_1(\operatorname{Cone}q)\cong\mathbb Z^{34}.
\tag{199.2}
\]

This is not a contradiction.  The EML and factor presentations contain edges
and faces that contract their raw object-level kernels; the discrete HDAG
presentation does not.  The result tells us exactly what additional structure
must be named before “the defect of a fold” is meaningful.

## 2. EML sharing as a cellular chain map

For each of the seven Work-184 inputs, the expanded displayed component has
five vertices, five cover edges, and one lifted diamond.  The shared component
is an interval with three vertices and two edges.  Hence

\[
C_*(E_{\mathrm{expanded}})=(\mathbb Z^{35},\mathbb Z^{35},\mathbb Z^7),
\qquad
C_*(E_{\mathrm{shared}})=(\mathbb Z^{21},\mathbb Z^{14},0).
\tag{199.3}
\]

Each edge is oriented from the smaller ideal to the larger one.  Every lifted
diamond has the literal boundary “left first minus right first.”  Work-194's
displayed fold induces matrices of ranks

\[
(\operatorname{rank}F_0,\operatorname{rank}F_1,\operatorname{rank}F_2)
=(21,14,0),
\tag{199.4}
\]

and both chain-map squares commute.

The occurrence loss remains visible before homology:

```text
object fibers       fourteen of size 1; seven of size 3
edge fibers         seven of size 1; seven of size 2
collapsed edges     14
degreewise kernels  (14, 21, 7)
```

Yet the kernel differential has ranks `(14,7)`, so the entire kernel complex
is acyclic.  The cone has ranks

\[
(21,49,35,7)
\tag{199.5}
\]

and zero homology in every degree.  The map is therefore a quasi-isomorphism
of these displayed complexes while being neither injective nor
occurrence-faithful.

The important evidence is not merely “the cone vanishes.”  It is the exact
mechanism: duplicated `uL`/`uR` vertices, collapsed middle edges, and the
lifted diamond form a contractible occurrence kernel.

## 3. A factor-defect star contracts in the same way

Work 183 normalizes each defect coordinate

\[
d\in\mathbb F_3\longmapsto0.
\tag{199.6}
\]

Holding the other three coordinates fixed gives a literal displayed slice:
three pending vertices, three normalization arrows, and one released vertex.
It is a three-legged star.  Forgetting the pending defect label maps it to the
base interval:

\[
(\mathbb Z^4\xleftarrow{\partial}\mathbb Z^3)
\longrightarrow
(\mathbb Z^2\xleftarrow{\partial}\mathbb Z).
\tag{199.7}
\]

The map ranks are `(2,1)` and its degreewise kernel ranks are `(2,2)`.  The
kernel boundary is an isomorphism, so both kernel and cone are acyclic.  Two
raw object degrees of freedom were forgotten, but no homology class remains.

This is compatible with Work 198: an occurrence defect can carry meaningful
factor information before COPY or normalization kills it.  Acyclicity says
the chosen star supplies contractions; it does not say the three defect labels
were equal or dispensable for every semantic question.

## 4. The discrete HDAG realization retains a cone defect

The bounded Work-166 realization is the surjection

\[
q:W_{\le3}(a,b,c)\longrightarrow S_3
\tag{199.8}
\]

from 40 lineage words to six semantic permutations.  Viewing both as discrete
degree-zero complexes gives a rank-six matrix with kernel rank 34.  Its fiber
census is retained exactly:

\[
2\text{ fibers of size }3,
\quad1\text{ of size }4,
\quad3\text{ of size }10.
\tag{199.9}
\]

Now

\[
C_*(\operatorname{Cone}q)=(\mathbb Z^6,\mathbb Z^{40}),
\qquad H_1\cong\ker q\cong\mathbb Z^{34}.
\tag{199.10}
\]

Unlike the displayed EML and factor models, this presentation supplies no
one-cells between alternative lineage words.  The cone therefore remembers
every independent fiber collision.

## 5. Joint-history loss is a different obstruction

Work 166's coherence control has the histories

```text
(x,y'), (y',z'), (x,z')
```

but no history `(x,y',z')`.  Regard the three tokens as vertices and the
three witnessed pair histories as edges.  The source-history nerve is the
boundary of a triangle:

\[
H_0\cong\mathbb Z,
\qquad H_1\cong\mathbb Z.
\tag{199.11}
\]

Adjoining a formal comparison triangle kills this (H_1), producing a disk.
But that filler certifies only coherence in the declared quotient.  It does
not manufacture the absent source triple.  Thus the missing-joint-history
class and the formal Čech filler must coexist as two typed objects:

\[
\boxed{\text{formal fillability}\ne\text{historical joint realizability}.}
\tag{199.12}
\]

## 6. Consequence for the global theory

The common pattern is now strong enough to state, but not to flatten:

```text
upstream carrier --fold--> released carrier
       |                       |
 occurrence/history data      semantic quotient
       |
 typed kernel, cone, or nerve chosen for the question
```

There is no single unqualified “fold defect.”  At least four choices matter:

1. whether source objects are discrete or joined by rewrite/normalization
   cells;
2. whether occurrence tokens stay in dependent fibers;
3. whether formal quotient-coherence cells are supplied; and
4. whether the question concerns semantic equality, provenance, or joint
   realizability.

This is a productive restriction on the unified program.  Fold remains a
shared operation across EML, factor normalization, and HDAG lineage, while
the chain model records which structure is being forgotten and which
contractions are allowed.

## 7. Verification and scope

The executable constructs only the bounded Work-184 displayed complexes, one
Work-183 coordinate slice, Work-166's 40-word realization, and the three-edge
history nerve.  It computes all integral kernels, mapping cones, Smith
homology, and chain-map squares from literal matrices.  It does not replay a
predecessor gate, enumerate the external HDAG papers, or infer a universal
fold ontology.  Twelve focused mutations are rejected.

The report identifier is

```text
Coh_poly/work199-fold-chain-cones/v1
```

with digest

```text
950af1373eb7401105f1ae044a5ef3ed508c50255039a0693412f33f00dc80fc
```

Work 200 should now test whether metrics and cost models see distinctions that
homology deliberately contracts, especially across occurrence sharing,
factor normalization, and alternate lineage representatives.
