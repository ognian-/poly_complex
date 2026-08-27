# Work 153 — finite-tree terminal-hull reconstruction

Status: complete.

Date: 2026-08-27.

Seventh work of the Composable Adapter Atlas / Second Bridge campaign.

## 1. Outcome

A restricted branching converse is now proved and tested.

Let the ambient carrier be a finite tree, and let every displayed patch be a
nonempty connected induced subtree.  Give each patch its complete intrinsic
terminal signature: all vertices of patch degree at most one, with the sole
vertex used for a singleton patch.  Then

\[
\boxed{
P=\bigcup_{a,b\in\operatorname{Term}(P)}[a,b]_T .
}
\tag{153.1}
\]

Here \([a,b]_T\) is the unique ambient tree path.  Therefore the terminal
signature is injective on such patches.  A labelled family of signatures
reconstructs the complete displayed-patch arrangement and every joint-display
relation in that arrangement.

This is not a converse for arbitrary DAGs.  Unique paths, connected patches,
complete intrinsic terminals, and retained patch labels are load-bearing.

## 2. Proof mechanism

The two inclusions in (153.1) expose the whole mechanism.

First, connectedness in a tree forces the unique ambient path between any two
patch terminals to remain in the patch.  Hence the terminal hull is contained
in the patch.

Conversely, take a patch vertex.  A terminal vertex names itself.  If it is not
a leaf, removing it exposes at least two finite patch branches.  Following
each branch to an endpoint produces two intrinsic leaves whose unique path
contains the original vertex.  Hence every patch vertex lies in the terminal
hull.

The formal core packages exactly these two obligations as
`TerminalPathsInside` and `EveryVertexTerminalSpanned`.  It proves hull
equality and then equality of two patches with equal terminal signatures.
The finite-tree discharge is recorded by the mathematical argument and the
exhaustive executable screen; it is not misreported as a fully formalized
finite graph library theorem.

## 3. Exhaustive finite screen

Every labelled tree through six vertices is generated from Prüfer words.
Every nonempty connected vertex subset is treated as an induced patch.

```text
labelled trees by order       1, 1, 3, 16, 125, 1296
labelled trees total                              1442
unique-path pair checks                         20796
unique-path failures                                0
connected-patch checks                          33748
terminal-hull failures                              0
signature-pair checks                          389394
signature collisions                                0
```

Thus the theorem has no exception in 33,748 exhaustively enumerated patches,
and no two of those patches share a complete terminal signature.

Connected-subtree Helly behavior was separately checked through order five:

```text
patch triples checked                            75961
pairwise-intersecting antecedents                33698
empty total intersections                            0
```

That Helly fact concerns intersection.  It does not assert that one declared
patch contains every queried vertex.

## 4. Work-137 adapter

The underlying undirected graph of the Work-137 positive scope has four
vertices and three edges, and is a tree.  Its eight quotient path words have
eight distinct endpoint signatures.  Every word is recovered exactly as the
unique path between its endpoints; singleton words use their sole vertex.

This gives an honest adapter

\[
\text{Work-137 path word}
\longrightarrow
\text{endpoint signature}
\longrightarrow
\text{unique-path hull}.
\tag{153.2}
\]

It reconstructs those displayed paths, but not witness multiplicity, source
history identity, operation labels, or higher cells.  Those structures were
never present in an endpoint set.

## 5. Sharp controls

Small exhaustive searches locate the first failures when hypotheses are
removed.

| Missing information | First order | Control |
|---|---:|---|
| unique ambient paths | 4 | the two branches of a diamond have endpoints \(\{0,3\}\) but different interiors |
| patch connectedness | 3 | \(\{0,2\}\) and \(\{0,1,2\}\) in a path share leaf set \(\{0,2\}\) |
| intrinsic two-sided terminals | 2 | an oriented edge and its sink singleton share the same global sink |
| terminal completeness | 2 | an edge and an endpoint singleton collide after dropping the other leaf |
| joint display from a leaf clique | 4 | the three pair subtrees in a three-leaf star form a clique but no patch contains all leaves |

The enumerated collision counts are:

```text
connected-graph terminal collisions by order    0, 0, 0, 24
arbitrary-patch tree collisions by order         0, 0, 3
tree leaf-cliques without joint patch             0, 0, 0, 4
```

