# From a reduced special fibre to a global exclusion

Let X be a proper scheme of finite type over Z and let p be prime. Suppose
its entire scheme-theoretic fibre X_Fp is Spec(Fp). If X has no Z/p^2-point,
then X_Q and X_Qbar are empty.

Base change to R=Z_(p). The special fibre is finite. The proper morphism is
therefore finite on a neighbourhood of the closed point, by Stacks
Lemma30.21.2 (tag02OH). In Spec(R) that neighbourhood is all of Spec(R).
Write X_R=Spec(B), with B a finite R-algebra and B/pB=Fp. The image of1
spans B/pB as an R-module. Applying Nakayama to the finite cokernel of
R->B shows that R->B is surjective. Thus B=R/I for an ideal I. If the
generic fibre were nonempty, I would be zero: every nonzero ideal in this
DVR becomes the unit ideal after inverting p. Therefore generic nonemptiness
would force B=R. Its identity section reduces to a Z/p^2-point, contradicting
the hypothesis. Empty rational generic fibre remains empty after the
faithfully flat extension Q->Qbar.

Neither flatness nor smoothness of X is assumed. It is essential to know
the full scheme fibre, including reducedness, not just its rational points.
It is also essential that the fibre has one rational point of scheme length1;
a singular point can admit ramified generic branches even when a rational
unramified lift fails. A single affine chart is insufficient for a proper
parameter scheme unless it is proved to contain the whole fibre.

For the literal cubic329, the parameter scheme is the zero locus of the
restricted cubic section on Gr(3,6)_Z and is projective over Z. All20 standard
Grassmann charts cover this scheme. The new geometry computation gives17
linear reduced point ideals and3 unit ideals overF7; their Plucker points
coincide. A full nine-variable chart linearization has a left-null witness
whose pairing with the mod49 defect is2mod7. After independent verification,
these are precisely the hypotheses of the lemma. The old bounded searches
and unramified lift failures acquire global force from the NEW complete
reduced-fibre calculation. They did not imply global exclusion on their own.

This excludes planes on the pinned cubic over every characteristic-zero
field extension. It does not exclude nonplanar algebraic surfaces, prove
target-cycle membership or provide a Hodge correspondence. Those original
broader questions remain pending.

Primary source for the one imported finiteness theorem:
https://stacks.math.columbia.edu/tag/02OH (read2026-10-11).
The Nakayama/DVR argument and the application are explicit above.
