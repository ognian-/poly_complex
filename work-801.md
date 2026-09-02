# Work 801 — Attachment classes give an exact creator–killer calculus

Status: complete. Date: 2026-09-02.

[apoly/attachment_creator_killer.py](apoly/attachment_creator_killer.py)
classifies every bounded exact attachment from Work 800. Canonical evidence is
in [evidence/attachment-creator-killer-v1.json](evidence/attachment-creator-killer-v1.json).

## The class, not the presentation, controls the event

All 242 generated attaching cycles obey the expected dichotomy:

\[
[b]\ne0\quad\Longrightarrow\quad\text{kill the surviving }H_1,
\]

\[
[b]=0\quad\Longrightarrow\quad\text{create an }H_2\text{ class}.
\]

A zero chain and a nonzero boundary of an existing face have different
presentations but the same homology class and the same creator effect. This
is a useful packing lesson: the invariant class predicts topology, while the
based boundary witness must still be retained for reconstruction.

## Filtration remembers order

Attaching one creator and one killer in either order ends at Betti vector
`(1,0,1)`. The intermediate vectors differ:

\[
(1,1,0)\to(1,1,1)\to(1,0,1),
\]

versus

\[
(1,1,0)\to(1,0,0)\to(1,0,1).
\]

Thus final homology forgets attachment history while real-rank persistence
retains it. This is the first direct gain from the rank lens that is not a
new homology theory.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import attachment_creator_killer as m; print(m.self_check())'
```

Archive SHA-256:
`590123aa500839c9dc1628cc828b5fbe607a26ce05b706e6ffd825dc8dc5b3ae`.
Report digest:
`24b54ed21867058d175b0329afbba603d387ffc95841b4e1dc39b1e077bc83b9`.

No historical Work was replayed.

> **Freeze evidence, not ontology.**
