# Theory 286: actual separating regular modules for the completed word algebra

Advisory independent reconstruction in a declared rational algebraic receiver.
The main agent adjudicates mathematical authority. `automatic_promotions = 0`.

## 1. Algebra, finite quotients and literal conventions

Let A be the free associative Q-algebra on y_n, n>=1, weighted by |y_n|=n.
Let A_d be its degree-d part and let W=product_{d>=0} A_d, with the separated
degree topology and concatenation multiplication. At degree d>0, a word is a
composition d=n_1+...+n_k; consequently dim A_d=2^(d-1). A_0=Q1.
The product is well-defined because the degree-d coefficient of a product
uses only finitely many words and finitely many degree splittings.

Each binary word ending in e1 has a unique block decomposition
`e0^(n_1-1)e1 ... e0^(n_k-1)e1`. The assignment

    y_n -> -e0^(n-1)e1

therefore gives a continuous algebra isomorphism

    W = Q1 + Q<<e0,e1>>e1.

The sign on a k-block word is (-1)^k. This is exactly the signed generator
convention at `eq:harmonic-coproduct` of the pinned Markarian source, after
restricting the coefficient ring of this algebraic construction to Q.
It does not assert rationality of the source's associator coefficients.

Let F^{N+1}W consist of series with no terms of degree <=N. It is a two-sided
ideal. Put W_N=W/F^{N+1}W. Its explicit basis consists of the empty word and
all compositions of weights 1,...,N, so dim_Q W_N=2^N. Products whose total
weight exceeds N vanish. The code constructs this basis and its actual sparse
multiplication operators, not only the names of representation sorts.

## 2. Faithful left and opposite/right regular representations

For a in W_N define L_a(v)=av and R_a(v)=va. These are well-defined rational
linear operators. In column convention,

    L_ab = L_a L_b,          R_ab = R_b R_a.

Associativity proves both formulas on every vector. Evaluation at the unit
recovers the element: L_a(1)=R_a(1)=a. Thus L:W_N -> End_Q(W_N) is an injective
algebra homomorphism, while R is injective and anti-multiplicative, equivalently
an algebra homomorphism W_N^op -> End_Q(W_N). Left and right operators commute.
In particular, a zero operator in either faithful family is equivalent to a
zero quotient element; an arbitrary representation need not have this property.

The witness to wrong right-action order already occurs at N=3 with a=y1 and
b=y2. Applying `R_ab - R_a R_b` to 1 gives y1 y2-y2 y1, a nonzero difference
of distinct weight-three basis words. The correct expression
`R_ab - R_b R_a` vanishes. Below degree three this error can be invisible;
the semantic opposite-action guard therefore cannot be inferred from a small
matrix coincidence.

For M>=N, the quotient projection p_MN satisfies

    p_MN L_a^M = L_(p_MN a)^N p_MN,
    p_MN R_a^M = R_(p_MN a)^N p_MN.

These equalities follow by projecting the product and give actual compatible
finite module maps. The natural map W -> lim_N W_N is bijective: injectivity
is coefficient separation, and surjectivity reconstructs each degree from any
compatible system of finite coefficients. Hence the family (L^N), or (R^N),
separates W. Existence uses completeness; uniqueness uses separation.

## 3. Tensor modules and the all-bidegree theorem

Define B_MN=W_M tensor_Q W_N with its explicit ordered pair basis. Let

    (L_a tensor L_b)(u tensor v) = au tensor bv.

Linear extension is precisely the left regular action of the finite algebra
B_MN. It is faithful by evaluation at 1 tensor 1. The same argument gives a
faithful opposite/right action with both factor orders reversed. The operators
are genuine tensor-product matrices, not a scalar trace or abelianization.

Here the completed tensor product means the degree-topological algebra

    W completed-tensor_Q W := lim_(M,N) B_MN.

It has arbitrary rational coefficients on ordered word pairs. If a series is
nonzero, choose one pair with a nonzero coefficient, of bidegree (d,e). Every
quotient with M>=d and N>=e retains that coefficient; evaluation of its regular
operator at the unit pair detects it. Therefore equality of all these regular
operators is equivalent to equality in this specified completed tensor algebra.
The diagonal family M=N is cofinal and also separates in the all-degree limit.
This does NOT validate a fixed diagonal chosen as min(d,e): that finite policy
can erase an asymmetric witness. The pair y4 tensor y1 is invisible at (1,1)
and visible at (4,1). The failure is an insufficient finite cutoff, not an
obstruction to all-degree diagonal separation.

No solid/condensed tensor topology, perfectoid limit, analytic convergence,
or arbitrary tensor/limit interchange is being asserted here.

