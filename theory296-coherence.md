# Theory296 — arbitrary-dimensional ordered comparison and an adic completion

Baseline `d4e7d57b680e3e63533b83b3830dd0bb9b1f069a`. Receiver: finite
ordered simplicial cochains over Q, with shift |sa|=|a|-1. This packet is
advisory until main-agent adjudication; automatic promotions = 0.

## 1. Result and exact boundaries

The Theory295 strictly unital Whitney-to-Alexander–Whitney comparison extends
to **every finite simplex dimension and every finite arity**, naturally under
increasing face inclusions. The interval and triangle operations and all their
comparison components are preserved literally. Compatible local maps glue on
finite ordered complexes, including mixed-dimensional facets. The direct-sum
bar maps are two-sided inverse differential coalgebra maps and preserve all
vertex augmentations.

After adjoining a central degree-zero formal variable h, the original maps
extend to a genuine complete Q[[h]]-linear differential coalgebra isomorphism
on the **coefficient-adic restricted product** described in section 5. No
Taylor component, operation, strict unit or tensor-length grading is rescaled.
This is not the obstructed unrestricted word product; no analytic estimate,
continuous h=1 specialization, geometric partial-cochain realization,
permutation naturality, shuffle preservation, or benchmark discharge follows.

## 2. All-polynomial contraction in arbitrary dimension

Let A_d be polynomial differential forms on the affine d-simplex over Q.
Use barycentric coordinates lambda_i, normalized Whitney forms

    omega_[i0,...,ik] = k! sum_r (-1)^r lambda_ir
                             d lambda_i0 ... omit d lambda_ir ... d lambda_ik,

W:C*(Delta^d;Q)->A_d, and oriented face integration I. Stokes gives dI=Id;
the displayed barycentric formula gives dW=Wd; integration gives IW=1.
These maps commute with increasing-face pullback. All integrals are rational
polynomial integrals, not limits or bounded-degree approximations.

Let h_i integrate the dt coefficient along the **vertex-to-point** path
v_i+t(x-v_i). The fundamental theorem gives dh_i+h_i d=1-epsilon_i.
For I=(i0<...<ik) put h_I=h_ik ... h_i0. Then the graded commutator satisfies

    [d,h_I] = sum_(r=0..k) (-1)^(k-r) h_(I without ir) - I_I.       (1)

Here I_I means integration over the oriented face I followed by inclusion as
a constant form; it is zero outside degree k. To derive (1), expand the
commutator using dh_i+h_i d=1-epsilon_i. Every evaluation term except the
leftmost vanishes because another h acts on a constant. The remaining
epsilon_ik h_i(k-1)...h_i0 is the integral over the ordered simplex: successive
cone coordinates parameterize its interior with positive orientation and
the usual simplex Jacobian. This proves the identity in all polynomial
degrees, including the zero-dimensional face case.

Set

    H0 = sum_(k=0..d-1) (-1)^k sum_(|I|=k+1) omega_I h_I.          (2)

The identity d omega_J=sum_v omega_[v,J], with alternating reordering of
vertices, telescopes (1) in dH0+H0d. Specifically, a term h_J of length k+1
has derivative coefficient (-1)^k(-1)^r omega_I when v is inserted at place r;
the adjacent commutator term has coefficient (-1)^(k+1-r) omega_I. They cancel.
The empty h term is sum_i lambda_i=1. The remaining evaluation terms are
-sum_I omega_I I_I=-WI. One may include k=d in (2): its h_I is identically
zero by degree, and (1) accounts for the top-face integration term. Hence

    dH0+H0d=1-WI=:q.                                         (3)

Face naturality follows term by term: a Whitney form with a vertex outside
the face restricts to zero; all remaining radial paths stay in the face.

For a fully normalized contraction, without borrowing a square-zero claim
from a printed convention, define

    J=q H0 q,                    H=J d J.                    (4)

The relations q^2=q, dq=qd, qJ=Jq=J and dJ+Jd=q give

    dH+Hd=q,    IH=0,    HW=0,    H(1)=0,    H^2=0.

