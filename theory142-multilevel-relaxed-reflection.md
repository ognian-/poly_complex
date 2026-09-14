# Multilevel relaxed reflection

Claim 142.123. A two-level search combines two to four chart objects per rule, retains both
directly connected and semantically strong disconnected candidates, and then
feeds the best virtual outputs into a second pass.  The disconnected lane is
deliberate: it asks for missing bridges rather than hallucinating existing
edges.  Candidate provenance records every contributing object and rule.

> **Freeze evidence, not ontology.**