## 4. When one finite test is decisive

Suppose a supplied finite polynomial defect D has every term of degree <=d.
If N>=d, its image in W_N has exactly the original coefficients. Thus

    D=0  iff  L_D^N=0  iff  R_D^N=0.

For a supplied finite tensor defect with independently declared support bounds
(d,e), the corresponding statement holds when (M,N)>=(d,e) coordinatewise.
A nonzero quotient coefficient is always a sound nonzero witness, even below
the bound. A zero operator below an adequate bound is only a partial check.

The executable receiver checks that the supplied bounds cover every literal
term before allowing this argument. It does not infer a global bound for an
unsupplied completed series. For arbitrary completed inputs, no fixed N is
sufficient: y_(N+1) is nonzero in W but vanishes in W_N. Likewise a tensor
word beyond either selected cutoff is invisible in that rectangular quotient.

For right-law jobs the declared equation and bound cover the product of both
operands, and the checker forms all three actual right multiplication matrices
before comparing their composition. The wrong-order arm is retained as a
rejected supplied producer, not mislabeled as a refutation of the correct law.

## 5. Harmonic coproduct and literal source mismatch controls

Since the y_n freely generate A, the assignments

    Delta_*(y_n) = sum_(i=0)^n y_i tensor y_(n-i),  y_0=1

extend uniquely as an algebra homomorphism. They preserve total degree and so
extend continuously to W with values in the completed tensor algebra above.
Coassociativity is checked on each generator: both iterated coproducts give
the same finite sum of y_i tensor y_j tensor y_k over i+j+k=n; freeness and
continuity extend this equality. No source analytic input is needed.

For n=2 the difference between the harmonic coproduct and the primitive-only
proposal is y1 tensor y1. Its regular action on B_11 sends the unit pair to
that nonzero basis vector. For n=4 the difference has the three terms
y1 tensor y3 + y2 tensor y2 + y3 tensor y1.

If instead x_n=+e0^(n-1)e1=-y_n, transport the *same* coproduct through this
change of generators:

    Delta_*(x_n) = x_n tensor 1 + 1 tensor x_n
                  - sum_(i=1)^(n-1) x_i tensor x_(n-i).

Copying the positive middle sign while changing the generators is an exact
sign error, detectable at n=2. Source and receiver convention cannot be matched
by dropping this minus sign.

The source's `eq:dr-transport-action` and universal Kummer lemma use a further
distinction: on the *full* truncated binary-word algebra T_N,

    R_source(w) = left multiplication by rev_e(w),

where rev_e reverses the e0,e1 letters, not merely the list of y-blocks. The
element rev_e(y2)=-e1 e0 does not lie in the original end-in-e1 corner W_N.
Thus its action is not literally the same matrix as R on the basis above.
There is an explicit comparison of algebraic modules: letter reversal J maps
W_N bijectively to the start-in-e1 corner W_N^rev inside T_N, and

    J R_w J^-1 = L_(rev_e(w)) on W_N^rev.

Indeed J(vw)=rev_e(w)J(v). This corner is invariant under the source's displayed
left operators, and its unit is retained. This identifies the algebraic
separating mechanism, while neither constructing nor equating the source's
Hodge variations, rational Betti comparison, connection or KZ associator.

## 6. Provenance, alternate route and authority boundary

The read-only source is `../poly-assist/sources/arxiv/2609.21356/source/dsr_defect.tex`,
SHA256 `de1beb8da27ab73388ebb2d2e23037dd6b463320841c321339bfe0cd8d6120db`.
The archive is v1 per the corpus observatory; the mirrored metadata itself has
no version suffix. Exact inspected anchors are `eq:dr-transport-algebra`,
`eq:dr-transport-action`, `eq:harmonic-coproduct`, and
`lem:universal-kummer-variations`.

An alternate historical mechanism appears in the proof of
`thm:general-defect-transport`: natural endomorphisms of a vertex-evaluation
functor are detected on a regular projective path module. This is useful
orthogonal reopening evidence for moving from one algebra to a multi-object
path/corner receiver. It is not a new benchmark discharge or an executable
constructor for arbitrary source paths; a future receiver must supply its
vertices, arrows, relations, boundedness and corner convention.

Theory 285 proved coefficient separation but left a supplied faithful
representation as debt. The present construction discharges that representation
debt for this explicit rational word-algebra receiver. It does not repair a
missing native representation in any unrelated Hodge, categorical, Lie or solid
client. The finite checks independently exercise the written algebraic proof;
they do not replace its all-degree quantifier or import the source's analytic
double-shuffle theorem.
