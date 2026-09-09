# Chosen fills and twisted Stokes

Status: exact comparison at Work 2379. Date: 2026-09-09.

The source `C4` has no two-cells, so its transported period is loop holonomy,
not face curvature.  After explicitly choosing diagonal `02`, the two
triangles have scalar curvatures

```text
F_012=e_12-e_01-e_02,
F_023=e_23-e_02-e_30.
```

Their transported difference obeys

```text
K_boundary = F_012-F_023.
```

The diagonal cancels for every tested value.  This is a finite twisted Stokes
law, while retaining the important typing rule that curvature only exists
after a fill has been declared.

Evidence: [certificate](evidence/Chosen-fill-twisted-Stokes-v1.json).
