# Proof-relevant typed reducer

Claim 147.136. The interaction engine explores concrete terms by breadth-first local
rewrites.  Every edge records rule, redex path, guards, and endpoint.  It uses
the same root-operation rule buckets as the e-graph but does not quotient
distinct intermediate terms before higher cells are constructed.

> **Freeze evidence, not ontology.**
