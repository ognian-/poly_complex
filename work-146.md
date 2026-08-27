# Work 146 — typed defect ladder and the kernel connecting obstruction

Status: production, integration, formal core, independent review, and release
gate complete.

Date: 2026-08-27.

Twelfth and capstone work of the witnessed operation-fold geometry campaign.

Core artifacts:

- `apoly/typed_defect_ladder.py` — frozen child-report pins, a ten-panel typed
  screen, three new finite controls, and the exact Work-144 kernel connecting
  witness; and
- `env-lean/EnvLean/TypedDefectLadder.lean` — representative-level kernel,
  lift-obstruction, cycle-reflection, exactness, and exact Work-144 triangle
  theorems;
- `apoly/typed_defect_ladder_review.py` — independent reconstruction of the
  finite controls and lazy comparison of 29 central public projections; and
- `experiments/exp161_typed_defect_ladder.py` — exact release gate.

The report identifier is

```text
Coh_poly/work146-typed-defect-ladder/v1
```

and its frozen production digest is

```text
432fc251102ebc94b67932ed1a5ce8b0f22a9a14f60f0159f0fecaf118b58549.
```

The production source SHA-256 is

```text
6239d7922790487868bcf66b1785f2adf509a0670ac22f7b8d388a187a0c5582.
```

The build does not import or execute the child work modules.  It verifies
their frozen source and Lean hashes, retains their report identifiers and
digests, and computes only the new small cross-relational controls described
below.  In particular it does not replay the Work2 bulk experiments.

---

## 1. The screen is branched, not ranked

Works 135--145 found a common structural spine:

```text
typed occurrence
  -> history/path
  -> joint display
  -> supplied filler
  -> integral chain data
  -> comparison-map kernel/cokernel.
```

They also found typed side branches:

```text
factorization and representation
jet and domain semantics
Hodge, carrier metric, and curvature
coefficient compatibility.
```

Work 146 packages these findings as a ten-panel defect screen.  The word
“rung” orders the report, not the mathematical objects.  The report therefore
freezes all four boundary fields as false:

```text
screen_is_rank             false
global_cocycle_claimed     false
common_population          false
correlation_computed       false
```

No rung is a `RankRef`, an occurrence degree, or an attempt to place all
lineages in one scalar ontology.

---

## 2. The ten panels

| panel | exact evidence | earned boundary |
|---:|---|---|
| 1 | Work-136 parity nerves and Work-137 path/branch controls | pair shadows and common descendants do not determine joint display or path context |
| 2 | Work-141 link defects and the Work-145 open operation diamond | a closed lower boundary does not supply a native filler |
| 3 | Work-138 P3/P4 and Work-140 unit/double/zero attachments | rational rank must be refined by Smith factors and lattice index |
| 4 | Work-139 native-to-Cech and Work-144 colored-to-neutral maps | comparison defects have distinct kernel and cokernel directions |
| 5 | Work-144 circuit, AC, representation, and quadratic panels | factorization remains typed by the represented object and operation signature |
| 6 | Work-143 tree, quotient, copy, EML, and direct-five carriers | equal semantics need not identify representations, sharing, or distortion |
| 7 | Work-132/143 value and first-jet semantics | value, jet, domain, and branch data remain separate |
| 8 | Work-141 P3/P4 Hodge controls | real Hodge data does not detect integral saturation or torsion |
| 9 | Work-142 carrier controls and Work-145 carrier collapse | carrier geometry and operation/history geometry are distinct measurements |
| 10 | Work-145 frozen/current boundary and Work-135 ETP/EML boundary | cross-line transport requires a literal map or an explicitly shared semantic object |

The ten panels are not asserted to be statistically comparable.  Each
availability row has only two populated measurement families, so no complete
common population exists and no correlation statistic is manufactured.

---

## 3. New exact control: an open and a filled diamond

Use vertices \(s,a,b,t\) and edges

```text
s -> a,  a -> t,  s -> b,  b -> t.
```

