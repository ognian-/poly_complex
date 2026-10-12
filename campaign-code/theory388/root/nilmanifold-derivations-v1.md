# A varying positive metric on the marked Heisenberg carrier

This is a new bounded candidate prompted by the Theory388 fixed-metric
obstruction and prospective atlas/corpus searches. It is not an original
research claim about Ricci flow in the literature. The contribution here is
the explicit adapter between the repository's marked group and a geometric
metric/curvature receiver, with a changed positive parameter and hostile
signature checks. Root admission follows independent reconstruction.

## Integral labels and the mapping torus

Use the exact integral multiplication of the history packet:

    (a,b,c)(a',b',c')=(a+a',b+b',c+c'+a b').

It acts on R^3 with coordinates (t,u,v) by

    D_(a,b,c)(t,u,v)=(t+a, u+a v+c, v+b).

Direct composition gives exactly that multiplication. Mark A=(1,0,0),
B=(0,1,0), C=(0,0,1); then [A,B]=C. The action is free: a fixed point forces
a=b=c=0. It is properly discontinuous: bounded initial/final coordinates
bound a, then b, then c. Reducing t and v modulo1 and then u gives a compact
fundamental cube with face identifications. Thus the quotient is a smooth
compact nilmanifold of exactly the marked integral Heisenberg group.

It is the torus mapping torus of the H1 shear M=[[1,1],[0,1]]. This must not
be called the mapping torus of the previously studied automorphism of the
entire Heisenberg group, which would have one extra dimension. No new original
Work2-to-Heisenberg realization has been supplied: its explicit commutator
obstruction remains.

## Positive metric and operator descent

For r>0 set

    g_r=dt^2+r^2(du-t dv)^2+dv^2.

All three displayed one-forms are deck-invariant. The metric is positive,
smooth and descends to the compact quotient. Its fibre matrix is

    G(t)=[[r^2,-r^2 t],[-r^2 t,1+r^2 t^2]],
    M^t G(t+1) M=G(t), det G(t)=r^2.

This replaces the impossible fixed positive M-invariant metric by a varying
metric with the correct gluing law. It does not contradict the fixed-metric
obstruction. The volume density is r, and the normalized quotient volume is
represented by dt du dv on the fundamental cube. Orientation of a specific bar
fundamental cycle versus a de Rham three-form remains a separately marked
comparison; the service does not infer that pairing merely from volume1.

The Laplace-Beltrami expression is

    Delta_r = d_tt +(t^2+r^-2)d_uu+2t d_uv+d_vv.

The divergence first-order terms vanish: the inverse metric depends only on
t, but its t row is constant. Under a deck map with Jacobian J, the program
checks J g_r^-1(t) J^t=g_r^-1(t+a). Each deck coordinate is affine, hence its
second-derivative correction is zero. This proves operator covariance, not
just equality of volume determinants. It supplies this compact geometric
receiver's own positive heat operator. It supplies no intertwiner with the
original Work2 generator, the original nonlinear Psi, a retained recorder, or
a specified Gamma source law.

## Curvature from the newly read source mechanisms

The source pin/excerpts are in `nilmanifold-source-read-v1.json`.
arXiv:2609.40042v1 writes its Nomizu operator L with the opposite sign to the
left-invariant Levi-Civita operator used here. For trivial isotropy L=-nabla,
R_x(y)=L_y(x), and its Ricci quadratic trace is
tr(-R_x^2+R_(L_x x)). The source's isotropy correction vanishes only because
this receiver has isotropy0. Its Einstein conclusion for a different
homogeneous space is not transported.

arXiv:2609.17183v1 supplies the explicit signature-aware Koszul and Ricci
contraction. Its central direction is timelike in the inspected case.
We implement the signature explicitly and independently compute the entire
curvature from the Koszul connection. The receiver here is positive definite;
the Lorentzian source outcome is an actual hostile transfer control.

In the orthonormal frame

    E0=d_t, E1=r^-1 d_u, E2=t d_u+d_v,

the only bracket is [E0,E2]=r E1. With eps_i=<Ei,Ei>, the actual connection is

    Gamma^k_ij=eps_k/2*(eps_k c^k_ij-eps_i c^i_jk+eps_j c^j_ki).

The computation uses R(i,j)=[nabla_i,nabla_j]-nabla_[i,j] and
Ric(j,k)=sum_i (R(i,j)Ek)^i. The latter is a coordinate trace, with all metric
signs already present in the connection. For the positive receiver it gives

    Ric_operator=diag(-r^2/2,+r^2/2,-r^2/2), scalar=-r^2/2.

The independent Nomizu trace gives the same three diagonal entries. Direct
tensor computation also checks all off-diagonal entries. At r=1 and2 the
central-timelike control instead has Ric_operator
diag(+r^2/2,-r^2/2,+r^2/2). Importing that source sign pattern into the positive
receiver would be false. The positive service rejects a requested Lorentzian
signature rather than claiming a Markov heat operator for it.

## An actual Ricci flow, with a fixed lattice and explicit descent limits

In the fixed integral coframe (dt,du-t dv,dv), let the horizontal coefficients
be A=B and the central coefficient be C. Rescaling to an orthonormal frame
gives bracket coefficient sqrt(C)/A. Therefore -2Ric in this coframe yields

    A_dot=C/A, C_dot=-C^2/A^2.

For g_r at time0 the exact solution is

    q(s)=(1+3r^2 s)^(1/3), A(s)=q(s), C(s)=r^2/q(s), s>=0.

The program verifies both ODEs using q_dot=r^2/q^2. Since the fixed coframe is
deck-invariant, every metric in this family descends to the **same** compact
quotient. This is an unnormalized forward Ricci flow on that explicit carrier.
The volume ratio is q^(1/2). No spectral preservation or original source-law
identification follows from having this flow.

The universal-cover algebraic soliton identity is also explicit:

    Ric=(-3r^2/2)I+D, D=diag(r^2,2r^2,r^2).

D is a derivation because its central weight is the sum of the two horizontal
weights. Its continuous dilation is not an automorphism of the fixed integral
lattice. At integer dilation n>=2 the marked group map is
(a,b,c)->(na,nb,n^2c), with subgroup index n^4; n=2 reproduces the retained
index16 correspondence and n=3 gives81. These are finite-cover maps, not
diffeomorphisms furnishing compact self-similarity. This reconnects the old
marked correspondence to the curvature derivation while preserving its index
and metric-anisotropy guards.

## Bounds and next receiver tests

The callable checks exact rational 1/16<=r<=16 and exact input fields, with
4KB/30second resource bounds. The written positive-metric argument holds for
all real r>0. Positive r=1, changed r=2, timelike-signature, zero/negative,
boolean, float and out-of-range controls are retained separately.

Next construct a marked comparison of the actual bar fundamental cycle with
this manifold's oriented volume class, test the retained finite-cover
correspondence against the evolving heat operators, and investigate the
original Work2 map's commutator obstruction without substituting this carrier.
The nilpotent lattice is not a property-T reductive lattice. A positive curved
metric on this compact quotient does not produce a projective variety, H1
Hodge correspondence, descended CM cycle, or completion of a broad parent.
