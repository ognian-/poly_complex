# Work 738 — Read-only seal of the higher-corank campaign

Status: complete. Date: 2026-09-02.

The campaign closes with a read-only capstone:
[apoly/higher_corank_campaign_capstone.py](apoly/higher_corank_campaign_capstone.py),
with frozen archive
[evidence/higher-corank-campaign-capstone-v1.json](evidence/higher-corank-campaign-capstone-v1.json).

The capstone imports only Python standard-library readers.  It imports and
executes no campaign builder, reflective search, independent checker, attack
harness, Sage computation, or Lean compiler.  Its source audit finds no file
mutation, dynamic execution, external process, or network call.  Historical
Works are not replayed.

## Sealed campaign

The seal pins:

- all 15 Work notes from Work 723 through Work 737;
- all 15 evidence archives, including the Theory 50 publication archive;
- Theory 50, its 42-record theorem ledger, and the observer atlas;
- the publication checker and formal Lean spine; and
- the three living synthesis documents.

All 261 inherited checks pass.  Archive digests and identifiers are exact,
the Work titles are sequential, every ledger dependency resolves, every
declared artifact exists, and the six open records remain exactly
T50.36--T50.41.

## Mathematical state at closure

The sealed promoted core is:

\[
\ker W^{\mathsf T}
\xrightarrow{\Lambda^r\text{ and Gale complement}}
\operatorname{Adj}_W,
\qquad
\det W_I=\kappa\varepsilon(I,I^c)\det G_{I^c}.
\]

It is coordinated with:

- contextual four-wall proof cells and associahedral square/pentagon shells;
- the positive-presentation fold into secondary geometry;
- deletion, residue, and determinant-line orientation;
- Koszul fillers for full-rank affine wall packets;
- universal residual transfer for composable linear maps;
- guarded ETP and EML adapters; and
- separate Gram/projector observers for collapsed metric directions.

The seal does not close the research frontier.  It preserves six reopenings:
a relation-aware positive residue map, nontrivial secondary boundary
naturality, an all-polygon presentation-vertex proof or counterexample, a
nonlinear higher-source-corank divisor object, facet-natural residual metric
transport, and a relative/Koszul chain map.

## Reproduction

    PYTHONPATH="$PWD/apoly" python3 -c \
      'import higher_corank_campaign_capstone as m; print(m.self_check())'

Frozen report digest:

    5f67220d4feb8c5201924918caf048105dbaa2ac2faf6405c6f33345fb52051e

> **Freeze evidence, not ontology.**
