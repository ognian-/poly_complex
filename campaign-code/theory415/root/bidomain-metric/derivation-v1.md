# Which inverse period metrics give an all-time Markov bidomain?

This is a new application of the pinned graph bidomain operator in arXiv:2609.18351v1, main.tex lines285-347. It changes the conductances on the actual addressed81-vertex,324-edge Work2 product graph to the axis-constant inverse-metric family. The original noncommuting weighted matrix and its delayed-positivity theorem remain separate. The source supplies the graph Schur construction; the ratio criterion below is derived here. No claim of literature novelty or new paper-body absorption is made.

Let L_j be the unweighted Laplacian on the j-th C3 factor of C3^d, d>=2. Give the two source networks positive axis conductances a_j and b_j, so Li=sum a_j L_j and Le=sum b_j L_j. The source operator is B=Li(Li+Le)^(-1)Le on mean zero, extended by zero on constants. The L_j commute, but that alone does not make -B a Markov generator. The exact criterion is

    -B is a coordinate Markov generator iff all ratios a_j/b_j are equal.

For sufficiency, if Li=c Le, then B=c/(1+c) Le, whose off-diagonal entries are nonpositive and whose rows sum to zero. Its heat operators preserve the coordinate cone at every nonnegative time.

For necessity, fix two axes i,j. Functions depending only on those coordinates form an invariant subspace for Li,Le, their mean-zero inverse and B. The lift Q from9 functions to3^d functions is positive and reflects coordinate positivity. Thus if the full heat family preserves positivity, the restricted nine-state heat family does too, and its generator must have nonnegative off-diagonal entries. This last necessary condition follows directly by differentiating its heat entry at time zero.

Put h(a,b)=ab/(a+b). The eigenvalue of B on the constant, i-detail, j-detail and joint-detail spaces is respectively

    0, 3h(a_i,b_i), 3h(a_j,b_j), 3h(a_i+a_j,b_i+b_j).

On C3, the constant projector has every entry1/3, and its complement has an off-diagonal entry-1/3. Hence the entry of the two-axis B from(0,0) to(1,1) equals

    [h(a_i+a_j,b_i+b_j)-h(a_i,b_i)-h(a_j,b_j)]/3
      = (a_i*b_j-b_i*a_j)^2
        / [3(a_i+b_i)(a_j+b_j)(a_i+b_i+a_j+b_j)].

Every denominator is positive. Unless the ratios agree this entry is strictly positive, contradicting the Markov generator condition. Applying the argument to every pair proves necessity. The symbolic rational identity is checked exactly. This argument works for all positive real axis conductances, not just the sampled rational cases. It is restricted to this axis-constant product receiver; it does not classify arbitrary conductances or graphs.

The probe reconstructs each L_j from the actual addressed boundary, verifies their sum and commutators, constructs four exact81-by81 Schur operators, checks symmetry, rank80 and constant kernel, and checks the actual two-coordinate intertwiner BQ=QB2 with Q^TQ=9I. The cases include an isotropic positive example, the actual inverse-metric example r=(1,4,2,8), a square-Hermitian example r=(1,1,2,2) that still fails the Markov condition, and a nonuniform proportional pair a=(2,4,6,8), b=(1,2,3,4) that is Markov. The last example prevents incorrectly claiming that arbitrary intracellular conductances must themselves be isotropic. The criterion is about their ratios.

Now specialize to the original inverse-period-metric family with uniform extracellular conductance b_j=1 and intracellular conductance a_j=1/r_j. Its already proved seam metric is G=diag(r_j)/9, with original phase equations and cup data retained under the named signed transport. In a specified marking tau=iy, y>0, Hermitian compatibility is r1=y^2*r0 and r3=y^2*r2. The new Markov criterion says all r_j are equal. Therefore in this family both properties hold exactly when y=1 and all four resistances agree. Even at y=1, unequal factor resistances give a Hermitian metric and fail the all-time Markov criterion.

This is an explicit junction of the period/Cayley-Menger metric line with the RDIC positivity question. It does not identify the unspecified original elliptic curve, replace the geometric cochain/de Rham comparison, preserve the old optimizer, or prove that no other metric/cone/state can work. With a nonuniform extracellular network the ratios can be kept constant and the obstruction changes; that is an allowed new receiver only when its state and geometry are retained explicitly. Eventual positivity and sampled entropy remain possible for the non-Markov cases, so the earlier delayed construction supplies a separate route. No instantaneous entropy production is inferred from that delayed route.

The immediate successor question is to construct the actual state/clock and original-period comparisons for the allowed pair of networks, or certify delayed bounds for a chosen Hermitian non-Markov member while recomputing its all-sector Work2 optimum. The new classification is a completed subclause of the existing changed-conductance question; broader parents remain pending.
