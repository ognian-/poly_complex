# Fixed projective cuts and the actual Witt-length limit

Work on the same formal projective space over the source's complete
algebraically closed nonarchimedean extension C of Q_p. Its special fibre is
P^d_k, W=W(k), and r,s are fixed finite positive integers. The actual
projective Raynaud decomposition and finite crystalline Nygaard comparison
are the necessary geometric inputs proved/adjudicated in Theory367. The
fresh question and current metadata probe are frozen in the Theory368
constructor selection gate. We now compute the compatible coefficient
completion, keeping all derived kernels and transition maps.

For a sector i<r set a=s(r-i). Its already identified perfect W-cone C has
two free terms in total degrees 2i-1,2i and differential p^a after the
Frobenius scalar twist is retained. For i>=r the differential is identity.
Let W_n=W/p^n and C_n=C tensor^L_W W_n. Freeness gives the actual two-term
complex [W_n --p^a--> W_n], with the same degrees; this is not an operation
of taking a cohomology quotient before derived reduction. Witt Frobenius
commutes with reduction. Since k is perfect, its untwisting is compatible
at all n; no identification of ordinary geometric Frobenius with Cartier
or Raynaud F is used.

Directly from the valuation in the complete DVR W,

    K_n = ker(p^a:W_n→W_n) = p^max(n-a,0) W_n,
    Q_n = coker(p^a:W_n→W_n) = W/p^min(a,n).

The degree 2i-1 and2i cohomology groups are K_n and Q_n respectively.
Their transition maps are induced by ACTUAL reduction W_(n+1)→W_n.
For n>=a, identify K_n with W_a by b↦p^(n-a)b. Reduction from n+1 to n
then corresponds to multiplication by p, not identity. More generally,
reduction from n+a to n kills K_(n+a): every representative is divisible
by p^n. Thus the entire kernel tower is pro-zero. Its inverse limit and
first derived inverse limit are zero. This last statement can also be
checked from 1-shift on products: each coordinate of a preimage uses only
a successive terms because any composite of a kernel transitions vanishes.

The quotient maps Q_(n+1)→Q_n are surjective. This tower is eventually the
constant W_a tower with identity maps. Its inverse limit is W_a and its
lim^1 vanishes. The cohomology inverse-limit exact sequence consequently
has no additional classes: H^(2i-1)(Rlim C_n)=0 and
H^(2i)(Rlim C_n)=W_a. Alternatively, the termwise Witt towers are surjective,
so their derived limit is their ordinary limit W; the finite two-term
complex commutes with that limit and recovers C. This is an independent
reconstruction of the complete cone, not an inference from finite lengths.
In the usual cohomological Milnor exact sequence, the potentially offending
lim^1 comes from the preceding degree; all present systems have just been
controlled explicitly. Identity sectors remain contractible throughout.

The actual projective morphism [x_0:…:x_d]↦[x_0^D:…:x_d^D], D>=1,
pulls O(1) back to O(D). On the marked i-th crystalline sector it acts by
D^i. Integer scalars commute with p^a, sigma, and every coefficient
reduction. It therefore supplies compatible maps on every C_n and on C.
Hyperplane restriction drops only sectors above the smaller dimension.
Neither operation forgets the source's coefficient, variance or grading.

All finite negative-degree kernel groups are nonzero when a>0, although
the complete kernel vanishes. Pretending that their common stabilized
length a supplies identity transitions would produce the false complete
kernel W_a. The exact finite arithmetic check distinguishes these maps,
including n<a, n=a and n>a. Its specialization k=F_p is arithmetic only;
it does not replace the actual source residue field or turn Witt length
into a finite geometric cardinality.

This proves a coefficient-completion result for an already supplied actual
geometric perfect complex at fixed finite r,s. It does not construct an
infinite Nygaard iteration, interchange tensor with an arbitrary geometric
tower, identify a solid category, or supply an original-poly prismatic
comparison. Those parent obligations remain pending. The source explicitly
uses finite iteration and a numerical length limit; our new derived
Witt-length calculation is not attributed to its numerical-limit argument.
