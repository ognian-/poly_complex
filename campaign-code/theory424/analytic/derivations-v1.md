# Theory424 analytic constructions and boundaries

This advisory packet starts from the closed Theory423 successor. The prospective question and ten atlas/corpus queries were frozen before choosing these constructors. Existing smooth-family existence, Gamma–Haar thresholds, exact PF head, and prior quotient maps are inputs. Root alone admits results. No statement here supplies a Lean proof, an automatic promotion or a native grammar constructor.

## Actual octic periods through a singular endpoint

The actual family is C_s: z^8=x^8+1+s x^4. Put s=2 sqrt(1+rho^8), rho>0. Near a fixed eta with eta^4=-1 use x^4=rho^4 H-s/2, z=rho Z. Direct substitution gives H^2=Z^8+1. The generic holomorphic differential

    Omega_rho = rho^2 x^3 dx/z^6

pulls back exactly to Z dZ/H: differentiating x^4 gives x^3 dx=rho^4 Z^7 dZ/H. Holomorphicity is global, not inferred from this chart. On the smooth degree-eight plane curve, the residue differential dx/z^7 has holomorphic numerators of degree at most five. The numerator x^3 z has degree four. Equivalently it is the homogeneous degree-five adjunction numerator x^3 z y. Smoothness holds for s^2!=4, as here.

Let eta0=e^(pi i/8), eta1=e^(3pi i/8). Travel from eta0 to 0 to eta1 on H=+sqrt(1+Z^8), and return on the negative sheet. The branch endpoints are simple, so this is a closed smooth homology cycle. On every radial segment Z=eta_j u, 0<=u<=1, H is real in[-1,1]. Choose x=eta (s/2-rho^4 H)^(1/4), using the positive real fourth root. Since sqrt(1+rho^8)>rho^4, the parenthesis is strictly positive on the entire closed cycle. Thus x returns to its original branch as well; closure is not merely closure on the hyperelliptic quotient. The same choice continues for every positive rho, though only rho=1/8,1/4,1/2 are numerical controls and the local geometric interpretation is near zero.

More generally Omega_(rho,k)=rho^(3-k) x^3 dx/z^(7-k) pulls back to Z^k dZ/H for k=0,1,2. Its homogeneous adjunction numerator is x^3 z^k y^(2-k), always degree five, so all three are actual smooth-octic holomorphic differentials. Under the elliptic quotient involution Z maps to-Z, k=1 is invariant whereas k=0,2 are anti-invariant Prym forms. These two extra rows therefore retain nonelliptic tail directions. No global Prym marking is inferred.

For k=0,1,2 the tail periods are

    integral Z^k dZ/H = 2(eta1^(k+1)-eta0^(k+1)) I_k,
    I_k = B((k+1)/8,1/2)/8.

Euler's beta integral (DLMF5.12.1) proves the Gamma expression. The k=1 value is approximately -1.8540746773013719184. Thus the scaled generic differential has a finite, nonzero tail limit; the unscaled x^3dx/z^6 period is exactly rho^-2 times this number. The singular fiber is not substituted into a smooth-cycle formula. For the actual Theory423 elliptic tail map, direct differentiation gives dX/Y=-(sqrt2/eta) Z dZ/H. This is an actual geometric period/Gamma adapter with its branch scalar retained.

The endpoint substitution u=1-(1-v)^2 converts u^k du/sqrt(1-u^8) to

    f_k(v) dv = 2 u(v)^k / sqrt(sum_(j=0)^7 u(v)^j) dv.

It removes the endpoint square root rather than integrating across an uncertified branch. All denominators are positive on[0,1], including both endpoints. Sixteen certified cell integrals produce actual Haar means and details. At identical integration cost, retaining E4 instead of discarding its eight finest details gives

    ||f-E3 f||_2^2 - ||f-E4 f||_2^2
      = (1/8) sum_(j=0)^7 |(a_(2j)-a_(2j+1))/2|^2.

For k=1 this is approximately0.001900224541381233, certified strictly positive. The total integral depends only on the constant coefficient, so this is an integrand approximation improvement, not a claimed quadrature speedup. No transport commutator is asserted: the scaled chart gives the same analytic function for every rho. Original24 integral/Pham markings, the global period matrix, K3 maps, and a geometric Gamma–Haar generator remain separate.

## Normal entropy continuity before the smoothing threshold

