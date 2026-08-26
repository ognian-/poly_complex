# Work 137 — Conditional path self-witnessing

## 1. Outcome

Work 137 completes OFG2 on one deliberately narrow carrier:

> For a finite acyclic directed class graph, if the support of the normalized
> contiguous intervals of the source path histories is exactly the support of
> all nonempty directed quotient paths, then source-before is strict quotient
> reachability.  For distinct endpoints, source co-display is therefore
> quotient comparability.

This is an executable and formally transported theorem about a
**source-interval language**.  It is not a theorem about arbitrary trees,
circuits, EML syntax, polyhedra, native 2-cells, or semantic equality.

The production instance is the Work-126 parallel `E4` short/long family
already imported by Work 135.  No historical experiment was broadly replayed.
The existing typed histories and their final occurrence quotient are the
literal inputs.

The release gate reports:

```text
Summary: 80 passed, 0 failed; 15 attacks rejected
```

The independently implemented reviewer has digest

```text
b96265dd19e4e12577e22b11a2a8259f8af41614f765faa12245cfa2d06fd0aa
```

and the production report has digest

```text
6711798b2392c88c0737c6264aee3204a7f726cf5f99c0cb8b7d613e471b7e7e
```

## 2. The exact language

Let (K=(V,E)) be the internal directed occurrence-class graph of the final
fold.  The present theorem uses two finite languages.

For every source history (h=(v_0,ldots,v_n)), first map occurrences through
the quotient, collapse only consecutive repetitions, and enumerate every
nonempty contiguous interval.  Their multiset is

\[
\mathcal I_H.
\]

Independently enumerate every nonempty directed path of the finite DAG (K):

\[
\mathcal P_K.
\]

The load-bearing executable hypothesis is support equality,

\[
\operatorname{supp}(\mathcal I_H)
=
\operatorname{supp}(\mathcal P_K).
\tag{137.1}
\]

It is deliberately not multiset equality.

For distinct classes (a,b), define

\[
\begin{aligned}
\operatorname{Before}_H(a,b)
&\iff
\text{some source interval contains (a) before (b)},\\
\operatorname{Reach}^+_K(a,b)
&\iff
\text{there is a nonempty directed path from (a) to (b)},\\
\operatorname{CoDisplay}_H(a,b)
&\iff
\text{some source interval contains both (a,b)},\\
\operatorname{Comparable}_K(a,b)
&\iff
\operatorname{Reach}^+_K(a,b)
\lor
\operatorname{Reach}^+_K(b,a).
\end{aligned}
\]

Equation (137.1), incidence-image validity, and exhaustive quotient-path
enumeration give

\[
\boxed{
\operatorname{Before}_H(a,b)
\iff
\operatorname{Reach}^+_K(a,b)
}
\tag{137.2}
\]

and hence

\[
\boxed{
\operatorname{CoDisplay}_H(a,b)
\iff
\operatorname{Comparable}_K(a,b).
}
\tag{137.3}
\]

The diagonal is excluded.  Reachability is strict rather than reflexive.

## 3. Literal Work-126 instance

The internal collar-free quotient has four classes:

```text
S  = etp/short-0
L0 = etp/long-0
L1 = etp/long-1
C  = etp/common-final
```

and three internal directed seams:

```text
S  -> C
L0 -> L1
L1 -> C
```

The two source class histories are

```text
S  C
L0 L1 C
```

The two separately namespaced source collars and two separately namespaced
target collars remain outside this named internal scope.  Forgetting those
four collar incidences is explicit; it is not a quotient identification.

Closing the two histories under nonempty contiguous intervals gives nine raw
records and eight path words.  Exhaustive directed-path enumeration of the
quotient also gives eight path words:

| inventory | raw records | support |
|---|---:|---:|
| source intervals | 9 | 8 |
| quotient directed paths | 8 | 8 |

The supports are identical.  The multisets are not: the singleton `(C,)`
occurs once in each source history and once in the quotient language.

The exact relation census is:

| relation | pairs |
|---|---:|
| direct ordered seams | 3 |
| strict ordered reachability | 4 |
| source co-display | 4 |
| quotient comparability | 4 |
| common-descendant relation | 6 |

