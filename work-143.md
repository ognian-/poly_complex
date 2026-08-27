# Work 143 — literal representation distortion

Status: complete. Ninth work of the witnessed operation-fold geometry
campaign.

Date: 2026-08-26

Artifacts:

- `apoly/representation_distortion.py` — finite source/tree/DAG/copy,
  Exp-Minus-Log, and direct-five carrier maps;
- `apoly/representation_distortion_review.py` — independent reconstruction
  and arrow-confusion attacks;
- `env-lean/EnvLean/RepresentationDistortion.lean` — generic path-length,
  quotient, factorization, and subdivision lemmas;
- `experiments/exp158_representation_distortion.py` — frozen release gate;
  and
- this log.

## 1. The first discovery was that there are two fixtures

Work 132 contains two related but different computations:

\[
g(x,y)=(\log x+y)^2
\tag{143.1}
\]

is the repeated-subterm tree/DAG/copy fixture, whereas

\[
f(x,y)=\exp(\log x+y)
\tag{143.2}
\]

is the named safe-real compiler pilot with 27 Exp-Minus-Log gates and seven
direct-five gates.  They share ingredients, but they are not one five-view
carrier family.  No metric map is allowed between them.

This separation prevents a subtle but serious false square.  The first
fixture tests occurrence sharing.  The second tests two compiler refinements
of one common source.  Work 143 freezes both spans without joining them.

## 2. Metric conventions

Every carrier below uses the undirected unit graph of its declared internal
operation occurrences.  Ordered ports and their multiplicities remain in a
separate incidence record.  Leaves and external interfaces are counted where
stated but are not silently inserted into the gate-only metric.

For a literal map (q:X\to Y), the finite records distinguish:

- maximum edge-image length, used as its Lipschitz bound;
- maximum additive distance decrease `max(d_X - d_Y)`;
- the separate number of positive-distance same-fiber pairs;
- maximum diameter of a point fiber;
- exact incidence image and its multiplicities;
- edge contraction versus edge subdivision; and
- whether a section, inverse, or positive co-Lipschitz bound exists.

A quotient with a nontrivial fiber is never assigned an inverse-dependent
distortion.  A whole-term compiler is not automatically a point map between
the internal vertices of its input and output syntax trees.

## 3. The shared-square span

The literal occurrence tree (T_g), the Work-135 witnessed fold (Q_g), and
the explicit-copy carrier (D_g) have internal graph inventories

\[
\begin{array}{c|ccc}
&|V|&|E|&\operatorname{diam}\\
\hline
T_g&9&8&6\\
Q_g&5&4&3\\
D_g&6&5&4.
\end{array}
\tag{143.3}
\]

The corresponding full ordered-port incidence counts are (13,10,9).

The existing Work-135 quotient

\[
q_g:T_g\twoheadrightarrow Q_g
\tag{143.4}
\]

is total, surjective, and incidence-exact.  It has Lipschitz bound (1),
maximum additive distance collapse 6, four same-fiber unordered pairs, and
maximum fiber diameter (6).  The root fiber
is a singleton; the paired (x,\log x,y,log x+y) fibers have diameters

\[
6,4,4,2.
\tag{143.5}
\]

The separately constructed copy collapse

\[
c_g:D_g\twoheadrightarrow Q_g
\tag{143.6}
\]

sends the copy node to the shared-add node and fixes all semantic nodes.  It
contracts one internal edge, has Lipschitz bound (1), maximum additive
collapse 1, one same-fiber pair, and maximum fiber diameter (1).  Its two
copy-to-product ports project to
the two distinct add-to-product ports of (Q_g); port identity is not erased.

There is also an edge-to-path refinement

\[
i_g:Q_g\longrightarrow D_g
\tag{143.7}
\]

that fixes semantic nodes and replaces each add-to-product dependency by the
path through the copy node.  Its Lipschitz bound is (2), and

\[
c_g\circ i_g=\operatorname{id}_{Q_g},
\qquad
i_g\circ c_g\ne\operatorname{id}_{D_g}.
\tag{143.8}
\]

