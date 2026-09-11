# Theory 125 instance-chart contract

**Prospective Contract 125.I.** A search chart item is

```text
(sort, witness_id, base, domain, coefficients, response_order,
 nullhomotopy, marking, incidence_interface, authority, obligations).
```

A hyperedge may fire only when every coinput is present and the base/domain,
coefficients, marking, and incidence interfaces unify. Unification may narrow
a domain but cannot cast receivers or invent a comparison map. Relaxed search
may retain at most one missing port on each of the geometry and realization
axes. It must return the obligations and first separator.

This is a prospective visibility mechanism. `witness_id` refers to an atlas
instance, not merely a grammar sort; `incidence_interface` records attachment
ports. Search cannot promote itself or infer an unrestricted Hodge theorem.

> **Freeze evidence, not ontology.**
