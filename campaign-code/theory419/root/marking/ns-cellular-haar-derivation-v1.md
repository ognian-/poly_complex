# The retained means extend to the compact cover, with changed scale ranks

The prior Theory418 construction fixed a noncanonical index-two subgroup
chain H16>H8>H4>H2>1 in the actual right deck group. It gave fiber means
of ranks9,18,36,72,144. This calculation uses the same chain and labels on
the compact cellular model from ns-cellular-prym-derivation-v1.md.

Identify the144 labels with group elements using the retained base label.
Left monodromy transports the lifted rose edges. Right multiplication by h
commutes with that transport and preserves the lifted cyclic order, hence
permutes not only vertices and edges but the capped faces. Every such map
is induced by the corresponding holomorphic deck automorphism of the compact
curve. The code verifies the actual face permutation and both chain-map
equations D1 R1=R0 D1 and D2 R2=R1 D2 for every h in H16. The normalized
averages E_H therefore commute with the compact boundary, are idempotent,
and satisfy E_H E_K=E_H when K⊂H. Their induced maps on the retained H1
basis are computed by intersection with its explicit cycles, and all
individual deck actions are integral symplectic matrices.

The mean dimensions on C0,C1,C2 and H1 are respectively

| subgroup order | C0 | C1 | C2 | H1 | quotient genus |
| --- | --- | --- | --- | --- | --- |
|16|9|27|18|2|1|
|8|18|54|28|10|5|
|4|36|108|48|26|13|
|2|72|216|96|50|25|
|1|144|432|192|98|49|

Consequently the compact H1 decomposition is a rank2 mean plus details of
ranks8,16,24,48. The last detail is exactly the central Prym anti-space;
the intermediate order-two subgroup is the retained central involution.
The means are self-adjoint for the intersection form, since deck inverses
belong to the same subgroup. Distinct details are orthogonal for that form.
This alternating form is not a positive Hilbert metric. A geometric Hodge
star or period operator still needs its own comparison.

The branch cells are essential. Treating them as a free H16 set would
predict H1 rank8 instead of2. Their actual stabilizers change C2, and the
code retains each fixed-face count. No arbitrary RDIC attachment is covered
by this proof: its commuting boundary comes from the actual lifted deck
action. The largest denominator of E_H on this integral H1 basis is the
subgroup order, so the rational decomposition is not an integral direct
sum. The Prym half-polarization and the integral extension data remain
distinct from these normalized averages.

This supplies the previously missing compact branch-compatible cellular
extension for the named NS cover. It does not supply the original K3 H2 or
product134 cochain maps, nor identify its periods with octic H4. The new
source-driven Heisenberg calculation in the integral lane must retain its
factor-of-four central normalization when using this particular Prym pair.