Thus a section/retraction does not make the two metrics isometric.  The tree
and explicit-copy carrier are compared honestly through the common
coarsening (Q_g), not declared identical.

## 4. The named compiler pilot

For (f), the gate-only source carrier is the three-operation chain

\[
\mathrm{LOG}\longrightarrow\mathrm{ADD}\longrightarrow\mathrm{EXP},
\tag{143.9}
\]

with two edges, diameter (2), and critical path three.  Its full syntax has
five nodes, four edges, depth three, and diameter three.

The selected target carriers are:

\[
\begin{array}{c|ccc|c}
&\text{gates}&\text{gate incidences}&\operatorname{diam}
&\text{critical path}\\
\hline
E_T&27&26&20&15\\
E_Q&16&17&9&15\\
E_C&18&19&10&17\ (15\text{ at copy weight }0)\\
D_5&7&6&4&4.
\end{array}
\tag{143.10}
\]

For orientation only, the full Exp-Minus-Log syntax tree has 55 nodes, 54
edges, depth 15, and diameter 22; the full direct-five syntax tree has 15
nodes, 14 edges, depth four, and diameter six.  These full counts include
leaves and are never substituted for the gate-only records.

The exact structural hash quotient

\[
q_E:E_T\twoheadrightarrow E_Q
\tag{143.11}
\]

uses the public Exp-Minus-Log term digest, including ordered children.  It has
Lipschitz bound (1), maximum additive collapse 20, 15 same-fiber pairs, and
maximum fiber diameter (20).
Its fiber-cardinality census is

\[
1^9,2^3,3^4.
\tag{143.12}
\]

All 26 tree edges have an exact image among the 17 ordered producer-consumer
incidences, with preimage-multiplicity census

\[
1^{11},2^3,3^3.
\tag{143.13}
\]

No edge is contracted to a vertex, even though distant equal subterms are
identified.

The explicit binary-copy refinement inserts two copy nodes at exactly the two
shared computed-gate outputs.  Its section (i_E:E_Q\to E_C) fixes gates,
leaves 13 edges unit, subdivides four edges, and has Lipschitz bound (2).
The collapse (c_E:E_C\to E_Q) has Lipschitz bound (1), contracts the two
producer-to-copy edges, has maximum additive collapse two, has two same-fiber
pairs, and has maximum fiber diameter one.  The composite tree refinement has
edge-image length census

\[
1^{21},2^5,
\tag{143.14}
\]

Lipschitz bound (2), and maximum fiber diameter (20).

## 5. Compiler provenance is an explicit new map

The Work-132 compiler maps whole terms.  It did not previously provide a
point map from target gates to source operations.  Work 143 instruments the
two finite compilers and emits such provenance rather than reverse-guessing
it from opcodes.

For (E_T\to S_f), the source-operation fibers have sizes

\[
\mathrm{LOG}:9,
\qquad
\mathrm{ADD}:17,
\qquad
\mathrm{EXP}:1,
\tag{143.15}
\]

and diameters (20,14,0).  Twenty-two of 26 target edges contract inside a
source macro; three map to the `ADD--LOG` edge and one to `EXP--ADD`.  The map
has Lipschitz bound (1), maximum additive collapse 20, 172
same-provenance pairs, and fiber diameter (20).

Provenance is constant on every structural hash fiber and therefore descends
to (E_Q\to S_f).  Its class fibers have sizes (3,12,1), diameters (2,6,0),
Lipschitz bound (1), maximum additive collapse eight, 69 same-provenance
pairs, and maximum fiber diameter six.

For (D_5\to S_f), the three source-operation fibers have sizes (2,3,2)
and diameters (1,2,1).  Four of six target edges contract, the other two map
to the two source edges, and the map has Lipschitz bound (1), maximum additive
collapse three, five same-provenance pairs, and maximum fiber diameter two.

These maps form representation-to-source spans.  There is still no
Exp-Minus-Log-to-direct-five syntax, representation, or geometric arrow.

## 6. Semantics and first jets remain a cospan

The live Work-132 certificate is retained:

\[
\operatorname{dom}(f)=\{x>0\},
\qquad
f(x,y)=xe^y,
\tag{143.16}
\]