Let sigma be the actual faithful PF head state tensor tracial UHF tail tensor a fixed finite ancillary marginal on its support. The actual QMS is predual strongly continuous, CP and sigma preserving. For every normal rho with finite D(rho||sigma), lower semicontinuity and data processing squeeze D(T_t rho||sigma) to D(rho||sigma) as t tends to zero. This requires neither initial bounded domination nor the t>1/2 ultracontractive estimate. For a nonfaithful input, no faithful-source hypothesis is silently imported: on this finite von Neumann receiver log sigma is bounded, and tau(rho log rho)=sup_K{tau(rho K)-tau(exp(K-1))}, with K ranging over bounded self-adjoint operators. The finite-dimensional variational identity extends by spectral truncation of rho; its supremum of L1-continuous affine functions is lower semicontinuous. Subtracting the continuous term tau(rho log sigma) gives the needed normal-input statement directly. This does not claim the same elementary proof for an arbitrary infinite ancillary reference with unbounded log density.

Let E_n retain the head, ancilla and first n qubits. It commutes with the actual head generator, Gamma–Haar expectations and every D tensor X_k conjugation: tail partial trace is invariant under X_k conjugation, and D acts only on the retained head. Hence it commutes with their semigroup. The conditional entropy chain rule and data processing give, uniformly for all t>=0,

    0 <= D(T_t rho||sigma)-D(T_t E_n rho||sigma)
       = D(T_t rho||T_t E_n rho)
       <= D(rho||E_n rho)
       = D(rho||sigma)-D(E_n rho||sigma).

Here the sigma-preserving expectation is a tail partial trace; the chain rule follows by taking the expectation of log(E_n rho)-log sigma, which is in its range. E_n rho tends to rho in L1; lower semicontinuity and monotonicity imply convergence of the entropies. Every retained finite-algebra trajectory has continuous entropy, so the uniform bound also gives continuity at all positive times, including before1/2. Uniform convergence of absolutely continuous functions does not prove absolute continuity. Early-time de Bruijn/AC and sharp complete MLSI remain open.

A genuine unbounded normal input is rho=pi tensor product_n(1+epsilon_n Z_n), epsilon_n=1/(n+2). Its density martingale has bounded L2 norm squared product(1+epsilon_n^2), hence a normal L2 limit. Its conditional essential supremum is exactly(N+3)/3, so it is not bounded relative to sigma. Its entropy is the convergent sum of binary entropies h(epsilon_n). The implemented bound on the tail is 1/[2(1-(N+3)^-2)(N+2)]. Thus the normal-state theorem has a concrete original-receiver input outside the old bounded class.

## Actual head dilation and the variance boundary

For each actual positive port Q(A)_a=sum_j q_aj A_jj, let the environment basis be indexed by pairs(a,j) with q_aj>0, and define

    V e_a = sum_j sqrt(q_aj) e_j tensor e_(a,j).

Then V*V=1 and V*(A tensor1)V=diag_a Q(A)_a. The full M81 action A tensor1 now satisfies all matrix-unit identities before compression. The Choi matrix is diagonal with positive entries q_aj, so its rank is the number of these pairs; the minimal Stinespring dimensions are9639 for rank3 (119 Choi entries), and7533 for rank5 (93 entries). Thus the smaller observable port need not yield the smaller dilation.

The actual reduced PF state z satisfies zQ=pi. The partial trace of V diag(z)V* over the environment is diag(pi). The exact D^2 energy expectation agrees before and after compression. V tensor1 retains all tail observables. These statements do not identify the graph cable energy with D^2: original cable trace, domains, dd* and physical clock still require their actual intertwiner. Compressing away the environment retains a nonzero Kadison projection defect, so no full M81 quotient is inferred.

## Unital AF boundary extension

Read the boundary approximate-equivariance construction in2610.01460 and implement the standard prefix witnesses explicitly. Let B=C(partial F2) tensor A_original, with F2 acting on the boundary and trivially on A_original. Boundary cylinders of depth n give4*3^(n-1) copies of every original finite AF stage; therefore B is unital AF and retains all nine phase factors fiberwise. The inclusion a maps to1 tensor a is unital and equivariant for the trivial original action.

For a boundary ray xi, let m_N(xi) be the uniform probability on its first N prefix vertices, including the identity. Prefix rays from the identity and g differ only along the path connecting those initial vertices. Thus ||m_N(g xi)-g m_N(xi)||_1<=2|g|/N, uniformly in xi. These continuous finite-support kernels prove amenability of this changed action and implement756 changed exact tests.

A boundary probability nu supplies a unital CP return E_nu fixing A_original, and composing an original state preserves it on constant sections. It cannot be equivariant. Indeed invariance would imply mu(C_a)+mu(C_a^-1)=1 and the analogous equation for b, whereas the four cylinders partition the boundary and have total mass1. The two equations give total2. Any invariant state on B restricts to such an impossible probability. Thus the new unit-preserving inclusion improves the old nonunital corner comparison, while the equivariant normalized-state return remains obstructed. This is not the desired self-action on the original simple AF algebra or the paper's free-H minimal carrier.

