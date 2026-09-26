# Theory280 — a supplied relation-lattice moment receiver

The new `relation-lattice-moment-exact` interface takes a literal
`RelationLatticeMomentInput`: zero to two independent integer relation rows
(absolute entries at most32), three integer weights1..4, moment order0..4,
and coefficient `Z`. It returns a `RelationLatticeMomentCertificate` with
the exact Laurent moment, character orders, zero mass, dimension and finite
component count of the annihilator. Nonsaturated lattices are retained.

The receiver computes finite algebra for a **supplied** lattice. It neither
infers eventual persistence from a sequence prefix nor executes the analytic
limit theorem. A source record, phrase match, or schema name cannot become
an input without an actual producer. Booleans, dependent rows, wrong
coefficients, excess fields, and values outside the finite bounds reject.
The new backend retains all inherited constructors:83 rules,89 interfaces,
54 literal catalogue objects. The registry itself is not bulk-rebound.

The main-origin positive probes are the two-component subgroup, its identity
component, and a finite subgroup. The two hostile probes supply dependent
rows or a boolean moment. Their actual outcomes are in
[the probe receipt](theory280-search-probes.json); the independent review is
[here](theory280-native-review.json). They are separate from the matched
reading experiment and do not count as search-origin discoveries.

Example via the maintained CLI:

```sh
PYTHONDONTWRITEBYTECODE=1 /home/ogi-agent/.local/bin/glibc-local-run \
  /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python \
  /home/ogi-agent/github/poly_complex/apoly/atlas_search.py native \
  --request /home/ogi-agent/github/poly_complex/search-examples/t280-lattice-request.json \
  --given /home/ogi-agent/github/poly_complex/search-examples/t280-lattice-inputs.json \
  --execute --goal /home/ogi-agent/github/poly_complex/search-examples/t280-lattice-goal.json \
  --reviewer 'receiver-local human review' \
  --evidence 'supplied relation lattice, not inferred convergence' \
  --checker-budget 1
```

The first probe harness omitted `obstructed` from the independently declared
goal's status list and failed before any checker call. The exact goal contract
was corrected; no completed case was replayed. The failure receipt remains
`theory280-probe-attempt-001.json`. The launcher changes directory, so all
file arguments in the verified recipe are absolute.
`automatic_promotions=0` throughout.
