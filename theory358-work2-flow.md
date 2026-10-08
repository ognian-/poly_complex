# Sharp complete-period correction on a native nonuniform family

The receiver is the original addressed 324-cell top cochain module, with
486 second cells and no fourth cell. Coefficients are rational; integer
corrections have literal integral cell coefficients. This construction
preserves all85 retained periods (84 independent) and all original seams.

Let e be any of the324 oriented three-cells and let |t|≤1/2. The admitted
family consists of the actual supplied cochains

`f=t e + δh0 + J0`, with `h0∈C2(Q)` and `J0∈C3(Z)`.

This includes dense representatives. The two supplied decomposing operands
are checked against the complete literal f, rather than inferred from a
label or period rank. Inputs outside this family are rejected.

The unit-flow certificate has82 nonzero top coefficients, norm1/8, and a
literal126-coefficient primitive h with `g−e_template=δh`. It was proposed by
linear programming, then reconstructed and checked using exact rational
arithmetic on every original cell and all retained periods. The numerical
optimization is not proof authority. Signed coordinate permutations and deck
translations transport this one certificate to every addressed e. Multiplying
by t, subtracting h0 and taking the integer correction −J0 gives an exact
feasible output with norm |t|/8. The arbitrary supplied dense input is retained
in the output correction square.

For the sharp lower bound take the original retained three-cycle B_v that is
the oriented boundary of the corresponding ambient four-cube. It has eight
coefficients ±1 and contains e with coefficient ±1. Naming its ambient cube
does not adjoin that cube to the receiver. For every feasible corrected g',
its period on B_v equals ±t modulo Z, because B_v is closed and integral.
For |t|≤1/2 every integer translate has absolute value at least |t|. Therefore

`|t| ≤ |<g',B_v>| ≤ 8 ||g'||∞`.

The exhibited g attains this bound, so the infimum over **every integer
correction branch and coboundary primitive** is exactly |t|/8. No enumeration
of all integer branches is needed. In particular the nonuniform phase t=1/10
has optimum1/80. The unit-flow choice is not canonical.

This does not determine the optimum of an arbitrary rank84 period class or
supply an all-degree polynomial extension, group-presentation relift, or
geometric filtration. Those broader registered questions stay open.
The independent reconstruction, hostile ingress and all-orbit receipts are
under `campaign-code/theory358/review/flow-*`; native tests are in
`tests/test_theory358_flow.py`. The generic cycle pairing bound and centered
integer-distance lemma have a separate Lean kernel check. That formal kernel
does not certify the numerical search, the certificate's actual incidence
matrix, or a geometric realization.
