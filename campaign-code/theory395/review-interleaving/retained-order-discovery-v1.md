# The actual retained order gives commutation and sharp comparison constants

This is a new receiver-local consequence found during review, distinct from
the sufficient comparison proof that never assumes source/A commutation.
It concerns precisely the lexicographic copy order recorded by the actual
interleaving construction. It needs root adjudication before admission.

Within each actual phase component, enumerate the six copies first by target
endpoint j and then by q=0,…,v−1, where the number of endpoints is d and
v=6/d. The repaired path permutation identifies B_(n+1) with B_n⊗M6. In
these coordinates the actual A_(n+1) is B_n⊗(⊕_(j=1)^d M_v). Its expectation
is identity on the first factor and consecutive-block pinching E_A on M6.
The chosen binary intermediate is B_n⊗M2⊗I3, with expectation E_R given by
the normalized ternary partial trace. The state on the tail is uniform, so
these are the actual PF-preserving expectations; the nontracial density
remains in B_n.

For p,q∈{0,…,5}, write p=3a+k and q=3b+l. Then

    E_R(E_pq)=δ_(kl)/3 · Σ_(r=0)^2 E_(3a+r,3b+r),
    E_A(E_pq)=δ_(floor(p/v),floor(q/v)) E_pq.

If d=1, E_A is identity. Otherwise v≤3. When k≠l both orders vanish.
When k=l and a=b the input and every output are diagonal, hence fixed by
E_A. When k=l and a≠b, the input indices and every output index pair differ
by 3; no pair lies in a common consecutive v-block. Hence both orders again
vanish. This proves E_A E_R=E_R E_A on every matrix unit for all four actual
values d=1,2,3,6. The independent script checks the 144 matrix units as
36×36 rational superoperators.

Other A/source stage pairs are nested. Thus all A expectations commute with
all expectations of this particular ordered source filtration. Their
martingale generators strongly commute: each generator's spectral projections
are sums of these commuting orthogonal martingale projections. This conclusion
uses the actual all-stage factorization and the retained order, not an abstract
dimension match.

The joint detail dimensions in the six-copy factor are:

| d | V binary | V ternary | U binary | U ternary |
|---|---:|---:|---:|---:|
| 1 | 3 | 32 | 0 | 0 |
| 2 | 1 | 16 | 2 | 16 |
| 3 | 1 | 10 | 2 | 22 |
| 6 | 1 | 4 | 2 | 28 |

Here V=A_(n+1)⊖B_n and U=B_(n+1)⊖A_(n+1). They are multiplied by dim(B_n)
of the corresponding actual phase component. On V the fractional A weight
is 6^(n+1), while on U it is 6^(n+2). The source weights are b_n and t_n.
Every actual d>1 component therefore contains a nonzero U-binary vector at
n=0 with exact ratio b_0/6²=4/36=1/9. Every d has nonzero V-ternary vectors
at every n, with ratio t_n/6^(n+1) tending to 23/15 from below. The review's
global constants 1/9 and 23/15 are consequently sharp for this retained
order. The upper constant is a supremum, not an attained finite-level ratio.

This still does not express S as a scalar function of L_A. Already a d=1
component has nonzero V-binary and V-ternary vectors in the same coarse
L_A eigenspace with distinct S eigenvalues 4 and 8.

There is also a concrete guard against forgetting the ordering. Exchange
copy coordinates 1 and 3 in a d=3 tail. In fixed binary-major coordinates the
endpoint blocks become {0,3},{1,2},{4,5}. Then

    [E_A,E_R](E_03)=−(E_14+E_25)/3 ≠ 0.

This is a changed retained order on the same six-copy AF receiver, not a new
ambient algebra. The exact defect is in `ordering-commutator-v1.json`. The
original two-step form/domain comparison continues to apply to this changed
order, even though strong commutation does not. Future services should
serialize the copy order and expose the commutator rather than assume it.
No original graph inclusion, physical generator, geometric module map or
benchmark completion follows from either ordering.
