# The cone-cycle relative strategy fold

Status: bounded exact discovery at Work 2383. Date: 2026-09-09.

Let `R_n=SM(t*C_n rel C_n)` and let `S_n` be the induced subcomplex obtained
by deleting the strategy vertices that pair the cone tip with a radial edge.
For `3 <= n <= 7`, explicit combinatorial relabelings prove

```text
S_n = SM(C_n),                 link_Rn(r_a) = SM(P_(n-2)).
```

No simplex contains two root vertices.  Therefore, in this tested range,

```text
R_n/S_n = wedge over a of Suspension SM(P_(n-2)).
```

The relative homology is zero for `n=4,5`, has three degree-one classes for
`n=3`, six degree-two classes for `n=6`, and seven degree-three classes for
`n=7`.  This is a concrete relative fold: the cycle strategy is the retained
spine, while suspended path strategies measure precisely what root deletion
loses.  The all-`n` law and the observed pure root-forgetting homology pattern
remain candidates,
not frozen theorems.

Evidence: [certificate](evidence/Cone-cycle-relative-fold-v1.json).
