# Recursive grammar and atlas integration for Theory 118

Status: canonical grammar delta complete; atlas integration follows in Work
3133.
Date: 2026-09-11.

## Grammar policy

The immutable parent is the final Theory 117 grammar with 1,860 productions.
Theory 118 adds 68 fine-grained and macro operations from the four native
modules, the relaxed-search protocol, five native promotions, and five
proved negative calibration operations. Open and lossy operations are retained with those
statuses; they are not omitted merely because they cannot close a proof.

Each production stores:

* arity and ordered input/output sorts;
* lineage lane and semantic rank effect;
* a common guard packet plus a rule-specific scope;
* the first residual or information loss;
* proof-backed, open, lossy, negative, or promoted status;
* exact native evidence; and
* the Work at which it entered the canonical grammar.

Only the five schemas in the native adjudication receipt receive
`proof-backed-promoted-macro` status. The candidate ledger itself is not
copied into the grammar: retained candidates belong to proof routes in the
atlas, while reusable, typed operations belong to the grammar.

The recursive JSONL delta preserves the parent as an exact prefix and pins
both its parent digest and reconstructed target digest. No SQLite database is
retained; recursive manifests remain the canonical storage form.

> **Freeze evidence, not ontology.**
