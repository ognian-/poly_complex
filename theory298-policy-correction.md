# Append-only trajectory grouping correction

Independent publication review found that selecting work actions by source
path put the same six actions in both the RDIC and Kähler trajectories, since
they share theory298-rdic.md. The original export accurately warned about
correlation and left effective sample size unknown, but its action membership
was too coarse. No model was trained and no mathematical claim depended on it.

Preserve theory298-policy.json as the first frozen export. The preferred
projection for any future data preparation is theory298-policy-disjoint.json:
four nested-loss/curvature/kernel/Hamilton actions belong to RDIC; two
fixed-algebra/relative-gauge actions belong to Kähler. The two records still
share a mathematical dependency group and are not independent samples.
Only the per-family action projection changes; original evidence remains
available. Training readiness stays closed and automatic_promotions=0.
