# Theory318 — independent mixed-Hodge transfer source challenge

Role: bounded post-blind exact-source/atlas-adapter and orthogonal guard
reader. Baseline `bd5b584933c11071ea4db19db7654c45ce461434`.
The mirror was read-only; no download, corpus edit or theorem promotion.
Automatic_promotions=0.

## Verdict

The root's `theory318-transfer.md` correctly keeps its two advances separate:
an all-arity terminating **A-infinity** coefficient comparison, and a
choice-parametric geometric **unfiltered** CDGA homotopy. Neither result,
as currently specified, supplies a mixed Hodge diagram or DB comparison.
No blocking source mismatch was found. The text's refusal to infer W/F
compatibility or mixed Hodge formality is necessary, not merely caution.

## Exact source and passages

Read Pedro Magalhães, *Products in absolute Hodge cohomology and mixed
Hodge formality*, arXiv:2609.21034, exact mirrored source snapshot.
The metadata read does **not** state an arXiv version suffix, so none is
invented. The source archive hash and exact TeX hash identify the snapshot.

| TeX lines / label | Source requirement | Native comparison |
|---|---|---|
| 150–190, title/introduction | PL and smooth de Rham models are quasi-isomorphic; ordinary smooth-projective formality is weaker than mixed Hodge formality. | Supports the familiar unfiltered premise only; no new filtered theorem imported. |
| 278–296, filtered-complex definitions | Exhaustive/regular filtrations, d-strictness, and graded-piece quasi-isomorphisms are separate conditions. | Same ordinary cohomology does not verify a filtered quasi-isomorphism. |
| 297–337, `mhc-defi`, `del-vs-bei` | Rational/complex comparison arrows are W-filtered quasi-isomorphisms; four stated strictness conditions and graded purity hold. The convention is Beilinson's weight p, versus Deligne's p+n, with an explicit decalage. | The geometric homotopy deliberately forgets W/F. Its arbitrary primitives cannot establish these missing conditions. Do not mix the two weight conventions. |
| 340–374, `MHD-sec`, `Pinftymodel-defi` | Multiplication and comparison arrows belong to filtered CDGAs or **C-infinity** diagrams; every higher component has the specified W/F preservation and all comparison squares commute. | The terminating A-infinity map is a useful receiver-local result. An A-infinity theorem by itself does not supply the commutative higher/shuffle conditions or a rational/complex diagram. |
| 377–402, bar/cobar warning and `htt-theo` | The bar/cobar construction uses an enlarged category allowing weaker regularity; the transfer theorem starts with an already supplied mixed Hodge diagram. | The theorem cannot create the absent geometric filtered inputs from the root's unfiltered homotopy. |
| 404–437, `Pmhalgmodels-prop`, `Mhalgmodel-rema`, formality | The Hodge filtration of the model is twisted by its comparison isomorphism. Even separate filtered/bifiltered formality need not imply diagram formality. | Endpoint/comparison compatibility remains real debt after improving either individual endpoint. |
| 537–589, `Delcmpx-defi` | The DB cone uses W and F subcomplexes and the actual comparison arrows; diagram length and Tate shifts are retained. | An ordinary CDGA path in a common smooth target is not yet a map of these cones. |
| 835–855, path enrichment | The path object imposes W and rational/F endpoint conditions in a Hom receiver. | Merely using a parameter t and dt does not make the root's path a DB homotopy. |

Read intervals were 130–190,270–446,537–589,835–855, plus the metadata.
No theorem from a bibliography item cited inside the source was independently
verified or imported by this bounded read.

## Receiver-local check and precise remaining gates

The root's coefficient-first sign is consistent: for odd beta,
`D beta=d beta-beta' dt`, so `H(b)=beta+eta dt` has the required dt
coefficient precisely when `d eta=U+beta'`. Closedness gives
`dU=-R'`, and H3=0 supplies the degree-two eta. The analogous H5 argument
handles a. Thus the construction establishes its stated unfiltered
homotopy, with choices visible; the source gives no reason to enlarge it.

The sparse p2 theorem preserves its declared split weights on its own
coefficient algebra: the sole nonzero pair has total (W,F)=(6,3), matching
v. This observation is not a comparison between that coefficient algebra
and the actual projective-bundle PL/smooth models. No such arrow is supplied.

The next geometric gate is an actual W/F-compatible rational/complex
comparison diagram with associated-graded checks, primitive filtrations,
and endpoint maps. The next higher-algebra gate is explicit suspended-shuffle
compatibility if the sparse A-infinity map is to be used as C-infinity data.
Its very small support makes that a cheap targeted question, but this packet
does not promote it or identify the coefficient receiver with a geometric
mixed Hodge diagram.

## Orthogonal surprise / reopening insight

The overlooked risk is **comparison twisting**, not simply one more arity.
The source's model remark explicitly transports F through the comparison
isomorphism. Improving two endpoints independently can therefore leave the
essential gluing information untouched, even if both look formally split.
The source's relaxed-regularity warning gives a second concrete guard:
bar/cobar is not automatically an operation in the originally stated regular
MHC category. A future portable mechanism must name its actual filtration
category and comparison twist before reusing the equivalence theorem.

This echoes the new supported-geometry boundary-flux example: locally exact
or individually well-behaved pieces can retain nontrivial comparison data.
That is a receiver-level analogy and next guard, not a theorem connecting
Thom classes to mixed Hodge formality.

## Pins (raw-file SHA-256)

```text
a368975a6001ae521380c9bb2813280d2116621dfe54e86220a1f04a6ec3103c  ../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex
269af378e536c2049ae2e048164f154e9c5652b450add52b44c69735a0191b5b  ../poly-assist/sources/arxiv/2609.21034/metadata.md
c65dfffd7d846e225d485cbef9a755ab30c15b3e38a2033e72141498f7ba7604  ../poly-assist/sources/arxiv/2609.21034/source.tar
c568624ecd29a285c18d7dd5e04f493dfd1ae38da1a9102053dbda99f30b0c69  theory318-transfer.md
```
