# Work 150 — branch-aware root/relation/EML bridge

Status: complete.

Date: 2026-08-27.

Fourth work of the Composable Adapter Atlas / Second Bridge campaign.

## 1. Outcome

The algebraic relation

\[
R=\{(x,y):y^2=x\}
\]

and the analytic macro

\[
M_U(x,s)=(-1)^s\exp\!\left(\tfrac12\operatorname{Log}_U x\right)
\]

now meet through an explicit common object: the nonzero squaring cover

\[
\mathbb C^\times_y\xrightarrow{\;p(y)=y^2\;}\mathbb C^\times_x.
\]

The comparison is deliberately local.  Two named slit-plane patches carry
two-sheet trivializations.  On their upper overlap the sheet labels agree;
on their lower overlap they differ by the deck involution (y\mapsto-y).
Consequently the relation and EML macro agree through explicit patch maps,
while no direct global square-root function is invented.

The same bridge survives first jets away from zero.  Implicit
differentiation and the analytic macro both give

\[
\frac{dy}{dx}=\frac1{2y}.
\]

Deck transport negates this jet.  At ((x,y)=(0,0)), the relation remains
defined, but its (y)-derivative vanishes and the cover, logarithmic macro,
and jet formula all fail together.  The discriminant is therefore part of
the adapter boundary, not an exceptional value silently coerced through it.

This is the first literal bridge in the campaign between a relational
representation and a derived EML representation.  It is evidence for
typed local spans with transition data, not evidence for a global sheaf or
an all-purpose analytic ontology.

## 2. Artifacts

- `apoly/root_eml_branch_cover.py` — production cover, patches, transitions,
  maps, jets, discriminant, finite loop pilot, and local EML compilation;
- `apoly/root_eml_branch_cover_review.py` — independent reconstruction;
- `experiments/exp165_root_eml_branch_cover.py` — release gate; and
- this report.

The production report is

```text
Coh_poly/work150-root-eml-branch-cover/v1
0610f42701a7e10f8820d260b942389325fc2605769a82c516726835a1e01f15
```

with production source SHA-256

```text
a250546aed5dc6e47965ec0fe377e039d786d5b658c3d07acfe61670fff66fca
```

The independent review digests are

```text
clean     c0ebb4f74f912ac4e6e66bde18eb267a18c27fab480565e39180ac30a134c897
public    216aa17a8f4ead2c48d71ef063d23f76ec86b3ee5d966074a58e7cad86057446
combined  154aa5b04354cfa4fb2e74a40390c2e382685c2c856a17f60a610035573b428e
```

The release gate passes

```text
89 passed, 0 failed; 19 attacks rejected
```

## 3. Exact finite cover model

The released arithmetic uses exact polar phase classes rather than
floating complex numbers:

- a base value stores an integral amplitude and phase modulo (4);
- a root stores an integral amplitude and phase modulo (8);
- squaring sends root phase modulo (8) to base phase modulo (4); and
- the deck involution adds (4) to root phase.

Across the nine named base samples there are eighteen root samples.  The
exact census is:

```text
root-square checks                 18 / 18
deck involution checks             18 / 18
deck freeness checks               18 / 18
projection-invariance checks       18 / 18
relation-cover inverse checks      36 / 36
```

The relation/cover maps are literal:

\[
\alpha(x,y)=y,
\qquad
\beta(y)=(y^2,y),
\]

and are inverse on the released nonzero relation.  The deck map is free on
these samples and leaves the projection invariant.  No section of the
global cover is selected.

## 4. Named logarithm patches

The two charts are

\[
U_- = \mathbb C\setminus(-\infty,0],
\qquad -\pi<\operatorname{Arg}_-(x)<\pi,
\]

and

\[
U_+ = \mathbb C\setminus[0,\infty),
\qquad 0<\operatorname{Arg}_+(x)<2\pi.
\]

The first has five named samples and the second four.  Every chart exposes
both sheets.  The overlap transition is not constant across disconnected
overlap components:

| component | witness | sheet shift |
|---|---|---:|
| upper half-plane | (i) | (0) |
| lower half-plane | (-i) | (1), the deck swap |

