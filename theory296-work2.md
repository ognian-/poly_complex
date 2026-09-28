# The field torsion cycle: an integral regulator target, not a rational answer

The inherited literal cycle is T=C eta+eta C, eta=[-1],
C=(t,((t+1)/(t-1))²), dC=-2eta. Theory295 supplies dT=0,
d(-CC)=2T and a native geometric retraction identifying its order with W.
We have not supplied an integral four-chain filling T.

## A new exact target calculation

There is a small integral Deligne model at a point. For weight p>0 take
K_p=[Z -> C], with the inclusion normalized by (2pi i)^p, in cohomological
degrees0,1. After this normalization the differential is the ordinary
inclusion. For positive weights use the asymmetric product

    K_p^0 * K_q^0: (a,b) |-> ab,
    K_p^0 * K_q^1: (a,v) |-> av,
    K_p^1 * K_q^0 = K_p^1 * K_q^1 = 0.

The Leibniz rule is checked separately in the four bidegrees; for (0,0)
exactly the second term contributes. This is a chain product, NOT a
strictly commutative product. Normalize log(-1)/(2pi i)=1/2 modulo Z.
A chain c with dc=-2*(1/2) must be the degree-zero integer -1. Therefore

    c*(1/2)+(1/2)*c = -1/2 in C/Z.                  (1)

It is nonzero of exact order two. Any branch value 1/2+k and corresponding
c=-1-2k gives -(1+2k)^2/2, still 1/2 modulo Z. Thus the proposed torsion
test is branch-invariant at the integral target, and rationalizing the
period lattice erases precisely the information needed to distinguish it.

The actual cycle T is a cycle in the tensor product of weight-one chain
complexes before external multiplication. If an INTEGRAL product-compatible
regulator comparison (commuting up to a specified integral chain homotopy)
is instantiated on this pair, (1) proves T has exact order two. A homotopy
correction on this tensor cycle contributes a boundary; using products on
homology only is insufficient because C is not a cycle.

## What the primary source supplies and what remains to instantiate

Muxi Li, *Integral Regulators for Higher Chow Complexes*, SIGMA14(2018)118,
[published paper](https://sigma-journal.com/2018/118/sigma18-118.pdf),
Theorems2.6,1.1,1.2 and Sections5--7 supply integral normalization and
independently perturbed branch-cut regulators. The paper explains why the
older rational good-position comparison alone cannot detect torsion.
Its normalization uses the explicit cube connection
h_l(...,x,y,...)=(...,xy/(x+y-1),...) and a finite degreewise sequence of
Id-(dH_l+H_ld). This makes the needed next computation precise.

Our T is not already in that normalized subcomplex: its two nonzero face
terms cancel at DIFFERENT coordinate positions. The constant eta also
lies on the unperturbed negative-real cut. Simply evaluating the old
unperturbed formula, or identifying a homology-level ring map with a
product-compatible chain comparison, is invalid.

Remaining native input: either normalize this literal T with the stated
connection maps and evaluate Li's perturbed regulator, including all face
and integral-period corrections; or construct the integral product-homotopy
comparison on C tensor eta+eta tensor C. The exact target (1) is a sharply
specified predicted nonvanishing certificate, NOT yet a proof about T.
The resulting conditional mechanism is retained in the atlas with this
input hole. [W]=[T]=0 versus exact order2 remains undecided here.

Independent source review substantially narrows the second route. Lima-Filho,
[*Multiplicative properties of the current transform regulator*,
2307.03991v1](https://arxiv.org/abs/2307.03991), Theorem3.6, provides an
integral chain-homotopy product comparison for the simplicial equidimensional
model. Stabilization by affine spaces addresses the point's codimension
restriction. The still-uninstantiated square is the integral multiplicative
comparison from our cubical concatenation to that simplicial external product.
A cubical/simplicial quasi-isomorphism by itself does not assert this square.

In fact, a square commuting in D(Z) suffices. The original cubical complexes
are bounded-above complexes of free abelian groups, hence admit chain
representatives for the relevant derived maps. Once the integral product
square is proved, any representative sending eta to1/2+k must send C to
-1-2k, and applying its derived tensor to the tensor cycle gives (1).
No additional choice of branch cuts is then logically required. Conversely
our new rational simplicial comparison cannot supply that missing integral
square: tensoring with Q erases the very order-two target being detected.
This is a concrete cross-lineage candidate with a coefficient obstruction,
not a numerical analogy or an automatic application of the new theorem.

The small exact model rejects the common shortcut that a vanishing rational
regulator or divisibility of C* settles this integral secondary class.
No general Hodge or native-filler conclusion is promoted.
