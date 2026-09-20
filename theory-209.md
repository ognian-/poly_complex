# Theory 209 — Factor-natural native transport and the stable Green-layer horn

Theory209 resolves the existence half of the arbitrary-rank Temperley–Lieb
comparison from Theory208.  Jones factorization does more than shorten words:
it supplies the geometry of the outside contexts, native three-cube cylinders
inside each context fibre, and one contextual (TL_4) prism between adjacent
fibres.  These pieces prove that every addressed rank-two residue has one
common native cube–theta class for every (n\ge3).

The class need not follow merely from that theorem to generate the receiver or
remain nonzero in every rank.  Theory209 therefore separates transport from
survival and localizes the latter to one penultimate Green layer and one
missing compatible Markov-cocycle gauge.

## 1. Jones L/R factor coordinates

Every Jones diagram of rank (n) has a unique coordinate

\[
(x,y)\in T_n\times T_n,\qquad |x|=|y|=k,
\]

and normal word

\[
\lambda_x\rho_y.
\]

The rank-(k) stratum has cardinality

\[
\left(\binom nk-\binom n{k-1}\right)^2,
\]

and summing the strata gives the Catalan number (C_n).  The macro length is
at most (n), and expanding the normal word deletes exactly (k) loops.  Thus
the reduced Jones coordinate and the loop-retaining Kauffman coordinate stay
separate rather than being silently identified.

The theorem is source-authorized in arbitrary rank and independently
reconstructed on all 2,052 diagrams in (TL_3,\ldots,TL_8).  Unequal tuple
lengths, unordered factors, erased loop exponents, and the inference from a
unique value normal form to coherent higher normalization are explicit hostile
controls.  Exact finite data are in
[`theory209-factorization.json`](theory209-factorization.json).

## 2. The all-rank native transport theorem

For a local (TL_3) residue in slot (s), the outside contexts form the product
fibre

\[
J_s\times J_{n-3-s}.
\]

Each factor is connected by active generator moves.  A single external
generator move transports the local three-face residue through exactly three
native commuting cubes.  The identity residues in adjacent slots are joined
inside the fourteen-state (TL_4) block by a native prism consisting of four
cubes and two directed theta cells.  Tensoring these primitive certificates
with disjoint left and right contexts preserves their authority.

The factor fibres and adjacent-slot prisms therefore form one connected
scaffold.  Summing oriented primitive boundaries along any scaffold path
telescopes to the difference of its endpoint residues.  Hence:

\[
\boxed{\text{For every }n\ge3,\text{ all addressed }A_2\text{ residues define
one class modulo native cube–theta boundaries.}}
\]

This closes the existence of native edge lifts, boundary telescoping, and
native authority in arbitrary rank.  It does **not** prove that the common
class generates the whole residual, is nonzero, or admits a strictly coherent
preferred path section.

Finite (TL_3) through (TL_8) clients reconstruct factor-edge counts

\[
0,0,2,14,70,324
\]

and route every one of the (0,1,5,21,84,330) Catalan rotation edges.  Every
finite scaffold is connected.  See
[`theory209-transport.json`](theory209-transport.json).

## 3. Stable-class localization

Filter the native receiver by the two-sided Jones ideals consisting of
diagrams with at least (k) nontransversals.  In every tested rank, the class
survives through

\[
k=\left\lfloor\frac{n-3}{2}\right\rfloor,
\]

where the maximum surviving diagram rank is three for odd (n) and four for
even (n), and vanishes in the next, minimum-rank ideal.  The result is exact
over the rationals through (TL_7) and independently agrees modulo (101) and
(1009) in (TL_8).  Its arbitrary-rank continuation is a conjecture, not a
promotion.

Exact integral dual cocycles for (TL_3) through (TL_7) annihilate every native
boundary and evaluate every addressed residue as (1).  Their support sizes
are

\[
1,6,34,155,724.
\]

They certify finite nonvanishing while exposing the prospective stable object:
a normalized cocycle on the penultimate Green (J)-layer, equivalently on its
Rees sandwich complex.

Right tensor inclusion is a native map: it preserves vertices, diamonds,
cubes, theta cells, and residue schemas.  Path-lifted right Markov closure
sends higher boundaries to native boundaries in all four exact clients from
(TL_4\to TL_3) through (TL_7\to TL_6).  But its canonical zero-homology gauge
kills every residue.  It is therefore not a split retraction.  Starting at
(TL_5\to TL_4), two source edges already require length-three target paths.

