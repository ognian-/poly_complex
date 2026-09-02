# Work 757 — Read-only seal of the geometric inside–outside chart campaign

Status: complete. Date: 2026-09-02.

The campaign closes with the read-only capstone
[apoly/geometric_chart_capstone.py](apoly/geometric_chart_capstone.py) and its
canonical archive
[evidence/geometric-chart-capstone-v1.json](evidence/geometric-chart-capstone-v1.json).
The capstone imports only Python standard-library readers, imports no campaign
builder, and replays no historical Work.  An AST audit finds no mutating file
call or writable `open` call in the seal itself.

## Sealed surface

The capstone pins 61 distinct artifacts:

- all 18 Work notes from Work 739 through Work 756;
- all 18 frozen evidence archives, including the Theory 51 publication;
- all 18 campaign implementation/checker modules;
- Theory 51, its 45-record theorem ledger, and the observer atlas;
- the four updated living synthesis documents; and
- the ten-theorem Lean spine.

The 41 pins nested in the publication archive are independently hashed again,
rather than trusted transitively.  All 441 inherited checks pass, as do all 29
capstone checks.  The ledger retains 35 closed or scoped results and ten named
reopenings, exactly T51.36 through T51.45; every open dependency resolves.

## Campaign result

The campaign establishes a bounded geometric inside–outside chart as an
executable local chart of the global relation complex.  Its common operation is
typed relational composition by join and projection.  Exact-key packing
preserves complete semantic ambiguity while reducing polygon enumeration from
208,012 triangulations to 91 items and 364 splits at the fourteen-gon.

The chart unifies without erasing types:

- private rank-skipping helpers exactify by relative contraction;
- shared helpers require both a mixed Maurer–Cartan compatibility equation and
  a separate relative-acyclicity gate;
- folds are governed by kernel-pair descent, regular ambiguity links, and total
  semantics-commuting spans;
- square and pentagon coherence cells are derived from packed recognition;
- factorization/Koszul, positive/Plücker, metric residual, EML/root jet, branch,
  and integration objects all enter through typed adapters; and
- candidate-blind reflection increases visibility, while independent
  reconstruction alone controls promotion.

This is a finite chart, not a declaration that the global relation complex is
complete.  In particular, the seal preserves ten creative reopening hooks for
general phantom realization, separator complexity, grammar completeness,
higher coherence, amplituhedron residues, nonlinear Gale duality,
cellular-ring/Koszul sheaves, global analytic semantics, nonlinear residual
metrics, and empirical superoptimization.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import geometric_chart_capstone as m; print(m.self_check())'
```

Archive SHA-256:
`8000565fcd64ac63820668102698e26f55972b594b9a4584c372519ffa876f34`.
Report digest:
`ef494def76a4894f391a7dd6ae6fd75b7d3e414a433d09b27a47fe0201c1722a`.
Capstone source SHA-256:
`9f0d4f17fa447c783b4e2fa824d6edef846f26e79f06b0d85bfee0b915a593cc`.

> **Freeze evidence, not ontology.**
