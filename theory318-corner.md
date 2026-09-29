# Theory318 — balanced four-step paths retain their law associator

Let M=M4(C), normalized trace Tr/4, and let p=E00, q=E11+E22,
r=E33. Use the composable coefficient path

    pMq tensor_(qMq) qMr tensor_(rMr) rMq tensor_(qMq) qMp. (1)

The canonical balancing associator identifies every parenthesization of this
tensor product. Matrix multiplication gives an isomorphism from(1) to pMp.
This is an actual Morita-corner calculation, not a product of trace ranks.

In the ordinary 16-dimensional tensor before balancing, use basis
E0i tensor Ej3 tensor E3k tensor El0, i,j,k,l in{1,2}. Its image is
delta_ij delta_kl E00. First q-balancing kills i!=j and identifies the
two diagonal classes in the first pair; last q-balancing does likewise in
the second pair. Hence the quotient is one-dimensional, with relation rank15.
The intermediate rMr is scalar, so its balancing adds no relations here.
Both orders of these quotients give the same addressed diagonal class.

## The octonionic law is a different layer

Attach a complex octonion factor to each of the four coefficient factors.
After coefficient balancing the source is O_C^(tensor4), dimension4096.
Each of the five parenthesized multiplication maps has target O_C,
rank8 and kernel4088; surjectivity follows by setting three inputs to1.
After extending the right pMp action to pM, the right-M dimensions are

    source1024, target2, kernel1022.                   (2)

These equal ranks do not identify the five multiplication maps. With actual
homogeneous octonion units e_a e_b=alpha(a,b)e_(a XOR b), their ratios are
the inherited phi(a,b,c). The two reassociation paths around the pentagon
agree because

    phi(b,c,d) phi(a,b+c,d) phi(a,b,c)
      =phi(a+b,c,d) phi(a,b,c+d),                     (3)

where + denotes XOR. Cancellation of the alpha factors proves(3) for all
grades. Coefficient multiplication is associative and leaves the same pMp
coefficient on either side, so the same graded coherence descends through
every balancing quotient. Multilinearity extends the graded statement as a
specified associator on the graded tensor category, not as ordinary equality
of the five ungraded multiplication maps.

For nonzero coefficient path and a nonzero octonion associator, the two
three-input composites still differ by [a,b,c] tensor coefficient-product.
The executable four-input example takes the fourth input1 and exhibits this
difference explicitly. Forgetting phi or identifying parentheses from their
common trace ranks is a hostile projection. No same-object multiplication on
O_C tensor pM, ordinary associativity or II1 analytic completion is inferred.

This extends the previous two-corner calculation by an actual multi-corner
quotient and its interaction with higher coherence. The underlying balancing
and graded-coboundary facts are classical; the addressed receiver and its
loss accounting are the contribution here. Automatic promotions=0.
