# Actual eight-point Frobenius algebra and a bounded two-strand Hecke pilot

This is an advisory source-to-receiver construction after the complete83-source first pass was frozen. The source is2610.22156, `DoubleAffineFrobeniusHeckeAlgebrasPaper.tex`: the Frobenius input and Casimir are at602–608, defining relations at613–639, the representation at975–1008 and basis theorem at1057–1075. The frozen archive/file digests are in `source-index-v1.json` and the full91-facet assessment. No source PBW theorem is promoted automatically.

Use the actual retained geometric coefficient field L=Q(zeta3,c), c³=3, and its finite étale algebra

    A=L[k]/(k^8−8(zeta3 c)^2 k^4+4(zeta3 c)^4).

The concrete t=k²/(zeta3 c), two branch derivatives d1,d2 and nonzero tangent determinant delta=(zeta3−1)k(d2−d1) are reconstructed literally from the434 geometry program. The Frobenius functional is theta(a)=Tr_(A/L)(a/delta). This is the actual weighted trace model. It is not a claim that delta has been identified with a globally fixed Calabi–Yau volume trivialization. The eight geometric basis vectors are1,t,t²,t³,k,kt,kt²,kt³. All elements have even parity. The program checks separability, invertibility of delta, invertibility of the trace Gram matrix G and every theta(b_i dual_j)=delta_ij.

Write B=A tensor_L A and C=sum_i b_i tensor dual_i. The checked identities are s(C)=C and Cb=s(b)C for every one of the64 coefficient basis vectors. They hold because theta is a symmetric Frobenius functional. Define a rank128 normal-form algebra B+B T by

    T b=s(b)T,     T²=1+z C T.

These relations determine the product

    (a+bT)(c+dT)=ac+b s(d)
                   +(a d+b s(c)+z b s(d)C)T.

The coefficient algebra is associative and s is an involutive automorphism. The ambiguity T(bc) agrees with (Tb)c by multiplicativity of s. The ambiguity T²b agrees with T(Tb) because Cs(b)=bC. The two reductions of T³ agree because s(C)=C. Thus the rewrite rules are confluent and the128 vectors from B and BT form a free basis. Equivalently, their left actions on the cyclic unit give128 independent coordinate vectors. The program also constructs the exact128×128 left-T matrix and checks its quadratic, inverse and all64 coefficient cross relations at z=0,1,3/2. This is a receiver-local finite two-strand Frobenius-Hecke construction. It is not a proof of all-rank or full double-affine PBW.

A further bounded check implements the source's exact finite-support affine representation for n=2. A state has coefficient basis index, two Laurent exponents, a power of pi and an alternating reduced word in s0,s1. At n=2 no braid relation between s0 and s1 exists; imposing a cubic braid would be an incorrect extra relation. The source Demazure operator is the finite Laurent polynomial

    Delta(X1^a X2^b)=(X1^b X2^a−X1^a X2^b)/(X1/X2−1).

The increasing/decreasing length cases from975–1008 determine T1. The action of pi swaps the two coefficient factors and exponents, multiplies by q^(−b), and shifts its group exponent. Define T0=pi^(-1) T1 pi. The pilot tests quadratic relations for T0,T1, coefficient cross relations, T1 X1 T1=X2, T0 X2 T0=q^(-1)X1 and both pi conjugation identities. It tests changed(z,q)=(0,2),(1,3),(3/2,5/2) on112 states with nonconstant coefficient factors, positive and negative Laurent exponents, and both length branches. These are exact finite-support instances, not an assertion that finitely many tests prove all Laurent exponents or the source general theorem.

Changed trace weights1,2+k,5+t are units in the same actual point algebra and yield new nondegenerate Frobenius traces; their Casimir intertwining equations are checked independently. The actual geometric trace is the weight1 case. The geometric basis substituted for its dual is a hostile input and fails Casimir intertwining. The zero trace fails nondegeneracy, and q=0 is rejected by the source unit guard.

This construction is over L and its reported rational dual-basis denominators are explicit. No integral Frobenius order, torsion-lattice identification, prescribed cyclic A-infinity pairing, Hodge realization, C49 Hurwitz identification or global geometric volume normalization is inferred. The pilot is a separately callable checker, not a native atlas constructor. The invocation and exact outputs are in `frobenius-hecke-output-v1.json`.