## Gamma selection operator and retained histories

For positive integer selection shape m, the incomplete-Gamma recurrence gives P(m,z)=1-e^-z sum_(j=0)^(m-1) z^j/j!. Positive expectation and Laplace differentiation therefore give

    N_m(s)=L(s)-sum_(j=0)^(m-1) (-1)^j L^(j)(s+1)/j!,
    selected transform=N_m(s)/N_m(0).

The implementation uses exact formal large-s coefficients, not numerical cancellation of this expression. For alpha=1,3/2,2 and m=2,3 the leading exponent forces alpha'=alpha+m, while the unchanged small-s square-root cusp forces r'=2k'. The prior strict monotonicity of the Gamma second-moment ratio fixes at most one k'. Certified third-ratio gaps exclude that candidate for all six actual new selected laws. This is a changed shape comparison against the whole positive four-parameter unselected family; it is not a theorem about every noninteger selection or arbitrary Fox-H representation.

The existing Gamma–GEM service is additionally bound to a retained two-attempt history at alpha5/2, shape2, with24 then32 bits and110 then124 GEM terms. Every old cylinder prefix is checked as an exact prefix of the next; a changed old bit is rejected. Both actual cylinders certify ACCEPT. The prior triangular recorder schedule is an input. The same iid probability space is retained across attempts; independence between attempts is neither assumed nor needed for the scheduled unconditional union bound. This still supplies no physical iid clock, initialized recorder ports or native AST lowering.

## Witt root depth and a concrete divided-power boundary

In A=F3[t,e]/e^10, if g=h^(3^v) for v=1,2 then

    1+e^9g=(1+e^(9/3^v)h)^(3^v),
    theta_n(g)=3^v dlog[1+e^(9/3^v)h]_n.

This follows from Teichmueller multiplicativity and the logarithmic derivative. W_n Omega is a W_n(A)-module and is3^n-torsion, hence the class vanishes for n<=v. In particular all g inF3[t^9] vanish at Witt length2. This is stronger than a zero length-one detector; no vanishing of theta_2(t^3) is asserted.

There is an exact classical PD obstruction. If(e^3) had divided powers in A, Stacks07GK Lemma23.2.2 would give e^9=(e^3)^3=3! gamma_3(e^3)=0, contrary to the actual quotient. Every characteristic-three PD target carrying the image of(e^3) in its PD ideal consequently kills e^9 and all these logarithmic classes. Conversely the target B=F3[t,d]/d^27 has image ideal(d^9) with I^3=0. The formulas gamma_1(x)=x, gamma_2(x)=x^2/2, gamma_n(x)=0 for n>=3 satisfy all PD axioms; the potentially mixed higher terms lie in I^3. The executable checks136 symbolic instances and the proof covers all lengths. This is a classical PD gate, not an identification with derived/prismatic Nygaard or a solid limit.

## Physical lower coefficients and actual NPT population changes

For the Gaussian leading branch D=a(t) exp(c(t)r^2/2), A=0, specialize c=0 on an open time interval with a nonzero. The complete q3 solution is

    B=b0(t)+b2(t)r^2+b3(t)r^3-6a(t)r^2 log r.

Substitution in q1 has coefficient144a(t)^2 in(log r)^2. The remaining coefficient functions are finite linear combinations of powers of r times log r; these exponential-polynomial functions are independent on any open positive interval. Hence q1 cannot vanish and this whole c=0 cubic-leading branch is excluded, regardless of C or the time functions. This does not exclude c(t) crossing zero at an isolated time or nonzero c.

For the genuinely nonpower stationary branch D=exp(r^2/2), a separate exact construction gives B and C four-jets at r=1 satisfying every q0,...,q5 coefficient of the original forced viscous curl equation. B0=B1=0, B2=(-240 sqrt(e)-98)/31, B3=(-312 sqrt(e)-146)/31, B4=(50-576 sqrt(e))/31, and C0=C1=0,C2=1/2,C3=C4=1. The zero-B-jet shortcut fails. These compatible jets demonstrate that the nonpower branch is not dismissed by the c=0 obstruction. They are not a solution on an interval; q1 compatibility along the q3 ODE, q0 along q2, the original twelve endpoints and clock remain.

For the actual54-state NPT receiver, all53 independent trace-preserving diagonal directions were probed with four signed rational displacements. For each input the fixed-algebra entropy was recomputed and subtracted; using the old full-reference denominator would be wrong.209 controls retained positivity and an exact negative partial-transpose minor. A step1/10000 from coordinate(1,23,0) to(1,2,0) decreases the true conditional quotient from2.6297131279 to2.6289505505. This is a certified better actual state, not a global optimum. The source convention remains EP>=2 alpha D_E, so the quotient is twice the corresponding upper bound on alpha.