With those orders the boundary map is

\[
d_1=
\begin{pmatrix}
-1&0&-1&0\\
1&-1&0&0\\
0&0&1&-1\\
0&1&0&1
\end{pmatrix}.
\]

It has rank \(3\).  Without a declared two-cell the chain ranks and homology
are

\[
(4,4),\qquad H_\bullet=(\mathbb Z,\mathbb Z).
\]

The two directed length-two histories and their common sink therefore leave
one integral loop.  They do not fill it.

The independent filled control supplies one primitive two-cell with boundary

\[
d_2(1)=(1,1,-1,-1).
\]

Direct multiplication gives \(d_1d_2=0\).  The filled ranks and homology are

\[
(4,4,1),\qquad
\operatorname{rank}(d_1,d_2)=(3,1),\qquad
H_\bullet=(\mathbb Z,0,0).
\]

The comparison is deliberately literal: supplying one cell changes the
complex.  A common sink, a square-shaped confluence boundary, and a formal
horn remain evidence of a boundary only.

---

## 4. New exact control: saturation before ontology

The three rank-one attachments

\[
[0],\qquad[1],\qquad[2]
\]

have the following exact screen:

| map | rational rank | nonzero Smith factors | cokernel |
|---|---:|---|---|
| `[0]` | 0 | `()` | \(\mathbb Z\) |
| `[1]` | 1 | `(1)` | \(0\) |
| `[2]` | 1 | `(2)` | \(\mathbb Z/2\) |

The unit and doubled attachments have the same rational rank and different
integral outcomes.  This recovers the sharp Work-140 control without
re-executing it.  Work-138 P4 has a matching order-two saturation signature,
but no carrier map identifies P4 with the doubled shell.  Equal signatures
are comparisons, not ontological equalities.

---

## 5. The Work-144 short exact kernel complex

The main positive result is obtained from the exact colored and neutral
boundary matrices frozen in Work 144.  Let

\[
F:C^{\mathrm{col}}_\bullet\longrightarrow C^{\mathrm{neu}}_\bullet
\]

be the color-forgetting chain map.  Its degree ranks are

\[
(5\to5),\qquad(9\to6),\qquad(3\to3),
\]

and all three maps are surjective.  In degrees zero and two they are the
identity.  In degree one,

\[
F_1(v_0,\ldots,v_8)
=
(v_0+v_1,v_2+v_3,v_4+v_5,v_6,v_7,v_8).
\]

Consequently

\[
0\longrightarrow K_\bullet
\longrightarrow C^{\mathrm{col}}_\bullet
\overset F\longrightarrow C^{\mathrm{neu}}_\bullet
\longrightarrow0
\]

is a literal short exact sequence with

\[
\operatorname{rank}K_\bullet=(0,3,0),
\qquad H_1(K)=\mathbb Z^3.
\]

A convenient kernel basis is

\[
k_0=v_0-v_1,
\qquad k_1=v_2-v_3,
\qquad k_2=v_4-v_5.
\]

The neutral top generator

\[
z=(1,-1,1)
\]

is a cycle.  Its unique degree-two colored lift is the same coordinate
vector, but its colored boundary is

\[
b=(1,-1,-1,1,1,-1,0,0,0)\ne0.
\]

Color forgetting kills this boundary:

\[
F_1(b)=0,
\]

and in the kernel basis

\[
b=k_0-k_1+k_2.
\]

Thus the connecting map sends

\[
\delta[z]=(1,-1,1)\in H_1(K)=\mathbb Z^3.
\]

Its Smith factor is \(1\), so it is primitive and injective.  Its cokernel is

\[
\operatorname{coker}\delta\cong\mathbb Z^2,
\]

exactly the colored \(H_1\) computed in Work 144.  The same short exact
sequence explains simultaneously

\[
H_2(C^{\mathrm{col}})=0,
\qquad
H_2(C^{\mathrm{neu}})=\mathbb Z,
\qquad
H_1(C^{\mathrm{col}})=\mathbb Z^2.
\]

