# Work 973 — the Kähler frontier gains a route, not a premature theorem

Status: complete. Date: 2026-09-03.

The guarded audit is
[apoly/kahler_frontier_reaudit.py](apoly/kahler_frontier_reaudit.py), with
frozen evidence in
[evidence/Kahler-frontier-reaudit-v1.json](evidence/Kahler-frontier-reaudit-v1.json).

The primary-source statements were checked against v1 of
[*Towards Categorical Kähler Geometry*](https://arxiv.org/abs/2609.00978v1).

## Verdict

All five interfaces are materially stronger, but all three conjectures, both
questions, and all 29 typed source obligations remain open.  Fourteen new
analogical adapters now make the missing maps considerably more precise.

The largest advance concerns Question 6.24.  The framework now has a concrete
four-gate route for attempting to replace spherical completeness:

1. construct compatible finite harmonic approximations with residual norms;
2. prove a uniform Green/contraction or alternative limit theorem;
3. descend the resulting minimizer, using an additive rather than merely
   multiplicative coefficient carrier; and
4. identify the limit with the paper's ramp-function harmonic equation.

Work 972 supplies the first gate and a finite model of the second.  Works 969
and 970 supply nonabelian and Witt-additive prototypes for the third.  They do
not yet live on the same source norm space, and the fourth gate is absent.
That type mismatch is the decisive current obstruction.

## Other interfaces

- Conjecture 7.10 now has a genuine finite Dirichlet existence/uniqueness and
  boundary-reconstruction analogue, but its objects are graph functions, not
  harmonic paths in `N_ne(E)` or paired ascending-phase filtrations.
- Conjecture 5.8 gains groupoid factor descent, smooth GKZ strata, and exact
  metric residual transport, but no arbitrary presentation comparison,
  star-structure transport, universal seminorm, or completion inverse.
- Conjecture 3.4 gains an intrinsic ramification/stabilizer wall and smooth
  metric strata, not categorical HN filtrations, Hom vanishing, or a slicing.
- Question 5.18 gains convergent positive dynamics and harmonic energy
  minimization, but neither is the paper's metric flow or source mass.

The finite harmonic function is not renamed a source harmonic path; Dirichlet
energy is not renamed source mass; and the Witt lift is not renamed harmonic
norm descent.

> **Freeze evidence, not ontology.**
