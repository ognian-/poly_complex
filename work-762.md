# Work 762 — Finite generated diffeology and quotient plots

Status: complete. Date: 2026-09-02.

[apoly/finite_generated_diffeology.py](apoly/finite_generated_diffeology.py)
constructs a bounded exact affine model of generated plots.  Its archive is
[evidence/finite-generated-diffeology-v1.json](evidence/finite-generated-diffeology-v1.json).

## Executable plot fragment

The model closes rational affine plot schemas under constants, affine smooth
reparameterization, products, compatible affine locality, and linear quotient
lifts.  Twelve reparameterizations commute exactly with evaluation.  Product
plots retain both projections, and compatible local pieces glue while an
offset mismatch is rejected.

For four surjective quotient families, all sixteen target plots of domain
dimensions zero through three acquire explicit lifts.  Their projections are
exact, including rank-skipping maps.  Kernel bases satisfy rank–nullity and
vanish under the quotient.  Six plots outside the image of nonsurjective maps
are correctly rejected.

## Scope boundary

This is a finite affine fragment of generated diffeology.  It does not decide
membership for arbitrary smooth maps or arbitrary open covers.  Its value is
that plot compatibility, relative dimension, quotient lifting, and kernel
directions now have an exact common test object independent of the weighted
Catalan line.

## Reproduction

```bash
PYTHONPATH="$PWD/apoly" python3 -c \
  'import finite_generated_diffeology as m; print(m.self_check())'
```

All 17 checks pass.  Archive SHA-256:
`51ed56d36395251f90c190803ee499aed7ea96edadf2e43ed07401c642545be1`.
Report digest:
`b1a63b84bd9f2fd9f7bef6ade6ee04fb365f66ce399188920f80db850867cd9b`.

> **Freeze evidence, not ontology.**
