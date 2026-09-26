# Theory282 — a nonamenable matrix spectral receiver

Working proof for independent review and main admission. The ingredients are
classical; this is a new composed receiver in this atlas, not a claim to have
discovered the free-tree spectral measure. `automatic_promotions=0`.

## 1. An actual free-group chain, not its abelianization

Let F2=<x,y> and S=x+x^-1+y+y^-1 acting by the regular representation.
The Cayley graph is the four-regular tree. Put L=4-S and, for real c>0,

    B_c=[[L,c],[0,L]],   Delta_c=B_c*B_c=[[L^2,cL],[cL,L^2+c^2]].

This is an actual bounded two-term matrix group-ring chain. Use normalized
trace tr2 tensor tau, so the source has trace dimension1 (unnormalized
module dimension2). This normalization must remain attached to determinants.

Here is a direct resolvent derivation. The rooted forward-tree resolvent h
satisfies h=1/(z-3h), with h~1/z at infinity; the root resolvent is
G=1/(z-4h)=h/(1-h^2). These identities follow by Schur complementation on
the four independent forward branches, initially at large z. Analytic
continuation and Stieltjes inversion give the probability density

    f(x)=2 sqrt(12-x^2)/(pi(16-x^2)),  |x|<a=2sqrt(3).

There are no outside poles or endpoint atoms (also visible from G).
Thus L has spectrum [g,4+a], g=4-a>0. This reconstructs the standard
Kesten–McKay law; compare the primary paper
[Bauerschmidt–Huang–Yau](https://arxiv.org/html/1609.09052).
For each u=4-x the two matrix eigenvalues are

    lambda_±(u)=u^2+c^2/2 ± (c/2)sqrt(4u^2+c^2).

They are positive and increasing in u>0. The trace law is half the
pushforward of f by each branch. In particular Delta_c is invertible and
has zero chain homology. This does not identify its homology with group
homology. It is a genuinely nonamenable receiver, although this particular
matrix symbol is functional calculus in the single self-adjoint L.

## 2. Same determinant and homology, different spectral shape

The product lambda_+ lambda_-=u^4 gives

    log det_tau(Delta_c)=2 tau(log L), independent of c.

For z>a integrate the resolvent using z=h^-1+3h:

    tau log(z-S)=-log h-log(1-h^2).

The integration constant is zero at infinity. At z=4, h=1/3, hence

    det_tau(Delta_c)=(27/8)^2=729/64.

No singular-log approximation is required: the actual infinite spectrum is
bounded away from zero. Yet tau(Delta_c)=20+c^2/2, and its lower spectral
edge lambda_-(g) varies strictly with c. Retaining only dimension and
determinant therefore loses both moment and decay-rate information.

There is also loss invisible to the ENTIRE scalar spectral measure. In the
fixed two-slot module let Delta'_c=P Delta_c P for the slot swap P. It has
exactly the same scalar law, but the addressed corner traces differ:

    tau((Delta_c)11)=20,   tau((Delta'_c)11)=20+c^2.

This is an addressed-interface distinction, not an assertion that unlabelled
unitarily equivalent operators are inequivalent. A fold forgetting the slot
projections must retain operator-valued corner data to reconstruct them.

## 3. Heat asymptotics and the Mellin consequence of a gap

As x increases to a, f(x)~C sqrt(a-x), C=sqrt(2a)/(2pi).
For c>0 the unique smallest branch edge is ell=lambda_-(g), and
k=lambda_-'(g)=2g-2cg/sqrt(4g^2+c^2)>0. Endpoint Laplace asymptotics yield

    tau exp(-t Delta_c) ~ C Gamma(3/2)/(2 k^(3/2))
                         exp(-ell t) t^(-3/2).

The other branch and the portion away from the edge are exponentially
smaller. At c=0 both branches coincide, so the prefactor doubles; the c>0
formula must not be substituted uniformly through that collision.

Because ell>0 and the spectrum is bounded, zeta_c(z)=tau Delta_c^(-z)
is ENTIRE in z. Fubini gives the actual heat-Mellin transform

    integral_0^infinity t^(z-1) tau exp(-t Delta_c) dt
        = Gamma(z) zeta_c(z),             Re z>0.

The right-hand side extends meromorphically, with simple poles at z=-n,
residue (-1)^n tau(Delta_c^n)/n!, n>=0. There are no positive poles encoding
power-law large-time decay, unlike Theory281's gapless dihedral receiver.
The trace-to-Mellin bridge survives; a finite gamma-ratio/Fox-H representation
is NOT inferred. This is an exact guard against equating 'has Mellin
transform' with 'is a supplied finite Fox-H packet'.

## 4. Finite covers: exact moments and a guarded logarithmic theorem

On a supplied connected finite four-regular graph G with N vertices,
L_G has a one-dimensional constant kernel. For c>0 the constant block of
Delta_c has eigenvalues0,c^2. All other blocks have determinant u^4. Hence

    kernel mass=1/(2N),
    pdet Delta_c,G=c^2 (pdet L_G)^4
                    =c^2 (N * number_of_spanning_trees(G))^4.

This is an exact finite identity; a constant mode cannot be discarded before
calculating the product. A tower of supplied connected four-regular graphs
with girth tending to infinity converges locally to the tree. Theorem2.1 of
[Lyons, Identities and Inequalities for Tree Entropy](https://rdlyons.pages.iu.edu/pdf/trent-published.pdf)
gives N^-1 log(tree_count) -> log(27/8), so normalized log pdet Delta tends
to 2log(27/8). This use retains all hypotheses and is specific to this
Laplacian/matrix factorization; it is not general matrix determinant
approximation. The actual tower is an input, not constructed by the checker.

Delta^p is a polynomial matrix in S of degree at most2p. If the supplied
graph has no closed nonbacktracking word of length<=2p (girth>2p suffices
for simple labelled covers), its normalized moment is exactly the free-tree
moment. Moment persistence alone does not justify the logarithmic limit.

## 5. Bounded checker and remaining scope

The checker compares reduced-free-word multiplication with radial-tree walk
recurrences and symbolic matrix polynomials. Abelianization already changes
tau(S^4) from28 to36. Supplied integer c and bounded moment order give an
exact constructor; it does not execute infinite functional calculus, a
finite-cover tower, asymptotic estimates or a Lie-group rigidity theorem.
The F2 receiver belongs to the discrete-group/spectral lineage; no particular
embedding in a real Lie group or building has been supplied in this work.
