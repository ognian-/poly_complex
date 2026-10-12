# Correction to Theory393 section objectives

Independent review identified a missing target weight in the description of
test56. Keep the original computation frozen: its energy comparisons are
correct, but the stored section S is not generally the minimizer of the
unweighted trace displayed alongside them.

For the original metric G and projection p, put
Q_G=(p G^(-1) p^t)^(-1) and R_G=Q_G^(-1). The actual imported minimization uses
E_(G,R_G)(X)=tr(R_G X^t G X). The fresh reviewer reconstructed stationarity on
all12,90,2 positive-support tangent directions of the respective a,b,c cases.
The independent root correction solves both this objective and the unweighted
objective from the full tangent Gram matrices. All six stationary sections are
feasible and positive, so strict convexity proves their global minimality on
the declared positive chain-section cone. Weighted and unweighted solutions
differ by ranks4,10,0, respectively. Thus the distinction is substantive.

For any fixed SPD source weight H and fixed SPD target weight R, with W=S-T,

    E_(H,R)((S+T)/2)
      = (E_(H,R)(S)+E_(H,R)(T))/2 - tr(R W^t H W)/4.

The final term is positive for W nonzero. Distinct specified feasible sections
therefore cannot both minimize one fixed such objective. Both weights must be
held fixed for this assertion. The split metric H=V^(-t)V^(-1), V=[T,ker p], has
quotient metric I and satisfies T^t H W=0. Hence its retained section T is its
unique minimizer, with target weight I. The frozen original unweighted energy
inequalities remain useful comparisons but are not minimum certificates for S.

This correction supersedes only the original-minimizer wording in test56,
the first section of root-derivations-v1.md and the corresponding output label
in competing-sections-v1.json. The competing-choice obstruction, positive
feasibility, and difference ranks5,14,1 remain valid. No global metric choice,
geometric Cayley-Menger realization, or native composition is inferred.
