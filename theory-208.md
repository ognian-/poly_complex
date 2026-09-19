# Theory 208 — Catalan transport and the all-n comparison horn

Theory208 replaces two opaque all-n Temperley–Lieb premises with one typed
comparison problem.  It proves the source theorem for every n, constructs the
comparison exactly for (3\le n\le8), and freezes the first place at which the
arbitrary-n target proof is still missing.

## 1. The all-n source theorem

An addressed rank-two parabolic residue in (TL_n) consists of a left outside
factor, a local (TL_3) residue, and a right outside factor.  Root grafting
identifies its outside-factor address with a full binary tree on (n-1) leaves.
Thus the residue address set has cardinality

\[
C_{n-2}.
\]

Put one generator in degree two for every such tree and one generator in
degree three for every single contextual associativity rotation.  Give a
rotation (u\leftrightarrow v) the signed boundary (v-u).  Every tree rotates
constructively to the right comb, so this graph is connected for every
(n\ge3).  Consequently

\[
\operatorname{rank} d_3=C_{n-2}-1,
\qquad
\operatorname{rank}\operatorname{coker}d_3=1.
\]

This is an all-n theorem about the Catalan transport source.  It does not by
itself say that a rotation is a native cube–theta chain in the reduced TL
receiver.  The exact source data and synthetic (TL_9,TL_{10}) clients are in
[`theory208-catalan.json`](theory208-catalan.json).

## 2. The finite comparison theorem

For (3\le n\le8), Theory208 reconstructed every Theory207 sparse-echelon
transport certificate and matched its digest.  Composing two residue-to-base
certificates supplies a target witness for every one of the

\[
0,1,5,21,84,330
\]

associahedral rotation edges.  The source cokernel and target cube–theta
residual are both one-dimensional, and the base residue is nonzero, so the
induced comparison is an isomorphism in all six clients.  Full addressed
provenance is retained in
[`theory208-comparison.json`](theory208-comparison.json).

## 3. The arbitrary-n comparison contract

The unconditional target theorem is now localized to six obligations:

1. construct the residue address map;
2. lift every contextual rotation to a native cube–theta chain;
3. make those lifts a factorization-natural chain map;
4. prove that residue images generate the target residual;
5. prove that one base residue remains nonzero;
6. prove that the comparison cells have native authority in the declared
   receiver.

The first obligation is combinatorially constructed for all n.  All six are
exact for (3\le n\le8).  Obligations 2–6 remain open in arbitrary rank.  A
coherent Jones/Kauffman normalization polygraph followed by a
factorization-natural equivariant deformation retract is the highest-leverage
candidate.

## 4. Loop cocycle and the receiver distinction

Deleted-loop count in diagram multiplication is a normalized additive
two-cocycle:

\[
c(a,b)+c(ab,c)=c(b,c)+c(a,bc).
\]

It reconstructs the loop-retaining Kauffman monoid as the twisted extension

\[
(a,r)(b,s)=(ab,r+s+c(a,b)).
\]

The augmented free-ended bar receiver has an explicit extra-degeneracy
contraction.  However, the exceptional twelve-face occurrence sphere has zero
signed loop charge, including cancellation among its four quadratic faces.
Therefore the surviving cube–theta class is not the scalar loop class.  A
higher coherence transgression remains possible only after constructing a
chain-level comparison.  The exact audits are in
[`theory208-cocycle.json`](theory208-cocycle.json).

## 5. Authority and cross-lineage consequences

Theory208 keeps four statements distinct:

| state | established authority |
|---|---|
| abstract Catalan boundary | all-n constructive |
| freely adjoined Catalan/bar filler | source-native only |
| reduced TL realization | exact for (3\le n\le8) |
| comparison equivalence | finite exact; arbitrary-n open |

This sharpens Work2 effectivity and object-per-dimension: residue cycles,
rotation transports, relations among transports, and comparison homotopies
occupy relative attachment ranks two through five.  Factorization supplies
the correct context category.  The fold from coherent normalization to reduced
incidence forgets normalization paths, degeneracies, context action, the loop
coordinate, and overlap provenance; its residual is precisely the comparison
contract.

The EML transfer is deliberately guarded.  EML expressions share binary-tree
shape, but (E(x,y)=e^x-\log y) is not associative, so an associahedral
rotation is not an EML equation.  What transfers is the comparison/proof-fibre
architecture for wiring and folded DAGs.  ETP can receive the same schema only
after its operation table and receiver semantics are supplied.

## 6. Formal and atlas status

Lean proves:

- normalization of every finite binary tree to the right comb;
- connectivity-induced equality of transported classes;
- rank one from connected transport, generation, and nonvanishing;
- associativity of the Kauffman twisted product from the cocycle law;
- low-degree extra-degeneracy identities for the augmented bar;
- separation of abstract, source-native, target-realized, and
  comparison-equivalent authority.

The default build exports 181 declarations from four Theory208 modules with
only the accepted foundational axioms.  Ten typed coordinates and twelve
executable, proposal-gated schemas extend the append-only atlas.  Independent
reconstruction reruns every constructor, and no historical work is replayed.

## 7. Successor frontier

The next campaign should construct the factorization-natural comparison:

\[
\text{coherent Jones/Kauffman normalizer}
\longrightarrow
\text{Catalan rotation source}
\longrightarrow
\text{native cube–theta chains}.
\]

In parallel it should seek a stable all-n dual obstruction or retraction for
the base class.  Higher cocycle transgression, Coxeter-parabolic extension,
spectral localization of comparison bottlenecks, and guarded EML/ETP transfer
remain ranked alternatives rather than discarded paths.

> **Freeze evidence, not ontology.**
