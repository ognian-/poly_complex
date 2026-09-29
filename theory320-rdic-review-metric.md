# Theory320 independent RDIC review of actual constraint perturbation

Reviewed files:

- `theory320-metric.md`, SHA256
  `1b414105b6534a4fe9ec7abbddcdacefc7f300bdf92ec1c014601fcf8d92b337`.
- `apoly/theory320_metric.py`, SHA256
  `1ad0ebf4fed083328975ebe31d78444494081fe0ce2f5bf6e98cfefa04f58d5c`.
- `tests/test_theory320_metric.py`, SHA256
  `4ecff3d57cd63026e4fd21af9f4be95be9f1aa154655cf1f9f272f97456de1af`.

Role: independent skeptical review, not coauthoring the candidate.
No metric files edited. Automatic promotions = 0.

## Reconstruction

The unchanged first two equations solve uniquely for
X=(s+1/s)/2 and Y=(s-1/s)/2 when s>0. Substitution in the actually
perturbed third equation gives g(s)=delta with
g(s)=(s-1/s)^2/2. The reconstructed configurations are therefore absent
for delta<0, unique at delta=0, and exactly the displayed reciprocal pair
for delta>0. This is a genuine change of the constraint set, not merely
a rescaled norm on the old equations.

For 0<=delta<=d^2/2, the bound sqrt(delta/2)<=d/2 and the elementary
inequality sqrt(1+delta/2)-1<=delta/4 give
|s-1|<=d/2+d^2/8<d when 0<d<=1/4. Both branches are genuinely in the
declared local box. The exact witness reconstructs X=145/144,
Y=+/-17/144 and s=9/8 or 8/9, with delta=289/10368.

The first two X,Y Jacobian columns have determinant 4s^2. Differentiating
the eliminated third equation gives g'(s)=s-1/s^3, hence the full
determinant on a geometric zero is 4(s^3-1/s). At a zero the energy
Hessian is J-star diag(epsilon^2,epsilon^2,1) J, so its determinant is
epsilon^4 (det J)^2 and it is positive definite for epsilon>0,
delta>0. It degenerates at the collision. This does not imply a uniform
inverse bound up to delta=0.

The all-point residual identity uses the old two elimination coefficients
and subtracts delta only from the last constraint. Weighted Cauchy-Schwarz
gives exactly the displayed coefficient
1/[2(1+(C1^2+C2^2)/epsilon^2)]. Since g>=0 for positive s, negative
delta yields the advertised positive floor. At epsilon=0 the two lost
constraints no longer control energy zeros; the service correctly withholds
the zero-count field rather than transferring the geometric count.

## Executed checks and conclusion

All six metric tests passed with `PYTHONPATH=apoly`. An independent
permutation-expansion determinant checker agreed with the service's cyclic
three-by-three determinant formula for all 19,683 matrices with entries
in {-1,0,1}. The unusual pair of cancelling signs in that implementation
is algebraically correct, though a conventional determinant formula could
be easier to read in later maintenance.

No mathematical or contract blocker found. Minor wording suggestion only:
the final sentence's disclaimer about "all global s values" could say
"s<=0 or changed ruler systems" because the body does correctly give a
global count over the explicitly declared positive-s receiver. Local
energy bounds and positive-s configuration counts have distinct scopes.

Authority: exact receiver-local algebra, reconstructed real solutions and
written all-point inequalities; finite test grids do not establish the
universal theorem by themselves. No arbitrary ruler classification,
metric-independent coercivity, or broad benchmark discharge follows.
