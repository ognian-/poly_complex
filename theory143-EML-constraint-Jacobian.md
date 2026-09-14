# EML constraint Jacobian

Claim 143.106. Orient every EML gate by the constraint
\(F=z-e^x+\log y=0\).  Its Jacobian row is
\((-e^x,1/y,1)\) on the two inputs and output.  Gluing gates gives a sparse
constraint Jacobian whose output-variable block is unit triangular for a
DAG.  Values, first jets, and adjoints therefore share one incidence
skeleton.

> **Freeze evidence, not ontology.**
