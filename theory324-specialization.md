# Finite-flat star collisions and uniformly conditioned metric transport

Authority: written all-rank algebraic and finite-dimensional spectral proofs;
the companion performs exact rational checks, not a proof by sampling.
The geometric receiver below is new and explicit. It is not asserted to be
the entire elliptic degeneration of Theory323.

## 1. An actual finite-flat family in every rank

Fix d>=1 and nonzero real constants c_i. Over R=Q[c_i,c_i^{-1},t] (or after
fixing rational c_i), put

    B=R[x_1,...,x_d]/(x_i x_j (i!=j), x_i^2-t c_i x_i).

All monomials reduce to the free candidates 1,x_1,...,x_d. They are linearly
independent: define multiplication on their free R-span by the displayed
rules. The multiplication is associative (check triples; mixed products are
zero and pure powers agree) and realizes the quotient. Thus Spec B -> Spec R
is finite flat of degree d+1, an actual union of d+1 sections away from t=0.
The sections are the origin and t c_i e_i in affine d-space. At zero, the
maximal ideal squares to zero and the Hilbert profile is (1,d).

For d>1 this is not a monogenic length-(d+1) collision. The regular
representation is faithful even at zero, since a multiplier is recovered by
applying it to 1. Equal length alone does not identify local algebras.

Let C be multiplication by x_1+...+x_d in the coefficient basis. Its first
row is zero; its remaining block is [1_vec | t diag(c_i)]. Consequently

    C C*=0 ⊕ H_t,       H_t=1_vec 1_vec*+t^2 diag(c_i^2).

For t!=0, rank C=d and its kernel has dimension 1. At t=0, rank C=1 and
its kernel has dimension d. C_0^2=0, with Jordan type (2,1^(d-1)).
This is both algebraic specialization and a genuine spectral collision.

## 2. Spectral determinant and trace ranks

Use the Euclidean coefficient metric, N=M_(d+1)(C), and specified trace
tau=alpha Tr, alpha>0. On the standard right N-module, left multiplication
by C defines a two-term complex. Its reduced homology in each degree has
trace dimension alpha for t!=0 and alpha d at zero. These are module trace
dimensions, not the ordinary dimension of the matrix Hilbert space.

Set a=min c_i^2, b=max c_i^2, sigma=sum c_i^{-2}, P=product c_i^2.
The d positive eigenvalues of C*C, in increasing order, satisfy

    a t^2 <= lambda_j <= b t^2       (j<d),
    d+a t^2 <= lambda_d <= d+b t^2.

Lower bounds follow from H_t>=a t^2 I+11*. For the first d-1 upper bounds
use the (d-1)-dimensional subspace perpendicular to 1; for the top one use
H_t<=b t^2 I+11*. These are all-parameter min-max bounds, not root finding.
The matrix determinant lemma gives, initially t!=0 and hence polynomially,

    det H_t = t^(2d-2) P (t^2+sigma).

At zero this expression is zero for d>1, but the **reduced** determinant of
C_0*C_0 is d (one nonzero eigenvalue). For d=1 both formulas agree.
The full determinant of C*C is always zero. For |C| the reduced logarithmic
determinant is half the one for C*C. Do not mix these conventions.

The evaluation map V_t sends coefficient vectors to their values at the
d+1 generic sections: row0=(1,0,...,0), rowi=(1,t c_i e_i).
It intertwines C with diag(0,t c_1,...,t c_d). For t!=0 the pullback
evaluation metric G=V*V/(d+1) is positive and

    det G=t^(2d) P/(d+1)^(d+1).

It degenerates at zero. In this metric C is selfadjoint with squared singular
values 0,t^2 c_1^2,...,t^2 c_d^2, whereas the coefficient metric retains
the nonzero limit eigenvalue d. An algebra isomorphism is not an isometry.

## 3. Diffuse module realization and determinant collapse

Over (0,epsilon), use L∞((0,epsilon),M_(d+1)(C)) with normalized parameter
measure and alpha Tr. C(t) is a bounded decomposable operator. The trace
spectral measures converge weakly as epsilon->0 to

    alpha d delta_0 + alpha delta_d.

