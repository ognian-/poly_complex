# CM15: a global sufficient common Weil level

This is a new receiver argument for the unchanged two actual finite Schwartz vectors. The old rank-32 integral Lie lattice and its certificate `B R=10 I` are necessary inputs, as is the proved Theory376 local commutator inclusion. They are not reclassified as new computations. The source unitary splitting and the Schrödinger representation are imported from the pinned primary theta source in the input packet; this theorem is conditional on those explicitly stated source constructions, not on their uncomputed scalar values.

Let E=Q(zeta_15), F its real subfield, H=diag(2,2,3-2(zeta+zeta^-1)), and G=SU(H). Use the actual rank-three V and rank-two multiplicity W of the source, and both actual switches S_i and finite Schwartz functions of Theory374. The rational symplectic chart C has denominator 2 and inverse denominator 9300. Both switches and inverses have prime denominators in {2,3,5,31}. These are actual charts, not the rank-five extension discarded earlier.

**Claim.** Subject to the source unitary Weil splitting, the principal congruence subgroup of G(O_E) of level

    M=2^23 3^10 5^15 31^10
     =12389947063789905471744000000000000000

fixes both supplied finite Schwartz vectors pointwise. This is a sufficient, generally nonminimal global level. No individual local phase value is computed. No assertion about H1 maps, ordered nonzero surface period, or any of the twelve exceptional codimension-two cycles follows.

At p outside S={2,3,5,31}, E/F is unramified (or split), H is unimodular, and C,S_1,S_2 and their inverses are integral. Thus the compact integral symplectic action preserves the relevant self-dual lattice. With the source conductor-zero additive character, the odd-prime unramified Weil construction preserves its characteristic-function line. In the Schrödinger circle extension, choose the unique scalar representative that fixes this nonzero function. Uniqueness shows multiplication is respected: this defines an honest group section, separately for each vector after its supplied switch. Compare this section with the actual source G-section **inside the same circle extension**. The ratio is a smooth scalar character of G(O_F tensor Z_p). It remains to prove that every such character is trivial. A bare assertion about a sign in a double cover would not suffice.

Each factor of this compact group has residue quotient SL3(k) in the split case or SU3(k2/k) in the inert case, with q=|k|>=7. The split quotient is perfect because elementary matrices generate SL3 and e_ij(a)=[e_ik(a),e_kj(1)] for distinct indices.

Here is a calculation also covering the center in the nonsplit case. In the isotropic Hermitian basis J with antidiagonal entries one, write

    u(a,b) = [[1,-bar(a),b],[0,1,a],[0,0,1]],
    b+bar(b)+bar(a)a=0,
    t(c)=diag(c,1,c^-1), c in k*, c != 1,-1.

Then t(c) lies in SU3 and direct multiplication gives

    [t(c),u(a,b)] = u((c-1)a,(c^2-1)b+(c-1)bar(a)a).

This maps U bijectively to U: recover a=A/(c-1), then b=(B-(c-1)bar(a)a)/(c²-1). The target Hermitian constraint implies the original constraint by substitution. Therefore every element of U is a commutator. The opposite U has the same property by conjugation. The unitary Bruhat/root-group generation theorem gives SU3=<U,U^->, proving perfectness of the full finite group, not only its quotient by the center. Primary anchor: R. Steinberg, *Lectures on Chevalley Groups* (Yale notes), Theorem 33, Lemmas 63–64 and their corollary for the twisted A2 group; URL and downloaded digest are pinned in `main-constructor-source-seal-v1.json`. The trace/norm construction in Lemma64 covers precisely this twisted rank-one case. The explicit commutator calculation above supplies the perfectness deduction independently.

Let K_n be the nth congruence subgroup of an unramified integral factor. Smoothness and the defining unitary/determinant equations identify K_n/K_(n+1) with the additive adjoint Lie algebra over k. Its conjugation coinvariants are zero. Indeed the trace pairing on this Lie algebra is nondegenerate when char(k) does not divide 3: after the étale quadratic extension it is the familiar nondegenerate trace pairing on sl3, and nondegeneracy descends. Its invariant vectors are zero. For SU3, commuting with u(0,b), b nonzero of trace zero, and its opposite forces a matrix to be diag(a,d,a); commuting with a root element with first parameter nonzero forces d=a. Hence the full centralizer is scalars, whose trace-zero part is zero in characteristic other than 3. For SL3 use elementary root matrices with the same conclusion. Trace duality gives zero coinvariants.

A smooth character chi of K kills some K_N. Suppose inductively it kills K_(n+1). Its restriction to K_n/K_(n+1) is invariant under K, hence factors through the zero coinvariants and vanishes. Descending to n=1 shows chi factors through the perfect finite residue quotient; it is trivial there as well. Products of local factors retain this property. This proves pointwise stabilization at every p outside S, without computing infinitely many source phases.

At p in S the already proved necessary input is the Theory376 integral commutator theorem: writing c=v_p(10), a sufficiently deep Lie-level n has K_(2n+c+2) inside [K_n,K_n]. The supplied old sufficient matrix level and convergence bounds yield, respectively, depths 23,10,15,10 at 2,3,5,31. A ratio character vanishes on these commutators. Combining these four actual local bounds with the good-prime result proves the stated global level.

The new script checks the exceptional-prime set directly from disc(E), Norm(det H), and the actual chart, and checks all q³ root elements at q=7,11,13 plus scalar centralizers. These finite pilots test signs and conventions; the preceding argument proves all good primes. At q=3 there is no c other than ±1 in k*, so this particular root proof is intentionally rejected; bad primes are handled by the different local theorem. Replacing SU3 by U3 is also rejected: the determinant supplies nontrivial characters. Replacing the actual source splitting, actual additive-character conductor, or either actual chart invalidates the inference and triggers recomputation of the comparison and bad-prime set.

Authority: independently reconstructed receiver proof with explicitly imported primary-source Weil representation/splitting and earlier proved local analytic commutator theorem; exact arithmetic checks are a separate authority class. No atlas promotion is automatic.
