# Theory 115 formal-local and index source contract

Status: prospectively frozen. Date: 2026-09-10.

The durable primary sources are archived in
`../poly-assist/sources/arxiv/`. Their byte pins are checked by the campaign
governance receipt.

## Hennion--Porta--Vezzosi

- arXiv:1607.04503v2, source SHA-256
  `c989809218164b4aa4ed2099860d77dd04fdba3953ea86c5f8f9df6e306a075f`.
- Theorem `thm:one_step_flag_decomposition_perf` and Corollary
  `cor:one_step_flag_decomposition_cohperf` identify perfect and almost
  perfect complexes on an Artin stack with compatible objects on the open
  complement and formal completion, meeting over their categorical punctured
  formal neighbourhood.
- Theorem `prop:one_step_flag_decomposition_coh_derived` and its corollary
  give the corresponding statement for derived Artin stacks locally almost
  of finite type.

The punctured formal neighbourhood is a category-valued construction; it is
not asserted to be an ordinary scheme-theoretic intersection.  The theorem
does **not** give formal gluing for a Verdier quotient of singularity
categories merely because it gives gluing for `Perf` and `Coh^-`.

## Braunling--Groechenig--Wolfson

- arXiv:1511.05941v1, source SHA-256
  `15f45fb7760663854702ea0572b6f5c054faa03400714a648c68cf21e1e883f2`.
- For an idempotent-complete exact category `D` with a right s-filtering
  subcategory `C`, the relative Sato complex records chains of relative
  lattices in elementary relative Tate objects.
- The categorical relative index sends
  `L_0 -> ... -> L_n -> V` to the flag of quotients
  `L_1/L_0 -> ... -> L_n/L_0` in `S(C)`.
- Theorem `thm:relindexloc` identifies the K-theoretic relative index with
  the boundary map associated with Schlichting localization.

This theorem does **not** place the Theory 114 generic exterior line in a
relative Tate category automatically.  The campaign must construct the
exact categories, prove the right-s-filtering guard, and distinguish an
ordinary pair of DVR lattices from a genuine relative Tate object.

## Kim

- arXiv:2111.07202v1, source SHA-256
  `b2c3f3dc8622c55960bc61987923664db8180fc3a14b85ded488c0111a4fbb8d`.
- Theorem `thm:perfectdescent`, imported there from adelic descent theory,
  gives an equivalence between `Perf(X)` and the limit of perfect-module
  categories over the adelic cosimplicial ring of a Noetherian scheme.
- Theorem `thm:adelicdescent` proves cubical and semicosimplicial descent
  after any localizing invariant by constructing exact support-filtration
  rows.
- For a curve, the adelic terms have the generic, completed, and finite-adele
  form expected of a fraction/completion/puncture comparison.

Kim's theorem concerns Beilinson adeles and localizing invariants of perfect
categories.  It does **not** say that every ring pullback is sent to a
pullback, nor does it directly cover Pippi, Arinkin--Gaitsgory, or
Efimov--Positselski singularity categories.

## Campaign use

The native affine square

```text
Q[t]_(t)  -> Q(t)
   |           |
   v           v
Q[[t]]    -> Q((t))
```

will be proved directly at ring and finite-module level.  The sources may
then license category-level formal gluing, relative index, or
localizing-invariant descent only after their distinct hypotheses are
checked.  No source licenses a direct generic-to-special map.

> **Freeze evidence, not ontology.**

