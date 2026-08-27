# Work 166 — type-safe transfer with HDAG folds

Status: complete.

Date: 2026-08-27.

Tenth work of the Faithful Core / Typed Defect Fiber campaign.

## 1. Outcome

Work 166 finds one strong shared architecture and one decisive type boundary.

The shared architecture is a proof-relevant realization map

\[
q:\text{lineages}\longrightarrow\text{semantic morphisms}.
\]

Its fibers retain alternative histories; a section selects a faithful core;
and its kernel-pair Čech nerve supplies formal coherence between histories
with one semantic realization.  This literally instantiates Works 158, 163,
and 165.

The type boundary is equally important:

\[
\boxed{
q^{-1}(s)\text{ is a set of realizations},
\qquad
P_m\text{ is an integral chain complex of fold states}.}
\tag{166.1}
\]

They are related parts of one layered theory, not two names for one object.

```text
read-only HDAG papers pinned                   3
paper anchors checked                         9
bounded lineage words                        40
semantic morphisms                            6
kernel-pair edges                           334
supplied Cech 2-cells                       3118
boundary / horn checks                      9354
shortest faithful cores                       9
symmetry-fixed shortest cores                 0
instantiated transfers                        7
guarded transfers                             7
preview claims excluded                       2
```

## 2. Read-only paper cut

The following external files were read and hash-pinned without modification:

```text
3471b905651e29fdcb08fde1ad5d4d685cc29abcc8a4d1170076ee4e3f029ea5  paper1.tex
6e052440b118e64276a328769d7fd50ea3b6083a7a461a8cd435ebeed6da65b3  paper2.tex
39d05dd57cf1c16c6872b910fd3eaa8fa42fda6bb30697ca145bb22e5e7293bc  paper3_preview.tex
```

Nine exact anchors cover the witness predicate, coherence obstruction,
fingerprint sufficiency, the path-exactness definition, conditional
self-witnessing and its nonconverse, complete lineage, partition forests, and
the explicit provisional warning.  The papers' large enumerations were not
replayed: this work tests theorem interfaces with a new small fixture.

## 3. Bounded complete-lineage model

Let `a,b,c` be the three transpositions of three occurrences.  Enumerate all
words of length at most three and realize them by permutation composition:

\[
q:W_{\le3}(a,b,c)\longrightarrow S_3.
\tag{166.2}
\]

There are 40 words and six realized permutations.  The fiber census is

\[
2\times3,\qquad1\times4,\qquad3\times10.
\tag{166.3}
\]

Thus all 40 forward and backward dependent-sum reconstruction checks pass.
There are

\[
4\cdot10^3\cdot3^2=36{,}000
\]

set-theoretic sections.  Restricting to minimum word length leaves nine
sections, each a six-word faithful core with total length seven.

Conjugation by `S3` relabels generators and semantic permutations.  Across
324 action checks the nine shortest cores form three orbits of size three,
with no globally fixed core.  Hence canonical semantic morphisms coexist
with noncanonical optimal implementations, already in this tiny exact model.

## 4. Descent separates semantics from provenance

The kernel pair contains 334 same-realization pairs.  The semantic predicate
“has this realized permutation” is constant on every fiber.  The provenance
predicate “the word contains generator `a`” is not: it fails 142 fiberwise
descent checks.  The smallest collision is

\[
q(\epsilon)=q(aa)=\mathrm{id},
\qquad
\epsilon\text{ does not contain }a,
\quad aa\text{ does}.
\tag{166.4}
\]

This gives a precise version of complete lineage's role.  Semantic properties
may descend through `q`; execution/provenance properties generally remain on
its dependent fibers.

The global 40-to-6 release is not a faithful interface.  Work 155's faithful
adapter applies only after a section selects a six-word core.

## 5. Čech coherence is formal, not historical exactness

The bounded realization has

\[
\sum_s|q^{-1}(s)|^2=334
\]

kernel-pair edges and

\[
\sum_s|q^{-1}(s)|^3=3118
\]

literal comparison 2-cells.  All 9,354 boundary checks pass, and deleting
each of the three faces yields 9,354 uniquely filled 2-horns.

This is an exact new instance of Work 163's generic construction.  It also
clarifies the scope of that theorem.  The cells certify coherence among
alternative representatives of one declared quotient.  They do not certify
that a recombined history occurred in the source data.

The HDAG coherence example is reconstructed separately:

```text
input histories    (x,y'), (y',z'), (x,z')
candidate history  (x,y',z')
realized pairs      3 / 3
realized triple     no
```

Thus pairwise witness data—even if equipped with comparison 2-cells—does not
imply joint exactness.

## 6. Exactness is a strict typed hierarchy

Paper 2's three levels transfer directly when the objects are kept as
multisets and supports:

\[
\boxed{
\text{path-multiset-exact}
\Longrightarrow
\text{path-set-exact}
\Longrightarrow
\text{image-valid}.}
\tag{166.5}
\]

Four finite cases witness both strict converses:

| case | image valid | set exact | multiset exact |
|---|---:|---:|---:|
| `x,x,y` versus `x,x,y` | yes | yes | yes |
| `x,x,y` versus `x,y` | yes | yes | no |
| `x,y` versus `x,y,z` | yes | no | no |
| `x,y` versus `x,z` | no | no | no |

