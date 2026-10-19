# A new ordinary gluing obstruction from the Wave46 source sweep

Source2610.13450 (Conca–Tsakiris, pinned `Conca-Tsakiris-JA26.tex`) defines the ordinary, not derived, tensor complex
\(C(I_1,\ldots,I_n)=\bigotimes_i(S\to S/I_i)\).
Its terms in cohomological degreej are the sums of S modulo sums of j ideals. The source's long exact sequence identifies a concrete distributivity-defect subquotient T_n injecting into H1. It does not say that failure of its sufficient distributivity hypothesis alone proves arbitrary higher cohomology nonzero.

Use the actual generic transverse normal cone of the octic surface along C0, after extending the residue field to split its quartic:
\[
 S=k[u,v,w],\qquad I_i=(u,w-\lambda_i v),\quad i=1,\ldots,4,
\]
where the four lambda_i are distinct roots of
\(\lambda^4-\sqrt2 a^4\lambda^2+1\), \(a^8=b^8+1\).
The distinct-root guard is \(b^8\ne1\); the inherited generic chart also retains a,b,x5 invertible. This is an actual graded normal-cone receiver. No global geometric conductor is substituted for it.

Every pair of distinct branches has ideal sum m=(u,v,w). In positive polynomial degree d, all terms Cj with j>=2 therefore vanish, and C1_d=k^4. The map from S_d is evaluation of binary forms at the four distinct slopes. Its matrix on the surviving monomials is Vandermonde:
\[
 (v^{d-j}w^j)_{j=0}^d\longmapsto(\lambda_i^j)_{i,j}.
\]
Its rank is min(d+1,4). The degree0 complex is the augmented simplex cochain complex and is exact in positive cohomological degree. Consequently
\[
 \dim H^1(C)_1=2,\quad \dim H^1(C)_2=1,\quad H^1(C)_d=0\ (d\ne1,2),\qquad H^j(C)=0\ (j\ge2).
\]
The obstruction has length3. The corresponding pair obstruction is zero and the triple obstruction has length1. More generally n distinct lines give length (n−1)(n−2)/2 by the same evaluation argument.

The source's exact T4 term supplies an independent comparison. Modulo I4 the other three branch sums are all (v), while their intersection restricts to (v³). Thus T4=(v)/(v³), of length2. For the triple the source gives T3 of length1. The quotient family on the fourth line consists of three identical maximal ideals; its ordinary complex has no positive cohomology, so the source's long exact sequence agrees with total H1 length2+1=3. In the simple rational triple A=(u,v),B=(u,w),C=(u,v−w), the exact numerator is m and denominator (u,v−w,v²); v is a nonzero obstruction killed by v.

The exact checker uses two actual changed cone parameters b=2 and3, with c²=2(b⁸+1), quartic t⁴−ct²+1 and roots lambda,−lambda,1/lambda,−1/lambda in a finite characteristic-zero splitting field. It verifies the quartic/discriminant, Vandermonde ranks and the literal T4 intersection ideal. A relative-number-field Singular limitation was resolved by converting to the exact absolute number field; no coefficient approximation was used. The repeated-root case b⁸=1 fails the distinct-branch guard and is not assigned length3 by this argument.

This gives a specific warning for compiler/Fold and poly gluing: pairwise exact branch diagrams need not assemble through this ordinary fourfold closed-cover complex. It is a positive construction of retained obstruction data, not a permanent rejection of gluing. The next question is an actual filtered comparison from the graded normal-cone complex to the nonlinear conductor/deformation complex, preserving Tor terms, descent from the splitting field, and any differential that can kill or transport these classes. A derived replacement requires its own Tor calculation; the source does not provide it automatically. The sameW conductor-Tor calculation is a watched producer, not an identification with this octic receiver. No Hodge-cycle obstruction or global nonexistence follows.

The source's general complex and long exact sequence are prior mathematics. The receiver-specific calculation and its comparison with the actual octic normal cone are new campaign evidence, pending final root source adjudication. `automatic_promotions=0`.