This small square is the load-bearing evidence.  Erasing the lower deck
transition is rejected by both production and clean review.

Each patch supplies the explicit span

\[
R|_{U}
\xrightarrow{\;\alpha_U\;}
p^{-1}(U)
\xrightarrow{\;m_U\;}
\{M_U(x,s)\}.
\]

Its maps preserve relation values, domains, and branch labels on all named
samples.  They do not glue to a single-valued global relation-to-EML map.

## 5. Jets and the discriminant

For each of the eighteen sheets, implicit differentiation of
(y^2-x=0) gives

\[
j_R=\frac1{2y}.
\]

Differentiating the patch macro gives

\[
j_M=\frac{M_U(x,s)}{2x}=\frac1{2M_U(x,s)}.
\]

The exact polar records agree in all eighteen cases.  Applying the deck map
to a root adds a half-turn, so its jet is also negated in all eighteen cases.

At the discriminant,

\[
(x,y)=(0,0),
\qquad
\partial_y(y^2-x)=2y=0.
\]

The algebraic relation still contains this point, but the nonzero cover,
the logarithm, and (1/(2y)) do not.  The adapter therefore has a precise
domain boundary.  It is not an étale-cover statement at zero.

## 6. Finite transport pilot

An eight-step base phase loop lifts to a sixteen-phase cover path.  One
turn closes downstairs and ends at the deck partner upstairs; two turns
close upstairs.  This is a finite exact witness that the overlap swap is
not decorative.

It remains only a pilot.  Work 150 does not infer from it:

- a theorem for arbitrary paths;
- a global no-section theorem;
- a sheaf or local system; or
- a general monodromy classification.

Those require a topology and continuation law beyond this finite sample.

## 7. The local EML macro

The strict-real source term

```text
exp(inv(1+1)*log(x))
```

on (x>0) was independently compiled through the frozen Work-127 compiler.
The symbolic evaluator square proves exact agreement of source and target
domains and normal forms.  The resulting pure-EML tree has:

```text
EML gates              202388
RPN tokens             404777
tree depth                  99
hash-consed roots          194
simplified guards            2
```

The target digest is

```text
090cf8df7ed06ae88b8883e78e67b61a9894546cae36818cdff83cee9f704735
```

This result sharpens, rather than merely celebrates, the EML connection.
The tree is a valid universal-syntax realization, but the diagnostic
machine-float evaluator overflows even on (x=1,4,9).  That overflow is not a
domain counterexample—the compiler certificate is symbolic—but it is direct
evidence that universal microscopic syntax is not automatically a stable
execution IR.  The unified direction therefore needs to preserve both:

1. semantic adapters and their exact certificates; and
2. realization-specific cost and numerical behavior.

The external EML paper is used only for complexity orientation (its reported
square-root lengths are (139) for one compiler route and (43) for direct
search).  Its principal-complex tree is not imported.  See
<https://arxiv.org/html/2603.21852v2>.

## 8. Independent review and attacks

The clean reviewer reconstructs all finite polar calculations and invokes
the Work-127 compiler independently before lazily importing the production
module.  Twenty public comparisons pass.

Focused attacks reject, among other mutations:

- selecting a global cover section;
- erasing the lower deck transition;
- inventing a complex compiler;
- breaking a jet equality;
- extending the nonzero cover through the discriminant;
- promoting the loop pilot to a global theorem;
- constructing a sheaf from the pilot;
- inventing a global relation-to-EML map; and
- hiding the pure-EML evaluator overflow.

## 9. Consequence for the adapter campaign

The reusable structure exposed here is not “all representations are one
object.”  It is:

\[
\boxed{
\text{typed local representations}
+\text{ an explicit common cover}
+\text{ transition data}
+\text{ singular-domain boundaries}.
}
\]

That structure is compatible with the Work-147 atlas fields for domains,
branches, maps, and absences.  It also gives Work 151 a concrete design
constraint: factorization views should meet through declared interfaces and
fibers, rather than through an untyped assertion that polynomial, circuit,
tensor, and relation representations are identical.
