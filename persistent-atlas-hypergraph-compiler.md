# The persistent atlas becomes an executable dependent hypergraph

The compiler reads, rather than replays, Theory 93's promoted artifacts.  It
loads all 783 productions, 782 nodes, 1,678 edges, 585 higher cells, 548
residual signatures, and 210 proof routes.

Of the productions, 735 already declare input and output sorts.  The 48
oldest rules do not; compilation assigns them `legacy:any` only as an
explicit opaque obligation, never as permission to match everything.

All atlas edges and higher incidences resolve.  A new structural fact became
visible: 153 residual records refer to 17 semantic locus names rather than
node identifiers.  The runtime therefore creates 17 `anchor-only` proxy
nodes, so every residual attaches without pretending those loci were among
the inherited 782 atlas nodes.  This is a faithful repair of representation,
not an ontological promotion.

The compiled object supports typed production lookup, graph traversal,
higher incidence, residual attachment, and proof-route preservation.  It is
the substrate on which adaptive search will operate directly.

