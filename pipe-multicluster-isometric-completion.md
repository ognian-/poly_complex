# Isometric multi-cluster completion of the pipe/subword packet

Status: exact bounded theorem established at Work 2056.

Replace the cluster prefix `c` by `c^k` and retain the triangular sorting
suffix `W=w0(c)`.  For every bounded target `pi`, the computation finds the
least `k` for which `c^k` contains a length-additive left complement `R` with

\[
R\pi=w_0.
\]

Every one of the thirty `S3/S4` triangular subword classes has such a
complement by `k<=3`.  Twelve classes occur at `k=1`, twelve at `k=2`, and six
at `k=3`; their witness counts are respectively `19,22,7`.  In each case the
48 pipe/subword witnesses map bijectively onto the complete multi-cluster
prefix stratum.

The relation is metric as well as simplicial.  All 21 pipe flips are exactly
the induced ambient multi-cluster flips.  For every pair of witnesses in the
same class—28 pairs total—the pipe flip distance equals the shortest distance
in the *whole* ambient multi-cluster flip graph.  No path leaving the stratum
provides a shortcut.  The three cycle directions are consequently retained.

This is the desired rank-skipping behavior: a class too large for the
ordinary associahedron survives unchanged after increasing the relative
multi-cluster level.  It does not establish arbitrary-rank universality,
convex polytopality of every multi-cluster complex, or preservation of a
particular Euclidean/GKZ realization.  Those remain distinct questions.

The carrier sizes used here are `5,14` facets for `A2` at levels one and two,
and `14,84,330` facets for `A3` at levels one through three.

Evidence: [isometric completion certificate](evidence/Pipe-multicluster-isometric-completion-v1.json).
