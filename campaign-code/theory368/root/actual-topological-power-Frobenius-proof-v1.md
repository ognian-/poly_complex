# Actual power maps on the original punctured cubical skeleton

Receiver: the original three-skeleton X of the four-torus with three intervals
on each circle. Coefficients are Z. The 81 oriented ambient cubes are used to
name their boundaries B_v in X; they are not attached four-cells. The one
relation among these boundaries is sum_v B_v=0. Omit v=79 for the primitive
80-element basis. Retain the four coordinate three-tori separately.

For every positive integer m, multiplication t -> mt on each circle is cellular
on the fixed grid, so its restriction f_m is an actual continuous self-map of
X. On a cell with base vertex v and increasing active axes I, its cellular
image is the sum of the m^|I| cells with active axes I and vertices
w_j=mv_j+k_j modulo 3 for j in I, and w_j=mv_j modulo 3 otherwise, with
0<=k_j<m. Repeated image cells retain their integer multiplicities. In one
dimension the boundary telescopes to [m(v+1)]-[mv]. Taking tensor products
with the usual increasing-axis signs proves d f_m=f_m d in every degree.
The retained coordinate d-torus has image m^d times itself.

Define A_m(w,v)=#{0<=k<m:mv+k=w modulo 3}. If m=3q+1, then
A_m=qJ+I and det A_m=m. If m=3q+2, then A_m=qJ+A_2 with
A_2=[[1,1,0],[1,0,1],[0,1,1]], and det A_m=-m. These determinant identities
follow by splitting Q^3 into the constant vector and its sum-zero complement:
J is zero on the latter and A_2 has complement determinant -1. If m=3q,
A_m=qJ has rank one. Every A_m has constant column sum and row sum m.

The ambient cube matrix is M_m=A_m tensor A_m tensor A_m tensor A_m.
Consequently f_m(B_v)=sum_w M_m(w,v)B_w. In the root-79 quotient its exact
80 by 80 matrix is C_m(w,v)=M_m(w,v)-M_m(79,v) for w,v distinct from79.
This is a quotient by the primitive vector sum_v B_v; no rational projection
or division is involved. For 3 not dividing m, the tensor determinant is
(det A_m)^108=m^108, and the primitive invariant line has eigenvalue m^4.
Thus det C_m=m^104. For 3 dividing m every entry of M_m is q^4, so C_m=0.
The full H_3 determinant for 3 not dividing m is m^116, after including the
four coordinate factors m^3. For 3 dividing m the full H_3 image has rank four.

The independently frozen finite check constructs all actual columns for
m=1,...,9 and verifies 10,935 cellular squares, 57,600 primitive marked
periods, and all coordinate inclusions. In particular, for m=2 the period of
beta_1 on f_2(B_0) is 1, whereas the period of 8 beta_1 on B_0 is 0.
This is an actual receiver-local counterexample to scalar degree-three action.

The faithful graded integral Milnor embedding previously constructed uses the
field F_2(t_0,t_1,t_2,t_3), truncated above degree three. Arithmetic Frobenius
iterations on this field correspond only to m=2^s. On every Milnor degree-d
symbol, the s-th Frobenius acts by m^d, by multilinearity. Suppose any injective
degree-preserving Milnor embedding of H*(X;Z) into a characteristic-two field
receiver intertwined f_2 with Frobenius. Injectivity would force f_2*=8 id on
H^3(X;Z), contrary to the explicit beta_1/B_0 period above. Such an equivariant
embedding does not exist. This argument is independent of the particular
irreducible-polynomial marking used by the previous embedding.

For integers m that are not powers of two, the scalar m^d comparison here is
only a formal grading endomorphism of the truncated ring. It is not arithmetic
Frobenius on the stated field. The finite-receipt legacy labels are qualified
in actual-power-authority-qualification-v1.json; the topological matrices and
their integer checks remain valid for every listed m.

There is also a precise cover guard. For m>1 the restriction f_m:X->X is not
the degree-m^4 covering of punctured skeleta. The actual preimage of X under
the torus cover is the three-skeleton X_(3m) of the grid with 3m intervals per
axis. It has H_3 rank 3+81m^4. The genuine cover is X_(3m)->X; the original
f_m factors through the inclusion X into that refined skeleton. The ambient
torus cover and the self-map of the original X must not be identified. An
integral transfer on the genuine cover requires its own literal refined
receiver and deck action; no inverse degree or transfer is inferred here.

Authority: written all-positive-integer argument plus the separate bounded
exact computation. No native port, field/topology realization adapter, MHS
comparison, Hodge-cycle construction, or broader-parent closure is asserted.