At the induced-homology level, the same map has

\[
\operatorname{rank}\ker H(F)=(0,2,0),
\qquad
\operatorname{rank}\operatorname{coker}H(F)=(0,0,1).
\]

These are not the kernel-complex ranks: (H_1(\ker F)=\mathbb Z^3), while
(\operatorname{coker}\delta=\mathbb Z^2).  Keeping all four quantities
separate is part of the theorem.

This is the strongest new unifying result of the capstone: forgetting typed
occurrence colors creates a kernel history complex, and the boundary of a
chosen lift is the exact obstruction to lifting a neutral cycle.

It also identifies why cycle reflection fails in this instance: (F_1) is
surjective but not injective, and the nonzero lift boundary lies precisely in
its kernel.  The formal surface below proves the scoped representative-level
injectivity statements; it does not advertise an arbitrary-degree theorem.

### 5.1 Formal representative-level theorem

The formal surface packages two three-term additive chain complexes and a
chain map as an explicit `Ladder`.  It proves, without constructing a full
homology quotient or long exact sequence:

1. the boundary of a chosen lift of a closed target chain is a literal
   degree-one kernel element and a source cycle;
2. defects from two lifts differ by the kernel boundary of their degree-two
   difference;
3. a chosen defect is a kernel boundary if and only if the target has a
   closed source lift;
4. injectivity of the degree-zero forgetting map reflects degree-one kernel
   chains to source cycles;
5. injectivity of the source degree-two boundary makes a vanishing defect
   force the target representative to be zero; and
6. under explicit target-one exactness and degree-two surjectivity, every
   closed source one-chain reduces to a kernel cycle modulo a source
   boundary.

The exact triangle specialization then proves the three forgetful maps
surjective, the degree-zero and degree-two kernels zero, the degree-one
kernel generated integrally by the three pair differences, and the exact
connecting column \((1,-1,1)\).  It also proves that this column is primitive,
is not in the doubled image, and becomes doubled only after multiplication by
two.  Quotient coordinates give the formal representative-level version of
the computed \(\mathbb Z^2\) cokernel.

The Lean source has SHA-256

```text
d0346b2bc1c633e99915674bf4c665eabcbb92ef826a2d555f9e195748296759.
```

It contains no `sorry`, `admit`, custom axiom, or `unsafe` declaration.  The
formal result is deliberately scoped below a full long exact sequence and
does not instantiate itself on Work139, Work140, Work145, Work2, ETP, or EML
without their literal adapters.

---

## 6. Two opposite comparison-map defects

Work 139 and Work 144 now fit in one comparison vocabulary without being
identified.

### Work 139: annihilation

The native complex has

\[
H_2\cong\mathbb Z^{21},
\]

while the normalized complete Cech target is contractible.  The induced
(H_2) map has rank zero.  Its defect is on the source side: native classes
are annihilated by semantic completion.

### Work 144: failure to lift

The colored source has \(H_2=0\), while the neutral target has

\[
H_2\cong\mathbb Z.
\]

Its defect is on the target side: the neutral cycle has no colored cycle
lift, with obstruction \((1,-1,1)\).

Calling both “completion defects” would erase the useful distinction.  The
report records homology kernel and cokernel directions separately.  Work
140's mapping-cone language remains a further comparison tool, not a claim
that either map is a literal pair inclusion.

---

## 7. Coefficient compatibility is a gate

The production report admits only these cross-line coefficient situations:

1. identity coefficients for the integral chain comparisons;
2. Work-139's explicit native-to-Cech chain map;
3. a common safe-real value/JVP codomain for EML and direct-five, with no
   carrier map;
4. no map from Work2's \(F_2^4\)/XOR weight to the current
   \(\mathbb Z^3\)/addition weight; and
5. no interpretation from a single ETP magma operation to the separately
   typed ring operations used by the circuit panel.

