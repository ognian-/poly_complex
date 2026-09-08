# Pipe/subword classes as cluster-word prefix strata

Status: exact bounded partial comparison established at Work 2055.

Write the triangular word as `W=w0(c)` and the cluster word as `Q=cW`.
For a triangular target `pi`, choose a subword `R` of the prefix `c` such
that

\[
\ell(R)+\ell(\pi)=\ell(w_0),\qquad R\pi=w_0.
\]

Whenever such `R` exists, complementing the unused prefix positions and
shifting a triangular facet into the suffix gives

\[
F\longmapsto (c\setminus R)\cup (\operatorname{shift}F).
\]

In the full bounded `S3/S4` packet this constructs exact adapters for twelve
of thirty permutation classes and nineteen of 48 pipe witnesses.  For every
adapted class, the image is exactly the cluster facets with the prescribed
prefix intersection—not merely a subset—and all eight pipe flips are
preserved and reflected.

The eighteen remaining classes split for two different reasons:

- ten classes, containing nineteen witnesses, have triangular facets larger
  than a `k=1` cluster facet and are dimensionally obstructed;
- eight classes, containing ten witnesses, fit in dimension but admit no
  length-additive completion inside the fixed prefix `c`.

Thus the six-position and nine-position carriers do meet through a natural
rank-sensitive stratum construction, but they are not globally identical.
The dimensional failures request a multi-cluster carrier; the prefix
failures request a larger word or a changed Coxeter chart.

Evidence: [prefix-stratum certificate](evidence/Pipe-cluster-prefix-strata-v1.json).
