# Audit-5 coverage ledger

Status: Work 99 contract complete.  Works 100--108 remain governed by the
exact dependency graph in `apoly/post_audit4_contracts.py`.

This is a versioned successor surface.  It does not replace
`audit-4-coverage.md`, `theorem-ledger.json`, or `theory-1.md`.

## Stage coverage

| Work | experiment | disposition | evidence | retained boundary |
|---:|---:|---|---|---|
| 99 | `exp114` | computed contract | `apoly/post_audit4_contracts.py`; `work-99.md` | 11 states, 16 generators, 65,536 candidate presentations; no soundness or connectivity verdict yet |
| 100 | `exp115` | planned | `apoly/tetra_generator_validation.py` | classify all generators for exact `Phi` and certified-carrier soundness |
| 101 | `exp116` | planned | `apoly/minimal_generator_search.py` | classify every presentation and prove the full co-minimal frontier |
| 102 | `exp117` | planned | `apoly/versioned_geometric_presentation.py` | build only the selected versioned presentation and lift registry |
| 103 | `exp118` | planned | `apoly/versioned_geometric_normalization.py` | decide the old endpoint obligation; retain broader normalization scope |
| 104 | `exp119` | planned | `apoly/versioned_kernel_classification.py` | fresh versioned branch; no reuse of Work-88 verdict as proof |
| 105 | `exp120` | planned | `apoly/versioned_kernel_paths.py` | typed paths and only proved bounds |
| 106 | `exp121` | planned | `apoly/versioned_geometric_coherence.py` | separate double/globular/FDT dispositions |
| 107 | `exp122` | planned | `apoly/versioned_geometric_uapoly.py` | component-map status without injectivity promotion from one repaired pair |
| 108 | `exp123` | planned | `apoly/post_audit4_capstone.py` | versioned theory/ledger integration, reviews, clean-cache replay |

## Work-99 contract commitments

| commitment | exact value |
|---|---|
| frozen predecessor | commit `e573d89`, `M_total/Work85/v1` |
| successor family | `M_total/post-audit4/tetra-zero/v2` |
| endpoint words | `0000 -> 0011` |
| state count | `11` |
| reversible generator count | `16` |
| candidate-presentation count | `65,536` |
| minimum order | generator count, then lexicographic generator-ID tuple |
| baseline digest | `9734fa88100570df645cac14b1fe33969a5599178d8cfcc2a25c02617ef26317` |
| universe digest | `3af1dd8f79ee4b1e94cf65d958f4947cb81858414ced4c7d7b779d1e876f19ca` |
| campaign-contract digest | `a8c6eccdb7b48d21bacd48568c4c89941b84687b048f7a8760c34909448c40a3` |
| independent stream digest | `d197e8539cd3502071785db4a6c9446d2a78276c7448f32ab5b9090511173639` |
| `exp114` | `70 PASS, 0 FAIL` |

## Live proof debts

- Work 100 must decide, rather than assume, semantic preservation for all 16
  reversible generators.
- Work 100 must construct independently replayable certified-carrier lifts
  for every accepted generator.
- Work 101 must classify all 65,536 masks and report every co-minimal success,
  not only the lexicographically first success.
- Works 102--107 must use new version identifiers and cannot overwrite a
  Work-84--98 object or verdict.
- Work 108 must create `theory-2.md` and `theorem-ledger-2.json` as successor
  surfaces and verify the Audit-4 ancestry remains unchanged.

