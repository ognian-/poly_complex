# A compact integral cycle and its absolute octic residue periods

This is a new, explicitly oriented period receiver. It is not an assertion
that an old exponential contour was already a compact Betti basis.
On the actual Fermat octic use x5=1 and x2=eta*y2, eta=exp(pi*i/8);
set xj=yj for j=0,1,3,4. Then F0=sum_(j=0)^4 yj^8-1.
Let Delta be the positive real simplex sum yj^8=1, yj>=0, oriented
by dy0 wedge ... wedge dy3. Let u_j multiply yj by zeta=exp(pi*i/4).
The chain

    delta=product_(j=0)^4 (1-u_j) Delta

is a compact integral four-cycle: on the face yj=0 the deck transformation
u_j is the identity, so the corresponding two boundary occurrences cancel.
Corners obey the same cancellation. Its image in the projective octic is
therefore a genuine integral cycle, not an exponential relative thimble.

For alpha_j in{1,...,7}, sum alpha_j=8k, define the residue convention

    omega_alpha=Res[x^(alpha-1) Omega/F0^k],
    Omega=sum_j (-1)^j xj dx0 ... omit dxj ... dx5,
    integral Res = (1/(2pi*i)) integral over positive tube.

This Omega is Omega_std. The inherited Theory291 native-cycle convention
uses -Omega_std, so its periods have the opposite sign before any further
factorial normalization. We explicitly do not identify the two conventions.

With this orientation and chart, the exact period is

 integral_delta omega_alpha =
  -eta^alpha2 * product_(j=0)^4(1-zeta^alpha_j)
  * product_(j=0)^4 Gamma(alpha_j/8)
  /[8^5 Gamma(k) Gamma(1-alpha5/8)].                 (1)

Proof: for Q=sumfive yj^8, the Gelfand--Leray form on Q=lambda
has positive-simplex integral
8^-5 lambda^(sumfive alpha_j/8-1) product Gamma(alpha_j/8)
/Gamma(sumfive alpha_j/8), by the Dirichlet integral. Taking k-1
derivatives at lambda=1 and dividing by (k-1)! gives the higher-pole
residue. Since sumfive alpha_j/8=k-alpha5/8, the denominator becomes
Gamma(k)Gamma(1-alpha5/8). The chart Omega is -dx0...dx4,
the rotation contributes eta^alpha2, and the five deck differences supply
the displayed factors. Differentiation transports the cycle radially in
the local lambda branch. Formula (1) is for this convention; a factorial-
normalized residue basis must be converted before comparison.

All translated cycles u^b delta have the same formula multiplied by
zeta^(sumfive b_j alpha_j). This gives a symbolic absolute period matrix,
without numerically guessing rational relations among Gamma constants.
The coordinate norm relations sum_(j=0)^7 u_i^j=0 and the projective
diagonal norm relation are annihilated by every displayed column. For
the latter, the character sumfive alpha_j=-alpha5 is nonzero modulo8.
Our exact enumerator verifies the full nonzero character count14707;
the affine rank is7^5=16807 and the removed radical rank2100.

For the integral module identification we use the Pham presentation in
[Looijenga, Proposition2.1 and Corollary2.2, pp.4--5](https://arxiv.org/pdf/1005.1733):
the affine cyclic group-ring module is quotiented by the five coordinate
norms, and the projective primitive module additionally by the product
norm. This is a source-scoped integral lattice model, not a claim that
the 16807 translates form an independent projective basis.
Nor do the displayed source statements identify our explicit delta with
their integral cyclic generator: its nonzero character periods prove
rational spanning, not integral primitivity. That generator comparison is
an additional named lattice guard.

The missing input is now concrete: express the actual A,B,C,D cycles in
this integral quotient, matching residue normalization and orientations.
We have NOT computed those coordinates, the saturated rank-four lattice,
or its exact index. Thus the old coarse sandwich is not silently replaced
by a guessed integral lattice. The formula supplies genuine absolute
compact periods and a presentation on which that next comparison can run.
