# Work log — strict AC completion and the retained coherence obstruction

Status: complete and independently adversarially reviewed; findings fixed.

This stage implements the strict rewrite/rewrite part of Work 52 exactly and
then takes the obstruction exit required by `audit-3.md`.  It does not promote
either scoped ledger record.  The owned artifacts are:

- `apoly/ac_completion.py`: finitary linear AC unification, AC extensions,
  occurrence schemes, exact provenance-preserving deduplication, joins, and the
  theorem-hypothesis obstruction;
- `env-lean/EnvLean/ACCompletion.lean`: the primitive commutativity cycle and
  a deterministically selected size-minimal rewrite/equation peak;
- `experiments/exp67_ac_completion.py`: 46 deterministic fail-fast checks;
- this work log.

No shared ledger, coverage, aggregate experiment, `Confluence.lean`, or
`Capstone.lean` file is edited.  Exact integration proposals are in §8.

## 1. Fixed object and finitary AC unification

The presentation is exactly the Work-51 raw binary term algebra and no other
rewrite relation:

```text
t ::= variable | 0 | 1 | ADD(t,t) | MUL(t,t),

AZ: x+0       -> x
MO: x*1       -> x
MZ: x*0       -> 0
D:  x*(y+z)   -> x*y+x*z,
```

modulo the four explicit ADD/MUL associativity and commutativity equations.
The historical copying, negation, folding, collection/factoring, and inverse
rules remain absent.

For every AC-rooted rule `l -> r`, `EXTENDED_PATTERN_RULES` adds the single
Peterson--Stickel extension

```text
f(l,c) -> f(r,c)
```

with a fresh context variable `c`.  One layer is closed under further AC
extensions: `f(f(l,c),d)` is the existing extension instantiated at
`c := f(c,d)`, modulo associativity.  The eight patterns are therefore the four
base rules and four one-layer extensions, not a depth cutoff.

Every rule left-hand side is linear.  Before a pair is unified, its variables
are renamed apart.  The implemented unifier is complete for precisely that
critical-pair cut.  Given a flattened AC equation

```text
f(s_1,...,s_m) = f(t_1,...,t_n),
```

an atom in any common instance belongs to exactly one source argument on each
side, hence determines an edge `(i,j)` in `K_(m,n)`.  Grouping all atoms with
the same pair into one fresh parameter loses no generality.  Since this is an
AC semigroup without an empty term, every argument must meet an edge: the used
edges form a bipartite edge cover.  Conversely, an edge cover with one fresh
parameter per edge defines a unifier.  Recursing into rigid nonvariable
arguments handles simultaneous ADD and MUL nodes.

This is a structural finite construction in the sizes of the two patterns.  It
does not enumerate ground terms, choose a leaf bound, or widen variables up to
a requested depth.  The frozen sanity panels contain all 7 edge covers of
`K_(2,2)`, all 25 edge covers of `K_(2,3)`, one rigid-zero unifier, and 9 nested
MUL/ADD unifiers.  Nonlinear or non-renamed-apart calls fail explicitly instead
of being mislabeled complete.

The construction is the coefficient-one specialization of the finite AC
unification method in:

