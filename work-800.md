# Work 800 — Exact attachment makes reflection safely generative

Status: complete. Date: 2026-09-02.

[apoly/sequential_exact_attachment.py](apoly/sequential_exact_attachment.py)
turns cycles in the relation-core fixture into candidate higher-cell
attachments. Canonical evidence is in
[evidence/sequential-exact-attachment-v1.json](evidence/sequential-exact-attachment-v1.json).

## Generation happens inside the exact moduli

The twelve-edge relation patch has a five-dimensional cycle space. Using the
coefficient alphabet `{-1,0,1}`, the grammar generates all 242 nonzero
bounded combinations of a cycle basis. Every one is a cycle, and attaching a
new face along any of them preserves `B^2=0` by construction.

The fixture's one surviving `H1` class is found without naming its lineage.
Attaching a face along that representative gives a twenty-five-cell exact
complex. A single edge, which is not a cycle, is rejected before attachment.

The zero boundary remains legal and deliberately retained: it creates an
unattached homology generator rather than killing an existing relation. The
next Work separates these effects through the attachment class.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import sequential_exact_attachment as m; print(m.self_check())'
```

Archive SHA-256:
`9a40ca657ea359002b4aa0cd114008f51d16e43bb21684a1c5b6b32b5c1a6593`.
Report digest:
`b0b44660fa04b6422f0844c114c6149816186d28b1699a91029bee41e3c5a1f7`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
