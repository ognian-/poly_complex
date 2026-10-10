# Pending explicit same-carrier heat kernel and clock interval

This refines the already registered normal-matrix minorization subtest. Actual source compact N=Gamma\G, coordinates and probability Haar are those of the published closed contact H. Write X=partial_x, Y=partial_y+x partial_c, Z=partial_c and H=-(ell^-2/h)X^2-(ell^2/h)Y^2-(h/4)Z^2. All three fields are divergencefree for Haar. No original81/group-von-Neumann adapter is asserted.

On the universal group the global Brownian system has X_s=x+sqrt(2/(h ell^2))B1_s, Y_s=y+sqrt(2 ell^2/h)B2_s, C_s=c+integral_0^s X_r dY_r+sqrt(h/2)B3_s. The Brownian motions are independent. Ito equals Stratonovich in the area term since [X,Y] quadratic covariance is zero. Its generator is -H, and the explicit formula is nonexplosive. Conditional on the two endpoint Brownian bridges, the remaining vertical increment has independent Gaussian variance hs/2. Thus the universal joint density is the horizontal Gaussian density times the expectation of the vertical Gaussian with the area shift.

The actual left lattice translates q to (qx+a,qy+b,qc+C+a qy), integers a,b,C. Sum in C first: the periodized Gaussian theta_{hs/2}(t) has nearest-integer lower bound (pi hs)^(-1/2)exp(-1/(4hs)), uniformly in t, so the uncontrolled Brownian area causes no lower-bound debt. Retain the horizontal a=b=0 term for p,q chosen in a unit-coordinate fundamental domain. Its endpoint differences have absolute values at most1. This yields

K_s(p,q) >= h/(4pi s sqrt(pi hs)) exp(-[h(ell^2+ell^-2)+h^-1]/(4s)).

The central theta sum is uniformly bounded for s in any compact positive-time interval. The horizontal two-dimensional Gaussian sum converges uniformly on compact endpoint/time sets, providing uniform convergence of the periodized density. Brownian bridge area depends continuously on the endpoints in L2, and the bounded smooth theta permits dominated convergence. Hence the quotient kernel is jointly continuous and strictly positive. The lattice-invariant global process gives the semigroup and mass1. Its symmetric generator on the actual C-infinity core identifies it with the already published self-adjoint closure of H; this core-identification step is essential and is explicitly requested for independent review.

For 0<a<b put D=h(ell^2+ell^-2)+h^-1 and
m(a,b)=h/(4pi b sqrt(pi hb)) exp(-D/(4a)).
Then K_s >= m(a,b)>0 on [a,b]. No elliptic-kernel theorem is inferred merely from an eigenvalue list.

For the actual heat-time probability S with Laplace L_u(lambda)=exp(-u Psi(lambda)), use the published exact Psi(lambda) >= (1/2)log(3lambda/4)+EulerGamma. Set
lambda=max(1,(4/3)exp(2(log16/u-EulerGamma))), a=log4/lambda.
Then L_u(lambda)<=1/16 and P(S<a)<=exp(lambda a)L_u(lambda)<=1/4.
The scaled logarithm integral also gives Psi(mu)<=pi sqrt(3mu)/4 for every mu>0. Set mu=1/(12pi^2u^2), b=max(2a,log2/mu). Since 1-L_u(mu)<=u Psi(mu)<=1/8,
P(S>b)<=(1-L_u(mu))/(1-exp(-mu b))<=1/4.
Thus P(a<=S<=b)>=1/2 for every fixed u>0, without a finite first moment. The subordinated kernel dominates m(a,b)/2 times Haar. The explicit c=min(1/4,m(a,b)/4) is positive, strictly less than1 and no greater than that domination coefficient. It can be used in the independently reconstructed all-normal-state conditional entropy contraction to the constant-matrix expectation E. It depends on u,h,ell and is not an optimal or infinitesimal MLSI constant.

Status: root mathematical candidate pending skeptical same-H/kernel/normalization reconstruction. No new facet/incidence/native port, no broad parent closure and automatic_promotions=0. Preserve this prospective route in the existing subtest and successor backlog even if a guard fails.