The last two are stored as `ABSENT`, not as work left implicit.  Shared words
such as “history,” “fold,” or “factorization” do not create a coefficient
homomorphism.

---

## 8. What is now unified

The campaign supports one common operational pattern:

\[
\boxed{
\text{occurrences}
+\text{ histories}
+\text{ joint witnesses}
+\text{ supplied higher cells}
+\text{ integral comparison maps}.
}
\]

Within that pattern:

- the main polynomial line supplies typed evaluation and circuit
  factorization;
- ETP supplies a one-operation term and AC-history chart;
- EML supplies a uniform analytic refinement chart with domain and branch
  guards;
- the Work2 line supplies the strongest topology of histories, inverse
  defects, joins, and compatible-choice obstructions;
- occurrence partitions and colored folds supply native higher chain
  complexes;
- Hodge and carrier geometry add typed measurements; and
- comparison maps record exactly what each change of representation forgets,
  kills, or fails to lift.

The kernel connecting construction is the first place where occurrence
typing, folding, homology, and a literal comparison map yield one theorem
rather than merely neighboring evidence.

---

## 9. Retained theorem boundary

Work 146 does not claim:

- one global defect group or cocycle;
- one factorization rank or object-per-dimension ontology;
- a correlation between curvature, Hodge data, compiler distortion,
  factorization, and semantics;
- that common sinks, cliques, closed shells, or horns supply native fillers;
- that a degreewise-surjective chain map is a quasi-isomorphism or reflects
  cycles;
- that semantic completion restores missing native cells;
- that rational Hodge data detects integral saturation or torsion;
- that equal Smith signatures identify carriers;
- that a polynomial, circuit, chain, AC, or algebraic-relation factorization
  are the same type of object;
- that a quadratic relation selects a root;
- that value/JVP equality supplies an EML-to-direct-five carrier map;
- that zero carrier distance identifies decorations or operation histories;
- a Work2-to-v4 coefficient map, an ETP-to-EML adapter, or an all-lineage
  equivalence;
- an all-arity, CAT(0), arbitrary-descendant, global-coherence, or complete
  rewrite theorem; or
- a replay of the Work2 experiments.

The capstone freezes a useful common interface and one exact connecting
theorem.  It leaves the ontology open for the next discovery campaign.

---

## 10. Executable boundary

The production self-check and formal release checks verify:

- all twelve child production pins and eleven available Lean pins;
- the Work2/current/common-ancestor lineage pins;
- the ten distinct typed panels;
- the explicit absence of the two cross-coefficient adapters;
- the two Work-144 chain squares;
- the colored and neutral boundary ranks;
- the kernel basis and connecting coordinate;
- the open/filled diamond homology;
- the `[0]`, `[1]`, and `[2]` Smith controls;
- the opposite Work-139/144 defect directions;
- the sparse availability table;
- the representative-level Lean lift criterion and exact triangle instance;
- 29 independently reconstructed public comparisons;
- eleven clean-room and twelve production overpromotion attacks; and
- one additional release-gate resealing attack.

No historical theorem is accepted or rejected by re-running a former
experiment.  Its frozen report is the evidence boundary; the new computation
tests only the relations introduced in Work 146.

The final review source SHA-256 and its independent seals are

```text
review source  b3959ab67c5c69697d8e53ea61b9bd3b4fbf541ae1ec717cb532047534d17656
clean          e1b4e7032b9d786545c675370ea7b960191e32ac1b4bd71129ffa8edc87bf273
public         8ae258b4c8470c1f45effee4e9ea7df644a5ae7570d5db14fd4cf856568c3994
combined       08dee448f6ebd6e5fd642eacddd9496d88737e5778dbb7c9541cff9e3ae107ad
```

The final release gate reports 82 passes, zero failures, and 24 rejected
attacks (twelve production, eleven clean-room, and one gate-level resealing
attack).  Its fresh Lean changed cone compiles with warnings as errors and no
proof escape.
