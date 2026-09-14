# Lazy typed operator schema

Claim 143.9. A global operator is stored as an indexed edge schema
\((V,E,s,t,w,\rho,P)\), with typed weights, connection transports, and a fold
projection.  Matrix-vector products stream over edges and never materialize a
dense \(5191\times5191\) matrix.  Higher cells and proof routes are loaded only
when a requested mode intersects their stable identifiers.

> **Freeze evidence, not ontology.**