For every epsilon>0 the kernel mass is alpha. For d>1 the range on the
kernel complement is not closed, since the lower positive spectral edge
tends to zero on positive-measure intervals. The limit kernel mass is alpha d.
The integrated reduced log determinant for the Laplacian is exactly

    alpha [ (2d-2)(log epsilon-1)+log P+log(epsilon^2+sigma)
            -2+2 sqrt(sigma)/epsilon atan(epsilon/sqrt(sigma)) ].

This follows by integrating log det H_t. It tends to -infinity for d>1,
although the special-fibre reduced logarithmic determinant is alpha log d.
For d=1 it tends to zero, correctly: no positive mode is collapsing then.
Each fixed epsilon is determinant-class, since log t is integrable.
Uniform logarithmic-tail control fails for d>1; weak convergence does not
permit exchanging this logarithmic limit. This is an all-rank extension of
the earlier length-three witness, with an actual geometric finite-flat base.

Heat traces retain the kernel. Pointwise they lie between

    alpha[1+(d-1) exp(-h b t^2)+exp(-h(d+b t^2))]
and
    alpha[1+(d-1) exp(-h a t^2)+exp(-h(d+a t^2))], h>0.

Integrating gives diffuse bounds; their limit is alpha[d+exp(-hd)].
No exact Fox-H identification is inferred merely from these heat bounds.

## 4. What a metric-preserving adapter must supply

For a linear differential A:V_0->V_1, let positive metrics satisfy
m_i I<=G_i<=M_i I. The Euclidean representative of the new differential is
B=G_1^(1/2) A G_0^(-1/2). Ordered squared singular values, zeros included,
obey

    (m_1/M_0) s_j(A)^2 <= s_j(B)^2 <= (M_1/m_0) s_j(A)^2.

Proof: the variational characterization of singular values and the norm
bounds on G_1^(1/2), G_0^(-1/2), and their inverses. These inequalities
include rank preservation but do not assert equal spectral measures.
For rank r and the same alpha Tr,

    alpha r log(m_1/M_0)
      <= logdet'_tau(B*B)-logdet'_tau(A*A)
      <= alpha r log(M_1/m_0).

For parameter families with uniform positive constants, a uniform spectral
gap transfers. Uniform integrability of the absolute logarithmic tails on
the positive spectrum near zero
also transfers, for fixed dimension and fixed parameter measure: comparison
only rescales eigenvalues by bounded constants. To deduce convergence of
reduced log moments one STILL needs weak convergence and zero-atom
convergence on the selected receiver, and a uniform upper spectral bound
(as in Theory323) or separate logarithmic-tail control at infinity. The
bounded star receiver has this upper bound. Without it, Laplacians equal
exp(n) on a set of measure 1/n and 1 elsewhere converge weakly in spectral
distribution to delta_1, with no zero or near-zero tail, but their log
moments stay 1 instead of tending to 0. Bounded condition
numbers alone do not assert equal limits or an unprovided limit operator.

This theorem applies fibrewise to the finite matrix diffuse modules above.
It is not presented as a theorem for arbitrary unbounded affiliated operators.
Changing alpha or the measure is separate data. The evaluation metric fails
the uniform lower bound, explaining exactly why its spectral limit differs.

## Hostile controls and continuation

- d=1 prevents a false claim that every collision jumps kernel dimension.
- Erasing multiplicity makes (1,d) falsely monogenic and destroys trace ranks.
- Similarity by V_t preserves eigenvalues of C, not singular values in the
  old metric; at t=0 V_t is not an invertible transport at all.
- Weak convergence alone, unchanged flat length, or a sampled positive gap
  cannot license the determinant limit.

Next native input: a geometric correspondence whose induced Hilbert module
map comes with uniform metric/trace control, or an explicitly retained
logarithmic-tail residual. This is a constructive adapter question, not a
new global Hodge or discrete-Lie theorem.
