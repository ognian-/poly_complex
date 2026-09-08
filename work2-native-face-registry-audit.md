# Work2 native face-registry audit

Status: complete at Work 2051.

The 471 already certified faces in the composite-tail packet form an exact
path graph with 703 addressed path vertices, 408 distinct undirected face
edges, and 296 connected components.  All 314 seam endpoints occur in this
graph.  The 75 literal seams remain trivial, but every one of the 239
nonliteral seams crosses two different components.  No reduced seam core is
the contextual boundary of a registered face.

Therefore the existing face registry supplies **zero** of the missing native
pair cells.  This is stronger than the old observation that the seams are
not literal: even arbitrary chains of the already admitted faces do not
join them on this frozen carrier.

There is nevertheless a sharply localized reopening.  Eighty-five seam
occurrences have the same alpha-renamed descriptor shape as a certified
birth/death unit face.  That is a constructor candidate, not yet a cell:
alpha-renaming forgets the evolving carrier, label, freshness, and inverse
guards.  Work 2052 can now test exactly those guards rather than search the
whole path space.

Evidence: [registry audit](evidence/Work2-native-face-registry-audit-v1.json).