The fingerprint is therefore not bookkeeping around the quotient.  It is the
extra semantic object needed to retain multiplicity.

## 7. P4 is the literal theorem bridge

The strongest theorem-level bridge to the other project is already present
in Work 138: through arity four, the neutral occurrence complex is naturally
`S_m`-equivariantly integrally chain-isomorphic to the partition–forest
complex.  Consequently the exact order-two class

\[
H_2(P_4)=\mathbb Z/2
\]

is one shared, type-matched theorem object rather than an analogy.

Work 160 uses that same neutral rank profile `(15,31,33,16)` as the target of
both colored releases.  Its two nonzero connecting classes therefore give a
reusable theorem schema for HDAG work:

> a degreewise-surjective chain release with a target class having no closed
> lift admits no chain section.

No new HDAG nonsplitting theorem is claimed because no additional paper map
with those literal hypotheses was supplied here.

The distinction with complete-lineage fibers survives: their Čech completion
is formal quotient coherence, while `P4` retains positive integral torsion.

## 8. Indexed transfer

Work 165's pointwise theorem applies verbatim to the word realization.  Three
reindexings of five-word batches over all 40 cyclic seeds give 600 commuting
release checks and zero failures.  This is the first concrete indication that
complete-lineage semantics can sit inside the virtual indexed-complex layer
without materializing a global family.

It is not yet an HDAG schedule theorem: no dependence order or transaction
schedule is represented by this pointwise test.

## 9. Transfer ledger

Seven interfaces instantiate with literal hypotheses:

1. dependent-fiber reconstruction of lineage words;
2. section/faithful-core correspondence for selected implementations;
3. kernel-pair Čech 2-cells;
4. pointwise indexed realization and reindexing;
5. multiset/set/image exactness;
6. the pairwise-without-joint coherence obstruction; and
7. the Work138 partition–forest adapter and its shared P4 torsion.

Seven nearby claims remain guarded:

- Work 160's nonsplitting theorem has no new HDAG chain arrow to consume;
- Work 163 does not provide the all-length Čech nerve of Paper 3;
- realization fibers and partition–forest chain complexes have different
  types;
- optimization ties select no canonical implementation;
- Work 164's finite graph metrics are not Hodge metrics;
- the global lineage release is lossy, not faithful; and
- no EML-to-HDag semantic adapter has been constructed.

The signed-component recursion and `T9` statement are excluded because the
preview explicitly marks them provisional.

## 10. Formal theorem and independent reconstruction

[HdagTypedTransfer.lean](env-lean/EnvLean/HdagTypedTransfer.lean) proves
without proof escapes:

- the multiset-to-set and set-to-image implications;
- the three-pair/no-joint coherence fixture; and
- a collision theorem excluding global faithfulness.

The clean reviewer independently reconstructs the 40 words, six fibers,
36,000 section count, all nine shortest cores, the full symmetry action, all
3,118 triples, the exactness hierarchy, the coherence example, and the P4
bridge before importing Work 166.

```text
clean     e80a3293f43785992df9ee2d110fd309cdf35b1fe57db1cc16764cf9cde74a8e
public    28ec41d738e2abf0fe89f38eaf77c19baf21f596e0b73d93a9d7f397341204e8
combined  e219f64954046fa045b777092ffb2c5749a552d7ee1369acbcc48a911558d8b4
```

Frozen artifacts:

```text
production  a029a69a80f2584e627729ead7aad4ee13c0b7d4ff2e12abae0c01df97fbeab0
review      0024d05829856e6ce49ae3a7004a87dadd4950f2510ecc0190eeec451ac2430b
Lean        cb7bfdd8f703d5ba31fcdd9357d1b831460f3b1f69c94d481154781aff017617
```

The production identifier and digest are:

```text
Coh_poly/work166-hdag-typed-transfer/v1
6411241cc7e868f045f2d3c635ab84ac789769d96a7c93edb57ded8de6bdb9a3
```

The release gate passes:

```text
116 passed, 0 failed; 20 attacks rejected
```

## 11. Consequence for the unified direction

The transfer reveals a candidate bare essence that is stronger than an
evolution sequence but narrower than a premature universal ontology:

\[
\boxed{
\begin{array}{c}
\text{proof-relevant realizations}\xrightarrow{q}\text{semantic interface}\\
\text{dependent fibers retain lineage and alternatives}\\
\text{Čech cells organize equivalence inside each fiber}\\
\text{sections expose executable faithful cores}\\
\text{separate state complexes carry chain topology}.
\end{array}}
\tag{166.6}
\]

This architecture genuinely joins the main poly line, complete HDAG lineage,
the Work2 topological line, and symbolic indexed computation.  It also tells
Work 167 what may be promoted: the realization/interface/fiber/core pattern
and the strict distinction between formal quotient coherence, semantic
exactness, and state-complex topology.

## 12. Retained nonclaims

Work 166 does not claim:

- that the bounded `S3` model replays the papers' 7,440-morphism census;
- an all-length Čech or global contractibility theorem from Work 163;
- that every object called a fiber is the same mathematical type;
- that pairwise coherence proves joint semantic exactness;
- a Hodge theorem from finite shortest-path metrics;
- a global faithful adapter before choosing a section;
- an EML/HDAG identity or typed adapter; or
- either provisional Paper-3 claim.