These are bounded minimality statements for the declared searches, not a
classification of all possible signatures.

## 6. Clique, Helly, sink, and horn are distinct

The four-vertex star freezes the distinctions in one fixture.  Its declared
patches are

\[
\{0,1,2\},\qquad \{0,1,3\},\qquad \{0,2,3\}.
\]

Each patch is reconstructed by its two leaf terminals.  Every pair among
\(1,2,3\) is co-displayed, so their co-display graph is a clique.  The three
patches pairwise intersect and have common intersection \(\{0\}\).  Directing
the leaves toward the center also makes \(0\) a common sink.

Nevertheless:

\[
\#\{P:\{1,2,3\}\subseteq P\}=0,
\qquad
\#\{\text{supplied fillers}\}=0.
\tag{153.3}
\]

Thus a clique, a Helly point, a common sink, or a named horn boundary does not
create a joint displayed patch or higher filler.

## 7. Independent review

The clean reviewer imports no Work-153 production code.  It independently
enumerates every labelled tree through order five, checks every connected
patch and patch triple, reruns the three bounded minimality searches, and
reconstructs the eight Work-137 path words from the pinned upstream report.

```text
clean labelled trees                              146
clean path-pair checks                            1356
clean connected patches                          2206
clean signature pairs                           16218
clean patch triples                             75961
clean pairwise-intersecting triples             33698
clean hull/signature/Helly failures                 0 / 0 / 0
```

Only after sealing that report does the reviewer import the production module
and compare twelve public claims.  All comparisons pass.

## 8. Formal result

`env-lean/EnvLean/BranchingReconstruction.lean` proves without proof escapes:

- a terminal hull equals a patch from the inside and spanning hypotheses;
- equal complete terminal signatures reconstruct equal patches;
- all three leaf pairs in the star are co-displayed;
- no declared star patch jointly displays all three leaves;
- the star center lies in every declared patch;
- the declared filler type is empty; and
- the diamond, disconnected-patch, and sink-only collisions are literal.

This formalization freezes the logical core and the exact finite controls.  It
does not turn the pilot into a theorem about arbitrary DAGs or all complexes.

## 9. Frozen artifacts

- `apoly/branching_reconstruction.py` — exhaustive tree/patch screen,
  Work-137 adapter, minimal controls, and attack suite;
- `apoly/branching_reconstruction_review.py` — independent finite review and
  public comparison;
- `env-lean/EnvLean/BranchingReconstruction.lean` — formal reconstruction core
  and finite controls;
- `experiments/exp168_branching_reconstruction.py` — release gate; and
- this report.

The production report is

```text
Coh_poly/work153-branching-reconstruction/v1
74379d159f8db25fd07fcbbfed6ae153a19e07fb4b8882fb9f297eeb14cbe0fd
```

with source SHA-256

```text
933df200a2aeb60dcb1135d8d45de86165522af8bec659e1fa6bb0c040b0d21e
```

The independent review digests are

```text
clean     63d2291d02fbc564c16ba3c1c0e22a25ed34a49d8a30cb716bda71b500723b40
public    47a0674936febf22717bd8f3912fa1c85e7284de3693990a49f7d8576e6638b7
combined  1bf63281daf47772ad47cc8a7c63cee24c6439873d24ceb3358f343db018a977
```

The release gate passes

```text
126 passed, 0 failed; 19 attacks rejected
```

and the Lean module compiles with warnings as errors and no proof escapes.

## 10. Promoted claim and retained boundary

The promoted theorem is deliberately narrow:

> Complete intrinsic terminal leaves reconstruct nonempty connected induced
> patches in a finite tree, and labelled reconstructed patches recover all
> joint-display relations in that declared arrangement.

The following remain explicit nonclaims:

- no terminal reconstruction theorem for arbitrary DAGs;
- no reconstruction from disconnected patches or incomplete signatures;
- no inference of a patch from a global sink;
- no inference of joint display from a pairwise co-display clique;
- no inference of a joint patch from a Helly intersection point;
- no filler from a sink, clique, reconstructed boundary, or horn;
- no witness multiplicity, history identity, operation label, or higher cell
  from endpoint data.

The discovery is therefore not that terminal data is universally complete.
It is that a concrete convex/tree regime makes it complete for arrangement,
and that the exact failure modes outside that regime are already visible in
the smallest examples.
