# Source precision and the blowup splitting

This addendum qualifies the citation in join-pairing-derivation-v1.md without
changing its evidence. Stacks tag0FVA proves the excess pullback formula. It is
not a citation for the additive Betti decomposition itself.

For our blowup q of a smooth fourfold along a smooth curve Z, the standard
splitting used is

H4(Bl_Z X,Q) = q*H4(X,Q) + j*p*H2(Z,Q) + j*(xi p*H0(Z,Q)),

where the latter two terms mean Gysin pushforward j_* and xi=c1(O_E(1))
on E=P(N_Z/X). This follows from the long exact cohomology sequences of the
pairs (Bl_Z X,E) and (X,Z), whose complements agree, and the projective-bundle
formula H*(E)=H*(Z)[xi]/(xi^3+c1(N)xi^2+...). Pullback splits because q_*q*=1.
The two displayed exceptional classes are independent: their mutual pairing
is minus integral_Z of a point, from j*j_*=-xi and integration over the P2
fibres; the point class has square zero. Their two-by-two pairing is therefore
nondegenerate. The pair sequence supplies no further H4 classes. There are two
such blocks for our two disjoint curves. Their pushforwards to X are zero,
so they are orthogonal to q*H4(X). This proves precisely the decomposition and
orthogonal-complement implication needed in the derivation.

The normal bundle, exceptional intersections and mixed Kunneth vanishing are
checked on the actual separated-curve geometry in that derivation; a formal
Chern-class identity without those inputs would not suffice. The independently
reviewed multiplier is -d on rational cohomology. No equality of Chow motives
or identification with the original24 marking is inferred.

Primary source anchors retained here: Stacks0FFC for projection,02U4 for Chern
operations,0FVA for excess pullback. The DuqueFranco–Villaflor join-period theorem
has even-dimensional factors; it is a comparison guard, not a theorem applied
to our odd-dimensional factors. The finite checker checks algebraic parts,
not the above topological argument.
