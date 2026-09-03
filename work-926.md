# Work 926 — realization needs several categorical charts

Status: complete. Date: 2026-09-03.

The ontology probe is
[apoly/comparison_ontology_probe.py](apoly/comparison_ontology_probe.py),
with evidence in
[evidence/comparison-ontology-probe-v1.json](evidence/comparison-ontology-probe-v1.json).

## Result

No single low-dimensional ontology survives all actual-comparison examples.

- A strict **groupoid** is appropriate when every adapter is invertible and
  no independent higher proof cells must be retained.
- A strict **category** retains directed rewrites and uniquely defined
  composition.
- A mapping-space-enriched Segal or bicategorical chart is required when
  distinct proof cells share a boundary or composition is coherent rather
  than strictly chosen.
- A **partial incidence** chart must remain partial when a composite or horn
  filler has not been supplied.

For the finite strict categories, every inner `2`-horn has the unique
composition filler.  All outer `2`-horns are uniquely fillable exactly in
the tested groupoids.  Synthetic double-filler and weak-composite patches
show what an ordinary category nerve necessarily forgets.

Homology cannot choose the chart: the directed interval and the two-object
chaotic groupoid are both contractible while encoding different admissible
morphisms.  The homological sieve locates topology; typing determines what
the topology means.

The campaign therefore retains category, groupoid, enriched-higher, and
partial-incidence descriptions as compatible local charts.  It makes no
claim to have constructed a global infinity-category.

> **Freeze evidence, not ontology.**
