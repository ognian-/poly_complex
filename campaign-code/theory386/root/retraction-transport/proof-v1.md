# Retained cycle projectors have an integral transport

Candidate supplement to the sealed CM11 construction, not an automatic atlas
admission. Let P and Q be the two actual integral Chow correspondences from
signed degree-one curves Z,Z', with P Q=Q and Q P=P. These composition
identities hold already in the Chow ring of correspondences: both factorizations
through the degree-two Tate summand of the auxiliary elliptic curve have
middle intersection degree one. On the whole elliptic curve the middle
correspondence is E times its marked point, not its diagonal or an H1 identity. Set D=P-Q.
Then D²=P-PQ-QP+Q=0. Thus U=Id+D has the integral inverse Id-D.
Moreover UP=P and QU=P, hence U P U⁻¹=Q. This constructs an actual integral
correspondence automorphism carrying the retained splitting defined by P to
that defined by Q, and fixing the common image. Its action sends ker(P) to
ker(Q). It is defined over the same retained field as both signed cycles.

This supplies a reusable normalization/retained-choice transport on this
geometric receiver. It does not choose a preferred cycle, yield an effective
cycle, give a variety automorphism, descend the individual cycle to F3, or
supply the missing CM15 H1 map. The old denominator-five full-H2 projector
remains a different functional. The square-zero law resembles the derived
parallel ghost receiver but does not identify their categories or give the
missing native adapter.

The new Lean file proves only the five abstract ring identities: square-zero
difference, left and right inverse, intertwining, and conjugation. Its
hypotheses are explicitly the four composition identities. Their geometric
realization is the written CM11 proof, not a theorem established by Lean.
The kernel check succeeded under the repository's pinned Lean/Mathlib project;
all printed axiom lists contain only propext, with no sorryAx.