Indeed dJd=qd implies dJdJ+JdJd=dJ+Jd=q. Also dJ^2=J^2d,
so H^2=J d J^2 d J=0. The annihilation identities follow from Iq=qW=0.
Every operation in (4) is face-natural. In dimensions one and two the
Theory295 all-polynomial proof already establishes IH0=H0W=H0^2=0;
therefore J=H0 and JdJ=H0. The implementation reuses exactly that H0 there,
and evaluates (4) in new dimensions. This preserves the inherited transfer,
not merely an isomorphic replacement gauge.

## 3. Transfer and boundary-compatible obstruction contraction

With D=-d on shifted forms, (3)–(4) give DH+HD=WI-1. Use
T(A,B)=(-1)^|A| A wedge B and the finite planar-tree recursion

    L1=W;  Vn=sum_(i=1..n-1) T(Li,L_(n-i));
    Ln=H Vn;                    b_n^W=I Vn.

The rooted-tree and strict-unit transfer results are Theorems 6 and 10 of
[Cheng–Getzler, math/0610912v2](https://arxiv.org/html/math/0610912v2).
Their contraction sign is matched by D=-d; IH=H^2=H(1)=0 supplies the unit
hypotheses. These are source theorem inputs, not a claim to independently
reprove the general transfer theorem. The local polynomial contraction above
is independently reconstructed. AW has b1=-d, the signed ordered cup b2,
and zero higher operations; its square-zero identity is associativity and
Leibniz on ordered front/back faces.

Set f1=id. At a point every higher f_n is zero. In dimensions one and two use
all the frozen Theory295 components. To construct f_n in dimension d>=3,
induct first on arity, and at each arity on dimension. This is a well-founded
lexicographic recursion: smaller arities may use the same dimension; boundary
components use the same arity only in strictly smaller dimension.

Put delta U=b1 U-(-1)^|U| U D_tensor. As in Theory295, the known arity-n
morphism right side is

    R_n = sum_(k>=2,j) signed f_(n-k+1)(...,b_k^W,...)
                       - sum_(i=1..n-1) b2^AW(f_i,f_(n-i)).    (5)

Prescribe a multilinear cochain t_n by assigning its value on each proper
oriented face sigma to the top coefficient of f_n on that face, applied to
the restricted inputs. Set its top d-cell coefficient to zero. The lower
dimensional naturality induction makes all restrictions agree; this explicit
coefficient prescription does not assume a surjection from arbitrary smooth
boundary data. It applies to simplicial cochains.

Then O_n=R_n-delta t_n is delta-closed, normalized in every input, and valued
in the top relative line J_d=C^d(Delta^d,partial Delta^d). Closedness is the
arity-n component of B_A E+E B_W=0 for E=B_A F-F B_W and B_A^2=B_W^2=0.
Boundary vanishing is the already solved smaller-dimensional equation.
Normalization follows from strict units: adjacent binary insertions cancel,
and the surviving end terms cancel the target binary terms; t_n is normalized
by the boundary induction. The degree-zero output of every higher component
vanishes because its restrictions to all vertices do.

Let epsilon be evaluation at vertex 0, q_C=1-1 epsilon, and let s be the
dual cone operator

    (s a)[j0,...,j(p-1)] = a[0,j0,...,j(p-1)] if 0 is absent,
                          0 otherwise.

An alternating-face calculation gives ds+sd=q_C, s^2=0 and epsilon s=s1=0
in every finite dimension. On (s ker epsilon)^tensor n, K=-s on the first
factor satisfies D_tensor K+K D_tensor=1; the other-factor terms cancel
with their Koszul signs. Normalization lets O_n factor through this tensor
complex. Since |O_n|=1 and delta O_n=0,

    delta(O_n K)=-O_n,        f_n=t_n-O_n K.                 (6)

The correction still has only top-cell output, so it leaves every prescribed
face unchanged and solves (5). In desuspended code that top coefficient is
O_n(s q_C a1,q_C a2,...,q_C an). This completes both inductions with actual
finite formulas in every arity and dimension. No new linear system is solved.

## 4. Inverse and arbitrary finite ordered complexes

On each finite tensor word define F by consecutive ordered partitions. Its
linear term is identity and every other term lowers length. Thus F-1 is
locally nilpotent on finite words, and its finite geometric inverse G has
Taylor components

    g1=id;
    g_n=-f_n-sum_(2<=k<n, n1+...+nk=n) f_k(g_n1,...,g_nk).

Ordered partitions prove deconcatenation compatibility. Equation (6) proves
B_A F=F B_W; multiplying by G gives the inverse differential identity. Include
the empty word, counit and coaugmentation. Every vertex augmentation is
preserved, so reduced augmented bar objects are also allowed. The interval
reversal hostile still prevents arbitrary-permutation naturality.

For any finite labelled ordered complex, restrict inputs to maximal facets
(which need not all have the same dimension), apply these local operations,
and glue the coefficient values. Agreement on every common simplex follows
from increasing-face naturality; joint injectivity of facet restrictions
proves every global identity. The implementation's `glue_outputs` checks the
actual shared coefficients and rejects mismatches. No choice of global cone
vertex is needed: the cone enters only the simplex-local correction.

## 5. The original comparison extends to a coefficient-adic completion

Let V=sC and M=T^c(V)=direct_sum_(n>=0) V^tensor n over Q. Adjoin a central
degree-zero variable h. Define

    M_hat_h = lim_N (M tensor_Q Q[h]/h^N) = M[[h]].          (7)

Its elements have the form sum_(j>=0) h^j m_j with each m_j a **finite** sum
of finite words. Equivalently, inside product_(n>=0) V^tensor n[[h]], the
coefficient tuple x_n(h) is allowed exactly when for every N, all but finitely
many x_n are divisible by h^N. There is no single bound on their word lengths.
The topology is the uniform coefficient filtration h^N M[[h]], not the
decreasing word-length filtration.

Each Q-linear map L:M->M extends uniquely continuously by

    L_hat(sum_j h^j m_j)=sum_j h^j L(m_j).                  (8)

Every coefficient is finite because m_j is finite and each original map is
defined on all finite words. Hence (8) applies to F,G,B_A,B_W and preserves
their identities coefficientwise. It also applies to the coproduct with target

    (M tensor_Q M)[[h]]
       = M_hat_h completed_tensor_(Q[[h]]) M_hat_h.

This equality follows by reduction modulo h^N and inverse limit; at each
quotient the tensor product is over Q[h]/h^N. Consequently F_hat,G_hat are
two-sided inverse **complete differential coalgebra** maps, with the same
unit, coaugmentation, counit, augmentations and Taylor operations. The h-adic
filtration is separated and complete by construction. No operator-norm or
arity-growth bound is required. Truncation modulo h^N commutes with all maps.

The interval provides an explicit genuinely infinite test. Let u be its
degree-one edge cochain and x=sum_(n>=0) h^n u^tensor n. This lies in (7).
Using the preserved Theory295 coefficients,

    pi_1 F_hat(x)=(exp(h)-1)u,
    pi_1 G_hat(x)=log(1+h)u.

These are formal h-adic identities. More generally the same expressions
converge for a in h Q[[h]] in place of h. The constant-coefficient family
sum_(n>=0) u^tensor n is **not** in (7); allowing it restores the undefined
fixed-coordinate infinite sums of the old obstruction. The sequence
u^tensor n does not tend to zero h-adically. Nor is h=1 a continuous
specialization: h^N u tends to zero, while its putative image u does not.

This result enlarges coefficients from Q to Q[[h]] and restricts allowed
infinite word families. It does not claim that the unrestricted product over
Q is repaired. The auxiliary parameter h is not an augmentation ideal I,
an arithmetic uniformizer p, or a geometric degeneration coordinate. A
cross-lane substitution requires an explicit continuous coefficient map.

## 6. Validation, authority and residuals

The companion JSON records executable exact checks and source pins. New
checks include complete tetrahedron binary and ternary bases and the complete
4-simplex binary basis, both comparison/inverse directions, face restrictions,
normalized polynomial contraction, strict units, a fourth-arity stress panel,
mixed-dimensional gluing, finite-word coalgebra identities and adic jets.
These finite checks corroborate the general written construction; they do
not supply its quantifiers. The literal service has independently declared
dimension cap <=4 and arity cap <=6 and rejects non-rational coefficients.

Remaining debt: analytic normed completions without an auxiliary parameter;
continuous specialization; geometric partial-cochain/transversality domains;
enriched colax realization; coefficient categories not constructed here;
arbitrary vertex permutations; universal benchmark outputs. Source review is
bounded and recorded separately in `theory296-corpus.md/.json`. No atlas or
grammar mutation, theorem promotion, or kernel-checked formal proof is made
by this subagent packet.
