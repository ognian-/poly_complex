# Work 788 — The homological sieve escalates to the path groupoid

Status: complete. Date: 2026-09-02.

[apoly/path_groupoid_homological_sieve.py](apoly/path_groupoid_homological_sieve.py)
tests homology and typed holonomy on the same attaching words. Evidence is
frozen in
[evidence/path-groupoid-homological-sieve-v1.json](evidence/path-groupoid-homological-sieve-v1.json).

## The decisive near-miss

On the figure-eight, let `a,b` be the two loop generators. The commutator

\[
[a,b]=aba^{-1}b^{-1}
\]

has zero class in `H₁`. Nevertheless, upper and lower rational shear
matrices give it nonidentity matrix holonomy, and two transpositions give it
nonidentity sheet permutation. Every additive representation kills it.

Consequently, attaching a 2-cell along the commutator has zero cellular
boundary and leaves first homology rank two, yet a noncommuting local system
does not extend across that cell. The same phenomenon survives for inverse,
nested, and squared commutators in the tested panel.

This sharpens the sieve policy:

\[
\boxed{
H_1\text{ screens abelian cycle support; a homologically trivial nonempty
attaching word must still be tested in }\Pi_1.}
\]

Discarding every `H₁`-trivial candidate would create false negatives exactly
where nonabelian ETP and branch information is strongest.

## Bounded evidence

Five graph fixtures recover Betti ranks zero through three. Ten free-group
words split into five homology-visible, four holonomy-only, and one identity
case. Ten attachment panels and twenty gauge panels verify
representation-relative extension and gauge-invariance of identity status;
raw matrices change under conjugation as expected.

The sieve still promotes nothing. “Flat in tested representations” is not
universal flatness, and a nonzero `H₁` class may still be killed by a
particular representation.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import path_groupoid_homological_sieve as m; print(m.self_check())'
```

All 18 checks pass. Archive SHA-256:
`94e05f50399f1effc844cb8cc6fce90805e1bc7edafe933b6364047f2e17ea39`.
Report digest:
`7d09b0c80cc4c2028c9c6ad1047e98ba4de45283b5858a60eef130f72cf3ec19`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