All six class pairs have a common descendant because every branch reaches
`C`.  The two cross-branch pairs

```text
S,L0
S,L1
```

are nevertheless neither comparable nor co-displayed.  Thus “both reach the
output” is not the terminal-reachability relation in the theorem.

## 4. Multiplicity is genuinely extra information

The literal fixture is already support-exact and multiset-inexact because of
the duplicated singleton `C`.  This proves that path-multiset equality is not
needed for the boolean relations (137.2)–(137.3).

A separate nondegenerate control duplicates the interval

```text
S C
```

without changing support.  The source witness count for the pair `S,C`
becomes two while the quotient-path count remains one.  The boolean theorem
still holds.

Therefore reachability reconstructs boolean ordered and unordered pair
support.  It does not reconstruct:

- path multiplicities;
- witness counts;
- source history or lift identifiers;
- joint display above arity two;
- native higher cells;
- semantic equality.

## 5. Exactness-failure control

A hypothetical quotient edge

```text
S -> L1
```

is added only to a negative graph control; no operation-fold mutation is
admitted.  The original source intervals still map to directed paths, but the
quotient language gains exactly

```text
S L1
S L1 C
```

and comparability gains the reach-only pair `S,L1`.

Thus source-incidence soundness proves only the forward inclusion

\[
\operatorname{Before}_H\subseteq\operatorname{Reach}^+_K.
\]

Path-support exactness, or an equivalent endpoint-lift completeness
hypothesis, is needed for the reverse inclusion.  Certificate construction
fails closed on this control.

## 6. Branching-tree control

The literal Work-132 named source history contains the induced corolla

```text
log -> add <- y
```

The derived path ensemble consists of `log,add` and `y,add`; its interval
support is exactly the five directed paths of the corolla.  On that derived
path carrier, the path theorem works.

The original three-node tree patch, however, jointly displays all three
pairs.  Its siblings `log,y` co-occur but are incomparable:

| carrier reading | displayed/comparable pairs |
|---|---:|
| whole source-tree patch | 3 |
| derived path ensemble | 2 |

The exact structural mismatch is

```text
log,y
```

and both siblings have the common descendant `add`.  The path certificate is
therefore explicitly inapplicable to the whole-tree display.

This is the load-bearing warning for EML trees, sharing DAGs, factorization
trees, and polyhedral patches: their displayed-subcomplex relation must be
carried separately.

## 7. Pair equality has no converse

The Work-136 even checkerboard is projected to the ordered spine

```text
ROOT -> A_i -> B_j -> C_k -> LEAF
```

with all binary seams between adjacent layers.  The source retains the four
even-parity complete paths; the quotient admits all eight complete paths.

After interval closure:

| inventory | support |
|---|---:|
| even-parity source intervals | 44 |
| quotient directed paths | 60 |
| terminal-only words | 16 |
| terminal-only complete paths | 4 |

The 16 extensions consist of four missing `A-B-C` words and their prefixed,
suffixed, and complete collar variants.  Nevertheless:

- all 12 internal cross-layer pair entries agree;
- all 25 collar-aware pair entries agree.

Consequently,

\[
\boxed{
\text{pair-table equality does not imply path-support exactness.}
}
\tag{137.4}
\]

The `A-C` triangle seam from Work 136 is not used; this is a path-spine
projection rather than a relabeling of the original triangle carrier.

## 8. Work-44 consequence

The Work-44 exact-edge fold supplies a larger native control without replaying
the old Sage or homology computations.  Its 166 named cell arms induce:

| inventory | count |
|---|---:|
| exact edge classes | 111 |
| direct adjacent pairs | 71 |
| source co-display pairs | 77 |
| quotient comparable pairs | 124 |
| reach-only pairs | 47 |
| source interval support | 188 |
| quotient directed-path support | 236 |
| terminal-only paths | 48 |

All 48 old lineage extensions are recovered exactly.  They remain native
paths in (F_x), and Work 136 already established that none is a semantic
native-replay phantom.  Work 137 adds the pair-level diagnosis: all 47 pair
errors are reach-only, with no source-only pair.

