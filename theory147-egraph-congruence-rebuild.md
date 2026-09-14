# E-graph congruence rebuild

Claim 147.135. Rebuild canonicalizes every child class and merges parent nodes with identical
operators and canonical children.  This single congruence step implicitly
propagates independent leaf simplifications through all enclosing contexts,
which is the e-graph's principal compression mechanism in the fixture.

> **Freeze evidence, not ontology.**
