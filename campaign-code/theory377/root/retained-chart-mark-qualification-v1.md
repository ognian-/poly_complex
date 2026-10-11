# Retained marks in the reference-rate refinement

Independent review requires full B2 marks, not only the physical jump sizes.
For each extra jump in the B1-to-B2 Gamma refinement, sample its original
Thorin low/atom mark b independently with probability law U(db)/theta.
Also sample the auxiliary exponential rate R with
log-uniform law on[B1,B2], then the jump Exp(R). The joint extra marked
intensity is u U(db)(exp(-B1 y)-exp(-B2 y))dy/y. Adding the old marked
intensity u U(db)(exp(-b y)-exp(-B1 y))dy/y gives exactly the full B2
marked intensity. The auxiliary R and old/extra tag may remain retained.

If the full chart includes exchangeable event order, merge the two finite
lists with a uniformly random interleaving conditional on their counts,
preserving each list's internal order. Equivalently assign independent
uniform event times before merging. This is the marked Poisson
superposition law. Reverse coarsening can use the retained old/extra tags.
Discarding these tags is a further projection, not an invertible history map.
The generative coupling still supplies no effective conditional forward
Gamma/compound-Poisson bridge from an already sampled old Gamma value.