The Work-44 exact-edge fold is therefore not path-set exact on the selected
cell-arm lineage, and its reachability relation is not self-witnessing there.
The finite arity-four arm-window observation remains a local census rather
than a global witness-arity theorem.

## 9. Formal result and boundary

`ConditionalSelfWitnessing.lean` proves, without axioms or proof escapes:

1. strict order inside a path implies endpoint membership;
2. two distinct members of a list occur in one strict order;
3. pair co-display on path words is comparability in their induced order;
4. exact canonical path support transports ordered source-before to a supplied
   reachability relation;
5. the symmetric conditional self-witnessing theorem;
6. the fork-sibling counterexample;
7. the failure of the pair-shadow converse.

The formal theorem treats `ReadsReachability` as an explicit hypothesis.  The
Python certificate discharges its finite instance by exhaustive enumeration
of every nonempty directed path of the literal DAG.  Lean therefore proves the
generic transport theorem; it does not yet formalize the Python DAG enumerator
or its completeness proof end to end.

Five retained `#print axioms` queries report no axioms under Lean 4.33.0 with
warnings treated as errors.

## 10. Independent review and attacks

The clean-room reviewer does not import either Work-137 production module.  It
reconstructs the Work-126 class graph from Work 135, the Work-132 corolla from
its literal history, the parity spines from elementary parity enumeration, and
the Work-44 relations from frozen arm records.

It independently agrees on:

- `9 / 8 / 8` for E4 records/source support/terminal support;
- two common-sink false positives;
- two path words created by the hypothetical edge;
- the one sibling mismatch;
- parity `44 / 60`, 16 extensions, and four missing complete paths;
- Work-44 `188 / 236 / 48` and `71 / 77 / 124 / 47`.

The production gate additionally rejects sealed mutations of:

- boolean certificate fields by strings or integers;
- the path-specific carrier kind;
- terminal enumerator completeness;
- pair and common-descendant rows;
- theorem text, assumptions, and retained nonclaims;
- hypothetical-edge status;
- branching applicability;
- parity pair evidence;
- Work-44 lineage counts;
- cross-component arrow status.

## 11. Artifacts

Production:

- `apoly/path_self_witness.py`
- `apoly/path_self_witness_work137.py`

Independent review:

- `apoly/path_self_witness_review.py`

Formal proof:

- `env-lean/EnvLean/ConditionalSelfWitnessing.lean`

Release gate:

- `experiments/exp152_path_self_witness.py`

The gate is run with:

```bash
python experiments/exp152_path_self_witness.py
```

## 12. Promoted claims

Promoted:

1. the named Work-126 internal source-interval language is support-exact;
2. on that scope, source-before equals final strict reachability;
3. on that scope, source co-display equals final comparability;
4. interval-support equality is sufficient without multiset equality;
5. common-descendant, whole-tree co-display, and pair-table equality are three
   distinct insufficient substitutes;
6. Work-44 has exactly 47 reach-only pair errors and 48 path extensions on its
   selected arm lineage.

Retained:

- no self-witnessing theorem for trees, circuits, EML, or polyhedra;
- no converse from pair support to path support;
- no witness-count or joint-display reconstruction;
- no common-sink surrogate;
- no Work-44 semantic or native-cell promotion;
- no cross-component semantic arrow;
- no end-to-end Lean proof of the finite DAG enumerator.

## 13. Handoff to Work 138

OFG2 has isolated what reachability can reconstruct and what must remain in
the witness layer.  Work 138 can now change dimension without carrying a
hidden pairwise assumption into the occurrence fiber.

The next gate is the semantics-neutral (m\le4) occurrence-fold comparison:

1. enumerate pure occurrence-fold states and oriented histories independently;
2. construct their integral cellular boundary;
3. compare literally with the partition--forest complex (P_m);
4. decide whether the adapter is an integral chain isomorphism through
   (m=4), including the known \(\mathbb Z/2\) class;
5. map a repeated-subterm or explicit-copy Work-132 fixture only after the
   carrier, port, color, and incidence obligations pass;
6. contextualize the pure (P_4) result against deterministic Work-44
   occurrence neighborhoods without identifying the two carriers.

An exact first mismatch is a successful outcome and must be retained under
its failed hypothesis.
