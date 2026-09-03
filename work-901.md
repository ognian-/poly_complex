# Work 901 — Kähler conjectures receive exact typed interfaces

Status: complete. Date: 2026-09-03.

The executable status boundary is
[apoly/kahler_conjecture_interfaces.py](apoly/kahler_conjecture_interfaces.py),
with canonical evidence in
[evidence/kahler-conjecture-interfaces-v1.json](evidence/kahler-conjecture-interfaces-v1.json).

## Five open interfaces

The three conjectures and two questions selected from Haiden--Katzarkov--
Kontsevich--Pandit, *Towards Categorical Kähler Geometry*,
[arXiv:2609.00978v1](https://arxiv.org/abs/2609.00978v1), remain open at
source level.  They are decomposed into twenty-nine typed obligations:

- Conjecture 5.8 needs presentation, moment, star, universal-seminorm, and
  completion descent—not merely one BGP reflection;
- Conjecture 7.10 needs both construction and reconstruction of harmonic
  paths, with area and completeness controls—not merely Horn feasibility;
- Conjecture 3.4 needs every slicing axiom in addition to narrow phase;
- Question 5.18 requires the source mass and source metric flow, not a
  surrogate decreasing energy; and
- Question 6.24 requires a genuine replacement for spherical completeness,
  so it remains held unless one appears.

The interfaces expose input type, comparison map, target witness, available
machinery, missing machinery, and the bounded sector scheduled next.  This
lets a special-case theorem close exactly the obligations it proves without
silently inheriting the global statement.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -m kahler_conjecture_interfaces
```

No historical Work was replayed.

> **Freeze evidence, not ontology.**