The missing stable datum is now exact:

\[
\boxed{\text{a tower-compatible integral 2-cocycle correction normalized to
one on the residue class}.}
\]

The calculations and full coefficient certificates are in
[`theory209-localization.json`](theory209-localization.json).

## 4. Updated comparison contract

The Theory208 obligations now have the following status:

| obligation | Theory209 status |
|---|---|
| C1: residue address map | closed for all (n) |
| C2: native edge lift | closed for all (n) as path existence |
| C3: factorization-natural chain map | boundaries and context generators closed; strict preferred-choice coherence open |
| C4: target generation | open, localized to the penultimate Green layer |
| C5: base residue nonzero | exact through (TL_8); stable cocycle open |
| C6: native authority | closed for all primitive transport cells |

The former global deformation-retract problem has therefore split into two
smaller mathematical problems:

1. compute the relative degree-two homology of the penultimate Green/Rees
   sandwich and prove it is generated by the residue;
2. construct a compatible Markov cocycle, or prove precisely why no such
   tower gauge exists.

Strict Squier coherence of chosen transport paths is retained as a third,
logically independent problem.

## 5. Consequences across the unified framework

Work2 now distinguishes four stages that were previously easy to conflate:
observer cancellation, primitive native filling, transport to one common
class, and quotient nonvanishing.  Theory209 proves the middle two without
manufacturing a top filler.

Object-per-dimension receives a concrete relative-rank ladder: factor objects,
factor actions, commuting diamonds, transport prisms, path coherences, and
stable comparison homotopies occupy ranks zero through five.  The fold from
the native path groupoid to the common class has an explicit residual:
transport path, history, and cocycle gauge.

Factorization is now theorem-producing rather than descriptive: its product
fibres are exactly what turns finitely many local cube and theta certificates
into an all-rank statement.  The ETP and EML consequences remain guarded.
Their carriers may reuse the fibre/bridge proof architecture only after native
primitive cells are constructed; binary-tree resemblance or common words do
not supply those cells.

Twelve receiver- and authority-typed coordinates and six guarded adapters are
recorded in [`theory209-propagation.json`](theory209-propagation.json).  The
search layer can normalize factors, enumerate fibres, test the native prism,
route scaffolds, filter Green ideals, solve finite cocycles, and audit Markov
gauges.  These are candidate-generating schemas, not automatic theorem
promotion.

## 6. Formal and atlas status

Lean proves the reusable algebraic kernels:

- connectivity of a scaffold from connected fibres and bridges;
- equivalence modulo a registered boundary image;
- telescoping of native fillers along paths;
- equality of every residue with the base class;
- non-boundary detection by a normalized dual functional;
- boundary invariance and residue shift under a cocycle correction;
- separation of exact, modular, source-authorized, and conjectural authority.

The default build exports 102 declarations from three Theory209 modules with
only the accepted foundational axioms.  There are no `sorry`, `admit`, project
axioms, `native_decide`, unsafe declarations, or trivial proposition
placeholders in those sources.

The campaign adds 192 addressed work receipts, twelve executable guarded
schemas, twelve first-class typed coordinates, five higher atlas cells, and
eight retained successor residuals.  Fresh reconstruction reruns all four
scientific clients, the Lean export, the pinned Theory208 grammar, and the
append-only atlas.  The resulting semantic atlas digest is
`3aacf3953b38637ac5b96862bee3db7813a5ebc47932c1b116b794795edb47e8`.
No historical work is replayed and no proposal is automatically promoted.

## 7. Ranked successor frontier

The highest-value next campaign is the penultimate-Green/Rees computation,
paired with the compatible Markov-cocycle problem.  A factorization-guided
Morse matching could cancel every non-penultimate diamond and turn the finite
dual cocycles into an all-rank formula.  Strict Squier path-choice coherence is
the next structural lane.

Full loop-retaining Kauffman quasi-normalization, Coxeter-parabolic transfer,
spectral guidance of the Green filtration, and guarded ETP/EML transport stay
available as independent alternatives.  They are not frozen merely because
the current theorem no longer needs them.

> **Freeze evidence, not ontology.**