- Mark E. Stickel, “A Complete Unification Algorithm for
  Associative-Commutative Functions,” IJCAI 1975, pp. 71–76
  ([primary paper](https://www.ijcai.org/Proceedings/75/Papers/011.pdf)); and
- Gerald E. Peterson and Mark E. Stickel, “Complete Sets of Reductions for
  Some Equational Theories,” *J. ACM* 28(2), 233–264 (1981),
  [DOI 10.1145/322248.322251](https://doi.org/10.1145/322248.322251), in
  particular the regular/linear and AC extension results of Theorems 9.5 and
  10.5.

## 2. Occurrence completeness for strict rewrite/rewrite peaks

`ac_critical_occurrences` does not inspect only one right-associated
representative.  At every flattened AC node it includes:

1. the whole node;
2. every proper operand subset of cardinality at least two, because precisely
   such a submultiset can be exposed as one child of some binary AC
   representative; and
3. every recursive nonvariable occurrence in singleton operands.

Variable occurrences are excluded by the usual left-linearity argument.  A
rewrite inside the substituted variable can be replayed in every copy made by
the outer right-hand side.  At proof level those naturality/Peiffer diagrams
are separate from critical overlaps; this stage does not invent them.

The four base left-hand sides each have two nonvariable AC occurrences.  Their
four extensions each have five: the whole root, three two-operand root
submultisets, and the one rigid/nested nonvariable operand.  This covers nested
AC, every alternative binary representative, and unifiers that later identify
nominally distinct operands.

The exact census is:

| quantity | count |
|---|---:|
| ordered rule/occurrence/unifier origins | 814 |
| alpha/AC endpoint schemes after branch-exchange deduplication | 190 |
| trivial endpoint schemes retained | 25 |
| schemes whose source has identical AC operands | 26 |
| schemes involving at least one AC extension | 174 |

Every one of the 814 origins is retained as a `CriticalOrigin` inside its
deduplicated representative; the implementation does not replace provenance by
an unexplained count.  Endpoint deduplication is appropriate for the strict
class-level join question, while the exact origins remain available for review.
It is not claimed to identify proof paths modulo the AC generators.

## 3. Exact joins on the strict side

All 814 exact origins join.  The 190 alpha/AC representatives compress those
certificates without changing their endpoint diagrams.

For each branch, `deterministic_normalization` repeatedly takes a genuine
`one_step_reductions` step.  There is no maximum path length parameter.  Every
chosen step is checked to decrease the unrestricted Work-51 weight, so the path
terminates for the same global reason as Work 51.  If its two irreducible
endpoints differed modulo AC, the module would return that exact source and the
two distinct irreducible forms as the first obstruction in the deterministic
scheme order.

No such strict obstruction occurs:

| certificate family | certificates | total steps | maximum combined length |
|---|---:|---:|---:|
| all ordered origins | 814 | 4,046 | 16 |
| alpha/AC representatives | 190 | 1,016 | 16 |

Every step has matching source/target composition and a positive Work-51
weight drop.  An independent commutative-polynomial evaluator agrees on each
critical source and both branches.

These facts establish the finite strict endpoint calculation.  They do not by
themselves discharge the proof-level modulo-equations bridge required by Audit
3 or the selected coherent theorem.

## 4. The exact coherent-completion theorem and hypothesis map

The selected primary source is Benjamin Dupont and Philippe Malbos,
“Coherent confluence modulo relations and double groupoids,” *Journal of Pure
and Applied Algebra* 226 (2022), 107037,
[DOI 10.1016/j.jpaa.2022.107037](https://doi.org/10.1016/j.jpaa.2022.107037),
[arXiv:1810.08184v3](https://arxiv.org/abs/1810.08184).

The exact chain used for the audit is:

- Theorem 5.1.5, coherent Newman lemma modulo: termination plus local
  `Γ`-confluence gives `Γ`-confluence.
- Theorem 5.2.3, coherent critical branching lemma modulo: for a terminating
  polygraph modulo, local `Γ`-confluence is equivalent to critical
  `Γ`-confluence.  The definition immediately preceding it has two kinds of
  critical data: strict rewrite/rewrite branchings and rewrite/equation
  branchings.
- Theorem 6.2.2: if `P=(R,E,S)` is `E`-normalizing and `Γ`-diconvergent, then
  any Squier extension `S(Γ)` is coherent.
- Corollary 6.2.4: for a diconvergent, `E`-normalizing polygraph modulo and a
  family `Γ` of generating confluences, any Squier extension is coherent.

In the source's §5.1.2, `Γ`-diconvergent means both that `P` is
terminating and `Γ`-confluent and that the oriented modulo polygraph `E` is
convergent.  In §6.1 its Squier extension is explicitly

```text
E ⋊ Γ  union  Peiff(E^top,S*)  union  S(E),
```

so coherence of the equation presentation is a hypothesis/input, not a
consequence of joining strict rewrite/rewrite endpoints.

Here is the full project map:

| source hypothesis/data | project evidence | result |
|---|---|---|
| fixed finite primary presentation | four base `PatternRule`s | checked |
| finite AC extensions | four one-layer extensions, closed modulo AC instances | checked |
| finite complete AC unifiers for every strict critical input | linear/disjoint edge-cover solver | checked for the exact input cut |
| every nonvariable occurrence across AC representatives | submultiset occurrence theorem/implementation | checked for the eight finite patterns |
| termination of primary rewriting modulo AC | `ACRewrite.StepAC.wellFounded` from Work 51 | checked |
| confluence of every strict rewrite/rewrite critical origin | 814 exact join certificates | checked |
| rewrite/equation critical squares in `Γ` | a size-minimal `AZ`/ADD-comm square is absent from the AC-class inventory | **failed** |
| convergence of oriented `E` | Work 51 supplies a symmetric congruence, not an oriented convergent polygraph | **failed** |
| coherent extension `S(E)` | no associativity/commutativity coherence cells were constructed | **failed** |
| `E`-normalization and `Γ`-diconvergence | depend on the preceding missing data | **not established** |
| finite Squier/coherent basis | may be built only after all preceding hypotheses | **not constructed** |

Thus Corollary 6.2.4 is named precisely but is not applied.

## 5. Selected size-minimal retained obstruction

A deterministically selected size-minimal erased rewrite/equation peak is

```text
                 AZ
          x + 0 -----> x
            |
   add-comm |
            v
          0 + x -----> x
               AZ modulo AC.
```

The endpoints join.  That is not the issue.  The strict AC-class inventory
identifies `x+0` and `0+x` before recording paths, so it supplies no square
between the `AZ` path and the ADD-commutativity path.  Theorem 5.2.3 and the
definition of a generating-confluence family require precisely such
rewrite/equation squares.

One cannot fill the separate `E`-convergence hypothesis merely by orienting
the displayed schematic commutativity generator:

```text
a+b -> b+a -> a+b,
```

where the second edge is the same rule instantiated with variables swapped.
`EnvLean.ACCompletion.EGen.addComm_twoCycle` and
`EnvLean.ACCompletion.eGen_not_wellFounded` machine-check this obstruction.  The analogous MUL
cycle is also checked.

This does not prove that no alternative convergent and coherent presentation
of the AC theory can be constructed.  It proves the narrower fact needed for
an honest stage exit: the explicit Work-51 `AC` object and the strict Work-52
class inventory do not meet the selected theorem's `E`, `Γ`, and `S(E)`
hypotheses.  A future repair must provide those objects and prove their bridge;
it cannot rename the symmetric congruence or a canonical sorting function as a
coherent oriented equation presentation.

Because Audit 3 requires the modulo-equations bridge to be formalized before
claiming convergence, both `rewrite.four-rule-ac-convergence` and
`rewrite.four-rule-fdt` remain open.

## 6. Formal and executable checks

`EnvLean/ACCompletion.lean` imports the exact Work-51 object and proves only:

```text
EGen.addComm_twoCycle
EGen.mulComm_twoCycle
eGen_not_wellFounded
addZero_primary
addZero_equation
addZero_primary_stepAC
addZero_after_equation_stepAC
addZero_sources_AC.
```

There is no `sorry`, local-confluence theorem, convergence theorem, coherent
basis, or FDT theorem in the file.  The focused command

```bash
cd env-lean
lake env lean EnvLean/ACCompletion.lean
```

passes, as does the full `lake build`.

The executable gate is:

```bash
source /home/ogi/miniforge3/etc/profile.d/conda.sh
conda activate apoly
PYTHONDONTWRITEBYTECODE=1 \
PYTHONPYCACHEPREFIX=/tmp/apoly-exp67-pycache \
python -u experiments/exp67_ac_completion.py
```

It passes `46/46` checks.  It also launches the unchanged predecessor Exp66,
the focused Lean check, and the full relevant Lean build.

As a bounded adversarial control only, Exp67 independently generates
`U_(5,4)` through both the raw-binary AC implementation and Work 44's separate
variadic implementation.  Both give 2,279 classes.  The control freezes 12,446
matcher traces and 2,140 sources with more than one outgoing trace; every such
source's branches reach one common genuine normal form.  It also exercises 26
symbolic identical-operand schemes, nested AC occurrences, alternative binary
representatives, all 24 permutations of a four-variable panel, and the absent
historical factoring inverse.  Exp66 independently retains the still larger
14,691-class termination/countercycle control.

Neither finite universe is used in the AC-unifier completeness argument, in
the Work-51 termination proof, or as a substitute for the missing coherent
equation presentation.

## 7. Exact scope and nonclaims

This stage proves/checks:

- finitary complete AC unification for the disjoint-linear critical inputs of
  this fixed eight-pattern extension closure;
- occurrence completeness for strict nonvariable rewrite/rewrite overlaps
  across binary AC representatives;
- exact provenance and joins for all 814 ordered strict origins; and
- a precise size-minimal witness showing why the selected coherent theorem
  cannot yet be applied.

It does **not** prove:

- local or global confluence of `StepAC` in Lean;
- a coherent completion or finite homotopy basis;
- finite derivation type for the four-rule presentation;
- convergence/FDT for the broader `RewriteO` or historical bidirectional
  relation;
- unrestricted evaluation-fiber connectivity; or
- impossibility of repairing the missing `E`/`Γ`/`S(E)` presentation in future
  work.

## 8. Proposed machine-ledger integration

The exact proposed replacement for the convergence record is:

```json
{
  "id": "rewrite.four-rule-ac-convergence",
  "status": "open",
  "object": "termination and confluence modulo AC of the four-rule binary semiring fragment",
  "hypotheses": [
    "the raw binary term algebra on variables, constants 0 and 1, and binary ADD and MUL",
    "the explicit congruence generated only by associativity and commutativity of ADD and MUL",
    "the contextual orientation add-zero, mul-one, mul-zero, and distributive expansion only"
  ],
  "quantifiers": "all raw binary terms and all contextual steps modulo the declared AC congruence",
  "scope": "Work 51 proves global termination; Work 52 symbolically enumerates and joins all 814 strict rewrite/rewrite critical origins, but the formal modulo-equations bridge remains open at the x+0 add-zero/add-commutativity peak because no convergent oriented E or rewrite/equation coherence family was supplied",
  "evidence": [
    "apoly/ac_rewrite.py",
    "env-lean/EnvLean/ACRewrite.lean",
    "experiments/exp66_ac_termination.py",
    "work-51.md",
    "apoly/ac_completion.py",
    "env-lean/EnvLean/ACCompletion.lean",
    "experiments/exp67_ac_completion.py",
    "work-52.md"
  ],
  "permitted_wording": "the exact four-rule relation globally terminates and every occurrence-complete strict rewrite/rewrite critical origin computed modulo AC joins; convergence remains open pending the proof-level rewrite/equation bridge",
  "forbidden_wording": "strict AC-class endpoint joins, termination, or a bounded normal-form scan alone prove local confluence or convergence modulo the explicit equation proofs"
}
```

The exact proposed replacement for the FDT record is:

```json
{
  "id": "rewrite.four-rule-fdt",
  "status": "open",
  "object": "finite coherent homotopy basis for the four-rule binary semiring presentation modulo AC",
  "hypotheses": [
    "the scoped four-rule convergence theorem",
    "a convergent oriented modulo polygraph E presenting the explicit ADD/MUL AC equations",
    "all strict rewrite/rewrite and rewrite/equation generating confluences",
    "a coherent extension S(E), E-normalization, and diconvergence in Dupont--Malbos Corollary 6.2.4"
  ],
  "quantifiers": "the exact four-rule raw binary presentation and proof paths modulo its four declared AC equations",
  "scope": "Work 52 verifies the finite strict AC-unifier and join inputs but retains the selected size-minimal missing rewrite/equation square x+0; Work 51's symmetric AC congruence is not the convergent oriented E required by the named coherent-completion theorem, and no S(E) or finite coherent basis is constructed",
  "evidence": [
    "apoly/ac_rewrite.py",
    "env-lean/EnvLean/ACRewrite.lean",
    "experiments/exp66_ac_termination.py",
    "work-51.md",
    "apoly/ac_completion.py",
    "env-lean/EnvLean/ACCompletion.lean",
    "experiments/exp67_ac_completion.py",
    "work-52.md"
  ],
  "permitted_wording": "the scoped FDT record remains open at an explicit coherent-modulo-equations hypothesis, despite the complete strict critical join calculation",
  "forbidden_wording": "termination plus strict critical endpoint joinability supplies the finite Squier basis or finite derivation type"
}
```

For both artifact-index keys, the proposed value is the eight evidence paths in
the displayed order.  The proposed Audit-3 coverage row is
`implemented — exact modulo-coherence obstruction retained; independent review
passed`, not `complete` or `proved` (the scoped convergence/FDT records remain
open by design).

## 9. Independent review disposition

Disposition: **pass after fixes**.  The independent adversarial review did not
promote either open ledger claim and made no shared-ledger edit.

The review found one concrete implementation defect.  Residual parameters were
standardized as `_p0`, `_p1`, ... without excluding input-domain names.  Thus a
valid public call whose input already contained `_p0` could manufacture a
cyclic substitution.  `_standardize_solution` now chooses names fresh from the
entire domain, and `ACSubstitution` rejects malformed or cyclic artifacts at
construction time.  The regression panel exercises exactly that collision.

The review also replaced descriptive trust with executable replay:

- all 814 retained `CriticalOrigin` records reconstruct their renamed rules,
  unique AC occurrence, complete-cut unifier, source, and both genuine Work-51
  one-step endpoints;
- all 190 compressed and all 814 origin join certificates replay every exact
  matcher witness, source/target composition, weight drop, irreducible common
  target, and scheme index; invented occurrence labels and matcher witnesses
  fail closed;
- a separate raw-binary oracle enumerates every permutation and bracketing of
  the eight critical left-hand sides.  It independently recovers exactly
  `2,2,2,2,5,5,5,5` occurrence contexts from representative panels of sizes
  `2,2,2,4,12,12,12,24`; and
- an independent support oracle recovers exactly the 7 covers of `K_(2,2)` and
  25 covers of `K_(2,3)`.  Every one of the 56 and 496 respective coefficient
  matrices with entries in `{0,1,2}` and no empty row or column factors through
  the returned edge-cover MGU for its support.

The primary sources were checked against the cited papers.  The Stickel IJCAI
pagination is corrected to pp. 71–76.  Dupont--Malbos §5.1.2 and Theorems
5.1.5, 5.2.3, 6.2.2, plus Corollary 6.2.4 support the recorded boundary: strict
rewrite/rewrite joins omit the required rewrite/equation confluences, convergent
oriented `E`, and coherent `S(E)`.  The text now calls `x+0` a selected
size-minimal obstruction rather than claiming a unique smallest one; the
commutativity cycle continues to rule out only the literal supplied
orientation, not every possible repair.

Post-fix verification passed:

```text
python -u experiments/exp67_ac_completion.py   46 PASS, 0 FAIL
python -u experiments/exp66_ac_termination.py  31 PASS, 0 FAIL
lake env lean EnvLean/ACCompletion.lean         pass
lake build                                      pass
```

The exact Work-52 implementation is therefore independently reviewed and
regression-clean.  The convergence and FDT records remain open for the stated
mathematical reason, not because review is pending.