and in the universal direction ((\dot x,\dot y)),

\[
df=(\dot x+x\dot y)e^y.
\tag{143.17}
\]

The source, Exp-Minus-Log, and direct-five evaluations agree on that exact
maximal safe-real domain at both value and first-jet levels.  This semantic
cospan does not create a carrier map between the two targets.  In particular,
sampled equality would not be sufficient, and complex branch crossing is not
admitted.

The one-macrocell source view is also deliberately lazy.  Its expansions
have gate counts (1\to27) and (1\to7), and critical paths (1\to15) and
(1\to4), but the macro count is not an opaque metric graph.  No Lipschitz
constant is assigned to macro refinement without declared interfaces and a
transport map.

## 7. Cell preservation and geodesic lifting

All compiler carriers in this finite pilot are explicitly 0/1-dimensional:
they have no declared squares or cubes.  The two tree quotients preserve
every ordered-port edge into their exact incidence image while merging
parallel preimages.  Copy collapses contract only the named copy-input edges;
copy insertions subdivide only the named fan-out edges.

Nontrivial same-fiber pairs immediately obstruct strong pathwise geodesic
lifting.  For example, the two (x) occurrences in (T_g) are distance six
but map to one point, and a same-provenance pair in (E_T) realizes distance
20 while mapping to distance zero.  No quotient inverse or positive
co-Lipschitz bound is asserted.

## 8. Formal surface

The generic Lean companion records:

- a map sending each unit edge to a path of length at most (L) stretches
  arbitrary paths by at most (L);
- edge-or-vertex maps are nonexpansive;
- Lipschitz bounds multiply under composition;
- a nontrivial point fiber forbids a left or two-sided inverse and any
  positive co-Lipschitz bound;
- provenance descends through a quotient exactly when it is constant on
  quotient fibers;
- a section/retraction need not be an isometry; and
- the named one-edge subdivision pattern has section bound two and collapse
  bound one.

These are graph/path facts.  They do not add analytic completeness or higher
cells to the finite carriers.

## 9. Frozen claims and nonclaims

Promoted in the named finite scopes:

1. the two separate fixture identities and all displayed carrier inventories;
2. the literal quotient, collapse, section, and provenance maps;
3. their exact stretch, collapse, fiber, and edge-image data;
4. the safe-real value/domain/universal-first-jet cospan; and
5. the generic formal implications listed above.

Not promoted:

- any map between (g)'s sharing carriers and (f)'s compiler carriers;
- an Exp-Minus-Log-to-direct-five target arrow;
- opcode-, value-, or sampled-equality merging;
- a geometric map arising merely from whole-term compilation;
- a metric on the opaque one-macrocell view;
- identification of a copy cell with multiplication;
- squares, cubes, or coherence cells in the gate-only graphs;
- a canonical choice of copy weight;
- Exp-Minus-Log completeness, minimality, or manageable equational
  completeness; or
- global complex-logarithm or branch semantics.

## 10. Reproducibility

Run:

```bash
PYTHONDONTWRITEBYTECODE=1 python experiments/exp158_representation_distortion.py
```

The frozen production, clean-room reviewer, and Lean source hashes are

```text
f0bc351919b2b12de7ec57fde31e241572cc124f67214c221b357be250c6ca6f
9c4b3177e7736652f5177fcc8f5a787ed6a67f365754d82a1e14ff99d674a25c
b7f5aee1e9456fbaa0cef258746bcd1758790b3680f80556102417545301de30
```

The production report digest is
`da1ee22a86259432f57721f1b5d2a0ca44d3f7ce0f37aa303826efdd95425fd3`.
The independent clean, public-comparison, and combined-review digests are

```text
358ea7229a56a8e4b50584372c31242e472d5d16d24be8e7a453f601f96543f6
b92cf9b078e82b65605e16b89daf7f54b38c87acdccbef583b278d85abce4b90
e93cf18ae45fb83a6726a0baa778a87e03f9812b96090e3d19fedc2ec44f5ab2
```

The final release gate reports **79 passed, 0 failed; 23 attacks rejected**.
