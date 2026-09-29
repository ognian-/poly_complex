# Theory320 — a geometric constraint perturbation, not just a weight change

Retain the actual ruler constraints F1,F2,F3 and coordinates (X,Y,s) from
Theory318, but replace F3=X²+Y²−1 by F3−δ. Thus the actual circle has
squared radius1+δ. For ε>0 let E=(ε²(F1²+F2²)+(F3−δ)²)/2.
We work at s>0; local certificates additionally use the old radius d<=1/4 box.

Solving F1=F2=0 gives X0=(s²+1)/(2s), Y0=(s²−1)/(2s). The remaining
equation is g(s)=δ, where g=(s−1/s)²/2. Hence there are no positive-s
solutions if δ<0, one double-fold solution at δ0, and exactly two if δ>0:

 s±=(sqrt(2δ+4)±sqrt(2δ))/2,
 X0=sqrt(1+δ/2), Y0=±sqrt(δ/2).

The two s values are reciprocal. If 0<=δ<=d²/2, both lie in the local
box: |Y|<=d/2, X−1<=δ/4, |s−1|<=sqrt(δ/2)+δ/4<d.
This is a genuine splitting and disappearance of admissible configurations,
not a conclusion from an elimination polynomial without reconstruction.

On these solutions the Jacobian determinant of (F1,F2,F3−δ) is
4s²g'(s)=4(s³−1/s). To see the sign, the first two X,Y columns have
determinant4s² and the Schur complement is g'. Thus each positive-δ
solution is regular and has positive definite energy Hessian. Its
determinant is ε⁴[4(s³−1/s)]². It vanishes as δ tends to0; no uniform
inverse estimate survives that collision. At δ0 the Theory319 quartic
law remains the correct replacement for a nondegenerate quadratic law.

For every point in the old box, the literal elimination identity remains

 (F3−δ)−c1 F1−c2 F2=g(s)−δ.

With the old explicit bounds |ci|<=Ci, weighted Cauchy–Schwarz proves
E >= (g(s)−δ)²/[2(1+(C1²+C2²)/ε²)]. In particular δ<0 gives a positive
energy floor δ² with that coefficient. This bound is universal over the
box, whereas the finite checker evaluates rational instances and checks
the displayed exact identity. For ε0 the first two equations no longer
control zero energy, so the zero-count claim is explicitly withheld.

An exact two-branch witness is δ=289/10368, with s=9/8 or8/9,
X=145/144 and Y=±17/144. The negative-δ control has no real solution,
and erasing the sign of Y merges distinct configurations. The polynomial
and Schur eliminations agree only with this reconstruction data retained.
No claim is made about arbitrary ruler systems or all global s values.
